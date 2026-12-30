# escenas de mapa: astro desplegado (igual área) con países a tamaño real. 1920x1080
import json,math,functools,re,numpy as np,cv2,skia,cairocffi as ca
import dib
from dib import cara,rotulo,EM,tex as btex,ancho,traza,rr,cl,ss,eo,mue
W,H=1920,1080;dib.W,dib.H=W,H
D=json.load(open('datos.json'));PZ=D['pz'];PK=D['pk'];T=json.load(open('tl.json'));SM={s['id']:s for s in T['S']}
MW,MH=1560,821;MX,MY=960,566
AST=dict(moon=('THE MOON',37.9),pluto=('PLUTO',17.7),mercury=('MERCURY',74.8),titan=('TITAN',83.3),mars=('MARS',144.4),venus=('VENUS',460.2))
OR=sorted(PZ,key=lambda k:-PZ[k]['a']);PAIS=[k for k in OR if k not in('US2','GL')]
LIN=skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)
bz=lambda x:(lambda x:1+2.2*(x-1)**3+1.2*(x-1)**2)(cl(x))
lerp=lambda a,b,f:a+(b-a)*f
@functools.lru_cache(260)
def spr(k):
    a=cv2.imread(f'pz/{k}.png',cv2.IMREAD_UNCHANGED).astype(np.float32);a[...,:3]*=a[...,3:]/255;a=np.ascontiguousarray(a.round().astype(np.uint8));return skia.Image.fromarray(a,colorType=skia.kBGRA_8888_ColorType,copy=True).withDefaultMipmaps()
@functools.lru_cache(260)
def color(k):
    a=cv2.imread(f'pz/{k}.png',cv2.IMREAD_UNCHANGED);p=PZ[k];x,y=int((p['cara'][0]-p['b'][0])*p['e']),int((p['b'][3]-p['cara'][1])*p['e']);r=max(2,int(p['rc']*p['e']*.5));q=a[max(0,y-r):y+r+1,max(0,x-r):x+r+1];q=q[q[...,3]>200][:,:3]
    if len(q)==0:return (.8,.8,.8)
    m=np.median(q,0)/255*.66+.30;return tuple(float(v) for v in m[::-1])
@functools.lru_cache(12)
def img(n):
    a=cv2.imread(f'as/{n}.jpg');return skia.Image.fromarray(np.dstack([a,np.full(a.shape[:2],255,np.uint8)]),colorType=skia.kBGRA_8888_ColorType,copy=True).withDefaultMipmaps()
@functools.lru_cache(12)
def eqr(n):return cv2.imread(f'as/{n}_eq.jpg')
@functools.lru_cache(300)
def fli(k):
    k={'US2':'us'}.get(k,k.lower());a=cv2.imread(f'fl/{k}.png');h=72;a=cv2.resize(a,(int(a.shape[1]*h/a.shape[0]),h),interpolation=cv2.INTER_AREA);return skia.Image.fromarray(np.dstack([a,np.full(a.shape[:2],255,np.uint8)]),colorType=skia.kBGRA_8888_ColorType,copy=True).withDefaultMipmaps()
def pin(c,a=1.,w=0,blur=0,bm=None):
    p=skia.Paint(AntiAlias=True);c=c.lstrip('#');p.setColor(skia.Color(int(c[:2],16),int(c[2:4],16),int(c[4:],16),int(255*cl(a))))
    if w:p.setStyle(skia.Paint.kStroke_Style);p.setStrokeWidth(w);p.setStrokeJoin(skia.Paint.kRound_Join);p.setStrokeCap(skia.Paint.kRound_Cap)
    if blur:p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,blur))
    if bm:p.setBlendMode(bm)
    return p
# ---------- cielo
def _ciel():
    r=np.random.default_rng(2);a=np.zeros((H+80,W+160,3),np.float32);yy,xx=np.mgrid[0:H+80,0:W+160].astype(np.float32);a[:]=np.array([74,34,16])
    for (x,y,s,c) in((960,560,760,(74,44,14)),(300,200,420,(26,14,4)),(1700,900,420,(26,14,4))):a+=np.exp(-((xx-x)**2+(yy-y)**2)/(2*s*s))[...,None]*np.array(c,np.float32)*.8
    for i in range(420):
        x,y=int(r.random()*(W+158)),int(r.random()*(H+78));v=r.random()**3*230+20;a[y,x]+=v
        if v>150:a[y-1:y+2,x-1:x+2]+=v*.35
    a=cv2.GaussianBlur(a,(0,0),.7);a=np.clip(a,0,255).astype(np.uint8);return skia.Image.fromarray(np.dstack([a,np.full(a.shape[:2],255,np.uint8)]),colorType=skia.kBGRA_8888_ColorType,copy=True)
CIE=None
def cielo(c,t):
    global CIE
    if CIE is None:CIE=_ciel()
    c.drawImage(CIE,-80+50*math.sin(t*.05),-40+24*math.cos(t*.043))
    for i in range(40):
        x,y=(i*487.3)%W,(i*271.7)%H;a=.5+.5*math.sin(t*2.3+i*1.7);c.drawCircle(x,y,1.6+a*1.3,pin('#ffffff',.75*a))
def globo(F,n,x,y,R,rot,luz=(-.45,.5,.74),inc=.2,al=1.,plano=0):
    """esfera con textura equirectangular sobre F (BGR float 0-1)"""
    R=int(R);
    if R<4:return
    d=2*R+4;g=(np.arange(d,dtype=np.float32)-R-1.5)/R;u,v=np.meshgrid(g,-g);q=u*u+v*v;w=np.sqrt(np.maximum(0,1-q));co,si=math.cos(inc),math.sin(inc);Y=v*co+w*si;Z=w*co-v*si;la=np.arcsin(np.clip(Y,-1,1));lo=np.arctan2(u,Z)+rot;E=eqr(n);h,wd=E.shape[:2];mx=((lo/(2*math.pi)+.5)%1*wd).astype(np.float32);my=((.5-la/math.pi)*h).astype(np.float32);C=cv2.remap(E,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP).astype(np.float32)/255
    nl=u*luz[0]+v*luz[1]+w*luz[2];C=C*(np.clip(.62+.48*np.clip(nl+.15,0,1),0,1.1) if plano else np.clip(.22+1.05*np.clip(nl+.15,0,1),0,1.25))[...,None];C+=(np.clip(1-w,0,1)**3*.5*np.clip(nl+.5,0,1))[...,None]*np.array([1.,.8,.6],np.float32);a=(np.clip((1-np.sqrt(q))*R+.5,0,1)*al)[...,None]
    X0,Y0=int(x-R-1.5),int(y-R-1.5);a0,b0,a1,b1=max(0,X0),max(0,Y0),min(W,X0+d),min(H,Y0+d)
    if a0>=a1 or b0>=b1:return
    if plano:
        S_=skia.Surface(F,colorType=skia.kBGRA_8888_ColorType);S_.getCanvas().drawCircle(x,y,R*1.06,pin('#7fb8f0',.55,blur=R*.13));del S_
    s=(slice(b0-Y0,b1-Y0),slice(a0-X0,a1-X0));Q=F[b0:b1,a0:a1].astype(np.float32);Q[...,:3]=Q[...,:3]*(1-a[s])+np.clip(C[s],0,1)*255*a[s];F[b0:b1,a0:a1]=Q.astype(np.uint8)
    if plano:S_=skia.Surface(F,colorType=skia.kBGRA_8888_ColorType);S_.getCanvas().drawCircle(x,y,R-1,pin('#15202e',1,w=max(4,R*.02)));del S_
