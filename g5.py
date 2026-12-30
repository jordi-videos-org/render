"""g5.py: segunda pasada. Suelo nítido y escenas vectoriales en los planos cercanos (tiempos absolutos)"""
from g4 import *
import cap
from vida import *
SU=cap.SU
def su(a,b,tipo,nieve=0.):SU.append((a,b,tipo,nieve))
def esc(t0,t1,e,fin=.5,z='b'):ev(z,t0,t1-t0,lambda c,v,t,u:e.pinta(c,v,t,1-ei(cl((t-(t1-t0)+fin)/fin))))
def mas_cam(t,d,lo,la,w,ti,ro=0):
    """mete un movimiento extra dentro de un plano largo"""
    for i,(a,b) in enumerate(zip(CK,CK[1:])):
        if a[0]<=t<b[0]:
            k=camara(CK,t);assert t+d<b[0]+.01,(t,b);n=[[t,*k,'l'],[t+d,lo,la,w,ti,ro]];q=b[0]-t-d;b[1:6]=[lo,la,w*(1-min(.1,.010*q)),ti,ro+min(1.2,q*.1)];CK[i+1:i+1]=n;sfx('whoosh',t+.2,.35);return
# --- suelos
for a,b,tp,n in((50,78,'desierto',0),(88,114.5,'prado',0),(158,178,'prado',0),(178,195.5,'bosque',0),(195.5,212,'pinos',.85),(212,256,'bosque',0),(274,294.5,'bosque',0),(294.5,317,'mixto',0),(328,347,'bosque',0),(371,428,'mixto',0),(428,456,'pinos',1.),(460,472,'mixto',0),(495,516,'mixto',0),(549,564,'bosque',0),(644,687,'mixto',0),(771,797,'pinos',0),(799,820,'prado',0),(855,864,'mixto',0),(886,917,'campos',0),(918,928,'mixto',0),(996,1006,'desierto',0),(1058,1068,'prado',.7),(1073,1114,'mixto',0),(1114,1127,'mixto',0),(1139,1157,'prado',0),(1157,1182,'campos',0),(1285,1301,'bosque',0),(1325,1334,'campos',0),(1338,1353,'desierto',0),(1399,1426,'campos',0),(1490,1499,'mixto',0),(1499,1504,'campos',0),(1541,1549,'mixto',0),(1591,1604,'prado',0),(1655,1666,'prado',0),(1734,1748,'desierto',0)):su(a,b,tp,n)
# --- 21.000 a. C.: lago, matorral y mamuts
def lago(lo,la,rx,ry,ini=0.):
    def f(c,v,t,k):
        g=eo((t-ini)/1.);n=60;q=[(lo+math.cos(i/n*6.2832)*rx*g*(1+.10*math.sin(i*.9)+.06*math.sin(i*2.3+1)),Y(la)+math.sin(i/n*6.2832)*ry*g*(1+.12*math.sin(i*1.3+2)+.05*math.sin(i*2.9))) for i in range(n)]
        P=pr(v,q)
        for z,co in((1.06,'#efe3c4'),(1.02,'#d8c79c'),(1.,'#3c93ab'),(.93,'#2f7f9b'),(.80,'#286f8c')):m=P.mean(0);pol(c,m+(P-m)*z,co,k*(.8 if z>1.03 else 1))
        c.save();h=skia.Path();h.addPoly([skia.Point(float(a),float(b)) for a,b in P],True);c.clipPath(h,skia.ClipOp.kIntersect,True);r=np.random.default_rng(4).random((60,3));b0,b1=P.min(0),P.max(0)
        for a,b,z in r:x=float(b0[0]+(b1[0]-b0[0])*((a+t*.008)%1));y=float(b0[1]+(b1[1]-b0[1])*b);w=18+46*z;c.drawLine(x,y,x+w,y,pt('#dff6ff',(.25+.35*math.sin(t*2+z*20))*k*.8,w=2.2))
        c.restore()
    return f
for t0,t1 in((55.2,76.5),(1736.2,1742.8)):
    e=Escena();e.suelo(lago(-106.30,33.02,.34,.075));e.suelo(lago(-106.02,32.70,.12,.03,.4))
    for i in range(5):
        x0=-106.66+.05*i;e.mueve(lambda t,x0=x0,i=i:(x0+t*.0085,32.905-.014*(i%2)),lambda c,v,x,y,t,k,g,i=i:gente_(c,v,x,y,(118,96,104,70,60)[i],'#4a3220',k,'mammoth',t*.35+i,False,True),.2*i)
    e.arboles(34,-106.42,32.80,.36,.10,.010,0,3,False,'#7d8a4c');esc(t0,t1,e)
# --- 1100: Cahokia
e=Escena();CA=(-90.06,38.655);e.suelo(lambda c,v,t,k:pol(c,pr(v,[(-90.09,Y(38.665)),(-90.03,Y(38.665)),(-90.03,Y(38.640)),(-90.09,Y(38.640))]),'#cbb279',.85*k*cl(t/.8)))
e.suelo(lambda c,v,t,k:[c.drawCircle(*map(float,p),3.2,pt('#6b4a2a',k*cl(t/2-.3))) for p in pr(v,[(-90.06+math.cos(q/170*6.283)*.135,Y(38.657)+math.sin(q/170*6.283)*.082) for q in range(170)])])
e.mete(-90.06,38.672,lambda c,v,x,y,t,k,g:monticulo(c,v,x,y,.066,.0085,k,g,3,True),.3)
r=np.random.default_rng(6);PM=[]
while len(PM)<44:
    p=(-90.06+r.normal(0,.13),38.657+r.normal(0,.052))
    if abs(p[0]+90.06)<.045 and abs(p[1]-38.66)<.024 or any(math.hypot(p[0]-q[0],(p[1]-q[1])*1.3)<.028 for q in PM) or agua_en(*p,.02):continue
    PM.append(p)
for i,p in enumerate(PM):e.mete(*p,lambda c,v,x,y,t,k,g,w=.016+.014*r.random(),ch=i%3==0:monticulo(c,v,x,y,w,w*.17,k,g,1,ch),.8+i*.11)
for i in range(90):
    p=(-90.06+r.normal(0,.15),38.657+r.normal(0,.062))
    if agua_en(*p,.012) or abs(p[0]+90.06)<.034 and abs(p[1]-38.655)<.02:continue
    e.mete(*p,lambda c,v,x,y,t,k,g,i=i:cono(c,v,x,y,.0036,.0062,'#c79f5a',k,g,None,t,i%9==0),1.2+i*.05)
for i in range(46):
    a0=r.random()*6.283;ra=.02+.10*r.random();vv=(.05+.06*r.random())*(1 if i%2 else -1);e.mueve(lambda t,a0=a0,ra=ra,vv=vv:(-90.06+math.cos(a0+t*vv)*ra,38.655+math.sin(a0+t*vv)*ra*.45),lambda c,v,x,y,t,k,g,vv=vv:gente_(c,v,x,y,25,'#ffe2b8',k,'walk',t,vv>0),1.5+i*.05)
