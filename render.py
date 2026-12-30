# render.py f salida t1 t2 …  |  render.py r f0 f1 salida.mp4
import sys,os,subprocess,json,numpy as np,cv2
import mapa
try:import tres
except ImportError:tres=None
T=mapa.T;W,H=1920,1080
def cuadro(t):
    s=[x for x in T['S'] if x['t0']<=t+1e-6][-1];F=mapa.cuadro(t) if s['k']=='mapa' or tres is None else tres.cuadro(t);F=F.astype(np.float32)*V;u=t-s['t0'];i=T['S'].index(s)
    if 0<=u<.22 and i>0:F=F+(255-F)*.55*(1-u/.22)
    return np.clip(F,0,255).astype(np.uint8)
y,x=np.mgrid[0:H,0:W].astype(np.float32);V=(1-.17*np.clip(((x/W-.5)**2*2.0+(y/H-.5)**2*2.2)-.15,0,1)*1.5)[...,None]
if __name__=='__main__':
    if sys.argv[1]=='f':
        os.makedirs(sys.argv[2],exist_ok=True)
        for a in sys.argv[3:]:
            try:cv2.imwrite(f'{sys.argv[2]}/{float(a):07.2f}.jpg',cuadro(float(a)),[1,88])
            except Exception as e:import traceback;print('ERR',a);traceback.print_exc()
    else:
        a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','60','-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-g','60',o],stdin=subprocess.PIPE)
        for i in range(a,b):p.stdin.write(cuadro(i/60).tobytes())
        p.stdin.close();sys.exit(p.wait())
