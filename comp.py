import cv2,sys,numpy as np
def L(f):
    v=cv2.VideoCapture(f); o=[]
    while True:
        ok,x=v.read()
        if not ok: return o
        o.append(cv2.resize(x,(54,96),interpolation=cv2.INTER_AREA).astype(np.float32))
A,B=sys.argv[1:3]
for i in range(int(sys.argv[3]) if len(sys.argv)>3 else 36):
    a,b=L(f'{A}/{i}.mp4'),L(f'{B}/{i}.mp4'); d=[float(np.abs(x-y).mean(2).max()) for x,y in zip(a,b)]; m=[(k,round(v)) for k,v in enumerate(d) if v>14]
    if m or len(a)!=len(b): print(i,len(a),len(b),m)
print('comparado')
