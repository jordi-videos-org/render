# mez.py V salida.m4a : doblaje en los tiempos del original + fondo.flac
import json,sys,subprocess,os,re,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
v,out=sys.argv[1:3];R='BR';SR=48000;T=json.load(open(R+'/tl.json'));L=T['L'];N=int(round(T['total']*SR));vo=np.zeros(N,np.float32);C={l['id']:l['c'] for l in json.load(open(v+'/L.json'))}
X={};SP={};ac=[]
for i,l in enumerate(L):
    f=f"{v}/w/{l['id']}.flac";n=L[i+1]['a'] if i+1<len(L) else T['total']-.3;x,_=sf.read(f,dtype='float32');e=np.abs(x);on=np.where(e>e.max()*.03)[0];x=x[max(0,on[0]-960):on[-1]+1200];d=len(x)/SR;r=d/(n-l['a'])
    if r>1:
        ac.append((l['id'],round(r,2)));p=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','1','-i','-','-af',f'rubberband=tempo={r:.4f}:formant=preserved','-f','f32le','-'],input=x.tobytes(),capture_output=True)
        x=np.frombuffer(p.stdout,np.float32).copy()
        if not len(x): raise SystemExit(p.stderr.decode())
    k=int(.01*SR);x[:k]*=np.linspace(0,1,k);x[-k*2:]*=np.linspace(1,0,k*2);X[l['id']]=x;SP.setdefault(C[l['id']],[]).append(x)
g={}
for c,q in SP.items(): y=np.concatenate(q);g[c]=10**((-20-20*np.log10(np.sqrt(np.mean(y[np.abs(y)>.01]**2))+1e-9))/20)
for l in L: x=X[l['id']]*g[C[l['id']]];i=int(l['a']*SR);x=x[:N-i];vo[i:i+len(x)]+=x
vo=sosfilt(butter(2,75,'hp',fs=SR,output='sos'),vo).astype(np.float32);F,_=sf.read(R+'/fondo.flac',dtype='float32',always_2d=True);F=np.pad(F,((0,max(0,N-len(F))),(0,0)))[:N]
vor=sf.read(R+'/voz.flac',dtype='float32')[0][:N];vor=np.pad(vor,(0,N-len(vor)))
G=10**(2/20)
if os.path.exists(R+'/mix.flac'):
    M,_=sf.read(R+'/mix.flac',dtype='float32',always_2d=True);h=sosfilt(butter(2,75,'hp',fs=SR,output='sos'),vor).astype(np.float32);n=min(len(M),N)-192;s=np.linalg.lstsq(np.stack([h[:n],F[:n].mean(1)],1),M[192:n+192].mean(1),rcond=None)[0];print('mezcla original = voz*%.3f + fondo*%.3f'%tuple(s));G=s[0]/s[1]
a=np.sqrt(np.mean(vor[np.abs(vor)>.01]**2));b=np.sqrt(np.mean(vo[np.abs(vo)>.01]**2));G*=a/b
sf.write('/tmp/dz%s.wav'%v,vo[:,None]*G+F,SR,subtype='FLOAT')
lu=lambda f:float(re.findall(r'I:\s+(-?[\d.]+)',subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr)[-1])
k=-14-lu('/tmp/dz%s.wav'%v);w='/tmp/dy%s.wav'%v
for _ in range(3):
    subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/dz%s.wav'%v,'-af',f'volume={k}dB,aresample=192000,alimiter=limit=0.8:level=0:attack=4:release=60,aresample=48000',w],check=True);q=lu(w)
    if abs(q+14)<.2: break
    k+=-14-q
os.makedirs(os.path.dirname(out),exist_ok=True);subprocess.run(['ffmpeg','-v','error','-y','-i',w,'-c:a','aac','-b:a','192k','-movflags','+faststart',out],check=True)
hb=np.abs(vo)>.01;print(out,'LUFS',q,'dur',subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',out],capture_output=True,text=True).stdout.strip(),T['total'],'voz-fondo dB',round(20*np.log10(abs(b*G)/np.sqrt(np.mean(F[hb]**2.0)+1e-12)),1),'aceleradas',len(ac),'max',sorted(ac,key=lambda z:-z[1])[:8])
