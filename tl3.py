"""montaje final: junta trozos viejos (cuadros de tl.json) y escenas nuevas → tl3.json y piezas.json"""
import json
T={s['k']:s for s in json.load(open('tl.json'))}; OR=[s['k'] for s in json.load(open('tl.json'))][2:]; I=json.load(open('tl_i.json'))[0]; N={s['k']:s for s in json.load(open('tl_n.json'))}; E=json.load(open('edl.json'))['edl']; D=json.load(open('voz/dur.json')); f=lambda x:round(x*30)
g18=f(next(c[0] for c in T['18']['C'] if c[1]==['geiser'])); n08=json.load(open('tl_08.json'))[0]; A8,B8=10329,next(int(l) for l in [open('n08.txt').read()]) if __import__('os').path.exists('n08.txt') else 10465
n=721; PZ=[('i',0,721,0)]; S3=[I]
def viejo(s,a,b,k=None,L=None):
    """tramos del EDL dentro de [a,b) y la escena pasada a tiempo nuevo"""
    global n
    P=[]
    for p,q,_ in E:
        x,y=max(a,p),min(b,q)
        if x<y: P.append((x,y,n)); PZ.append(('v',x,y,n)); n+=y-x
    def tau(t):
        x=t*30
        for a_,b_,m in P:
            if x<a_: return m/30
            if x<b_: return (m+x-a_)/30
        return (P[-1][2]+P[-1][1]-P[-1][0])/30
    den=lambda t:any(a_<=t*30<b_ for a_,b_,_ in P)
    z=dict(s,k=k or s['k'],t0=P[0][2]/30,t1=n/30,L=[[tau(l[0])]+l[1:] for l in (L or s['L']) if den(l[0]+.1)])
    for q in 'VX': z[q]=[[tau(v[0]),v[1]] for v in s[q] if a/30-.6<=v[0]<b/30]
    z['M']=[[tau(m[0])]+m[1:] for m in s['M'] if a/30-.01<=m[0]<b/30]; z['C']=[[tau(c[0]),c[1]] for c in s['C'] if a/30-.1<=c[0]<b/30]
    if 'tit' in s and a/30<=s['tit'][2]<b/30: z['tit']=s['tit'][:2]+[tau(s['tit'][2])]
    else: z.pop('tit',None)
    return z
def nuevo(s,k):
    global n
    a,b=f(s['t0']),f(s['t1']); PZ.append(('n'+k,a,b,n)); d=n/30-a/30; g=lambda t:t+d; z=dict(s,t0=n/30,t1=(n+b-a)/30,L=[[g(l[0])]+l[1:] for l in s['L']],V=[[g(v[0]),v[1]] for v in s['V'] if v[0]>s['t0']-1],X=[[g(v[0]),v[1]] for v in s['X']],M=[[g(m[0])]+m[1:] for m in s['M']],C=[[g(c[0]),c[1]] for c in s['C']])
    if 'tit' in s: z['tit']=s['tit'][:2]+[g(s['tit'][2])]
    n+=b-a; return z
fr=lambda k:f(T[OR[OR.index(k)+1]]['t0']) if k!='25' else 36458
for k in OR:
    s=T[k]
    if k in('11','14'): continue
    if k in N:
        S3.append(nuevo(N[k],k))
        if k=='18': S3.append(viejo(s,g18,fr(k),'18b'))
        continue
    if k=='02':
        L=[l[:1]+[D['027c']]+l[2:4]+['027c','It is ONE point!'] if l[4]=='027' else l for l in s['L']]; S3.append(viejo(s,f(s['t0']),2413,None,L)); continue
    if k=='08':
        ln=next(l for l in s['L'] if l[4]=='120'); ab=[ln[0]+5.58,D['120b'],'TV','ternura','120b','You fell through the ICE... and you said, again.']; L=[l for l in s['L'] if l[4]!='120']+[[ln[0],D['120a'],'TV','ternura','120a','I saw you fall out of the sky. And you got up.'],ab]
        a=viejo(s,f(s['t0']),A8,None,L); d=n/30-A8/30; PZ.append(('n08',A8,B8,n)); n+=B8-A8; x5=next(l for l in n08['L'] if l[4]=='x5'); a['L'].append([x5[0]+d]+x5[1:]); b=viejo(s,10415,fr(k),None,L); a['t1']=b['t1']
        for q in 'LVXMC': a[q]=sorted(a[q]+b[q],key=lambda v:v[0])
        S3.append(a); continue
    S3.append(viejo(s,f(s['t0']),fr(k)))
MA=[]
for s in S3:
    for l in s['L']:
        w=l[5]
        for p,g in (('World, one!','W'),('World, two.','W'),('World, three.','W'),('World... four.','W'),('World four, USA... ONE!','U'),('World four, USA two!','U'),('World four, USA THREE!','U'),('World four, USA FOUR!','U'),('World four, USA FIVE!','U'),('World four, USA SIX!','U'),('World FIVE,','W'),('World... six.','W'),('Twelve... to eleven.','W')):
            if w.startswith(p): MA.append([l[0]+.25,g])
assert len(MA)==13,MA
json.dump(S3,open('tl3.json','w')); json.dump(PZ,open('piezas.json','w')); json.dump(MA,open('marc3.json','w'))
if __name__=='__main__':
    print('total',n,n/1800); [print(s['k'],s['n'],f"{int(s['t0']//60)}:{s['t0']%60:04.1f}",s.get('tit',['',''])[1]) for s in S3]
    A=sorted((l[0],l[0]+l[1],l[5]) for s in S3 for l in s['L']); [print('SOLAPE',x,y) for x,y in zip(A,A[1:]) if y[0]<x[1]-.12]
