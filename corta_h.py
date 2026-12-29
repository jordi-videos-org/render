# voces del gancho (tiempos en segundos desde el fotograma 0)
import json,subprocess,numpy as np,soundfile as sf
SR=48000; R={}
for id,f,q,ca,tx,a,b,ws,v,t0,db in(('h1','H1','ch','grito','¡Nein, nein, nein!',0,1.0,[0,.24,.4],1.22,0,-1),('h2','H2','chh','risa','¡Sabe a chocolate! Me faltan tres.',4.5,7.9,[4.56,5.12,5.2,6.4,6.56,7.04],1.27,.86,0)):
    A=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'vo/{f}.mp3','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float); i0=int(a*SR); x=A[i0:int(b*SR)]; keep=np.ones(len(x),bool); e=np.sqrt(np.convolve(x*x,np.ones(960)/960,'same'))
    for i,j in np.where(np.diff((e<e.max()*10**(-32/20)).astype(int),prepend=0,append=0))[0].reshape(-1,2):
        if i>2000 and j<len(x)-3000 and j-i>int(.11*SR): m=(i+j)//2; r=j-i-int(.08*SR); keep[m-r//2:m-r//2+r]=False
    ix=np.where(e>e.max()*.03)[0]; keep[:max(0,ix[0]-100)]=False; keep[ix[-1]+700:]=False; cu=np.cumsum(keep); sf.write('/tmp/eh.wav',x[keep],SR); subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/eh.wav','-af',f'highpass=f=70,atempo={v}','-ar','48000','/tmp/eh2.wav'],check=True); y=sf.read('/tmp/eh2.wav')[0]; y[:100]*=np.linspace(0,1,100); y[-700:]*=np.linspace(1,0,700); y*=.11*10**(db/20)/np.sqrt((y[np.abs(y)>.01]**2).mean()); sf.write(f'public/shorts/evs/{id}.wav',y,SR); d=len(y)/SR
    R[id]=dict(id=id,quien=q,cara=ca,texto=tx,t=t0,d=round(d,3),pal=[round(max(0,min(d-.05,cu[min(len(x)-1,max(0,int(z*SR)-i0))]/SR/v)),2) for z in ws]); print(R[id])
json.dump(R,open('src/shorts/evs_h.json','w'),ensure_ascii=False)