# ---------- programa de cada escena
class Inst:
    __slots__=('k','t0','t1','q','x','y','mo','to','ini','gir','mv')
    def __init__(s,k,t0,t1,q,x,y,mo='cae',to=1e9,ini=None):s.k,s.t0,s.t1,s.q,s.x,s.y,s.mo,s.to,s.ini,s.gir,s.mv=k,t0,t1,q,x,y,mo,to,ini,None,None
hh=lambda k:sum(ord(ch)*(7+31*j) for j,ch in enumerate(str(k)))*2654435761%1000003
def prog(s):
    P=[];pk=s['set'];ev=[];fil=[l['fx'].split(':')[1] for l in s['L'] if l['fx'].startswith('llena:')];usado=0;dent={}
    base=fil[0] if fil else None
    def pose(k,n):
        o=PK[n]['pos'];return o.get(k)
    def ultimo(k):
        for i in reversed(P):
            if i.k==k and i.to>1e8:return i
    for l in s['L']:
        f=l['fx'];t=l['t'];d=l['d'];k,_,a=f.partition(':');fi=t+d;n=fil[min(usado,len(fil)-1)] if fil else None
        if k=='cae':
            te=t+max(.55,min(d*.85,d-.1)) if l['c']=='RU' and l['d']>1 else fi+.05;te=max(te,t+.6);p=pose(a,n) if n and s['id'] not in('h1','m1','p1') else None;p=p or (0,0,0);P.append(Inst(a,te-.62,te,*p));ev.append(('imp',te,1.3))
        elif k=='pon':p=pose(a,n) or (0,0,0);te=t+min(.7,d*.6);P.append(Inst(a,te-.5,te,*p));ev.append(('imp',te,1.))
        elif k=='luna0':te=t+max(1.2,d*.62);P.append(Inst('RU',t-.02,te,0,0,0));P[-1].ini=1;ev.append(('imp',te,1.5))
        elif k=='solo':te=t+min(.7,d*.6);P.append(Inst('CA',te-.5,te,0,-560,0));ev.append(('imp',te,1.1))
        elif k=='choca':te=t+min(.9,d*.6);P.append(Inst('BR',te-.5,te,0,1500,-300));ev.append(('imp',te,1.2))
        elif k=='nosolapa':
            for c,p in(('CA',(48,-1249.8,1018.5)),('BR',(-78,1366.,-620.3))):
                i=ultimo(c);i.mv=(t+1.0,t+1.9,*p)
            ev.append(('imp',t+1.85,.9))
        elif k=='combo2':
            for i in P:
                if i.to>1e8:i.to=t-.25 if i.k=='CA' else t+.15
            for c,w in(('BR',.45),('AU',.75)):te=t+d*w+.2;P.append(Inst(c,te-.5,te,*pose(c,n)));ev.append(('imp',te,1.))
        elif k=='pon6':
            for i,c in enumerate(('CA','BR','AU','IN','AR','KZ','CN','US')):
                p=pose(c,n)
                if p and not ultimo(c):te=t+.35+i*.32;P.append(Inst(c,te-.45,te,*p));ev.append(('imp',te,.7))
        elif k=='llena':
            o=PK[a]['pos'];q=[c for c in OR if c in o and not ultimo(c)];q=q[::-1] if a=='moon_small' else q;N=len(q)
            ini=t+.1 if a in('moon_small','venus') else t+d*.6;fin=fi+l['po']-.45
            for i in range(N):
                u=(i+1)/N;w=u**.62 if a!='moon_small' else (1-(1-u)**.62) ;te=ini+(fin-ini)*w;P.append(Inst(q[i],te-.34,te,*o[q[i]],'pop'));ev.append(('tic',te,PZ[q[i]]['L']))
            usado+=1
            if a=='venus':
                for i in P:
                    if i.k=='VA':i.t0,i.t1=next((m['t']+.1,m['t']+.7) for m in s['L'] if m['id']=='v1_10');
        elif k in('vacia','fuera'):
            for i in P:
                if i.to>1e8 and (k=='vacia' or i.k==a):i.to=t+(.15 if k=='fuera' else .35+(hh(i.k)%97)/97*.5)
        elif k=='gira':
            i=ultimo(a);i.gir=t+.7
        elif k=='venuslleno':
            for c in OR:
                if c in PK['venus']['pos']:P.append(Inst(c,-9,-8,*PK['venus']['pos'][c],'pop'))
        elif k=='alaska':ev.append(('ala',t,0))
    if s['id']=='p1':
        for i in P:
            if i.k=='RU':i.to=next(l['t'] for l in s['L'] if l['fx'].startswith('llena'))+.3
    return P,ev
PG={s['id']:prog(s) for s in T['S'] if s['k']=='mapa'}
def km(s):
    global MW
    n=dict(final='venus').get(s['set'],s['set']);A=AST[n][1]*1e6;MW=1066 if n=='moon' else 1560;return MH/math.sqrt(A/(1.298 if n=='moon' else 1.9)),n
