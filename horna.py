# piezas de país (satélite+bandera) y mapas de los astros desplegados (igual área)
import sys,os,glob

import importlib.util
from pack import *
import cairosvg
sp=importlib.util.spec_from_file_location('h','hornea.py')
src=open('hornea.py').read().split("def hornea(")[0].replace("from calc import *","")
src=src.replace("cv2.imread('mundo.jpg')","cv2.imread('mundo.jpg')").replace("cv2.imread('atl.jpg')","None")
exec(src);
def sat(lo,la,m):
    k=J['mundo'];y=YA(la);lo=(lo+180)%360-180
    return cv2.remap(MU,((lo-k['x0'])*k['ppd']-.5).astype(np.float32),((y-k['y0'])*k['ppd']-.5).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)/255
Z=piezas()
def pieza(k):
    z=Z[k];g=z['g'];b=g.bounds;L=max(b[2]-b[0],b[3]-b[1]);e=min(2.2,max(.21,760/L));m=6/e;b=(b[0]-m,b[1]-m,b[2]+m,b[3]+m);W,H=max(12,int((b[2]-b[0])*e)),max(12,int((b[3]-b[1])*e));e=W/(b[2]-b[0])
    X,Y=np.meshgrid(b[0]+(np.arange(W)+.5)/e,b[3]-(np.arange(H)+.5)/e);lo,la=ilaea(*z['c'],(X+z['o'][0])/z['e'],(Y+z['o'][1])/z['e']);s=sat(lo,la,m)
    cc={'US2':'us'}.get(k,k.lower());svg=cairosvg.svg2png(url=f'banderas/{cc}.svg',output_width=1200);f=cv2.imdecode(np.frombuffer(svg,np.uint8),cv2.IMREAD_UNCHANGED)
    if f.shape[2]==4:al=f[...,3:]/255.;f=(f[...,:3]*al+(1-al)*np.array([40,20,190] if cc=='np' else 255)).astype(np.uint8)
    p0=polis(g)[0];bb=p0.bounds if p0.area>.5*g.area else g.bounds;bw,bh=(bb[2]-bb[0])*e,(bb[3]-bb[1])*e;q=max(bw/f.shape[1],bh/f.shape[0]);fx,fy=(bb[0]+bb[2])/2,(bb[1]+bb[3])/2
    F=cv2.remap(cv2.GaussianBlur(f,(0,0),max(.1,.45/q)),((X-fx)*e/q+f.shape[1]/2).astype(np.float32),((fy-Y)*e/q+f.shape[0]/2).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)/255
    l=s.mean(2);lb=cv2.GaussianBlur(l,(0,0),max(3,L*e/40))+.05;rel=np.clip((l+.05)/lb,.65,1.45)[...,None];o=np.clip((F*.82+s*.18)*(.42+.58*rel),0,1)
    a=np.zeros((H,W),np.uint8)
    for p in polis(g):
        R=[np.round(np.stack([(np.array(r.coords)[:,0]-b[0])*e,(b[3]-np.array(r.coords)[:,1])*e],1)*16).astype(np.int32) for r in[p.exterior,*p.interiors]];cv2.fillPoly(a,R[:1],255,cv2.LINE_AA,4)
        if len(R)>1:cv2.fillPoly(a,R[1:],0,cv2.LINE_AA,4)
    if a.max()<200:cv2.circle(a,(W//2,H//2),max(2,min(W,H)//2-1),255,-1,cv2.LINE_AA)
    # borde claro por dentro y oscuro por fuera, bisel
    r=max(1,int(round(min(3.2,1.2+L*e/500))));er=cv2.erode(a,np.ones((2*r+1,2*r+1),np.uint8));bo=((a.astype(float)-er)/255)[...,None];o=o*(1-bo*.88)+bo*.88
    d=cv2.dilate(a,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+3,2*r+3)));A=np.maximum(d,a);o=o*(a[...,None]/255.)+np.array([.10,.05,.03])*(1-a[...,None]/255.)
    cv2.imwrite(f'gh/pz/{k}.png',np.dstack([np.clip(o*255,0,255).astype(np.uint8),A]))
    m_=np.zeros((H,W),np.uint8);c_=np.array(p0.exterior.coords);cv2.fillPoly(m_,[np.round(np.stack([(c_[:,0]-b[0])*e,(b[3]-c_[:,1])*e],1)).astype(np.int32)],1);dt=cv2.distanceTransform(np.pad(m_,1),cv2.DIST_L2,5)[1:-1,1:-1];i=np.unravel_index(dt.argmax(),dt.shape)
    return dict(e=e,b=b,cara=(b[0]+i[1]/e,b[3]-i[0]/e),rc=float(max(dt.max()/e,1)),a=z['a'],n=NOM.get(k,{'GL':'Greenland','US2':'Alaska'}.get(k,k)),L=L)
D={k:pieza(k) for k in Z}
O=pickle.load(open('packs.pkl','rb'));PK={n:dict(w=o['w'],h=o['h'],pos={k:[round(float(v),2) for v in p] for k,p in o['pos'].items()}) for n,o in O.items()}
json.dump(dict(pz=D,pk=PK),open('gh/datos.json','w'));print(len(D),sum(os.path.getsize(f) for f in glob.glob('gh/pz/*'))/1e6)
