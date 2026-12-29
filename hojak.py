# solo cuadros clave (uno cada 2 s)
import json,cv2,numpy as np,subprocess,sys
from multiprocessing import Pool
cv2.setNumThreads(1)
def uno(x):
    f,n,t,c=x;r=subprocess.run(['ffmpeg','-v','0','-threads','1','-skip_frame','nokey','-i',f,'-vf','scale=320:180','-fps_mode','passthrough','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout
    A=np.frombuffer(r,np.uint8).reshape(-1,180,320,3);o=[]
    for i,m in enumerate(A):
        m=m.copy();s=f'{t} {c+60*i}'
        for a,b in((0,3),(255,1)):cv2.putText(m,s,(4,174),0,.42,(a,a,a),b)
        o.append(m)
    return o
if __name__=='__main__':
    L=json.load(open('une.json'))
    with Pool(8) as p: I=[m for o in p.map(uno,L,chunksize=4) for m in o]
    N=80
    for j in range(0,len(I),N):
        B=I[j:j+N];R=np.zeros((180*((len(B)+7)//8),2560,3),np.uint8)
        for i,x in enumerate(B):R[i//8*180:i//8*180+180,i%8*320:i%8*320+320]=x
        cv2.imwrite(f'/tmp/us/hp{j//N}.jpg',R,[1,85])
    print(len(I))
