import sys,json,os,re,subprocess,shutil,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
from linea import *;from donde import *;import fix
q=sys.argv[1];T0=json.load(open('tl.json'));T=sorted([l for l in T0['I'] if not l.get('mudo')],key=lambda l:l['t']);G={l['id']:l for l in T};OFF=dict(swap=11.6,buy=28.7)[q];FT=json.load(open('fuentes.json'))
W_=None
def asr(x,l='en'):
    global W_
    if W_ is None:
        from faster_whisper import WhisperModel;W_=WhisperModel('medium',device='cpu',compute_type='int8',cpu_threads=4)
    s,_=W_.transcribe(x,language=l,beam_size=5,word_timestamps=True,condition_on_previous_text=False);return [[w.start,w.end,w.word.strip()] for z in s for w in z.words]
def r16(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
S=carga([f+'.mp3' for f in FT])
def head(x,S,d):
    n=len(x);m=max(int(.3*SR),min(int(n*.3),int(.7*SR)));z=x[:m] if d=='h' else x[-m:]
    y=resample_poly(z,1,6).astype(np.float32);b=(0,)
    for f,(a,dd,cs,e,p) in S.items():
        r=fftconvolve(dd,y[::-1],'valid');nr=np.sqrt(np.maximum(cs[len(y):]-cs[:-len(y)],1e-6)*(y.astype(float)**2).sum());r=r/nr;k=int(r.argmax())
        if r[k]>b[0]:b=(float(r[k]),f,k*6/SR+(0 if d=='h' else m/SR))
    return b
D={};CL={};no=[]
for l in T:
    i=l['id'];x=L(f'clip/{i}.wav');CL[i]=x;h=head(x,S,'h');t=head(x,S,'t')
    if h[0]<.85 or t[0]<.85 or h[1]!=t[1] or not 0<t[2]-h[2]<len(x)/SR+3:no.append((i,round(h[0],2),round(t[0],2),round(h[2],2),round(t[2],2) if len(t)>2 else 0,l['tx'][:30]));continue
    D[i]=dict(f=h[1],s=h[2],e=t[2])
print('localizadas',len(D),'no',no)
R={}
for f in FT:
    J=json.load(open(f+'.json'));tx={l['id']:l.get('vtx') or l['tx'] for l in J};j=f'asr_{f}.json';W=json.load(open(j)) if os.path.exists(j) and os.path.getsize(j)>5 else asr(r16(f+'.mp3'))
    O,nv=alinea(f+'.mp3',[(l['id'],tx[l['id']]) for l in J],W,'en');print('##',f,len(O),'sin voz',nv);informe({k:v for k,v in D.items()},O,tx,f+'.mp3')
    for i,o in O.items():
        if i in D and D[i]['f']==f+'.mp3':R[i]=o
mal=[]
for i,o in R.items():
    d=D[i];a=d['s']-o['on'];b=o['off']-d['e'];c=(o['on']-o['sa']-d['s'])
    if o['r']<.5 or not(o['p'] or o['u']):continue
    if a>.04 or b>.04 or (o['sa']>.05 and c>.04):mal.append(i)
OV=json.load(open('ov.json')) if os.path.exists('ov.json') else {}
mal=[i for i in mal if i not in OV.get('no',[])]
print('A REHACER',len(mal),mal)
# ---- mezcla
hp=butter(2,75,'high',fs=SR,output='sos')
def lufs(x):sf.write('_l.wav',x.astype(np.float32),SR,subtype='FLOAT');return float(re.findall(r'I:\s+(-?[\d.]+)',subprocess.run(['ffmpeg','-hide_banner','-i','_l.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr)[-1])
F,_=sf.read('fondo.flac',dtype='float32',always_2d=True);F=F*2;N=len(F);M,_=sf.read('mez.flac',dtype='float32',always_2d=True)
if q=='swap':
    def act(a):w=int(.05*SR);n=max(1,len(a)//w);e=(a[:n*w].reshape(n,w)**2).mean(1);e=e[e>=e.max()*.02];return 10*np.log10(e.mean()+1e-12)
    GG=('scream','shout','loud','terrified','horrified','panick','unstoppable','furious','angry','giant')
    def cad(l,a):
        a=sosfilt(hp,a);g=any(k in l['to'] for k in GG) or l['tx'].count('!')>=2 or l['tx'].isupper();a=a*10**((-19-3*g-act(a))/20);k=np.abs(a).max();lm=.55 if g else .8;return a if k<lm else np.tanh(a/lm)*lm
    AU={i:sf.read(f'au/{i}.wav',dtype='float32')[0] for i in G}
    def prep(x,maxs):
        h=480;n=len(x)//h;e=np.sqrt((x[:n*h].reshape(n,h)**2).mean(1));th=max(np.percentile(e,95)*.05,8e-4);on=np.where(e>th)[0];a,b=max(0,on[0]-6),min(n,on[-1]+13);keep=np.zeros(n,bool);keep[a:b]=1;m=int(maxs*100)
        for p,z in zip(on,on[1:]):
            if z-p>m:s=z-p-m;c=p+m//2+2;keep[c:c+s]=0
        ix=np.where(keep)[0];cut=np.where(np.diff(ix)>1)[0];y=[]
        for s in np.split(ix,cut+1):z=x[s[0]*h:(s[-1]+1)*h].copy();k=min(240,len(z)//2);z[:k]*=np.linspace(0,1,k);z[-k:]*=np.linspace(1,0,k);y.append(z)
        return np.concatenate(y)
    nueva=lambda i,x:prep(x,.42)
else:
    A_=np.load('au.npz');AU={i:A_[i].astype(np.float32) for i in G};GR=set(json.load(open('gritos.json')));sb=butter(1,3000,'low',fs=SR,output='sos')
    def cad(l,x):
        if l['id'] in GR:y=sosfilt(sb,x);y=y+.45*(x-y);x=y*np.sqrt((x**2).mean()/(y**2).mean())*10**(-3.5/20)
        x=sosfilt(hp,x).astype(np.float32);p=np.abs(x);x=np.where(p>.55,np.sign(x)*(.55+.25*np.tanh((p-.55)/.25)),x);x[:400]*=np.linspace(0,1,400);x[-900:]*=np.linspace(1,0,900);return x
    def lim(x,a=900,b=2600):n=len(x)//240;e=np.sqrt((x[:n*240].reshape(n,240)**2).mean(1));on=np.where(e>max(np.percentile(e,95)*.05,1e-3))[0];return x[max(0,on[0]*240-a):on[-1]*240+b]
    def aprieta(y,mx=.16):
        h=240;n=len(y)//h;e=np.sqrt((y[:n*h].reshape(n,h)**2).mean(1));qq=e<max(.012,np.percentile(e,95)*.1);o=[];i=0;p=0;f=240
        while i<n:
            if qq[i]:
                j=i
                while j<n and qq[j]:j+=1
                if i>0 and j<n and (j-i)*h>mx*SR:a=i*h+int(mx*SR/2);b=j*h-int(mx*SR/2);s=y[p:a].copy();s[-f:]*=np.linspace(1,0,f);o.append(s);p=b;y=y.copy();y[p:p+f]*=np.linspace(0,1,f)
                i=j
            else:i+=1
        o.append(y[p:]);return np.concatenate(o)
    BG=set(json.load(open('bg.json')))
    def nueva(i,x):
        base=CL[i] if i in BG else lim(CL[i]);v=float(np.clip(len(base)/len(AU[i]),.9,1.4));x=aprieta(x) if i in BG else x;x=lim(x,2200,5200)
        if abs(v-1)>.01:x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','1','-i','-','-af',f'atempo={v:.4f}','-f','f32le','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stdout,np.float32).copy()
        VV[i]=round(v,2);return x*.11/np.sqrt((x[np.abs(x)>.01]**2).mean())
VV={}
vo=np.zeros(N+4*SR,np.float32);C0={}
for l in T:a=np.asarray(cad(l,AU[l['id']]),np.float32);C0[l['id']]=a;k=int(l['t']*SR);vo[k:k+len(a)]+=a[:len(vo)-k]
def cadena(x,ks=None):
    r=[]
    if q=='swap':
        for z in range(2):k=ks[z] if ks else 10**((-14-lufs(x))/20);r.append(k);x=x*k;x=np.where(np.abs(x)>.5,np.sign(x)*(.5+.24*np.tanh((np.abs(x)-.5)/.24)),x)
    else:k=ks[0] if ks else 10**((-14-lufs(x))/20);r.append(k);x=x*k;p=np.abs(x);x=np.where(p>.60,np.sign(x)*(.60+.20*np.tanh((p-.60)/.20)),x);x[-7200:]*=np.linspace(1,0,7200)[:,None]
    return x.astype(np.float32),r
Y0,ks=cadena(vo[:N,None]+F);n=min(len(Y0),len(M));dif=Y0[:n]-M[:n];print('reconstruida vs original, resto dB',round(float(20*np.log10(dif.std()/M[:n].std()+1e-9)),1),'k',ks)
v2=vo.copy();rep=[];fin=0.;pos={l['id']:[l['t'],l['t']+len(C0[l['id']])/SR] for l in T};ids=[l['id'] for l in T]
for i in mal:
    l=G[i];o=R[i];x,s=fix.toma(o['f'] if 'f' in o else D[i]['f'],o['on'],o['off'],o['sa'],o['sd']);x=np.asarray(nueva(i,x),np.float32);v=VV.get(i,1.);d=len(x)/SR;z=ids.index(i);pe=max([pos[j][1] for j in ids[:z]] or [0]);ns=min([pos[j][0] for j in ids[z+1:]] or [N/SR]);lost=max(0,D[i]['s']-o['on'])/v
    pe=min(pe,max(pos[i][0],0)) if pe>pos[i][0] else pe
    t=max(pe+.02,l['t']-lost);r=1.
    if t+d>ns-.02:t=max(pe+.02,ns-.02-d)
    if t+d>ns-.02:
        r=min(1.12,d/max(.2,ns-.02-t));x=fix.tempo(x,r) if r>1.01 else x;d=len(x)/SR
    a=np.asarray(cad(l,x),np.float32);k=int(l['t']*SR);b=C0[i];v2[k:k+len(b)]-=b;k=int(t*SR);v2[k:k+len(a)]+=a;pos[i]=[t,t+len(a)/SR];sob=t+d-ns
    rep.append((i,round(l['t']+OFF,2),l['tx'][:40],'perdido ini',round(D[i]['s']-o['on'],2),'fin',round(o['off']-D[i]['e'],2),'vel base',v,'extra',round(r,2),'mueve',round(t-l['t'],2),'PISA %.2f'%sob if sob>.03 else ''))
for r in rep:print(*r)
Y,_=cadena(v2[:N,None]+F,ks)
# solo se tocan las ventanas de las frases rehechas
E,_=sf.read('final.wav',dtype='float32',always_2d=True) if os.path.exists('final.wav') else (None,0)
E=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','final.m4a','-f','f32le','-ac','2','-ar','48000','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
k0=int(round(OFF*SR));a,b=60*SR,80*SR;c=fftconvolve(E[k0+a:k0+b].mean(1),M[a+4800:b-4800].mean(1)[::-1],'valid');lag=int(c.argmax())-4800;g=float((E[k0+a+lag:k0+b+lag].mean(1)@M[a:b].mean(1))/(M[a:b].mean(1)**2).sum());print('final vs mezcla: desfase',lag,'gan',round(g,3))
W=np.zeros(N,np.float32)
for i in mal:
    l=G[i];a=min(l['t'],pos[i][0])-.06;b=max(l['t']+len(C0[i])/SR,pos[i][1])+.08;W[int(max(0,a)*SR):int(b*SR)]=1
h=int(.03*SR);W=np.convolve(W,np.hanning(h)/np.hanning(h).sum(),'same')[:,None];i0=k0+lag;m=min(N,len(E)-i0);E[i0:i0+m]=E[i0:i0+m]*(1-W[:m])+g*Y[:m]*W[:m]
print('pico',np.abs(E).max());os.makedirs('salida',exist_ok=True);sf.write('_f.wav',E,SR,subtype='PCM_24');subprocess.run(['ffmpeg','-v','error','-y','-i','_f.wav','-c:a','aac','-b:a','224k','-movflags','+faststart','salida/audio.m4a'],check=True)
sf.write('_v.wav',v2[:N],SR);json.dump(dict(mezcla=asr(r16('salida/audio.m4a')),voz=[[a+OFF,b+OFF,w] for a,b,w in asr(r16('_v.wav'))],pos=pos,mal=mal,dur=len(E)/SR),open('salida/w.json','w'),ensure_ascii=False)
