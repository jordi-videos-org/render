import sys,json;sys.path.insert(0,'..');from comun_tl import *
D=json.load(open('lineas.json'));R=D['R'];L=D['L'];I=[];CH=[];MV=[];VO={};t=.15;FAL=[]
for k,r in enumerate(R):
    t0=t;ch=dict(c=r[0],c2=r[1],h=r[2],t0=round(t0,3))
    for l in [l for l in L if l['r']==k]:
        w=l['a'].split()
        if l['tx']=='...': d,e=.9,[0]*54;mu=1
        elif not os.path.exists(W+l['id']+'.wav'): d,e=len(l['tx'])/12.,[0]*10;mu=1;FAL.append(l['id'])
        else: d,e=prep(l['id'],.5);mu=0
        VO[l['id']]=dict(c=l['c'],env=e);I.append(dict(id=l['id'],c=l['c'],t=round(t,3),d=round(d,3),r=k,a=l['a'],to=l['to'],mudo=mu,tx=l['tx']));g=.26
        if w and w[0]=='sw':
            T=round(t+d-.25,3);MV+=[dict(c=w[1],p=w[2],t=T,d=1.55),dict(c=w[2],p=w[1],t=T,d=1.55)];g=1.62
        elif w and w[0]=='casa': ch['todos']=round(t+d-.2,3);g=3.0
        elif w and w[0]=='dato': g=.45
        elif w and w[0]=='mundo': g=.5
        elif w and w[0]=='titulo': g=.5
        t+=d+g
    t+=.12;ch['t1']=round(t,3);CH.append(ch)
FIN=round(t+.5,3);CH[-1]['t1']=FIN+1
json.dump(dict(I=I,CH=CH,MV=MV,FIN=FIN),open('tl.json','w'),ensure_ascii=False);json.dump(VO,open('vo_es.json','w'));print('FIN',FIN,'total',FIN+22.7,'faltan',FAL,[(c['h'],round(c['t0'],1)) for c in CH])
