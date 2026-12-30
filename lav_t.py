"""tiempos, cámara y proyección (sin Blender)"""
import json,math,os
from mates import *
_p=os.path.dirname(os.path.abspath(__file__));T=json.load(open(_p+'/tl.json'));S=T['s'];B=T['b'];DUR=36.5;N=round(DUR*60)
t0=lambda n:S[n]['t'];k=lambda n:S[n]['k'];f=lambda n:S[n]['f'];w=lambda n,a:S[n]['t']+a-S[n]['a']
GA,LI=40.,-40.                       # x del tendedero y de la rueda
C1=t0('jp')-.10;C2=t0('quien')-.10;C3=t0('azul')-.12
QU=['at','bh','ca','ch','dk','ge','id','jp','mc','pe','pl','sg','tn','to','tr']
def pose_q(i):return GA+16.2+(i%3-1)*2.02,7.25-(i//3)*1.30
RU={'ch':(-1.35,2.4,1.75),'tr':(1.35,2.4,1.75),'vn':(-2.15,0,0),'ma':(0,-.25,0),'cn':(2.15,0,0)}
M_=lambda a,b,u:tuple(x+(y-x)*u for x,y in zip(a,b))
def key(L,t):
    if t<=L[0][0]:return L[0][1]
    for a,b in zip(L,L[1:]):
        if t<b[0]:
            u=(t-a[0])/(b[0]-a[0]);u=u*u*u*(u*(u*6-15)+10);return tuple(M_(p,q,u) if isinstance(p,tuple) else p+(q-p)*u for p,q in zip(a[1],b[1]))
    return L[-1][1]
TI_IN=1.95     # portazo
def fase(t):return t-DUR if t>=C3 else t
A_=((.25,-6.3,2.75),(0,0,2.25),35.)
CAMS={1:[(-3,((.5,-7.0,2.7),(0,0,2.2),35.)),(-.35,((.35,-5.9,2.6),(0,0,2.25),35.)),(TI_IN,((0,-4.6,2.4),(0,0,2.25),35.)),(t0('una')+.1,((-.5,-5.4,2.5),(0,0,2.35),35.)),(k('una')+1.6,((.5,-4.4,2.3),(0,0,2.2),35.)),(k('agua')-.2,((.25,-4.0,2.2),(0,0,2.15),35.)),(k('agua')+.5,((0,-3.25,2.15),(0,0,2.12),35.)),(C1,((-.2,-3.7,2.3),(0,0,2.12),35.))],
2:[(C1,((GA-1.0,-6.4,2.6),(GA,0,2.75),35.)),(C1+1.0,((GA+.35,-5.0,2.5),(GA,0,2.65),35.)),(t0('ruta')-.28,((GA+.6,-4.8,2.5),(GA+.1,0,2.62),35.)),(t0('ruta')+.18,((GA+6.9,-6.7,2.6),(GA+7.0,0,2.7),35.)),(t0('quince')-.28,((GA+7.3,-6.3,2.6),(GA+7.0,0,2.7),35.)),(t0('quince')+.2,((GA+15.9,-9.6,3.6),(GA+16.2,0,3.95),35.)),(C2,((GA+16.5,-8.5,3.6),(GA+16.2,0,3.95),35.))],
3:[(C2,((LI-1.2,-8.6,2.4),(LI,0,2.3),35.)),(C2+1.6,((LI+.6,-7.2,2.2),(LI,0,2.15),35.)),(t0('inoc')-.1,((LI+.4,-7.1,2.3),(LI,0,2.2),35.)),(t0('inoc')+.4,((LI+.3,-6.6,3.6),(LI,2,3.0),35.)),(w('inoc',22.4),((LI-.4,-6.3,3.5),(LI,2,3.05),35.)),(t0('masrojo')+.3,((LI+.4,-7.3,2.2),(LI,0,2.0),35.)),(t0('vn')-.2,((LI,-7.1,2.2),(LI,0,2.0),35.)),(k('vn')+.15,((LI-1.9,-5.4,1.9),(LI-1.75,0,1.75),35.)),(k('ma')-.25,((LI-1.4,-5.2,1.9),(LI-1.6,0,1.75),35.)),(k('ma')+.15,((LI+.1,-5.6,1.9),(LI,0,1.75),35.)),(k('cn')-.35,((LI-.1,-5.5,1.9),(LI,0,1.75),35.)),(k('cn')+.12,((LI+1.7,-5.0,1.8),(LI+1.95,0,1.65),35.)),(w('cn',30.9),((LI+2.0,-4.6,1.7),(LI+2.0,0,1.6),35.)),(w('cn',31.32)+.1,((LI+2.1,-3.7,1.4),(LI+2.12,0,1.45),35.)),(C3,((LI+2.2,-3.9,1.5),(LI+2.12,0,1.45),35.))]}
GOL=[TI_IN,t0('ruta')+.18,w('inoc',21.72),k('vn'),k('ma'),k('cn'),w('cn',31.32)]
def plano(t):return 1 if t<C1 or t>=C3 else 2 if t<C2 else 3
def cam(t):
    q=plano(t);p,o,l=key(CAMS[q],fase(t) if q==1 else t);h=sum(math.exp(-9*(t-g))*math.sin((t-g)*70) for g in GOL if 0<=t-g<.8)*.07
    return (p[0]+.05*math.sin(t*1.1)+h,p[1],p[2]+.04*math.cos(t*.9)+h*.7),o,l
def pix(t,P,W=1080,H=1920):
    p,o,l=cam(t);f_=[o[i]-p[i] for i in range(3)];n=math.sqrt(sum(a*a for a in f_));f_=[a/n for a in f_];r=[f_[1],-f_[0],0];n=math.hypot(*r[:2]);r=[a/n for a in r];u=[r[1]*f_[2]-r[2]*f_[1],r[2]*f_[0]-r[0]*f_[2],r[0]*f_[1]-r[1]*f_[0]];d=[P[i]-p[i] for i in range(3)];z=sum(a*b for a,b in zip(d,f_));s=l/36*W/z
    return W/2+sum(a*b for a,b in zip(d,r))*s,H/2-sum(a*b for a,b in zip(d,u))*s,s
def tin_ag(t):t=fase(t);return ss((t-k('agua')+.15)/2.2) if t>0 else 0.   # agua y banderas del tambor
def tin_q(i,t):return ss((t-(k('quince')-.15+i*.105))/.55)
