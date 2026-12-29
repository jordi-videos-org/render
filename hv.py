import cv2,glob,sys,numpy as np
R=[]
for d in sys.argv[2:]:
    f=sorted(glob.glob(d+'/f_*.jpg'),key=lambda x:float(x.split('_')[-1][:-4])); R.append(np.hstack([cv2.putText(cv2.resize(cv2.imread(x),(210,373),interpolation=3),x.split('_')[-1][:-4],(5,366),0,.6,(0,255,255),2) for x in f]))
m=max(r.shape[1] for r in R); cv2.imwrite(sys.argv[1],np.vstack([np.pad(r,((0,0),(0,m-r.shape[1]),(0,0))) for r in R]),[1,90])
