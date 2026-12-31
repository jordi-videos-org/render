# horneado de un reparto: ids por píxel (sin solapes ni huecos), banderas con relieve, sprites de píxeles y medidas
import sys,os,json,pickle,math,time,numpy as np,cv2,numba as nb
from scipy.spatial import cKDTree
import rep
from rep import S,RK,marco,ll,vacio
from pz import bandera
W,H=8192,4096
SR=cv2.cvtColor(cv2.imread('sr.jpg'),cv2.COLOR_BGR2GRAY).astype(np.float32)/255;HG,WG=SR.shape
@nb.njit(parallel=True,fastmath=True,cache=True)
def eti(Q,cand,F,half,sc,w,B,R,V,out):
    n=F.shape[1]
    for i in nb.prange(len(Q)):
        best=1e18;j=-1;vis=False
        for a in range(cand.shape[1]):
            k=cand[i,a];rp=False
            for b in range(a):
                if cand[i,b]==k:rp=True
            if rp:continue
            if k<0:
                z=V[i]
            else:
                vz=Q[i,0]*B[k,0,2]+Q[i,1]*B[k,1,2]+Q[i,2]*B[k,2,2];vx=Q[i,0]*B[k,0,0]+Q[i,1]*B[k,1,0]+Q[i,2]*B[k,2,0];vy=Q[i,0]*B[k,0,1]+Q[i,1]*B[k,1,1]+Q[i,2]*B[k,2,1]
                s=math.sqrt(vx*vx+vy*vy);q=math.atan2(s,vz)*R/s if s>1e-12 else R;x=vx*q;y=vy*q;h=half[k];u=(min(max(x,-h*.995),h*.995)/h+1)*.5*n-.5;v=(min(max(y,-h*.995),h*.995)/h+1)*.5*n-.5;ex=max(abs(x)-h,0.);ey=max(abs(y)-h,0.);c=min(max(int(u),0),n-2);d=min(max(int(v),0),n-2);fu=u-c;fv=v-d
                z=(((F[k,d,c]*(1-fu)+F[k,d,c+1]*fu)*(1-fv)+(F[k,d+1,c]*(1-fu)+F[k,d+1,c+1]*fu)*fv)+math.sqrt(ex*ex+ey*ey))*sc[k]-w[k]
            if z<best:best=z;j=k
        out[i]=j
def loc(X,B,R):
    """coordenadas km (equidistantes) en el marco B"""
    v=X@B;s=np.hypot(v[...,0],v[...,1]);q=np.arctan2(s,v[...,2])*R/np.maximum(s,1e-12);return v[...,0]*q,v[...,1]*q
def dire(x,y,B,R):
    r=np.hypot(x,y);c=r/R;k=np.where(r>1e-9,np.sin(c)/np.maximum(r,1e-9),1/R);return np.stack([x*k,y*k,np.cos(c)],-1)@B.T
class Ras:
    def __init__(s,R,half=None):
        s.R=R;s.half=half
        if half is None:s.w,s.h=W,H;s.d=W/(2*math.pi*R)
        else:s.w=s.h=2048;s.d=1024/half
        s.ID=np.full((s.h,s.w),-1,np.int16)
    def dirs(s,y,x):
        if s.half is None:lo=((x+.5)/W-.5)*2*math.pi;la=(.5-(y+.5)/H)*math.pi;c=np.cos(la);return np.stack([c*np.cos(lo),c*np.sin(lo),np.sin(la)],-1)
        X=((x+.5)/1024-1)*s.half;Y=(1-(y+.5)/1024)*s.half;return dire(X,Y,marco(np.array([1.,0,0])),s.R)
    def pix(s,N):
        if s.half is None:return ((np.arctan2(N[...,1],N[...,0])/(2*math.pi)+.5)*W-.5),((.5-np.arcsin(np.clip(N[...,2],-1,1))/math.pi)*H-.5)
        x,y=loc(N,marco(np.array([1.,0,0])),s.R);return (x/s.half+1)*1024-.5,(1-y/s.half)*1024-.5
    def areas(s,K):
        if s.half is None:a=np.cos((.5-(np.arange(H)+.5)/H)*math.pi)*(2*math.pi/W)*(math.pi/H)*s.R**2;w=np.repeat(a,W)
        else:
            yy,xx=np.mgrid[0:s.h,0:s.w];X=((xx+.5)/1024-1)*s.half;Y=(1-(yy+.5)/1024)*s.half;c=np.hypot(X,Y)/s.R;w=(np.sinc(c/math.pi)*(s.half/1024)**2).ravel()
        return np.bincount(s.ID.ravel()+1,w,K+1)[1:]
