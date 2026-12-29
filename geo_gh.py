# mide países (tierra principal + islas a <100 km) y guarda siluetas giradas
import json,math,numpy as np
from shapely.geometry import shape,Polygon,MultiPolygon
from shapely.ops import unary_union
from shapely import transform as tf
import shapely
def lae(lo,la):
    f0=math.radians(la)
    def f(a):
        l,p=np.radians(a[:,0]-lo),np.radians(a[:,1]);d=1+math.sin(f0)*np.sin(p)+math.cos(f0)*np.cos(p)*np.cos(l);q=np.sqrt(2/np.maximum(d,.02))*6371.0088
        return np.c_[q*np.cos(p)*np.sin(l),-q*(math.cos(f0)*np.sin(p)-math.sin(f0)*np.cos(p)*np.cos(l))]
    return f
def diam(g):
    h=np.array(g.convex_hull.exterior.coords);D=np.hypot(h[:,None,0]-h[None,:,0],h[:,None,1]-h[None,:,1]);i,j=np.unravel_index(D.argmax(),D.shape);return D[i,j],h[i],h[j]
F=json.load(open('n0.geojson'))['features']
A=json.load(open('de1.json'))['features']
def mide(a):
    k,n,geom=a
    ps=[p for p in getattr(geom,'geoms',[geom])];m=max(ps,key=lambda p:p.area*math.cos(math.radians(p.centroid.y)));c=m.representative_point();P=lae(c.x,c.y)
    q=[tf(Polygon(p.exterior.segmentize(.5)),P).buffer(0) for p in ps];q=[z.simplify(.15) for p in q for z in getattr(p,'geoms',[p]) if z.area>0];q=[z for z in q if z.area>0];q.sort(key=lambda p:-p.area)
    C=[q[0]];R=q[1:];ch=True
    while ch and R:
        ch=False;u=unary_union([x.simplify(1) for x in C]).buffer(100,quad_segs=4);N=[x for x in R if u.intersects(x)]
        if N: C+=N;ids={id(x) for x in N};R=[x for x in R if id(x) not in ids];ch=True
    U=unary_union(C);L,a,b=diam(U);ar=U.area
    ang=math.atan2(b[1]-a[1],b[0]-a[0]);
    if math.cos(ang)<0: ang+=math.pi
    tol=L/260;S=[p.simplify(tol) for p in C if p.area>ar*2e-4 or p.area>tol*tol*4];S=[p for p in S if not p.is_empty and p.geom_type=='Polygon']
    ctr=(a+b)/2
    return k,dict(n=n,L=round(L,1),A=round(ar),ang=round(ang,4),r=[[[round((x-ctr[0])/L,4),round((y-ctr[1])/L,4)] for x,y in p.exterior.coords] for p in sorted(S,key=lambda p:-p.area)[:60]])
T=[(x['properties']['ISO_A2_EH'].lower(),x['properties']['NAME_EN'],shape(x['geometry'])) for x in F if x['properties']['TYPE'] in('Sovereign country','Country','Sovereignty') and len(x['properties']['ISO_A2_EH'])==2]
T+=[('de-'+x['properties']['iso_3166_2'][3:].lower(),x['properties']['name'],shape(x['geometry'])) for x in A]
from multiprocessing import get_context;Pool=get_context('fork').Pool
with Pool(4) as e: O=dict(e.imap_unordered(mide,T))
# anillo
g=[shape(x['geometry']) for x in F if x['properties']['ISO_A2_EH']=='DE'][0];P=lae(10,50)
q=[tf(Polygon(p.exterior.segmentize(.3)),P) for p in g.geoms];mk=max(q,key=lambda p:p.area)
k=math.sqrt(mk.area/3.14e6);CL,GAP,SM=330*k,70*k,60*k
near=unary_union([p for p in q if p.distance(mk)<12])
env=near.buffer(CL,quad_segs=24).buffer(-CL+GAP,quad_segs=24)
if env.geom_type!='Polygon': env=max(env.geoms,key=lambda p:p.area)
def rem(xy,n):
    p=np.r_[xy,xy[:1]];d=np.hypot(*np.diff(p,axis=0).T);c=np.r_[0,np.cumsum(d)];u=np.linspace(0,c[-1],n,endpoint=False);return np.c_[np.interp(u,c,p[:,0]),np.interp(u,c,p[:,1])],c[-1]
xy,_=rem(np.array(env.exterior.coords)[:-1],3000);s=SM/(_/3000);n=int(3*s);ker=np.exp(-.5*(np.arange(-n,n+1)/s)**2);ker/=ker.sum()
xy=np.c_[tuple(np.convolve(np.r_[xy[-n:,i],xy[:,i],xy[:n,i]],ker,'valid') for i in(0,1))]
if .5*np.sum(xy[:,0]*np.roll(xy[:,1],-1)-np.roll(xy[:,0],-1)*xy[:,1])<0: xy=xy[::-1]
i0=int(np.argmin(xy[:,1]));xy=np.roll(xy,-i0,0);xy,L=rem(xy,1400)
t=np.roll(xy,-1,0)-np.roll(xy,1,0);t/=np.hypot(*t.T)[:,None]
json.dump(dict(L=round(L,1),anc=round(max(220*k,60),1),P=np.round(xy,1).tolist(),n=np.round(np.c_[t[:,1],-t[:,0]],4).tolist()),open('anillo.json','w'),separators=(',',':'))
json.dump(O,open('sil.json','w'),separators=(',',':'))
print('ANILLO',L,'area',mk.area,'k',k,'anc',220*k)
for k_,v in sorted(O.items(),key=lambda z:z[1]['L']): print(k_,v['n'],v['L'],end=' | ')
print(len(O))
