import json,math,numpy as np,shapely,cv2,os,glob,sys
from shapely.geometry import shape,Polygon,MultiPolygon
from shapely import transform as tf
NE='/mnt/user-data/outputs/_archivo/dbl/ne/geojson/'
G=[(f['properties'],shape(f['geometry'])) for f in json.load(open(NE+'ne_10m_admin_0_countries.geojson'))['features']]
def cod(p):
    c='XK' if p['ADMIN']=='Kosovo' else p['ISO_A2_EH']
    return None if len(c)!=2 or c=='-9' or p['TYPE'] in('Dependency','Lease') or c in('AQ','JE','GG','IM','AX','GI') else c
def lae(lo,la,pb=False):
    f0=math.radians(la)
    def g(a):
        l,f=np.radians(a[:,0]-lo),np.radians(a[:,1]);q=np.sqrt(2/np.maximum(.02,1+math.sin(f0)*np.sin(f)+math.cos(f0)*np.cos(f)*np.cos(l)))*6371
        return np.c_[q*np.cos(f)*np.sin(l),-q*(math.cos(f0)*np.sin(f)-math.sin(f0)*np.cos(f)*np.cos(l))]
    return g
def partes(g): return list(g.geoms) if hasattr(g,'geoms') else [g]
def ang(x,y,lo,la): return math.degrees(math.acos(max(-1,min(1,math.sin(math.radians(y))*math.sin(math.radians(la))+math.cos(math.radians(y))*math.cos(math.radians(la))*math.cos(math.radians(x-lo))))))
def mic(q): c=shapely.maximum_inscribed_circle(q).coords;return c[0],math.dist(*c)
def mapa(nom,lo,la,rect,E,solo=None,amin=60):
    F=lae(lo,la);K={};caja=shapely.box(rect[0]-300,rect[2]-300,rect[1]+300,rect[3]+300)
    for p,g in G:
        c=cod(p)
        if not c or (solo and c not in solo) or not os.path.exists(f'public/flags/{c.lower()}.png'): continue
        for q in partes(g):
            if ang(*q.exterior.coords[0],lo,la)>112: continue
            k=tf(Polygon(q.exterior),F); k=k if k.is_valid else k.buffer(0)
            if k.intersects(caja): K.setdefault(c,[]).append(k)
    S={}
    for c,qs in K.items():
        v=sorted((r for q in qs for r in partes(q.intersection(caja)) if r.geom_type=='Polygon'),key=lambda q:-q.area)
        if not v: continue
        m=v[0].area;v=[q for i,q in enumerate(v) if i==0 or q.area>max(amin,m*.0012)];(x,y),r=mic(v[0]);t=1.1/E
        S[c]=dict(r=[[[round((a-rect[0])*E,1),round((b-rect[2])*E,1)] for a,b in (q.simplify(t) if q.area>900 else q).exterior.coords][:-1] for q in v],c=[round((x-rect[0])*E,1),round((y-rect[2])*E,1)],cr=round(r*E,1))
    json.dump(dict(id=nom,C=[lo,la],rect=rect,E=E,pais=S),open(f'src/shorts/{nom}.json','w'),separators=(',',':'));print(nom,len(S),os.path.getsize(f'src/shorts/{nom}.json'))
def sueltas():   # siluetas para sostener: caja unidad, centro en 0
    Q=dict(CL=(-71,-37,lambda x,y:x>-76.5),NZ=(172.5,-41,lambda x,y:150<x<179 and y<-34),AU=(134,-26,lambda x,y:x<155 and y>-44.5),GB=(-3,54.5,lambda x,y:x>-9 and y>49 and x<3),FR=(2.5,46.5,lambda x,y:-6<x<10 and y>41),US=(-97,39,lambda x,y:-126<x<-66 and 24<y<50),KI=(-157.4,1.87,lambda x,y:-157.7<x<-157 and 1.5<y<2.2),TO=(-175.1,-21.2,lambda x,y:-175.6<x<-174.8 and -21.6<y<-20.9),PE=(-75,-9.5,lambda x,y:True))
    R={}
    for p,g in G:
        c=cod(p)
        if c not in Q: continue
        lo,la,ok=Q[c];v=[tf(Polygon(q.exterior),lae(lo,la)) for q in partes(g) if ok(*q.representative_point().coords[0])];v=[q if q.is_valid else q.buffer(0) for q in v];v=[r for q in v for r in partes(q)];v.sort(key=lambda q:-q.area);v=[q for q in v if q.area>v[0].area*.0015]
        x0,y0,x1,y1=MultiPolygon(v).bounds;s=100/max(x1-x0,y1-y0);cx,cy=(x0+x1)/2,(y0+y1)/2;T=lambda a,b:[round((a-cx)*s,2),round((b-cy)*s,2)];(x,y),r=mic(v[0])
        R[c]=dict(r=[[T(*q) for q in k.simplify(.35/s).exterior.coords][:-1] for k in v],c=T(x,y),cr=round(r*s,2),w=round((x1-x0)*s,1),h=round((y1-y0)*s,1),km=round(100/s));print(c,R[c]['w'],R[c]['h'],R[c]['cr'],R[c]['km'],len(v))
    json.dump(R,open('src/shorts/pu_sil.json','w'),separators=(',',':'))
if __name__=='__main__':
    mapa('pu',-150,-28,[-10200,8800,-6200,6600],.2); sueltas()
    mapa('la',62,38,[-7600,7600,-5600,5400],.24)
    import importlib.util;sys.path.insert(0,'../b3')
    src=open('../b3/tex.py').read();a=src.index('TI=np');b=src.index('def lee');c=src.index('def tine');d=src.index('def tela');exec(src[a:b]+src[c:d],globals())
    NO='af sa ir iq il bn'.split();n=0
    for f in glob.glob('public/flags/??.png'):
        k=os.path.basename(f)[:2];im=cv2.imread(f,1);z=im if k in NO else tine(im)
        if k in('ru','th'):z=z.copy();z[np.abs(z.astype(int)-TI).max(2)>60]=(96,30,74)
        cv2.imwrite(f'public/flags/{k}_t.png',z);n+=1
    print('teñidas',n)
