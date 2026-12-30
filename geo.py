import json,pickle,sys
from shapely.geometry import shape,box,LineString,MultiPolygon
from shapely.ops import unary_union,linemerge
P=pickle.load(open('pm/datos/paises.pkl','rb'));A={}
for f in json.load(open('/home/claude/n1/src/ne_10m_admin_1_states_provinces_lakes.geojson'))['features']:
    p=f['properties'];A.setdefault(p['adm0_a3'],[]).append((p['name'] or '',p.get('iso_3166_2') or '',shape(f['geometry']).buffer(0)))
U=lambda q:unary_union([g.buffer(1e-4) for g in q]).buffer(-1e-4)
g=lambda k:P[k]['g'].buffer(0)
a=lambda c,ks:U([z for n,i,z in A[c] if i in ks or n in ks])
cl=lambda z,*b:z.intersection(box(*b))
T={}
for k in 'CZ SK EG SY IL PS JO LB SE NO MY SG CO VE EC PA GT HN SV NI CR AT HU PL RO SI HR BA RS ME MK IN BD PK SD SS KP KR EE LV LT BY MD GE AM AZ TM UZ TJ KG KZ RU UA DE XK LK MM NP BT'.split():
    T[k]=g(k) if k in P else print('falta',k)
print('crimea en UA?',T['UA'].bounds, [ (n,i) for n,i,z in A['RUS'] if 'rim' in n or 'evast' in n])
cr=U([z for n,i,z in A['RUS'] if ('rim' in n or 'evastop' in n) and z.bounds[0]<40]) if any('rim' in n for n,i,z in A['RUS']) else None
if cr is not None:T['UA']=U([T['UA'],cr]);T['RU']=T['RU'].difference(cr.buffer(1e-3))
T['NO']=cl(T['NO'],3,57,32,71.4);T['CO']=cl(T['CO'],-80,-5,-66,13);T['EC']=cl(T['EC'],-82,-6,-74,3);T['CR']=cl(T['CR'],-86.5,7.9,-82,11.5)
ea='DE-BB DE-MV DE-TH DE-ST DE-SN'.split();be=a('DEU',['DE-BE']);T['BEE']=be.intersection(box(13.40,52.3,13.8,52.7));T['BEW']=be.intersection(box(13.0,52.3,13.40,52.7));T['BE']=be
T['DD']=U([a('DEU',ea),T['BEE']]);T['DW']=U([a('DEU',[i for n,i,z in A['DEU'] if i not in ea+['DE-BE']]),T['BEW']])
T['CS']=U([T['CZ'],T['SK']]);T['UR']=U([T['EG'],T['SY']]);T['GC']=U([T[k] for k in('CO','VE','EC','PA')]);T['CA']=U([T[k] for k in('GT','HN','SV','NI','CR')])
ro='RO-SM RO-AR RO-BH RO-TM RO-CS RO-MM RO-CJ RO-BN RO-SJ RO-HD RO-CV RO-BV RO-SB RO-MS RO-HR RO-AB RO-SV'.split()
AH={k:T[k] for k in 'AT HU CZ SK SI HR BA'.split()}
AH['RO']=a('ROU',ro);AH['RS']=a('SRB',['RS-0%d'%i for i in range(1,8)]);AH['UA']=a('UKR',['UA-21','UA-77','UA-26','UA-46','UA-61']);AH['PL']=a('POL',['PL-MA','PL-PK']);AH['IT']=a('ITA',['Bozen','Trento','Gorizia','Trieste']);AH['ME']=cl(T['ME'],18.4,42.0,19.02,42.52)
for k,z in AH.items():T['ah'+k]=z
T['AH']=U(list(AH.values()))
T['YU']=U([T[k] for k in 'SI HR BA RS ME MK XK'.split()]);T['SM']=U([T[k] for k in('RS','ME','XK')]);T['RX']=U([T['RS'],T['XK']])
su='EE LV LT BY MD GE AM AZ TM UZ TJ KG KZ RU UA'.split();T['SU']=U([T[k] for k in su])
kas=U([z for c in('IND','PAK') for n,i,z in A[c] if any(q in n for q in('Jammu','Kashmir','Ladakh','Gilgit','Baltistan','Northern Areas'))]);print('cachemira',kas.area,[n for c in('IND','PAK') for n,i,z in A[c] if any(q in n for q in('Jammu','Kashmir','Ladakh','Gilgit','Northern'))])
T['KAS']=kas;T['IN']=T['IN'].difference(kas.buffer(1e-3));T['PK']=T['PK'].difference(kas.buffer(1e-3))
T['BI']=U([T['IN'],T['PK'],T['BD'],kas]);T['KO']=U([T['KP'],T['KR']])
def lin(p,q):
    z=T[p].buffer(.004).intersection(T[q].boundary);z=linemerge(z) if z.geom_type=='MultiLineString' else z
    return [list(l.simplify(.004).coords) for l in(z.geoms if hasattr(z,'geoms') else [z]) if l.geom_type=='LineString' and l.length>.05]
FR={'CZSK':lin('CZ','SK'),'DDDW':lin('DD','DW'),'SENO':lin('SE','NO'),'KPKR':lin('KP','KR'),'SDSS':lin('SD','SS')}
for k in T:
    z=T[k];mx=max((q.area for q in z.geoms),default=0) if hasattr(z,'geoms') else z.area
    q=[x for x in(z.geoms if hasattr(z,'geoms') else [z]) if x.geom_type=='Polygon' and x.area>mx*(2e-4 if k not in('SG',) else 0)];T[k]=MultiPolygon(q).simplify(.012 if mx>60 else .004 if mx>5 else .002)
pickle.dump((T,FR),open('terr.pkl','wb'));print(len(T),{k:len(v) for k,v in FR.items()});import os;print(os.path.getsize('terr.pkl')//1000,'KB')
