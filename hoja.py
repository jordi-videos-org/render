import cv2,sys,numpy as np
f,pref=sys.argv[1:3];c=cv2.VideoCapture(f);n=int(c.get(7));W,H=320,180;I=[];q=0;j=0
def sal(I,j):
    R=np.zeros((H*((len(I)+7)//8),W*8,3),np.uint8)
    for i,x in enumerate(I):R[i//8*H:i//8*H+H,i%8*W:i%8*W+W]=x
    cv2.imwrite(f'{pref}{j}.jpg',R,[1,85])
while c.grab():
    if q%60==15:
        _,x=c.retrieve();x=cv2.resize(x,(W,H),interpolation=3)
        for a,b in((0,3),(255,1)):cv2.putText(x,f'{q/30:.0f}',(4,174),0,.45,(a,a,a),b)
        I.append(x)
        if len(I)==96: sal(I,j);I=[];j+=1
    q+=1
if I: sal(I,j);j+=1
print(q,'cuadros',j,'hojas')
