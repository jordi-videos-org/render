# doblaje aleman en los tiempos del original + fondo.flac
import json,subprocess,re,os,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
SR=48000;T=json.load(open('../m/tl.json'));L=T['L'];N=int(round(T['total']*SR));vo=np.zeros(N,np.float32);X={};SP={};ac=[];last=0
for i,l in enumerate(L):
    x,_=sf.read(f"w/de/{l['id']}.flac",dtype='float32');n=(L[i+1]['a'] if i+1<len(L) else T['total']-.25)-.06;r=len(x)/SR/(n-l['a'])
    if r>1:
        ac.append((l['id'],round(r,2)));p=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','1','-i','-','-af',f'rubberband=tempo={r:.4f}:formant=preserved','-f','f32le','-'],input=x.tobytes(),capture_output=True);x=np.frombuffer(p.stdout,np.float32).copy();assert len(x),p.stderr
    X[l['id']]=x;SP.setdefault(l['q'],[]).append(x)
rms=lambda y:np.sqrt(np.mean(y[np.abs(y)>.01]**2))
for l in L: x=X[l['id']]*10**(-20/20)/rms(np.concatenate(SP[l['q']]));i=int(l['a']*SR);x=x[:N-i];vo[i:i+len(x)]+=x
f=butter(2,75,'hp',fs=SR,output='sos');vo=sosfilt(f,vo).astype(np.float32);F,_=sf.read('../m/fondo.flac',dtype='float32',always_2d=True);F=np.pad(F,((0,max(0,N-len(F))),(0,0)))[:N]
vor=sosfilt(f,sf.read('voz_en.flac',dtype='float32')[0][:N]).astype(np.float32);vor=np.pad(vor,(0,N-len(vor)));M,_=sf.read('../m/mix.flac',dtype='float32',always_2d=True);best=None
for d in range(0,600,24):
    n=min(len(M)-d,N);a,b=vor[:n:7],(M[d:d+n].mean(1))[::7];c=float(np.dot(a,b));best=max(best or (c,d),(c,d))
d=best[1];n=min(len(M)-d,N);s=np.linalg.lstsq(np.stack([vor[:n:5],F[:n:5].mean(1)],1),M[d:d+n:5].mean(1),rcond=None)[0];G=s[0]/s[1];print('mezcla',s,'desfase',d)
Y=vo[:,None]*G*rms(vor)/rms(vo)+F;sf.write('/tmp/z.wav',Y,SR,subtype='FLOAT')
lu=lambda f:float(re.findall(r'I:\s+(-?[\d.]+)',subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr)[-1])
k=-14-lu('/tmp/z.wav')
for _ in range(3):
    subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/z.wav','-af',f'volume={k}dB,aresample=192000,alimiter=limit=0.8:level=0:attack=4:release=60,aresample=48000','/tmp/y.wav'],check=True);q=lu('/tmp/y.wav')
    if abs(q+14)<.25: break
    k+=-14-q
subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/y.wav','-c:a','aac','-b:a','192k','-movflags','+faststart','../salida/audio_aleman.m4a'],check=True)
print('LUFS',q,'aceleradas',len(ac),sorted(ac,key=lambda z:-z[1])[:12]);os.remove('/tmp/z.wav');os.remove('/tmp/y.wav')
