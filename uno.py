import sys;from todo import *;import cap
a,S_=lienzo(W,H);c=S_.getCanvas()
for i,t in enumerate(map(float,sys.argv[2:])):
    c.save();cuadro(c,t);c.restore();S_.flushAndSubmit() if hasattr(S_,'flushAndSubmit') else 0;cv2.imwrite(sys.argv[1]+f'{i:02d}.jpg',cv2.resize(a[...,:3],(1280,720),interpolation=cv2.INTER_AREA),[1,88])
