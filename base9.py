"""base9.py: terreno con color real (Blue Marble) y relieve real. mundo a 30 ppd y un parche por país."""
import sys,json,os,cv2,numpy as np
sys.path.insert(0,'/home/claude/plantilla_mapa');sys.argv=[sys.argv[0]]+sys.argv[1:]
import importlib.util as iu
sp=iu.spec_from_file_location('b',os.path.dirname(os.path.abspath(__file__))+'/base.py');A=sys.argv;sys.argv=['x','nada'];b=iu.module_from_spec(sp);sp.loader.exec_module(b);sys.argv=A
M,IM=b.M,b.IM;D=os.path.dirname(os.path.abspath(__file__))+'/datos/'
NZ=np.random.default_rng(5).standard_normal((1024,1024)).astype(np.float32)
def nz(gx,gy,f):  # ruido suave fijado al globo
    return cv2.remap(NZ,((gx*f)%1024).astype(np.float32),((gy*f)%1024).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_WRAP)
def hace(nom,x0,x1,la0,la1,ppd,q=90):
    W=round((x1-x0)*ppd);y1,y0=M(la1),M(la0);H=round((y1-y0)*ppd);X=x0+(np.arange(W)+.5)/ppd
    mk=np.zeros((H,W),np.uint8);ag=np.zeros((H,W),np.uint8);rio=np.zeros((H,W),np.uint8)
    P=lambda a,o:np.round(np.stack([(a[:,0]+o-x0)*ppd,(y1-M(a[:,1]))*ppd],1)*16).astype(np.int32)
    for o in(0,360,-360):
        if o and x0>=-180 and x1<=180:continue
        T,L=b.anillos('n',(x0-o,la0,x1-o,la1))
        for a in T:cv2.fillPoly(mk,[P(a,o)],255,cv2.LINE_AA,4)
        for a in L:cv2.fillPoly(ag,[P(a,o)],255,cv2.LINE_AA,4)
        if ppd>35:
            for a,r in b.rios((x0-o,la0,x1-o,la1),ppd):
                if r<=7:cv2.polylines(rio,[P(a,o)],False,int(np.clip(230-r*20,70,230)),max(1,round((8-r)*ppd/110*.42)),cv2.LINE_AA,4)
    mk=np.minimum(mk,255-ag);ds=max(1,round(ppd/30));sm=cv2.resize(mk,(W//ds,H//ds),interpolation=cv2.INTER_AREA);dc=cv2.distanceTransform((sm<128).astype(np.uint8),cv2.DIST_L2,5)*(ds/ppd);out=np.zeros((H,W,3),np.uint8)
    B,PAD=700,60
    for r0 in range(0,H,B):
        a,z=max(0,r0-PAD),min(H,r0+B+PAD);Y=y1-(np.arange(a,z)+.5)/ppd;m=mk[a:z].astype(np.float32)/255
        c=b.equi('bmng.jpg',X,Y).astype(np.float32)/255
        w1=((m>.98)&(c[...,0]<np.maximum(c[...,1],c[...,2])+.02)).astype(np.float32);k=2*max(1,round(ppd/15*.8))+1;w1=cv2.erode(w1,np.ones((k,k),np.uint8));nu,de=c*0,m*0
        for s,g in((1,1.),(ppd*.25,.02),(ppd*1.2,.0002)):nu+=cv2.GaussianBlur(c*w1[...,None],(0,0),s)*g;de+=cv2.GaussianBlur(w1,(0,0),s)*g
        t=np.where(w1[...,None]>.5,c,nu/np.maximum(de,1e-7)[...,None])
        t=np.power(np.clip(t,0,1),.66);l=t.mean(2,keepdims=True);t=l+(t-l)*1.38;t*=np.array([.96,1.03,1.02],np.float32)*1.02
        sr=cv2.cvtColor(b.equi('shadedrelief.jpg',X,Y),cv2.COLOR_BGR2GRAY).astype(np.float32)/255
        hp=sr-cv2.GaussianBlur(sr,(0,0),max(1.5,ppd*.22));hp*=cv2.GaussianBlur(np.minimum(w1+.15,1),(0,0),2);hp=np.tanh(hp*4.2)/2.6
        us=c.mean(2);us=(us-cv2.GaussianBlur(us,(0,0),max(1.5,ppd*.12)))*w1
        t*=(1+hp+np.clip(us*2.4,-.2,.2))[...,None]
        gx,gy=np.meshgrid(X*1.,-Y);n=nz(gx,gy,18)*.5+nz(gx+31,gy+7,43)*.35+(nz(gx+3,gy+77,97)*.3 if ppd>60 else 0)
        t*=(1+n*.042)[...,None];t+=(nz(gx+9,gy+13,7)*.012)[...,None]*np.array([-.5,.6,1.],np.float32)
        rr=rio[a:z,:,None].astype(np.float32)/255*.7;t=t*(1-rr)+np.array([.42,.33,.15],np.float32)*rr
        yy=np.clip(np.arange(a,z)//ds,0,len(dc)-1);xx=np.clip(np.arange(W)//ds,0,dc.shape[1]-1);d=cv2.blur(dc[np.ix_(yy,xx)].astype(np.float32),(2*ds+1,)*2)
        ba=c.mean(2);ba=np.where(m>.3,.22,ba);ba=cv2.GaussianBlur(ba,(0,0),max(1,ppd/18));f=np.clip(np.exp(-d/.9)*.62+np.clip(ba/.34,0,1)*.42,0,1)[...,None]
        s=np.array([.23,.105,.028],np.float32)*(1-f)+np.array([.60,.43,.10],np.float32)*f;s=s+np.array([.10,.13,.07],np.float32)*np.exp(-d/.07)[...,None]
        eb=ba-cv2.GaussianBlur(ba,(0,0),max(2,ppd*.2));s*=(1+eb*3+n*.018)[...,None]
        o=t*m[...,None]+s*(1-m[...,None]);o*=1-.25*np.exp(-d/.02)[...,None]*(1-m[...,None])
        out[r0:min(H,r0+B)]=(np.clip(o[r0-a:r0-a+min(B,H-r0)],0,1)*255+.5).astype(np.uint8)
    cv2.imwrite(D+nom+'.jpg',out,[cv2.IMWRITE_JPEG_QUALITY,q]);p=D+'capas.json';J=json.load(open(p)) if os.path.exists(p) else {}
    J[nom]=dict(x0=x0,x1=x1,y0=-y1,y1=-y0,ppd=ppd,w=W,h=H);json.dump(J,open(p,'w'));print(nom,W,H,os.path.getsize(D+nom+'.jpg')//1000,flush=True)
if __name__=='__main__':
    import pickle
    G=pickle.load(open('geo.pkl','rb'));R=json.load(open('rank.json'));C=sorted({c['c'] for x in R.values() for l in x['L'] for c in l});print(len(C))
    if A[1]=='mundo':hace('mundo',-180,180,-60,80,30);sys.exit()
    if A[1]=='rango':
        L=[c['c'] for l in R[A[2]]['L'] for c in l];C=sorted(set(L[max(0,int((int(A[3])/60-.5)/1.373)-1):int(int(A[4])/60/1.373)+2]))
    elif A[1]!='todo':C=A[1].split(',')
    J=json.load(open(D+'capas.json'));json.dump({'mundo':J['mundo']},open(D+'capas.json','w'))
    for k in C:
        q=G[k]['b'];y0,y1=-M(q[3]),-M(q[1]);w,h=q[2]-q[0],y1-y0;vw=min(190,max(w/.66,h/.40*1080/1920,4.3))
        if vw>30:continue
        cx,cy=(q[0]+q[2])/2,(y0+y1)/2;ww=vw*1.4;hh=vw*1920/1080*1.3;ppd=min(250,1080/vw*1.02);la=lambda y:float(IM(-y));hace('p_'+k,cx-ww/2,cx+ww/2,la(cy+hh/2),la(cy-hh/2),ppd,86)
