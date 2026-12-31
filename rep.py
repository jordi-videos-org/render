# reparto tipo puzle en la esfera: cada país = su silueta (campo de distancia) inflada/encogida hasta su área exacta; sin huecos ni solapes
import os,math,pickle,sys,time,json,numpy as np,numba as nb
from scipy.spatial import cKDTree
S=pickle.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'sil.pkl'),'rb'));RK=dict(pluto=1188.3,europa=1560.8,moon=1737.4,mercury=2439.7,titan=2574.7,mars=3389.5)
nb.set_num_threads(int(os.environ.get('NT',os.cpu_count())));ORD=sorted(S,key=lambda k:S[k]['a'])
def marco(C):
    """B columnas este, norte, radial"""
    C=np.asarray(C,float);e=np.stack([-C[...,1],C[...,0],0*C[...,0]],-1);n=np.linalg.norm(e,axis=-1,keepdims=True);e=np.where(n<1e-6,[0.,1.,0.],e/np.maximum(n,1e-9));return np.stack([e,np.cross(C,e),C],-1)
def ll(lo,la):lo,la=np.radians(lo),np.radians(la);return np.stack([np.cos(la)*np.cos(lo),np.cos(la)*np.sin(lo),np.sin(la)],-1)
def rejilla(R,N,ref=None):
    """celdas de igual área (fibonacci); ref=km mínimo -> rejilla graduada alrededor de (0,0)"""
    if ref is None:
        i=np.arange(N)+.5;z=1-2*i/N;p=math.pi*(1+5**.5)*i;r=np.sqrt(1-z*z);X=np.stack([r*np.cos(p),r*np.sin(p),z],1);return X,np.full(N,4*math.pi*R*R/N)
    hm=math.sqrt(4*math.pi*R*R/N);r=0.;P=[];A=[];j=0
    while r<math.pi*R:
        h=float(np.clip(r/34,ref,hm));r1=min(r+h,math.pi*R);c=(r+r1)/2;a=2*math.pi*R*R*(math.cos(r/R)-math.cos(r1/R));n=max(1,int(round(a/h**2)));t=(np.arange(n)+(j*.618)%1)/n*2*math.pi;s=math.sin(c/R);P.append(np.stack([np.full(n,math.cos(c/R)),s*np.cos(t),s*np.sin(t)],1));A.append(np.full(n,a/n));r=r1;j+=1
    return np.concatenate(P),np.concatenate(A)
@nb.njit(parallel=True,fastmath=True,cache=True)
def costes(X,B,F,half,sc,R,lim,cl,w,C,I):
    K=len(B);n=F.shape[1];M=C.shape[1]
    for i in nb.prange(len(X)):
        for m in range(M):C[i,m]=1e9;I[i,m]=-1
        for k in range(K):
            vz=X[i,0]*B[k,0,2]+X[i,1]*B[k,1,2]+X[i,2]*B[k,2,2]
            if vz<cl[k]:continue
            vx=X[i,0]*B[k,0,0]+X[i,1]*B[k,1,0]+X[i,2]*B[k,2,0];vy=X[i,0]*B[k,0,1]+X[i,1]*B[k,1,1]+X[i,2]*B[k,2,1]
            s=math.sqrt(vx*vx+vy*vy);c=math.atan2(s,vz);q=c*R/s if s>1e-9 else R
            x=vx*q;y=vy*q;h=half[k]
            u=(min(max(x,-h*.995),h*.995)/h+1)*.5*n-.5;v=(min(max(y,-h*.995),h*.995)/h+1)*.5*n-.5;ex=max(abs(x)-h,0.);ey=max(abs(y)-h,0.)
            a=min(max(int(u),0),n-2);b=min(max(int(v),0),n-2);fu=u-a;fv=v-b
            z=(((F[k,b,a]*(1-fu)+F[k,b,a+1]*fu)*(1-fv)+(F[k,b+1,a]*(1-fu)+F[k,b+1,a+1]*fu)*fv)+math.sqrt(ex*ex+ey*ey))*sc[k]
            zz=z-w[k];m=M-1
            if I[i,m]>=0 and C[i,m]-w[I[i,m]]<=zz:continue
            while m>0 and (I[i,m-1]<0 or C[i,m-1]-w[I[i,m-1]]>zz):C[i,m]=C[i,m-1];I[i,m]=I[i,m-1];m-=1
            C[i,m]=z;I[i,m]=k
