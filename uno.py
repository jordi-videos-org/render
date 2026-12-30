import sys,cv2,vid,skia
from mot import *
t=float(sys.argv[1]);a,S_=lienzo(W,H);cv2.imwrite(sys.argv[2],vid.cuadro(round(t*60),a,S_)[...,:3])