class Cam:pass
def pzpos(i,t,e,s):
    """x,y (px mapa), giro, escala, alto, alfa"""
    x,y=i.x*e,-i.y*e;q=i.q;z=1.;h=0.;a=1.
    if i.mv and t>i.mv[0]:
        m=ss((t-i.mv[0])/(i.mv[1]-i.mv[0]));q=lerp(q,i.mv[2],m);x=lerp(x,i.mv[3]*e,m);y=lerp(y,-i.mv[4]*e,m);h=50*math.sin(math.pi*m)
    if t<i.t1:
        u=cl((t-i.t0)/(i.t1-i.t0))
        if i.ini:v=u**1.6;h=(1-v)*760;z=1+(1-v)*.5;q+=(1-u)*38+6*math.sin(t*23)*(1-u)
        elif i.mo=='cae':v=u*u;h=(1-v)*900;z=1+(1-v)*.7;q+= (1-u)*70*(1 if hh(i.k)%2 else -1)
        else:z=bz(u)*1.0;h=(1-eo(u))*120;a=cl(u*4)
    else:
        u=t-i.t1;z=1+(.05 if i.mo=='cae' else .09)*math.exp(-u*7)*math.cos(u*26)
        if i.gir and i.gir<t:
            v=t-i.gir;L=[0,28,-22,55,90,0];j=min(4,int(v/.42));q+=lerp(L[j],L[j+1],ss((v-j*.42)/.30)) if v<2.1 else 0;x+=5*math.sin(v*60)*(v<2.1)*(v%.42>.30)
    if t>i.to:u=(t-i.to)/.6;x+=(1 if x>0 else -1)*900*u*u*1.5;y+=-500*u+900*u*u;q+=260*u;a=cl(1.6-u*1.3);h=60
    return x,y,q,z,h,a
_pub={}
def publico(s,t):
    """países que esperan asomados a los lados mientras el mapa está vacío"""
    if s['id'] in('h1','z1','m1'):return []
    P,ev=PG[s['id']]
    if any(i.t0-.1<=t<i.to for i in P):return []
    a=max([i.to for i in P if i.to<=t]+[s['t0']+1.0]);b=min([i.t0 for i in P if i.t0>t]+[s['t1']]);L=[];c=[k for k in OR[1:60] if k not in('US2','GL','RU')]
    for j in range(10):
        lado=-1 if j<5 else 1;f=j%5;per=2.7+.13*j;v=t-a-.07*j;n=int(max(0,v)//per);w=v-n*per
        k=ss(w/.35)*(1-ss((w-per+.35)/.3))*(1-ss((t-b+.35)/.3)) if v>0 else 0
        if k<=0:continue
        q=c[(j*5+n*11+len(s['id'])*3+ord(s['id'][0]))%len(c)];X=960+lado*(MW/2+lerp(-130,82,k));Y=215+f*165+9*math.sin(t*5+j*1.7);L.append((q,X,Y,lado,j,k))
    return L
def linact(s,t):
    i=max((k for k,l in enumerate(s['L']) if l['t']<=t),default=-1);return i,(s['L'][i] if i>=0 else None)
def viva(P,k,t):
    for i in P:
        if i.k==k and i.t0<=t<i.to:return i
def enc(s,t):
    """cámara deseada: centro (px mapa) y zoom"""
    P,ev=PG[s['id']];e,n=km(s);i,l=linact(s,t);cx=cy=0.;z=1.
    if l:
        c=l['c']
        if t<l['t']+l['d']+.25 and c not in('N','EA'):
            q=viva(P,c,t)
            if q and q.t1<=t+.3 and PZ[c]['rc']*e>18:
                a=math.radians(q.q);fx,fy=PZ[c]['cara'];X=(fx*math.cos(a)-fy*math.sin(a)+q.x)*e;Y=-(fx*math.sin(a)+fy*math.cos(a)+q.y)*e;z=cl(150/(PZ[c]['rc']*e),1.12,2.3);cx,cy=X*.85,Y*.85-(105/z if Y<0 else 0)
        f=l['fx']
        if f.startswith('alaska'):cx,cy,z=MW*.40,0,1.35
    return cx,cy,z
_cam={}
def camara(s,t):
    k=s['id']
    if k not in _cam:
        n=int((s['t1']-s['t0'])*60)+60;C=np.zeros((n,3));p=np.array([0,0,1.]);v=np.zeros(3);w=5.2
        for i in range(n):
            o=np.array(enc(s,s['t0']+i/60));a=w*w*(o-p)-2*w*v;v+=a/60;p=p+v/60;C[i]=p
        _cam[k]=C
    C=_cam[k];return C[min(len(C)-1,max(0,int(round((t-s['t0'])*60))))]
def gente(P,t):
    d={i.k for i in P if i.t1<=t<i.to and not(i.k=='RU' and i.x==0 and i.y==0)};return d,sum(PZ[k]['a'] for k in {i.k for i in P if i.t1<=t<i.to})/1e6
def guest(s,t):
    """quien habla sin estar en el mapa"""
    i,l=linact(s,t);
    if not l or l['c'] in('N','EA'):return None
    P,_=PG[s['id']];q=viva(P,l['c'],l['t']+.2)
    if q and PZ[l['c']]['rc']*km(s)[0]>18 and q.t1<l['t']+max(.7,l['d']*.95) and l['c']!='VA':return None
    if q and q.mo=='cae' and l['c']=='RU':return None
    j=i
    while j>0 and s['L'][j-1]['c']==l['c']:j-=1
    t0=s['L'][j]['t']-.05;t1=l['t']+l['d']+.35;return (l['c'],l,cl((t-t0)/.35),cl((t1-t)/.25))
def boca(l,t):
    if not l or not l['t']<=t<l['t']+l['d']+.05:return 0.
    u=(t-l['t'])*30;k=int(u);e=l['en'];return (e[k]*(1-u+k)+e[min(k+1,len(e)-1)]*(u-k)) if k<len(e) else 0.
def emo(s,k,t):
    r='neutral';te=-9
    for l in s['L']:
        if l['t']-.1>t:break
        if l['c']==k and l['e'] in EM:r,te=l['e'],l['t']
    if te>-9 and t-te>5 and r in('panic','shock','angry','cry'):r='calm'
    return r
def parp(k,t):ph=sum(map(ord,k));return math.exp(-((((t+ph*.37)%3.7)-1.85)/.055)**2)
def pinta_pieza(c,k,x,y,q,z,h,a,ez,sombra=True):
    """x,y centro de la pieza en pantalla; ez px/km"""
    p=PZ[k];im=spr(k);m=ez/p['e']*z
    if im.width()*m<.6:return
    if sombra and ez*p['L']>14:
        c.save();o=4+h*.10+ez*p['L']*.004;c.translate(x+o*.7+h*.05,y+o+h*.12);c.rotate(-q);c.scale(m,m);c.translate(p['b'][0]*p['e'],-p['b'][3]*p['e']);pp=skia.Paint();pp.setColorFilter(skia.ColorFilters.Blend(skia.Color(4,2,14,int(130*a/(1+h/500))),skia.BlendMode.kSrcIn));pp.setImageFilter(skia.ImageFilters.Blur((2+h*.03)/m,(2+h*.03)/m));c.drawImage(im,0,0,LIN,pp) if ez*p['L']>60 or h>0 else c.drawImage(im,0,0,LIN,_som(a));c.restore()
    if h<1 and ez*p['L']>40:   # canto
        for i in(5,3):c.save();c.translate(x,y+i);c.rotate(-q);c.scale(m,m);c.translate(p['b'][0]*p['e'],-p['b'][3]*p['e']);c.drawImage(im,0,0,LIN,_can(a));c.restore()
    c.save();c.translate(x,y-h);c.rotate(-q);c.scale(m,m);c.translate(p['b'][0]*p['e'],-p['b'][3]*p['e']);pp=skia.Paint();pp.setAlphaf(a);c.drawImage(im,0,0,LIN,pp);c.restore()
@functools.lru_cache(64)
def _som(a):p=skia.Paint();p.setColorFilter(skia.ColorFilters.Blend(skia.Color(4,2,14,int(120*a)),skia.BlendMode.kSrcIn));return p
@functools.lru_cache(64)
def _can(a):p=skia.Paint();p.setColorFilter(skia.ColorFilters.Blend(skia.Color(40,34,58,int(255*a)),skia.BlendMode.kSrcIn));return p
# ---------- mapa del astro
def tabla(c,n,f):
    """mapa plano con canto y brillo; f 0..1 aparición"""
    R=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-MW/2,-MH/2,MW,MH),26,26);c.save();c.translate(0,22);c.drawRRect(R,pin('#000000',.6*f,blur=26));c.restore()
    col=dict(moon='#4c5163',pluto='#4a5470',mercury='#5a4b40',titan='#5a3410',mars='#6b2710',venus='#7a3f0c')[n]
    for i in(16,12,8,4):c.save();c.translate(0,i);c.drawRRect(R,pin(col,f));c.restore()
    c.save();c.clipRRect(R,skia.ClipOp.kIntersect,True);p=skia.Paint();p.setAlphaf(f);c.drawImageRect(img(n),skia.Rect.MakeXYWH(-MW/2,-MH/2,MW,MH),LIN,p)
    for i in range(1,8):c.drawLine(-MW/2+MW*i/8,-MH/2,-MW/2+MW*i/8,MH/2,pin('#ffffff',.10*f,w=1.5))
    for i in(-60,-30,0,30,60):y=-math.sin(math.radians(i))*MH/2;c.drawLine(-MW/2,y,MW/2,y,pin('#ffffff',.10*f,w=1.5))
    c.restore();c.drawRRect(R,pin('#ffffff',.85*f,w=5))
