"""python3 prueba.py salida.jpg cols t1 t2 ...  hoja de fotogramas"""
import os,sys
os.environ.setdefault('LIGERO','1')
from mapa import *
import time,traceback
o,n=sys.argv[1],int(sys.argv[2]);L=[]
for t in map(float,sys.argv[3:]):
    a,sf=lienzo(W,H);z=time.time()
    with sf as c:
        try:cuadro(c,t)
        except Exception:print(t);traceback.print_exc(limit=-3)
    b=cv2.resize(a[...,:3],None,fx=1/n*1.0,fy=1/n*1.0,interpolation=cv2.INTER_AREA);cv2.putText(b,f'{t:.1f}',(8,b.shape[0]-10),0,.7,(0,0,0),4);cv2.putText(b,f'{t:.1f}',(8,b.shape[0]-10),0,.7,(255,255,255),2);L.append(b);print(t,round(time.time()-z,2),flush=True)
while len(L)%n:L.append(np.zeros_like(L[0]))
cv2.imwrite(o,np.vstack([np.hstack(L[i:i+n]) for i in range(0,len(L),n)]),[1,85])
