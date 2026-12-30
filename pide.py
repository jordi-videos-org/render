import json,hashlib
V=dict(na='bf322df2096a46f18c579d0baa36f41d',cs='89f9b766ac6a4332ad26bb4e8be45d27',cz='c2733ece161747cc97af3c90e3c84673',sk='274434b3256f4e4cb35f8fc9fd54c1b8',ur='cbe9a9a0dde34b279a9e1b5da6e766b5',eg='b26519ebdcd14bec967c020c5aabc927',sy='46e0918a02394873b5ca889b27b3fa66',se='d16c5ee7505e4403b1f56b3d4d6aadc3',no='502e143036d64df082b70b626058d9ed',my='a41b08afbcc347bb910015cd70758283',sg='fdc29e5149ea49c7b21c2556c5f05ce2',gc='6e800f1b6af04c789e26bd0a3ac481c4',ve='ad675babbf7a45eeb44a5bbe111597c4',ec='ec0718028a2445fb9be8e8bfb56a0150',co='53ac6dc4ad314fed88aa28732ad9c87d',pa='f983ef416c87413f986e1a5a000c385e',ca='b8623413606443d5b15cdb4c35ad3c9a',ni='79d0bd3e4e5444b18f7b6d89b5927bf1',hn='5a172bf029d242acb4658bac6d90202b',cr='955096f5cb2642dd98dbd5c0b2d3c9ab',gt='b4aeb814f70548d2a871ca0eb3bff261',sv='cdc1a2dc59e24a58a8b9997a5f72081f',dd='7b7c88bf825a4ab3bca27d55c26ddf16',de='a4cc454c1da84ccd8d809626ce87df77',ah='460823aa8860463abbcfce6411f9e59b',at='7e81718fea7a4eacbd0ce650e457500f',hu='9de2386821234365afe250a45f0eba4e',bd='8a5d11bf8e2c482d8bee3efc7e364d0f',yu='b871e425b6c0442baa5cf73f6c336bbe',su='b871e425b6c0442baa5cf73f6c336bbe')
V['in']='b080019dc38545f39def724726386d30'
V.update(rs=V['cz'],me=V['sk'],sd=V['ur'],lt=V['no'],ee=V['se'],ua=V['cz'],kz=V['eg'])
A=dict(cs='Czech',cz='Czech',sk='Slovak',ur='Arabic',eg='Egyptian',sy='Arabic',se='Swedish',no='Norwegian',my='Malay',sg='Singaporean',gc='Colombian',ve='Venezuelan',ec='Ecuadorian',co='Colombian',pa='Panamanian',ca='Guatemalan',ni='Nicaraguan',hn='Honduran',cr='Costa Rican',gt='Guatemalan',sv='Salvadoran',dd='German',de='German',ah='Austrian German',at='Austrian German',hu='Hungarian',bd='Bengali',yu='Serbian',su='Russian',rs='Serbian',me='Montenegrin',sd='Sudanese',lt='Lithuanian',ee='Estonian',ua='Ukrainian',kz='Kazakh');A['in']='Indian'
L=[];S=[]
for l in open('guion.txt'):
    l=l.rstrip('\n')
    if l[0]=='#':S.append(l[2]);continue
    i,c,e,x,y=l.split('|');L.append(dict(id=i,c=c,e=e,tx=x,es=y,sc=S[-1]))
assert len({l['id'] for l in L})==len(L);json.dump(L,open('L.json','w'),ensure_ascii=False)
VV=dict(V);VV['na_es']='1bd666ea8ada44c789e0fec21cf78f33'
def sale(n,q,k):
    K=list(dict.fromkeys(V[l['c']] for l in q));T=' [long pause]\n'.join((f"<|speaker:{K.index(V[l['c']])}|>" if len(K)>1 else '')+f"[{l['e']}{', '+A[l['c']]+' accent' if l['c'] in A and k=='tx' else ''}] {l[k]}" for l in q)
    if k=='es' and n.startswith('n'):K=[VV['na_es']]
    f=f'/home/claude/l4/voz/{n}.txt';open(f,'w').write(T);json.dump([l['id'] for l in q],open(f'voz/{n}.ids','w'));b=T.encode();print(n,len(q),len(b),f'sha256:{hashlib.sha256(b).hexdigest()}:{f}',json.dumps(K))
N=[l for l in L if l['c']=='na'];P=[l for l in L if l['c']!='na']
o=list(V);P.sort(key=lambda l:o.index(l['c']) if V[l['c']]!=V.get('x') else 0)
for k,s in(('tx',''),('es','_es')):
    sale('n0'+s,N[:len(N)//2],k);sale('n1'+s,N[len(N)//2:],k);sale('p0'+s,P,k)
print('---');U=list(dict.fromkeys(V[l['c']] for l in P));G=[U[i::4] for i in range(4)]
G=[U[:10],U[10:21],U[21:]]
for k,s in(('tx',''),('es','_es')):
    for j,g in enumerate(G):sale(f'q{j}'+s,[l for l in P if V[l['c']] in g],k)