@nb.njit(parallel=True,fastmath=True,cache=True)
def asigna(C,I,w,V,proh,L):
    for i in nb.prange(len(C)):
        b=V[i];j=-1
        for m in range(C.shape[1]):
            k=I[i,m]
            if k<0:break
            v=C[i,m]-w[k]
            if v<b and proh[i]!=k:b=v;j=k
        L[i]=j
@nb.njit(cache=True)
def areas(L,A,K):
    o=np.zeros(K)
    for i in range(len(L)):
        if L[i]>=0:o[L[i]]+=A[i]
    return o
@nb.njit(cache=True)
def comp(L,V):
    n=len(L);c=np.full(n,-1,np.int32);q=np.empty(n,np.int32);j=0
    for i in range(n):
        if c[i]>=0:continue
        h=0;t=1;q[0]=i;c[i]=j
        while h<t:
            a=q[h];h+=1
            for b in V[a]:
                if c[b]<0 and L[b]==L[a]:c[b]=j;q[t]=b;t+=1
        j+=1
    return c,j
@nb.njit(cache=True)
def empuje(C,I,L,A,sc,s,P,K):
    o=np.zeros((K,3));z=np.zeros(K)
    for i in range(len(L)):
        k=L[i]
        if k<0:continue
        z[k]+=A[i]
        for m in range(C.shape[1]):
            j=I[i,m]
            if j<0:break
            if j==k or C[i,m]>=0 or s[j]<s[k]*1.15:continue
            d=min(-C[i,m]/sc[j]/s[k],1.)*A[i];p=P[k,0]*P[j,0]+P[k,1]*P[j,1]+P[k,2]*P[j,2];v0=P[k,0]*p-P[j,0];v1=P[k,1]*p-P[j,1];v2=P[k,2]*p-P[j,2];n=math.sqrt(v0*v0+v1*v1+v2*v2)+1e-9;o[k,0]+=d*v0/n;o[k,1]+=d*v1/n;o[k,2]+=d*v2/n
    for k in range(K):
        for q in range(3):o[k,q]/=max(z[k],1e-9)
    return o