def main(n):
    t0=time.time();r=pickle.load(open(f'{n}.pkl','rb'));R=r['R'];mu=r['m'];KS=[];ST=[];es=[];peq=n[:2]=='s_'
    for j,e in enumerate(r['et']):
        ks=e['ks'];e['of']=len(KS);KS+=ks;ST+=[j]*len(ks);e['F']=np.stack([S[k]['f'] for k in ks]);e['half']=np.array([S[k]['half'] for k in ks]);e['a']=np.array([S[k]['a']+e.get('ext',{}).get(k,0) for k in ks]);e['s']=np.sqrt(e['a']);e['kd']=cKDTree(e['X'])
        # celdas ya ocupadas por etapas anteriores no están en X: el candidato es siempre de esta etapa
    MIC=[(k,h,j) for j,q in enumerate(r['micro']) for k,h in q];K=len(KS)+len(MIC);RA=[Ras(R)]
    if peq:
        hs=[4.5,18,72,288] if mu=='pluto' else [70.,280.]
        RA+=[Ras(R,h) for h in hs]
    # candidatos por píxel (consulta a media resolución en el globo)
    for ra in RA:
        q=2 if ra.half is None else 1;yy,xx=np.mgrid[0:ra.h//q,0:ra.w//q];Q=ra.dirs(yy.ravel()*q+(q-1)*.5,xx.ravel()*q+(q-1)*.5);ra.c=[];lib=np.ones(len(Q),bool)
        for e in r['et']:
            c=np.full((len(Q),7),-1,np.int16);i=np.nonzero(lib)[0]
            for a in range(0,len(i),2000000):
                z=i[a:a+2000000];c[z]=np.where(e['Lg']>=0,e['Lg'],-1)[e['kd'].query(Q[z],7,workers=-1)[1]]
            u=(c==c[:,:1]).all(1);lib&=~(u&(c[:,0]>=0));yf,xf=np.mgrid[0:ra.h,0:ra.w] if q==1 else (None,None)
            if q==2:
                u2=np.repeat(np.repeat(u.reshape(ra.h//2,-1),2,0),2,1);c2=np.repeat(np.repeat(c[:,0].reshape(ra.h//2,-1),2,0),2,1);my,mx=np.nonzero(~u2);cm=c.reshape(ra.h//2,ra.w//2,7)[my//2,mx//2]
            else:u2=u.reshape(ra.h,ra.w);c2=c[:,0].reshape(ra.h,ra.w);my,mx=np.nonzero(~u2);cm=c.reshape(ra.h,ra.w,7)[my,mx]
            Xm=ra.dirs(my,mx);V=vacio(Xm,e['v']).astype(np.float64) if e['v'] is not None else np.full(len(Xm),1e17);ra.c.append((c2.astype(np.int16),my,mx,cm.astype(np.int64),Xm,V))
        print('cand',ra.half,round(time.time()-t0),flush=True)
    med=np.zeros(K,int)
    def pasa():
        for ra in RA:
            ID=np.full((ra.h,ra.w),-1,np.int16)
            for e,(c2,my,mx,cm,Xm,V) in zip(r['et'],ra.c):
                o=np.empty(len(Xm),np.int64);eti(Xm,cm,e['F'],e['half'],e['sc'],e['w'],e['B'],R,V,o);L=c2.copy();L[my,mx]=o;m=(ID<0)&(L>=0);ID[m]=L[m]+e['of']
            ra.ID=ID
    def mide():
        A=np.stack([ra.areas(K) for ra in RA]);o=A[0].copy();med[:]=0
        if peq:
            for i,ra in list(enumerate(RA))[1:][::-1]: # del más grueso al más fino: manda el más fino que lo contiene entero
                ed=np.unique(np.concatenate([ra.ID[0],ra.ID[-1],ra.ID[:,0],ra.ID[:,-1]]));nin=np.setdiff1d(np.unique(ra.ID),np.append(ed,-1));nin=nin[(A[i][nin]>.8*A[0][nin])|(A[0][nin]*RA[0].d**2<60)];o[nin]=A[i][nin];med[nin]=i
        return o
    for it in range(16):
        pasa();ar=mide();mx=0
        for e in r['et']:
            i=np.arange(len(e['ks']))+e['of'];d=(e['a']-ar[i])/e['a'];mx=max(mx,np.abs(d).max())
            if it<15:e['w']+=np.clip(d*.6,-.2,.2)*e['s']*e['sc']*.5
            if e['v'] is None:e['w']-=e['w'].mean()
        it%5==0 and print('it',it,'err max %.5f'%mx,round(time.time()-t0),flush=True)
        if mx<.0025:break
    # agujeros mínimos entre países -> para el vecino
    ra=RA[0];vac=(ra.ID<0).astype(np.uint8);nc,lab,st,_=cv2.connectedComponentsWithStats(vac,connectivity=4);hu=[]
    seam=set()
    for y in np.nonzero(vac[:,0]&vac[:,-1])[0]:seam.add((lab[y,0],lab[y,-1]))
    big=1+int(st[1:,4].argmax()) if nc>1 else 0;ok={big}
    for _ in range(3):
        for a,b in seam:
            if a in ok or b in ok:ok|={a,b}
    for c in range(1,nc):
        if c in ok:continue
        x,y,w_,h_,q=st[c]
        if q<1500:
            m=lab[y:y+h_,x:x+w_]==c;Y0,X0,Y1,X1=max(0,y-2),max(0,x-2),min(H,y+h_+2),min(W,x+w_+2);z=ra.ID[Y0:Y1,X0:X1];g=np.nonzero(z>=0)
            if len(g[0]):t=cKDTree(np.stack(g,1));p=np.nonzero(lab[Y0:Y1,X0:X1]==c);z[p]=z[g][t.query(np.stack(p,1))[1]]
        else:hu.append(int(q))
    # diminutos: trozo recortado del borde del país que les hace sitio
    B0={};mm=[]
    for e in r['et']:
        for i,k in enumerate(e['ks']):B0[k]=e['B'][i]
    usados=[]
    for q,(k,h,j) in enumerate(MIC):
        ih=KS.index(h);B=B0[h];s=math.sqrt(S[k]['a']);g=ll(*S[k]['ll']);gh=marco(ll(*S[h]['ll']));x,y=loc(g[None],gh,6371.);ro=math.atan2(float(B[:,0]@marco(B[:,2])[:,1]),float(B[:,0]@marco(B[:,2])[:,0]));obj=dire(x*1.,y*1.,B,R)[0]
        if j==0 and q==0 or 'bor' not in B0 or B0['bor'][0]!=ih:
            m=ra.ID==ih;m2=m&~(np.roll(m,1,0)&np.roll(m,-1,0)&np.roll(m,1,1)&np.roll(m,-1,1));by,bx=np.nonzero(m2);X=ra.dirs(by,bx);iy,ix=np.nonzero(m);cen=ra.dirs(iy,ix).mean(0);cen/=np.linalg.norm(cen);B0['bor']=(ih,X,cen)
        _,X,cen=B0['bor'];d=np.arccos(np.clip(X@obj,-1,1))*R
        for (ho,p,sp) in usados:
            if ho==ih:d=d+1e5*(np.arccos(np.clip(X@p,-1,1))*R<1.5*(s+sp))
        p=X[d.argmin()];t=cen-p*(cen@p);t/=np.linalg.norm(t)+1e-9;p=p*math.cos(.42*s/R)+t*math.sin(.42*s/R);p/=np.linalg.norm(p);usados.append((ih,p,s));Bk=marco(p)
        hf=min(S[k]['half'],2.5*s)+.6*s;N=220;u=(np.arange(N)+.5)/N*2-1;xx,yy=np.meshgrid(u*hf,-u*hf);D=dire(xx,yy,Bk,R);px,py=ra.pix(D);hm=ra.ID[np.clip(np.round(py).astype(int),0,H-1),np.round(px).astype(int)%W]==ih
        if min(hm.sum(),1e9)*(2*hf/N)**2<S[k]['a']*1.3:hm|=(np.hypot(xx,yy)<1.2*s)
        f=S[k]['f'];nf=f.shape[0];hk=S[k]['half'];sd=cv2.remap(f,((np.clip(xx,-hk,hk)/hk+1)*.5*nf-.5).astype(np.float32),((np.clip(yy,-hk,hk)/hk+1)*.5*nf-.5).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)+np.hypot(np.maximum(np.abs(xx)-hk,0),np.maximum(np.abs(yy)-hk,0))
        z=np.sort(sd[hm]);ncel=S[k]['a']/(2*hf/N)**2;th=z[min(len(z)-1,int(round(ncel)))];M=(hm&(sd<th));MA=M.sum()*(2*hf/N)**2;ii=len(KS)+q
        # a la imagen del globo
        rr=int(hf*ra.d*2/max(.06,math.sqrt(max(0,1-p[2]**2))))+3;ry=int(hf*ra.d*1.5)+3;cx,cy=ra.pix(p);Y=np.arange(max(0,int(cy)-ry),min(H,int(cy)+ry+1));Xx=np.arange(int(cx)-min(rr,W//2-1),int(cx)+min(rr,W//2-1)+1)%W;gy,gx=np.meshgrid(Y,Xx,indexing='ij');lx,ly=loc(ra.dirs(gy,gx),Bk,R);v3=ra.dirs(gy,gx)@p;ui=np.round((lx/hf+1)*.5*N-.5).astype(int);vi=np.round((1-ly/hf)*.5*N-.5).astype(int);in_=(ui>=0)&(ui<N)&(vi>=0)&(vi<N)&(v3>.3);mk=np.zeros(in_.shape,bool);mk[in_]=M[vi[in_],ui[in_]];z=ra.ID[gy,gx];mk&=(z==ih)
        if not mk.any():
            y_=int(round(float(cy)));x_=int(round(float(cx)))%W;ra.ID[y_:y_+2,x_:x_+2]=ii
        else:ra.ID[gy[mk],gx[mk]]=ii
        B0[k]=Bk;mm.append(MA)
    ALL=KS+[m[0] for m in MIC];obj=np.array([S[k]['a'] for k in ALL])
    # ajuste fino: píxeles de frontera de uno a otro hasta que cada área queda clavada
    for vuelta in range(6):
        ar=mide();ar[len(KS):]=mm;er=(ar-obj)/obj;mal=[i for i in np.argsort(-np.abs(er)) if i<len(KS) and abs(er[i])>.004]
        if not mal:break
        for i in mal:
            q=RA[med[i]];ID=q.ID;ys,xs=np.nonzero(ID==i)
            if len(ys)==0:continue
            if q.half is None and xs.max()-xs.min()>W//2:ro=W//2;ID=np.roll(ID,ro,1);xs=(xs+ro)%W
            else:ro=0
            pa=25;y0,y1,x0,x1=max(0,ys.min()-pa),min(ID.shape[0],ys.max()+pa+1),max(0,xs.min()-pa),min(ID.shape[1],xs.max()+pa+1);z=ID[y0:y1,x0:x1]
            if q.half is None:wt=np.repeat((np.cos((.5-(np.arange(y0,y1)+.5)/H)*math.pi)*(2*math.pi/W)*(math.pi/H)*R*R)[:,None],x1-x0,1)
            else:wt=np.full(z.shape,1/q.d**2)
            m=z==i;d=obj[i]-(wt*m).sum()
            if abs(d)/obj[i]<.0025:
                continue
            if d>0:
                dt=cv2.distanceTransform((~m).astype(np.uint8),cv2.DIST_L2,5);ok=(~m)&(z<len(KS))&(z>=0);ok&=(obj[np.clip(z,0,K-1)]>1.5*obj[i])|(er[np.clip(z,0,K-1)]>.003);py,px=np.nonzero(ok&(dt<pa));o=np.argsort(dt[py,px],kind='stable');c=np.cumsum(wt[py[o],px[o]]);n_=np.searchsorted(c,d);z[py[o[:n_]],px[o[:n_]]]=i
            else:
                ot=(z>=0)&(z<len(KS))&(~m);big=np.where(ot,obj[np.clip(z,0,K-1)],0);dt,lb=cv2.distanceTransformWithLabels((~ot).astype(np.uint8),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL);lu=np.zeros(lb.max()+1,np.int16);lu[lb[ot]]=z[ot];py,px=np.nonzero(m);o=np.argsort(dt[py,px],kind='stable');c=np.cumsum(wt[py[o],px[o]]);n_=np.searchsorted(c,-d);z[py[o[:n_]],px[o[:n_]]]=lu[lb[py[o[:n_]],px[o[:n_]]]]
            if ro:q.ID[:]=np.roll(ID,-ro,1)
            if q.half is not None: # las imágenes más gruesas copian la fina
                for q2 in RA:
                    if q2 is q or(q2.half is not None and q2.half<q.half):continue
                    t2=int(q.half*q2.d)+3;cy,cx=(H//2,W//2) if q2.half is None else (1024,1024);t2=min(t2,cy);gy,gx=np.mgrid[cy-t2:cy+t2,cx-t2:cx+t2];ux,uy=q.pix(q2.dirs(gy,gx));ux=np.round(ux).astype(int);uy=np.round(uy).astype(int);w2=(ux>4)&(uy>4)&(ux<2043)&(uy<2043);q2.ID[gy[w2],gx[w2]]=q.ID[uy[w2],ux[w2]]
    ar=mide();ar[len(KS):]=mm
    for q,(k,h,j) in enumerate(MIC):pass
    er=(ar-obj)/obj;npx=np.array([ar[i]*RA[med[i]].d**2 for i in range(K)])
    # vecindad
    ID=ra.ID;ad={}
    for a,b in((ID,np.roll(ID,1,1)),(ID[1:],ID[:-1])):
        m=(a!=b);u,c=np.unique((a[m].astype(np.int64)+1)*1000+b[m]+1,return_counts=True)
        for x,y in zip(u,c):i,j_=divmod(int(x),1000);ad[(i-1,j_-1)]=ad.get((i-1,j_-1),0)+int(y);ad[(j_-1,i-1)]=ad.get((j_-1,i-1),0)+int(y)
    lleno=ar.sum()/(4*math.pi*R*R);print('AREA err max %.4f'%np.abs(er).max(),ALL[int(np.abs(er).argmax())],'medio %.5f'%np.abs(er).mean(),'n',K,'lleno',round(lleno,4),'huecos sueltos',hu,flush=True)
    # ---- pintar
    base=cv2.imread(f'base/{mu}.jpg').astype(np.float32);IM=[base]
    for i,q in enumerate(RA[1:]):
        yy,xx=np.mgrid[0:2048,0:2048];D=q.dirs(yy,xx);px,py=ra.pix(D);b=cv2.remap(cv2.GaussianBlur(base,(0,0),1.5),px.astype(np.float32),py.astype(np.float32),cv2.INTER_CUBIC);rg=np.random.default_rng(50+i);h=np.zeros((2048,2048),np.float32)
        for f,a in((8,1.),(16,.55),(32,.3),(64,.17),(128,.1),(256,.06)):h+=a*cv2.resize(rg.random((f,f)).astype(np.float32),(2048,2048),interpolation=cv2.INTER_CUBIC)*26
        for _ in range(420):
            rr=14*(150/14)**(rg.random()**2.4);cx,cy=rg.random(2)*2048;a=int(rr*1.8);y0,y1,x0,x1=max(0,int(cy)-a),min(2048,int(cy)+a),max(0,int(cx)-a),min(2048,int(cx)+a);gy,gx=np.mgrid[y0:y1,x0:x1];d=np.hypot(gx-cx,gy-cy)/rr;h[y0:y1,x0:x1]+=(np.where(d<1,(d*d-1)*.9+.3*d**6,.3*np.exp(-(d-1)*5))*np.clip((1.75-d)*4,0,1)*rr*.16).astype(np.float32)
        g_=np.minimum(np.minimum(np.arange(2048),2047-np.arange(2048))[None],np.minimum(np.arange(2048),2047-np.arange(2048))[:,None])/2048.;g_=np.clip((g_-.012)/.22,0,1).astype(np.float32);g_=g_*g_*(3-2*g_)*dict(europa=.45,mars=.75).get(mu,1.);IM.append(b*(1+g_*(np.clip(1-(cv2.Sobel(h,cv2.CV_32F,1,0)+cv2.Sobel(h,cv2.CV_32F,0,1))/8*.55,.5,1.5)-1))[...,None])
    os.makedirs('s',exist_ok=True)
    for i_,I_ in enumerate(IM[1:]):cv2.imwrite(f's/{n}_p{i_}_b.jpg',np.clip(I_,0,255).astype(np.uint8),[1,90])
    IDX=[]
    for q in RA:o=np.argsort(q.ID.ravel(),kind='stable');c=np.searchsorted(q.ID.ravel()[o],np.arange(K+1));IDX.append((o,c))
    ME=[]
    for i,k in enumerate(ALL):
        q=RA[med[i]];o,c=IDX[med[i]];p=o[c[i]:c[i+1]]
        if len(p)==0:q=RA[0];o,c=IDX[0];p=o[c[i]:c[i+1]]
        if len(p)==0:print('SIN PIXEL',k);continue
        B=B0[k];D=q.dirs(p//q.w,p%q.w);x,y=loc(D,B,R);b=[x.min(),x.max(),y.min(),y.max()];cen=D.mean(0);cen/=np.linalg.norm(cen);L=max(b[1]-b[0],b[3]-b[2],math.sqrt(obj[i]));e=min(1500/L,max(q.d*1.15,40/L));m=5/e;w_,h_=int((b[1]-b[0]+2*m)*e)+2,int((b[3]-b[2]+2*m)*e)+2;X,Y=np.meshgrid(b[0]-m+(np.arange(w_)+.5)/e,b[3]+m-(np.arange(h_)+.5)/e);N=dire(X,Y,B,R);px,py=q.pix(N);px=np.round(px).astype(int);py=np.clip(np.round(py).astype(int),0,q.h-1);fu=(px<0)|(px>=q.w);px=px%q.w if q.half is None else np.clip(px,0,q.w-1);a=(q.ID[py,px]==i).astype(np.uint8)*255
        if a.max()==0:a[h_//2-1:h_//2+2,w_//2-1:w_//2+2]=255
        a=cv2.GaussianBlur(a,(0,0),.8 if q.half is None else 2.2);G_=marco(ll(*S[k]['ll']));ek=S[k]['e'];g=dire(X/ek,Y/ek,G_,6371.);lo,la=np.degrees(np.arctan2(g[...,1],g[...,0])),np.degrees(np.arcsin(np.clip(g[...,2],-1,1)));s_=cv2.remap(SR,((lo+180)/360*WG-.5).astype(np.float32),((90-la)/180*HG-.5).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        f=bandera(k.lower());xs,ys=np.percentile(x,[.6,99.4]),np.percentile(y,[.6,99.4]);bw,bh=max((xs[1]-xs[0])*e,4),max((ys[1]-ys[0])*e,4);z=max(bw/f.shape[1],bh/f.shape[0]);fx,fy=xs.mean(),ys.mean();F=cv2.remap(cv2.GaussianBlur(f,(0,0),max(.1,.45/z)),((X-fx)*e/z+f.shape[1]/2).astype(np.float32),((fy-Y)*e/z+f.shape[0]/2).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
        Le=L*e;sg=max(3,Le/38);lb=cv2.GaussianBlur(s_,(0,0),sg);rl=np.clip(((s_+.10)/(lb+.10)-1)*1.75,-.42,.42);bi=cv2.GaussianBlur(a,(0,0),max(1.6,min(Le*.0075,9))).astype(np.float32)/255;BB=.72+.28*np.clip((bi-.48)/.45,0,1);dy=np.roll(bi,-2,0)-np.roll(bi,2,0);dx=np.roll(bi,-2,1)-np.roll(bi,2,1);bv=1+np.clip((dx+dy)*.9,-.25,.45);O=np.clip(np.dstack([F[...,0]*.93+4,F[...,1]*.965+4,F[...,2]])*(1.07*(1+rl)*BB*bv)[...,None],0,255)
        rb=(3. if Le>420 else 2.2 if Le>140 else 1.4 if Le>50 else .8);dt=cv2.distanceTransform((a>127).astype(np.uint8),cv2.DIST_L2,5);ed=np.clip(dt-rb+.5,0,1)[...,None];O=O*ed+np.array([24,14,12])*(1-ed);O=O.astype(np.float32)
        for q2,I,(o2,c2) in zip(RA,IM,IDX):
            pp=o2[c2[i]:c2[i+1]]
            if not len(pp):continue
            for u in range(0,len(pp),4000000):
                p2=pp[u:u+4000000];x2,y2=loc(q2.dirs(p2//q2.w,p2%q2.w),B,R);n_=len(p2);wd=4096;pad=(-n_)%wd;mxx=np.pad((x2-b[0]+m)*e-.5,(0,pad)).astype(np.float32).reshape(-1,wd);myy=np.pad((b[3]+m-y2)*e-.5,(0,pad)).astype(np.float32).reshape(-1,wd);src=O if e<=q2.d*1.6 else cv2.GaussianBlur(O,(0,0),e/q2.d*.42);I.reshape(-1,3)[p2]=cv2.remap(src,mxx,myy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).reshape(-1,3)[:n_]
        # cara: centro del mayor círculo interior, con querencia al centro
        dt=cv2.distanceTransform(np.pad((a>127).astype(np.uint8),1),cv2.DIST_L2,5)[1:-1,1:-1];yy,xx=np.mgrid[0:h_,0:w_];mxd=dt.max();cc=dt-.10*np.hypot(xx-w_/2,yy-h_/2)*(mxd/max(w_,h_));iy,ix=np.unravel_index(cc.argmax(),cc.shape);car=N[iy,ix]
        ng=int(np.clip(L/(2*math.pi*R)*170,(13 if peq else 8) if L/R<.12 else 14,54));g=L*1.0001/ng;nx_,ny_=int(math.ceil((b[1]-b[0])/g)),int(math.ceil((b[3]-b[2])/g));nx_,ny_=max(nx_,1),max(ny_,1);gx=b[0]+(np.arange(nx_)+.5)*g;gy=b[3]-(np.arange(ny_)+.5)*g;gx,gy=np.meshgrid(gx,gy);ax=((gx-b[0]+m)*e-.5).astype(np.float32);ay=((b[3]+m-gy)*e-.5).astype(np.float32);cob=cv2.remap(cv2.blur(a,(max(1,int(g*e)),)*2),ax,ay,cv2.INTER_LINEAR);mk=cob>105
        if not mk.any():mk[:]=True
        cf=cv2.remap(cv2.blur(np.clip(F*1.02,0,255),(max(1,int(g*e*.8)),)*2),ax,ay,cv2.INTER_LINEAR);ME.append(dict(k=k,j=ST[i] if i<len(KS) else MIC[i-len(KS)][2],mic=i>=len(KS),id=i+1,B=B.astype(np.float32),cara=car,rc=float(mxd/e),cen=cen,L=float(L),a=float(obj[i]),ar=float(ar[i]),g=float(g),x0=float(b[0]),y1=float(b[3]),spr=np.dstack([np.clip(cf,0,255).astype(np.uint8),mk.astype(np.uint8)*255]),h=ALL.index(MIC[i-len(KS)][1]) if i>=len(KS) else -1))
    os.makedirs('s',exist_ok=True)
    for q,I,sx in zip(RA,IM,['']+[f'_p{i}' for i in range(9)]):
        o=np.clip(I,0,255).astype(np.uint8);cv2.imwrite(f's/{n}{sx}.jpg',o,[1,92]);cv2.imwrite(f's/{n}{sx}_id.png',(q.ID+1).astype(np.uint8))
        if sx=='':cv2.imwrite(f's/{n}_v.jpg',cv2.resize(o,(2048,1024),interpolation=cv2.INTER_AREA),[1,88])
    pickle.dump(dict(m=mu,R=R,P=ME,ad=ad,half=[q.half for q in RA[1:]],lleno=lleno,hu=hu),open(f's/{n}_m.pkl','wb'))
    json.dump(dict(n=n,paises=K,lleno=lleno,err_max=float(np.abs(er).max()),err_medio=float(np.abs(er).mean()),err={k:[round(float(e)*100,3),int(p)] for k,e,p in zip(ALL,er,npx)},huecos=hu,solape=0),open(f's/{n}_med.json','w'));print('hecho',n,round(time.time()-t0),flush=True)
main(sys.argv[1])
