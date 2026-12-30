# linea.py: alinea guion con la toma (palabras ASR) y da el tramo bueno de cada frase entre silencios reales
import json,re,os,difflib,unicodedata as U,numpy as np
from num2words import num2words
from donde import rd,SR
def N(s,lg):
    s=re.sub(r'(\d)[.,\s](\d{3})\b',r'\1\2',s).replace('%',{'es':' por ciento','de':' prozent','fr':' pour cent','en':' percent','pt':' por cento','hi':'','id':' persen'}[lg]);s=re.sub(r'\d+',lambda m:' '+num2words(int(m[0]),lang={'pt':'pt_BR','hi':'en'}.get(lg,lg))+' ',s).lower();return re.findall(r'[a-z]+',''.join(c for c in U.normalize('NFD',re.sub("['’]",'',s)) if U.category(c)!='Mn'))
def alinea(f,L,W,lg):
    "L=[(id,texto)] en orden de la toma. Devuelve {id:(on,off,sil_antes,sil_despues,ratio,oido)}"
    a=rd(f);n=len(a)//240;e=np.sqrt((a[:n*240].reshape(n,240)**2).mean(1));th=np.percentile(e,95)*.05;T=len(e)/200
    g=[(z,w) for z,l in enumerate(L) for w in N(l[1],lg)];h=[(k,w) for k,x in enumerate(W) for w in N(x[2],lg)];n,m=len(g),len(h);D=np.zeros((n+1,m+1));D[:,0]=np.arange(n+1);D[0]=np.arange(m+1)*.7;B=np.zeros((n+1,m+1),np.int8);mem={}
    def c(x,y):
        if x==y:return 0
        if (x,y) not in mem:mem[x,y]=1.6*(1-difflib.SequenceMatcher(None,x,y).ratio())
        return mem[x,y]
    for i in range(1,n+1):
        for j in range(1,m+1):
            o=(D[i-1,j-1]+c(g[i-1][1],h[j-1][1]),D[i-1,j]+1,D[i,j-1]+.7);q=int(np.argmin(o));D[i,j]=o[q];B[i,j]=q
    P={};i,j=n,m
    while i and j:
        q=B[i,j]
        if q==0:
            if c(g[i-1][1],h[j-1][1])<1.:P[i-1]=j-1
            i-=1;j-=1
        elif q==1:i-=1
        else:j-=1
    R=[]
    for z,l in enumerate(L):
        ix=[k for k in range(n) if g[k][0]==z];hh=[h[P[k]][0] for k in ix if k in P];R.append((min(hh),max(hh),len(hh)/max(1,len(ix)),ix[0] in P if ix else 0,ix[-1] in P if ix else 0) if hh else None)
    def largo(t0,t1):
        k0,k1=int(max(0,t0)*200),int(min(T,t1)*200);s=e[k0:k1]<th;b=(0,0,0);j=0
        while j<len(s):
            if s[j]:
                q=j
                while q<len(s) and s[q]:q+=1
                if q-j>b[0]:b=(q-j,k0+j,k0+q)
                j=q
            else:j+=1
        if b[0]==0:k=k0+int(e[k0:max(k1,k0+1)].argmin());return (k/200,k/200)
        return b[1]/200,b[2]/200
    O={};ok=[z for z in range(len(L)) if R[z]];mid=lambda k:(W[k][0]+W[k][1])/2;bor={}
    for u,z in enumerate(ok):
        t0=mid(R[ok[u-1]][1]) if u else 0;bor[u]=largo(t0,mid(R[z][0])) if u else largo(0,mid(R[z][0]))
    for u,z in enumerate(ok):
        fin=bor[u+1] if u+1<len(ok) else largo(mid(R[z][1]),T);pre=bor[u]
        O[L[z][0]]=dict(on=pre[1],off=fin[0],sa=round(pre[1]-pre[0],3),sd=round(fin[1]-fin[0],3),r=round(R[z][2],2),p=bool(R[z][3]),u=bool(R[z][4]),h=' '.join(W[k][2] for k in range(R[z][0],R[z][1]+1)))
    return O,[l[0] for z,l in enumerate(L) if not R[z]]
def informe(D,O,G,f0):
    M=[]
    for i,o in O.items():
        d=D.get(i)
        if not d or d['f']!=f0:continue
        m=[]
        if d['s']>o['on']+.015:m.append(f"inicio comido {d['s']-o['on']:.2f}")
        if o['sa']>.03 and d['s']<o['on']-o['sa']-.01:m.append(f"arrastra cola anterior {o['on']-o['sa']-d['s']:.2f}")
        if d['e']<o['off']-.015:m.append(f"final comido {o['off']-d['e']:.2f}")
        if d['e']>o['off']+o['sd']+.01:m.append(f"arrastra siguiente {d['e']-o['off']-o['sd']:.2f}")
        if m or not(o['p'] and o['u']):M.append(i);print(' ',i,'; '.join(m) or 'revisar texto','|',G[i],'| oído:',o['h'],'| sil',o['sa'],o['sd'],'|',round(d['s'],2),round(d['e'],2),'->',round(o['on'],2),round(o['off'],2))
    return M
