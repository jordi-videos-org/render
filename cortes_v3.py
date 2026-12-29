# corrige 3 frases mal cortadas (Messi / go home / kebab) sin tocar el resto de tiempos
import sys,json,subprocess;sys.path.insert(0,'/home/claude/rec');from comun_tl import *
def saca(i,ps,v=1.):
    x,_=sf.read('/tmp/sq2.wav',dtype='float32');y=np.concatenate([np.concatenate([np.zeros(int(s*SR),np.float32),(lambda z:z*np.minimum(1,np.minimum(np.arange(len(z))/480,np.arange(len(z))[::-1]/960)).astype(np.float32))(x[int(a*SR):int(b*SR)])]) for a,b,s in ps])
    sf.write('/tmp/c.wav',y,SR);subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/c.wav','-af',f'atempo={v}','-ar','48000',W+i+'.wav'],check=True);return prep(i,.6)
N={'s11_4':(267.2,saca('s11_4',[(104.18,104.97,0),(105.05,106.81,.07)],1.12)),'s11_5':(269.62,saca('s11_5',[(101.60,103.71,0)],1.08)),'s14_4':(324.1,saca('s14_4',[(107.37,109.12,0),(109.15,111.73,.45)]))}
t=json.load(open('/tmp/ant/tl.json'));V=json.load(open('/tmp/ant/vo_es.json'))
for l in t['I']:
    if l['id'] in N: a,(d,e)=N[l['id']];l['t']=a;l['d']=round(d,3);V[l['id']]['env']=e;print(l['id'],a,round(a+d,2))
    if l['id']=='sy22': l['t']=330.0
json.dump(t,open('tl.json','w'),ensure_ascii=False);json.dump(V,open('vo_es.json','w'))
