# hojas directamente desde los trozos (sin unir)
import json,cv2,numpy as np,sys
from multiprocessing import Pool
cv2.setNumThreads(1)
def uno(x):
    f,n,t,c=x;v=cv2.VideoCapture(f);o=[];q=0
    while v.grab():
        if q%60==min(15,n-1):
            _,m=v.retrieve();m=cv2.resize(m,(320,180),interpolation=3);s=f'{t} {c+q}'
            for a,b in((0,3),(255,1)):cv2.putText(m,s,(4,174),0,.42,(a,a,a),b)
            o.append(m)
        q+=1
    return o
if __name__=='__main__':
    L=json.load(open('une.json'))
    with Pool(6) as p: I=[m for o in p.map(uno,L,chunksize=4) for m in o]
    N=80
    for j in range(0,len(I),N):
        B=I[j:j+N];R=np.zeros((180*((len(B)+7)//8),2560,3),np.uint8)
        for i,x in enumerate(B):R[i//8*180:i//8*180+180,i%8*320:i%8*320+320]=x
        cv2.imwrite(f'/tmp/us/hp{j//N}.jpg',R,[1,85])
    print(len(I))
