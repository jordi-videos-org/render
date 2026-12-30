# aguja_geo.py cod H(ISO) lonPiv latPiv "X0 X1 Y0 Y1" E [listado] -> src/shorts/ag_<cod>.json : contornos LAEA centrada en el eje (girar en el plano = girar en la esfera) y ángulo real de contacto
import json,math,sys,numpy as np,shapely
from shapely.geometry import shape,MultiPolygon,Polygon
from shapely.ops import unary_union
from shapely import transform as tf, affinity as af
cod,H,lo,la,rect,E=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]),[float(v) for v in sys.argv[5].split()],float(sys.argv[6])
solo=float(sys.argv[7]) if len(sys.argv)>7 else 0   # km maximos desde el eje para partes de la aguja
G=json.load(open('/mnt/user-data/outputs/_archivo/dbl/ne/geojson/ne_10m_admin_0_countries.geojson'))
def lae(a):
    r=np.radians;l,f,f0=r(a[:,0]-lo),r(a[:,1]),math.radians(la);q=np.sqrt(2/np.maximum(.02,1+math.sin(f0)*np.sin(f)+math.cos(f0)*np.cos(f)*np.cos(l)))*6371
    return np.c_[q*np.cos(f)*np.sin(l),-q*(math.cos(f0)*np.sin(f)-math.sin(f0)*np.cos(f)*np.cos(l))]
R0=max(abs(v) for v in rect)*1.5; caja=shapely.box(rect[0]-150,rect[2]-150,rect[1]+150,rect[3]+150); K={}
for f in G['features']:
    p=f['properties']; c=p['ISO_A2_EH']
    if p['ADMIN']=='Kosovo': c='XK'
    if len(c)!=2 or c=='-9' or p['TYPE'] in('Dependency','Lease') or c in('AQ','JE','GG','IM','AX','GI','EH'): continue
    g=shape(f['geometry'])
    for q in (g.geoms if isinstance(g,MultiPolygon) else [g]):
        x,y=q.exterior.coords[0]; d=math.degrees(math.acos(max(-1,min(1,math.sin(math.radians(y))*math.sin(math.radians(la))+math.cos(math.radians(y))*math.cos(math.radians(la))*math.cos(math.radians(x-lo))))))*111.2
        if d>R0*2.5: continue
        k=tf(Polygon(q.exterior),lae)
        if not k.is_valid: k=k.buffer(0)
        if k.intersects(caja): K.setdefault(c,[]).append(k)
ag=K.pop(H); ag=[q for q in ag if q.area>30]
if solo: ag=[q for q in ag if max(math.hypot(x,y) for x,y in q.exterior.coords)<solo]
ag.sort(key=lambda q:-q.area); far=max((p for q in ag for p in q.exterior.coords),key=lambda p:math.hypot(*p)); R=math.hypot(*far); Rkm=2*6371*math.asin(R/2/6371)
A=unary_union(ag).simplify(1.5); sal={}; info=[]
Rot=[af.rotate(A,a,origin=(0,0)) for a in range(0,360)]   # y hacia abajo: +a = horario, igual que en pantalla
for c,qs in K.items():
    U=unary_union(qs); 
    if U.distance(shapely.Point(0,0))>R*2.9 and not U.intersects(caja): continue
    h=None
    if U.distance(shapely.Point(0,0))<R:
        base=Rot[0].intersection(U).area; V=U.simplify(1)
        shapely.prepare(V); b0=V.intersection(A).area; um=min(6,V.area*.02)+(1.25*b0 if b0<V.area*.8 else 0)
        for a in range(1,357):
            if V.intersects(Rot[a]) and V.intersection(Rot[a]).area>um: h=a;break
        if h is not None and h>1:   # afina a decimas
            for d in np.arange(h-1,h,.1):
                if V.intersection(af.rotate(A,d,origin=(0,0))).area>um: h=round(float(d),1);break
    falta=U.distance(shapely.Point(0,0))-R
    v=[q.intersection(caja) for q in qs]; v=[r for q in v for r in (q.geoms if hasattr(q,'geoms') else [q]) if r.geom_type=='Polygon']
    if not v: continue
    v.sort(key=lambda q:-q.area); m=v[0].area; v=[q for i,q in enumerate(v) if i==0 or q.area>max(8,m*.0006)]
    vis=shapely.box(*[rect[i] for i in(0,2,1,3)]); M=v[0].intersection(vis); M=M if M.geom_type=='Polygon' and M.area>0 else (max(M.geoms,key=lambda q:q.area) if hasattr(M,'geoms') and len(M.geoms) else v[0])
    if M.geom_type!='Polygon': M=v[0]
    mc=shapely.maximum_inscribed_circle(M).coords; tol=1.6/E*.8
    P=lambda x,y:[round((x-rect[0])*E,1),round((y-rect[2])*E,1)]
    sal[c]=dict(r=[[P(x,y) for x,y in (q.simplify(tol) if q.area>400 else q).exterior.coords][:-1] for q in v],c=P(*mc[0]),cr=round(math.dist(*mc)*E,1),h=h)
    info.append((h if h is not None else 999,c,round(falta)))
P=lambda x,y:[round((x-rect[0])*E,1),round((y-rect[2])*E,1)]
mc=shapely.maximum_inscribed_circle(ag[0]).coords
json.dump(dict(id='ag_'+cod,cod=cod,C=[lo,la],rect=[int(v) for v in rect],E=E,R=round(R*E,1),Rkm=round(Rkm),piv=P(0,0),ag=dict(r=[[P(x,y) for x,y in q.simplify(1.6).exterior.coords][:-1] for q in ag],c=P(*mc[0]),cr=round(math.dist(*mc)*E,1)),pais=dict(sorted(sal.items()))),open(f'/home/claude/ag/src/shorts/ag_{cod}.json','w'),separators=(',',':'))
info.sort(); t=[i for i in info if i[0]<999]; print('R',round(Rkm),'km; toca',len(t)); print(' '.join(f'{c}:{h}' for h,c,_ in t)); print('SE SALVAN:',' '.join(f'{c}:{f}km' for h,c,f in sorted(info,key=lambda i:i[2]) if h==999))
