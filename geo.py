import pickle,math,numpy as np,json,sys
from shapely.geometry import Polygon,MultiPolygon,box
from shapely.ops import unary_union,transform
from shapely import affinity as af
from scipy.optimize import minimize
P=pickle.load(open('paises.pkl','rb'))
P.update({k:v for k,v in pickle.load(open('extra.pkl','rb')).items() if k in P or len(k)==2})
def laea(lo0,la0):
    R=6371.0072;l0,p0=math.radians(lo0),math.radians(la0)
    def f(x,y,z=None):
        l,p=np.radians(x),np.radians(y);k=np.sqrt(2/np.maximum(1e-9,1+math.sin(p0)*np.sin(p)+math.cos(p0)*np.cos(p)*np.cos(l-l0)))
        return R*k*np.cos(p)*np.sin(l-l0),R*k*(math.cos(p0)*np.sin(p)-math.sin(p0)*np.cos(p)*np.cos(l-l0))
    return f
def polis(g):return sorted(g.geoms if hasattr(g,'geoms') else [g],key=lambda q:-q.area)
def metro(iso):
    """mayor polígono + los que estén a menos de ~6 grados (quita ultramar)"""
    q=polis(P[iso]['g']);b=q[0]
    if iso in('RU','US','FJ','NZ','KI'):
        s=[]
        for z in q:
            c=z.centroid.x;s.append(af.translate(z,360) if (c<-160 and iso in('RU','FJ','NZ','KI')) or (iso=='US' and False) else z)
        q=sorted(s,key=lambda z:-z.area);b=q[0]
    bb=b.bounds;m={'US':1e9,'CA':1e9,'ID':1e9,'PH':1e9,'JP':8,'KI':4}.get(iso,6)
    if iso=='US':q=[z for z in q if z.centroid.y>24 and -130<z.centroid.x<-60]
    return [z for z in q if z.distance(b)<m]
def equi(iso):
    q=metro(iso);u=unary_union(q);c=q[0].centroid;b=u.bounds;lo=(b[0]+b[2])/2 if iso in('RU','ID','US') else c.x
    g=transform(laea(lo,c.y),u).buffer(0);return g,(lo,c.y)
