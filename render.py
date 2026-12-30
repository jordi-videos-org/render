# render.py f salida t1 t2 … | render.py r f0 f1 salida.mp4 [crf] | render.py ev
import sys,os,subprocess
from mundos import *
try: import esc3
except ImportError: esc3=None
def fot(t):
    s=[x for x in T_['S'] if x['t0']<=t+1e-6][-1]; F=cuadro(t) if s['k']=='mapa' or esc3 is None else esc3.cuadro(t); u=t-s['t0']; i=T_['S'].index(s)
    if i and 0<=u<.24: F=cv2.addWeighted(F,1-.55*(1-u/.24),np.full_like(F,255),.55*(1-u/.24),0)
    c=getattr(SC.get(s['id']),'corte',None)
    if c and 0<=t-c<.24: F=cv2.addWeighted(F,1-.55*(1-(t-c)/.24),np.full_like(F,255),.55*(1-(t-c)/.24),0)
    return F
if __name__=='__main__':
    if sys.argv[1]=='f':
        import time; os.makedirs(sys.argv[2],exist_ok=True)
        for a in sys.argv[3:]:
            z=time.time()
            try: cv2.imwrite(f'{sys.argv[2]}/{float(a):07.2f}.jpg',cv2.resize(fot(float(a)),(1920,1080),interpolation=cv2.INTER_AREA) if os.environ.get('MED') else fot(float(a)),[1,90]); print(a,round(time.time()-z,2),flush=True)
            except Exception: import traceback; print('ERR',a); traceback.print_exc()
    elif sys.argv[1]=='ev': json.dump(dict(EV=sorted(EV,key=lambda e:e[1])),open('ev.json','w')); print(len(EV))
    else:
        a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','60','-i','-','-c:v','libx264','-preset','medium','-crf',sys.argv[5] if len(sys.argv)>5 else '14','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-g','60',o],stdin=subprocess.PIPE)
        for i in range(a,b): p.stdin.write(fot(i/60).tobytes()); (i%60==0) and print(i,flush=True)
        p.stdin.close(); sys.exit(p.wait())
