# nueva.py V : nar/n*.mp3 (narrador nuevo) + w/ (personajes) -> voz.wav en los tiempos de tl.json. Tempo <=1.08, colas completas
import json,re,sys,os,subprocess,unicodedata as U,numpy as np,soundfile as sf
from difflib import SequenceMatcher as SM
from num2words import num2words
from faster_whisper import WhisperModel
V=sys.argv[1];SR=48000;MX=1.08;T=json.load(open(V+'/tl.json'));L=T['L'];X={l['id']:l for l in json.load(open(V+'/L.json'))};BL=json.load(open(V+'/nar/bloques.json'));os.makedirs('salida',exist_ok=True)
nn=lambda s:re.sub(r'[^a-z0-9]','',''.join(c for c in U.normalize('NFD',s.lower()) if U.category(c)!='Mn'))
def rd(f,sr=SR): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
def toks(t):
    t=re.sub(r'(?<=\d)[., ](?=\d{3}\b)','',t);t=re.sub(r'\d+',lambda m:num2words(int(m[0]),lang='es'),t);return [nn(w) for w in re.split(r'[\s\-]+',t) if nn(w)]
m=WhisperModel('large-v3-turbo',device='cpu',compute_type='int8',cpu_threads=4);W={};bad=[]
for bi,ids in enumerate(BL):
    f=f'{V}/nar/n{bi}.mp3';x=rd(f);sg,_=m.transcribe(rd(f,16000),language='es',word_timestamps=True,beam_size=5,condition_on_previous_text=False);S=[(k,w.start,w.end) for s in sg for w in s.words for k in toks(w.word)]
    G=[(i,k) for i in ids for k in toks(X[i]['tx'])];mp={i+q:j+q for i,j,z in SM(None,[g[1] for g in G],[s[0] for s in S],autojunk=False).get_matching_blocks() for q in range(z)}
    pr={i:[] for i in ids};tot={i:0 for i in ids}
    for i,g in enumerate(G):
        tot[g[0]]+=1
        if i in mp: pr[g[0]].append(mp[i])
    h=240;e=np.sqrt((x[:len(x)//h*h].reshape(-1,h)**2).mean(1));th=np.percentile(e,95)*.03;cu=[0.]
    for a,b in zip(ids,ids[1:]):
        p=S[max(pr[a])][2] if pr[a] else cu[-1]+.5;q=S[min(pr[b])][1] if pr[b] else p+1.5;lo,hi=int(max(0,min(p,q)-.35)*200),int((max(p,q)+.35)*200);best=(0,(lo+hi)//2);c=0
        for i,v in enumerate(list(e[lo:hi]<th)+[False]):
            if v: c+=1
            else:
                if c>best[0]: best=(c,lo+i-c//2)
                c=0
        if best[0]<16: bad.append((a,'corte sin silencio'))
        cu.append(best[1]/200)
    cu.append(len(x)/SR)
    for k,i in enumerate(ids):
        r=len(pr[i])/tot[i];on=np.where(e[int(cu[k]*200):int(cu[k+1]*200)]>th)[0]
        if r<.8 or len(on)<20: bad.append((i,'palabras %.2f'%r,X[i]['tx'][:80]))
        if len(on)<20: continue
        s=max(cu[k],cu[k]+on[0]/200-.05);f_=min(cu[k+1],cu[k]+on[-1]/200+.3);y=x[int(s*SR):int(f_*SR)].copy();y[:480]*=np.linspace(0,1,480);n=int(min(.12,len(y)/SR/4)*SR);y[-n:]*=np.cos(np.linspace(0,np.pi/2,n));W[i]=(y,.3)
for f in __import__('glob').glob(V+'/nar/fix_*.mp3'):
    i=f.split('fix_')[1][:-4];x=rd(f);h=240;e=np.sqrt((x[:len(x)//h*h].reshape(-1,h)**2).mean(1));on=np.where(e>np.percentile(e,95)*.03)[0];y=x[max(0,on[0]*h-2400):on[-1]*h+14400].copy();y=np.pad(y,(0,max(0,on[-1]*h+14400-len(x))));y[:480]*=np.linspace(0,1,480);n=int(.12*SR);y[-n:]*=np.cos(np.linspace(0,np.pi/2,n));W[i]=(y.astype(np.float32),.3);print('sustituida',i,round(len(y)/SR,1))
def comp(y):   # compresion suave de estudio 2:1
    y=y*(.1/np.sqrt(np.mean(y[np.abs(y)>.01]**2)));return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','1','-i','-','-af','acompressor=threshold=-19dB:ratio=2:attack=6:release=110:knee=6:makeup=1','-f','f32le','-'],input=y.astype(np.float32).tobytes(),capture_output=True,check=True).stdout,np.float32).copy()
def corta(y,mx):   # acorta silencios internos >mx s con fundido cruzado
    h=240;e=np.sqrt((y[:len(y)//h*h].reshape(-1,h)**2).mean(1));s=e<np.percentile(e,95)*.02;o=[];p=0;i=0;K=960;M=int(mx*200)
    while i<len(s):
        if s[i]:
            j=i
            while j<len(s) and s[j]: j+=1
            if i and j<len(s) and j-i>M+10: o.append((p,(i+M//2)*h));p=(j-M//2)*h
            i=j
        else: i+=1
    o.append((p,len(y)));z=y[o[0][0]:o[0][1]]
    for a,b in o[1:]: q=y[a:b].copy();r=np.linspace(0,1,K);z=np.concatenate([z[:-K],z[-K:]*(1-r)+q[:K]*r,q[K:]])
    return z
N=int(round(T['total']*SR));vo=np.zeros(N+SR,np.float32);SP={};Y=[];ac=[]
for k,l in enumerate(L):
    i=l['id'];sl=(L[k+1]['a'] if k+1<len(L) else T['total']-.4)-l['a'];ta=0
    if l['q']=='na':
        if i not in W: continue
        y,ta=W[i];d=lambda y:len(y)/SR-ta+.12
        for mx in (.45,.32,.22):
            if d(y)<=sl: break
            y=corta(y,mx)
        r=d(y)/sl
        if r>1:
            if r>MX: bad.append((i,'no cabe ni a 1,08',round(r,3)))
            r=min(r,1.15);ac.append((i,round(r,3)));y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','1','-i','-','-af',f'rubberband=tempo={r:.4f}:formant=preserved:pitchq=quality','-f','f32le','-'],input=y.astype(np.float32).tobytes(),capture_output=True,check=True).stdout,np.float32).copy()
        O=l['b']-l['a']
        if d(y)<O*.93 and O>1.5:
            h=240;e=np.sqrt((y[:len(y)//h*h].reshape(-1,h)**2).mean(1));q=e<np.percentile(e,95)*.04;P=[];c=0
            for z,v in enumerate(q):
                if v: c+=1
                else:
                    if c>=14 and z-c>10: P.append((z-c//2)*h)
                    c=0
            ex=min(.35,max(0,O-d(y))/max(1,len(P)));K=480
            for z in reversed(P):
                A=y[:z].copy();B=y[z:].copy();A[-K:]*=np.linspace(1,0,K);B[:K]*=np.linspace(0,1,K);y=np.concatenate([A,np.zeros(int(ex*SR),np.float32),B])
            print('  alargada',i,'pausas',len(P),'+%.2f'%ex,'->',round(d(y),1),'de',round(O,1))
        if d(y)<(l['b']-l['a'])*.8 and l['b']-l['a']>2.5: bad.append((i,'mucho mas corta: marcas desplazadas',round(d(y),1),round(l['b']-l['a'],1)))
        y=comp(y)
    else: y=rd(f'{V}/w/{i}.flac')
    Y.append((l['a'],y,l['q']));SP.setdefault(l['q'],[]).append(y)
lim=lambda v:np.sqrt(np.mean(v[np.abs(v)>.01]**2));g={c:.1/lim(np.concatenate(v)) for c,v in SP.items()}
for t,y,c in Y: q=y*(g[c]*.5+.5*.1/lim(y));a=int(t*SR);b=min(len(vo),a+len(y));vo[a:b]+=q[:b-a]
sf.write(V+'/voz.wav',vo[:N],SR,subtype='FLOAT');print('aceleradas',len(ac),'max',sorted(ac,key=lambda z:-z[1])[:6]);print('AVISOS',len(bad));[print(' ',*b) for b in bad]