def resuelve(X,A,R,ks,C0,rot,void,itr=70,eta=.45,q=.75,fijo=0.,ver=1,movil=1.,nom=''):
    """X celdas libres, A áreas km2; ks países, C0 centros; void=(coste por celda) o None. Devuelve dict"""
    K=len(ks);a=np.array([S[k]['a'] for k in ks]);s=np.sqrt(a);F=np.stack([S[k]['f'] for k in ks]);half=np.array([S[k]['half'] for k in ks]);rm=np.array([S[k]['rm'] for k in ks]);sc=(1/s**q)*(np.median(s)**(q-1));P=np.array(C0,float);rot=np.array(rot,float);ro0=rot.copy();lim=rm+2.6*s+1
    lim=np.minimum(np.maximum(lim,0),math.pi*R*1.01);w=np.zeros(K);cost=np.empty((len(X),min(K,14)),np.float32);Ic=np.empty((len(X),min(K,14)),np.int16);cl=np.cos(np.minimum(lim/R,math.pi))-1e-6;L=np.empty(len(X),np.int32);nada=np.full(len(X),-9,np.int32);V=(void if void is not None else np.full(len(X),1e9)).astype(np.float32)
    kd=cKDTree(X);_,Vz=kd.query(X,7);Vz=Vz[:,1:].astype(np.int32);X32=X.astype(np.float64)
    def base():
        B=marco(P);c,s_=np.cos(rot),np.sin(rot);E=B.copy();E[:,:,0]=B[:,:,0]*c[:,None]+B[:,:,1]*s_[:,None];E[:,:,1]=B[:,:,1]*c[:,None]-B[:,:,0]*s_[:,None];return E
    def dual(n,proh,g=.55,tol=.002):
        nonlocal w
        e=9
        for j in range(n):
            asigna(cost,Ic,w,V,proh,L);ar=areas(L,A,K);d=(a-ar)/a;e=np.abs(d).max()
            if e<tol:break
            w+=np.clip(d*g,-.25,.25)*(s*sc)*.5*(1 if j<n*.6 else .6)
        if void is None:w-=w.mean()
        return ar,e
    t0=time.time()
    for it in range(itr):
        B=base();costes(X32,B,F,half,sc,R,lim,cl,w,cost,Ic);ar,e=dual(14 if it<itr-1 else 200,nada)
        if it==itr-1:break
        # Lloyd: la silueta se va al centro de lo que le ha tocado y gira a donde mejor casa
        b=np.nonzero(L>=0)[0];lb=L[b];x=X[b];Bb=B[lb];v=np.einsum('ij,ijk->ik',x,Bb);sn=np.hypot(v[:,0],v[:,1]);an=np.arctan2(sn,v[:,2]);f=an/np.maximum(sn,1e-9);u=v[:,0]*f*R;vv=v[:,1]*f*R;W=A[b];m=np.maximum(np.bincount(lb,W,K),1e-9);mu=np.bincount(lb,W*u,K)/m;mv=np.bincount(lb,W*vv,K)/m
        ed=eta*movil*(1-.5*it/itr);d=np.hypot(mu,mv);k_=np.minimum(1,.5*s/np.maximum(d,1e-9))*ed;st=(B[:,:,0]*(mu*k_)[:,None]+B[:,:,1]*(mv*k_)[:,None])/R
        if it%3==2:
            best=None
            for dr in(-.07,0,.07):
                r_=np.cos(dr),np.sin(dr);uu=u*r_[0]+vv*r_[1];v2=vv*r_[0]-u*r_[1];n=F.shape[1];h=half[lb];iu=np.clip(((uu/h+1)*.5*n).astype(int),0,n-1);iv=np.clip(((v2/h+1)*.5*n).astype(int),0,n-1);z=np.bincount(lb,W*np.maximum(F[lb,iv,iu],0),K)/m/s+abs(dr)*0
                z=z+.25*np.maximum(0,np.abs(rot+dr-ro0)-.45);best=(z,np.full(K,dr)) if best is None else (np.minimum(z,best[0]),np.where(z<best[0]-1e-5,dr,best[1]))
            rot+=best[1]
        if it<itr*.85 and '_peq' not in nom:
            for k in np.nonzero(ar<.35*a)[0]:q=np.atleast_1d(kd.query(P[k],min(len(X),1+int(a[k]/A[0]*1.2)))[1]);P[k]=X[q].mean(0);st[k]=0;w[k]=np.median(w)+.3*s[k]*sc[k]
        st=st+empuje(cost,Ic,L,A,sc,s,P,K)*(s/R*.55*(1 if it<itr*.75 else .35))[:,None];P=P+st;P/=np.linalg.norm(P,axis=1,keepdims=True)
    # contigüidad: trozos sueltos prohibidos para su dueño, y a reajustar áreas
    proh=nada.copy()
    for r in range(40):
        c,nc=comp(L,Vz);ta=np.bincount(c,A,nc);due=np.full(nc,-1);due[c]=L;ma=np.zeros(K+1);np.maximum.at(ma,due,ta);mal=(due>=0)&(ta<ma[due]);malc=mal[c]
        if not malc.any():break
        proh[malc]=L[malc];ar,e=dual(60,proh,.4)
    ar,e=dual(400,proh,.25,.0015);c,nc=comp(L,Vz)
    if ver:print(nom,'K',K,'err max %.4f'%np.abs((ar-a)/a).max(),'medio %.5f'%np.abs((ar-a)/a).mean(),'huecos',int(np.sum(np.bincount(c[L<0])>0)) if (L<0).any() else 0,'trozos',nc-(1 if (L<0).any() else 0)-K,'t',round(time.time()-t0,1),flush=True)
    return dict(ks=list(ks),P=P,rot=rot,B=base(),w=w.copy(),sc=sc,lim=lim,L=L.copy(),proh=proh,ar=ar)
def orden_espiral(ks,R,giro=0.):
    a=np.array([S[k]['a'] for k in ks]);d=np.sqrt(a);ac=np.cumsum(a);C=[];th=giro
    for i in range(len(ks)):
        # anillo: el país se apoya en el borde de lo ya puesto
        m=ac[i]-a[i]*.5;ang=math.acos(max(-1,1-m/(2*math.pi*R*R)));
        if i==0:ang=0
        circ=max(2*math.pi*R*math.sin(ang),1e-9)
        if i:th+=min(2.4,(d[i]+d[i-1])/2/circ*2*math.pi*1.02)
        C.append([math.cos(ang),math.sin(ang)*math.cos(th),math.sin(ang)*math.sin(th)])
    return np.array(C)
