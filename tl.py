import json,numpy as np
L=json.load(open('L.json'));Q=json.load(open('voz/cortes.json'));S=json.load(open('voz/cortes_es.json'))
PRE=dict(a3=.25,a4=.55,b1=.5,c1=.7,d1=.7,e1=.7,f1=.7,g1=.7,h1=.8,i1=.8,j1=1.1,k1=1.2,l1=.7,m1=1.0,n1=1.0,d10=.35,d11=.4,f10=.5,f3=.4,g3=.3,g7=.4,j6=.5,j7=.9,k4=.6,m11=.8,m14=.5,l4=.3)
POST=dict(a1=.1,a4=.45,a7=.3,a8=.4,b2=.5,b5=.8,b6=.4,b8=.3,b9=.5,b10=.5,c3=.4,c6=.5,c7=.7,c9=.6,d4=.6,d6=.5,d7=1.3,d9=.9,d11=.9,e2=.3,e5=.6,e6=.5,e7=.9,e8=.6,f2=.4,f3=.3,f5=.5,f6=.4,f7=.5,f10=.8,f11=.9,g2=.4,g7=.5,g8=.3,g9=.9,h2=.6,h4=.8,h7=.6,h8=.9,i2=.6,i3=.9,i6=1.4,i7=.4,i8=.8,j2=.5,j4=.4,j6=.7,j7=1.2,k2=.6,k3=.8,k4=.5,k6=.7,k8=.8,l2=.5,l5=.6,m2=.5,m3=.6,m8=.8,m10=.8,m12=.8,m13=1.0,m14=1.0,n1=.5,n2=2.0)
t=.35;o=[]
for l in L:
    i=l['id'];t+=PRE.get(i,0);d=Q[i]['d'];de=S[i]['d'];a=t;b=a+max(d,de/1.13);o.append(dict(id=i,c=l['c'],sc=l['sc'],a=round(a,3),b=round(a+d,3),w=[round(a+x,3) for x in Q[i]['w']]));t=b+.18+POST.get(i,0)
T=float(np.ceil(t));n=int(T*60)+4;ENV={}
for l in o:
    if l['c']=='na':continue
    x=np.fromfile(f"voz/w/{l['id']}.f32",np.float32);e=ENV.setdefault(l['c'],{})
    for k in range(int(len(x)/800)):e[int(l['a']*60)+k]=round(float(min(1,max(0,(np.sqrt((x[k*800:k*800+800]**2).mean())-.012)*5.2))),2)
json.dump(dict(total=T,L=o,ENV=ENV),open('tl.json','w'));print(T,int(T//60),T%60);a={}
for l in o:a.setdefault(l['sc'],l['a'])
print({k:round(v,1) for k,v in a.items()})
