# sube.py modelo in.png out.jpg : amplia x4 y reduce a 2912x1638
import onnxruntime as o,cv2,numpy as np,sys,time
s=o.InferenceSession(sys.argv[1],providers=['CPUExecutionProvider'])
for a,b in zip(sys.argv[2::2],sys.argv[3::2]):
    t=time.time(); im=cv2.imread(a)[:,:,::-1].astype(np.float32)/255; h,w=im.shape[:2]; R=np.zeros((h*4,w*4,3),np.float32); P=12; K=384
    for y in range(0,h,K):
        for x in range(0,w,K):
            y0,x0,y1,x1=max(0,y-P),max(0,x-P),min(h,y+K+P),min(w,x+K+P); q=s.run(None,{'in':im[y0:y1,x0:x1].transpose(2,0,1)[None]})[0][0].transpose(1,2,0); ye,xe=min(h,y+K),min(w,x+K)
            R[y*4:ye*4,x*4:xe*4]=q[(y-y0)*4:(ye-y0)*4,(x-x0)*4:(xe-x0)*4]
    R=cv2.resize(np.clip(R,0,1),(2912,round(2912*h/w)),interpolation=cv2.INTER_AREA); cv2.imwrite(b,(R[:,:,::-1]*255+.5).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,94]); print(b,round(time.time()-t,1))
