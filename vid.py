"""vid.py F0 F1 salida.mp4"""
import sys,os
from mapa import *
f0,f1,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
a,sf=lienzo(W,H)
class V2(Video):
    def __init__(s):
        import subprocess;s.p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r','60','-i','-','-c:v','libx264','-preset','slow','-crf','20','-maxrate','6300k','-bufsize','12M','-g','120','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv',o],stdin=subprocess.PIPE)
with V2() as V:
    for f in range(f0,f1):
        with sf as c:c.save();cuadro(c,f/60);c.restore()
        V.pon(a)
