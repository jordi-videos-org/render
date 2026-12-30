# piezas de pais estilo Doubled in Size: bandera viva, relieve marcado, contorno negro; RGBA + json
import sys,os,json,pickle,math,numpy as np,cv2,cairosvg
from multiprocessing import Pool
cv2.setNumThreads(1);Z=pickle.load(open('piezas.pkl','rb'));polis=lambda g:sorted(g.geoms if hasattr(g,'geoms') else [g],key=lambda q:-q.area)
G=cv2.cvtColor(cv2.imread('sr.jpg'),cv2.COLOR_BGR2GRAY).astype(np.float32)/255;HG,WG=G.shape
def ilaea(lo0,la0,x,y):
    R=6371.0072;p0=np.radians(la0);r=np.sqrt(x*x+y*y)+1e-9;c=2*np.arcsin(np.clip(r/(2*R),0,1));la=np.arcsin(np.clip(np.cos(c)*np.sin(p0)+y*np.sin(c)*np.cos(p0)/r,-1,1));lo=np.radians(lo0)+np.arctan2(x*np.sin(c),r*np.cos(p0)*np.cos(c)-y*np.sin(p0)*np.sin(c));return np.degrees(lo),np.degrees(la)
def bandera(cc,w=1800):
    svg=cairosvg.svg2png(url=f'banderas/{cc}.svg',output_width=w);f=cv2.imdecode(np.frombuffer(svg,np.uint8),cv2.IMREAD_UNCHANGED)
    if f.shape[2]==4:al=f[...,3:]/255.;f=(f[...,:3]*al+(1-al)*np.array([40,20,190] if cc=='np' else 255)).astype(np.uint8)
    if cc=='fr':m=(f[:,:,2]<90)&(f[:,:,0]>f[:,:,2]+30);f=f.copy();f[m]=(205,92,38)
    return f
def pieza(k):
    z=Z[k];g=z['g'];b=g.bounds;L=max(b[2]-b[0],b[3]-b[1]);e=min(4.,1500/L) if L>30 else 24/L;m=9/e;b=(b[0]-m,b[1]-m,b[2]+m,b[3]+m);W,H=max(12,int((b[2]-b[0])*e)),max(12,int((b[3]-b[1])*e));e=W/(b[2]-b[0])
    X,Y=np.meshgrid(b[0]+(np.arange(W)+.5)/e,b[3]-(np.arange(H)+.5)/e);lo,la=ilaea(*z['c'],(X+z['o'][0])/z['e'],(Y+z['o'][1])/z['e']);lo=(lo+180)%360-180
    s=cv2.remap(G,((lo+180)/360*WG-.5).astype(np.float32),((90-la)/180*HG-.5).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    f=bandera({'US2':'us'}.get(k,k.lower()));p0=polis(g)[0];bb=p0.bounds if p0.area>.5*g.area else g.bounds;bw,bh=(bb[2]-bb[0])*e,(bb[3]-bb[1])*e;q=max(bw/f.shape[1],bh/f.shape[0]);fx,fy=(bb[0]+bb[2])/2,(bb[1]+bb[3])/2
    F=cv2.remap(cv2.GaussianBlur(f,(0,0),max(.1,.45/q)),((X-fx)*e/q+f.shape[1]/2).astype(np.float32),((fy-Y)*e/q+f.shape[0]/2).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    a=np.zeros((H,W),np.uint8)
    for p in polis(g):
        R=[np.round(np.stack([(np.array(r.coords)[:,0]-b[0])*e,(b[3]-np.array(r.coords)[:,1])*e],1)*16).astype(np.int32) for r in[p.exterior,*p.interiors]];cv2.fillPoly(a,R[:1],255,cv2.LINE_AA,4)
        if len(R)>1:cv2.fillPoly(a,R[1:],0,cv2.LINE_AA,4)
    if a.max()<200:cv2.circle(a,(W//2,H//2),max(2,min(W,H)//2-1),255,-1,cv2.LINE_AA)
    w=cv2.erode(a,np.ones((3,3),np.uint8)).astype(np.float32)/255;sg=max(3,L*e/38);lb=cv2.GaussianBlur(s*w,(0,0),sg)/(cv2.GaussianBlur(w,(0,0),sg)+1e-3);rl=np.where(w>.5,(s+.10)/(lb+.10),1)-1;rl=np.clip(rl*1.75,-.42,.42)
    bi=cv2.GaussianBlur(a,(0,0),max(2.2,L*e*.0075)).astype(np.float32)/255;B=.70+.30*np.clip((bi-.48)/.45,0,1)**1.;dy=np.roll(bi,-2,0)-np.roll(bi,2,0);dx=np.roll(bi,-2,1)-np.roll(bi,2,1);bv=1+np.clip((dx+dy)*.9,-.25,.45)
    k_=(1.07*(1+rl)*B*bv)[...,None];o=np.clip(np.dstack([F[...,0]*.93+4,F[...,1]*.965+4,F[...,2]])*k_,0,255)
    r=max(2,int(round(1.6+L*e/330)));d=cv2.dilate(a,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)));er=cv2.erode(a,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(r|1,r|1)));q=er[...,None]/255.;o=o*q+np.array([24,14,12])*(1-q)
    cv2.imwrite(f'pz/{k}.png',np.dstack([np.clip(o,0,255).astype(np.uint8),d]));m_=np.zeros((H,W),np.uint8);c_=np.array(p0.exterior.coords);cv2.fillPoly(m_,[np.round(np.stack([(c_[:,0]-b[0])*e,(b[3]-c_[:,1])*e],1)).astype(np.int32)],1);dt=cv2.distanceTransform(np.pad(m_,1),cv2.DIST_L2,5)[1:-1,1:-1];i=np.unravel_index(dt.argmax(),dt.shape)
    P=np.concatenate([np.array(p.exterior.coords) for p in polis(g)]);return k,dict(e=e,b=b,cara=(b[0]+i[1]/e,b[3]-i[0]/e),rc=float(max(dt.max()/e,1)),a=z['a'],L=L,rm=float(np.hypot(P[:,0],P[:,1]).max()))
if __name__=='__main__':
    os.makedirs('pz',exist_ok=True)
    with Pool(int(os.environ.get('NP','4'))) as p:D=dict(p.imap_unordered(pieza,sorted(Z,key=lambda k:-Z[k]['a']),chunksize=2))
    json.dump(D,open('pz.json','w'));print(len(D))
