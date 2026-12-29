# busca fotogramas rotos: cambian mucho respecto al anterior Y al siguiente, pero anterior y siguiente se parecen (por zonas)
import cv2,sys,numpy as np
v=cv2.VideoCapture(sys.argv[1]); L=[]; o=[]; i=0
while True:
    ok,f=v.read()
    if not ok: break
    L.append(cv2.resize(f,(54,96),interpolation=cv2.INTER_AREA).astype(np.float32)); 
    if len(L)==5:
        # hasta 2 fotogramas rotos seguidos
        for a,b,c in((L[1],L[2],L[3]),(L[0],L[2],L[4])):
            z=lambda x,y:cv2.blur(np.abs(x-y).mean(2),(9,9)); m=np.minimum(z(a,b),z(b,c))-1.5*z(a,c)
            if m.max()>9: o.append((i-2,round(float(m.max()),1))); break
        L.pop(0)
    i+=1
print(i,'fotogramas; rotos:',o)
