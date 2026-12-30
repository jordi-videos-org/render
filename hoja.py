import cv2,sys,glob,numpy as np
# un fotograma por segundo de los trozos -> hojas de 60
P=sorted(glob.glob('v/l4v-*.mp4'));L=[];n=0;h=0
def sal():
    global L,h
    while len(L)%8:L.append(L[0]*0)
    cv2.imwrite(f'/dev/shm/l4s/r{h}.jpg',np.vstack([np.hstack(L[i:i+8]) for i in range(0,len(L),8)]),[1,82]);h+=1;L=[]
for p in P:
    c=cv2.VideoCapture(p)
    while c.grab():
        if n%60==30:
            _,f=c.retrieve();f=cv2.resize(f,(320,180),interpolation=cv2.INTER_AREA);cv2.putText(f,str(n//60),(3,175),0,.4,(0,255,255),1);L.append(f)
            if len(L)==64:sal()
        n+=1
sal();print(n)
