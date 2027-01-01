import sys,os,torch,numpy as np
from PIL import Image
from spandrel import ModelLoader
m=ModelLoader().load_from_file('m.pth').eval();F=sorted(os.listdir('im'));os.makedirs('o')
for f in F[int(sys.argv[1])::19]:
    a=Image.open('im/'+f).convert('RGB');x=torch.from_numpy(np.array(a).astype(np.float32)/255).permute(2,0,1)[None];B,C,H,W=x.shape;s=m.scale;y=torch.zeros(1,3,H*s,W*s);T=256;p=16
    with torch.no_grad():
        for j in range(0,H,T):
            for i in range(0,W,T):
                a0,b0=max(0,j-p),max(0,i-p);q=m(x[:,:,a0:min(H,j+T+p),b0:min(W,i+T+p)]);h=min(T,H-j)*s;w=min(T,W-i)*s;y[:,:,j*s:j*s+h,i*s:i*s+w]=q[:,:,(j-a0)*s:(j-a0)*s+h,(i-b0)*s:(i-b0)*s+w]
    Image.fromarray((y[0].permute(1,2,0).clamp(0,1).numpy()*255+.5).astype(np.uint8)).resize((2560,round(2560*H/W)),Image.LANCZOS).save('o/'+f,quality=93)
