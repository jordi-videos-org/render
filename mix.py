import json,subprocess,os,numpy as np,soundfile as sf
from scipy.ndimage import uniform_filter1d as uf,maximum_filter1d
from scipy.signal import butter,sosfilt
SR=48000;T=json.load(open('tl.json'));A={l['id']:l for l in T['L']};N=int(round(T['total']*SR))
def load(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
db=lambda x:20*np.log10(np.sqrt(np.mean(x[::7]**2))+1e-9)
hp=butter(2,75,'hp',fs=SR,output='sos')
# voz
vo=np.zeros(N+SR*3,np.float32)
def nopair(): 
    y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','voz/no.mp3','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.float32);W=json.load(open('voz/asr/no.json'));return y
for l in T['L']:
    if l['c']=='all': continue
    x=np.fromfile(f"voz/w/{l['id']}.f32",np.float32);i=int(l['a']*SR);vo[i:i+len(x)]+=x*(1.0 if l['c']=='na' else 1.06)
# NO! a coro: trozos por silencio
y=nopair();h=480;e=np.sqrt((y[:len(y)//h*h].reshape(-1,h)**2).mean(1))>.02;S=[];i=0
while i<len(e):
    if e[i]:
        j=i
        while j<len(e) and e[j:j+18].any():j+=1
        if j-i>9:S.append((max(0,i-2),j+4))
        i=j
    else:i+=1
print('NO:',len(S),[round((b-a)/100,2) for a,b in S]);i0=int(A['n3']['a']*SR);rng=np.random.default_rng(3);co=np.zeros(3*SR,np.float32)
for k,(a,b) in enumerate(S):
    x=y[a*h:b*h].copy();x=x/np.abs(x).max()*.34
    for d,g in((0,1.),(.035+.012*k,.6),(.08+.01*k,.35)):
        q=int((d+.01*k)*SR);co[q:q+len(x)]+=x*g
co=np.tanh(co/np.sqrt((co[np.abs(co)>.02]**2).mean())*.8)/.8*.17;print('coro',np.abs(co).max());vo[i0:i0+len(co)]+=co
if not S: raise SystemExit('sin NO')
vo=sosfilt(hp,vo[:N]).astype(np.float32);sf.write('voz.wav',vo,SR)
F='mus/'
Z=lambda k:A[k]['b'];Q=lambda k:A[k]['a'];SE={x['k']:x['a'] for x in T['S']};W=lambda k,p:A[k]['w'][p]
MU=[(0,'Funshine',0),(Q('a2')-.10,None,0),(Q('a3')-.05,'Busybody',0),(Q('a10')+.75,'Find Them',0),(SE['d1'],'Honor Bound',0),(SE['d2'],'Going Bananas',0),(Q('c9')-.3,None,0),(Q('c10')-.05,'Managing Mischief',62),(SE['d3'],'Managing Mischief',0),(SE['hug'],'Slice of Life',0),(SE['food'],'Lurking Sloth',0),(Q('f4')+.02,None,0),(Q('f5')-.02,"Burt's Requiem",0),(SE['din'],'Going Bananas',62),(SE['mon'],'Slice of Life',60),(Z('h3')+.05,'Lurking Sloth',70),(Q('h9')-.05,'Funshine',30),(SE['euro'],'Busybody',30),(SE['army'],'Honor Bound',40),(Q('j4')-.1,'Managing Mischief',30),(SE['song'],'Funshine',62),(Q('k5')-.12,None,0),(Q('k6')-.7,'Going Bananas',0),(SE['foot'],'Find Them',62),(Q('l6')-.15,'Go On Without Me',0),(SE['d7'],'Find Them',20),(Q('m6')-.05,'Busybody',0),(Q('m16')-.05,'Lurking Sloth',34),(Q('m20')-.02,'Finally See The Light',40),(SE['end'],'Slice of Life',30),(Q('n3')-.03,None,0),(Q('n4')-.05,'Busybody',55),(Q('n5')-.55,'Funshine',0),(Z('n5')+.13,None,0),(Q('n6')-.12,'Busybody',10)]
m=np.zeros((N,2),np.float32);ca={}
for (a,n,so),b in zip(MU,[x[0] for x in MU[1:]]+[T['total']]):
    print(round(a,1),n)
    if n is None: continue
    au=subprocess.run(['ffprobe','-v','error','-show_entries','format_tags','-of','csv=p=0',F+n+'.mp3'],capture_output=True,text=True).stdout
    assert 'Krux' not in au,n
    if n not in ca: s=load(F+n+'.mp3');e=np.sqrt(uf((s**2).mean(1),3*SR)+1e-9);k0=int(np.argmax(np.abs(s).max(1)>.02));s*=np.clip(10**(-24/20)/e,.3,5.)[:,None].astype(np.float32);ca[n]=s[k0:]
    s=ca[n];s=s[int(min(so,max(0,len(s)/SR-(b-a)-2,0))*SR):];nn=int((b-a)*SR);y=np.zeros((nn,2),np.float32);p=0;X=int(.5*SR)
    while p<nn:
        q=min(nn-p,len(s));z=s[:q].copy()
        if p:z[:min(X,q)]*=np.linspace(0,1,min(X,q))[:,None]
        if q==len(s):z[-X:]*=np.linspace(1,0,X)[:,None]
        y[p:p+q]+=z;p+=max(1,q-(X if q==len(s) else 0))
    fi,fo=int(.012*SR),int(.09*SR);y[:fi]*=np.linspace(0,1,fi)[:,None];y[-fo:]*=np.linspace(1,0,fo)[:,None];i=int(a*SR);q=min(nn,N-i);m[i:i+q]+=y[:q]
ca.clear();vv=maximum_filter1d((np.sqrt(uf(vo**2,int(.03*SR))+1e-12)>.012).astype(np.float32),int(.5*SR));vv=uf(vv,int(.3*SR));hab=vv>.9
hm=hab&(np.abs(m).max(1)>1e-5);m*=10**((db(vo[hab])-19-db(m[hm]))/20)
# efectos
rng=np.random.default_rng(1);tt=lambda d:np.arange(int(d*SR))/SR;P2=2*np.pi
nz=lambda n:rng.standard_normal(n)
def band(x,a,b):return sosfilt(butter(2,[a,b],'bp',fs=SR,output='sos'),x)
def ton(f,d,k,at=.003):t=tt(d);return np.sin(P2*f*t)*np.exp(-k*t)*np.minimum(1,t/at)
def suma(d,ev):
    y=np.zeros(int(d*SR))
    for a,x in ev:
        i=int(a*SR);q=min(len(x),len(y)-i)
        if q>0:y[i:i+q]+=x[:q]
    return y
def glis(f0,f1,d,k=3):t=tt(d);f=f0*(f1/f0)**(t/d);return np.sin(P2*np.cumsum(f)/SR)*np.exp(-k*t)*np.minimum(1,t/.004)
def S_(n):
    if n=='pop':return glis(420,900,.09,16)
    if n=='count':return suma(1.7,[(i*.045,ton(1300+i*14,.04,70)*.6) for i in range(36)])
    if n=='ding':return ton(1318,.9,5)+.5*ton(1976,.9,6)+.25*ton(2637,.9,8)
    if n=='hit':return suma(.5,[(0,ton(70,.5,8)),(0,band(nz(int(.15*SR)),150,1800)*np.exp(-tt(.15)*30))])
    if n=='bell':return sum(a_*ton(f,3.2,k) for f,a_,k in((262,1,1.1),(524,.6,1.5),(655,.4,2),(786,.35,2.4),(1048,.25,3)))
    if n=='powerdown':return glis(520,48,1.1,1.6)+.3*glis(1040,96,1.1,2.4)
    if n=='switch':return suma(.12,[(0,ton(2200,.03,120)),(.03,ton(900,.05,70))])
    if n=='slide':return glis(300,760,.5,2.2)*.8
    if n=='wave':t=tt(4);return band(nz(len(t)),200,2400)*np.sin(np.pi*t/4)**2*(.6+.4*np.sin(P2*.5*t))
    if n=='boat':t=tt(2.6);return (np.sign(np.sin(P2*52*t))*.3+uf(nz(len(t)),70)*2)*np.sin(np.pi*t/2.6)**.6
    if n=='train':
        c=lambda g:band(nz(int(.11*SR)),500,3600)*np.exp(-tt(.11)*26)*g;return suma(6,[(i*.17,c(1 if i%4==0 else .55)) for i in range(34)])*np.minimum(1,tt(6)/.4)*np.minimum(1,(6-tt(6))/.6)
    if n=='traincome':t=tt(1.5);e=np.minimum(1,t/.05)*np.where(t<.45,1,np.where(t<.6,.05,np.minimum(1,(1.5-t)/.3)));return e*sum(np.sin(P2*f*t+.6*np.sin(P2*5*t))/3 for f in(466,554,698))+band(nz(len(t)),1500,5000)*e*.12
    if n=='screech':t=tt(1.2);return (np.sin(P2*np.cumsum(2300-700*t+40*np.sin(P2*31*t))/SR)+.5*np.sin(P2*np.cumsum(3100-900*t)/SR))*np.minimum(1,t/.05)*np.exp(-1.8*t)*.6+band(nz(len(t)),1500,5000)*np.exp(-2.5*t)*.3
    if n=='steam':t=tt(1.6);return band(nz(len(t)),1800,9000)*np.minimum(1,t/.03)*np.exp(-2.4*t)
    if n=='stamp':return suma(.5,[(0,ton(82,.4,12)*1.3),(0,band(nz(int(.09*SR)),200,3000)*np.exp(-tt(.09)*45))])
    if n=='windsnow':t=tt(7);x=nz(len(t));return band(x,250,1100)*(.5+.5*np.sin(P2*.21*t)**2)*np.sin(np.pi*t/7)**.7
    if n=='hop':return suma(.8,[(0,glis(260,560,.16,8)),(.38,glis(300,640,.16,8))])
    if n=='squish':t=tt(.3);return band(nz(len(t)),300,1500)*np.sin(np.pi*t/.3)*.7+glis(320,150,.3,6)
    if n=='kiss':return suma(.3,[(0,band(nz(int(.07*SR)),1800,5200)*np.sin(np.pi*tt(.07)/.07)*.6),(.06,glis(900,2100,.06,10)),(.12,ton(2600,.06,60)*.6)])
    if n=='bus':t=tt(3.6);return (sum(np.sin(P2*f*(1.03-.02*t/3.6)*t+np.sin(P2*7*t)*.3)/i for i,f in enumerate((58,116,174,232),1))+uf(nz(len(t)),30)*2.2)*np.sin(np.pi*t/3.6)**1.2
    if n=='boil':t=tt(6);return suma(6,[(rng.uniform(0,5.8),glis(rng.uniform(250,500),rng.uniform(600,1000),.05,30)*rng.uniform(.3,1)) for _ in range(150)])*np.sin(np.pi*t/6)**.4
    if n=='sting':return sum(ton(f,1.6,2.2,.01) for f in(110,155.6,220,311))*.5
    if n=='heart':return suma(2.6,[(b+d,ton(58,.2,16)*g) for b in(0,.85,1.7) for d,g in((0,1),(.2,.7))])
    if n=='snap':return suma(.9,[(0,band(nz(int(.05*SR)),900,9000)*np.exp(-tt(.05)*90)*1.6)]+[(rng.uniform(.004,.10),band(nz(int(.03*SR)),1500,9000)*np.exp(-tt(.03)*140)*rng.uniform(.4,1)) for _ in range(16)]+[(rng.uniform(.25,.8),ton(rng.uniform(2500,5000),.05,70)*rng.uniform(.05,.18)) for _ in range(18)])
    if n=='plop':return suma(.4,[(0,glis(700,240,.12,12)),(.1,glis(260,620,.12,12)*.7)])
    if n=='plates':return suma(2,[(i*.13+rng.uniform(0,.04),(ton(rng.uniform(1700,3300),.25,20)+.4*ton(rng.uniform(3500,5000),.25,30))*rng.uniform(.4,.8)) for i in range(14)])
    if n=='pour':t=tt(1.);return band(nz(len(t)),500,2600)*np.sin(np.pi*t)**.6*.6+suma(1.,[(i*.05,glis(500+i*22,800+i*30,.05,24)*.5) for i in range(18)])
    if n=='coin':return ton(1976,.5,9)+.7*suma(.5,[(.06,ton(2637,.44,8))])
    if n=='coins':return suma(2.4,[(rng.uniform(0,1.9)**1.,(ton(rng.uniform(2200,5200),.22,24)+.5*ton(rng.uniform(5200,7600),.22,34))*rng.uniform(.15,.6)) for _ in range(75)])
    if n=='shrink':return glis(900,130,.6,3)
    if n=='thud':return suma(.5,[(0,ton(62,.45,10)*1.4),(0,uf(nz(int(.12*SR)),25)*4*np.exp(-tt(.12)*30))])
    if n=='vault':return suma(1.8,[(i*.12,ton(1500,.03,90)*.5) for i in range(9)]+[(1.2,ton(74,.6,7)*1.4+.4*ton(330,.6,9)+.3*ton(517,.6,10))])
    if n=='cards':return suma(1.2,[(i*.13,band(nz(int(.06*SR)),900,6000)*np.sin(np.pi*tt(.06)/.06)) for i in range(7)])
    if n=='sheep':
        t=tt(1.0);f=430-60*t+18*np.sign(np.sin(P2*9*t));ph=P2*np.cumsum(f)/SR;x=sum(np.sin(k*ph)/k**.8*g for k,g in((1,.5),(2,1),(3,.9),(4,.5),(5,.4)));return x*np.minimum(1,t/.05)*np.minimum(1,(1.-t)/.18)*(.7+.3*np.sin(P2*9*t))
    if n=='fanfare':
        b=lambda f,d:sum(np.sin(P2*f*k*tt(d))/k for k in range(1,7))*np.minimum(1,tt(d)/.015)*np.minimum(1,(d-tt(d))/.06);return suma(1.9,[(0,b(392,.13)),(.15,b(392,.13)),(.3,b(392,.13)),(.45,b(523,.55)),(.45,b(659,.55)*.7),(1.02,b(587,.18)),(1.22,b(784,.65)),(1.22,b(523,.65)*.7)])*.5
    if n=='buzzer':t=tt(.7);return np.sign(np.sin(P2*118*t))*np.minimum(1,t/.01)*np.minimum(1,(.7-t)/.05)*.6+.3*np.sin(P2*236*t)
    if n=='whistle':t=tt(.7);return np.sin(P2*2650*t+3*np.sin(P2*32*t))*np.minimum(1,t/.02)*np.minimum(1,(.7-t)/.05)
    if n=='run':return suma(2.6,[(i*.17,ton(120+20*(i%2),.1,36)) for i in range(15)])
    if n.startswith('tick'):s=[523,587,659,698,784,880,988,1047][int(n[4:])];return ton(s,.28,13)+.35*ton(2*s,.28,18)
    if n=='clock':return suma(8,[(i*.5,ton(1900 if i%2==0 else 1400,.05,75)) for i in range(16)])
    if n=='magic':return suma(1.9,[(i*.055,ton(f,.9,5)*.55) for i,f in enumerate([784,988,1175,1568,1976,2349,3136,3951])])
    if n=='plane':t=tt(4);return (uf(nz(len(t)),16)*2+.3*np.sin(P2*170*t))*np.sin(np.pi*t/4)**1.1
    raise SystemExit('efecto? '+n)
D='sfx/';BK=dict(scratch='record_scratch',boom='impact_big',whoosh='whoosh_fast',riser='riser',crowd='crowd_cheer');C={};fx=np.zeros((N,2),np.float32);rep={}
for t,n,g in json.load(open('m/sfx.json')):
    if n not in C:
        x=load(D+BK[n]+'.flac') if n in BK else np.repeat(np.asarray(S_(n))[:,None],2,1).astype(np.float32)
        lim=dict(crowd=3.2,riser=1.6,scratch=1.2,boom=1.8).get(n,8);x=x[:int(lim*SR)].copy();k=min(len(x)//3,int(.10*SR));x[-k:]*=np.linspace(1,0,k)[:,None]
        if n=='riser':x=x[-int(1.2*SR):] if len(x)>1.2*SR else x
        pk=np.sort(np.abs(x).ravel())[-max(1,len(x)//2000)];C[n]=(x/pk*.5).astype(np.float32)
    x=C[n];i=int(t*SR)
    if i>=N:continue
    q=min(len(x),N-i);fx[i:i+q]+=x[:q]*10**((g-1)/20)
C.clear();fx*=(10**((-4*vv)/20)).astype(np.float32)[:,None];mu_vo=db(vo[hab])-db(m[hm])
y=m+fx;y+=vo[:,None];y[-int(.5*SR):]*=np.linspace(1,0,int(.5*SR))[:,None];sf.write('_p.wav',y,SR,subtype='FLOAT')
def ana(f):
    r=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.splitlines();return float([q for q in r if q.strip().startswith('I:')][-1].split()[1]),[q for q in r if 'Peak:' in q][-1].split()[1]
g=-14-ana('_p.wav')[0]
for _ in range(3):
    subprocess.run(['ffmpeg','-v','error','-y','-i','_p.wav','-af',f'volume={g}dB,aresample=192000,alimiter=limit=0.8:level=0:attack=4:release=60,aresample=48000','-c:a','flac','-sample_fmt','s16','mix.flac']);I,tp=ana('mix.flac')
    if abs(I+14)<.25:break
    g+=-14-I
m+=fx;m*=np.float32(10**(g/20));np.clip(m,-1,1,out=m);sf.write('fondo.flac',m,SR,subtype='PCM_16');os.remove('_p.wav');print('LUFS',I,'TP',tp,'musica bajo voz',round(float(mu_vo),1),'pistas',sorted({x[1] for x in MU if x[1]}),'dur',N/SR)
