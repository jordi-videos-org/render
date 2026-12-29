import numpy as np,subprocess,json
def rd(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
W={k:rd(f'voz/{k}.mp3') for k in 'npyv'}
# id: (quien, toma, ini, fin, inicio en el vídeo)
C=[('a1','na','n',0,3.02,.10),('a2','br','p',0,2.38,3.45),('a3','ar','p',2.50,5.52,6.15),('a4','na','n',3.58,6.66,9.45),('a5','na','n',6.98,11.09,12.75),('a6','na','n',11.28,15.38,17.15),('a7','na','n',15.45,17.05,21.75),
('b1','na','n',17.25,22.09,23.95),('b2','mx','p',5.62,7.84,29.05),('b4','na','n',22.25,23.63,33.15),('b5','ch','p',7.92,10.2,34.85),('b6','na','n',23.83,27.62,37.45),
('p1','na','v',0,3.05,41.75),('p2','br','v',3.25,8.60,45.05),('p3','co','v',9.55,12.50,50.85),('p4','br','v',13.42,16.1,55.0)]
Y=[('ar',.07,.67,0),('us',1.47,2.24,.03),('it',2.44,3.05,.05),('fr',5.52,6.27,.02),('es',6.37,7.05,.06),('de',7.67,8.35,.09),('br',9.23,9.85,.04)]
for q,a,b,o in Y: C.append(('b3'+q,q,'y',a,b,31.65+o))
DUR=61.0;N=int(DUR*48000);vo=np.zeros(N,np.float32);L={};ENV={}
for i,q,k,a,b,t in C:
    x=W[k][int(a*48000):int(b*48000)].copy();f=480;x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f);pk=np.sqrt(np.mean(x[np.abs(x)>.02]**2)) if (np.abs(x)>.02).any() else 1;x*=.12/pk*(.62 if i.startswith('b3') else 1);s=int(t*48000);vo[s:s+len(x)]+=x
    L[i]=dict(q=q,t=t,d=round(len(x)/48000,3));e=ENV.setdefault(q,np.zeros(int(DUR*30)+2))
    for n in range(int(t*30),int((t+len(x)/48000)*30)+1):
        z=int((n/30-t)*48000);w=x[max(0,z-600):max(0,z+1000)]
        if len(w): e[n]=max(e[n],float(np.sqrt(np.mean(w**2)))/.17)
json.dump(dict(DUR=DUR,L=L,ENV={q:[round(min(1,float(v)),2) for v in e] for q,e in ENV.items() if q!='na'}),open('tl.json','w'));np.save('/dev/shm/3dm_vo.npy',vo)
K=sorted(L.values(),key=lambda l:l['t']);print([(k,round(l['t'],2),round(l['t']+l['d'],2)) for k,l in L.items()])
