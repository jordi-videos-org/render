# director de los mundos: esferas que giran, países que caen encima. Motor de «Doubled in Size» (g, arte, v)
from arte import *
import arte,bisect
T_=json.load(open('tl.json')); PZ=json.load(open(os.environ.get('CAP','cap')+'/pz.json')); EZ=json.load(open('ezo.json')); CAP=os.environ.get('CAP','cap')
RK=dict(moon=1737.4,pluto=1188.3,mercury=2439.7,titan=2574.7,mars=3389.5,venus=6051.8,earth=6371.0072,jupiter=69911.); AM={k:4*math.pi*r*r/1e6 for k,r in RK.items()}
NM=dict(moon='THE MOON',pluto='PLUTO',mercury='MERCURY',titan='TITAN',mars='MARS',venus='VENUS',earth='EARTH',jupiter='JUPITER')
ATM=dict(earth=((255,176,84),1.05),moon=((205,176,150),.45),pluto=((240,196,160),.70),mercury=((196,190,205),.60),titan=((60,165,255),1.15),mars=((84,140,255),.95),venus=((96,196,255),1.2),jupiter=((140,190,240),1.))
NOM=dict(RU='RUSSIA',CA='CANADA',US='USA',CN='CHINA',BR='BRAZIL',AU='AUSTRALIA',IN='INDIA',AR='ARGENTINA',FR='FRANCE',ID='INDONESIA',MX='MEXICO',GB='UNITED KINGDOM',VA='VATICAN',EA='EARTH',ES='SPAIN')
MAPE=dict(shock='alucina',angry='enfado',tired='cansa',proud='listo',smug='listo',happy='feliz',worry='miedo',deadpan='meh',sad='triste',love='feliz',think='duda',panic='miedo',frozen='dientes',flat='meh',cry='triste',dizzy='alucina',sweat='dientes',neutral='feliz')
EX['cansa']=(.55,.06,.22,-.2,0); _to=arte.tono
def tono(c): return np.array((190,120,50.)) if c=='EA' else np.array((150,150,160.)) if c=='LU' else _to({'US2':'US'}.get(c,c))
arte.tono=tono
for k_ in('EA','LU','US2','GL'): G.setdefault(k_,dict(c=(0.,0.),r=10.,L=[],b=None))
L.globo.argtypes=[C.c_void_p,dp,cf,cf,cf,fp]+[C.c_int]*7+[up,up]; L.pieza.argtypes=[dp,cf,cf,cf,cf,fp]+[C.c_int]*6+[up,C.c_int,C.c_int,cf,cf,cf,fp,cf,C.c_int,cf,cf,C.c_int,cf,cf,fp,C.c_int,up]
class Mun(C.Structure): _fields_=[('b',C.c_void_p*4),('f',C.c_void_p*4),('w',C.c_int*4),('h',C.c_int*4),('nl',C.c_int),('id',C.c_void_p),('on',C.c_void_p),('dim',C.c_void_p),('glow',C.c_void_p),('atm',cf*3),('katm',cf),('gan',cf)]
def pira(f,red=0):
    a=cv2.imread(f); a=cv2.resize(a,(a.shape[1]>>red,a.shape[0]>>red),interpolation=cv2.INTER_AREA) if red else a; r=[a]
    for i in range(3): r.append(cv2.resize(r[-1],(r[-1].shape[1]//2,r[-1].shape[0]//2),interpolation=cv2.INTER_AREA))
    return r
def _mun(w,p,red):
    m=Mun(); B=pira(f'{CAP}/{w}.jpg',red); F=pira(f'{CAP}/{p}.jpg',red) if p else B; I=cv2.imread(f'{CAP}/{p}_id.png',0) if p else None; I=I[::1<<red,::1<<red].copy() if p and red else I; m.on_,m.dim_,m.glow_=[np.zeros(256,np.float32) for _ in range(3)]; m.k_=(B,F,I); m.ks=json.load(open(f'{CAP}/{p}.json')) if p else []
    for i in range(4): m.b[i]=B[i].ctypes.data; m.f[i]=F[i].ctypes.data; m.w[i]=B[i].shape[1]; m.h[i]=B[i].shape[0]
    m.nl=4; m.id=I.ctypes.data if p else None; m.on=m.on_.ctypes.data; m.dim=m.dim_.ctypes.data; m.glow=m.glow_.ctypes.data; m.atm[:]=ATM[w][0]; m.katm=ATM[w][1]; m.gan=dict(moon=.84,pluto=.94,mercury=.98).get(w,1.06); return m
@functools.lru_cache(2)
def mun(w,p): return _mun(w,p,0)
@functools.lru_cache(9)
def mini(w): return _mun(w,None,2)
MK=np.zeros((H,W),np.uint8)
def rpx_(cam): return FOCO/math.sqrt((1+cam.al)**2-1)
def al_de(R): return math.sqrt(1+(FOCO/(R*Z))**2)-1
def globo(F,cam,m,sol,mk=True):
    r=rpx_(cam)*1.13; a=[int(cl(v,0,q)) for v,q in((cam.ox-r,W),(cam.oy-r,H),(cam.ox+r,W),(cam.oy+r,H))]; 
    if mk: MK[:]=0
    if a[0]<a[2] and a[1]<a[3]: L.globo(C.addressof(m),f8(cam.arr),FOCO,cam.ox,cam.oy,f4(sol),SS,W,H,*a,u8(F),u8(MK) if mk else None)
@functools.lru_cache(90)
def spr(k): return cv2.imread(f'{CAP}/pz/{k}.png',-1)
def pone(F,cam,sol,k,B,R,h,alfa=1.,luz=(0,0,0),dim=0.,ae=0,pared=0,tierra=False,tapa=1,som=0.):
    """pieza real k sobre la esfera (radio del mundo R km) a altura h"""
    z=PZ[k]; im=spr(k); e,bx,by=z['e'],z['b'][0],z['b'][3]; R0=1+h+.0015; Rk=R*(1+max(0,h)) if h>.02 else R; rm=z['rm']
    if tierra: q=EZ[k]; e,bx,by=e*q['e'],(bx+q['o'][0])/q['e'],(by+q['o'][1])/q['e']; rm=(rm+math.hypot(*q['o']))/q['e']
    cm=min(3.13,(rm+12/e)/Rk) if ae else 2*math.asin(min(.9999,(rm+12/e)/(2*Rk)))
    if h>cam.al*.72: alfa*=1-cl((h/cam.al-.72)/.13)
    if alfa<=.01: return
    c=B[:,2]; Rs=FOCO*R0/math.sqrt(max(.05,(1+cam.al)**2-R0**2))
    if cm>.95: bb=(cam.ox-Rs-4,cam.oy-Rs-4,cam.ox+Rs+4,cam.oy+Rs+4)
    else:
        a=np.linspace(0,2*np.pi,20); X=np.concatenate([[c],math.cos(cm)*c+math.sin(cm)*(np.cos(a)[:,None]*B[:,0]+np.sin(a)[:,None]*B[:,1])])*R0; q=X-cam.P; zz=np.maximum(q@cam.f,.12); x,y=(q@cam.r)/zz*FOCO+cam.ox,-(q@cam.u)/zz*FOCO+cam.oy; m_=8+.10*max(np.ptp(x),np.ptp(y)); bb=(x.min()-m_,y.min()-m_,x.max()+m_,y.max()+m_)
    a=[int(cl(v,0,q)) for v,q in zip(bb,(W,H,W,H))]
    if a[0]>=a[2] or a[1]>=a[3]: return
    Bc=np.ascontiguousarray(B,np.float32); lz=np.array(luz,np.float32); to=np.array(tono(k),np.float32)
    J=lambda R0_,al_,mo,osc,lu: L.pieza(f8(cam.arr),FOCO,cam.ox,cam.oy,R0_,f4(sol),W,H,*a,u8(im),im.shape[1],im.shape[0],e,bx,by,f4(Bc),Rk,ae,cm,al_,mo,osc,dim,f4(lu),tapa,u8(F))
    if som>0: J(1.0012,som,2,1.,lz)
    for j in range(pared,0,-1): J(R0-j*.0042*(1+h),alfa,1,.62+.38*(1-j/pared),to)
    J(R0,alfa,0,1.,lz); return bb
class Fals:
    pass
def carap(cx,cam,N,h,rpx,c,ex,mir,bo,bl,alfa=1.,apl=1.,ce=(0,0),rc_=None):
    """cara derecha en pantalla sobre el punto N de la esfera"""
    X=N*(1+h); d=cam.P-X; nv=float(d@N/np.linalg.norm(d))
    if nv<.30: return
    up_=cam.u-(cam.u@N)*N; up_/=np.linalg.norm(up_); de=np.cross(up_,N); p,_=cam.pr(np.stack([X,X+.01*de,X+.01*up_]))
    if not(-250<p[0][0]<W+250 and -250<p[0][1]<H+250): return
    A=alfa*cl((nv-.30)/.16); cx.save(); m=rpx*2.1; cx.rectangle(p[0][0]-m,p[0][1]-m,2*m,2*m); cx.clip(); Q=Fals(); g=G[c]; Y=v3(*(POS.get(c) or g['c'])); Q.P=Y*50; e,n=p[1]-p[0],p[2]-p[0]; k=100/max(np.linalg.norm(e),np.linalg.norm(n),1e-6); Q.pr=lambda _:(np.stack([p[0],p[0]+e*k*.01,p[0]+n*k*.01]),None)
    cara(cx,Q,c,ex,mir,bo[0],bo[1],bl,dict(rpx=max(rpx,8.1*Z)),A,apl,1.,0.,ce); cx.restore(); return p[0]
# ---------- cosas del motor original (estrellas, nebulosa, rayos, brillo, polvo, chispas, confeti)
rng=np.random.RandomState(7); ST=rng.normal(size=(3200,3)); ST/=np.linalg.norm(ST,axis=1)[:,None]; SM=rng.random(3200)**3.2
_v=open('v.py').read(); _s=lambda a,b:exec(_v[_v.index(a):_v.index(b)],globals()); _s('yy,xx=np.mgrid','NIEB=['); _s('def brillo_(F):','# ---------- subtítulos')
for n_,m_ in(('def chispas(','def polvo('),('def polvo(','def confeti('),('def confeti(','CI=[')): _s(n_,m_)
def onda3(cx,cam,X,u,mx,col=(1,1,1)):
    e=np.cross([0,0,1],X); e/=np.linalg.norm(e); n=np.cross(X,e); a=np.linspace(0,2*np.pi,140)
    for i in range(3):
        q=u-i*.12
        if not 0<q<1: continue
        r=rad(mx)*eo(q); P=np.cos(r)*X+np.sin(r)*(np.cos(a)[:,None]*e+np.sin(a)[:,None]*n); s,_=cam.pr(P*1.003); v=(P@cam.P)>1.004; j=np.flatnonzero(np.diff(np.concatenate([[0],v.astype(int),[0]])))
        for z,w in zip(j[::2],j[1::2]):
            if w-z>3: linea(cx,s[z:w],(15*(1-q)+2)*Z,(*col,(1-q)*(.9-.25*i)))
def mira(c,t): h=sum(map(ord,c)); q=t*.8+h*.37; s=math.floor(q); r=lambda n,k:math.sin(n*12.9898+k*78.233+h)*43758.5453%1*2-1; f=eo((q-s)/.12); return .6*(r(s-1,1)*(1-f)+r(s,1)*f),.32*(r(s-1,2)*(1-f)+r(s,2)*f)
def parp(c,t): p=(t+sum(map(ord,c))*.37)%3.3; return math.sin(cl(p/.16)*math.pi) if p<.16 else 0
def back(u): u=cl(u); c=1.7; return 1+(c+1)*(u-1)**3+c*(u-1)**2
def boca(l,t):
    u=t-l['t']
    if not 0<=u<l['d']: return 0.,.5
    e=l['en']; i=u*30; a=int(i); f=lambda j:e[min(max(j,0),len(e)-1)]; b=f(a)*(1-i+a)+f(a+1)*(i-a); return cl(b*1.1-.08),.30+.65*(.5+.5*math.sin(u*9.3))
def bola_cara(cx,c,x,y,R,t,ex,bo=(0.,.5),alfa=1.,mir=None):
    if c=='EA': S=bola_ea(256)
    else: S=bola(c,256)
    cx.save(); cx.arc(x+5*Z,y+R*.22,R*1.03,0,7); cx.set_source_rgba(0,0,.05,.35*alfa); cx.fill(); cx.arc(x,y,R+4.5*Z,0,7); cx.set_source_rgba(1,1,1,alfa); cx.fill(); cx.translate(x-R,y-R); cx.scale(2*R/256,2*R/256); cx.set_source_surface(S); cx.get_source().set_filter(ca.FILTER_BEST); cx.paint_with_alpha(alfa); cx.restore(); cx.arc(x,y,R,0,7); cx.set_source_rgba(.07,.05,.10,alfa); cx.set_line_width(4.5*Z); cx.stroke()
    X=v3(*(POS.get(c) or G[c]['c'])); e=np.array([-X[1],X[0],0]); e/=np.linalg.norm(e); n=np.cross(X,e); Q=Fals(); Q.P=X*50; Q.pr=lambda Y:(np.stack([x+(np.asarray(Y)@e)*1000,y-(np.asarray(Y)@n)*1000],-1),None); cx.save(); cx.rectangle(x-1.6*R,y-1.6*R,3.2*R,3.2*R); cx.clip(); cara(cx,Q,c,ex,mir or mira(c,t),bo[0],bo[1],parp(c,t),dict(rpx=R*.62),alfa,1+.03*math.sin(t*2.3)+.08*bo[0],1.,.06,(bo[0]*.6,bo[0]*.6)); cx.restore()
@functools.lru_cache(4)
def bola_ea(d): S=ca.ImageSurface(ca.FORMAT_ARGB32,d,d); cx=ca.Context(S); a=esfe('earth',d//2); im=ca.ImageSurface.create_for_data(bytearray(cv2.resize(a,(d,d)).tobytes()),ca.FORMAT_ARGB32,d,d); cx.set_source_surface(im); cx.paint(); S.flush(); return S
@functools.lru_cache(20)
def esfe(w,R,lo=20,la=12):
    """globo pequeño recortado, BGRA premultiplicado, radio R px reales"""
    F=np.zeros((H,W,3),np.uint8); cam=Cam(lo,la,al_de(R/Z)); globo(F,cam,mini(w),v3(lo-38,la*.4+16).astype(np.float32),False); x,y=W//2,H//2; r=int(R*1.02)+2; a=F[y-r:y+r,x-r:x+r].copy(); g=np.hypot(*np.mgrid[-r+.5:r+.5,-r+.5:r+.5]); A=np.clip(R-g,0,1)[...,None]; return np.dstack([(a*A).astype(np.uint8),(A*255).astype(np.uint8)])
@functools.lru_cache(400)
def bolita(c):
    """bola de espera con ojos simples 96px"""
    d=int(74*Z); S=ca.ImageSurface(ca.FORMAT_ARGB32,d,d); cx=ca.Context(S); r=d/2; cx.arc(r,r,r-1,0,7); cx.set_source_rgb(1,1,1); cx.fill(); cx.save(); q=r-2.6*Z; cx.translate(r-q,r-q); cx.scale(2*q/144,2*q/144); cx.set_source_surface(bola(c,144)); cx.get_source().set_filter(ca.FILTER_BEST); cx.paint(); cx.restore(); cx.arc(r,r,q,0,7); cx.set_source_rgb(.07,.05,.1); cx.set_line_width(2*Z); cx.stroke()
    for s in(-1,1): cx.save(); cx.translate(r+s*r*.33,r*.9); cx.scale(1,1.22); cx.arc(0,0,r*.25,0,7); cx.restore(); cx.set_source_rgb(1,1,1); cx.fill_preserve(); cx.set_source_rgb(.08,.05,.08); cx.set_line_width(2.2*Z); cx.stroke(); cx.arc(r+s*r*.30,r*.92,r*.12,0,7); cx.set_source_rgb(.05,.03,.05); cx.fill()
    S.flush(); return np.frombuffer(S.get_data(),np.uint8).reshape(d,S.get_stride()//4,4).copy()
# ================= PLAN =================
PK={n:pickle.load(open(f'enc/{n}.pkl','rb')) for n in('moon_big','moon_small','pluto_big','mercury_big','titan_','mars0','mars1','venus_','par')}
for n in PK: PK[n]={k:np.array(b,np.float64) for k,b in PK[n].items()}
NO195=('US2','GL')
def gira(B,eje,g): eje=np.asarray(eje,float); eje/=np.linalg.norm(eje); K_=np.array([[0,-eje[2],eje[1]],[eje[2],0,-eje[0]],[-eje[1],eje[0],0]]); a=rad(g); return (np.eye(3)+math.sin(a)*K_+(1-math.cos(a))*K_@K_)@B
def hacia(B,q,g): # mueve la pieza a g grados del punto q, por el arco
    c=B[:,2]; d=deg(math.acos(cl(float(c@q),-1,1))); return gira(B,np.cross(c,q),d-g)
class P_:
    def __init__(s,k,B,t1,seg,t0=None,pack=False,cae=.42,ae=0,h=0.,hv=.5): s.k,s.B,s.t1,s.seg,s.pack,s.cae,s.ae,s.hf,s.hv=k,B,t1,seg,pack,cae,ae,h,hv; s.t0=t1-cae if t0 is None else t0; s.t2=1e9; s.mov=None; s.id=0; r=np.random.RandomState(sum(map(ord,k))*7); s.gi=(r.rand()-.5)*2; s.az=r.rand()*360; s.c=B[:,2]; s.a=PZ[k]['a']; s.solo=0
def caraN(p,B,R,h=0.):
    z=PZ[p.k]; x,y=z['cara']; Rk=R*(1+max(0,h))
    if getattr(p,'tierra',0): x,y=(x+EZ[p.k]['o'][0])/EZ[p.k]['e'],(y+EZ[p.k]['o'][1])/EZ[p.k]['e']
    rr_=math.hypot(x,y); c_=rr_/Rk if p.ae else 2*math.asin(min(.999,rr_/(2*Rk))); return B[:,2]*math.cos(c_)+(B[:,0]*x+B[:,1]*y)/max(rr_,1e-6)*math.sin(c_)
def mira_a(p,B,w): N=caraN(p,B,RK[w])*.62+B[:,2]*.38; return ll(N/np.linalg.norm(N))
SC={}; EV=[]
CASOS=dict(moon_big='moon_big',moon_small='moon_small',pluto_big='pluto_big',mercury_big='mercury_big',titan='titan_',mars0='mars0',mars1='mars1',venus='venus_')
def ll(X): return lonlat(np.asarray(X))
def al_pais(k,w,px=620): R=px*RK[w]/PZ[k]['L']; return cl(al_de(cl(R,330,1000)),1.05,3.1)
def plan(s):
    w0={'final':'venus'}.get(s['set'],s['set']); A=Esc(); A.s=s; A.seg=[(s['t0']-1,w0,None)]; A.P=[]; A.K=[]; A.fx=[]; Ls=s['L']; A.f={}; A.w=w0
    K=lambda t,lo=None,la=None,al=None,v=9.,om=4.6,ox=0: A.K.append(dict(t=t,lo=lo,la=la,al=al,v=v,om=om,ox=ox))
    def foco(t,p,px=620,dal=0,v=3.,om=5.): lo,la=mira_a(p,p.B,seg_w(A,t)); K(t,lo,cl(la,-70,70),al_pais(p.k,seg_w(A,t),px)+dal,v,om)
    def suelta(k,B,t1,**q): p=P_(k,np.array(B,float),t1,len(A.seg)-1,**q); A.P.append(p); return p
    def deja(k,t,quien=None): # sale volando
        for p in A.P:
            if p.k==k and p.t2>1e8 and p.t1<t+.01: p.t2=t
    def segm(t,w,p): A.seg.append((t,w,p))
    def mete(pk,ks,a,b,may=True,g=1.): # reparte la caída en [a,b] cuando su sitio mira a la cámara: se resuelve tras la cámara
        A.pend.append((pk,ks,a,b,may,g,len(A.seg)-1))
    A.pend=[]; ya={}
    K(s['t0'],-20,12,3.05,10.)
    if s['id']!='h1': K(s['t0']+.02,None,10,3.0,14.)
    for i,l in enumerate(Ls):
        t,d,po=l['t'],l['d'],l.get('po') or 0; e=t+d; f=l['fx']; k,_,a=f.partition(':'); c=l['c']; w=seg_w(A,t); nx=Ls[i+1]['t'] if i+1<len(Ls) else s['t1']; l['e1']=nx
        en=next((p for p in A.P[::-1] if p.k==c and p.t0<t+.1 and p.t2>t+.3),None) if c not in('N','EA') else None
        if k=='luna0': B=marco(10,6); p=suelta('RU',B,1.02,t0=-9,ae=1,cae=.9); p.hv=.62; A.f['luna']=(0,1.02); K(0,8,4,2.55,6.); K(1.02,None,6,2.75,12.)
        elif k=='vuelta': K(t-.1,None,8,3.0,-105.,3.4); K(e+po-.1,6,6,2.5,4.,5.)
        elif k=='salen':
            segm(t-.05,'earth','earth_f'); A.sal=t+.7; K(t-.04,20,18,2.7,-46.,3.); A.corte=t-.05
            A.ext=[]
            for j,q in enumerate(json.load(open(f'{CAP}/earth_f.json'))):
                if q not in EZ or q not in PZ: A.ext.append((j+1,t+1.6)); continue
                p=P_(q,marco(*EZ[q]['c']),-9,1,pack=True); p.tierra=1; r=np.random.RandomState(j*3+1).rand(); p.t2=t+.9+r*2.9; A.P.append(p)
        elif k=='tierra': K(t-.1,20,8,2.35,8.)
        elif k=='reglas': K(t-.1,None,12,3.3,26.)
        elif k=='astros': K(t-.2,None,8,9.,10.,3.)
        elif k=='mundo': K(t,None,10,3.0,24.)
        elif k=='area': K(t,None,8,3.05,20.)
        elif k=='cae':
            pk={'mercury':'mercury_big','mars':'mars0','venus':'venus_'}.get(w)
            if pk: segm(t-.25,w,pk); p=suelta(a,PK[pk][a],e+.14,t0=(t-.12 if c==a else t+d*.42),pack=True)
            elif w=='moon': p=suelta(a,marco(150,4),e+.2,t0=t-.12,ae=1)
            else: p=suelta(a,marco(40,6),1e8,t0=t-.1); p.hv=.80
            foco(t-.15,p,760,.5,4.) if w!='pluto' else K(t-.15,40,8,4.9,5.)
            if w=='moon': K(e+.5,None,8,2.95,34.)
            if w=='pluto': K(e+.4,None,8,4.7,7.)
            if w=='venus': K(e+.6,None,10,2.2,9.)
        elif k=='fuera': deja(a,t+.25); b=np.array(PK['par']['CA']); lo_,la_=ll(b[:,2]); ca_=suelta('CA',b,Ls[i+1]['t']+.05,t0=t+.55,hv=.6); foco(t+.3,ca_,980,.2)
        elif k=='solo': K(t+.35,None,None,2.6,9.)
        elif k=='choca': b=PK['par']['BR']; q=PK['par']['CA'][:,2]; B0=hacia(b,q,52); br=suelta('BR',B0,t+.62,t0=t-.15,hv=.5); br.B1=b; lo_,la_=ll(B0[:,2]+.55*q); K(t-.1,lo_,cl(la_,-50,50),2.0,3.,5.)
        elif k=='nosolapa': br.mov=(t+.95,t+2.7); lo_,la_=ll(b[:,2]); K(t+.95,lo_-34,10,2.7,10.,2.2)
        elif k=='combo2':
            deja('CA',t+.15); deja('BR',t+.3); segm(t+.05,w,'moon_big'); 
            for q,tt in(('BR',t+1.45),('AU',t+2.55)): p=suelta(q,PK['moon_big'][q],tt,pack=True,t0=tt-.75); foco(tt-.85,p,700,.3)
            ya['moon_big']={'BR','AU'}
        elif k=='pon': pk=A.seg[-1][2]; p=suelta(a,PK[pk][a],e-.10 if c==a else e+.1,t0=t-.18 if c==a else t+.1,pack=True); foco(t-.3,p,620,.35)
        elif k=='pon6':
            pk='mars0'; 
            for j,q in enumerate(('IN','CA','CN','US','BR','AU')): p=suelta(q,PK[pk][q],e+.05+.36*j,t0=t-.15 if j==0 else None,pack=True,cae=.5); foco(t-.25 if j==0 else e-.32+.36*j,p,520,.7,3.,6.5)
        elif k=='llena':
            pk=CASOS[a]; 
            if A.seg[-1][2]!=pk: [deja(q.k,t+.1) for q in A.P if q.t2>1e8]; segm(t+.12,w,pk)
            z={p.k for p in A.P if p.pack and p.seg==len(A.seg)-1}; ks=[q for q in PK[pk] if q not in z and not(pk=='venus_' and q=='VA')]; f0,f1=t+.25,e+po-.55; mete(pk,ks,f0,f1,pk!='moon_small'); A.cum=ll(sum(b_[:,2]*PZ[q_]['a']**.5 for q_,b_ in PK[pk].items())); K(t-.05,A.cum[0]-26,cl(A.cum[1],-50,50),2.75,52/(f1-f0),3.) if pk=='venus_' else K(t-.05,None,9 if pk!='pluto_big' else 5,3.18,-(430 if pk!='venus_' else 520)/(f1-f0+.2),3.); K(f1+.25,None,None if pk=='venus_' else 8,3.0 if pk!='venus_' else 2.8,-13. if pk!='venus_' else -4.,3.); A.f.setdefault('llena',[]).append((f0,f1,len(A.seg)-1))
        elif k=='vacia': A.f['vacia']=t; [setattr(q,'t2',t+.35+.75*np.random.RandomState(sum(map(ord,q.k))).rand()) for q in A.P if q.t2>1e8]; A.vac=(len(A.seg)-1,t); K(t,None,12,3.1,40.); 
        elif k=='alaska': B=marco(0,0); p=suelta('US2',B,1e8,t0=t-.6); p.hv=.34; p.fijo=1; K(t-.3,None,6,2.5,-8.)
        elif k=='cuenta' and a=='195': K(t-.1,None,None,2.9,-10.); va=suelta('VA',PK['venus_']['VA'],t+d*.24,t0=t-.35,pack=True); va.grande=1; lo_,la_=ll(va.c); K(t-.4,lo_,cl(la_,-50,50),1.9,2.,5.); K(t+d*.24+.9,A.cum[0]-8,cl(A.cum[1],-40,40),3.0,5.,3.)
        elif k=='marcador' and s['id']=='v1': K(t-.1,None,None,3.0,5.); K(t+.9,None,8,3.0,62.,3.); K(e+.2,None,None,3.0,8.,4.)
        elif k=='venuslleno': segm(s['t0']-.9,'venus','venus_'); A.lleno=1; q_=ll(sum(b_[:,2]*PZ[z_]['a']**.5 for z_,b_ in PK['venus_'].items())); K(t-.9,q_[0]-34,cl(q_[1],-45,45),2.8,7.)
        elif k=='tierra2': segm(t-.1,'earth','earth_f'); A.lleno=2; K(t-.1,5,14,2.9,6.); A.corte=t-.1
        elif k=='pregunta': K(t-.1,None,14,3.4,9.)
        if c not in('N','EA') and k not in('luna0','cae','pon','choca','pon6','fuera','cuenta','alaska'): A.K.append(dict(t=t-.16,hab=c,px=640,fin=nx))
        elif c=='N' and k in('','marcador','pct','sello','cuenta','cuentas','compara') and a!='195' and not(k=='marcador' and s['id']=='v1'): K(t,None,8,3.0 if k!='pct' else 2.85,(-1 if i%2 else 1)*(13. if k else 11.))
    # cámara integrada a 60 i/s
    A.K.sort(key=lambda q:q['t']); t0,t1=s['t0'],s['t1']+.2; n=int((t1-t0)*60)+2; A.C=np.zeros((n,3)); ini=A.K[0]; lo,la,lg=ini['lo'],ini['la'],math.log(ini['al']*(1. if s['id']=='h1' else 3.2)); x=np.array([lo,la,lg]); vv=np.array([ini['v'],0.,0.]); j=-1; m=dict(lo=None,la=la,al=ini['al'],v=ini['v'],om=4.6); dt=1/60
    A.pr=[]; hech=0
    for q in range(n):
        t=t0+q*dt
        while j+1<len(A.K) and A.K[j+1]['t']<=t+1e-6:
            j+=1; k=A.K[j]
            if 'hab' in k:
                resuelve(A,q); p=next((p for p in A.P if p.k==k['hab'] and p.t0<=t+.2 and p.t2>k['fin']-.2 and (p.seg==segi(A,t))),None); w=seg_w(A,t)
                if p is None or PZ[p.k]['L']/RK[w]<.12: continue
                lo_,la_=mira_a(p,pos_(p,t),w); k=dict(t=k['t'],lo=lo_,la=cl(la_,-70,70),al=al_pais(p.k,w,600)+.12 if w!='pluto' else 4.75,v=2.2,om=5.2); 
            m=dict(m); m['v']=k['v']; m['om']=k['om']; m['lo']=None
            if k['al'] is not None: m['al']=k['al']
            if k['la'] is not None: m['la']=k['la']
            if k['lo'] is not None: m['lo']=x[0]+((k['lo']-x[0]+180)%360-180); m['t']=t
        o=m['om']
        if getattr(A,'corte',None) and abs(t-A.corte)<.009: x[2]=math.log(1.7); vv[2]=0
        if m['lo'] is not None: g=m['lo']+m['v']*(t-m['t'])-x[0]; ac=o*o*g-2*o*(vv[0]-m['v'])
        else: ac=o*(m['v']-vv[0])
        vv[0]+=ac*dt; vv[1]+=(o*o*(m['la']-x[1])-2*o*vv[1])*dt; vv[2]+=(o*o*.8*(math.log(m['al'])-x[2])-1.8*o*vv[2])*dt; x=x+vv*dt; A.C[q]=x
    resuelve(A,n)
    A.P.sort(key=lambda p:p.t1)
    for i,(t_,w,pk) in enumerate(A.seg):
        J=json.load(open(f'{CAP}/{pk}.json')) if pk else []
        for p in A.P:
            if p.pack and p.seg==i: p.id=J.index(p.k)+1
    A.ip=[(p.t1,p) for p in A.P if s['t0']-.01<p.t1<1e7]
    for t_,p in A.ip: EV.append(('imp' if p.a>1.9e6 or getattr(p,'grande',0) else 'tic',round(t_,3),float(p.a)))
    return A
def seg_w(A,t): return A.seg[segi(A,t)][1]
def segi(A,t): return max(0,max([i for i,q in enumerate(A.seg) if q[0]<=t+1e-6] or [0]))
def camq(A,t): i=(t-A.s['t0'])*60; a=int(cl(i,0,len(A.C)-2)); f=cl(i-a); return A.C[a]*(1-f)+A.C[a+1]*f
def resuelve(A,qhasta):
    """asigna la hora de caída de cada pieza cuando su sitio mira a la cámara (usa la cámara ya integrada)"""
    for z in A.pend[:]:
        pk,ks,a,b,may,g,sg=z
        if (b+.3-A.s['t0'])*60>qhasta: continue
        A.pend.remove(z); ks=sorted(ks,key=lambda k:-PZ[k]['a'] if may else PZ[k]['a']); n=len(ks); N=int((b-a)*60); tt=a+np.arange(N)/60; Cs=np.array([camq(A,t) for t in tt]); D=v3(Cs[:,0],Cs[:,1]); oc=np.zeros(N)
        for i,k in enumerate(ks):
            u=(i+.5)/n; id_=a+(b-a)*(u**(1.18 if may else 1.75)); cc=PK[pk][k][:,2]; an=np.degrees(np.arccos(np.clip(D@cc,-1,1))); co=np.abs(tt-id_)*.9+np.maximum(0,an-42)*.05+(an>66)*2.+oc*.5*(1.6 if PZ[k]['a']>1e6 else .5); j=int(co.argmin()); oc+=np.exp(-(tt-tt[j])**2/(2*.05**2)); p=P_(k,PK[pk][k],tt[j],sg,pack=True,cae=.60 if PZ[k]['a']>1e6 else .46); A.P.append(p)
def pos_(p,t):
    B=p.B
    if p.mov and t>p.mov[0]: u=s5((t-p.mov[0])/(p.mov[1]-p.mov[0])); q=PK['par']['CA'][:,2]; f=p.B1; d0=deg(math.acos(cl(float(p.B[:,2]@q),-1,1))); d1=deg(math.acos(cl(float(f[:,2]@q),-1,1))); return hacia(f,q,d0+(d1-d0)*u)
    return B
def alt_(p,t):
    """altura, opacidad, giro, desvío"""
    if t>=p.t2: u=t-p.t2; return .02+1.1*u*u+.5*u,1-cl((u-.75)/.35),p.gi*150*u,18*u
    if t>=p.t1: q=t-p.t1; return .0025+.010*math.exp(-q*7)*abs(math.cos(q*17)),1.,0.,0.
    if p.t1-p.t0>p.cae+.2 or p.t1>1e7: # entra, flota y cae
        q=t-p.t0; f=p.t1-t; h=p.hv+(1.35)*(1-eo(q/.5))+.022*math.sin(t*4.2); 
        if f<.36: h=p.hv*(f/.36)**1.7
        return h,cl(q/.12),p.gi*4*math.sin(t*2.1),0.
    u=cl((p.t1-t)/p.cae); return .95*u**1.5,cl((1-u)*6),p.gi*60*u**1.4,26*u
print('plan',end=' ',flush=True)
for s_ in T_['S']:
    if s_['k']=='mapa': SC[s_['id']]=plan(s_)
# ================= DIBUJO =================
def anillo(F,cam,A,t,g,R,ks,alfa):
    """países en espera orbitando: g 0 detrás, 1 delante"""
    n=len(ks)
    if not n or alfa<=.02: return
    r_=1.66; inc=rad(27); 
    for i,c in enumerate(ks):
        a=2*math.pi*i/n+t*.42; x,z,y=r_*math.cos(a),r_*math.sin(a),0.; yy_=-z*math.sin(inc); z=z*math.cos(inc); d=1+cam.al-z; 
        if (z>0)!=bool(g): continue
        k=FOCO/d; pon(F,bolita(c),cam.ox+x*k,cam.oy-(yy_-.02)*k+4*Z*math.sin(t*3+i),cl(k/(FOCO/(1+cam.al)))*1.0 if 0 else (.50+.62*(k*(1+cam.al)/FOCO-.55)),alfa*(1. if g else .8))
def panel(cx,F2,w,t,u,a_in,n_in,lleno,cu):
    a=back(u/.35) if u>0 else 0
    if a<=.03: return
    w_,h=590*Z,(236 if cu>0 else 178)*Z; x,y=40*Z,36*Z; cx.save(); cx.translate(x,y); cx.scale(a,a)
    for g,k in((22,.10),(13,.14),(6,.18)): rr(cx,-g*.3*Z,6*Z-g*.3*Z,w_+g*.6*Z,h+g*.6*Z,26*Z); cx.set_source_rgba(0,.01,.06,k); cx.fill()
    rr(cx,0,0,w_,h,26*Z); cx.set_source(lg(0,0,0,h,(0,.13,.19,.42,.94),(1,.045,.07,.20,.94))); cx.fill_preserve(); cx.set_source(lg(0,0,w_,0,(0,1,.80,.26),(.5,1,1,1),(1,1,.80,.26))); cx.set_line_width(3.6*Z); cx.stroke(); rr(cx,6*Z,6*Z,w_-12*Z,h*.36,20*Z); cx.set_source(lg(0,0,0,h*.4,(0,1,1,1,.10),(1,1,1,1,0))); cx.fill()
    R=46*Z; cx.arc(72*Z,66*Z,R+4*Z,0,7); cx.set_source_rgb(1,.80,.26); cx.fill(); nm=NM[w]; tm=min(50,410/ancho(nm,1.)); traza(cx,nm,136*Z,60*Z,tm*Z); cx.set_source_rgb(1,1,1); cx.fill(); traza(cx,f'{AM[w]:,.0f} MILLION km²',136*Z,104*Z,34*Z); cx.set_source_rgb(1,.80,.26); cx.fill()
    bw=w_-160*Z; rr(cx,26*Z,128*Z,bw,30*Z,15*Z); cx.set_source_rgba(1,1,1,.16); cx.fill(); B=bw*cl(lleno)
    if B>4*Z: cx.save(); rr(cx,26*Z,128*Z,bw,30*Z,15*Z); cx.clip(); cx.rectangle(26*Z,128*Z,B,30*Z); cx.set_source(lg(26*Z,0,26*Z+bw,0,(0,.36,.89,.55),(.6,1,.84,.25),(1,1,.36,.26))); cx.fill(); cx.rectangle(26*Z,130*Z,B,9*Z); cx.set_source_rgba(1,1,1,.30); cx.fill(); cx.restore()
    traza(cx,f'{lleno*100:.0f}%',w_-118*Z,155*Z,35*Z); cx.set_source_rgb(1,1,1); cx.fill()
    if cu>0:
        for j,(n,s,c) in enumerate(((n_in,'IN',(.42,.95,.55)),(195-n_in,'OUT',(1,.42,.38)))):
            X=(26+j*276)*Z; cx.save(); cx.translate(0,(1-eo(cu/.3))*14*Z); al=cl(cu/.25); rr(cx,X,172*Z,262*Z,50*Z,16*Z); cx.set_source_rgba(*c,.20*al); cx.fill(); z=ancho(s,30*Z); traza(cx,s,X+20*Z,208*Z,30*Z); cx.set_source_rgba(*c,al); cx.fill(); q=str(n); traza(cx,q,X+242*Z-ancho(q,42*Z),212*Z,42*Z); cx.set_source_rgba(1,1,1,al); cx.fill(); cx.restore()
    cx.restore(); return (x+72*Z*a,y+66*Z*a,R*a)
def placa(cx,s,x,y,a,tam=30):
    w=ancho(s,tam*Z)+44*Z; h=(tam*1.75)*Z; cx.save(); cx.translate(x,y); cx.scale(a,a); rr(cx,-w/2,-h/2,w,h,h*.42); cx.set_source(lg(0,-h/2,0,h/2,(0,.13,.19,.42,.96),(1,.045,.07,.20,.96))); cx.fill_preserve(); cx.set_source_rgb(1,.80,.26); cx.set_line_width(3*Z); cx.stroke(); traza(cx,s,-w/2+22*Z,tam*.36*Z,tam*Z); cx.set_source_rgb(1,1,1); cx.fill(); cx.restore()
def invitado(cx,l,t):
    c=l['c']; u=t-l['t']+.12; fin=min(l['t']+l['d']+.30,l['e1']-.06); z=back(u/.24)*(1-ss((t-fin+.14)/.14))
    if z<=.03: return
    b=boca(l,t); ex=EX[MAPE[l['e']]]; R=158*Z*z; x,y=1640*Z,(800-14*abs(math.sin(u*5.4))*(.4+b[0]))*Z; bola_cara(cx,c,x,y,R,t,ex,b,1.,(-.55,-.12) if (t*.5)%1<.7 else None); placa(cx,NOM.get(c,c),x,y+R+44*Z,z)
    if l['e']=='cry': lagr(cx,x,y,R,t)
def lagr(cx,x,y,R,t):
    for s in(-1,1):
        for k in range(3): q=(t*1.3+k/3+(s>0)*.17)%1; X,Y=x+s*R*(.24+.16*q),y+R*(.12+.75*q*q); r=R*.07; cx.move_to(X,Y-r*1.7); cx.curve_to(X+r,Y-r*.2,X+r,Y+r,X,Y+r); cx.curve_to(X-r,Y+r,X-r,Y-r*.2,X,Y-r*1.7); cx.set_source_rgba(.55,.85,1,.95*(1-q*.5)); cx.fill_preserve(); cx.set_source_rgba(.08,.2,.42,.8); cx.set_line_width(2*Z); cx.stroke()
def halo(F,m,col,k):
    """resplandor alrededor de una máscara (u8 a tamaño completo)"""
    ys=np.where(m[::8].any(1))[0]; xs=np.where(m[:,::8].any(0))[0]
    if not len(ys) or not len(xs) or k<.02: return
    q=int(120*Z); a,b,c,d=max(0,ys[0]*8-q),min(H,ys[-1]*8+8+q),max(0,xs[0]*8-q),min(W,xs[-1]*8+8+q); M=m[a:b,c:d]; s=cv2.resize(M,((d-c)//4,(b-a)//4),interpolation=cv2.INTER_AREA); g=cv2.addWeighted(cv2.GaussianBlur(s,(0,0),3.*Z),.9,cv2.GaussianBlur(s,(0,0),9*Z),.8,0); g=cv2.resize(g,(d-c,b-a),interpolation=cv2.INTER_LINEAR).astype(np.float32)*(1-M.astype(np.float32)/255)*k/255; F[a:b,c:d]=np.clip(F[a:b,c:d]+g[...,None]*np.array(col[::-1],np.float32),0,255).astype(np.uint8)
def globitos(F,t,lista):
    """varios mundos a la vez: (mundo, x, y, R, lon)"""
    for w,x,y,R,lo in lista:
        if R<3: continue
        cam=Cam(lo,12,al_de(R)); cam.ox,cam.oy=x*Z,y*Z; globo(F,cam,mini(w),v3(lo-38,20).astype(np.float32),False)
def saturno(F,t,a):
    S,cx=lienzo(); x,y,R=300*Z,800*Z,135*Z
    def an(par):
        cx.save(); cx.translate(x,y); cx.rotate(-.38); cx.scale(1,.27)
        for r,w,c in((1.45,.16,(.80,.68,.48)),(1.68,.20,(.95,.84,.62)),(1.92,.16,(.86,.74,.54)),(2.14,.12,(.66,.56,.42))): cx.arc(0,0,R*r,*((math.pi,2*math.pi) if par else (0,math.pi))); cx.set_source_rgba(*c,.92); cx.set_line_width(R*w); cx.stroke()
        cx.restore()
    an(1); cx.save(); cx.arc(x,y,R,0,7); cx.clip(); cx.translate(x,y); cx.rotate(-.38); 
    for i,c in enumerate(((.86,.72,.48),(.96,.86,.62),(.90,.76,.52),(.99,.91,.70),(.88,.73,.50),(.95,.84,.60),(.82,.66,.44))): cx.rectangle(-R*1.2,-R+i*R*2/7-1,2.4*R,R*2/7+2); cx.set_source_rgb(*c); cx.fill()
    cx.restore(); cx.arc(x,y,R,0,7); cx.set_source(rg(x-R*.4,y-R*.4,0,R*1.7,(0,1,1,1,.25),(.4,0,0,0,0),(1,.05,.02,.10,.85))); cx.fill(); an(0); S2,c2=lienzo(); c2.set_source_surface(S); c2.paint_with_alpha(a); mezcla(F,S2)
def cuadro(t):
    s=[x for x in T_['S'] if x['t0']<=t+1e-6][-1]; A=SC[s['id']]; ID=s['id']; q=camq(A,t); sh=0
    for t1,p in A.ip:
        x=t-t1
        if 0<x<.5: sh+=min(30,(26 if p.a>7e6 else 13 if p.a>2.5e6 else 2.2*(p.a/1e6)**.5))*(1-x/.5)**2
    sh=min(sh,34); cam=Cam(q[0],cl(q[1],-75,75),math.exp(q[2]),0,0,sh*math.sin(t*83),sh*math.cos(t*71)); sg=segi(A,t); _,w,pk=A.seg[sg]; al=cam.al; sol=v3(q[0]-38,q[1]*.4+16).astype(np.float32); R=RK[w]; Rp=rpx_(cam)
    l=next((x for x in s['L'][::-1] if x['t']-.14<=t),None); hab=l if l and t<l['t']+l['d']+.32 and l['c']!='N' else None; hc=hab['c'] if hab else None
    F=espacio(cam,t); u0=t-s['t0']; act={}
    if ID=='t1': saturno(F,t,ss(u0/.6)*(.9))
    m=mun(w,pk); m.on_[:]=0; m.dim_[:]=0; m.glow_[:]=0; AV=[]; den=[]; f0=0.
    if getattr(A,'lleno',0) and pk: m.on_[1:len(m.ks)+1]=1
    if w=='earth':
        for j_,x_ in getattr(A,'ext',()): m.on_[j_]=t<x_
    for p in A.P:
        if p.seg!=sg and not(p.t2<t<p.t2+1.1): continue
        if t<p.t0 or t>p.t2+1.1: continue
        if p.t1<=t<p.t2: den.append(p)
        if p.pack and p.t1<=t<p.t2 and p.seg==sg: m.on_[p.id]=1; m.glow_[p.id]=.95*math.exp(-(t-p.t1)*3.2) if t-p.t1<2 and p.t1>0 else 0; act[p.k]=p
        else: AV.append(p)
    hp=next((p for p in A.P if p.k==hc and p.seg==sg and p.t0<=t<p.t2 and PZ[p.k]['L']/R*Rp>70*Z),None) if hab and hc!='EA' else None
    dm=0.
    if hp is not None and hp.t1<=t: dm=ss((t-hab['t']+.12)/.25)*(1-ss((t-hab['t']-hab['d']-.05)/.25)); m.dim_[1:]=dm*.82; (m.dim_.__setitem__(hp.id,0),m.glow_.__setitem__(hp.id,max(m.glow_[hp.id],.12*dm))) if hp.id else None
    # espera
    esp=[]; lls=A.f.get('llena',[]); k1=0.
    if lls:
        z=next((q_ for q_ in lls[::-1] if t>q_[0]-(1.3 if w!='pluto' else .25)),None)
        if z: k1=ss((t-z[0]+(1.3 if w!='pluto' else .25))/.5)*(1-ss((t-A.f['vacia']-.1)/.3) if 'vacia' in A.f and A.f['vacia']>z[0] and t>A.f['vacia'] else 1)*ss((al-1.9)/.6)*(1-.65*(dm>0)*dm); d_={p.k for p in A.P if p.seg==z[2] and p.t0<=t<p.t2}; esp=[k for k in ORDEN if k not in d_][:58] if k1>.02 else []
    if ID=='h1' and l and l['fx']=='reglas': k1=ss((t-l['t'])/.5); esp=ORDEN[:58]
    esp=[k for k in esp if k not in NO195]; anillo(F,cam,A,t,0,Rp,esp,k1)
    f_l=A.f.get('luna'); ast=0.
    if ID=='h1' and l and l['fx']=='astros': ast=s5((t-l['t']+.15)/.7)
    if ast<.98: globo(F,cam,m,sol)
    else: MK[:]=0
    if f_l and t<f_l[1]+.05: S_,c_=lienzo(); carap(c_,cam,v3(q[0]-1,q[1]-14),0,185*Z,'LU',EX['miedo'],(.15,-1.),(.55+.25*math.sin(t*26),.7),0); mezcla(F,S_)
    # piezas sueltas y en vuelo
    AV.sort(key=lambda p:alt_(p,t)[0]); ani=[]; caras=[]; S,cx=lienzo(); S2,c2=lienzo(); hm=None
    for p in AV:
        h,a,gi,de=alt_(p,t); B=pos_(p,t)
        if getattr(p,'fijo',0): B=marco(q[0]+16,q[1]-4)
        if de: ej=B[:,0]*math.cos(rad(p.az))+B[:,1]*math.sin(rad(p.az)); B=gira(B,ej,de)
        if gi: B=gira(B,B[:,2],gi)
        if f_l and p.k=='RU' and t<p.t1: u_=1-t/p.t1; B=gira(gira(p.B,p.B[:,0],-62*u_**1.3),p.B[:,2],10*u_); h=.9*u_**1.5+.0; a=1.
        c=B[:,2]; vis=float(c@cam.P)/cam.d
        if vis<-.35 and p.a<4e6: continue
        gr=p.a>1.2e6; lz=np.zeros(3); fl=t<p.t1 or t>=p.t2
        if p is hp: lz=lz+14*dm
        if not fl and t-p.t1<1.2 and p.t1>0: lz=lz+np.array((62,50,36))*.9*math.exp(-(t-p.t1)*3.2)
        if p.k=='BR' and hasattr(p,'B1') and p.t1<t<p.mov[0]+.9 if p.mov else False: lz=lz+np.array((-20,-20,75))*(.5+.5*math.sin(t*13))
        F0=F[::1].copy() if p is hp and a>.5 else None
        bb=pone(F,cam,sol,p.k,B,R,h,a,lz,dm*.82 if dm and p is not hp and not fl else 0,p.ae,(5 if gr else 2) if (fl or not p.pack) and p.a>8e4 else 0,getattr(p,'tierra',0) and True,1,.42*cl(1-h/.8) if fl and t<p.t1 and p.t1<1e7 else 0)
        if F0 is not None and bb: hm=(cv2.absdiff(F,F0).max(2)>14).astype(np.uint8)*255
        if gr or p is hp or p.k=='US2': caras.append((p,B,h,a))
        if getattr(p,'grande',0) and t<p.t1+.1: X,_=cam.p1(c*(1+h)); bola_cara(c2,'VA',X[0],X[1],74*Z,t,EX['miedo'],boca(l,t) if hc=='VA' else (0,.5))
    if hp is not None and hp.id and hp.t1<=t: hm=(MK==hp.id).astype(np.uint8)*255
    if hm is not None: halo(F,hm,(120,225,255),.9*max(dm,.55 if hp and hp.t1>t else 0))
    # caras de los que ya están
    for p in den:
        if p.pack and p.seg==sg: caras.append((p,pos_(p,t),.004,1.))
    n_=0; caras.sort(key=lambda z:(z[0] is not hp,-PZ[z[0].k]['rc']))
    for p,B,h,a in caras:
        z=PZ[p.k]; r=z['rc']/(R*(1+h))*Rp*(1+h)*1.02
        if p.ae: r*=.86
        if p is hp: r=max(r,58*Z)
        r=min(r,205*Z)
        if r<19*Z or n_>17: continue
        N=caraN(p,B,R,h)
        if float(N@cam.P)/cam.d<1/cam.d+.08: 
            continue
        n_+=1; ha=p is hp; bo=boca(hab,t) if ha and hc==p.k else (0.,.5); e=EX[MAPE[hab['e']]] if ha else EX['alucina'] if t<p.t1 or t>p.t2 else EX['triste'] if p.k=='US2' else EX['feliz'] if t-p.t1<1.6 else EX[('feliz','listo','meh','feliz','duda','listo')[sum(map(ord,p.k))%6]]
        if dm and not ha: a*=1-.55*dm
        X=carap(cx,cam,N,h,r,p.k,e,mira(p.k,t),bo,parp(p.k,t),a,1+.03*math.sin(t*2.2+ord(p.k[0]))+.1*bo[0],(bo[0]*.6,bo[0]*.6))
        if X is not None and ha and hab['e'] in('cry','sad'): lagr(cx,X[0],X[1],r*1.3,t)
        if X is not None and p.k=='US2': lagr(cx,X[0],X[1],r*1.3,t)
    # cara del mundo
    if hc=='EA' and w=='earth': N=v3(q[0],q[1]-2); carap(cx,cam,N,.01,215*Z,'EA',EX[MAPE[hab['e']]],mira('EA',t),boca(hab,t),parp('EA',t),back((t-hab['t']+.14)/.25)*(1-ss((t-hab['t']-hab['d']-.1)/.2)),1+.03*math.sin(t*2.2))
    # golpes
    for t1,p in A.ip:
        x=t-t1
        if 0<x<1.5 and p.seg==sg:
            c=pos_(p,t)[:,2]; g=(p.a/4e6)**.5
            if float(c@cam.P)/cam.d<1/cam.d-.02: continue
            X,_=cam.p1(c)
            if p.a>1.2e6 or getattr(p,'grande',0): g=max(g,.8); onda3(cx,cam,c,x/.9,min(85,deg(PZ[p.k]['L']/R*.72)) if p.a>1 else 25); polvo(cx,*X,x/1.05,int(24+14*min(g,2)),3); chispas(c2,*X,x/.6,int(20+14*min(g,2)),5,((1,1,1),(1,.9,.5),(1,.75,.2)),170+150*min(g,2.2))
            elif x<.4: onda(c2,*X,x*1.9,34,(1,1,.85),1,1.)
    anillo(F,cam,A,t,1,Rp,esp,k1); mezcla(F,S)
    if ast>0:
        D=[('pluto',1188.3),('moon',1737.4),('mercury',2439.7),('titan',2574.7),('mars',3389.5),('venus',6051.8)]; F[:]=cv2.convertScaleAbs(F,alpha=1-.0*ast); x=70; g=26; k=(1920-140-g*5)/sum(2*r for _,r in D); X=[]
        for i,(w_,r) in enumerate(D): u=t-l['t']+.05-i*.13; z=back(u/.35) if u>0 else 0; r_=r*k; X.append((w_,x+r_,560,r_*z,30*t+i*40)); x+=2*r_+g
        globitos(F,t,X)
    F[:]=cv2.add(F,cv2.convertScaleAbs(rayos(t),alpha=.72)); brillo_(F)
    if ast>0:
        for (w_,x,y,r,_) in X:
            if r>3: placa(c2,{'moon':'MOON'}.get(w_,NM[w_]),x*Z,(560+max(r,60)+44)*Z,min(1,r/60),26)
    # interfaz
    rot_=rotulos(F,c2,A,t,s,l,cam,w,Rp)
    if ID not in('h1','z1') and u0>.55:
        nin=len([p for p in den if p.k not in NO195]); lle=sum(p.a for p in den if p.k!='US2' or p.pack)/1e6/AM[w]; cu=t-(lls[0][0]-.2) if lls else 0; ic=panel(c2,F,w,t,u0-.55,0,nin,lle,cu)
    else: ic=None
    if hab and hp is None and hc!='EA' and not(hc=='VA' and any(getattr(p,'grande',0) and t<p.t1+.1 and t>p.t0 for p in A.P)): invitado(c2,hab,t)
    mezcla(F,S2)
    if ic: a_=esfe(w,int(46*Z)); pon(F,a_,ic[0],ic[1],ic[2]/int(46*Z))
    F=cv2.multiply(F,VIG,scale=1/255); textos(F,A,t,s,l,cam,w,den,Rp); return F
ORDEN=sorted([k for k in PZ if k not in NO195],key=lambda k:-PZ[k]['a'])
def barra(cx,x,y,w,h,f,col): rr(cx,x*Z,y*Z,w*Z,h*Z,h*Z/2); cx.set_source_rgba(1,1,1,.16); cx.fill(); f=cl(f); cx.save(); rr(cx,x*Z,y*Z,w*Z,h*Z,h*Z/2); cx.clip(); cx.rectangle(x*Z,y*Z,w*f*Z,h*Z); cx.set_source(lg(x*Z,0,(x+w)*Z,0,*col)); cx.fill(); cx.rectangle(x*Z,(y+3)*Z,w*f*Z,h*.3*Z); cx.set_source_rgba(1,1,1,.28); cx.fill(); cx.restore()
def caja(cx,x,y,w,h,a):
    cx.save(); cx.translate((x+w/2)*Z,(y+h/2)*Z); cx.scale(a,a); cx.translate(-(x+w/2)*Z,-(y+h/2)*Z)
    for g,k in((22,.10),(13,.14),(6,.18)): rr(cx,(x-g*.3)*Z,(y+6-g*.3)*Z,(w+g*.6)*Z,(h+g*.6)*Z,26*Z); cx.set_source_rgba(0,.01,.06,k); cx.fill()
    rr(cx,x*Z,y*Z,w*Z,h*Z,26*Z); cx.set_source(lg(0,y*Z,0,(y+h)*Z,(0,.13,.19,.42,.95),(1,.045,.07,.20,.95))); cx.fill_preserve(); cx.set_source(lg(x*Z,0,(x+w)*Z,0,(0,1,.80,.26),(.5,1,1,1),(1,1,.80,.26))); cx.set_line_width(3.6*Z); cx.stroke()
def tx(cx,s,x,y,tam,c=(1,1,1),der=False): traza(cx,s,(x*Z-(ancho(s,tam*Z) if der else 0)),y*Z,tam*Z); cx.set_source_rgb(*c); cx.fill()
MIL=['195 COUNTRIES','REAL SIZE','NO CUTTING','NO OVERLAPPING']
def rotulos(F,cx,A,t,s,l,cam,w,Rp):
    if not l: return
    u=t-l['t']; d=l['d']; f=l['fx'].split(':')[0]; fin=l.get('e1',s['t1'])-l['t']-.08; sal=1-ss((u-fin+.2)/.2)
    if f=='compara':
        a=back((u-1.3)/.35)*sal if u>1.3 else 0
        if a>.03: caja(cx,480,850,960,196,a); tx(cx,'MARS',516,914,40); barra(cx,760,880,520,44,.967*eo((u-1.6)/1.1),((0,1,.55,.25),(1,1,.30,.20))); tx(cx,f'{144.4*eo((u-1.6)/1.1):.0f} M',1404,917,40,(1,.80,.26),True); tx(cx,'EARTH LAND',516,1000,34); barra(cx,760,966,520,44,eo((u-3.2)/1.1),((0,.36,.89,.55),(1,.75,.95,.35))); tx(cx,f'{149*eo((u-3.2)/1.1):.0f} M',1404,1003,40,(1,.80,.26),True); cx.restore()
    if f=='cuentas':
        a=back(u/.35)*sal
        if a>.03: caja(cx,480,850,960,196,a); tx(cx,'ALL OF US NEED',516,914,38); barra(cx,860,880,420,44,136/149*eo((u-.7)/1.),((0,.36,.89,.55),(1,1,.84,.25))); tx(cx,f'{136*eo((u-.7)/1.):.0f} M',1404,917,40,(1,.80,.26),True); tx(cx,'MARS HAS',516,1000,38); barra(cx,860,966,420,44,144.4/149*eo((u-3.4)/1.),((0,1,.55,.25),(1,1,.30,.20))); tx(cx,f'{144*eo((u-3.4)/1.):.0f} M',1404,1003,40,(1,.80,.26),True); cx.restore()
    if f=='reglas':
        T0=(.1,1.75,2.95,4.05); a=back(u/.35)*sal
        if a>.03:
            caja(cx,1290,300,580,430,a)
            for i,(q,t0) in enumerate(zip(MIL,T0)):
                z=back((u-t0)/.3) if u>t0 else 0
                if z<=.02: continue
                y=372+i*98; cx.save(); cx.translate(1352*Z,(y-14)*Z); cx.scale(z,z); c=(.36,.89,.45) if i<2 else (1,.30,.28); cx.arc(0,0,31*Z,0,7); cx.set_source_rgb(*c); cx.fill_preserve(); cx.set_source_rgb(1,1,1); cx.set_line_width(4*Z); cx.stroke(); cx.set_line_width(8*Z); cx.set_line_cap(ca.LINE_CAP_ROUND)
                if i<2: cx.move_to(-13*Z,1*Z); cx.line_to(-3*Z,12*Z); cx.line_to(15*Z,-11*Z)
                else: cx.move_to(-11*Z,-11*Z); cx.line_to(11*Z,11*Z); cx.move_to(11*Z,-11*Z); cx.line_to(-11*Z,11*Z)
                cx.stroke(); cx.restore(); cx.push_group(); tx(cx,q,1402,y,min(52,430/ancho(q,1.))); cx.pop_group_to_source(); cx.paint_with_alpha(cl(z))
            cx.restore()
def golpe(F,u,s,x,y,tam,col,ang,d=None):
    if u<0: return
    z=(1+1.7*(1-eo(u/.16)))*(1 if d is None else 1-ss((u-d)/.18)); pon(F,rot(s,tam,col),x*Z,y*Z,z*(1+.05*math.exp(-u*8)*math.sin(u*40)),cl(u/.07),ang)
def textos(F,A,t,s,l,cam,w,den,Rp):
    if not l: return
    u=t-l['t']; d=l['d']; po=l.get('po') or 0; f,_,a=l['fx'].partition(':'); fin=l.get('e1',s['t1'])-l['t']-.05; X,Y=1615,190
    if s['id']=='h1':
        if l['id']=='h1_00' and t>1.02: golpe(F,t-1.02,'RUSSIA',1590,200,150,'oro',-.05,fin-1.02); golpe(F,t-1.25,'ON THE MOON',1590,330,84,'blanco',-.05,fin-1.25)
        if l['id']=='h1_01': texto(F,u-.1,'RUSSIA: 8,100 km',1600,170,70,'oro',fin-.1); texto(F,u-.9,'MOON: 3,474 km',1600,275,70,'blanco',fin-.9)
        if f=='vuelta': g=cl((u)/3.1); texto(F,u-.05,'WRAPPED',1610,170,84,'blanco',fin); numero(F,u-.1,75,1610,310,190,'oro',suf='%',dur=2.6,d=fin-.1)
        if f=='salen': n=195-len([p for p in den if p.k not in NO195]); (u>.6) and pon(F,rot(f'{n}',190),1625*Z,250*Z,entra(u-.6,fin-.6)*(1+.03*math.sin(t*22)*(0<n<195))); texto(F,u-.7,'COUNTRIES LEAVING' if n<195 else 'GONE',1600,395,54 if n<195 else 90,'blanco',fin-.7)
        if f=='astros': texto(F,u,'WHICH ONE',960,120,96,'blanco',None); texto(F,u-.35,'HOLDS EVERYONE?',960,238,128,'oro',None,-.015)
    if f=='mundo': texto(F,u-.7,'THE MOON',X,170,100,'blanco',fin-.7); texto(F,u-1.9,'SMALLER THAN ASIA',1600,280,62,'oro',fin-1.9)
    if f=='area':
        if s['id']!='m1': texto(F,u-.35,NM[w],X-20,150,128 if len(NM[w])<7 else 104,'blanco',fin-.35)
        numero(F,u-(.1 if s['id']=='m1' else 1.0),AM[w],X-20,300,124,'oro',suf=' M km²',dur=1.0,d=fin-.1 if s['id']=='m1' else fin-1.)
        ex_=dict(p1='HALF THE MOON',y1='2× THE MOON',t1='BIGGER THAN MERCURY',v1='90% OF EARTH').get(s['id'])
        if ex_: texto(F,u-1.9,ex_,X-20,412,min(60,560/ancho(ex_,1.)),'hielo',fin-1.9)
    if f=='pct': numero(F,u-.15,45,X,270,230,'oro',suf='%',dur=1.1,d=fin-.15); texto(F,u-1.6,'OF THE MOON',X-20,440,72,'blanco',fin-1.6)
    if f=='solo': golpe(F,u-.1,'IT FITS!',X-30,230,150,'verde',-.05,fin-.1)
    if f=='nosolapa': golpe(F,u,'NO OVERLAPPING!',1230,140,104,'rojo',-.02,2.2); golpe(F,u-2.75,'BOTH FIT!',X-40,220,130,'verde',-.05,fin-2.75); texto(F,u-3.5,'49% OF THE MOON',X-60,345,64,'blanco',fin-3.5)
    if f=='combo2': texto(F,u,'COMBO',X,160,96,'blanco',fin); texto(F,u-.25,'2',X,320,220,'oro',fin-.25)
    if f=='llena':
        n=len([p for p in den if p.k not in NO195]); q=[t-p.t1 for p in den if t-p.t1<.25]; z=1+.10*(max([math.exp(-x*16) for x in q]) if q else 0); (u>.2) and pon(F,rot(f'{n}',210),(X+10)*Z,235*Z,entra(u-.2,fin-.2)*z); texto(F,u-.3,'COUNTRIES IN',X,392,66,'blanco',fin-.3)
    if f=='marcador':
        if s['id']=='m1': golpe(F,u-.35,'FULL!',X-20,230,190,'rojo',-.07,fin-.35)
        if s['id']=='a1': texto(F,u-.05,'THE NUMBERS FIT',1230,110,84,'verde',fin); golpe(F,u-1.35,"THE PUZZLE DOESN'T",1230,225,104,'rojo',-.02,fin-1.35)
        if s['id']=='v1': numero(F,u-1.0,70,X,250,210,'oro',suf='%',dur=.9,d=fin-1.); texto(F,u-2.2,'STILL EMPTY',X-20,410,76,'blanco',fin-2.2)
    if f=='cuenta':
        n={'91':91,'155':152,'128':118,'134':126,'160':144,'164':155,'195':195}[a]; o=195-n; t0=d*.45 if a=='195' else .1; numero(F,u-t0,n,X,240,230,'oro',dur=.7,d=fin-t0); texto(F,u-t0-.25,'COUNTRIES IN' if o else 'OUT OF 195',X,405,66,'blanco',fin-t0-.25)
        if o: texto(F,u-d*.55,f'{o} OUT',X,510,88,'rojo',fin-d*.55)
        elif 0<u-t0<2.4: S,cx=lienzo(); confeti(cx,960*Z,430*Z,u-t0); mezcla(F,S)
    if f=='sello': golpe(F,u+.02,a,1430,180,150 if len(a)<9 else 120,'rojo' if 'NOT' in a else 'verde',-.06,fin)
    if f=='vacia': texto(F,u-.2,'SMALLEST FIRST' if s['id']=='m1' else 'NEW ORDER',X-60,210,70 if s['id']=='m1' else 92,'oro',fin-.2); texto(F,u-.5,'NEW RULE' if s['id']=='m1' else 'TRY AGAIN',X-60,120,60,'blanco',fin-.5)
    if f=='alaska': golpe(F,u,'ALASKA!',X-40,200,130,'rojo',-.05,fin)
    if f=='pregunta': texto(F,u-.05,'WHICH WORLD WOULD',960,120,92,'blanco',None); texto(F,u-.45,'YOUR COUNTRY PICK?',960,240,128,'oro',None,-.015); [(lambda z,i,n_:z>0 and pon(F,esfe(n_,int(84*Z)),(330+i*252)*Z,(930+10*math.sin(t*2+i))*Z,z))(back((u-.9-i*.12)/.3) if u>.9+i*.12 else 0,i,n_) for i,n_ in enumerate(('moon','pluto','mercury','titan','mars','venus'))]
    if s['id']=='v1' and l['id']=='v1_02': texto(F,u-1.0,'SMALL!',X-30,220,150,'hielo',fin-1.)
    if f=='cae' and s['id']=='p1': numero(F,u-.5,97,X,270,220,'rojo',suf='%',dur=1.,d=fin-.5)
