from corta6 import *
import subprocess
def vel(y,v): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','1','-i','-','-af',f'atempo={v}','-f','f32le','-'],input=y.astype(np.float32).tobytes(),capture_output=True).stdout,np.float32).astype(float)
J=json.load(open('/home/claude/rec/buy4_v4bak/tl.json'));I=J['I'];VO=json.load(open('/home/claude/rec/buy4_v4bak/vo_es.json'));A=dict(np.load('/home/claude/rec/buy4_v4bak/au.npz'))
x,_=sf.read('/home/claude/tts/bg3.wav',dtype='float32');sf.write('/home/claude/rec/buy4_voz5/d039.wav',corta(x,0.,1.02,0.,1.18),SR)
ids=[g['id'] for n in range(3) for g in json.load(open(f'/home/claude/tts/bg{n}.json'))];nt=dict(d052=137.02,d053=137.39,d054=137.83)
GR=['x38c1c6','d032','d091','d113','d122','d164','d182','d193'];w=[]
for l in I:
    k=l['id']
    if k not in ids: continue
    y,_=sf.read(f'/home/claude/rec/buy4_voz5/{k}.wav');L=len(y)/SR;od=l['d'];v=1.15 if k in nt else min(1.15,max(.92,L/od));y=vel(y,round(v,3)) if abs(v-1)>.01 else y
    l['t']=nt.get(k,l['t']);A[k]=y*.11/np.sqrt((y[np.abs(y)>.01]**2).mean());f=800;m=len(y)//f;en=np.sqrt((y[:m*f].reshape(m,f)**2).mean(1));en=(en/(np.percentile(en,95)+1e-9)).clip(0,1)
    l['d']=max(od,round(len(y)/SR,2)) if k not in nt else round(len(y)/SR+.05,2);n=int(l['d']*60)+3;VO[k]['env']=[round(float(z),2) for z in en]+[0.]*max(0,n-len(en))
    w.append((k,l['t'],od,l['d'],round(len(y)/SR,2),round(v,2)))
print([z for z in w if z[2]!=z[3]])
F=sorted(I,key=lambda l:l['t']);mal=[(a['id'],b['id'],round(a['t']+len(A[a['id']])/SR-b['t'],2)) for a,b in zip(F,F[1:]) if a['t']+len(A[a['id']])/SR>b['t']+.02];print('solapes',mal)
print('vecinos gritos',[ (F[i]['id'],F[i+1]['id']) for i in range(len(F)-1) if F[i]['id'] in GR and F[i+1]['id'] in GR])
json.dump(J,open('tl.json','w'),ensure_ascii=False);json.dump(VO,open('vo_es.json','w'));np.savez('au.npz',**A);json.dump(GR,open('gritos.json','w'))
# trozos afectados
T_=int(round(J['FIN']*30))*2;b=[round(i*T_/104/2)*2 for i in range(105)];s=set()
for l,o in zip(I,json.load(open('/home/claude/rec/buy4_v4bak/tl.json'))['I']):
    if l['id'] in ids:
        a0,a1=(min(l['t'],o['t'])-.1)*60,(max(l['t']+l['d'],o['t']+o['d'])+.15)*60;s|={i for i in range(104) if b[i]<a1 and b[i+1]>a0}
s=sorted(s);print(len(s),s);json.dump(dict(b=b,s=s),open('/home/claude/rec/b4g.json','w'))
