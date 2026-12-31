# fix.py: recorta cada frase del original entre silencios, la coloca sin pisar a nadie (máx 1,12x) y devuelve la pista
import json,os,subprocess,numpy as np,soundfile as sf
from scipy.optimize import linprog
from donde import rd,SR
_c={}
def src(f):
    if f not in _c:_c[f]=rd(f)
    return _c[f]
def toma(f,on,off,sa,sd):
    a=src(f);p=min(.06,sa*.45);q=min(.14,sd*.45) if sd<.4 else .14;s,e=max(0,on-p),off+q;x=a[int(s*SR):int(e*SR)].copy();k=int(min(p,.03)*SR)
    if k:x[:k]*=np.linspace(0,1,k)
    k=int(max(.01,min(q,.08))*SR);x[-k:]*=np.linspace(1,0,k)**1.5;return x,s
def tempo(x,r):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','1','-i','-','-af',f'rubberband=tempo={r:.4f}:formant=preserved:pitchq=quality','-f','f32le','-'],input=x.tobytes(),capture_output=True).stdout,np.float32).copy()
def coloca(I,fin,g=.03,maxc=.107):
    "I=[(id,deseado,dur,fijo)] -> {id:(t,r)}"
    n=len(I);c=np.r_[np.zeros(n),np.ones(n),[1.2*max(.3,x[2]) for x in I],np.full(n,50.)];A=[];b=[]   # t, |dif|, c, desborde
    for i,(k,p,d,fx) in enumerate(I):
        z=np.zeros(4*n);z[i]=1;z[n+i]=-1;A.append(z);b.append(p);z=np.zeros(4*n);z[i]=-1;z[n+i]=-1;A.append(z);b.append(-p)
        z=np.zeros(4*n);z[i]=1;z[2*n+i]=-d;z[3*n+i]=-1
        if i+1<n:z[i+1]=-1
        A.append(z);b.append((fin if i+1==n else 0)-d-g)
    B=[(p,p) if fx else (max(0,p-.6),p+1.2) for k,p,d,fx in I]+[(0,None)]*n+[(0,0 if fx else maxc) for *_,fx in I]+[(0,None)]*n
    r=linprog(c,A_ub=np.array(A),b_ub=b,bounds=B,method='highs');x=r.x;o={}
    for i,(k,p,d,fx) in enumerate(I):
        o[k]=(float(x[i]),float(1/(1-x[2*n+i])))
        if x[3*n+i]>.005 or abs(x[i]-p)>.4 or x[2*n+i]>.02:print('   ajuste',k,'mueve',round(float(x[i]-p),2),'vel',round(o[k][1],3),'PISA '+str(round(float(x[3*n+i]),2)) if x[3*n+i]>.005 else '')
    return o
