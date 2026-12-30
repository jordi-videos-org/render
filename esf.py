# encaje de paises sobre ESFERA a tamaño real (LAEA centrada en cada pieza = igual area)
import numpy as np,pickle,math,sys,cv2,json,time
from shapely import affinity as af
import os
FR=float(os.environ.get('FR','1'))
RK=dict(moon=1737.4,pluto=1188.3,mercury=2439.7,titan=2574.7,mars=3389.5,venus=6051.8)
Z=pickle.load(open('piezas.pkl','rb'));polis=lambda g:sorted(g.geoms if hasattr(g,'geoms') else [g],key=lambda q:-q.area)
def puntos(k,res):
    g=Z[k]['g'];b=g.bounds;w=int((b[2]-b[0])/res)+3;h=int((b[3]-b[1])/res)+3;m=np.zeros((h,w),np.uint8)
    for q in polis(g):
        L=[np.round(np.stack([(np.array(r.coords)[:,0]-b[0])/res+1,(b[3]-np.array(r.coords)[:,1])/res+1],1)*16).astype(np.int32) for r in[q.exterior,*q.interiors]];cv2.fillPoly(m,L[:1],1,shift=4)
        if len(L)>1:cv2.fillPoly(m,L[1:],0,shift=4)
    y,x=np.nonzero(m);P=np.stack([b[0]+(x-1)*res,b[3]-(y-1)*res],1)
    if not len(P):P=np.zeros((1,2))
    e=(m-cv2.erode(m,np.ones((3,3),np.uint8)))[y,x]>0 if len(x) else np.ones(1,bool);return P.astype(np.float32),e
def esf(P,R):
    r=np.hypot(P[:,0],P[:,1])+1e-6;s=np.minimum(r/(2*R),.9999);c=2*np.arcsin(s);k=np.sin(c)/r;return np.stack([P[:,0]*k,P[:,1]*k,np.cos(c)],1).astype(np.float32)
def base(C,q):
    t=C;e=np.stack([-t[:,1],t[:,0],0*t[:,0]],1);n=np.linalg.norm(e,axis=1,keepdims=True);e=np.where(n<1e-4,[1.,0,0],e/np.maximum(n,1e-6));N=np.cross(t,e);a=np.radians(q)[:,None];return np.stack([e*np.cos(a)+N*np.sin(a),N*np.cos(a)-e*np.sin(a),t],2).astype(np.float32) # columnas x,y,z
def fib(n,sd=0):
    i=np.arange(n)+.5;z=1-2*i/n;p=math.pi*(1+5**.5)*i+sd;r=np.sqrt(1-z*z);return np.stack([r*np.cos(p),r*np.sin(p),z],1).astype(np.float32)
