import json,re,subprocess,numpy as np,sys,unicodedata,difflib
L={l['id']:l for l in json.load(open('L.json'))};N=lambda w:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',w.lower()).encode('ascii','ignore').decode())
U='cero uno dos tres cuatro cinco seis siete ocho nueve diez'.split();E='zero one two three four five six seven eight nine ten'.split()
import os
Q=json.load(open('voz/cortes.json')) if len(sys.argv)>1 and os.path.exists('voz/cortes.json') else {}
def runs(q):
    r=[];i=0
    while i<len(q):
        if q[i]:
            j=i
            while j<len(q) and q[j]:j+=1
            r.append((i,j));i=j
        else:i+=1
    return r
for k in sys.argv[1:] or 'en0 ep0 ep1 ep2 ex0 sn0 sp0 sp1 sp2 sx0'.split():
    es=k[0]=='s';ids=json.load(open(f'voz/{k}.ids'));a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'voz/{k}.mp3','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    h=480;en=np.sqrt((a[:len(a)//h*h].reshape(-1,h).astype(float)**2).mean(1));en=np.convolve(en,np.ones(3)/3,'same');W=json.load(open(f'voz/asr/{k}.json'))
    # huecos candidatos: tramos bajos >= 0,17 s
    pk=np.percentile(en,95);best=None
    R=[r for r in runs(en<pk*.035) if r[1]-r[0]>=14 and r[0]>5 and r[1]<len(en)-5]
    n=len(ids);T=[(L[i]['es' if es else 'tx']) for i in ids];ct=np.array([sum(1.0 for ch in t if ch.isalnum())+3 for t in T],float)
    # palabras oidas en cada tramo entre huecos; programacion dinamica: cada frase = varios tramos seguidos
    cor=[0]+[(r[0]+r[1])//2 for r in R]+[len(en)];m=len(cor)-1
    def oido(i,j):return ' '.join(N(w) for s,e,w in W if cor[i]/100<=(s+e)/2<cor[j]/100)
    num=lambda t:' '.join(N(x) for x in t.split())
    tot=len(en)/100;vel=ct.sum()/(sum((en>pk*.05))/100);C=np.full((n+1,m+1),1e9);B=np.zeros((n+1,m+1),int);C[0,0]=0
    for i in range(1,n+1):
        for j in range(1,m+1):
            for q in range(max(0,j-7),j):
                if C[i-1,q]>1e8:continue
                o=oido(q,j);t=num(T[i-1]);d=(en[cor[q]:cor[j]]>pk*.05).sum()/100;sim=difflib.SequenceMatcher(None,o,t,autojunk=False).ratio() if o else .1
                if any(c.isdigit() for c in o):sim=max(sim,.45+.5*difflib.SequenceMatcher(None,re.sub(r'[0-9 ]','',o),t.replace(' ',''),autojunk=False).ratio())
                g=(R[j-1][1]-R[j-1][0])/100 if j<m else 1
                gi=max([(R[z][1]-R[z][0])/100 for z in range(q,j-1)] or [0])
                c=(1-sim)*3+abs(np.log((d+.15)/(ct[i-1]/vel+.15)))*.8+max(0,.55-g)*1.2+max(0,gi-.5)*1.2
                if C[i-1,q]+c<C[i,j]:C[i,j]=C[i-1,q]+c;B[i,j]=q
    j=m;S=[]
    for i in range(n,0,-1):S.append((B[i,j],j));j=B[i,j]
    S=S[::-1]
    for i,(x,y) in enumerate(S):
        l,r=cor[x],cor[y];z=np.where(en[l:r]>en[l:r].max()*.03)[0];s2=max(l,l+z[0]-7)/100;e2=min(r,l+z[-1]+14)/100
        o=a[int(s2*48000):int(e2*48000)].copy();o[:960]*=np.linspace(0,1,960);o[-2400:]*=np.linspace(1,0,2400)**1.5;g=np.sqrt((o[np.abs(o)>.01]**2).mean());o=np.clip(o*(.13/g),-1,1);o.astype(np.float32).tofile(f'voz/w/{k[0]}_{ids[i]}.f32')
        ws=[(s,e,w) for s,e,w in W if s2-.1<=(s+e)/2<e2+.1];nw=len(T[i].split());w=[round(max(0,q[0]-s2),3) for q in ws];w=w if len(w)==nw else [round(float(x),3) for x in np.interp(np.arange(nw)/nw,np.linspace(0,1,len(w)+1),w+[len(o)/48000])] if w else [round(len(o)/48000*q/nw,3) for q in range(nw)]
        Q[k[0]+'_'+ids[i]]=dict(d=round(len(o)/48000,3),w=w,o=oido(x,y));t=num(T[i]);sim=difflib.SequenceMatcher(None,oido(x,y),t).ratio()
        if sim<.75:print(k,ids[i],L[ids[i]]['c'],round(len(o)/48000,2),'|',T[i],'|',oido(x,y))
json.dump(Q,open('voz/cortes.json','w'));print('voz',*[round(sum(v['d'] for q,v in Q.items() if q[0]==z),1) for z in 'es'])
