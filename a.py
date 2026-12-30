import cv2,numpy as np,subprocess,os,pickle,math
from vista import *
os.environ['OPENCV_IO_MAX_IMAGE_PIXELS']=str(2**40)
B='https://eoimages.gsfc.nasa.gov/images/imagerecords/73000/73751/world.topo.bathy.200407.3x21600x21600.%s.jpg'
def baja(n):
    for u in (B%n,(B%n).replace('.jpg','.png'),(B%n).replace('eoimages.gsfc.nasa.gov','assets.science.nasa.gov/content/dam/science/esd/eo')):
        f=n+u[-4:];r=subprocess.run(['curl','-sSLf','--retry','3','-o',f,u],capture_output=True,text=True);print(u,r.returncode,r.stderr[:120],os.path.exists(f) and os.path.getsize(f)//10**6,flush=True)
        if r.returncode==0:return f
    raise SystemExit('sin '+n)
fs={}
for i,l in enumerate('ABCD'):
    for j in(1,2):
        f=baja(f'{l}{j}');a=cv2.imdecode(np.fromfile(f,np.uint8),1);os.remove(f)
        fs[i,j-1]=a if a.shape[0]==21600 else None;print(l,j,a.shape,flush=True)
def grad(a):
    """contraste oscuro del ejemplo: mar azul hondo, tierra profunda, desiertos claros"""
    a=a.astype(np.float32)/255;L=a@np.float32([.11,.59,.30]);b,g,r=a[...,0],a[...,1],a[...,2]
    s=np.clip((b-np.maximum(r,g)*1.02)*9,0,1)[...,None]
    t=np.clip(a-.035,0,1)**1.28*1.12;m=t.mean(2,keepdims=True);t=np.clip(m+(t-m)*1.18,0,1)
    o=np.stack([.10+L*1.05,.02+L*.42,.004+L*.10],2)
    return np.clip((t*(1-s)+o*s)*255,0,255).astype(np.uint8)
def saca(x,y,vw,w,h):
    """recorte mercator centrado (grados) de ancho vw a w x h"""
    esc=vw/w;f=max(1,int(esc*240));xs=x+(np.arange(w)+.5-w/2)*esc;ys=y+(np.arange(h)+.5-h/2)*esc
    la=np.degrees(2*np.arctan(np.exp(np.radians(-ys)))-math.pi/2)
    PX=((xs+180)%360)*240;PY=(90-la)*240;out=np.zeros((h,w,3),np.uint8);fil=[]
    k=max(1,min(8,int(esc*240/1.3)))
    q=T[k] if k in T else None
    return cv2.remap(q,((PX/k-.5)[None].repeat(h,0)).astype(np.float32),((PY/k-.5)[:,None].repeat(w,1)).astype(np.float32),cv2.INTER_AREA if 0 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
class M1:
    pass
def saca1(x,y,vw,w,h):
    esc=vw/w;xs=x+(np.arange(w)+.5-w/2)*esc;ys=y+(np.arange(h)+.5-h/2)*esc;la=np.degrees(2*np.arctan(np.exp(np.radians(-ys)))-math.pi/2)
    ss=max(1,int(np.ceil(esc*240/1.6)));PX=((xs+180)%360)*240;PY=(90-la)*240
    if ss>1:
        k=min([z for z in P if z>=min(ss,16)] or [16]);q=P[k];return cv2.remap(q,np.repeat((PX/k-.5)[None],h,0).astype(np.float32),np.repeat((PY/k-.5)[:,None],w,1).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    i0,i1=int(PY.min())-4,int(PY.max())+4;ux=np.floor(PX.min()),np.ceil(PX.max())
    pd=(xs+180)*240;j0,j1=int(pd.min())-4,int(pd.max())+4;src=np.zeros((i1-i0,j1-j0,3),np.uint8)
    for jj in range(j0//21600,j1//21600+1):
        for ii in range(max(0,i0//21600),min(1,i1//21600)+1):
            t=fs[jj%4,ii];a0,a1=max(i0,ii*21600),min(i1,ii*21600+21600);b0,b1=max(j0,jj*21600),min(j1,jj*21600+21600)
            if a1>a0 and b1>b0:src[a0-i0:a1-i0,b0-j0:b1-j0]=t[a0-ii*21600:a1-ii*21600,b0-jj*21600:b1-jj*21600]
    return cv2.remap(src,np.repeat((pd-j0-.5)[None],h,0).astype(np.float32),np.repeat((PY-i0-.5)[:,None],w,1).astype(np.float32),cv2.INTER_CUBIC)
P={}
for k in(2,4,8,16):
    n=21600//k;q=np.zeros((2*n,4*n,3),np.uint8)
    for (i,j),t in fs.items():q[j*n:j*n+n,i*n:i*n+n]=cv2.resize(t,(n,n),interpolation=cv2.INTER_AREA)
    P[k]=q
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
