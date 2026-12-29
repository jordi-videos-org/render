import json
N=json.load(open('tl_n.json')); J=[]; V='ESC=.62 SF=16 timeout 2700 $PY mo.py'; G='2>&1 | grep -E "CUADRO|PLACA|rror|File|line" | tail -300'; f=lambda x:round(x*30)
for s in N:
    k=s['k']; lim=62 if k in('10','04') else 95; a,b=f(s['t0']),f(s['t1']); cu=sorted({f(c[0]) for c in s['C']}); p=a
    while p<b:
        c=[x for x in cu if p+lim*.6<=x<=p+lim*1.35]; x=min(c,key=lambda v:abs(v-p-lim)) if c else p+lim
        if b-x<lim*.4: x=b
        J.append(dict(x=f'. ./prep.sh; export TLF=tl_n.json MARCF=marcador_{k}.json; {V} {k} fr r {p} {x} {G}; mv fr/{p:06d}.mp4 fr/n{k}_{p:06d}.mp4; bash cifra.sh fr')); p=x
for k,fr,n,w,b in json.load(open('burst.json')):
    if w in('PEOPLE','MILITARY','FOOD'): J.append(dict(x=f". ./prep.sh; export TLF=tl_n.json MARCF=marcador_{k}.json LIMPIO='{w}|{fr}'; {V} {k} fr r {fr} {fr+n} {G}; mv fr/{fr:06d}.mp4 fr/i{b:05d}.mp4; bash cifra.sh fr"))
for i,j in enumerate(J): j['o']=f'us3-hn-{i}'
json.dump(J,open('/tmp/us/l_hn.json','w')); print(len(J))
