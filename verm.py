import cv2,numpy as np
I=[cv2.imread(f'/mnt/user-data/outputs/216_paises_desaparecidos/miniatura_{k}.jpg') for k in 'ABC'];print([i.shape for i in I])
g=np.vstack([cv2.resize(i,(1100,619),interpolation=3) for i in I]);p=np.zeros((g.shape[0],340,3),np.uint8)
for n,i in enumerate(I):p[n*619+200:n*619+380,10:330]=cv2.resize(i,(320,180),interpolation=3)
cv2.imwrite('/dev/shm/l4mini.jpg',np.hstack([g,p]),[1,90])