def hasta(R,ks):
    s=0;o=[]
    for k in ks:
        if s+S[k]['a']>4*math.pi*R*R:break
        s+=S[k]['a'];o.append(k)
    return o,s

def ruido3(X,sd=0):
    r=np.random.default_rng(sd);o=np.zeros(len(X))
    for f,a in((2.2,1.),(4.5,.6),(9.,.35)):
        for j in range(3):d=r.normal(size=3);d/=np.linalg.norm(d);o+=a*np.sin(X@d*f+r.random()*6.28)
    return o/3.4
def vacio(X,v):
    """coste de quedar vacío: crece hacia el centro de la zona; v=dict(c,sm,R,b,am,sd)"""
    return -(np.arccos(np.clip(X@np.array(v['c']),-1,1))*v['R']+v['am']*v['sm']*ruido3(X,v['sd']))/v['sm']*v['b']
def pequeno(m,N,itr):
    R=RK[m];ks,tot=hasta(R,ORD);X,A=rejilla(R,N,.045);A=A*(4*math.pi*R*R/A.sum());C0=orden_espiral(ks,R);sm=math.sqrt(S[ks[-1]]['a']);v=dict(c=[1.,0,0],sm=sm,R=R,b=3.,am=.10,sd=3,k0=0.)
    r=resuelve(X,A,R,ks,C0,np.zeros(len(ks)),vacio(X,v),itr=itr,q=.85,nom=m+'_peq');r['v']=v;r['X']=X;r['Lg']=r.pop('L');r['A']=A
    return dict(R=R,m=m,et=[r],micro=[])
E_C=dict(EU=(52,20),AS=(32,82),AF=(3,20),NA=(45,-95),SA=(-16,-60),OC=(-25,135))
def centro_etapa(X,A,libre,a,R,VZ,ocup,sd):
    """dónde poner la etapa: la mancha nueva pega con lo ya puesto y deja el hueco final lo más redondo posible"""
    rng=np.random.default_rng(sd);can=rejilla(1,500)[0];best=None;Xl=X[libre];Al=A[libre];il=np.nonzero(libre)[0]
    for c in can:
        d=Xl@c;o=np.argsort(-d);z=np.cumsum(Al[o]);n=np.searchsorted(z,a);s=il[o[:n]];U=ocup.copy();U[s]=True;per=(U[VZ]!=U[:,None]).sum();ine=1-(Xl[o[:n]]@c).mean();q=per/300/math.sqrt(len(X)/40000)+ine*7
        if best is None or q<best[0]:best=(q,c)
    return best[1]
def etapa(X,A,R,libre,ks,c,cE,VZ,itr,sd,N,llena,nom,hosts):
    """una tanda: países ks alrededor de c, colocados como en el mapa real visto desde cE"""
    un=4*math.pi*R*R/N;gr=[k for k in ks if S[k]['a']>=45*un];mi=[k for k in ks if S[k]['a']<45*un];G=ll(*np.array([S[k]['ll'] for k in ks]).T);Gi=dict(zip(ks,G));mic=[]
    ext={k:0. for k in gr}
    if not gr:gr,mi=[ks[-1]],ks[:-1];ext={gr[0]:0.}
    for k in mi:h=max(gr,key=lambda g:float(Gi[g]@Gi[k])-(1 if S[g]['a']<8*S[k]['a'] else 0)-(ext[g]>.12*S[g]['a']));ext[h]+=S[k]['a'];mic.append((k,h))
    ce=ll(cE[1],cE[0]);Bc=marco(ce);Bt=marco(np.array(c));Xl=X[libre];Al=A[libre];D=np.arccos(np.clip(Xl@c,-1,1));o=np.argsort(D);ca=np.cumsum(Al[o]);dk=np.array([math.acos(np.clip(Gi[k]@ce,-1,1)) for k in gr]);a=np.array([S[k]['a']+ext[k] for k in gr]);od=np.argsort(dk);cu=np.zeros(len(gr));z=0
    for i in od:cu[i]=z+a[i]*.5;z+=a[i]
    P=[];ro=[]
    for i,k in enumerate(gr):
        l=Gi[k]@Bc;be=math.atan2(l[1],l[0]);r=D[o[min(len(o)-1,np.searchsorted(ca,cu[i]))]];r=min(r,dk[i]*6371/R*1.15) if not llena else r;t=Bt@np.array([math.sin(r)*math.cos(be),math.sin(r)*math.sin(be),math.cos(r)]);P.append(t)
        # norte local: el mismo ángulo respecto al rayo que sale del centro
        def ang(B0,p,b):q=marco(p);v=-(B0@np.array([math.cos(b),math.sin(b),0])*0)+0;return 0.
        def ray(ct,p):v=p*float(p@ct)-ct;v=v/(np.linalg.norm(v)+1e-9);M=marco(p);return math.atan2(v@M[:,1],v@M[:,0])
        d_=ray(np.array(c),t)-ray(ce,Gi[k]);d_=(d_+math.pi)%(2*math.pi)-math.pi;ro.append(float(np.clip(d_,-.5,.5)))
    sm=math.sqrt(np.median(a));v=dict(c=list(map(float,c)),sm=sm,R=R,b=float(os.environ.get('BB','2'))*(sm/math.sqrt(max(a)))**.85 if nom[:2] in('a1','e1','e3') else 3. if nom[:2]!='p2' else 1.6,am=.10 if nom[:2] in('a1','e1','e3') else .10,sd=sd,k0=0.)
    ar0={k:S[k]['a'] for k in gr}
    for k in gr:S[k]['a']=ar0[k]+ext[k]
    r=resuelve(Xl,Al,R,gr,P,ro,None if llena else vacio(Xl,v),itr=itr,q=.85,nom=nom)
    for k in gr:S[k]['a']=ar0[k]
    r['v']=None if llena else v;r['X']=Xl;r['A']=Al;r['Lg']=r.pop('L');r['ext']=ext;return r,mic
