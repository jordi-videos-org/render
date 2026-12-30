# textura de Europa: hielo claro con líneas rojizas (recreación)
import numpy as np,cv2,re
m=open('mundo.py').read();m=m[:m.index("def capa(")];ns={};exec(m,ns)
W,H=8192,4096;ru=ns['ruido'];C=ns['C'];b=ru(41,8)[...,None];o=C(.98,.95,.88)*(.80+.26*b);man=np.clip((ru(42,6)[...,None]-.52)*4,0,1);o=o*(1-man*.45)+C(.42,.60,.80)*man*.45;h=ru(43,9,.6)*.030;li=np.zeros((H,W),np.float32)
rg=np.random.default_rng(9);la=((.5-(np.arange(H)+.5)/H)*np.pi).astype(np.float32);lo=(((np.arange(W)+.5)/W-.5)*2*np.pi).astype(np.float32);cl_,sl_=np.cos(la)[:,None],np.sin(la)[:,None];d1=ru(44,7)-.5
for i in range(46):
    n=rg.normal(size=3).astype(np.float32);n/=np.linalg.norm(n);off=np.float32(rg.uniform(-.75,.75));an=np.float32(rg.uniform(.0022,.0085));q=cl_*(np.cos(lo)*n[0]+np.sin(lo)*n[1])[None]+sl_*n[2]-off+d1*np.float32(.22*rg.uniform(.4,1.6));v=np.exp(-(q/an)**2);dob=np.exp(-((np.abs(q)-an*2.4)/(an*.7))**2)*np.float32(.6);c=rg.normal(size=3).astype(np.float32);c/=np.linalg.norm(c);pr=np.clip((cl_*(np.cos(lo)*c[0]+np.sin(lo)*c[1])[None]+sl_*c[2]+.35)*2.2,0,1);li=np.maximum(li,np.maximum(v,dob)*pr*np.float32(rg.uniform(.5,1)));h+=v*pr*np.float32(.006)
li=li[...,None];o=o*(1-li*.72)+C(.20,.34,.62)*li*.72;h+=ns['crat'](45,60,.5,2.2,2.6)*.5
cv2.imwrite('base/europa.jpg',(np.clip(o*ns['luz'](h.astype(np.float32),1.1)*.93,0,1)*255).astype(np.uint8),[1,93])
