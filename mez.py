import numpy as np,json,subprocess
from tl import rd,DUR
SR=48000;N=int(DUR*SR);vo=np.load('/dev/shm/3dm_vo.npy');r=np.random.default_rng(3)
M='/mnt/user-data/outputs/music_lib/freepd/'
def flt(x,lo,hi):
    F=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);F*=(1/(1+(lo/np.maximum(f,1))**4))*(1/(1+(f/hi)**4));return np.fft.irfft(F,len(x))
def rms(x): return np.sqrt(np.mean(x**2)+1e-12)
mu=np.zeros(N)
for f,a,b,o in(('Managing Mischief',0,23.75,0),('Busybody',23.55,41.6,0),('Attic Secrets',41.4,DUR,0)):
    x=rd(M+f+'.mp3')[int(o*SR):];s=np.argmax(np.abs(x)>.02);x=x[s:s+int((b-a)*SR)].astype(float)
    e=np.sqrt(np.convolve(x**2,np.ones(SR)/SR,'same')+1e-9);x*=.03/np.maximum(e,.006)**.75*.03**-.25*1.0
    x*=1/rms(x);k=int(.2*SR);x[-k:]*=np.linspace(1,0,k);
    if a>0: x[:k]*=np.linspace(0,1,k)
    i=int(a*SR);mu[i:i+len(x)]+=x[:N-i]
act=np.abs(vo)>.01;vr=rms(vo[act]);mu*=vr*10**(-19/20)
fx=np.zeros(N)
def pon(t,x,g):
    i=int(t*SR);x=x[:max(0,N-i)];fx[i:i+len(x)]+=x*g/(np.abs(x).max()+1e-9)
T=lambda d:np.arange(int(d*SR))/SR
def golpe(f=70,d=.35): t=T(d);return np.sin(2*np.pi*(f*t+f*.35*(1-np.exp(-t*30))/30*10))*np.exp(-t*13)+.25*flt(r.normal(size=len(t)),200,2500)*np.exp(-t*45)
def whoosh(d=.4,lo=300,hi=2600): t=T(d);return flt(r.normal(size=len(t)),lo,hi)*np.sin(np.pi*t/d)**2
def pop(f=520): t=T(.13);return np.sin(2*np.pi*(f*t+f*2.4*t*t))*np.exp(-t*32)
def metal(d=.7): t=T(d);return sum(np.sin(2*np.pi*f*t)*np.exp(-t*k) for f,k in((612,6),(1430,9),(2210,12),(3305,16)))
def tin(f): t=T(.35);return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.76*t))*np.exp(-t*16)
def roce(d): t=T(d);return flt(r.normal(size=len(t)),500,2600)*np.abs(np.sin(np.pi*t/d))**1.3
k=0
while k*np.pi/15<2.9: pon(k*np.pi/15,roce(.20),.050+.012*(k%2)); k+=1
pon(0,golpe(60,.3),.10); from math import inf
pon(1.35,metal(),.085);pon(1.40,whoosh(.5),.05);pon(2.05,pop(420),.06);pon(2.67,golpe(90,.2),.06);pon(2.95,whoosh(.6),.05)
pon(7.55,whoosh(.25,800,5000),.05);pon(7.97,metal(.9),.10);pon(7.97,golpe(80),.09)
pon(9.75,pop(500),.06);pon(11.05,roce(.95),.06);pon(11.62,pop(760),.08);pon(11.64,tin(1320),.05);pon(12.62,pop(620),.05)
for j in range(6): pon(13.2+j*.12,pop(480+60*j),.022)
pon(19.7,golpe(55,.5),.08);pon(22.35,golpe(75,.3),.07);pon(22.36,tin(990),.04)
for t,f in((24.6,2093),(25.5,2637),(26.7,2349),(27.9,2093)): pon(t,tin(f),.016)
pon(31.62,golpe(65,.5),.11)
for j in range(9): pon(31.66+j*.05,tin(1900+170*(j%4)),.018)
pon(32.26,golpe(60,.4),.09);pon(32.95,pop(560),.05)
for j in range(6): pon(33.0+j*.27,tin(2400),.016)
pon(34.76,pop(700),.05)
for j in range(14): pon(37.65+j*.19,roce(.10),.013)
pon(41.5,whoosh(.4),.03)
for j in range(5): pon(49.95+j*.22,golpe(140,.12),.025)
pon(51.6,whoosh(.35,900,4500),.03);pon(54.0,whoosh(.2),.03);pon(54.26,golpe(95,.3),.16);pon(54.27,flt(r.normal(size=4800),900,4000)*np.exp(-np.arange(4800)/600),.06)
for j,g in enumerate((.05,.035,.022,.012)): pon(59.0+j*.52,pop(620+40*j),g)
fx=fx*vr/.12*1.0
x=vo+mu+fx;print('voz',20*np.log10(vr),'mus-voz',20*np.log10(rms(mu[SR:])/vr),'fx pico',np.abs(fx).max())
b=int(.35*SR);x[-b:]*=np.linspace(1,0,b);x.astype(np.float32).tofile('/dev/shm/3dm.f32')
O=['ffmpeg','-hide_banner','-y','-f','f32le','-ar','48000','-ac','1','-i','/dev/shm/3dm.f32'];e=subprocess.run(O+['-af','loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr;j=json.loads(e[e.rindex('{'):e.rindex('}')+1])
subprocess.run(O+['-af',f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true",'-ar','48000','-ac','2','-c:a','aac','-b:a','256k','mez.m4a'],capture_output=True)
e=subprocess.run(['ffmpeg','-hide_banner','-i','mez.m4a','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;print(e[e.rindex('Summary'):][:420])
