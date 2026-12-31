# python3 mix.py en|es -> mix_en.flac / mix_es.flac
import json,subprocess,os,sys,numpy as np,soundfile as sf
from scipy.ndimage import uniform_filter1d as uf,maximum_filter1d
from scipy.signal import butter,sosfilt
SR=48000;ID=sys.argv[1];T=json.load(open('tl.json'));A={l['id']:l for l in T['L']};N=int(round(T['total']*60))*800
def load(f,ini=0,dur=None):
    a=['ffmpeg','-v','error','-ss',str(ini)]+(['-t',str(dur)] if dur else [])+['-i',f,'-f','f32le','-ac','2','-ar',str(SR),'-'];return np.frombuffer(subprocess.run(a,capture_output=True).stdout,np.float32).reshape(-1,2).copy()
db=lambda x:20*np.log10(np.sqrt(np.mean(x[::7]**2))+1e-9)
os.makedirs('_t',exist_ok=True)
def mm(n,sh):return np.memmap(f'_t/{ID}_{n}.f32',np.float32,'w+',shape=sh)
hp=butter(2,75,'hp',fs=SR,output='sos');vo=mm('v',(N+SR*3,));mal=[]
FAN='cs ur gc ca dd ah yu su'.split()
POS={}
if ID=='es':
    import sys as _s;_s.path.insert(0,'..');import fix
    Lx=lambda l:np.fromfile('voz/w_es/'+l['id']+'.f32',np.float32)
    def ini0(x):
        q=np.flatnonzero(np.abs(x)>0);return max(0,q[0]/SR-.01)
    POS=fix.coloca([(l['id'],l['a'],len(Lx(l))/SR,False) for l in T['L']],T['total']-.3,g=.02)
for l in T['L']:
    i=int((POS[l['id']][0] if POS else l['a'])*SR);x=np.fromfile(('voz/w/' if ID=='en' else 'voz/w_es/')+l['id']+'.f32',np.float32)
    if ID=='es':
        r=POS[l['id']][1]
        if r>1.005:
            r=min(r,1.2);mal.append((l['id'],round(r,2))) if r>1.14 else 0
            x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'atempo={r}','-f','f32le','-'],input=x.tobytes(),capture_output=True).stdout,np.float32)
    x=x*(1.0 if l['c']=='na' else 1.05)
    if l['c'] in FAN: # fantasma: cola corta y suave, sin tapar la palabra
        y=np.zeros(len(x)+int(.6*SR),np.float32);y[:len(x)]+=x
        for d,g in((.043,.16),(.091,.12),(.157,.09),(.241,.06),(.337,.04)):k=int(d*SR);y[k:k+len(x)]+=sosfilt(butter(1,2600,'lp',fs=SR,output='sos'),x).astype(np.float32)*g
        x=y
    q=min(len(x),len(vo)-i);vo[i:i+q]+=x[:q]