e.dat=None;esc(89.6,109.6,e,1.2)
e=Escena()
for i,p in enumerate(PM):e.mete(*p,lambda c,v,x,y,t,k,g,w=.016+.014*((i*37%50)/50):monticulo(c,v,x,y,w,w*.15,k,1,1,False,'#66753a'),0)
e.mete(-90.06,38.672,lambda c,v,x,y,t,k,g:monticulo(c,v,x,y,.066,.0085,k,1,3,False,'#66753a'));e.arboles(40,-90.06,38.655,.14,.05,.009,0,5);esc(108.6,113.6,e,.8)
# --- 1565: San Agustín
e=Escena();e.ciudad(-81.335,29.895,4,3,.012,'cabana',.2,1.4,0,2,.1);e.poli([(-81.325,29.945),(-81.285,29.945),(-81.285,29.918),(-81.325,29.918)],.011,'#7d5c38','#b99a62',.1);e.bloque(-81.305,29.931,.016,.012,.018,'#8a6845','#a08a58',.3);e.iglesia(-81.345,29.872,.013,.9);e.arboles(34,-81.40,29.90,.12,.10,.015,.3,2,True)
e.mueve(lambda t:(-81.18+.02*math.sin(t*.5),29.90),lambda c,v,x,y,t,k,g:gente_(c,v,x,y,140,'#ffffff',k,'galleon',t*.15,True));esc(163.2,174.4,e)
# --- 1607: Jamestown
def fuerte_j(e,ini=0.,noche=False):
    T3=[(-76.835,37.232),(-76.725,37.232),(-76.78,37.185)];r=np.random.default_rng(2);P=[]
    for i in range(3):
        a,b=T3[i],T3[(i+1)%3];n=20
        for j in range(n):P.append((lerp(a[0],b[0],j/n),lerp(a[1],b[1],j/n)))
    for i,p in enumerate(P):e.mete(*p,lambda c,v,x,y,t,k,g:prisma(c,v,giro([(-.0022,-.0016),(.0022,-.0016),(.0022,.0016),(-.0022,.0016)],x,y,0),.013,'#7a5632','#a47c4c',k,g),ini+i*.03)
    for i,p in enumerate(T3):e.mete(*p,lambda c,v,x,y,t,k,g:prisma(c,v,[(x+math.cos(q)*.011,y+math.sin(q)*.009) for q in np.arange(0,6.28,.785)],.017,'#6d4b2b','#94703f',k,g),ini+.5+i*.2)
    e.casas([(-76.80,37.224),(-76.775,37.225),(-76.755,37.221),(-76.79,37.212),(-76.768,37.208)],.011,ini=ini+.8);e.iglesia(-76.782,37.218,.009,ini+1.3,'#b79a6b')
