# sprites genéricos (silueta real + bandera) para los que rebotan
import sys,pickle,numpy as np,cv2;
from pz import bandera
S=pickle.load(open('sil.pkl','rb'));O={}
for k,s in S.items():
    f=s['f'];n=f.shape[0];ys,xs=np.nonzero(f<0);x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1;L=max(x1-x0,y1-y0);ng=34;g=L/ng;nx,ny=int(np.ceil((x1-x0)/g)),int(np.ceil((y1-y0)/g));gx=(x0+(np.arange(nx)+.5)*g).clip(0,n-1).astype(int);gy=(y1-(np.arange(ny)+.5)*g).clip(0,n-1).astype(int);mk=f[np.ix_(gy,gx)]<0;b=bandera(k.lower());h,w=b.shape[:2];z=max(nx/w,ny/h);A=cv2.resize(b,(max(nx,int(w*z+.5)),max(ny,int(h*z+.5))),interpolation=cv2.INTER_AREA);oy,ox=(A.shape[0]-ny)//2,(A.shape[1]-nx)//2;O[k]=np.dstack([A[oy:oy+ny,ox:ox+nx],mk.astype(np.uint8)*255])
pickle.dump(O,open('gen.pkl','wb'));print(len(O))