print('lineas aceleradas de más:',mal);vo=vo[:N]
z=np.zeros((hp.shape[0],2))
for i in range(0,N,SR*20):q,z=sosfilt(hp,vo[i:i+SR*20],zi=z);vo[i:i+SR*20]=q
L='/mnt/user-data/outputs/music_lib/';F=lambda n:L+('kevin_macleod/' if '_' in n else 'freepd/')+n+'.mp3'
MU=[('x1',-9,'Cold Journey',20),('x7',-.2,'Lurking Sloth',0),('b1',-.4,'Managing Mischief',0),('c1',-.4,'Comic Game Loop - Mischief',0),('d1',-.4,'Busybody',0),('e1',-.4,'Going Bananas',0),('f1',-.4,'Journey of Hope',0),('g1',-.4,'Slice of Life',0),('h1',-.4,'Lurking Sloth',40),('h5',-.2,'Wisdom in the Sun',0),('i1',-.4,'Funshine',0),('j1',-.5,'Winter',0),('k1',-.4,"Burt's Requiem",0),('l1',-.4,'Busybody',40),('m1',-.5,'Heroic_Age',0),('m9',-.2,'Managing Mischief',50),('m11',-.4,'Wisdom in the Sun',50),('m13',-.2,'Cold Journey',40),('n1',-.4,'Finally See The Light',0)]
m=mm('m',(N,2));t0=[0 if i==0 else A[x[0]]['a']+x[1] for i,x in enumerate(MU)]+[T['total']];X=int(.6*SR)
for (k,d,n,so),a,b in zip(MU,t0,t0[1:]):
    tg=subprocess.run(['ffprobe','-v','error','-show_entries','format_tags:format=duration','-of','csv=p=0',F(n)],capture_output=True,text=True).stdout;assert 'Krux' not in tg,n
    nn=int((b-a+.6)*SR);s=load(F(n),so,nn/SR+1);
    if len(s)<nn:s0=load(F(n));print('bucle',n,len(s)/SR,nn/SR);s=np.concatenate([s]+[s0]*(1+nn//max(1,len(s0))))
    y=s[:nn].copy();act=np.abs(y).max(1)>.004;y*=10**((-24-db(y[act]))/20) # nivel constante por tema, sin compresor
    if a>0:y[:X]*=np.linspace(0,1,X)[:,None]**.7
    y[-X:]*=np.linspace(1,0,X)[:,None]**.7;i=int(a*SR);q=min(nn,N-i);m[i:i+q]+=y[:q];del s,y
HP=480;nb=N//HP;e=np.array([float(np.sqrt(np.mean(np.square(vo[k*HP:(k+1)*HP])))) for k in range(nb)],np.float32);hb=uf(maximum_filter1d((e>.012).astype(np.float32),50),30);MB=hb>.9
def dbm(x):
    a=[float(np.mean(np.square(x[k*HP:(k+1)*HP]))) for k in np.flatnonzero(MB)[::3]];return 10*np.log10(np.mean(a)+1e-12)
hab=lambda i,q:np.interp(np.arange(i,i+q)/HP,np.arange(nb),hb).astype(np.float32)
VV=dbm(vo);gm=10**((VV-19-(MM:=dbm(m)))/20)
for i in range(0,N,SR*10):m[i:i+SR*10]*=gm
rng=np.random.default_rng(1);tt=lambda d:np.arange(int(d*SR))/SR;P2=2*np.pi
ton=lambda f,d,k,at=.003:np.sin(P2*f*tt(d))*np.exp(-k*tt(d))*np.minimum(1,tt(d)/at)
band=lambda x,a,b:sosfilt(butter(2,[a,b],'bp',fs=SR,output='sos'),x)
def suma(d,ev):
    y=np.zeros(int(d*SR))
    for a,x in ev:i=int(a*SR);q=min(len(x),len(y)-i);y[i:i+q]+=x[:q]
    return y
def syn(n):
    if n=='clock':return suma(12.4,[(i*1.0+.02,ton(1850 if i%2==0 else 1380,.05,75)+.5*ton(420,.05,60)) for i in range(12)])
    if n=='heart':return suma(1.0,[(0,ton(58,.24,14)+.25*ton(116,.24,20)),(.22,.7*ton(54,.24,16)+.2*ton(108,.24,20))])
    if n=='radar':return ton(980,.9,5,.01)+.4*ton(1960,.9,9,.01)
    if n=='cristal':return suma(.35,[(0,band(rng.standard_normal(int(.04*SR)),1800,9000)*np.exp(-tt(.04)*110)*1.4)]+[(rng.uniform(.01,.2),ton(rng.uniform(2800,6000),.08,50)*rng.uniform(.1,.4)) for _ in range(9)])
    if n=='rotura':return suma(1.8,[(0,band(rng.standard_normal(int(.25*SR)),900,9000)*np.exp(-tt(.25)*22)*1.3),(0,ton(75,.4,11)*1.1)]+[(rng.uniform(.02,1.5)**1.4,ton(rng.uniform(2400,6500),.16,28)*rng.uniform(.08,.42)) for _ in range(75)])
D='/home/claude/frb/nv/sfx/';C={};fx=m;E_=0.
for t,n,g in json.load(open('sfx.json')):
    if n not in C:
        x=syn(n);x=load(D+n+'.flac') if x is None else np.repeat(np.asarray(x)[:,None],2,1).astype(np.float32)
        lim=dict(crowd_cheer=3,crowd_applause=3.5,crowd_ooh=2,riser=1.8,record_scratch=1.2,impact_big=2,rope_strain=1.6,sand_land=2.4,sub_drop=2).get(n,13);x=x[-int(1.8*SR):] if n=='riser' else x[:int(lim*SR)];x=x.copy();k=min(len(x)//3,int(.12*SR));x[-k:]*=np.linspace(1,0,k)[:,None]
        if n=='riser':x[:k]*=np.linspace(0,1,k)[:,None]
        pk=np.sort(np.abs(x).ravel())[-max(1,len(x)//2000)];C[n]=(x/pk).astype(np.float32)
    x=C[n];i=int(t*SR)
    if t<0:x=x[-i:];i=0
    if i<N:q=min(len(x),N-i);w=x[:q]*(10**((g-3.5*hab(i,q))/20)).astype(np.float32)[:,None];fx[i:i+q]+=w
for i in range(0,N,SR*10):m[i:i+SR*10]+=vo[i:i+SR*10][:,None]
m[-int(.4*SR):]*=np.linspace(1,0,int(.4*SR))[:,None].astype(np.float32)

with sf.SoundFile('_p.wav','w',SR,2,'FLOAT') as W_:
    for i in range(0,N,SR*10):W_.write(np.asarray(m[i:i+SR*10]))
C.clear();del m,fx,vo
def ana(f):r=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.splitlines();return float([q for q in r if q.strip().startswith('I:')][-1].split()[1]),float([q for q in r if 'Peak:' in q][-1].split()[1])
I,tp=ana('_p.wav');g=min(-14.5-I,-1.6-tp+3.0) # como mucho 2 dB de picos sueltos al limitador
subprocess.run(['ffmpeg','-v','error','-y','-i','_p.wav','-af',f'volume={g}dB,aresample=192000,alimiter=limit=0.82:level=0:attack=2:release=40,aresample=48000','-sample_fmt','s16',f'mix_{ID}.flac'])
print(ID,'antes LUFS/TP',I,tp,'gan',round(g,1),'final',ana(f'mix_{ID}.flac'),'voz sobre música 19 dB','dur',N/SR);os.remove('_p.wav');[os.remove(f'_t/{ID}_{k}.f32') for k in 'vm']