class Mundo:
    def __init__(s,m,res,sd=0):
        res=res*FR;s.R=RK[m];s.res=res;s.nx=int(2*math.pi*s.R/res);s.ny=int(2*s.R/res);s.o=np.zeros((s.ny,s.nx),bool);s.rng=np.random.default_rng(sd);s.pos={};s.A=4*math.pi*s.R**2
    def idx(s,N):x=((np.arctan2(N[...,1],N[...,0])/(2*np.pi)+.5)*s.nx).astype(np.int32)%s.nx;y=np.clip(((1-N[...,2])*.5*s.ny).astype(np.int32),0,s.ny-1);return y,x
    def pon(s,k,B):
        P,_=puntos(k,s.res*.5);y,x=s.idx(esf(P,s.R)@B.T);s.o[y,x]=True
    def mete(s,k,cand=None):
        P,e=puntos(k,s.res);V=esf(P,s.R);n=len(V);a=Z[k]['a'];per=np.pad(s.o,((2,2),(0,0)));d=cv2.dilate(np.hstack([s.o[:,-3:],s.o,s.o[:,:3]]).astype(np.uint8),np.ones((5,5),np.uint8))[:,3:-3].astype(np.float32)-s.o
        nc=int(np.clip(s.A/max(a,s.res**2*6)*9,900,6000));C=fib(nc,s.rng.random()*6);y,x=s.idx(C);C=C[~s.o[y,x]]
        if len(C)==0:return False
        Q=range(0,360,15) if a>3e5 else range(0,360,30) if a>8*s.res**2 else [0]
        # criba con pocos puntos
        su=V[s.rng.choice(n,min(n,40),False)];ed=V[e];ed=ed[s.rng.choice(len(ed),min(len(ed),160),False)];best=None
        for q in Q:
            B=base(C,np.full(len(C),q+s.rng.random()*8));y,x=s.idx(np.einsum('cij,pj->cpi',B,su));ok=np.nonzero(~s.o[y,x].any(1))[0]
            if not len(ok):continue
            y,x=s.idx(np.einsum('cij,pj->cpi',B[ok],ed));t=d[y,x].mean(1)+s.rng.random(len(ok))*.01;o=ok[np.argsort(-t)][:260];t=np.sort(-t)[:260]*-1
            for j,v in zip(o,t):
                if best is not None and v<=best[0]:break
                y,x=s.idx(V@B[j].T)
                if not s.o[y,x].any():best=(v,B[j]);break
        if best is None:return False
        # empuja hacia el contacto
        v,B=best
        for it in range(3):
            st=s.res*1.5/s.R/(it+1);mv=s.rng.normal(size=(60,3))*st;C2=B[:,2]+mv;C2/=np.linalg.norm(C2,axis=1,keepdims=True);B2=[]
            for c in C2:x_=B[:,0]-c*(c@B[:,0]);x_/=np.linalg.norm(x_);an=s.rng.normal()*.06;y_=np.cross(c,x_);B2.append(np.stack([x_*math.cos(an)+y_*math.sin(an),y_*math.cos(an)-x_*math.sin(an),c],1))
            B2=np.array(B2,np.float32);y,x=s.idx(np.einsum('cij,pj->cpi',B2,ed));t=d[y,x].mean(1)
            for j in np.argsort(-t):
                if t[j]<=v:break
                y,x=s.idx(V@B2[j].T)
                if not s.o[y,x].any():v,B=t[j],B2[j];break
        s.pon(k,B);s.pos[k]=B;return True
OR=sorted(Z,key=lambda k:-Z[k]['a'])
def corre(m,L,res,sd,fijos={}):
    w=Mundo(m,res,sd);no=[]
    for k,B in fijos.items():w.pon(k,B);w.pos[k]=B
    for k in L:
        if k in w.pos:continue
        if not w.mete(k):no.append(k)
    return w,no
if __name__=='__main__':
    n,sd=sys.argv[1],int(sys.argv[2]);t=time.time();F=[k for k in OR if k not in('US2','GL')]
    if n=='moon_big':w,no=corre('moon',['BR','AU']+[k for k in OR if k not in('BR','AU','RU','IN','US','US2','CN')],24,sd)
    elif n=='moon_small':
        lo,hi=150,192;w=None;S=F[::-1]
        while lo<hi:
            mi=(lo+hi+1)//2;v,no_=corre('moon',S[:mi][::-1],24,sd)
            print(mi,len(no_),round(time.time()-t),flush=True)
            if no_:hi=mi-1
            else:lo=mi;w=v
        no=[]
    elif n=='pluto_big':w,no=corre('pluto',[k for k in OR if k!='RU'],16,sd)
    elif n=='mercury_big':w,no=corre('mercury',['RU','CA']+[k for k in OR if k not in('RU','CA')],32,sd)
    elif n=='titan':w,no=corre('titan',OR,34,sd)
    elif n in('mars0','mars1'):w,no=corre('mars',OR,44,sd)
    elif n=='venus':w,no=corre('venus',OR,60,sd)
    c=len([k for k in w.pos if k in F]);r=dict(n=n,sd=sd,pos=w.pos,no=no,cuenta=c,lleno=sum(Z[k]['a']*1e6/1e6 for k in w.pos)/w.A);pickle.dump(r,open(f'sa_{n}_{sd}.pkl','wb'));print(n,sd,'dentro',c,'lleno',round(r['lleno'],3),'fuera',no[:12],round(time.time()-t),'s')
