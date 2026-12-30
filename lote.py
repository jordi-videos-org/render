import json,lav_t as Q
for par,tag in((0,'q2lc'),(1,'q2ld')):
    J=[];g=[];c=0
    def cor(g):J.append(dict(x=f". ./prep.sh; timeout 3000 $PY escena.py 1080x1920x6 fr f {' '.join(f'{i/60:.5f}' for i in g)} 2>&1 | grep -E \"CUADRO|rror:|line\" | tail -40; bash cifra.sh fr",o=f'{tag}-{len(J):03d}'))
    for i in range(par,Q.N,2):
        g.append(i);c+={1:38,2:15,3:43}[Q.plano(i/60)]
        if c>720:cor(g);g=[];c=0
    if g:cor(g)
    json.dump(J,open(f'/dev/shm/q2/{tag}.json','w'));print(tag,len(J),Q.N)
