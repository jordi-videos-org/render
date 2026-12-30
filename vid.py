"""vid.py F0 F1 salida.mp4"""
import sys,os
from mapa import *
f0,f1,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
a,sf=lienzo(W,H)
with Video(o,W,H,60,crf=16,preset='medium') as V:
    for f in range(f0,f1):
        with sf as c:c.save();cuadro(c,f/60);c.restore()
        V.pon(a)
