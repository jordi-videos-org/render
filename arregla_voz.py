import json,subprocess,numpy as np,soundfile as sf
T=json.load(open('tl_antes.json'));VO=json.load(open('vo_es.json'));A=dict(np.load('au.npz'));SR=48000;x,s=sf.read('/tmp/dup1.wav')
def vel(y,v): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','1','-i','-','-af',f'atempo={v}','-f','f32le','-'],input=y.astype(np.float32).tobytes(),capture_output=True).stdout,np.float32).astype(float)
C=dict(d037=(21.78,27.66,None,1.05,102.28),d039=(28.26,29.26,None,1.0,109.99),d042=(30.36,33.44,(1.36,1.66),1.15,114.0),d064=(107.48,108.60,None,1.0,160.69),d105=(109.32,112.07,(.45,1.05),1.12,221.62))
I=T['I']
for k,l in enumerate(I):
    if l['id'] not in C: continue
    a,b,q,v,t=C[l['id']];y=x[int((a-.05)*s):int((b+.12)*s)].copy()
    if q: i,j=int(q[0]*s),int(q[1]*s);f=480;y=np.concatenate([y[:i-f],y[i-f:i]*np.linspace(1,0,f)+y[j-f:j]*np.linspace(0,1,f),y[j:]])
    y=vel(y,v) if v!=1 else y
    n=len(y)//240;e=np.sqrt((y[:n*240].reshape(n,240)**2).mean(1));on=np.where(e>.012)[0];y=y[max(0,on[0]*240-900):on[-1]*240+2000]
    sf.write(f'voz_fix/{l["id"]}.wav',y,SR);f=800;m=len(y)//f;en=np.sqrt((y[:m*f].reshape(m,f)**2).mean(1));en=(en/(np.percentile(en,95)+1e-9)).clip(0,1)
    VO[l['id']]['env']=[round(float(z),2) for z in en];A[l['id']]=y*.11/np.sqrt((y[np.abs(y)>.01]**2).mean());l['t']=t;l['d']=round(len(y)/SR,2);sig=min(z['t'] for z in I[k+1:]);print(l['id'],t,l['d'],'fin',round(t+l['d'],2),'sig',sig,'ant',round(I[k-1]['t']+I[k-1]['d'],2),'OK' if t+l['d']<=sig+.02 else 'SOLAPA')
json.dump(T,open('tl.json','w'),ensure_ascii=False);json.dump(VO,open('vo_es.json','w'));np.savez('au.npz',**A)
