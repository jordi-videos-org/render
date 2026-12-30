# hornea las capas del estilo Atlas of War: b_X.jpg (mar azul + tierra verde suave) y r_X.jpg (relieve gris, 128 = plano)
import cv2,numpy as np,json,sys
sys.path.insert(0,'pm')
from motor import *
J=json.load(open(D+'capas.json'));PP=[q['g'] for q in paises().values()]
for n,q in J.items():
    if n!=sys.argv[1]:continue
    a=cv2.imread(D+n+'.jpg',cv2.IMREAD_REDUCED_COLOR_2 if n=='mundo' else 1);q=dict(q);q['ppd']/=2 if n=='mundo' else 1;h,w=a.shape[:2];S=skia.Surface(np.zeros((h,w,4),np.uint8)) if False else None
    m=np.zeros((h,w,4),np.uint8);s=skia.Surface(m,colorType=skia.kBGRA_8888_ColorType);c=s.getCanvas();c.scale(w/(q['x1']-q['x0']),h/(q['y1']-q['y0']));c.translate(-q['x0'],-q['y0']);c.drawPath(senda(PP,0 if n!='mundo' else .01),pt('#ffffff'));m=cv2.GaussianBlur(m[...,2],(0,0),.8).astype(np.float32)/255
    L=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(np.float32);k=q['ppd']/30*9
    W_=cv2.GaussianBlur(m,(0,0),k)+1e-3;bl=cv2.GaussianBlur(L*m,(0,0),k)/W_;d=(L-bl)*m;sd=np.sqrt(cv2.GaussianBlur(d*d,(0,0),k*3)/(cv2.GaussianBlur(m,(0,0),k*3)+1e-3))+5
    d=np.clip(d/sd,-2.6,2.6);r=np.clip(128+d*24,40,216);n!='mundo' and cv2.imwrite(D+f'r_{n}.jpg',(r*m+128*(1-m)).astype(np.uint8),[1,88])
    # mar: degradado suave segun distancia a la costa
    c1=cv2.GaussianBlur(m,(0,0),k*.55);c2=cv2.GaussianBlur(m,(0,0),k*2.6);u=np.clip(c1*.75+c2*.65,0,1)[...,None]
    oc=cv2.GaussianBlur(L*(1-m),(0,0),k)/(cv2.GaussianBlur(1-m,(0,0),k)+1e-3);e=np.clip((L-oc)*(1-m)/14,-1,1)[...,None]
    mar=np.array([139,88,38],np.float32)*(1-u)+np.array([196,140,74],np.float32)*u+e*7
    ti=np.array([104,176,150],np.float32)+(r-128)[...,None]*np.array([.55,.75,.7],np.float32)
    M=m[...,None];o=mar*(1-M)+ti*M;cv2.imwrite(D+f'b_{n}.jpg',np.clip(o,0,255).astype(np.uint8),[1,88]);print(n,w,h,sd.mean())