def pela(c,n,u,t,R0=390):
    """esfera -> mapa plano. u 0..1"""
    nx,ny=48,24;lo=np.linspace(-math.pi,math.pi,nx+1);sy=np.linspace(-1,1,ny+1);LO,SY=np.meshgrid(lo,sy);k=max(1e-3,(1-ss(u))**1.0);la=np.arcsin(np.clip(SY,-1,1));r=lerp(np.cos(la),1,ss(u));spin=(1-ss(u))*(t*.6)
    ph=LO*k+spin;R=lerp(R0,MW/(2*math.pi),ss(u))/1.0;X=np.sin(ph)/k*R*r if k>.02 else LO*MW/(2*math.pi);Zz=(np.cos(ph)*r-1)/k*R+R*(1-ss(u));Y=SY*lerp(R0,MH/2,ss(u))
    pz=2600/(2600-np.clip(Zz,-3000,900)) if k>.02 else 1.;X=X*pz;Y=Y*pz;im=img(n);iw,ih=im.width(),im.height();V=np.stack([X,Y],-1);TX=np.stack([(LO/(2*math.pi)+.5)*iw,(1+SY)/2*ih],-1)
    Q=[]
    for j in range(ny):
        for i in range(nx):Q.append((float(Zz[j,i]+Zz[j+1,i+1]),j,i))
    Q.sort();v=[];tx=[];co=[]
    for z,j,i in Q:
        dz=float(Zz[j,i]+Zz[j+1,i+1])/2;b=cl(.62+.38*(dz/(R0) if k>.3 else 1),.25,1.) if k>.02 else 1.;b=lerp(b,1,ss(u)**2);g=int(255*b);cc=skia.Color(g,g,g)
        for (a,b_) in((j,i),(j,i+1),(j+1,i),(j,i+1),(j+1,i+1),(j+1,i)):v.append(skia.Point(*map(float,V[a,b_])));tx.append(skia.Point(*map(float,TX[a,b_])));co.append(cc)
    p=skia.Paint(AntiAlias=True);p.setShader(im.makeShader(skia.TileMode.kClamp,skia.TileMode.kClamp,LIN));c.drawVertices(skia.Vertices(skia.Vertices.kTriangles_VertexMode,v,tx,co),p,skia.BlendMode.kModulate)
# ---------- cuadro
MARC={}
def hud(cx,s,t,P,n):
    nom,A=AST[n];d,a=gente(P,t);dn=[k for k in d if k in PAIS];u=t-s['t0'];f=eo((u-.35)/.5)
    if s['id'] in('h1','z1'):return
    y=-130+130*f;N_=(.082,.125,.18);CR=(1,.965,.863);cx.save();cx.translate(0,y)
    def pan(x,w,col):
        rr(cx,x+4,30,w,86,22);cx.set_source_rgba(.04,.07,.12,.4);cx.fill();rr(cx,x,20,w,86,22);cx.set_source_rgb(*col);cx.fill_preserve();cx.set_source_rgb(*N_);cx.set_line_width(7);cx.stroke()
    def tx(q,x,z,col,al=0):
        w=ancho(q,z);cx.new_path();traza(cx,q,x-w*al,63+z*.36,z);cx.set_source_rgb(*col);cx.fill()
    pan(36,370,(.85,.16,.24));rotulo(cx,nom,221,81,min(52,52*320/ancho(nom,52)),'blanco',borde=.16)
    pan(430,910,CR);bx,bw=452,866;rr(cx,bx,40,bw,46,14);cx.set_source_rgb(.78,.83,.88);cx.fill();p=cl(a/A)
    if p>0:
        cx.save();rr(cx,bx,40,bw,46,14);cx.clip();g=ca.LinearGradient(0,40,0,86);C_=((.45,.85,.38),(.22,.66,.26)) if p<.6 else ((1,.74,.20),(1,.52,.10));g.add_color_stop_rgb(0,*C_[0]);g.add_color_stop_rgb(1,*C_[1]);cx.rectangle(bx,40,bw*p,46);cx.set_source(g);cx.fill();cx.restore()
    rr(cx,bx,40,bw,46,14);cx.set_source_rgb(*N_);cx.set_line_width(5);cx.stroke();rotulo(cx,f'{100*p:.0f}% FULL',bx+bw/2,77,40,'blanco',borde=.2)
    pan(1364,520,CR);tx('IN',1392,40,N_);rotulo(cx,f'{len(dn)}',1512,82,58,'verde',borde=.16);cx.rectangle(1618,38,4,50);cx.set_source_rgba(*N_,.3);cx.fill();tx('OUT',1646,40,N_);rotulo(cx,f'{195-len(dn)}',1800,82,58,'rojo' if len(dn)<195 else 'verde',borde=.16);cx.restore()
