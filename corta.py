import json,re,subprocess,numpy as np,sys,os,difflib
SU='_es' if sys.argv[1]=='es' else '';KE='es' if SU else 'tx'
L={l['id']:l for l in json.load(open('L.json'))};N=lambda w:re.sub(r'[^a-z0-9]','',w.lower().translate(str.maketrans('áéíóúüñ','aeiouun')))
AL={'':dict(d7='yes 368 208',d9='184',f3='it lasted 12 years',e5='126 to 0'),'_es':dict(d7='si 368 208',d9='184',f3='duro 12 anos')}[SU]
def toma(k):
    ids=json.load(open(f'voz/{k}.ids'));W=json.load(open(f'asr/{k}.json'));a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'voz/{k}.mp3','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    T=[(i,j,N(w)) for i in ids for j,w in enumerate(AL.get(i,L[i][KE]).split()) if N(w)];A=[(s,e,N(w)) for s,e,w in W if N(w)];n,m=len(T),len(A)
    f=lambda x,y:0 if x==y else .35 if (x[:3]==y[:3] and len(x)>2) or difflib.SequenceMatcher(None,x,y).ratio()>.62 else .6 if y.isdigit() and L else 1.
    D=np.zeros((n+1,m+1));D[:,0]=np.arange(n+1)*.8;D[0,:]=np.arange(m+1)*.55;B=np.zeros((n+1,m+1),int)
    for i in range(1,n+1):
        for j in range(1,m+1):
            c=f(T[i-1][2],A[j-1][2]);o=(D[i-1,j-1]+c,D[i-1,j]+.8,D[i,j-1]+.55);q=int(np.argmin(o));D[i,j]=o[q];B[i,j]=q
    P={};i,j=n,m
    while i>0 and j>0:
        q=B[i,j]
        if q==0:
            if f(T[i-1][2],A[j-1][2])<.9: P[i-1]=j-1
            i-=1;j-=1
        elif q==1:i-=1
        else:j-=1
    h=480;en=np.sqrt(np.convolve((a[:len(a)//h*h].reshape(-1,h).astype(float)**2).mean(1),np.ones(3)/3,'same'));sil=en<np.percentile(en,95)*.045
    G=[];R={}
    for i in ids: q=[x for x in range(n) if T[x][0]==i];hit=[P[x] for x in q if x in P];G.append((i,q,hit))
    for z,(i,q,hit) in enumerate(G):
        if not hit: print('  SIN VOZ',i,L[i][KE]);continue
        s,e=A[min(hit)][0],A[max(hit)][1];pe=max([A[max(g[2])][1] for g in G[:z] if g[2]] or [0]);nx=min([A[min(g[2])][0] for g in G[z+1:] if g[2]] or [len(a)/48000])
        x=int(s*100);lo=int(pe*100)-8;b=min(x+12,len(sil)-1)
        while b>lo and sil[b]:b-=1
        while b>max(lo,0) and not(sil[b] and sil[max(0,b-4)] and sil[max(0,b-9)]):b-=1
        c=int(e*100)-10;hi=int(nx*100)+10
        while c<min(hi,len(sil)-13) and not(sil[c] and sil[c+5] and sil[c+11]):c+=1
        s2,e2=max(0,b/100-.02),c/100+.09;o=a[int(s2*48000):int(e2*48000)].copy();fa=np.linspace(0,1,480);o[:480]*=fa;o[-960:]*=fa[::-1].repeat(2);g=np.sqrt((o[np.abs(o)>.01]**2).mean());o=np.clip(o*(.13/g),-1,1);o.astype(np.float32).tofile(f'voz/w{SU}/{i}.f32')
        nw=len(AL.get(i,L[i][KE]).split());w=[None]*nw
        for x in q:
            if x in P: w[T[x][1]]=max(0,A[P[x]][0]-s2)
        if w[0] is None:w[0]=0.
        k2=[j for j in range(nw) if w[j] is not None]+[nw];v=[y for y in w if y is not None]+[len(o)/48000]
        for u in range(1,len(v)-1): v[u]=max(v[u],v[u-1])
        w=[float(np.interp(j,k2,v)) for j in range(nw)]
        hj=[A[j][2] for j in range(min(hit),max(hit)+1)];r=difflib.SequenceMatcher(None,[N(y) for y in AL.get(i,L[i][KE]).split() if N(y)],hj).ratio()
        ex=[A[j] for j in range(m) if s2-.05<=A[j][0]<=e2 and j not in range(min(hit),max(hit)+1)]
        R[i]=dict(d=round(len(o)/48000,3),w=[round(y,3) for y in w],r=round(r,2),k=k)
        if r<.8 or ex or not .15<len(o)/48000/nw<1.0: print('  ?',i,L[i]['c'],round(r,2),round(len(o)/48000,2),'|',L[i][KE][:70],'|',' '.join(hj),'| extra',ex)
    print(k,len(R),'de',len(ids));return R
Q=json.load(open(f'voz/cortes{SU}.json')) if os.path.exists(f'voz/cortes{SU}.json') else {}
for k in [x+SU for x in ('n0','n1','q0','q1','q2')]:Q.update(toma(k))
json.dump(Q,open(f'voz/cortes{SU}.json','w'));print('voz',round(sum(v['d'] for v in Q.values()),1))
OV={'':dict(a3=('n0',7.22,10.2),g4=('q1',25.32,25.95),g5=('q1',26.74,28.26),g6=('q1',28.42,29.02),g7=('q1',29.2,30.58)),'_es':dict(g3=('q1_es',24.45,25.02),g4=('q1_es',25.95,26.6),g5=('q1_es',27.4,28.7),g6=('q1_es',28.9,29.55),g7=('q1_es',31.83,33.38),g8=('n0_es',121.8,126.77),g9=('n0_es',127.33,133.15),e5=('q0_es',53.22,55.3))}[SU]
for i,(k,s,e) in OV.items():
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'voz/{k}.mp3','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32);o=a[int(s*48000):int(e*48000)].copy();fa=np.linspace(0,1,480);o[:480]*=fa;o[-960:]*=fa[::-1].repeat(2);g=np.sqrt((o[np.abs(o)>.01]**2).mean());np.clip(o*(.13/g),-1,1).astype(np.float32).tofile(f'voz/w{SU}/{i}.f32');n=len(L[i][KE].split());Q[i]=dict(d=round(len(o)/48000,3),w=[round(j*(e-s-.15)/n,3) for j in range(n)],r=1,k=k)
json.dump(Q,open(f'voz/cortes{SU}.json','w'));print('final',len(Q),round(sum(v['d'] for v in Q.values()),1))