e=Escena();fuerte_j(e,.2)
for i in range(14):e.mueve(lambda t,i=i:(-76.78+.028*math.cos(t*.12*(1 if i%2 else -1)+i),37.217+.008*math.sin(t*.12+i)),lambda c,v,x,y,t,k,g,i=i:gente_(c,v,x,y,26,['#ffffff','#ffd9a8'][i%2],k,'walk',t,i%2==0),1.5)
e.arboles(30,-76.9,37.27,.17,.05,.014,.3,4);[e.mete(-76.80+.035*i,37.165-.004*i,lambda c,v,x,y,t,k,g,i=i:gente_(c,v,x,y,96,'#f3e7c9',k,'galleon',t*.12+i),.4+i*.2) for i in range(3)];esc(181.5,195.8,e,.3)
e=Escena();fuerte_j(e,-3);e.hogueras([(-76.785,37.206),(-76.765,37.215)],13)
for i in range(9):e.mete(-76.81+.0065*i+.003*(i%2),37.2135+.003*(i%3),lambda c,v,x,y,t,k,g,i=i:prisma(c,v,[(x-.0018,y-.0005),(x+.0018,y-.0005),(x+.0018,y+.0005),(x-.0018,y+.0005)],.0065,'#8d8a84','#c9c6c0',k,g),4+i*1.1)
for i in range(6):e.mueve(lambda t,i=i:(-76.795+.012*i+t*.0004,37.209),lambda c,v,x,y,t,k,g:gente_(c,v,x,y,26,'#cfd8e2',k,'walk',t*.3),0)
esc(195.4,213.,e,.6)
e=Escena();fuerte_j(e,-3);esc(212.8,230.6,e)
# --- 1619 y 1620
e=Escena();e.casas([(-76.36,37.02),(-76.33,37.035),(-76.38,37.04)],.028,ini=.3);e.arboles(26,-76.5,37.1,.35,.12,.035,.2,3);esc(247.6,254.,e)
e=Escena();e.casas([(-70.71+.035*(i%4),41.985-.022*(i//4)) for i in range(8)],.022,ini=.8);e.mete(-70.60,41.955,lambda c,v,x,y,t,k,g:gente_(c,v,x,y,150,'#ffffff',k,'galleon',t*.12,True),.4);e.arboles(40,-70.85,41.95,.3,.16,.03,.2,5);e.hogueras([(-70.665,41.955)],17,1.5)
for i in range(10):e.mueve(lambda t,i=i:(-70.68+.07*math.cos(t*.1+i*.7),41.955+.018*math.sin(t*.1+i*.7)),lambda c,v,x,y,t,k,g,i=i:gente_(c,v,x,y,30,['#ffffff','#e6b27a'][i%2],k,'walk',t,math.sin(t*.1+i*.7)>0),1.4)
esc(279.6,292.6,e)
e=Escena();N0=e.ciudad(-73.992,40.716,3,4,.0085,'colonial',.4,1.6,.18,4,.1);
for i in range(22):e.mete(-74.045+.0034*i,40.738+.0004*i,lambda c,v,x,y,t,k,g:prisma(c,v,[(x-.0016,y-.0012),(x+.0016,y-.0012),(x+.0016,y+.0012),(x-.0016,y+.0012)],.009,'#7a5632','#a47c4c',k,g),.9+i*.04)
def molino(c,v,x,y,t,k,g,u=.016):
    prisma(c,v,[(x+math.cos(q)*u*.34,y+math.sin(q)*u*.30) for q in np.arange(0,6.28,.785)],u*1.3,'#d9cdb4','#6a4a34',k,g);X,Y_=map(float,pr(v,[(x,y+u*.2)])[0]);h=u*1.25*alt(v,x,y)*g;L=u*.95*alt(v,x,y)*g
    for i in range(4):
        a=t*1.3+i*1.5708;c.drawLine(X,Y_-h,X+math.cos(a)*L,Y_-h+math.sin(a)*L,pt('#5a4128',k,w=3));q=a+.16;p=skia.Path();p.moveTo(X+math.cos(a)*L*.2,Y_-h+math.sin(a)*L*.2);p.lineTo(X+math.cos(a)*L,Y_-h+math.sin(a)*L);p.lineTo(X+math.cos(q)*L,Y_-h+math.sin(q)*L);p.lineTo(X+math.cos(q+.2)*L*.3,Y_-h+math.sin(q+.2)*L*.3);p.close();c.drawPath(p,pt('#f4ecd8',.92*k));c.drawPath(p,pt('#5a4128',.6*k,w=1.2))
e.mete(-74.025,40.70,molino,1.1);e.arboles(40,-73.95,40.80,.12,.06,.013,.3,6);e.trafico(16,.0085,1.8,.8,('#ffffff','#ffd9a8'),26);esc(295.6,315.,e)
# --- 1754: bosque
e=Escena();e.arboles(150,-79.68,39.88,.75,.24,.040,0,9,False,'#3f7034')
e.tropa(-79.90,39.82,8,3,.026,.026,'#ff8d86','musket',74,(-79.775,39.862),(.2,4.),.1,None,0);e.tropa(-79.48,39.93,6,3,.026,.026,'#c3b2ff','musket',74,(-79.575,39.892),(1.,4.),.6,(8.4,10.,.45),0,0,2,True);esc(334.6,347.,e)
# --- 1773: Boston
e=Escena();e.ciudad(-71.062,42.358,5,4,.0088,'colonial',.1,1.4,.25,5,.08,evita=((-71.035,42.343,.02),));e.iglesia(-71.075,42.362,.010,.6);e.trafico(16,.0088,1.4,.8,('#ffffff','#ffd9a8','#cfe0ff'),25);e.arboles(26,-71.13,42.37,.06,.05,.010,.4,3);esc(382.6,393.4,e)
e=Escena();e.casas([(-71.29,42.468,.1),(-71.262,42.474,-.1),(-71.235,42.476),(-71.205,42.472,.15),(-71.30,42.446,.3),(-71.285,42.425,-.2),(-71.18,42.470)],.013,'#d9cdb8','#5a4a3e',.2);e.iglesia(-71.245,42.462,.011,.5);e.camino([(-71.0,42.385),(-71.1,42.41),(-71.19,42.437),(-71.25,42.452),(-71.34,42.47)],.009);e.arboles(50,-71.24,42.45,.17,.055,.011,.2,8)
e.tropa(-71.06,42.402,9,4,.0078,.0085,'#ff6b66','musket',44,(-71.165,42.433),(.3,5.),.1,None,0,0,1,True);e.tropa(-71.252,42.448,6,3,.0085,.0085,'#8db4ff','musket',44,None,(0,1),.9,(7.2,8.6,.35),0);esc(393.6,406.6,e)
# --- 1776 y 1787: Filadelfia
def fila(e,ini,w=1.):
    e.ciudad(-75.165,39.952,9,5,.0125*w,'colonial',ini,1.8,.10,6,.06,evita=((-75.155,39.949,.034),))
    def hall(c,v,x,y,t,k,g):
        prisma(c,v,[(x-.034,y-.016),(x+.034,y-.016),(x+.034,y+.016),(x-.034,y+.016)],.0002,'#6f9a4a','#7fa856',k,1,False)
        for dx in(-.021,.021):casa(c,v,x+dx,y,.013,.009,.009,0,'#a5503c','#5a5e63',k,g,'#f2ead8')
        casa(c,v,x,y,.026,.0115,.012,0,'#a5503c','#5a5e63',k,g,'#f2ead8');u=.0058;prisma(c,v,[(x-u,y-u*.2),(x+u,y-u*.2),(x+u,y+u*1.4),(x-u,y+u*1.4)],.024,'#b25d46','#efe8d8',k,g,vent=(4,1,'#f2ead8'));u=.0036;prisma(c,v,[(x-u,y+.001),(x+u,y+.001),(x+u,y+.006),(x-u,y+.006)],.008,'#f3eee2','#e6dfce',k,g,False,.024);X,Y_=map(float,pr(v,[(x,y+.006)])[0]);H_=alt(v,x,y)*g;pol(c,[(X-.0036*H_,Y_-.032*H_),(X+.0036*H_,Y_-.032*H_),(X,Y_-.047*H_)],'#7c8790',k,1.)
    e.mete(-75.155,39.946,hall,ini+.2);e.trafico(26,.0125*w,ini+1.2,.7,('#ffffff','#ffd9a8','#cfe0ff'),26);e.trafico(8,.0125*w,ini+1.2,1.,kind='carro',sem=9)
    for i in range(4):e.mueve(lambda t,i=i:(-75.105+.02*i+.006*math.sin(t*.4+i),39.968+.0085*i),lambda c,v,x,y,t,k,g,i=i:gente_(c,v,x,y,70,'#ffffff',k,'galleon',t*.12+i),ini+.5)
    e.arboles(34,-75.16,39.90,.16,.02,.014,ini+.3,3)
e=Escena();fila(e,.2);esc(407.,422.8,e)
e=Escena();fila(e,-.4)
for i in range(18):e.mueve(lambda t,i=i:(lerp(-75.155+(.12 if i%2 else -.12)*(1+.3*(i%5)/5),-75.155,eio((t-i*.22)/3.)),lerp(39.935+.003*(i%5),39.944,eio((t-i*.22)/3.))) if 0<t-i*.22<3 else None,lambda c,v,x,y,t,k,g,i=i:gente_(c,v,x,y,38,'#ffe08a',k,'walk',t,i%2==1),.2)
esc(496.8,515.,e);mas_cam(503.4,2.2,-75.156,39.952,.36,52,-4)
# --- invierno 1776
e=Escena();e.tiendas([(-75.18+.062*(i%7)+.02*(i//7%2),40.185-.034*(i//7)) for i in range(28)],.036,.2,.05,'#e6e2d6');e.hogueras([(-75.10,40.20),(-74.97,40.165),(-74.86,40.20),(-75.03,40.125)],20,.8);e.tropa(-74.98,40.215,10,1,.045,.02,'#8db4ff','person',42,None,(0,1),1.)
for i in range(16):e.mueve(lambda t,i=i:(-74.9+(-.2 if i%2 else .2)*(.3+t*.09)-(.02*i),40.15+.012*(i%6)),lambda c,v,x,y,t,k,g,i=i:gente_(c,v,x,y,40,'#8db4ff',k*(1-cl((t-6)/3)),'walk',t,i%2==1),3.)
esc(430.,440.4,e)
def hielos(e,L,n,ini=0.):
    q=ruta(L,60);r=np.random.default_rng(12)
    for i in range(n):
        f0,o,s_=r.random(),r.uniform(-.0065,.0065),r.uniform(.0025,.006);e.mueve(lambda t,f0=f0,o=o:tuple(en_ruta(q,(f0+t*.012)%1)+[o,o*.4]),lambda c,v,x,y,t,k,g,s_=s_:prisma(c,v,[(x+math.cos(z)*s_,y+math.sin(z)*s_*.7) for z in(0,1.1,2.,3.3,4.4,5.3)],.0009,'#a9cbdc','#f4fbff',k,g,False),ini)
DEL=[(-74.98,40.40),(-74.93,40.34),(-74.87,40.30),(-74.83,40.26),(-74.78,40.22),(-74.74,40.14)]
e=Escena();hielos(e,DEL,60);e.ciudad(-74.742,40.246,4,3,.0095,'colonial',.2,1.2,.1,7,.2,noche=True);e.arboles(60,-74.9,40.2,.12,.05,.012,.1,4,False,'#5b7a66')
for i in range(6):
    e.mueve(lambda t,i=i:(lerp(-74.925,-74.862,eio((t-.6-i*.5)/3.4))+.006*i,lerp(40.292,40.262,eio((t-.6-i*.5)/3.4))+.0075*i),lambda c,v,x,y,t,k,g:(prisma(c,v,[(x-.011,y),(x-.007,y-.003),(x+.007,y-.003),(x+.011,y),(x+.007,y+.003),(x-.007,y+.003)],.0035,'#4a3826','#6a5238',k,g),[gente_(c,v,x-.006+.004*j,y-.0005,27,'#8db4ff',k,'person',t,False,False) for j in range(4)]),0)
e.tropa(-74.868,40.255,9,4,.0075,.0075,'#8db4ff','musket',42,(-74.79,40.234),(4.6,8.),4.,None,.6);esc(440.,455.4,e)
# --- Yorktown
e=Escena();e.ciudad(-76.51,37.232,4,3,.020,'colonial',.2,1.,.1,8,.15);e.tiendas([(-76.98+.05*(i%6),37.36-.045*(i//6)) for i in range(18)],.032,.1,.04);e.tropa(-76.74,37.215,9,4,.026,.026,'#8db4ff','musket',46,(-76.63,37.21),(.6,3.5),.2,None,.5);e.tropa(-76.52,37.205,5,2,.026,.026,'#ff8d86','musket',44,None,(0,1),.4,(2.5,5.4,.5),0,0,3,True)
for i in range(4):e.mete(-76.70+.018*i,37.25-.030*i,lambda c,v,x,y,t,k,g:gente_(c,v,x,y,66,'#e8edf4',k,'cannon',t,True,False),.8)
esc(462.6,470.6,e)
# --- Nueva Orleans
e=Escena();e.ciudad(-90.07,29.965,3,2,.075,'latino',.4,1.2,.1,3,.1)
for i in range(6):e.mueve(lambda t,i=i:tuple(en_ruta(RB,cl(.05+.15*i+t*.012))),lambda c,v,x,y,t,k,g:coche(c,v,x,y,.085,.9,'#8a6238',k,2.4,.4,True,'#c79f5a'),.3+i*.2)
RB=ruta([(-91.2,31.2),(-91.3,30.7),(-91.1,30.3),(-90.8,30.05),(-90.4,30.0),(-90.05,29.92)],50);esc(551.6,563.4,e)
# --- 1814: Washington y Baltimore
def casablanca(c,v,x,y,t,k,g,m='#f4f2ea'):
    prisma(c,v,[(x-.030,y-.011),(x+.030,y-.011),(x+.030,y+.011),(x-.030,y+.011)],.017,m,'#c9ccd0',k,g,vent=(2,9,'#39424f'));u=.0095;prisma(c,v,[(x-u,y+.004),(x+u,y+.004),(x+u,y+.016),(x-u,y+.016)],.0175,m,'#dfe1e2',k,g,False);q=pr(v,[(x-u,y+.016),(x+u,y+.016)]);h=.0175*alt(v,x,y)*g
    for i in range(5):z=q[0]+(q[1]-q[0])*(i+.5)/5;c.drawLine(float(z[0]),float(z[1]),float(z[0]),float(z[1]-h),pt('#ffffff',k,w=max(3,h*.06)));c.drawLine(float(z[0]+3),float(z[1]),float(z[0]+3),float(z[1]-h),pt('#8d929b',.6*k,w=2))
    pol(c,[q[0]-[0,h],q[1]-[0,h],(q[0]+q[1])/2-[0,h*1.32]],m,k,1.2)
e=Escena();e.ciudad(-76.995,38.898,8,4,.0105,'colonial',.2,1.4,.0,9,.42,evita=((-77.037,38.893,.05),));e.mete(-77.037,38.892,casablanca,.2);e.tropa(-76.84,38.905,9,4,.0085,.0085,'#ff6b66','musket',46,(-76.965,38.886),(.4,4.5),.1,None,0,0,1,True);e.arboles(30,-77.03,38.862,.05,.008,.010,.2,2);e.hogueras([(-77.06+.0115*i,38.893-.0012*(i%2)) for i in range(5)],54,7.4);esc(650.4,667.,e)
e=Escena();ES=[(-76.58+math.cos(i*.6283-1.571)*(.030 if i%2==0 else .014),39.262+math.sin(i*.6283-1.571)*(.030 if i%2==0 else .014)*.78) for i in range(10)];e.poli(ES,.0065,'#9a5a44','#7f9a52',.1);e.bloque(-76.588,39.264,.010,.005,.008,'#a5503c','#4b4642',.5);e.bloque(-76.572,39.262,.008,.005,.008,'#a5503c','#4b4642',.6);e.ciudad(-76.63,39.293,6,3,.0088,'colonial',.2,1.4,.1,4,.15,noche=True)
for i in range(6):e.mete(-76.50+.012*(i%3),39.20-.011*(i//3)+.004*(i%3),lambda c,v,x,y,t,k,g,i=i:(gente_(c,v,x,y,92,'#ff9c94',k,'galleon',t*.12+i),c.drawCircle(*[float(z) for z in pr(v,[(x,y)])[0]-[30,40]],13,pt('#fff0a8',k,blur=5)) if (t*.8+i*.37)%1<.1 and t<10 else 0),.2+i*.1)
esc(666.8,686.,e);mas_cam(675.6,2.,-76.578,39.262,.26,52,3)
# --- 1848: Sutter's Mill
e=Escena();AMR=[(-122.2,39.35),(-121.6,39.05),(-121.1,38.86),(-120.86,38.77),(-120.5,38.74),(-120.0,38.8)];
def rio(L,w):
    q=ruta(L,60);q=np.c_[q[:,0],YA(q[:,1])]
    def f(c,v,t,k):
        p=skia.Path();p.addPoly([skia.Point(float(a),float(b)) for a,b in q],False);c.save();c.concat(v.m)
        for co,z,al in(('#c4b485',1.25,.6),('#2a6d86',1.,1),('#3d92aa',.6,.6)):c.drawPath(p,pt(co,al*k,w=w*z))
        c.restore();r=np.random.default_rng(2).random((50,3));Q=v.xyn(ruta(L,60))
        for a,b,z in r:X=en_ruta(Q,(a+t*.012)%1);s=.5+.5*math.sin(t*5+z*40);x,y=float(X[0]),float(X[1]+(b-.5)*w*v.s*.6);c.drawCircle(x,y,2+5*s,pt('#ffd23f',s*k));c.drawLine(x-9*s,y,x+9*s,y,pt('#fff6c8',s*k,w=2));c.drawLine(x,y-9*s,x,y+9*s,pt('#fff6c8',s*k,w=2))
    return f
e.suelo(rio(AMR,.035))
def molino_agua(c,v,x,y,t,k,g):
    casa(c,v,x,y,.15,.085,.075,0,'#8a6845','#6a5238',k,g,'#2c2a26');X,Y_=map(float,pr(v,[(x+.10,y+.02)])[0]);R=.052*alt(v,x,y)*g
    c.drawCircle(X,Y_-R*.8,R,pt('#5a4128',k,w=R*.16))
    for i in range(8):a=t*1.4+i*.7854;c.drawLine(X,Y_-R*.8,X+math.cos(a)*R*1.12,Y_-R*.8+math.sin(a)*R*1.12,pt('#7a5a3a',k,w=R*.1))
e.mete(-120.93,38.82,molino_agua,.3);e.arboles(80,-121,38.7,1.3,.42,.055,.1,6,False,'#3c6a3a');e.mete(-120.76,38.79,lambda c,v,x,y,t,k,g:gente_(c,v,x,y,74,'#ffffff',k,'person',t,False,False),1.2);esc(772.4,795.,e);mas_cam(780.2,2.,-120.88,38.80,1.35,48,2)
# --- 1849: San Francisco
e=Escena();e.ciudad(-122.445,37.765,6,5,.0155,'cabana',.1,5.,.12,3,.12,noche=False);e.tiendas([(-122.33+.05*(i%6),37.62-.03*(i//6)) for i in range(0)],.02);e.trafico(20,.0155,1.5,.9,('#ffffff','#ffd9a8'),28);e.arboles(40,-122.0,37.8,.3,.2,.026,.2,7);[e.tiendas([(-122.18+.042*(i%5)+.01*(i//5),37.86-.032*(i//5))],.026,.4+i*.08) for i in range(15)];esc(801.4,818.4,e)
# --- 1861: Fort Sumter
e=Escena();PE=[(-79.875+.030*math.cos(q),32.748+.021*math.sin(q)) for q in(-1.571,-.314,.942,2.199,3.456)];e.poli(PE,.013,'#a5684c','#c9b48a',.1);e.poli([( -79.875+(a+79.875)*.68,32.748+(b-32.748)*.68) for a,b in PE],.0131,'#7f4f3a','#8d9a62',.2);e.ciudad(-79.945,32.785,5,4,.0125,'colonial',.1,1.,.1,5,.12);e.iglesia(-79.955,32.79,.014,.5);e.hogueras([(-79.885,32.75),(-79.868,32.744)],30,3.);[e.mete(-79.96+.02*(i%4),32.70+.006*(i%2),lambda c,v,x,y,t,k,g:gente_(c,v,x,y,54,'#ffb0a6',k,'cannon',t,False,False),.3) for i in range(6)];esc(856.6,863.6,e)
# --- 1863: Gettysburg
e=Escena();GB=(-77.2315,39.8325);
for q in((-77.29,39.852),(-77.262,39.80),(-77.236,39.79),(-77.19,39.80),(-77.17,39.835),(-77.20,39.86),(-77.245,39.865)):e.camino([GB,((GB[0]+q[0])/2+.002,(GB[1]+q[1])/2),q],.0016,ini=.2)
e.ciudad(GB[0],GB[1],5,3,.0026,'colonial',.1,1.2,.08,3,.12,evita=((-77.2315,39.8325,.0),));e.iglesia(-77.2345,39.8345,.0032,.6);e.casas([(-77.2375,39.8135,.2),(-77.252,39.8175,-.1),(-77.222,39.8215)],.0030,'#efe6d2','#7c3a2c',.5);e.arboles(12,-77.2345,39.8068,.0016,.0010,.0022,.3,2,False,'#3c6a35');e.arboles(70,-77.2655,39.813,.0035,.013,.0024,.3,4,False,'#3c6a35')
def valla(c,v,t,k):
    for L in(((-77.2505,39.803),(-77.2475,39.822)),((-77.2415,39.803),(-77.2405,39.815))):
        P=pr(v,[(lerp(L[0][0],L[1][0],i/26),Y(lerp(L[0][1],L[1][1],i/26))) for i in range(27)]);s=5*v.W/2560
        for a,b in zip(P,P[1:]):[c.drawLine(float(a[0]),float(a[1]-h),float(b[0]),float(b[1]-h),pt('#e2d2ac',k,w=2)) for h in(s,s*2.3)];c.drawLine(float(a[0]),float(a[1]),float(a[0]),float(a[1]-s*3),pt('#8a6b45',k,w=3))
e.suelo(valla);AZU,GRI='#7fb0ff','#ff9a90'
e.tropa(-77.2345,39.8125,3,13,.0022,.00155,AZU,'musket',56,None,(0,1),1.0,(3.,13.,.22),.35,0,2,True)
e.tropa(-77.2605,39.822,8,4,.0020,.0017,GRI,'musket',44,(-77.2475,39.8245),(1.6,5.),1.0,(4.,8.,.4),.4,0,3);e.tropa(-77.2265,39.8245,7,3,.0020,.0017,AZU,'musket',44,(-77.2370,39.8255),(1.2,4.4),1.0,(4.,8.,.3),.4,0,4,True)
e.tropa(-77.2600,39.8095,4,20,.0021,.00092,GRI,'musket',60,(-77.2375,39.8118),(9.6,16.),8.6,(11.2,16.2,.74),.25,0,5)
for i in range(6):e.mete(-77.2325+.0004*i,39.8075+.0021*i,lambda c,v,x,y,t,k,g,i=i:(gente_(c,v,x,y,58,'#dfe8f5',k,'cannon',t,True,False),explosion(c,*[float(z) for z in pr(v,[(x,y)])[0]-[46,34]],(t*.55+i*.31)%1*1.6,34,i) if t>1.5 else 0),.8+i*.1)
[e.mete(-77.2655,39.8085+.0026*i,lambda c,v,x,y,t,k,g,i=i:(gente_(c,v,x,y,58,'#ffc4bd',k,'cannon',t,False,False),explosion(c,*[float(z) for z in pr(v,[(x,y)])[0]+[46,-34]],(t*.5+i*.27)%1*1.6,34,i+9) if t>1.5 else 0),.8+i*.1) for i in range(5)]
esc(892.6,916.,e);mas_cam(901.6,2.,-77.2480,39.8108,.086,52,-3)
# --- 1865: teatro Ford
e=Escena();e.ciudad(-77.02,38.898,9,5,.0165,'colonial',.1,1.2,.0,9,.14,noche=True,evita=((-77.026,38.892,.045),(-76.95,38.892,.04)));e.bloque(-77.026,38.893,.046,.030,.030,'#b08a6e','#4b4642',.3,vent=(3,5,'#ffd76a'));e.trafico(10,.0165,.8,.7,kind='carro');esc(919.6,926.6,e)
# --- 1869 y 1890
e=Escena();e.tropa(-112.43,41.60,10,1,.035,.02,'#ffffff','person',44,None,(0,1),.3);e.tropa(-112.68,41.655,10,1,.030,.02,'#ffd9a8','person',44,None,(0,1),.5);e.tiendas([(-112.95+.06*i,41.72) for i in range(5)]+[(-112.35+.06*i,41.72) for i in range(4)],.045,.2);esc(998.,1005.,e)
e=Escena();r=np.random.default_rng(3);e.tipis([(-102.35+r.uniform(-1.5,1.5),42.95+r.uniform(-.55,.35)) for _ in range(34)],.19,.2,.05);[e.mueve(lambda t,i=i:(-102.6+.17*i-.01*t,42.78+.05*(i%3)),lambda c,v,x,y,t,k,g:gente_(c,v,x,y,40,'#e6c79a',k,'walk',t*.4,True),.8) for i in range(8)];esc(1059.4,1068.4,e)

# --- 1892: puerto de Nueva York
def liberty(c,v,x,y,t,k,g,u=.042):
    prisma(c,v,[(x+math.cos(q)*u*.62,y+math.sin(q)*u*.46) for q in np.arange(0,6.28,.571)],u*.22,'#a79a84','#9ab06e',k,g);prisma(c,v,[(x-u*.2,y-u*.15),(x+u*.2,y-u*.15),(x+u*.2,y+u*.15),(x-u*.2,y+u*.15)],u*.9,'#cdbfa4','#b8aa8e',k,g,False,u*.2);X,Y_=map(float,pr(v,[(x,y)])[0]);H_=alt(v,x,y)*g*u;b=Y_-H_*1.1
    pol(c,[(X-H_*.17,b),(X+H_*.17,b),(X+H_*.10,b-H_*.95),(X-H_*.10,b-H_*.95)],'#6fc1a4',k,1.);pol(c,[(X+H_*.02,b),(X+H_*.17,b),(X+H_*.10,b-H_*.95),(X+H_*.01,b-H_*.95)],'#4f9a82',k);c.drawCircle(X,b-H_*1.06,H_*.095,pt('#7fcfb2',k));[c.drawLine(X,b-H_*1.1,X+math.cos(-1.571+z*.4)*H_*.2,b-H_*1.1+math.sin(-1.571+z*.4)*H_*.2,pt('#7fcfb2',k,w=max(1.5,H_*.03))) for z in(-2,-1,0,1,2)];c.drawLine(X-H_*.06,b-H_*.85,X-H_*.16,b-H_*1.42,pt('#6fc1a4',k,w=max(2,H_*.07)));c.drawCircle(X-H_*.17,b-H_*1.5,H_*(.07+.015*math.sin(t*9)),pt('#ffcf4a',k));c.drawCircle(X-H_*.17,b-H_*1.5,H_*.2,pt('#ffcf4a',.35*k,blur=H_*.1))
e=Escena();e.ciudad(-73.985,40.735,5,8,.0145,'moderna',.1,1.6,.30,3,.06);e.ciudad(-73.94,40.67,6,3,.0145,'moderna',.4,1.4,.1,5,.14,h=.7);e.ciudad(-74.13,40.72,3,4,.0145,'moderna',.4,1.4,.1,6,.2,h=.6);e.mete(-74.045,40.665,liberty,.3)
for i in range(6):e.mueve(lambda t,i=i:(lerp(-73.86+.05*(i%2),-74.03+.008*i,cl((t-.6*i)/14)),lerp(40.50,40.625+.012*i,cl((t-.6*i)/14))),lambda c,v,x,y,t,k,g,i=i:gente_(c,v,x,y,92,'#ffffff',k,'cargo-ship',t*.12+i,True),.2)
e.bloque(-74.063,40.699,.026,.012,.013,'#b8684e','#5f7d6a',.8,vent=(2,4,'#f2ead8'));esc(1075.6,1093.8,e)
e=Escena();e.ciudad(-73.985,40.748,5,9,.0120,'moderna',.0,1.2,.30,3,.05,h=.8);e.ciudad(-73.99,40.735,4,6,.0135,'torres',1.6,5.,.30,8,.42,h=.72);e.ciudad(-73.925,40.68,5,4,.0125,'moderna',.3,1.4,.1,5,.12,h=.7);e.mete(-74.045,40.672,liberty,.1);e.trafico(20,.0125,1.4,1.,kind='carro');e.camino([(-74.0,40.708),(-73.985,40.70)],.006,'#8d7a66',2.,1.);esc(1103.6,1113.6,e)
# --- 1898: La Habana
e=Escena();e.ciudad(-82.39,23.085,8,4,.026,'latino',.1,1.2,-.05,4,.08);e.iglesia(-82.36,23.10,.028,.4,'#efe2c0');e.poli([(-82.33,23.165),(-82.285,23.165),(-82.285,23.143),(-82.33,23.143)],.020,'#b7a27c','#c9b893',.2);e.arboles(40,-82.4,22.98,.5,.05,.035,.2,3,True);e.trafico(14,.026,1.,.8,kind='carro');esc(1116.4,1126.,e)
# --- 1903: Kitty Hawk
e=Escena();r=np.random.default_rng(4)
for i in range(26):
    p,s0=(-75.72+r.uniform(-.09,.05),35.99+r.uniform(-.09,.08)),r.uniform(.018,.034)
    if agua_en(*p,.012):continue
    e.suelo(lambda c,v,t,k,p=p,s0=s0:[pol(c,pr(v,[(p[0]+math.cos(q)*s0*z,Y(p[1])-(1-z)*s0*.3+math.sin(q)*s0*.42*z) for q in np.arange(0,6.28,.3)]),co,.8*k) for z,co in((1.,'#c9ae78'),(.86,'#dcc492'),(.55,'#ead8aa'))])
e.bloque(-75.70,36.03,.040,.022,.017,'#a98b62','#8a7a5e',.3);e.bloque(-75.655,36.035,.030,.020,.014,'#a98b62','#8a7a5e',.5);e.camino([(-75.72,36.0),(-75.62,36.012)],.0045,'#6a4d30',.8,1.,curva=False);[e.mete(-75.700+.013*i,36.006,lambda c,v,x,y,t,k,g:gente_(c,v,x,y,46,'#ffffff',k,'person',t,False,False),1.+.1*i) for i in range(4)]
for i in range(7):e.mueve(lambda t,i=i:(-75.45-.02*t+.05*i,36.1+.03*math.sin(t*.5+i)),lambda c,v,x,y,t,k,g,i=i:gente_(c,v,x,y,30,'#ffffff',k,'seagull' if False else 'paper-plane',t,True,False),.2)
e.mueve(lambda t:(-75.70+.028*t,36.0+.002*t) if t<3.2 else None,lambda c,v,x,y,t,k,g:gente_(c,v,x,y,110,'#ffffff',k,'biplane',t,False,False),1.5) if False else None
esc(1141.,1157.4,e)
# --- 1913: Highland Park
def humos(e,L,ini=0.,r=20,col_='#55504c'):
    for i,(a,b,h) in enumerate(L):e.mete(a,b,lambda c,v,x,y,t,k,g,h=h,i=i:(prisma(c,v,[(x+math.cos(q)*.006,y+math.sin(q)*.005) for q in np.arange(0,6.28,.785)],h,'#a5604a','#3a3330',k,g),humo(c,*[float(z) for z in pr(v,[(x,y)])[0]-[0,h*alt(v,x,y)*g]],t+i,r,7,col_,.7*k)),ini+i*.15)
e=Escena();e.ciudad(-83.19,42.30,5,5,.0165,'suburbio',.2,1.6,.05,3,.10);e.ciudad(-82.98,42.42,5,4,.0165,'suburbio',.2,1.6,.05,4,.12);
for i in range(3):e.bloque(-83.10,42.425-.035*i,.17,.026,.030,'#b98f74','#77818c',.2+i*.25,vent=(3,14,'#dff0f7'))
humos(e,[(-83.17,42.437,.075),(-83.14,42.437,.075),(-83.06,42.437,.075),(-83.03,42.437,.075)],.8,24);e.trafico(16,.0165,1.2,1.2,('#23262b','#2c3038','#3a3f47'),dat=(-83.19,Y(42.30),5,5,.0165*4.2,.05))
for i in range(13):e.mueve(lambda t,i=i:(-83.02+.02*((t-9-i*.8)*1.),42.352-.0015*(t-9-i*.8)) if t>9+i*.8 else None,lambda c,v,x,y,t,k,g:coche(c,v,x,y,.0125,0,'#23262b',k),0)
e.camino([(-83.18,42.352),(-83.0,42.35),(-82.6,42.33)],.012,'#8a8378',.6,1.2);esc(1158.,1181.2,e);mas_cam(1172.4,2.2,-83.03,42.385,1.05,48,4)
# --- 1941: Pearl Harbor
e=Escena();e.ciudad(-157.875,21.325,5,2,.0125,'suburbio',.2,1.2,.1,3,.12);e.arboles(60,-158.0,21.42,.2,.09,.016,.1,4,True)
for i in range(5):e.mete(-157.962+.009*i,21.372-.0055*i,lambda c,v,x,y,t,k,g:prisma(c,v,[(x-.014,y),(x-.010,y-.0028),(x+.010,y-.0028),(x+.015,y),(x+.010,y+.0028),(x-.010,y+.0028)],.004,'#5d6a78','#93a0ad',k,g),.1)
[e.bloque(-157.94+.022*i,21.335,.016,.010,.009,'#a7b0ba','#77818c',.3) for i in range(3)];e.hogueras([(-157.96,21.37),(-157.945,21.362),(-157.93,21.353)],40,3.4);esc(1288.,1300.4,e)
# --- 1945: Trinity
e=Escena()
def torre(c,v,x,y,t,k,g):
    if t>7.6:return
    X,Y_=map(float,pr(v,[(x,y)])[0]);h=.16*alt(v,x,y)*g;w=h*.20
    for s_ in(-1,1):c.drawLine(X+s_*w,Y_,X+s_*w*.7,Y_-h,pt('#c9ced6',k,w=4))
    for i in range(6):a,b=Y_-h*i/6,Y_-h*(i+1)/6;c.drawLine(X-w,a,X+w*.9,b,pt('#9aa3ae',k,w=2.4));c.drawLine(X+w,a,X-w*.9,b,pt('#9aa3ae',k,w=2.4))
    c.drawRect(skia.Rect.MakeXYWH(X-w,Y_-h-w*1.1,2*w,w*1.1),pt('#aab4c0',k));c.drawCircle(X,Y_-h-w*.5,w*.42,pt('#3a4048',k));c.drawCircle(X,Y_-h-w*.5,w*(1.4+.4*math.sin(t*6)),pt('#ffd23f',.25*k,blur=12))
tw=Escena();tw.mete(-106.475,33.677,torre,.2);esc(1339.4,1347.4,tw,.05,'l');[e.bloque(-106.80+.22*i,33.50+.03*(i%2),.09,.055,.028,'#8a7a5e','#6d624e',.2) for i in range(4)];e.camino([(-107.1,33.4),(-106.8,33.52),(-106.475,33.677)],.018,'#cdb487',.2);e.mueve(lambda t:(lerp(-106.6,-107.05,cl(t/6.5)),lerp(33.61,33.42,cl(t/6.5))),lambda c,v,x,y,t,k,g:coche(c,v,x,y,.035,-.5,'#6d7a4e',k),.2);esc(1339.4,1352.3,e,.1)
# --- 1955: Montgomery
e=Escena();u=.036;e.ciudad(-86.33,32.385,10,6,u,'suburbio',.1,1.4,.0,5,.30,cae=.2);pas=u*4.2;CY=Y(32.385);CX=-86.33;e.trafico(12,u,1.,.8,dat=(CX,CY,10,6,pas,0),sem=5);e.iglesia(-86.29,32.36,u*1.1,.5)
def bus_x(t):return CX-pas*4.6+pas*4.7*eio((t-.6)/4.6) if t<9 else CX+pas*.1+pas*4.8*ei(cl((t-9)/7))
e.mueve(lambda t:(bus_x(t),inv(CY+pas*.02)),lambda c,v,x,y,t,k,g:(prisma(c,v,[(x-u*2.,y-u*.46),(x+u*2.,y-u*.46),(x+u*2.,y+u*.46),(x-u*2.,y+u*.46)],u*.95,'#f0c33c','#f6e7a8',k,1.,vent=(2,8,'#2c4a66')),prisma(c,v,[(x-u*2.02,y+u*.455),(x+u*2.02,y+u*.455),(x+u*2.02,y+u*.47),(x-u*2.02,y+u*.47)],u*.3,'#2f7d5b','#2f7d5b',k,1.,False)),0)
for i in range(90):
    fi=(i%6);y0=CY+pas*(-2+fi*.98)+u*(.18 if i%2 else -.18);x0=CX-pas*(5+(i//6)*.62)+pas*.2*(i%4);sg=1 if fi%2 else -1
    e.mueve(lambda t,x0=x0,y0=y0,sg=sg:(CX+sg*(x0-CX+(t-8.)*pas*.55),inv(y0)) if t>8 else None,lambda c,v,x,y,t,k,g,i=i,sg=sg:gente_(c,v,x,y,66,['#ffffff','#ffe1b0','#cfe3ff'][i%3],k*cl((t-8)/.8),'walk',t+i,sg<0),0)
esc(1401.6,1424.6,e);mas_cam(1411.,2.2,-86.33,32.395,1.1,50,3)
# --- 1963: Washington
e=Escena();e.suelo(lambda c,v,t,k:(pol(c,pr(v,[(-77.40,Y(38.945)),(-76.72,Y(38.945)),(-76.72,Y(38.835)),(-77.40,Y(38.835))]),'#6f9a4a',.9*k),pol(c,pr(v,[(-77.25,Y(38.903)),(-77.07,Y(38.903)),(-77.07,Y(38.877)),(-77.25,Y(38.877))]),'#4fa3c4',k,3,'#efe9da',.9)))
e.mete(-76.99,38.89,lambda c,v,x,y,t,k,g:(prisma(c,v,[(x-.020,y-.016),(x+.020,y-.016),(x+.020,y+.016),(x-.020,y+.016)],.21,'#f2efe6','#ffffff',k,g),),.1);e.bloque(-77.33,38.89,.13,.085,.065,'#f2efe6','#ffffff',.2,vent=(1,9,'#8d929b'));e.bloque(-76.76,38.89,.17,.09,.06,'#f2efe6','#dfe1e2',.3,vent=(2,8,'#8d929b'));e.mete(-76.76,38.886,lambda c,v,x,y,t,k,g:prisma(c,v,[(x+math.cos(q)*.034,y+math.sin(q)*.026) for q in np.arange(0,6.28,.45)],.075,'#f2efe6','#c9ccd0',k,g,False,.06),.4);e.ciudad(-77.05,39.03,8,2,.030,'moderna',.1,1.2,0,4,.1,h=.55);r=np.random.default_rng(8)
for i in range(260):
    x1,y1=-77.36+.62*r.random(),(38.915+.018*r.random()) if i%2 else (38.866-.02*r.random());e.mueve(lambda t,x1=x1,y1=y1,q=r.random():(lerp(x1-.5+q*.2,x1,eo((t-q)/3.)),y1),lambda c,v,x,y,t,k,g,i=i:gente_(c,v,x,y,38,['#ffffff','#ffe1b0','#cfe3ff','#e9b98a'][i%4],k,'person',t+i,False,t<4),0)
esc(1491.8,1499.2,e)
e=Escena();e.ciudad(-96.8,32.79,9,5,.040,'moderna',.1,1.,.1,5,.1,h=1.1);esc(1498.6,1503.4,e)
# --- 1969: Cabo Cañaveral
e=Escena();e.bloque(-80.74,28.62,.085,.06,.105,'#e6eaee','#aab4c0',.1,vent=(1,1,'#2f6bff'));e.camino([(-80.72,28.60),(-80.66,28.60),(-80.61,28.60)],.026,'#a8a294',.1,.8,curva=False);e.bloque(-80.60,28.597,.06,.045,.012,'#8f9aa8','#b8c0c8',.1);e.bloque(-80.632,28.60,.013,.011,.135,'#c0504a','#c0504a',.2,vent=(7,1,'#3a2020'));e.arboles(40,-80.85,28.5,.25,.12,.030,.1,5,True);esc(1543.6,1547.4,e,.2)
# --- 1984: garajes
e=Escena();e.ciudad(-122.06,37.385,12,5,.020,'suburbio',.1,1.4,.12,6,.08,noche=True,mar=.012);r=np.random.default_rng(5);X0,Y0,nx,ny,pas2,an_=e.dat;gl=Escena()
for i in range(12):
    p=(-122.06+r.uniform(-.40,.40),37.385+r.uniform(-.10,.10))
    if agua_en(*p,.02):continue
    gl.mete(*p,lambda c,v,x,y,t,k,g,i=i:(c.drawCircle(*map(float,pr(v,[(x,y)])[0]),150*g*(1+.08*math.sin(t*4+i)),pt('#7fe0ff',.30*k,blur=30)),casa(c,v,x,y,.040,.030,.024,.12,'#e6f6ff','#3b5a78',k,g,'#7fe0ff'),imagen(c,icono('tv','#7fe0ff'),float(pr(v,[(x,y)])[0][0]),float(pr(v,[(x,y)])[0][1]-.06*alt(v,x,y)),62*g,k,sombra=4)),1.6+i*.3)
e.trafico(14,.020,.8,.9);esc(1593.,1602.,e);esc(1593.,1602.,gl,.5,'l')
# --- 2007: San Francisco
def puente(c,v,t,k):
    A,B=np.array(pr(v,[(-122.479,Y(37.806))])[0]),np.array(pr(v,[(-122.478,Y(37.835))])[0]);H_=alt(v,-122.478,Y(37.82))*.05
    P=[A+(B-A)*f for f in(-.35,.22,.78,1.35)];c.drawLine(*map(float,(*P[0],*P[3])),pt('#a5362c',k,w=12));
    for q in P[1:3]:c.drawLine(float(q[0]),float(q[1]+8),float(q[0]),float(q[1]-H_),pt('#d2452f',k,w=11))
    for a,b in((P[0],P[1]),(P[1],P[2]),(P[2],P[3])):
        for i in range(12):
            f,g=i/12,(i+1)/12;h=lambda z,a=a,b=b:np.array([lerp(a[0],b[0],z),lerp(a[1],b[1],z)-H_*(1-4*z*(1-z)*.85 if (a is P[1]) else (z if a is P[0] else 1-z))]);c.drawLine(*map(float,(*h(f),*h(g))),pt('#d2452f',k,w=3.4))
e=Escena();e.ciudad(-122.43,37.752,8,6,.0165,'suburbio',.1,1.3,.1,3,.08,mar=.004);e.ciudad(-122.402,37.788,4,3,.0135,'torres',.4,1.4,.1,7,.12,h=1.,mar=.002);e.ciudad(-122.25,37.82,6,4,.0165,'moderna',.4,1.4,.1,5,.12,mar=.004);e.trafico(22,.0165,.8,1.,dat=(-122.43,Y(37.752),8,6,.0165*4.2,.1));e.mete(-122.478,37.806,lambda c,v,x,y,t,k,g:puente(c,v,t,k*g),.6);esc(1656.4,1664.6,e)
# --- planos medios que se quedaban quietos

e=Escena();r=np.random.default_rng(9)  # 1838: tierras cheroquis (693-716)
for i in range(26):e.casas([(-84.85+r.uniform(-1.2,1.2),34.5+r.uniform(-.55,.65))],.17,'#8a6845','#a08a58',.6+i*.12)
e.arboles(60,-84.9,34.4,2.6,1.2,.16,.4,5);[e.mueve(lambda t,i=i:(-85.6+.12*i+.10*math.sin(t*.4+i),34.0+.05*(i%3)),lambda c,v,x,y,t,k,g:gente_(c,v,x,y,40,'#ffe2b8',k,'walk',t*.6),1.+i*.1) for i in range(12)];e.tropa(-83.0,33.2,8,3,.17,.17,'#8db4ff','musket',46,(-84.0,33.75),(15.5,19.5),15.,None,0,0,3,True);esc(692.4,714.8,e)
cap.EV.append(dict(z='l',a=1e9,b=1e9+1,f=lambda *a:None))

# --- tramos medios con poco movimiento
for e_ in EV:
    if e_['z']=='l' and 890.5<e_['a']<897 and e_['b']>901.8 and e_['b']-e_['a']>4.5:e_['b']=901.8
cap.T=1434.6
for i,x in enumerate(sorted(HOY,key=lambda x:-x['G'].c[0])):tin(x['G'],ORO,1.1,1.6+i*.13,.6,None,1,1.2)
# 1877: votantes que se apagan
VT=nube_p(SURG,240,41);VQ=np.random.default_rng(6).random(240)
def votos(c,v,t,u):
    k=env(t,0,23.,.6,.6)
    for p,z in zip(VT,VQ):
        x,y=v.xy(*p);on=1-cl((t-7.-z*11)/.5)
        c.drawCircle(x,y,16*on+6,pt('#ffe08a',.28*k*on));c.drawCircle(x,y,7,pt(mez('#6b5560','#fff1c0',on),k*(.35+.65*on)))
ev('l',1021.6,23.,votos)
# 1962: destructores y sonar alrededor del submarino
SB=(-65.75,27.05)
def barcos62(c,v,t,u):
    k=env(t,0,22.,1.,.8)
    for i in range(5):
        a=i*1.2566+t*.10;p=(SB[0]+math.cos(a)*(2.2+.2*math.sin(t*.3+i)),SB[1]+math.sin(a)*1.35);x,y=v.xy(*p)
        for z in range(3):
            q=((t*.5+z/3+i*.2)%1);c.drawOval(skia.Rect.MakeXYWH(x-130*q,y-46*q,260*q,92*q),pt('#9fd3ff',.5*k*(1-q),w=3))
        imagen(c,icono('iron-hulled-warship','#dfe8f5'),x,y-30,120,k,math.sin(t*1.5+i)*2,flip=math.sin(a)>0,sombra=5)
        q=(t*.42+i*.37)%1
        if q<.5:lerp_=q/.5;xb,yb=v.xy(lerp(p[0],SB[0],.35+.25*lerp_),lerp(p[1],SB[1],.35+.25*lerp_));c.drawCircle(xb,yb,9,pt('#ffd9a0',k))
        else:xb,yb=v.xy(lerp(p[0],SB[0],.6),lerp(p[1],SB[1],.6));explosion(c,xb,yb,(q-.5)*2.4,52,i)
ev('l',1464.5,22.,barcos62);mas_cam(1474.,3.,-65.75,27.0,6.2,42,-4)
for i in range(5):sfx('boom',1476+i*1.7,.25)
cap.T=1758.2349
