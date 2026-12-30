# director de los mundos: esferas que giran, países que caen encima. Motor de «Doubled in Size» (g, arte, v)
from arte import *
import arte,bisect
T_=json.load(open('tl.json')); PZ={}; EZ={}; CAP=os.environ.get('CAP','cap')
RK=dict(europa=1560.8,moon=1737.4,pluto=1188.3,mercury=2439.7,titan=2574.7,mars=3389.5,venus=6051.8,earth=6371.0072,jupiter=69911.); AM={k:4*math.pi*r*r/1e6 for k,r in RK.items()}
NM=dict(europa='EUROPA',moon='THE MOON',pluto='PLUTO',mercury='MERCURY',titan='TITAN',mars='MARS',venus='VENUS',earth='EARTH',jupiter='JUPITER')
ATM=dict(europa=((240,205,170),.75),earth=((255,176,84),1.05),moon=((205,176,150),.45),pluto=((240,196,160),.70),mercury=((196,190,205),.60),titan=((60,165,255),1.15),mars=((84,140,255),.95),venus=((96,196,255),1.2),jupiter=((140,190,240),1.))
NOM=dict(RU='RUSSIA',CA='CANADA',US='USA',CN='CHINA',BR='BRAZIL',AU='AUSTRALIA',IN='INDIA',AR='ARGENTINA',FR='FRANCE',ID='INDONESIA',MX='MEXICO',GB='UNITED KINGDOM',VA='VATICAN',EA='EARTH',ES='SPAIN')
MAPE=dict(shock='alucina',angry='enfado',tired='cansa',proud='listo',smug='listo',happy='feliz',worry='miedo',deadpan='meh',sad='triste',love='feliz',think='duda',panic='miedo',frozen='dientes',flat='meh',cry='triste',dizzy='alucina',sweat='dientes',neutral='feliz')
EX['cansa']=(.55,.06,.22,-.2,0); _to=arte.tono
def tono(c): return np.array((190,120,50.)) if c=='EA' else np.array((150,150,160.)) if c=='LU' else _to({'US2':'US'}.get(c,c))
arte.tono=tono
for k_ in('EA','LU','US2','GL'): G.setdefault(k_,dict(c=(0.,0.),r=10.,L=[],b=None))
L.globo.argtypes=[C.c_void_p,dp,cf,cf,cf,fp]+[C.c_int]*7+[up,up]; _np=[dp,cf,cf,cf,cf,fp]+[C.c_int]*6+[up,C.c_int,C.c_int,cf,cf,cf,fp,cf,C.c_int,cf,cf,C.c_int,cf,cf,fp,C.c_int,up]
class Mun(C.Structure): _fields_=[('b',C.c_void_p*4),('f',C.c_void_p*4),('w',C.c_int*4),('h',C.c_int*4),('nl',C.c_int),('id',C.c_void_p),('on',C.c_void_p),('dim',C.c_void_p),('glow',C.c_void_p),('atm',cf*3),('katm',cf),('gan',cf)]
def pira(f,red=0):
    a=cv2.imread(f); a=cv2.resize(a,(a.shape[1]>>red,a.shape[0]>>red),interpolation=cv2.INTER_AREA) if red else a; r=[a]
    for i in range(3): r.append(cv2.resize(r[-1],(r[-1].shape[1]//2,r[-1].shape[0]//2),interpolation=cv2.INTER_AREA))
    return r
def _mun(w,p,red,C2=None):
    m=Mun(); B=pira(f'{CAP}/{w}.jpg',red); F=pira(f'{CAP}/{p}.jpg',red) if p else B; I=cv2.imread(f'{CAP}/{p}_id.png',0) if p else None; I=I[::1<<red,::1<<red].copy() if p and red else I; m.on_,m.dim_,m.glow_=[np.zeros(256,np.float32) for _ in range(3)]; m.k_=(B,F,I); m.ks=json.load(open(f'{CAP}/{p}.json')) if p else []
    for i in range(4): m.b[i]=B[i].ctypes.data; m.f[i]=F[i].ctypes.data; m.w[i]=B[i].shape[1]; m.h[i]=B[i].shape[0]
    m.nl=4; m.id=I.ctypes.data if p else None; m.on=m.on_.ctypes.data; m.dim=m.dim_.ctypes.data; m.glow=m.glow_.ctypes.data; m.atm[:]=ATM[w][0]; m.katm=ATM[w][1]; m.gan=dict(europa=.80,moon=.84,pluto=.94,mercury=.98).get(w,1.06); return m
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
def barra(cx,x,y,w,h,f,col): rr(cx,x*Z,y*Z,w*Z,h*Z,h*Z/2); cx.set_source_rgba(1,1,1,.16); cx.fill(); f=cl(f); cx.save(); rr(cx,x*Z,y*Z,w*Z,h*Z,h*Z/2); cx.clip(); cx.rectangle(x*Z,y*Z,w*f*Z,h*Z); cx.set_source(lg(x*Z,0,(x+w)*Z,0,*col)); cx.fill(); cx.rectangle(x*Z,(y+3)*Z,w*f*Z,h*.3*Z); cx.set_source_rgba(1,1,1,.28); cx.fill(); cx.restore()
def caja(cx,x,y,w,h,a):
    cx.save(); cx.translate((x+w/2)*Z,(y+h/2)*Z); cx.scale(a,a); cx.translate(-(x+w/2)*Z,-(y+h/2)*Z)
    for g,k in((22,.10),(13,.14),(6,.18)): rr(cx,(x-g*.3)*Z,(y+6-g*.3)*Z,(w+g*.6)*Z,(h+g*.6)*Z,26*Z); cx.set_source_rgba(0,.01,.06,k); cx.fill()
    rr(cx,x*Z,y*Z,w*Z,h*Z,26*Z); cx.set_source(lg(0,y*Z,0,(y+h)*Z,(0,.13,.19,.42,.95),(1,.045,.07,.20,.95))); cx.fill_preserve(); cx.set_source(lg(x*Z,0,(x+w)*Z,0,(0,1,.80,.26),(.5,1,1,1),(1,1,.80,.26))); cx.set_line_width(3.6*Z); cx.stroke()
def tx(cx,s,x,y,tam,c=(1,1,1),der=False): traza(cx,s,(x*Z-(ancho(s,tam*Z) if der else 0)),y*Z,tam*Z); cx.set_source_rgb(*c); cx.fill()
def golpe(F,u,s,x,y,tam,col,ang,d=None):
    if u<0: return
    z=(1+1.7*(1-eo(u/.16)))*(1 if d is None else 1-ss((u-d)/.18)); pon(F,rot(s,tam,col),x*Z,y*Z,z*(1+.05*math.exp(-u*8)*math.sin(u*40)),cl(u/.07),ang)
# ================= DIRECTOR v3: puzle en píxeles =================
import time
RED=int(os.environ.get('RED','0')); MD=os.environ.get('MD','ma')
MIL=['195 COUNTRIES']
CN_=dict(AS='ASIA',EU='EUROPE',AF='AFRICA',NA='NORTH AMERICA',SA='SOUTH AMERICA',OC='OCEANIA')
CON={}; 
class Pat(C.Structure): _fields_=[('b',C.c_void_p*4),('f',C.c_void_p*4),('id',C.c_void_p),('w',C.c_int*4),('half',C.c_double)]
class Pix(C.Structure): _fields_=[('B',cf*9),('g',cf),('x0',cf),('y1',cf),('nx',C.c_int),('ny',C.c_int),('spr',C.c_void_p),('ta',C.c_void_p),('t',cf),('ct',cf),('id',C.c_int)]
L.globo3.argtypes=[C.c_void_p,C.c_void_p,C.c_int,C.c_double,C.c_void_p,C.c_int,dp,C.c_double,C.c_double,C.c_double,fp]+[C.c_int]*7+[up,up]
L.cubos.argtypes=[C.c_int,fp,up,C.c_int,C.c_int,up]
META={}; 
def meta(l):
    if l not in META: META[l]=pickle.load(open(f'{MD}/{l}_m.pkl','rb'))
    return META[l]
GEN=pickle.load(open('gen.pkl','rb'))
@functools.lru_cache(3)
def mun3(w,l):
    m=Mun(); B=pira(f'{MD}/base/{w}.jpg',RED); F=pira(f'{MD}/{l}.jpg',RED) if l else B; I=cv2.imread(f'{MD}/{l}_id.png',0) if l else None
    if l and RED: I=I[::1<<RED,::1<<RED].copy()
    m.on_,m.dim_,m.glow_=[np.zeros(256,np.float32) for _ in range(3)]; m.k_=(B,F,I)
    for i in range(4): m.b[i]=B[i].ctypes.data; m.f[i]=F[i].ctypes.data; m.w[i]=B[i].shape[1]; m.h[i]=B[i].shape[0]
    m.nl=4; m.id=I.ctypes.data if l else None; m.on=m.on_.ctypes.data; m.dim=m.dim_.ctypes.data; m.glow=m.glow_.ctypes.data; m.atm[:]=ATM[w][0]; m.katm=ATM[w][1]; m.gan=dict(moon=.84,pluto=.94,mercury=.98,europa=.80).get(w,1.06); hs=meta(l)['half'] if l else []; m.np=len(hs); m.pt=(Pat*max(1,len(hs)))(); m.kp=[]
    for j,h in enumerate(hs):
        f=pira(f'{MD}/{l}_p{j}.jpg'); g=pira(f'{MD}/{l}_p{j}_b.jpg') if os.path.exists(f'{MD}/{l}_p{j}_b.jpg') else f; q=cv2.imread(f'{MD}/{l}_p{j}_id.png',0); m.kp.append((f,g,q)); m.pt[j].id=q.ctypes.data; m.pt[j].half=h
        for i in range(4): m.pt[j].b[i]=g[i].ctypes.data; m.pt[j].f[i]=f[i].ctypes.data; m.pt[j].w[i]=f[i].shape[1]
    return m
def globo_(F,cam,m,sol,R,px=[]):
    a=(0,0,W,H)
    if cam.al>.3: r=rpx_(cam)*1.13; a=[int(cl(v,0,q)) for v,q in((cam.ox-r,W),(cam.oy-r,H),(cam.ox+r,W),(cam.oy+r,H))]
    MK[:]=0; A=(Pix*max(1,len(px)))(*px)
    if a[0]<a[2] and a[1]<a[3]: L.globo3(C.addressof(m),C.addressof(m.pt),m.np,R,C.addressof(A),len(px),f8(cam.arr),FOCO,cam.ox,cam.oy,f4(sol),SS,W,H,*a,u8(F),u8(MK))
def dire(x,y,B,R): r=np.hypot(x,y); c=r/R; k=np.where(r>1e-9,np.sin(c)/np.maximum(r,1e-9),1/R); return np.stack([x*k,y*k,np.cos(c)],-1)@B.T
def vec(X): return np.asarray(X,float)/np.linalg.norm(X)
def dir_ll(lo,la): return v3(lo,la)
class Pa: # país que aterriza
    def __init__(s,m,lay,R,t1,f,seg):
        s.m=m; s.k=m['k']; s.lay=lay; s.R=R; s.t1=t1; s.f=f; s.t0=t1-f; s.seg=seg; s.a=m['a']; s.id=m['id']; s.cen=np.array(m['cen'],float); s.cara=np.array(m['cara'],float); s.B=np.array(m['B'],float); s._c=None; s.org=None; s.gr=m['a']/(4*math.pi*R*R)
    def cel(s):
        if s._c is None:
            m=s.m; sp=np.ascontiguousarray(m['spr']); ny,nx=sp.shape[:2]; iy,ix=np.nonzero(sp[...,3]); g=m['g']; x=m['x0']+(ix+.5)*g; y=m['y1']-(iy+.5)*g; N=dire(x,y,s.B,s.R); r=np.random.default_rng(sum(map(ord,s.k))+7); n=len(ix); d=np.hypot(ix-nx/2,iy-ny/2); d=d/max(d.max(),1e-6); o=np.clip(.55*d+.45*r.random(n),0,1); ta=np.full((ny,nx),1e9,np.float32); snap=.12 if s.f<.8 else .20; tac=s.t1-snap-(1-o)*s.f*.30; ta[iy,ix]=tac; tsc=s.t0+r.random(n)*s.f*.22; q=Esc(); q.sp,q.ta,q.N,q.col,q.tac,q.tsc,q.n,q.nx,q.ny=sp,np.ascontiguousarray(ta),N,sp[iy,ix,:3].copy(),tac,tsc,n,nx,ny; q.r=r.random((n,6)); q.u=np.stack([(ix-nx/2)/max(nx,ny),(iy-ny/2)/max(nx,ny)],1); q.ct=math.cos(min(3.1,math.hypot(nx,ny)*g/s.R*1.05)); s._c=q
        return s._c
def orden(M,j,ya):
    P=[p for p in M['P'] if p['j']==j]; ad=M['ad']; per={}; hi={}
    for (a,b),n in ad.items(): per[a]=per.get(a,0)+n
    F=set(ya); mac=[p for p in P if not p['mic']]; out=[]; mx=max(p['a'] for p in P)
    for p in P:
        if p['mic']: hi.setdefault(p['h'],[]).append(p)
    c0=vec(sum(np.array(p['cen'])*p['a'] for p in mac))
    while mac:
        def nota(p):
            i=p['id']-1; t=sum(n for (a,b),n in ad.items() if a==i and b in F); return t/max(per.get(i,1),1)*(1.)+.10*(p['a']/mx)**.5 if F else float(np.dot(p['cen'],c0))+.35*(p['a']/mx)**.5
        p=max(mac,key=nota); mac.remove(p); out.append(p); F.add(p['id']-1)
        for q in sorted(hi.get(p['id']-1,[]),key=lambda z:z['a']): out.append(q); F.add(q['id']-1)
    return out
SC={}; EV=[]
RAD={k:v for k,v in RK.items()}
def dur_v(g): return .60 if g<.004 else .80 if g<.02 else 1.05 if g<.08 else 1.35
def plan(s):
    A=Esc(); A.s=s; A.P=[]; A.burst=[]; A.reb=[]; A.hov=[]; A.cont=[]; A.fuera=[]; A.tx=[]; A.fill=[]; w=s['set']; A.w=w; A.seg=[(-9e9 if s['id']=='h1' else s['t0']-1,w,None)]; A.zoom=[]; A.sal=None
    def nseg(t,l): A.seg.append((t,w,l)); return len(A.seg)-1
    R=RK.get(w,6371.); T=4*math.pi*R*R
    for e in s['ev']:
        f,a,t=e['f'],e['a'],e['t']
        if f=='cae':
            if A.seg[-1][2]!=a[0]: nseg(s['t0']-1,a[0])
            m=next(p for p in meta(a[0])['P'] if p['k']==a[1]); p=Pa(m,a[0],R,e['t1'],1.25 if a[1]!='CN' else .95,len(A.seg)-1); A.P.append(p)
        elif f=='lleno0':
            i=nseg(s['t0']-1,a[0]); [A.P.append(Pa(m,a[0],R,s['t0']-5,.5,i)) for m in meta(a[0])['P']]
        elif f=='vacia': A.burst.append((t+.12,len(A.seg)-1)); [setattr(p,'t2',t+.12) for p in A.P if p.seg==len(A.seg)-1 and not hasattr(p,'t2')]; A.fuera.append((t,None))
        elif f in('llena','carrera','peq'):
            l='s_'+a[0] if f=='peq' else a[0]; M=meta(l); ini=t; D=e['fin']-t
            if A.seg[-1][2]!=l: i=nseg(t-.06 if A.burst and A.burst[-1][1]==len(A.seg)-1 else s['t0']-1,l)
            else: i=len(A.seg)-1
            if f=='peq':
                O=[sorted(M['P'],key=lambda p:p['a'])]; O=[O[0][:189]] if a[0]=='mars' else O
            elif f=='llena': j=int(a[1]); O=[orden(M,j,[p['id']-1 for p in M['P'] if p['j']<j])]
            else: O=[orden(M,j,[p['id']-1 for p in M['P'] if p['j']<j]) for j in sorted({p['j'] for p in M['P']})]
            for o in O:
                z=np.array([.22+3.2*math.sqrt(p['a']/T)+(1.1*math.exp(-q/3.) if f=='peq' and a[0]=='pluto' else 0) for q,p in enumerate(o)]) if f!='peq' else np.array([.5+2.4*math.sqrt(p['a']/T)+(3.2*math.exp(-q/3.5) if a[0]=='pluto' else 0) for q,p in enumerate(o)]); c=np.cumsum(z)
                f1=dur_v(o[0]['a']/T); c=(c-c[0])/max(c[-1]-c[0],1e-9)
                for p,q in zip(o,c): g=p['a']/T; A.P.append(Pa(p,l,R,ini+min(.55,f1*.6)+(D-min(.55,f1*.6)-.12)*q,dur_v(g),i))
                j_=o[0]['j']; con=S_CON.get(o[0]['k']); n_=len(o)
                A.cont.append(dict(t=ini,fin=e['fin'],f=f,seg=i,j=None if f=='peq' or l=='y3' else j_,tot=NCON.get(con),con=con if l not in('y3','h') and f!='peq' else None))
            A.fill.append((ini-.3,e['fin'],i))
            if f=='peq': A.zoom.append((ini,e['fin'],i))
        elif f=='g': l=A.seg[-1][2]; m=next(p for p in meta(l)['P'] if p['k']==a[0]); A.P.append(Pa(m,l,R,e['t1'],1.25,len(A.seg)-1)); A.fill.append((e['t1']-1.4,e['t1']+.2,len(A.seg)-1))
        elif f=='final': l=A.seg[-1][2]; m=next(p for p in meta(l)['P'] if p['k']==a[0]); p=Pa(m,l,R,e['t1'],e['t1']-t+.05,len(A.seg)-1); p.org=(1500,560,460); p.final=1; A.P.append(p); A.hov=[(k,x,t+.05) for k,x,_ in A.hov]
        elif f=='queda': A.hov.append(('RU',t+.55,1e9))
        elif f=='rebota': A.reb.append((t-.08,a[0])); A.fuera.append((t+1.7,a[0]))
        elif f=='salen': A.sal=t+.25; A.dsal=s['t1']-t-3.2; A.seg.append((t-.05,'earth','F'))
        elif f=='seis': A.fuera.append((t-.1,None)); [A.fuera.append((t+.45*j,k)) for j,k in enumerate(('RU','CA','CN','US','BR','AU'))]
        elif f=='fuera': A.fuera.append((t,None)); [A.fuera.append((t+.05*j,k)) for j,k in enumerate(['RU','CA','US','CN','BR','AU','IN','AR','KZ','DZ','CD','SA','MX','ID','SD','LY','IR','MN','PE','TD','NE','AO','ML','ZA'])]
        A.tx.append(e)
    if not A.P and w=='earth': pass
    A.P.sort(key=lambda p:p.t1); A.R=R; A.T=T
    for p in A.P:
        if p.t1>s['t0']: EV.append(('imp' if p.gr>.055 or getattr(p,'final',0) else 'tic',round(p.t1,3),round(p.gr,5)))
    for t,_ in A.burst: EV.append(('vac',round(t,3),0))
    for t,k in A.reb: EV.append(('reb',round(t+.85,3),0))
    # --- cámara integrada a 60 i/s
    t0,t1=s['t0']-.02,s['t1']+.3; n=int((t1-t0)*60)+3; A.C=np.zeros((n,3)); A.t0=t0; dt=1/60; X=np.array([1.,0,0]); 
    fst=next((p for p in A.P if p.t1>t0),None); d0=fst.cen if fst is not None else np.array([.94,.0,.2]); lo,la=lonlat(vec(d0)); zl=math.log(2.75 if s['id']!='h1' else 2.6); x=np.array([lo-(24 if s['id']!='h1' else 6),cl(la,-40,40),zl+(.9 if s['id'] not in('h1','a3') else 0)]); v=np.array([14.,0,0]); 
    t1s=np.array([p.t1 for p in A.P]) if A.P else np.zeros(0); W_=np.array([math.sqrt(p.gr) for p in A.P]); CE=np.array([p.cen for p in A.P]) if A.P else np.zeros((0,3)); SG=np.array([p.seg for p in A.P]); GR=np.array([p.gr for p in A.P]); ult=None
    for q in range(n):
        t=t0+q*dt; sg=segi(A,t); al=2.62; om=3.0; tgt=None
        if len(t1s):
            ww=W_*np.exp(-((t-(t1s-.45))/.62)**2)*(SG==sg); sw=ww.sum()
            if sw>.004: c=(CE*ww[:,None]).sum(0); nc=np.linalg.norm(c); tgt=c/nc if nc>.15*sw else ult; ult=tgt; gg=float((ww*W_).sum()/sw); al=2.45+.75*cl(gg*1.6)
        zo=next((z for z in A.zoom if z[2]==sg and t>z[0]-.75),None); zoomed=False
        if zo:
            m=(SG==sg)&(t1s<=t+.45); rf=math.sqrt(max(GR[m].sum() if m.any() else 0,GR[SG==sg].min()*2.)*4); an=2*math.asin(min(1,rf/2)) # radio angular de la mancha
            pl=s['set']=='pluto'; az=cl(an*3.3,.0042 if pl else .16,9)
            if az<2.6: al=az; cc=(CE[m]*GR[m][:,None]).sum(0) if m.any() else CE[SG==sg][0]; tgt=vec(cc) if np.linalg.norm(cc)>0 else np.array([1.,0,0]); om=4.6; zoomed=True
            if t<zo[0]-.1: pass
        l=next((l for l in s['L'] if l['t']-.12<=t<l['t']+l['d']+.1 and l['c'] not in('N','EA')),None)
        if l and not zoomed:
            p=next((p for p in A.P if p.k==l['c'] and p.seg==sg and p.t1<=t and t<getattr(p,'t2',1e9)),None)
            if p is not None and p.m['rc']/R*520>22: tgt=p.cara*.75+p.cen*.25; tgt=vec(tgt); al=cl(al_de(cl(330*R/max(p.m['rc'],1)*.34,380,760)),1.15,2.6); om=4.2
        if s['id']=='h1' and t<1.3: tgt=A.P[0].cen; al=2.55
        if w=='earth': tgt=None; al=2.45 if t<(A.sal or 9e9)+.2 else 2.9; 
        if any(a_['f'] in('astros',) and t>a_['t']-.1 for a_ in s['ev']): al=9.; tgt=None
        if any(a_['f']=='pregunta' and t>a_['t']-.1 for a_ in s['ev']): al=3.1; tgt=None
        if zo and zoomed and q and x[2]>math.log(al)+1.2 and t<zo[0]+.4: om=9.
        if tgt is not None:
            lo,la=lonlat(tgt); dl=(lo+4*math.sin(t*.7)*(not zoomed)-x[0]+180)%360-180; ac0=om*om*cl(dl,-70,70)-2*om*v[0]
            dla=cl(la,-58,58)-x[1]
        else: ac0=2.2*(-13.-v[0]); dla=8-x[1]
        v[0]+=ac0*dt; v[1]+=(om*om*dla-2*om*v[1])*dt; oz=om*.95; v[2]+=(oz*oz*(math.log(al)-x[2])-2*oz*v[2])*dt; x=x+v*dt; A.C[q]=x
    return A
def segi(A,t): return max(0,max([i for i,q in enumerate(A.seg) if q[0]<=t+1e-6] or [0]))
def camq(A,t): i=(t-A.t0)*60; a=int(cl(i,0,len(A.C)-2)); f=cl(i-a); return A.C[a]*(1-f)+A.C[a+1]*f
_D=json.load(open('con.json')); S_CON=_D; NCON={}
for k_,c_ in _D.items(): NCON[c_]=NCON.get(c_,0)+1
for s_ in T_['S']:
    for i_,l_ in enumerate(s_['L']): l_['e1']=s_['L'][i_+1]['t'] if i_+1<len(s_['L']) else s_['t1']
print('plan',end=' ',flush=True)
for s_ in T_['S']:
    if s_['k']=='mapa': SC[s_['id']]=plan(s_)
TX_=(215,842,150) # la Tierra pequeña de donde salen
@functools.lru_cache(1)
def tierra_cel():
    """celdas de cada país en la Tierra (dirección, color)"""
    I=cv2.imread('earth_f_id.png',0); F=cv2.resize(cv2.imread('earth_f.jpg'),(1024,512),interpolation=cv2.INTER_AREA); ks=json.load(open('earth_f.json')); n=112; o={}
    for r in range(n):
        la=90-(r+.5)*180/n; c=max(1,int(2*n*math.cos(rad(la))))
        for q in range(c):
            lo=-180+(q+.5)*360/c; i=I[int((r+.5)/n*I.shape[0]),int((q+.5)/c*I.shape[1])]
            if i: o.setdefault(ks[i-1],[]).append((lo,la,F[int((r+.5)/n*512),int((q+.5)/c*1024)]))
    return {k:(v3(np.array([z[0] for z in v]),np.array([z[1] for z in v])),np.array([z[2] for z in v],np.uint8)) for k,v in o.items()}
def cubos(F,L_):
    if not L_: return
    Q=np.ascontiguousarray(np.concatenate([a for a,_ in L_]),np.float32); c=np.ascontiguousarray(np.concatenate([b for _,b in L_]),np.uint8); L.cubos(len(Q),f4(Q),u8(c),W,H,u8(F))
def esc_px(cam,X): return FOCO/np.linalg.norm(X-cam.P,axis=-1)
def vuelo(p,cam,t,ke):
    q=p.cel(); u=(t-q.tsc)/(q.tac-q.tsc); i=np.flatnonzero((u>0)&(u<1))
    if not len(i): return None
    u=u[i]; al=min(1,cam.al/2.6); gr=p.f>.95; hm=(.34 if gr else .17)*al; k=np.clip((u-.58)/.42,0,1); h=hm*(1-k**1.8)*np.clip(u/.3,0,1)+.004*al; N=q.N[i]; X=N*(1+h)[:,None]; b,vis=cam.pr(X); r=q.r[i]; U=q.u[i]
    if p.org: ox,oy,sz=p.org; A=np.stack([ox*Z+U[:,0]*sz*Z,(oy+14*math.sin(t*2.4))*Z+U[:,1]*sz*Z],1)
    elif getattr(p,'t1',0)<1.3 and p.k=='RU' and p.lay=='h': A=np.stack([(1500+U[:,0]*900)*Z,(-260+U[:,1]*700)*Z],1)
    else: a=r[:,0]*6.283; d=np.sqrt(r[:,1])*TX_[2]*.62*Z; A=np.stack([TX_[0]*Z+np.cos(a)*d,TX_[1]*Z+np.sin(a)*d],1)
    e=np.clip(u/.62,0,1); e=e*e*(3-2*e); D=b-A; M=(A+b)/2+np.stack([D[:,1],-D[:,0]],1)*(-.20+.16*(r[:,2:3]-.5)*2)+(r[:,3:5]-.5)*90*Z; P=A*((1-e)**2)[:,None]+M*(2*e*(1-e))[:,None]+b*(e*e)[:,None]
    s1=p.m['g']/p.R*esc_px(cam,X); s0=np.clip(s1*.42,3.2*Z,13*Z); s=s0+(s1*1.02-s0)*np.clip(u/.6,0,1)**1.4; k2=(1-np.clip(u/.93,0,1))**1.0; Q=np.zeros((len(i),8),np.float32); Q[:,0:2]=P; Q[:,2]=np.minimum(s,120*Z); Q[:,3]=(r[:,2]*9-4.5)*k2; Q[:,4]=(r[:,3]*9-4.5)*k2; Q[:,5]=(r[:,4]*7-3.5)*k2; Q[:,6]=np.clip(u*14,0,1)*np.where(vis|(u<.6),1,.0); Q[:,7]=26*np.exp(-u*5); o=np.argsort(k,kind='stable') if 0 else slice(None); return Q[o],q.col[i][o]
def estalla(A,sg,t,tb,cam):
    """al vaciar: todo salta en píxeles"""
    u=t-tb; o=[]; al=min(1,cam.al/2.6)
    if not 0<=u<1.15: return o
    P=[p for p in A.P if p.seg==sg and p.t1<=tb]
    for p in P:
        if float(p.cen@cam.P)/cam.d<-.25 and p.gr<.05: continue
        q=p.cel(); n=min(q.n,int(14+900*p.gr)); j=np.linspace(0,q.n-1,n).astype(int); r=q.r[j]; d=r[:,0]*.16; w=np.maximum(0,u-d); h=(.9+1.5*r[:,1])*w*(1+.6*w)*al; N=q.N[j]; b,vis=cam.pr(N*(1+h)[:,None]); b=b+(r[:,2:4]-.5)*520*Z*w[:,None]**1.2+np.stack([0*w,260*Z*w*w],1); g=p.m['g']*math.sqrt(q.n/n); s=g/p.R*esc_px(cam,N*(1+h)[:,None])*np.clip(1-w*.55,.2,1); Q=np.zeros((n,8),np.float32); Q[:,:2]=b; Q[:,2]=np.clip(s,2.5*Z,60*Z); Q[:,3:6]=(r[:,3:6]-.5)*16*w[:,None]; Q[:,6]=np.clip((1.1-u)/.35,0,1)*np.where(vis|(h>.3*al),1,0); o.append((Q,q.col[j]))
    return o
def spr2(k,cx,cy,sz,f=None):
    """cubitos de un sprite genérico centrado; f(U,r)->(dx,dy,escala,giro,alfa)"""
    g=GEN[k]; ny,nx=g.shape[:2]; iy,ix=np.nonzero(g[...,3]); m=max(nx,ny); U=np.stack([(ix+.5-nx/2)/m,(iy+.5-ny/2)/m],1); r=np.random.default_rng(sum(map(ord,k))).random((len(ix),6)); Q=np.zeros((len(ix),8),np.float32); Q[:,0]=(cx+U[:,0]*sz)*Z; Q[:,1]=(cy+U[:,1]*sz)*Z; Q[:,2]=sz/m*1.03*Z; Q[:,6]=1
    if f: f(Q,U,r)
    return Q,g[iy,ix,:3]
def ojos2(cx,c,x,y,R,ex,bo,t,mir=None):
    X=v3(*(POS.get(c) or G[c]['c'])); e=np.array([-X[1],X[0],0]); e/=np.linalg.norm(e); n=np.cross(X,e); Q=Fals(); Q.P=X*50; Q.pr=lambda Y:(np.stack([x+(np.asarray(Y)@e)*1000,y-(np.asarray(Y)@n)*1000],-1),None); cx.save(); cx.rectangle(x-2.4*R,y-2.4*R,4.8*R,4.8*R); cx.clip(); cara(cx,Q,c,ex,mir or mira(c,t),bo[0],bo[1],parp(c,t),dict(rpx=R),1.,1+.03*math.sin(t*2.3)+.08*bo[0],1.,.06,(bo[0]*.6,bo[0]*.6)); cx.restore()
def rebote(F,c2,A,t,k,t0,hab,l,LQ):
    u=t-t0
    if not 0<=u<2.15: return False
    cx,cy,sz=960,470,450
    def f(Q,U,r):
        if u<.70:
            e=np.clip((u-r[:,0]*.16)/.50,0,1); e=e*e*(3-2*e); a=r[:,1]*6.283; d=np.sqrt(r[:,2])*TX_[2]*.6; sx,sy=TX_[0]+np.cos(a)*d,TX_[1]+np.sin(a)*d; mx,my=(sx+cx)/2-120+(r[:,3]-.5)*160,(sy+cy)/2-230+(r[:,4]-.5)*160; X,Y=Q[:,0]/Z,Q[:,1]/Z; Q[:,0]=(sx*(1-e)**2+2*mx*e*(1-e)+X*e*e)*Z; Q[:,1]=(sy*(1-e)**2+2*my*e*(1-e)+Y*e*e)*Z; Q[:,2]*=.4+.6*e; Q[:,3:6]=(r[:,1:4]-.5)*10*(1-e)[:,None]; Q[:,6]=np.clip(e*20,0,1)
        elif u<1.45:
            q=u-.70; g=math.sin(cl(q/.15)*math.pi)*1. if q<.15 else 0; y=46*(ss(q/.10) if q<.10 else 1-ss((q-.10)/.18))-34*math.sin(cl((q-.28)/.4)*math.pi); Q[:,1]+=y*Z; Q[:,0]+=(9*math.sin(t*70)*math.exp(-max(0,q-.1)*5) if q>.1 else 0)*Z
        else:
            w=u-1.45; v=(U*1.9+(r[:,:2]-.5)*1.4); Q[:,0]+=v[:,0]*1500*w*Z; Q[:,1]+=(v[:,1]*1100*w-300*w+900*w*w)*Z; Q[:,3:6]=(r[:,2:5]-.5)*22*w; Q[:,2]*=max(.2,1-w*.8); Q[:,6]=cl((.62-w)/.25)
    LQ.append(spr2(k,cx,cy,sz,f)); A._reb=(k,cx,cy,sz,u); return True
def cara_din(p,cam,R):
    """la cara de los grandes se corre hacia la cámara sin salirse de su país"""
    rc=p.m['rc']; X=p.cara
    if rc/R<.10: return X,rc
    c=cam.P/cam.d; an=math.acos(cl(float(X@c),-1,1)); mv=min(an,.50*rc/R)*ss((an-.12)/.5)
    if mv<1e-4: return X,rc
    return slerp(X,c,mv/max(an,1e-6)),rc-mv*R*.80
def fuera_en(A,t):
    o=[]
    for t_,k in sorted(A.fuera,key=lambda z:z[0]):
        if t_>t: break
        o=[] if k is None else o+[(k,t_)] if k not in[z[0] for z in o] else o
    return o
def ring(F,cam,t,g,Rp,LF):
    n=len(LF)
    if not n or cam.al<1.7: return
    r_=1.62; inc=rad(20); sp=min(2*math.pi/n,.42)
    for i,(c,tk) in enumerate(LF):
        a=i*sp+t*.55; x,z=r_*math.cos(a),r_*math.sin(a); yy_=-z*math.sin(inc); z=z*math.cos(inc)
        if (z>0)!=bool(g): continue
        k=FOCO/(1+cam.al-z); e=back((t-tk)/.35); pon(F,bolita2(c),cam.ox+x*k*(1-.35*(1-min(e,1))),cam.oy-(yy_-.02)*k-abs(math.sin(t*5+i*1.7))*16*Z,(.62+.75*(k*(1+cam.al)/FOCO-.55))*max(e,.02)*(1.35 if n<9 else 1.),1. if g else .8)
@functools.lru_cache(60)
def bolita2(c):
    a=bolita(c).copy(); d=a.shape[0]; S=ca.ImageSurface.create_for_data(memoryview(np.ascontiguousarray(a)),ca.FORMAT_ARGB32,d,d); cx=ca.Context(S); r=d/2; cx.set_line_cap(ca.LINE_CAP_ROUND); cx.set_source_rgb(.10,.04,.05); cx.set_line_width(5.2*Z)
    for q in(-1,1): cx.move_to(r+q*r*.60,r*.44); cx.line_to(r+q*r*.14,r*.66); cx.stroke()
    cx.arc(r,r*1.62,r*.22,math.pi*1.12,math.pi*1.88); cx.set_line_width(4.4*Z); cx.stroke(); S.flush(); return np.frombuffer(S.get_data(),np.uint8).reshape(d,d,4).copy()
def cuadro(t):
    s=[x for x in T_['S'] if x['t0']<=t+1e-6][-1]; A=SC[s['id']]; ID=s['id']; q=camq(A,t); sg=segi(A,t); _,w,lay=A.seg[sg]; R=RK[w]; sh=0
    for p in A.P:
        x=t-p.t1
        if 0<x<.5: sh+=(30 if getattr(p,'final',0) else 24 if p.gr>.1 else 13 if p.gr>.03 else 2.2*(p.gr*30)**.5)*(1-x/.5)**2
    for t0,_ in A.reb:
        if 0<t-t0-.78<.4: sh+=16*(1-(t-t0-.78)/.4)**2
    for tb,_ in A.burst:
        if 0<t-tb<.5: sh+=16*(1-(t-tb)/.5)**2
    sh=min(sh,36); cam=Cam(q[0],cl(q[1],-70,70),math.exp(q[2]),0,0,sh*math.sin(t*83),sh*math.cos(t*71)); al=cam.al; sol=v3(q[0]-38,q[1]*.4+16).astype(np.float32); Rp=rpx_(cam); u0=t-s['t0']; ju=min(1,al/2.6)
    l=next((x for x in s['L'][::-1] if x['t']-.14<=t),None); hab=l if l and t<l['t']+l['d']+.30 and l['c']!='N' else None; hc=hab['c'] if hab else None; F=espacio(cam,t); A._reb=None; ev={}
    for e in A.tx:
        if e['t']<=t+1e-6: ev[e['f']]=e
    ast=s5((t-ev['astros']['t']+.1)/.6) if 'astros' in ev else 0.
    den=[p for p in A.P if p.seg==sg and p.t1<=t and t<getattr(p,'t2',1e9)]; vue=[p for p in A.P if p.seg==sg and p.t0<=t<p.t1]; LF=fuera_en(A,t) if ast<.02 else []
    if ID=='t1': saturno(F,t,ss(u0/.6)*(1-ss((al-2.6)/2)))
    ring(F,cam,t,0,Rp,LF); LQ=[]; dm=0.
    hp=next((p for p in den if p.k==hc and p.m['rc']/R*Rp>20*Z),None) if hab and hc!='EA' else None
    if w=='earth':
        m=mun('earth','earth_f' if lay=='F' else None); m.on_[:]=0
        if lay=='F':
            Tc=tierra_cel()
            for j,k in enumerate(m.ks):
                r=np.random.default_rng(j*3+1); ts=A.sal+.1+A.dsal*r.random()**1.25; m.on_[j+1]=t<ts; u=t-ts
                if 0<=u<1.0 and k in Tc:
                    N,co=Tc[k]; 
                    if float(N.mean(0)@cam.P)<-.3: continue
                    rr_=r.random((len(N),6)); h=(.2+1.9*rr_[:,0])*u*(1+1.6*u); b,vis=cam.pr(N*(1+h)[:,None]); b=b+(rr_[:,1:3]-.5)*300*Z*u; Q=np.zeros((len(N),8),np.float32); Q[:,:2]=b; Q[:,2]=np.clip(math.pi/112*esc_px(cam,N*(1+h)[:,None])*(1-.3*u),3*Z,40*Z); Q[:,3:6]=(rr_[:,3:6]-.5)*14*u; Q[:,6]=np.clip((1-u)/.3,0,1)*np.where(vis|(h>.25),1,0); LQ.append((Q,co))
        globo(F,cam,m,sol)
    elif ast<.97:
        m=mun3(w,lay); m.on_[:]=0; m.dim_[:]=0; m.glow_[:]=0
        for p in den: x=t-p.t1; m.on_[p.id]=1; m.glow_[p.id]=(1.15 if p.gr>.004 else .7)*math.exp(-x*5.) if x<1.5 else 0
        if hp is not None: dm=ss((t-hab['t']+.12)/.25)*(1-ss((t-hab['t']-hab['d']-.05)/.25)); m.dim_[1:]=dm*.62; m.dim_[hp.id]=0; m.glow_[hp.id]=max(m.glow_[hp.id],.07*dm)
        px=[]
        for p in vue:
            c=p.cel()
            if t>c.tac.min(): z=Pix(); z.B[:]=p.B.astype(np.float32).ravel(); z.g,z.x0,z.y1=p.m['g'],p.m['x0'],p.m['y1']; z.nx,z.ny=c.nx,c.ny; z.spr=c.sp.ctypes.data; 
            else: continue
            ta=(c.ta-t).astype(np.float32); p._ta=ta; z.ta=ta.ctypes.data; z.t=0.; z.ct=c.ct; z.id=p.id; px.append(z)
        globo_(F,cam,m,sol,R,px)
    else: MK[:]=0
    if hp is not None and dm>0: halo(F,(MK==hp.id).astype(np.uint8)*255,(120,225,255),.8*dm)
    for tb,sb in A.burst: LQ+=estalla(A,sb,t,tb,cam)
    # la Tierra pequeña, de donde salen
    ke=0.
    for a,b,_ in A.fill: ke=max(ke,ss((t-a+.25)/.35)*(1-ss((t-b-.15)/.35)))
    for t0,_ in A.reb: ke=max(ke,ss((t-t0+.35)/.35)*(1-ss((t-t0-1.0)/.35)))
    if ID=='h1' or w=='earth': ke=0
    if ke>.02:
        me=mini_t(); me.on_[:]=0; fu={p.k for p in den}|{p.k for p in vue if t>p.t0+p.f*.2}
        for j,k in enumerate(me.ks): me.on_[j+1]=k not in fu
        RT=TX_[2]*ke; cam2=Cam(20+t*16,14,al_de(RT)); cam2.ox,cam2.oy=TX_[0]*Z,(TX_[1]+(1-ke)*200)*Z; globo(F,cam2,me,v3(20+t*16-38,20).astype(np.float32),False)
        if hc=='EA' and ke>.5: S_,c_=lienzo(); q_=back((t-hab['t']+.12)/.25)*(1-ss((t-hab['t']-hab['d']-.1)/.2)); ojos2(c_,'EA',TX_[0]*Z,(TX_[1]-6)*Z,max(.1,66*q_)*Z,EX[MAPE[hab['e']]],boca(hab,t),t); mezcla(F,S_)
    S,cx=lienzo(); S2,c2=lienzo(); caras=[]
    for p in sorted(den,key=lambda p:(p is not hp,-p.m['rc']))[:70]:
        X,rc_=cara_din(p,cam,R); d_=cam.P-X; r=rc_/R*FOCO/np.linalg.norm(d_)*1.02*(1. if al<.6 else .98)
        if p is hp: r=max(r*1.12,40*Z)
        r=min(r,215*Z)
        if r<15*Z or len(caras)>21: continue
        if float(X@cam.P)/cam.d<1/cam.d+.06*ju: continue
        x=t-p.t1; ab=cl((x-.03)/.16); nv_=float(X@d_)/np.linalg.norm(d_); ab*=cl((nv_-.44)/.14) if al>.6 else 1; ha=p is hp; bo=boca(hab,t) if ha else (.55*math.exp(-x*2.6)*abs(math.cos(x*9)) if x<1.2 else 0.,.5); e=EX[MAPE[hab['e']]] if ha else EX['alucina'] if x<.35 else EX['feliz'] if x<1.8 else EX[('feliz','listo','meh','feliz','duda','listo')[sum(map(ord,p.k))%6]]
        if ab<=0: caras.append(0); continue
        a=1-(.5*dm if dm and not ha else 0); Y=carap(cx,cam,X,.002*ju,r,p.k,e,mira(p.k,t),bo,parp(p.k,t) if x>.4 else 1-ab,a*ab,(1+.35*math.exp(-x*7)*math.cos(x*22) if x<1 else 1.+.02*math.sin(t*2.2+ord(p.k[0])))+.1*bo[0],(bo[0]*.6,bo[0]*.6)); caras.append(1)
        if Y is not None and ha and hab['e'] in('cry','sad'): lagr(cx,Y[0],Y[1],r*1.2,t)
    if hc=='EA' and w=='earth': N=v3(q[0],q[1]-2); carap(cx,cam,N,.01,215*Z,'EA',EX[MAPE[hab['e']]],mira('EA',t),boca(hab,t),parp('EA',t),back((t-hab['t']+.14)/.25)*(1-ss((t-hab['t']-hab['d']-.1)/.2)),1+.03*math.sin(t*2.2))
    if ID=='h1' and t<1.02 and ast<=0: carap(cx,cam,v3(q[0]-1,q[1]-14),0,185*Z,'LU',EX['miedo'],(.15,-1.),(.55+.25*math.sin(t*26),.7),0)
    # golpes
    if al>.05:
        for p in A.P:
            x=t-p.t1
            if 0<x<1.3 and p.seg==sg and p.t1>s['t0']-.1 and float(p.cen@cam.P)/cam.d>1/cam.d-.02:
                X,_=cam.p1(p.cen); g=cl((p.gr*12)**.5,.5,2.2)
                if p.gr>.018 or getattr(p,'final',0): al>.8 and onda3(cx,cam,p.cen,x/.9,min(85,deg(p.m['L']/R*.72))); polvo(cx,*X,x/1.05,int(16+12*g),3); chispas(c2,*X,x/.6,int(18+12*g),5,((1,1,1),(1,.9,.5),(1,.75,.2)),150+140*g)
                elif x<.38 and p.m['rc']/R*Rp>6*Z: onda(c2,*X,x*2.,30,(1,1,.85),1,1.)
    mezcla(F,S)
    for p in vue:
        z=vuelo(p,cam,t,ke)
        if z: LQ.append(z)
    rb=None
    for t0,k in A.reb:
        if rebote(F,c2,A,t,k,t0,hab,l,LQ): rb=A._reb
    hv=next((h for h in A.hov if h[1]<=t<h[2]),None)
    if hv:
        u=t-hv[1]; e=eo(u/.6); 
        def f(Q,U,r): e_=np.clip((u-r[:,0]*.3)/.55,0,1); e_=1-(1-e_)**3; Q[:,0]+=(r[:,1]-.2)*900*(1-e_)*Z; Q[:,1]+=(r[:,2]-.5)*700*(1-e_)*Z; Q[:,3:6]=(r[:,3:6]-.5)*9*(1-e_)[:,None]; Q[:,6]=np.clip(e_*6,0,1)
        LQ.append(spr2(hv[0],1500,560+14*math.sin(t*2.4),460,f))
    cubos(F,LQ)
    ring(F,cam,t,1,Rp,LF)
    if ast>0:
        D=[('pluto',1188.3),('europa',1560.8),('moon',1737.4),('mercury',2439.7),('titan',2574.7),('mars',3389.5)]; x=70; g=26; k=(1920-140-g*5)/sum(2*r for _,r in D); X=[]
        for i,(w_,r) in enumerate(D): u=t-ev['astros']['t']+.05-i*.12; z=back(u/.35) if u>0 else 0; r_=r*k; X.append((w_,x+r_,560,r_*z,30*t+i*40)); x+=2*r_+g
        globitos(F,t,X)
    F[:]=cv2.add(F,cv2.convertScaleAbs(rayos(t),alpha=.72*(1 if al>1.5 else .4))); brillo_(F)
    if ast>0:
        for (w_,x,y,r,_) in X:
            if r>3: placa(c2,{'moon':'MOON'}.get(w_,NM[w_]),x*Z,(560+max(r,60)+44)*Z,min(1,r/60),26)
    # caras de los que rebotan o esperan
    if rb and rb[4]>.42 and rb[4]<1.6:
        k,x,y,sz,u=rb; hb=hc==k; q_=u-.70; dy=0 if q_<0 else 46*(ss(q_/.10) if q_<.10 else 1-ss((q_-.10)/.18))-34*math.sin(cl((q_-.28)/.4)*math.pi) if u<1.45 else -20; ojos2(c2,k,x*Z,(y+dy)*Z,84*Z*back((u-.42)/.2)*(1-ss((u-1.45)/.15)),EX['feliz' if u<.72 else 'dientes' if u<.95 else 'triste'],boca(hab,t) if hb else (.6 if .72<u<1.2 else .1,.5),t)
    if hv: ojos2(c2,hv[0],1500*Z,(560+14*math.sin(t*2.4))*Z,92*Z*back((t-hv[1]-.45)/.3) if t>hv[1]+.45 else .1,EX[MAPE[hab['e']]] if hc==hv[0] else EX['duda'],boca(hab,t) if hc==hv[0] else (0.,.5),t,(-.6,.1) if hc!=hv[0] else None)
    # interfaz
    if hab and hp is None and hc!='EA' and not(rb and rb[0]==hc) and not(hv and hv[0]==hc) and not(ID=='h1' and hc in('RU','CA','CN')) and 'final' not in ev: invitado(c2,hab,t)
    ic=None; pre=0 if ID in('h1','h2') else 1
    if pre and u0>.35 and 'pregunta' not in ev: lle=sum(p.a for p in den)/A.T; ic=panel(c2,F,w,t,u0-.35,0,len(den),lle,t-(A.fill[0][0]) if A.fill and ID!='a3' else u0)
    mezcla(F,S2)
    if ic: pon(F,esfe(w,int(46*Z)),ic[0],ic[1],ic[2]/int(46*Z))
    F=cv2.multiply(F,VIG,scale=1/255); letras(F,A,t,s,l,den,ev,LF); return F
@functools.lru_cache(1)
def mini_t(): return _mun('earth','earth_f',2)
def letras(F,A,t,s,l,den,ev,LF):
    X=1610; ID=s['id']; u_=lambda f:t-ev[f]['t'] if f in ev else -1
    def fin(f,mx): # duración: hasta el siguiente acto que ocupa el mismo sitio
        e=ev[f]; n=[z['t'] for z in A.tx if z['t']>e['t']+.05 and z['f'] in OCUPA]; return min([mx]+[z-e['t'] for z in n])
    OCUPA=('cuenta','record','total','pct','lleno','noentra','cien','fuera','seis','hueco','queda','vs','vacia','final','rebota','area')
    act=max([ev[f]['t'] for f in OCUPA if f in ev and f not in('rebota','area') and (f=='vacia' or t<ev[f]['t']+fin(f,3.2))] or [-9])
    if u_('area')>=0 and u_('area')<2.6 and ID!='a3':
        f=min(2.6,fin('area',2.6)); u=u_('area'); texto(F,u-.10,NM[A.w],960,980,130,'blanco',f-.1); numero(F,u-.7,AM[A.w],960,868,64,'oro',suf=' M km²',dur=.8,d=f-.7)
    if u_('pct')>=0 and u_('pct')<4: f=fin('pct',2.9); numero(F,u_('pct')-.3,45,X,250,220,'oro',suf='%',dur=1.,d=f-.3); texto(F,u_('pct')-1.1,'OF THE MOON',X-10,410,68,'blanco',f-1.1)
    if ID=='h1' and t>1.02 and t<1.02+2.2: golpe(F,t-1.02,'RUSSIA',330,200,150,'oro',-.05,2.1); golpe(F,t-1.22,'ON THE MOON',330,330,80,'blanco',-.05,1.9)
    if u_('lleno')>=0: f=fin('lleno',2.6); golpe(F,u_('lleno')-1.25,'FULL!',X-20,230,190,'rojo',-.07,f-1.25)
    for t0,k in A.reb:
        u=t-t0-.78
        if 0<u<1.5: golpe(F,u,'NO ROOM!',960,205,150,'rojo',-.05,1.35)
    if 'noentra' in ev and u_('noentra')<3.4:
        u=u_('noentra'); f=fin('noentra',3.2); barras(F,u,f,'RUSSIA NEEDS',17.1,'SPACE LEFT',11.8)
    if 'hueco' in ev: u=u_('hueco'); barras(F,u,max(3.4,l['d'] if l else 0)+.2 if 'final' not in ev else 0,'SPACE LEFT',28.0,'RUSSIA NEEDS',17.1,1)
    if 'vs' in ev and u_('vs')<4:
        u=u_('vs'); f=fin('vs',3.6); texto(F,u-.05,'10 GIANTS',560,975,112,'rojo',f); texto(F,u-.5,'VS',960,975,76,'blanco',f-.5); texto(F,u-1.4,'189 SMALL',1370,975,112,'verde',f-1.4)
    if 'regla1' in ev and u_('regla1')<4: texto(F,u_('regla1')-.6,'REAL SIZE',960,130,120,'oro',fin2(ev,'regla1','regla2',4)-.6)
    if 'regla2' in ev: texto(F,u_('regla2')-.4,'NEW BORDERS',540,130,96,'oro',5.); texto(F,u_('regla2')-3.0,'SAME AREA',1400,130,96,'verde',2.4)
    if ID=='h2' and A.sal and A.sal<t and 'regla1' not in ev: n=195-int(195*cl((t-A.sal-.1)/A.dsal)**.8); pon(F,rot(f'{n}',170),1625*Z,230*Z,1+.03*math.sin(t*22)*(0<n<195)); texto(F,t-A.sal,'STILL HOME',1615,370,56,'blanco')
    if 'astros' in ev: texto(F,u_('astros')-.1,'WHICH ONE',960,120,96,'blanco',None); texto(F,u_('astros')-.45,'HOLDS EVERYONE?',960,238,128,'oro',None,-.015)
    if 'cuenta' in ev and u_('cuenta')<4 and t<ev['cuenta']['t']+fin('cuenta',3.2): n,m=map(int,ev['cuenta']['a']); u=u_('cuenta'); f=fin('cuenta',3.0); golpe(F,u-.02,f'{n}/{m}' if m!=n or m in(12,47,45,54,23) else f'{n}',X-10,220,175,'verde' if n==m else 'oro',-.03,f); texto(F,u-.3,'ALL FIT!' if n==m and m in(12,47,45,54,23) else 'COUNTRIES FIT',X-10,370,66,'blanco',f-.3)
    if 'record' in ev and u_('record')<4 and t<ev['record']['t']+fin('record',3.4): u=u_('record'); f=fin('record',3.4); golpe(F,u-.02,ev['record']['a'][0],X-10,235,230,'oro',-.04,f); texto(F,u-.3,'NEW RECORD!' if A.w!='pluto' else 'THE RECORD',X-10,405,70,'verde',f-.3)
    if 'total' in ev and u_('total')<5 and t<ev['total']['t']+fin('total',4.6): 
        u=u_('total'); f=fin('total',4.6); n=ev['total']['a'][0]; golpe(F,u-.02,n+('/195' if n=='195' else ''),X-30 if n!='195' else 960,235 if n!='195' else 190,220,'oro',-.03,f); texto(F,u-.35,'EVERYONE FITS!' if n=='195' else 'COUNTRIES',X-30 if n!='195' else 960,400 if n!='195' else 350,72,'verde' if n=='195' else 'blanco',f-.35)
        if n=='195' and u<3.4: S,cx=lienzo(); confeti(cx,960*Z,430*Z,u); mezcla(F,S)
    if 'cien' in ev and u_('cien')<3.4: u=u_('cien'); numero(F,u-1.2,21,960,960,130,'verde',suf='% OF PLUTO',dur=.7,d=2.1)
    if 'fuera' in ev and u_('fuera')<4: f=fin('fuera',3.); golpe(F,u_('fuera')-.1,'24 OUT',X-10,220,160,'rojo',-.04,f)
    if 'seis' in ev and u_('seis')<5: f=fin('seis',4.4); golpe(F,u_('seis')-.05,'6 OUT',X-10,220,170,'rojo',-.04,f)
    if 'queda' in ev and u_('queda')<3.2: golpe(F,u_('queda')-.05,'1 LEFT',700,170,170,'rojo',-.03,2.6)
    if 'pregunta' in ev: u=u_('pregunta'); texto(F,u-.05,'WHICH WORLD WOULD',960,120,92,'blanco',None); texto(F,u-.40,'YOUR COUNTRY PICK?',960,240,128,'oro',None,-.015); [(lambda z,i,n_:z>0 and pon(F,esfe(n_,int(84*Z)),(330+i*252)*Z,(930+10*math.sin(t*2+i))*Z,z))(back((u-.6-i*.10)/.3) if u>.6+i*.10 else 0,i,n_) for i,n_ in enumerate(('pluto','europa','moon','mercury','titan','mars'))]
    # contador vivo
    C_=[c for c in A.cont if c['t']<=t]
    if C_ and act<C_[-1]['t'] and ID!='h1' and 'final' not in ev and 'pregunta' not in ev:
        sg=C_[-1]['seg']; Cs=[c for c in C_ if c['seg']==sg]; car=len(Cs)>1 and Cs[0]['f']=='carrera'; u=t-C_[-1]['t']; q=[t-p.t1 for p in den if t-p.t1<.25]; z=1+.10*(max([math.exp(-x*16) for x in q]) if q else 0); 
        if segi(A,t)==sg and u>0:
            if car:
                for i,c in enumerate(Cs):
                    n=len([p for p in den if p.m['j']==c['j']]); e=back((u-i*.12)/.3) if u>i*.12 else 0; pon(F,rot(f"{n}/{c['tot']}",92,'verde' if n==c['tot'] else 'oro'),1700*Z,(130+i*150)*Z,max(e,.03)*(1.12 if n==c['tot'] else 1)); pon(F,rot(CN_[c['con']],44,'blanco'),1700*Z,(202+i*150)*Z,max(e,.03))
            else:
                c=C_[-1]; n=len([p for p in den if c['j'] is None or p.m['j']==c['j']]); pon(F,rot(f'{n}',200),X*Z,215*Z,max(.03,back(u/.3))*z); texto(F,u-.05,f"{CN_[c['con']]}: {c['tot']}" if c['con'] else 'COUNTRIES IN',X-10,365,min(64,560/ancho(f"{CN_[c['con']]}: {c['tot']}" if c['con'] else 'COUNTRIES IN',1.)),'blanco'); (c['con'] is None) and texto(F,u-.05,'SMALLEST FIRST' if c['f']=='peq' else 'BIGGEST FIRST',X-10,440,44,'hielo')
def fin2(ev,a,b,mx): return min(mx,ev[b]['t']-ev[a]['t']) if b in ev else mx
def barras(F,u,f,n1,v1,n2,v2,bien=0):
    a=back((u-.1)/.3)*(1-ss((u-f+.2)/.2)) if u>.1 else 0
    if a<=.03: return
    S,cx=lienzo(); mx=max(v1,v2); caja(cx,480,850,960,196,a)
    for i,(n,v) in enumerate(((n1,v1),(n2,v2))): e=eo((u-.35-i*.7)/.8); y=914+i*86; c=((0,.36,.89,.55),(1,.75,.95,.35)) if n[:5]=='SPACE' else ((0,1,.55,.25),(1,1,.30,.20)); tx(cx,n,516,y,36); barra(cx,850,y-34,430,44,v/mx*e,c); tx(cx,f'{v*e:.1f} M',1404,y+3,40,(1,.80,.26),True)
    cx.restore(); mezcla(F,S)
