import cv2,numpy as np,subprocess,os,pickle,math
from vista import *
os.environ['OPENCV_IO_MAX_IMAGE_PIXELS']=str(2**40)
import urllib.request,time
from concurrent.futures import ThreadPoolExecutor as TP
D=227.5555556;NX,NY=160,80
def baja(q):
    x,y=q
    for t in range(9):
        try:
            d=urllib.request.urlopen(f'https://gibs{["","-a","-b","-c"][(x+y+t)%4]}.earthdata.nasa.gov/wmts/epsg4326/best/BlueMarble_ShadedRelief_Bathymetry/default/500m/7/{y}/{x}.jpeg',timeout=40).read();assert len(d)>300;return q,d
        except Exception as e:er=e;time.sleep(1+t*2)
    print('fallo',q,er);return q,None
t0=time.time()
with TP(48) as e:TJ=dict(e.map(baja,[(x,y) for y in range(NY) for x in range(NX)]))
f=[q for q,d in TJ.items() if d is None];print('teselas',len(TJ),'fallos',len(f),time.time()-t0,sum(len(d) for d in TJ.values() if d)//10**6,'MB',flush=True);assert not f
def tes(x,y):return cv2.imdecode(np.frombuffer(TJ[x%NX,y],np.uint8),1)
def grad(a):
    """contraste oscuro del ejemplo: mar azul hondo, tierra profunda, desiertos claros"""
    a=a.astype(np.float32)/255;L=a@np.float32([.11,.59,.30]);b,g,r=a[...,0],a[...,1],a[...,2]
    s=np.clip((b-np.maximum(r,g)*1.02)*9,0,1)[...,None]
    t=np.clip(a-.035,0,1)**1.28*1.12;m=t.mean(2,keepdims=True);t=np.clip(m+(t-m)*1.18,0,1)
    o=np.stack([.10+L*1.05,.02+L*.42,.004+L*.10],2)
    return np.clip((t*(1-s)+o*s)*255,0,255).astype(np.uint8)
def saca1(x,y,vw,w,h):
    esc=vw/w;xs=x+(np.arange(w)+.5-w/2)*esc;ys=y+(np.arange(h)+.5-h/2)*esc;la=np.degrees(2*np.arctan(np.exp(np.radians(-ys)))-math.pi/2)
    ss=max(1,int(np.ceil(esc*D/1.6)));PX=((xs+180)%360)*D;PY=(90-la)*D
    if ss>1:
        k=min([z for z in P if z>=min(ss,16)] or [16]);q=P[k];pc=(xs+180)*D/k-.5;pr=PY/k-.5;j0,j1=int(pc.min())-4,int(pc.max())+5;i0,i1=int(pr.min())-4,int(pr.max())+5
        z=np.take(q[np.clip(np.arange(i0,i1),0,q.shape[0]-1)] if (i1-i0)<q.shape[0] else q[np.clip(np.arange(i0,i1),0,q.shape[0]-1)],np.arange(j0,j1)%q.shape[1],axis=1)
        return cv2.remap(z,np.repeat((pc-j0)[None],h,0).astype(np.float32),np.repeat((pr-i0)[:,None],w,1).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    i0,i1=int(PY.min())-4,int(PY.max())+4;ux=np.floor(PX.min()),np.ceil(PX.max())
    pd=(xs+180)*D;j0,j1=int(pd.min())-4,int(pd.max())+4;src=np.zeros((i1-i0,j1-j0,3),np.uint8)
    for jj in range(j0//512,j1//512+1):
        for ii in range(max(0,i0//512),min(NY-1,i1//512)+1):
            t=tes(jj,ii);a0,a1=max(i0,ii*512),min(i1,ii*512+512);b0,b1=max(j0,jj*512),min(j1,jj*512+512)
            if a1>a0 and b1>b0:src[a0-i0:a1-i0,b0-j0:b1-j0]=t[a0-ii*512:a1-ii*512,b0-jj*512:b1-jj*512]
    return cv2.remap(src,np.repeat((pd-j0-.5)[None],h,0).astype(np.float32),np.repeat((PY-i0-.5)[:,None],w,1).astype(np.float32),cv2.INTER_CUBIC)
P={k:np.zeros((NY*512//k,NX*512//k,3),np.uint8) for k in(2,4,8,16)}
def mip(q):
    x,y=q;t=tes(x,y)
    for k in P:n=512//k;P[k][y*n:y*n+n,x*n:x*n+n]=cv2.resize(t,(n,n),interpolation=cv2.INTER_AREA)
with TP(4) as e:list(e.map(mip,TJ))
print('niveles',time.time()-t0,flush=True)
os.makedirs('sal/c');q=[int(cv2.IMWRITE_JPEG_QUALITY),93]
def nit(a):return cv2.addWeighted(a,1.55,cv2.GaussianBlur(a,(0,0),1.3),-.55,0)
G=pickle.load(open('geo.pkl','rb'))['F']
for c,g in G.items():
    x,y,v=vista(g['b']);m=1.6;cv2.imwrite(f'sal/c/{c}.jpg',nit(grad(saca1(x,y,v*m,1728,3072))),q)
print('recortes',flush=True)
# mundo: x -225..225 a 60 px/grado, y -170..72
n=27000;h=int(242*60);out=np.zeros((h,n,3),np.uint8)
for a in range(0,h,2000):
    b=min(h,a+2000);out[a:b]=grad(saca1(0,-170+(a+b)/2/60,450,n,b-a))
cv2.imwrite('sal/mundo.jpg',out,q)
os.system('ls -la sal | head; du -sh sal/c')
