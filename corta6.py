from corta5 import *
import difflib
def corta(x,a,b,lo,hi):
    # a,b palabras; lo,hi vecinos: amplia hasta silencio sin invadir
    e=lambda i:np.sqrt((x[i:i+240]**2).mean()) if i+240<=len(x) else 0
    i=int(max(a-.02,lo)*SR);
    while i>lo*SR and i>(a-.15)*SR and e(i-240)>.012: i-=240
    j=int(b*SR)
    while j<hi*SR and j<(b+.35)*SR and e(j)>.012: j+=240
    y=x[max(0,i-500):j+1200].copy();v=np.where(np.array([np.sqrt((y[k:k+240]**2).mean()) for k in range(0,len(y)-240,240)])>.012)[0];y=y[max(0,v[0]*240-700):v[-1]*240+1600];return y
def aprieta(y,mx=.16):
    # acorta pausas internas
    h=240;n=len(y)//h;e=np.sqrt((y[:n*h].reshape(n,h)**2).mean(1));q=e<max(.012,np.percentile(e,95)*.1);o=[];i=0;p=0;f=240
    while i<n:
        if q[i]:
            j=i
            while j<n and q[j]: j+=1
            L=(j-i)*h
            if i>0 and j<n and L>mx*SR:
                a=i*h+int(mx*SR/2);b=j*h-int(mx*SR/2);s=y[p:a].copy();s[-f:]*=np.linspace(1,0,f);o.append(s);p=b;y=y.copy();y[p:p+f]*=np.linspace(0,1,f)
            i=j
        else: i+=1
    o.append(y[p:]);return np.concatenate(o)
if __name__=='__main__':
  R=[]
  for n in range(3):
    G=json.load(open(f'/home/claude/tts/bg{n}.json'));x,_=sf.read(f'/home/claude/tts/bg{n}.wav',dtype='float32');S=json.load(open(f'/tmp/stt{n}.json'))['segments']
    N=lambda w:re.sub('[^a-z0-9]','',w.lower());W=[N(s['text']) for s in S];ref=[(N(w),k) for k,g in enumerate(G) for w in re.findall(r"[A-Za-z']+",g['vtx'])]
    mt=difflib.SequenceMatcher(None,[r[0] for r in ref],W,autojunk=False).get_matching_blocks();mp={a+i:b+i for a,b,c in mt for i in range(c)}
    for k,g in enumerate(G):
        ii=[i for i,r in enumerate(ref) if r[1]==k];ok=[mp[i] for i in ii if i in mp];mal=[ref[i][0] for i in ii if i not in mp]
        if not ok: print('NADA',g['id']);continue
        p,q=min(ok),max(ok);dentro=[W[z] for z in range(p,q+1) if z not in ok];lo=S[p-1]['end'] if p else 0;hi=S[q+1]['start'] if q+1<len(S) else len(x)/SR
        y=corta(x,S[p]['start'],S[q]['end'],min(lo,S[p]['start']),max(hi,S[q]['end']));z=aprieta(y);sf.write(f'/home/claude/rec/buy4_voz5/{g["id"]}.wav',z,SR);l=TT[g['id']];sg=min([t for t in ts if t>l['t']+.01]+[447.7])
        R.append((l['t'],g['id'],g['c'],'antes',l['d'],'toma',round(len(y)/SR,2),round(len(z)/SR,2),'hueco',round(sg-l['t'],2),'vel',round(len(z)/SR/(sg-l['t']),2),'faltan' if mal else '',mal or '',dentro or '',g['vtx']))
  for r in sorted(R): print(*r)
