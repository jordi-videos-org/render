import json,re,numpy as np,soundfile as sf,os
SR=48000;H=480
os.makedirs('/home/claude/rec/buy4_voz5',exist_ok=True)
def f0(x):
    r=[]
    for i in range(0,len(x)-2400,960):
        w=x[i:i+2400]
        if np.sqrt((w**2).mean())<.03: continue
        w=(w-w.mean())*np.hanning(2400);a=np.fft.irfft(np.abs(np.fft.rfft(w,8192))**2)[:800];lo,hi=SR//500,SR//70;k=lo+a[lo:hi].argmax()
        if a[k]>.35*a[0]: r.append(SR/k)
    return np.median(r) if r else 0
def ag(x): F=np.abs(np.fft.rfft(x))**2;q=np.fft.rfftfreq(len(x),1/SR);return F[(q>2500)&(q<8000)].sum()/F[(q>100)].sum()
T=json.load(open('/home/claude/rec/buy4_v4bak/tl.json'))['I'];TT={l['id']:l for l in T};A=np.load('/home/claude/rec/buy4_v4bak/au.npz');ts=sorted(l['t'] for l in T);R=[]
PP=[[(.16,1.44),(3.6,2.56),(5.45,5.93),(7.45,9.53),(10.78,11.26),(12.14,12.06),(18.04,18.44),(20.44,22.52),(24.72,25.84),(26.88,29.84),(31.71,32.19),(33.87,34.99),(36.34,35.62),(37.38,38.58),(40.19,41.15),(42.75,44.03),(45.11,45.43),(46.95,48.55),(50.3,50.3),(51.58,52.54),(54.41,54.89)],
[(.24,1.28),(2.48,3.68),(4.35,6.83),(8.43,9.71),(10.78,12.38),(13.9,14.3),(15.67,18.63),(19.43,20.95),(21.52,22.08),(23.04,22.56),(23.84,23.28),(24.62,26.06),(27.82,28.94),(30.22,30.78),(31.74,33.18),(34.08,34.72),(35.68,36.72),(38.0,37.52),(38.77,38.45)],
[(.72,1.92),(3.2,3.76),(5.33,6.45),(8.37,9.09),(9.93,10.57),(11.53,13.77),(14.94,16.38),(17.26,18.94),(19.99,20.31),(21.43,22.71),(23.75,24.23),(25.35,26.55),(28.24,28.64),(29.6,31.04),(32.68,32.92),(34.2,35.24),(37.14,38.18),(39.7,39.78)]]
if __name__=='__main__':
  for n in range(3):
    G=json.load(open(f'/home/claude/tts/bg{n}.json'));x,_=sf.read(f'/home/claude/tts/bg{n}.wav',dtype='float32')
    e=np.array([np.sqrt((x[i:i+H]**2).mean()) for i in range(0,len(x)-H,H)]);th=.012;vo=e>th
    # tramos de voz y silencios >=.12s
    sil=[];i=0
    while i<len(vo):
        if not vo[i]:
            j=i
            while j<len(vo) and not vo[j]: j+=1
            sil.append((i*.01,j*.01));i=j
        else: i+=1
    P=PP[n];assert len(P)==len(G),(n,len(P),len(G));sp=[(0,0,l,f) for f,l in P]
    cut=[0]
    for a,b in zip(sp,sp[1:]):
        c=[(min(q,b[3])-max(p,a[2]),p,q) for p,q in sil if q>a[2]+.1 and p<b[3] and q-p>.05];z=max(c) if c else None
        cut.append((z[1]+z[2])/2 if z else (a[2]+b[3])/2);
        if not z: print('SIN SILENCIO',n)
    cut.append(len(x)/SR)
    for g,a,b in zip(G,cut,cut[1:]):
        y=x[int(a*SR):int(b*SR)];v=np.where(np.array([np.sqrt((y[i:i+240]**2).mean()) for i in range(0,len(y)-240,240)])>.012)[0]
        y=y[max(0,v[0]*240-900):v[-1]*240+2000];sf.write(f'/home/claude/rec/buy4_voz5/{g["id"]}.wav',y,SR);l=TT[g['id']];sg=min([t for t in ts if t>l['t']+.01]+[447.7]);o=A[g['id']]
        z=y*.11/np.sqrt((y[np.abs(y)>.01]**2).mean());R.append((g['id'],g['c'],l['t'],l['d'],round(len(y)/SR,2),round(sg-l['t'],2),round(f0(o)),round(f0(z)),round(ag(o),3),round(ag(z),3),g['vtx']))
  for r in sorted(R,key=lambda r:r[2]): print(*r,'<<LARGA' if r[4]>r[5] else '')