def cola(c,s,t,P):
    """los que siguen fuera: banderas en cinta abajo"""
    if s['id'] in('h1','z1'):return
    d,_=gente(P,t);F=[k for k in PAIS if k not in d];u=t-s['t0'];f=eo((u-.5)/.5)
    if not F:return
    y=1036+90*(1-f);c.save();R=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-30,y-38,W+60,76),0,0);c.drawRRect(R,pin('#fff6dc',1));c.drawLine(0,y-38,W,y-38,pin('#15202e',1,w=7));N=len(F);paso=92;tot=N*paso;o=(t*70)
    if tot<W:
        for i,k in enumerate(F):x=W/2-tot/2+paso*(i+.5);_ficha(c,k,x,y,t)
    else:
        i0=int(o//paso)-1
        for j in range(i0,i0+int(W/paso)+4):x=j*paso-o+60;_ficha(c,F[j%N],x,y,t)
    c.restore()
def _ficha(c,k,x,y,t):
    im=fli(k);w=min(74,48*im.width()/im.height());h=48;yy=y+4*math.sin(t*5+x*.02);R=skia.Rect.MakeXYWH(x-w/2,yy-h/2,w,h);c.drawImageRect(im,R,LIN);c.drawRRect(skia.RRect.MakeRectXY(R,5,5),pin('#15202e',1,w=5))
def ctx(a):S=ca.ImageSurface.create_for_data(memoryview(a).cast('B') if False else a,ca.FORMAT_ARGB32,W,H,W*4);return S,ca.Context(S)
def polvo(c,x,y,u,r,col='#d9d2ea'):
    if not 0<=u<.75:return
    f=u/.75
    for i in range(16):
        a=i*math.pi/8+.2;d=r*(.55+.9*eo(f))*(1+.18*math.sin(i*5.1));c.drawCircle(x+math.cos(a)*d,y+math.sin(a)*d*.62,(16+12*math.sin(i*3.3))*(1.2-f),pin(col,.55*(1-f)))
    c.drawOval(skia.Rect.MakeXYWH(x-r*(.6+1.1*eo(f)),y-r*.6*(.6+1.1*eo(f)),2*r*(.6+1.1*eo(f)),1.2*r*(.6+1.1*eo(f))),pin('#ffffff',.7*(1-f),w=7*(1-f)+1))
def caras(cx,s,t,P,ez,cxm,cym,z,g):
    i,l=linact(s,t);L=[]
    for q in P:
        if not q.t0<=t<q.to+.4:continue
        p=PZ[q.k];rp=p['rc']*ez
        if rp<21:continue
        x,y,a,zz,h,al=pzpos(q,t,km(s)[0],s);an=math.radians(a);fx,fy=p['cara'];X=W/2+0*MX+(x-cxm)*z+MX-960+(fx*math.cos(an)-fy*math.sin(an))*ez*zz;Y=MY+(y-cym)*z-(fx*math.sin(an)+fy*math.cos(an))*ez*zz-h
        if -80<X<W+80 and -80<Y<H+80 and al>.6:L.append((q,X,Y,min(rp*1.5,250)*zz,h))
    for q,X,Y,r,h in L:
        hab=l is not None and l['c']==q.k and t<l['t']+l['d']+.05;bo=boca(l,t) if hab else 0;em=emo(s,q.k,t);ph=sum(map(ord,q.k))
        if h>40 and em in('neutral','calm'):em='shock'
        if q.gir and q.gir<t<q.gir+2.1:em='sweat'
        o=next(((x2,y2) for q2,x2,y2,_,_ in L if l and q2.k==l['c']),None);mi=(.25*math.sin(t*.8+ph),.15*math.sin(t*.6+ph))
        if o and not hab:d=math.hypot(o[0]-X,o[1]-Y)+1;mi=((o[0]-X)/d*.85,(o[1]-Y)/d*.7)
        elif g and not hab:mi=(.8 if g[0] else 0,.6)
        Y+=(4*math.sin(t*2.2+ph))*r/140;cara(cx,X,Y,r,em,mi,bo,parp(q.k,t),t,(1,1+.05*(bo-.3) if hab else 1),.05*math.sin(t*1.7+ph),piel=color(q.k))
def invitado(F,s,t,g):
    k,l,fi,fo=g;lado=1;bo=boca(l,t);f=bz(fi)*eo(fo);em=l['e'] if l['e'] in EM else 'neutral';x=W-290 if lado>0 else 290;y=H-355+(1-f)*640+10*math.sin(t*4);r=165*(1+.05*bo)
    if k=='VA':r=120
    # foco oscuro detrás
    yy,xx=np.mgrid[0:H:8,0:W:8].astype(np.float32);m=np.clip(1-np.hypot((xx-x)/520,(yy-y)/420),0,1)*.62*cl(fi*fo);m=cv2.resize(m,(W,H),interpolation=cv2.INTER_LINEAR);F[...,:3]=(F[...,:3]*(1-m[...,None])).astype(np.uint8)
    G=F[...,:3].astype(np.float32)/255;O,al=dib.esfera(k.lower(),2*r,.05*math.sin(t*2.1+x));dib.pega(G,O,al,x,y);F[...,:3]=np.clip(G*255,0,255).astype(np.uint8);S,cx=ctx(F);cara(cx,x,y,r,em,(-.6*lado,-.25),bo,parp(k,t),t,(1,1),.05*math.sin(t*2.1+x),piel=dib.piel(k.lower()));nm=PZ[k]['n'].upper();rotulo(cx,nm,x,y+r+56,46,'blanco',cl(f));S.flush()
POPC=dict()
def rotulos(cx,s,t,P,n):
    for l in s['L']:
        f=l['fx'];k,_,a=f.partition(':');u=t-l['t'];fin=l['d']+l['po']
        if not -.1<u<fin+.4:continue
        o=1-cl((u-fin-.1)/.25)
        if k=='area' and u>.3:
            v=AST[n][1]*eo((u-.5)/max(.8,l['d']-.8));rotulo(cx,f'{v:.1f} MILLION KM²',960,905,92,'oro',mue(u-.3,2.2,7),0,o)
        if k=='pct' and u>.9:rotulo(cx,'45% OF THE AREA',960,905,92,'oro',mue(u-.9,2.2,7),0,o)
        if k=='sello':
            v=u-(l['d']*.35 if 'FITS' not in a else l['d']*.4)
            if v>0:rotulo(cx,a,960,600 if 'FITS' in a else 420,150,'rojo' if 'NOT' in a else 'verde',1+1.6*math.exp(-v*16),-.09,o)
        if k=='cuenta':
            v=int(a);d=int(round(v*eo(u/max(.7,l['d']*.4))));rotulo(cx,f'{d} COUNTRIES IN',960,905,104,'verde' if v>150 else 'oro',mue(u,2.2,7),0,o)
        if k=='marcador' and u>.3:
            tx='FULL!' if s['id']=='m1' else '70% EMPTY' if s['id']=='v1' else 'NO ROOM!';rotulo(cx,tx,960,620,190,'rojo' if s['id']!='v1' else 'verde',1+1.6*math.exp(-(u-.3)*16),-.07,o)
        if k=='gira' and u>.8:
            rotulo(cx,'TOO WIDE!' if u<l['d']*.72 else 'TOO TALL!',960,905,120,'rojo',mue((u-.8) if u<l['d']*.72 else u-l['d']*.72,2.2,7),-.03,o)
        if k=='nosolapa':(rotulo(cx,'NO OVERLAPPING!',960,905,110,'rojo',mue(u-.1,2.2,7)*(1-ss((u-1.7)/.2)),-.02,o),rotulo(cx,'BOTH FIT!',960,905,120,'verde',mue(u-1.95,2.2,7),.02,o))
        if k=='combo2':rotulo(cx,'COMBO #2',960,905,120,'oro',mue(u-.1,2.2,7),0,o)
        if k=='reglas':
            for i,(tx,w,co) in enumerate((('REAL SIZE',1.9,'oro'),('NO CUTTING',3.0,'blanco'),('NO OVERLAPPING',4.1,'rojo'))):
                if u>w:rotulo(cx,tx,960,[330,470,610][i],[118,118,118][i],co,mue(u-w,2.2,7),0,o)
        if k=='compara':
            for i,(tx,v,co,w) in enumerate((("MARS",144.4,(.95,.42,.18),2.4),("ALL OF EARTH'S LAND",149,(.35,.72,.35),.9 if False else 3.2))):
                e=eo((u-w)/.8);
                if e>0:
                    y=700+i*130;rr(cx,360,y,1200*v/149*e,96,24);cx.set_source_rgb(*co);cx.fill_preserve();cx.set_source_rgba(1,1,1,.95*o);cx.set_line_width(5);cx.stroke();rotulo(cx,f'{tx}  {v:.0f} M KM²',960,y+68,58,'blanco',1,0,o)
        if k=='cuentas':
            for i,(tx,w,co) in enumerate((('WE NEED 136',.4,'oro'),('MARS HAS 144',l['d']*.55,'verde'))):
                if u>w:rotulo(cx,tx,960,520+i*190,150,co,mue(u-w,2.2,7),0,o)
        if k=='pregunta':
            for i,tx in enumerate(('WHICH WORLD','WOULD YOUR COUNTRY PICK?')):rotulo(cx,tx,960,170+i*120,110,'blanco' if i==0 else 'oro',mue(u-i*.15,2.2,7),0,1)
def tierra_h(F,s,t):
    """escenas con la Tierra o el desfile de astros (h1, z1)"""
    B={l['fx'].split(':')[0]:l for l in s['L'] if l['fx']};out=[]
    if s['id']=='h1':
        a,b,c_,d=B['salen']['t'],B['tierra']['t'],B['reglas']['t'],B['astros']['t']
        if t>=a-.05:
            u=t-a;f=eo(u/.5);R=330*f+20*math.sin(t*1.5)*f
            if t<c_:x,y=960,540
            elif t<d:x,y=lerp(960,-500,ss((t-c_)/.8)),540
            else:x,y=-900,540
            return ('tierra',x,y,R,d)
    if s['id']=='z1':
        a=B['tierra2']['t']
        if t>=a-.3:return ('tierra',lerp(2500,960,eo((t-a+.3)/.7)),lerp(560,620,ss((t-B['pregunta']['t'])/.6)),lerp(360,270,ss((t-B['pregunta']['t'])/.6)),1e9)
    return None
ORB=[('pluto',.17),('moon',.25),('mercury',.35),('titan',.37),('mars',.48),('venus',.82)]
def gancho(F,s,t):
    P,ev=PG['h1'];S=skia.Surface(F,colorType=skia.kBGRA_8888_ColorType);c=S.getCanvas();cielo(c,t*3);del c,S;R0=300;i=P[0];te=i.t1;im=t-te;sh=max(0,22*(1-im/.6)) if im>0 else 0;ox,oy=sh*math.sin(t*83),sh*math.cos(t*71)+(26*math.exp(-im*5)*math.sin(im*16) if im>0 else 0)
    ez=2*R0/3474.;sq=1;zo=lerp(1.18,1.,ss(t/1.4))*(1+.02*math.sin(t*.8));X,Y=960+ox,590+oy;R=R0*zo;globo(F,'moon',X,Y,R,1.6+t*.12,inc=.1)
    S,cx=ctx(F);i_,l=linact(s,t);cara(cx,X,Y,R*.98,'panic' if im<0 else 'splat',(.2*math.sin(t*9),-.7) if im<0 else (0,0),0,0,t,(1,1),0,piel=(.62,.62,.68)) if im<.12 else None;S.flush();del cx,S
    S=skia.Surface(F,colorType=skia.kBGRA_8888_ColorType);c=S.getCanvas();x,y,q,z,h,a=pzpos(i,t,ez*zo,s)
    if im<0:
        for k in range(26):xx=(k*137.5*7)%W;yy=((k*.137-t*2.6)%1.2)*H*1.1-60;c.drawLine(xx,yy,xx,yy+150,pin('#ffffff',.28,w=5))
    pinta_pieza(c,'RU',X+(20*math.sin(t*31) if im<0 else 0),Y,q+2.2*math.sin(t*1.4)*(im>.6),z,h,1.,ez*zo);polvo(c,X,Y,im,560)
    if im>.3:
        f=ss((im-.3)/.4);p=PZ['RU'];m_=ez*zo/p['e']*z;c.save();pa=skia.Path();pa.addCircle(X,Y,R);c.clipPath(pa,skia.ClipOp.kDifference,True);c.translate(X,Y);c.rotate(-(q+2.2*math.sin(t*1.4)*(im>.6)));c.scale(m_,m_);c.translate(p['b'][0]*p['e'],-p['b'][3]*p['e']);pp=skia.Paint();pp.setColorFilter(skia.ColorFilters.Blend(skia.Color(255,40,50,int(f*(90+60*math.sin(t*7)))),skia.BlendMode.kSrcIn));c.drawImage(spr('RU'),0,0,skia.SamplingOptions(skia.FilterMode.kLinear),pp);c.restore()
        pd=pin('#ffffff',.9*f,w=7);pd.setPathEffect(skia.DashPathEffect.Make([26,18],-t*40));c.drawCircle(X,Y,R,pd)
    m=next(l for l in s['L'] if l['fx'].startswith('medida'))
    if t>m['t']+.15:
        f=ss((t-m['t']-.15)/.5);w=8138*ez*zo/2*f;w2=R
        for (ww,yy,co) in((w,Y+330,'#ffd23f'),(w2*f,Y-R-26,'#ffffff')):
            for cc,wd in(('#120a24',20),(co,11)):c.drawLine(X-ww,yy,X+ww,yy,pin(cc,1,w=wd));c.drawLine(X-ww,yy-24,X-ww,yy+24,pin(cc,1,w=wd));c.drawLine(X+ww,yy-24,X+ww,yy+24,pin(cc,1,w=wd))
    del c,S;S,cx=ctx(F);p=PZ['RU'];an=math.radians(q);fx,fy=p['cara'];e=ez*zo*z;hab=l and l['c']=='RU' and t<l['t']+l['d']+.05;cara(cx,X+(fx*math.cos(an)-fy*math.sin(an))*e+(20*math.sin(t*31) if im<0 else 0),Y-(fx*math.sin(an)+fy*math.cos(an))*e-h,205*z,emo(s,'RU',t) if im<.5 or hab or t>m['t'] else 'innocent',(.2*math.sin(t),.1) if im>0 else (0,.8),boca(l,t) if hab else 0,parp('RU',t),t,piel=color('RU'))
    if t>m['t']+.15:
        u=t-m['t'];rotulo(cx,'RUSSIA  8,100 KM',X,Y+330+84,64,'oro',mue(u-.4,2.2,7));rotulo(cx,'MOON  3,474 KM',X,Y-R-56,52,'blanco',mue(u-.5,2.2,7))
        if u>m['d']*.55:rotulo(cx,"DOESN'T FIT!",960,142,118,'rojo',1+1.5*math.exp(-(u-m['d']*.55)*15),-.03)
    S.flush();return F[...,:3]
def cuadro(t,F=None):
    s=[x for x in T['S'] if x['k']=='mapa' and x['t0']<=t+1e-6][-1];P,ev=PG[s['id']];e,n=km(s);u=t-s['t0'];F=np.zeros((H,W,4),np.uint8) if F is None else F
    if s['id']=='h1' and tierra_h(F,s,t) is None:return gancho(F,s,t)
    S=skia.Surface(F,colorType=skia.kBGRA_8888_ColorType) ;c=S.getCanvas();cielo(c,t);tt=tierra_h(F,s,t);g=guest(s,t)
    if tt is None:
        cxm,cym,z=camara(s,t);sh=0.
        for k,te,m in ev:
            if k=='imp' and 0<=t-te<.5:sh+=15*m*(1-(t-te)/.5)
            if k=='tic' and 0<=t-te<.18:sh+=min(5,m/900)*(1-(t-te)/.18)
        sh=min(sh,22);ox,oy=sh*math.sin(t*83),sh*math.cos(t*71);dr=(9*math.sin(t*.5),6*math.cos(t*.43));z=z*(1+.012*math.sin(t*.37))
        pl=next((l for l in s['L'] if l['fx']=='pela'),None);intro=.95 if s['id'] not in('h1','m1','z1') else 0;pu=None
        if pl:pu=cl((t-pl['t']-.25)/2.1)
        elif intro:pu=cl((u-.12)/1.05)
        PU=publico(s,t) if z<1.08 else []
        for q,X,Y,ld,j,k in PU:pinta_pieza(c,q,X,Y,8*math.sin(t*3.1+j),1.,0,1.,185/PZ[q]['L'])
        c.save();c.translate(MX+ox+dr[0],MY+oy+dr[1]);c.scale(z,z);c.translate(-cxm,-cym)
        if pu is not None and pu<1:pela(c,n,pu,t)
        else:tabla(c,n,1.)
        c.restore();ez=e*z;px=lambda x,y:(MX+ox+dr[0]+(x-cxm)*z,MY+oy+dr[1]+(y-cym)*z)
        V=[i for i in P if i.t0<=t<i.to+.75];V.sort(key=lambda i:(t<i.t1 or t>i.to,i.t1))
        if pu is None or pu>=1 or s['id']=='h1':
            for i in V:x,y,q,zz,h,a=pzpos(i,t,e,s);X,Y=px(x,y);pinta_pieza(c,i.k,X,Y,q,zz,h*z,a,ez)
            for i in V:
                if i.mo=='cae' and i.t1<=t:X,Y=px(i.x*e,-i.y*e);polvo(c,X,Y,t-i.t1,PZ[i.k]['L']*ez*.34)
                elif i.mo=='pop' and 0<=t-i.t1<.28:X,Y=px(i.x*e,-i.y*e);r=PZ[i.k]['L']*ez*.55+8;f=(t-i.t1)/.28;c.drawCircle(X,Y,r*(.8+.5*f),pin('#ffffff',.8*(1-f),w=4*(1-f)+.5))
            # lo que sobresale, en rojo
            ru=viva(P,'RU',t)
            if ru and s['id'] in('p1','m1') and ru.x==0 and t>ru.t1:
                Rr=skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(*px(-MW/2,-MH/2),*px(MW/2,MH/2)),26*z,26*z);c.save();c.clipRRect(Rr,skia.ClipOp.kDifference,True);x,y,q,zz,h,a=pzpos(ru,t,e,s);X,Y=px(x,y);p=PZ['RU'];m=ez/p['e']*zz;c.translate(X,Y);c.rotate(-q);c.scale(m,m);c.translate(p['b'][0]*p['e'],-p['b'][3]*p['e']);pp=skia.Paint();pp.setColorFilter(skia.ColorFilters.Blend(skia.Color(255,40,50,int(150+70*math.sin(t*9))),skia.BlendMode.kSrcIn));c.drawImage(spr('RU'),0,0,LIN,pp);c.restore();c.drawRRect(Rr,pin('#ff3040',.6+.4*math.sin(t*9),w=8))
        al=next((l for l in s['L'] if l['fx']=='alaska'),None)
        if al and al['t']-.3<=t<al['t']+al['d']+1.4:
            f=eo((t-al['t']+.3)/.4)*(1-ss((t-al['t']-al['d']-.8)/.5));X,Y=px(MW/2+150,20);k_=abs(math.sin(t*9));pinta_pieza(c,'US2',X+500*(1-f)-26*k_,Y,-8+6*math.sin(t*9),1.,0,1.,ez*1.5);AL=(X+500*(1-f)-26*k_,Y)
        else:AL=None
        cola(c,s,t,P)
    if tt is not None:
        _,x,y,R,td=tt;r=np.random.default_rng(4);ida=s['id']=='h1';l0=next(l['t'] for l in s['L'] if l['fx']==('salen' if ida else 'tierra2'))
        for j,k in enumerate([q for q in OR if q!='RU'][:110]):
            an=r.random()*6.283;sp=700+500*r.random();tm=170+130*r.random();v=(t-l0-.7-j*.085) if ida else (l0+2.0+j*.055-t)
            if v<0 or v>3 or t>=(td+.2 if ida else 1e9):continue
            X=x+math.cos(an)*(R*.62+sp*v);Y=y+math.sin(an)*(R*.62+sp*v)+(260*v*v*.5-60*v if ida else 0)
            if -300<X<W+300 and -300<Y<H+300:pinta_pieza(c,k,X,Y,200*v*(1 if j%2 else -1),1.,0,1.,tm/PZ[k]['L']*(1+.8*v),False)
    del c,S
    if tt is not None:
        _,x,y,R,td=tt
        if x>-800:globo(F,'earth',x,y,R,-t*.5+2.2,plano=1)
    S,cx=ctx(F)
    if tt is None:
        for q,X,Y,ld,j,k in PU:
            if k>.75:cara(cx,X+ld*4,Y,46*k,['happy','worry','love','smug','shock'][j%5],(-.8*ld,.2),0,parp(q,t),t,(1,1),0,piel=color(q))
        caras(cx,s,t,P,ez,cxm-(ox+dr[0])/z,cym-(oy+dr[1])/z,z,(1,) if g else None)
        if AL:cara(cx,AL[0]+12*ez*0,AL[1]-20,90*1.0,'cry',(-.8,0),0,parp('US2',t),t,piel=(.75,.75,.85))
        rotulos(cx,s,t,P,n);hud(cx,s,t,P,n)
    else:
        _,x,y,R,td=tt;i,l=linact(s,t);hab=l and l['c']=='EA'
        if x>-600 and x<W+400:
            em='sleepy' if False else ('tired' if s['id']=='h1' else 'happy');em=l['e'] if hab else em
            if s['id']=='h1' and t<next(l2['t'] for l2 in s['L'] if l2['c']=='EA')-.1:em='flat'
            cara(cx,x,y,R*1.0,em,(0,.05) if hab else (.3*math.sin(t),0),boca(l,t) if hab else 0,parp('EA',t),t,piel=(.45,.62,.80))
        rotulos(cx,s,t,P,n)
    S.flush()
    if tt is not None and s['id']=='h1':
        S=skia.Surface(F,colorType=skia.kBGRA_8888_ColorType);c=S.getCanvas()
        re=next(l for l in s['L'] if l['fx']=='reglas');v=t-re['t'];w=1-cl((v-re['d']-.45)/.3)
        if .3<v and w>0:
            f=mue(v-.3,2,7);ov=ss((v-4.0)/.5);zz=f*w
            pinta_pieza(c,'FR',lerp(300,830,ov)+(8*math.sin(t*50) if ov>.9 else 0),lerp(560,820,ov),8*math.sin(t*2),1.,0,1.,.36*zz);pinta_pieza(c,'IT',lerp(1620,1080,ov),lerp(560,850,ov),-8*math.sin(t*2.3),1.,0,1.,.36*zz)
            if 2.9<v<4.1:
                for X in(300,1620):p=pin('#ff3040',1,w=12);p.setPathEffect(skia.DashPathEffect.Make([30,22],-t*90));c.drawLine(X-150*cl((v-2.9)/.25),440,X+190*cl((v-2.9)/.25),690,p)
            if ov>.95:
                for q in(-1,1):c.drawLine(955-q*90,740,955+q*90,920,pin('#ffffff',1,w=44));c.drawLine(955-q*90,740,955+q*90,920,pin('#ff3040',1,w=28))
        if t>=td-.1:
            tot=sum(b*2*.62*470+46 for _,b in ORB);xx=960-tot/2
            for j,(nn,b) in enumerate(ORB):
                f=mue(t-td-j*.14,2.,6);Rr=b*470;xx+=Rr*.62+23
                MARC[j]=(nn,xx,520,Rr*.62*f);xx+=Rr*.62+23
        del c,S
        if t>=td-.1:
            for j,(nn,xx,yy,Rr) in MARC.items():
                if Rr>4:globo(F,nn,xx,yy+14*math.sin(t*2+j),Rr,t*.4+j)
            S,cx=ctx(F)
            for j,(nn,xx,yy,Rr) in MARC.items():
                if Rr>4:rotulo(cx,AST[nn][0].replace('THE ',''),xx,yy+ORB[j][1]*470*.62+70+14*math.sin(t*2+j),46,'oro',cl(mue(t-td-j*.14-.1,2,7)))
            S.flush()
    if g and tt is None:invitado(F,s,t,g)
    if tt is not None and s['id']=='z1':
        l=next(l for l in s['L'] if l['c']=='RU')
        if l['t']-.3<t<l['t']+l['d']+1.6:invitado(F,s,t,('RU',l,cl((t-l['t']+.3)/.35),cl((l['t']+l['d']+1.6-t)/.25)))
    return F[...,:3]