def cabe(R,conts,saca=()):
    """por continente, cuántos caben como máximo con lo que queda (de menor a mayor)"""
    s=0;o=[]
    for c in conts:
        t=[]
        for k in [k for k in ORD if S[k]['con']==c]:
            if s+S[k]['a']>4*math.pi*R*R:break
            s+=S[k]['a'];t.append(k)
        o.append(t)
    return o,s
def grupo(m,G,cE,N,itr,nom):
    R=RK[m];X,A=rejilla(R,N);_,VZ=cKDTree(X).query(X,7);VZ=VZ[:,1:];libre=np.ones(N,bool);T=4*math.pi*R*R;et=[];mi=[];tot=0
    for j,(ks,ce) in enumerate(zip(G,cE)):
        a=sum(S[k]['a'] for k in ks);tot+=a;ks=sorted(ks,key=lambda k:S[k]['a']);llena=(T-tot)<T*.0012;c=np.array([1.,0,0]) if j==0 else centro_etapa(X,A,libre,a,R,VZ,~libre,j);r,q=etapa(X,A,R,libre,ks,c,ce,VZ,itr,j+1,N,llena,f'{nom}/{j}',None);r['il']=np.nonzero(libre)[0];libre[r['il'][r['Lg']>=0]]=False;et.append(r);mi.append(q);print('  lleno',round(tot/T,4),flush=True)
    return dict(R=R,m=m,et=et,micro=mi)
def planes():
    q=lambda m,*c:(m,cabe(RK[m],c)[0],[E_C[x] for x in c]);sr=[k for k in ORD if S[k]['con']=='EU' and k!='RU']
    return dict(h=('moon',[['RU'],['CA'],['CN']],[(65,95),(60,-100),(36,104)]),p1=q('pluto','SA'),p2=q('pluto','EU','AF'),m1=q('moon','AS','EU','OC'),y1=q('mercury','AF','SA','NA'),t1=q('titan','AS','EU','AF'),a1=q('mars','EU','NA','AS'),e1=q('europa','EU'),e2=q('europa','AF'),e3=q('europa','NA'),y3=('mercury',[ORD[::-1][:10]],[(50,90)]))
if __name__=='__main__':
    n=sys.argv[1];N=int(os.environ.get('N','150000'));it=int(os.environ.get('IT','60'));PL=planes()
    if n=='lista':
        for k,(m,g,_) in PL.items():print(k,m,[len(x) for x in g],round(sum(S[c]['a'] for x in g for c in x)/(4*math.pi*RK[m]**2),4),[x[-1] for x in g])
        for m in RK:g,t=hasta(RK[m],ORD);print(m,len(g),round(t/(4*math.pi*RK[m]**2),4))
        sys.exit()
    r=pequeno(n[2:],N,it) if n[:2]=='s_' else grupo(*PL[n],N,it,n);pickle.dump(r,open(f'{n}.pkl','wb'))
