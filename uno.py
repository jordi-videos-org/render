import sys;from todo import *;import cap
a,S_=lienzo(W,H);c=S_.getCanvas()
for i,t in enumerate(map(float,sys.argv[2:])):
    c.save();dibuja(c,t);c.restore();S_.flushAndSubmit() if hasattr(S_,'flushAndSubmit') else 0;cv2.imwrite(sys.argv[1]+f'{i}.jpg',a[...,:3],[1,88])
