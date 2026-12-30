"""audio.py CORTO → K_mus.wav (música+efectos) y K_sfx.wav (solo efectos)"""
import sys,numpy as np,soundfile as sf,math,subprocess
from scipy.signal import butter,sosfilt
from linea import *
sr=48000; K=sys.argv[1]; l=L(K); N=int((l.N/30)*sr); R=np.random.default_rng(3); X=np.zeros((N+sr*4,2))
T=lambda d:np.arange(int(d*sr))/sr; ff=lambda x,a,b,t='band':sosfilt(butter(2,[a,b] if t=='band' else a,t,fs=sr,output='sos'),x); fin=lambda x,d=.01:x*np.minimum(1,np.minimum(np.arange(len(x)),np.arange(len(x))[::-1])/(d*sr))
def pon(x,t,g=1.,pan=0.):
    i=int(max(0,t)*sr); x=x/max(1e-9,np.abs(x).max())*g; n=min(len(x),len(X)-i); X[i:i+n,0]+=x[:n]*min(1,1-pan); X[i:i+n,1]+=x[:n]*min(1,1+pan)
def tono(f0,f1,d,k=6,arm=(1,.3,.1)): t=T(d); f=f0*(f1/f0)**(t/d); p=2*np.pi*np.cumsum(f)/sr; return fin(sum(a*np.sin(p*(i+1)) for i,a in enumerate(arm))*np.exp(-k*t/d),.004)
def pop(p=1.): return tono(320*p,760*p,.10,3)
def clank(): t=T(.7); return fin(sum(a*np.sin(2*np.pi*f*t+i)*np.exp(-t*k) for i,(f,a,k) in enumerate(((410,1,9),(887,.8,11),(1370,.6,14),(2210,.45,18),(3650,.3,26))))+ff(R.normal(size=len(t)),1500,6000)*np.exp(-t*60)*.8,.002)
def cadena(d): x=np.zeros(int(d*sr)+sr//5); [x.__setitem__(slice(i,i+2400),x[i:i+2400]+ff(R.normal(size=2400),2200,6500)*np.exp(-np.arange(2400)/420)*R.uniform(.4,1)) for i in range(0,int(d*sr),int(.045*sr))]; return x
def buzz(): t=T(.55); s=sum(np.sign(np.sin(2*np.pi*f*t)) for f in(116,122)); return fin(ff(s,90,1500)*np.minimum(1,(.55-t)*12),.005)
def suma(L_):
    n=max(int(o*sr)+len(x) for o,x in L_); y=np.zeros(n)
    for o,x in L_: y[int(o*sr):int(o*sr)+len(x)]+=x
    return y
def ding(): return suma([(i*.075,tono(f,f,.65,5,(1,.35,.2,.08))) for i,f in enumerate((659,830.6,987.8,1318.5))])
def whoosh(d=.32): t=T(d); return fin(ff(R.normal(size=len(t)),500,3200)*np.sin(np.pi*t/d)**2,.01)
def splash(): t=T(1.4); return fin(ff(R.normal(size=len(t)),180,2600)*(np.exp(-t*5)+.35*np.exp(-t*1.6)),.004)
def siseo(d=1.6): t=T(d); return fin(ff(R.normal(size=len(t)),3500,9000)*np.exp(-t*1.4)*(.7+.3*np.sin(t*40)),.05)
def boom(): return tono(110,38,.7,5)
def tic(): return tono(1250,1150,.07,5)
def tada(): return suma([(i*.03,tono(f,f,1.1,3,(1,.5,.25,.12))) for i,f in enumerate((523.3,659.3,784,1046.5))])
pon(cadena(.6),0,.25); pon(clank(),.60,.6); pon(boom(),.60,.6)
for d in l.D: g_=.34 if d['ex'] not in('susto','enfado') else .42; pon(pop(.8 if d['w']=='H' else 1.15),d['t'],g_,-.2 if d['w']=='H' else .2)
c0=None
for t,c in l.cam:
    if c0 and c!=c0: pon(whoosh(),t-.10,.16)
    c0=c
for t,i in l.cur: pon(tono(300,620,.22,3),t+.16,.30); pon(tic(),t+.40,.25)
for i in range(3): pon(pop(.9+.15*i),l.reg[0]+i*2*PASO,.35)
for a,b,_ in l.bad: pon(buzz(),a,.42); pon(cadena(.28),a+.12,.22); pon(clank(),a+.36,.55); pon(splash(),a+.34,.50); pon(tono(150,48,.5,4),a+.34,.3) 
low=[b for b in l.bad if l.zh(b[0]+1)<4.5]
for a,*_ in low: pon(siseo(),a+.6,.22)
for a,_,_,i in l.ok: pon(ding() if i<4 else tada(),a,.45,0); pon(boom(),a+.60,.35)
for a in l.cta[:-1]: pon(tic(),a,.5); pon(boom(),a,.5); pon(tic(),a+PASO,.25)
for a,b,p,w in l.pr:
    if p=='gafas' and a<l.swap: pon(tono(900,1900,.25,3),a+.45,.22)
if l.swap<1e8: pon(whoosh(.5),l.swap-.12,.5); pon(cadena(.6),l.swap,.3); pon(clank(),l.swap+.60,.6); pon(boom(),l.swap+.6,.6)
if l.suel<1e8: pon(clank(),l.suel,.5); pon(tono(1100,260,1.3,1.2),l.suel+.1,.28); pon(splash(),l.suel+1.25,.6)
# lava de fondo
q=np.random.default_rng(8); t=0.
while t<l.fin: d=q.uniform(.08,.18); f=q.uniform(90,190); pon(tono(f,f*1.9,d,2),t,q.uniform(.03,.08),q.uniform(-.6,.6)); t+=q.uniform(.12,.5)
X=X[:N]; X[-int(.03*sr):]*=np.linspace(1,0,int(.03*sr))[:,None]; sf.write(f'/dev/shm/n3/{K}_sfx_.wav',X,sr)
subprocess.run(f'ffmpeg -v error -y -stream_loop -1 -i bucle.wav -t {N/sr} -ar {sr} -af "loudnorm=I=-17:TP=-3:LRA=7" -ar {sr} /dev/shm/n3/{K}_m.wav',shell=True)
m,_=sf.read(f'/dev/shm/n3/{K}_m.wav'); m=np.pad(m,((0,max(0,N-len(m))),(0,0)))[:N]; m[-int(.05*sr):]*=np.linspace(1,0,int(.05*sr))[:,None]; sf.write(f'/dev/shm/n3/{K}_mus_.wav',X*.9+m,sr)
for z,i in(('mus',-14),('sfx',-18)): subprocess.run(f'ffmpeg -v error -y -i /dev/shm/n3/{K}_{z}_.wav -af "loudnorm=I={i}:TP=-1.5:LRA=11,alimiter=limit=0.80:level=disabled" -ar {sr} -t {N/sr} {K}_{z}.wav',shell=True)
