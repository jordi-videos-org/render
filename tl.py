import sys,json;sys.path.insert(0,'..');from comun_tl import *
D=json.load(open('lineas.json'));R=D['R'];L=D['L'];I=[];CH=[];CR=[];VE=[];DA=[];VO={};t=.15;S={}
for k,r in enumerate(R):
    t0=t;S[r[0]]=1.;esc={}
    for l in [l for l in L if l['r']==k]:
        d,e=prep(l["id"],.5);VO[l['id']]=dict(c=l['c'],env=e);w=l['a'].split(' ',1);it=dict(id=l['id'],c=l['c'],t=round(t,3),d=round(d,3),r=k,a=l['a'],to=l['to'],mudo=0,tx=l['tx']);I.append(it);g=.26
        if w[0]=='x':
            b=float(w[1]);a=esc.get(l['c'],1. if k<len(R)-2 or l['c']!='US' else US);T=t+d-.12;CR.append(dict(c=l['c'],t=round(T,3),a=a,b=b,r=k));esc[l['c']]=b;g=.95 if b>a else .75
            if b>=80: g=1.5
            if l['c']=='US': US=b
        elif w[0]=='no': VE.append(dict(c=l['c'],t=round(t+d+.02,3)));g=.75
        elif w[0]=='dato': DA.append(dict(t=round(max(t+.3*d,t0+2.5),3),s=w[1],f=round(max(t+d,t0+4),3)));g=.42
        elif w[0]=='titulo': g=.45
        t+=d+g
    t+=.12;CH.append(dict(c=r[0],c2=r[1],h=r[2],t0=round(t0,3),t1=round(t,3)))
    if r[2] not in('THE PROBLEM','NO ROOM LEFT','THE PROMISE'):
        for c,b in esc.items():
            if b!=1: CR.append(dict(c=c,t=round(t+(.05 if c=='US' else .5),3),a=b,b=1.,r=k,m=1)); US=1. if c=='US' else locals().get('US',1.)
FIN=round(t+.55,3);CH[-1]['t1']=FIN+1;CR.sort(key=lambda z:z['t'])
json.dump(dict(I=I,CH=CH,CR=CR,VE=VE,DA=DA,FIN=FIN),open('tl.json','w'),ensure_ascii=False);json.dump(VO,open('vo_es.json','w'));print('FIN',FIN,'total',FIN+16.05,[(c['h'],round(c['t0'],1)) for c in CH])
