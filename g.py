import os; os.environ.setdefault('OPENCV_IO_MAX_IMAGE_PIXELS',str(2**40))
import ctypes as C,numpy as np,cv2,json,pickle,math,sys,functools
import cairocffi as ca
W,H=(2560,1440) if os.environ.get('RES','1440')=='1440' else (1920,1080); Z=H/1080; FPS=60; FOCO=1568.*Z; SS=int(os.environ.get('SS','4')); rad,deg=math.radians,math.degrees
fp=C.POINTER(C.c_float); up=C.POINTER(C.c_uint8); dp=C.POINTER(C.c_double); cf=C.c_float
L=C.CDLL('./m.so'); u8=lambda a:a.ctypes.data_as(up); f4=lambda a:a.ctypes.data_as(fp); f8=lambda a:a.ctypes.data_as(dp); K=[]
G=pickle.load(open('geo2.pkl','rb'))
def altX(X): return np.zeros(len(X),np.float32)
def v3(lo,la): lo,la=np.radians(lo),np.radians(la); return np.stack([np.cos(la)*np.cos(lo),np.cos(la)*np.sin(lo),np.sin(la)],-1)
def lonlat(X): return deg(math.atan2(X[1],X[0])),deg(math.asin(max(-1,min(1,X[2]/np.linalg.norm(X)))))
cl=lambda x,a=0,b=1:min(b,max(a,x)); ss=lambda x:(lambda x:x*x*(3-2*x))(cl(x)); s5=lambda x:(lambda x:x**3*(x*(6*x-15)+10))(cl(x)); eo=lambda x:1-(1-cl(x))**3; ei=lambda x:cl(x)**3
def mue(x,f=2.2,k=5): return 0 if x<=0 else 1-math.exp(-k*x)*math.cos(2*math.pi*f*x)
def marco(lo,la): t=v3(lo,la); e=np.array([-math.sin(rad(lo)),math.cos(rad(lo)),0]); return np.stack([e,np.cross(t,e),t],1)
def rota(c0,c1,giro=0): a=rad(giro); R=np.array([[math.cos(a),-math.sin(a),0],[math.sin(a),math.cos(a),0],[0,0,1]]); return marco(*c1)@R@marco(*c0).T
def slerp(A,B,u): w=math.acos(cl(float(A@B),-1,1)); return A if w<1e-6 else (np.sin((1-np.asarray(u))*w)[...,None]*A+np.sin(np.asarray(u)*w)[...,None]*B)/math.sin(w)
class Cam:
    def __init__(s,lo,la,al,pi=0,he=0,ox=0,oy=0,ro=0,base=0.):
        F=marco(lo,la); t,e,n=F[:,2],F[:,0],F[:,1]; h=n*math.cos(rad(he))+e*math.sin(rad(he)); r=e*math.cos(rad(he))-n*math.sin(rad(he)); p=rad(pi)
        s.f=-(t*math.cos(p))+h*math.sin(p); s.P=t*(1+base)+al*(t*math.cos(p)-h*math.sin(p)); s.u=np.cross(r,s.f); s.r=r
        if ro: a=rad(ro); s.r,s.u=s.r*math.cos(a)+s.u*math.sin(a),s.u*math.cos(a)-s.r*math.sin(a)
        s.ox,s.oy=W/2+ox*Z,H/2+oy*Z; s.d=np.linalg.norm(s.P); s.arr=np.concatenate([s.P,s.r,s.u,s.f]).astype(np.float64); s.al=al; s.T=t; s.px=FOCO/max(al,1e-6)
    def pr(s,X):
        X=np.asarray(X,float); n=np.linalg.norm(X,axis=-1,keepdims=True); N=X/n; c=(N@s.P)/s.d; lim=1/s.d if s.d>1 else 0
        if (n>1.02).any(): hh=n[...,0]; lim2=np.where(hh>1.0001,lim-np.sqrt(np.maximum(0,1-lim*lim))*np.sqrt(np.maximum(0,1-1/hh**2)),lim); 
        else: lim2=lim
        vis=c>lim2-.0008
        if not vis.all():
            pd=s.P/s.d; T=N-(N@pd)[...,None]*pd; T/=np.linalg.norm(T,axis=-1,keepdims=True)+1e-9; Y=(pd*lim+T*math.sqrt(1-lim*lim))*n; X=np.where(vis[...,None],X,Y)
        q=X-s.P; z=np.maximum(q@s.f,1e-4*max(s.al,.01)); return np.stack([(q@s.r)/z*FOCO+s.ox,-(q@s.u)/z*FOCO+s.oy],-1),vis
    def p1(s,X): a,v=s.pr(np.asarray(X)[None]); return a[0],bool(v[0])
LLB=np.zeros((H,W,2),np.float32); SHB=np.zeros((H,W,3),np.float32); 
class Esc: pass
E=Esc(); E.ex=0; E.hm=8849.; E.noche=0; E.sol=np.array([1,0,0],np.float32); E.rot=0
@functools.lru_cache(400)
def flag(c,w=600):
    i=cv2.imread(f'assets/fl/{c.lower()}.png')[:,:,:3];
    if c=='FR': m=(i[:,:,2]<90)&(i[:,:,0]>i[:,:,2]+30); i=i.copy(); i[m]=(205,92,38)  # AZUL más vivo
    w=min(w,i.shape[1]); return np.ascontiguousarray(cv2.resize(i,(w,int(round(i.shape[0]*w/i.shape[1]))),interpolation=cv2.INTER_AREA))
@functools.lru_cache(300)
def tono(c): return flag(c,300).reshape(-1,3).mean(0)
Q=16
def fija(a): return np.round(a*Q).clip(-4e7,4e7).astype(np.int32)
def poly(m,rs,val=255): cv2.fillPoly(m,[fija(r) for r in rs],val,cv2.LINE_AA,4)
SOM=np.zeros((H//4,W//4),np.uint8)   # sombra acumulada del fotograma
def sombra(p,a=.55): poly(SOM,[np.asarray(p)/4],int(255*a))
def echa_sombra(F,sg=3.2):
    if not SOM.any(): return
    s=cv2.resize(cv2.GaussianBlur(SOM,(0,0),sg*Z),(W,H),interpolation=cv2.INTER_LINEAR); F[:]=cv2.multiply(F,cv2.merge([255-s]*3),scale=1/255); SOM[:]=0
def lienzo(): s=ca.ImageSurface(ca.FORMAT_ARGB32,W,H); return s,ca.Context(s)
def mezcla(F,s,suma=False):
    s.flush(); b=np.frombuffer(s.get_data(),np.uint8).reshape(s.get_height(),s.get_stride()//4,4); a=b[:,:,3]; ys=np.where(a.any(1))[0]
    if not len(ys): return
    y,z=ys[0],ys[-1]+1; xs=np.where(a[y:z].any(0))[0]; x,q=xs[0],xs[-1]+1; D=F[y:z,x:q]; B=b[y:z,x:q,:3]
    D[:]=cv2.add(D,B.copy()) if suma else cv2.add(cv2.multiply(D,cv2.merge([255-a[y:z,x:q]]*3),scale=1/255),B.copy())
