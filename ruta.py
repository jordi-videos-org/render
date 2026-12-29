# recorrido de la avioneta: lo usan Blender y el compositor
import json,math
from mates import cl,ss,eo
try: K=json.load(open('ruta.json'))
except Exception: K=dict(T=6.4,TD=5.4)
G=.22
def XY(lo,la): return (lo+80)*G,(la-14)*G
A=XY(-98,33); B=XY(-59,-2.5)
def pos(t):
    T,TD=K['T'],K['TD']; u=cl(.06+.90*t/TD); x=A[0]+(B[0]-A[0])*u+1.1*math.sin(math.pi*u); y=A[1]+(B[1]-A[1])*u+.5*math.sin(math.pi*u)
    d=max(0,t-TD-.12); z=1.7+.10*math.sin(t*3.1)+.04*math.sin(t*7)-2.6*d*d
    e=.01; u2=min(1,u+e); hx=(B[0]-A[0])*e+1.1*(math.sin(math.pi*u2)-math.sin(math.pi*u)); hy=(B[1]-A[1])*e+.5*(math.sin(math.pi*u2)-math.sin(math.pi*u)); return x,y,z,math.atan2(hy,hx)+.10*math.sin(t*1.3),ss(d/.45)*.75+.03*math.sin(t*2.3),.10*math.sin(t*1.7)
def camara(t):
    x,y,z,h,p,r=pos(t); z=max(z,1.2); a=1+.85*(1-eo(t/2.0)); return (x-2.9*a,y-5.0*a,z+3.3*a),(x+.10,y-.10,z+.30),34
def punto(t,a,b,c):
    """punto del avión (a adelante, b izquierda, c arriba) en el mundo"""
    x,y,z,h,p,r=pos(t); X=a*math.cos(p)+c*math.sin(p); Z=-a*math.sin(p)+c*math.cos(p); return x+X*math.cos(h)-b*math.sin(h),y+X*math.sin(h)+b*math.cos(h),z+Z
