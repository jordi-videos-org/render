# escenas de problemas: escenarios de Google Flow + bolas con volumen, casco y caras del motor de «Doubled in Size»
import random
from mundos import *
import dib
from dib import esfera
dib.W,dib.H=1920,1080
_t=dib.tex
@functools.lru_cache(40)
def tex(c): a=cv2.imread(f'assets/fl/{c.lower()}.png',cv2.IMREAD_COLOR); h,w=a.shape[:2]; k=512/h; return cv2.GaussianBlur(cv2.resize(a,(int(w*k),512),interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC),(0,0),.8).astype(np.float32)/255
dib.tex=tex
w3,h3=1920,1080
# fondo: (imagen, horizonte 0..1, distancia cámara, altura cámara)
FO=dict(europa=[('pluton_d2',.60),('pluton_d',.625)],luna=[('luna_d',.555),('luna_d2',.50)],pluton=[('pluton_d',.625),('pluton_d2',.60)],mercurio=[('mercurio_d',.555),('mercurio_d2',.52)],titan=[('titan_d',.51),('titan_d2',.51)],marte=[('marte_d',.575),('marte_d2',.565)],jupiter=[('jupiter_d',.50),('jupiter_d2',.485)],venus=[('venus_d',.525),('venus_d2',.535)],nubes=[('nubes_d',.55),('nubes_d',.55)])
CX_={'cae3':('jupiter_c',.5),'ciudad':('nubes_c',.60)}
@functools.lru_cache(3)
def fondo(n): return cv2.imread(f'flo/{n}.jpg')
K0=2350.; Dc=12.; Hc=1.72
def pr(P,hor): x,z,y=P; d=max(2.5,Dc+z); return w3/2+K0*x*1.18/d,hor*h3+K0*(Hc-y)/d,K0/d
MIN3=MAPE
for s in T_['S']:
    if s['k']=='mapa': continue
    L_=s['L']; s['P']=[]; s['fxs']=[]; s['R']={c:(x*1.02,z,r*(.84 if z>.8 else 1)) for c,x,z,r in s['cast']}; j=0
    for i,l in enumerate(L_):
        k,*a=l['fx'].split(':'); l['k3']=k; l['a3']=a[0] if a else ''
        if k: s['fxs'].append((l['t'],l['d'],k,l['a3'],l.get('po') or 0))
        t0=l['t']-.12 if i else s['t0']; t1=L_[i+1]['t']-.12 if i+1<len(L_) else s['t1']; c=l['c']; d=t1-t0; b=CX_.get(k)
        if i==0: s['P'].append((t0,0,1.32,1.02,None)); t0=l['t']+.55; d=t1-t0
        if c!='N' and c in s['R'] and k not in('vuela',):
            s['P'].append((t0,j%2,1.55,1.72,c)) if d>1. or i else 0
            if d>3.1: s['P'].append((t0+d*.56,j%2,1.10,1.18,None))
        elif k=='vuela': s['P'].append((t0,0,1.02,1.08,None))
        else:
            n_=max(1,round(d/2.9))
            for q in range(n_): s['P'].append((t0+d*q/n_,(j+q)%2,*((1.02,1.12) if q%2==0 else (1.26,1.16)),None))
        j+=1
RF=dict(europa=1.8,luna=1.6,pluton=1.9,mercurio=1.3,marte=1.3,titan=1.6)
FR_=dict(US=(2.,.05,.03),RU=(.9,.03,.03),GB=(1.,.02,.02),CA=(1.6,.03,.04),FR=(1.1,.02,.05),ES=(2.6,.07,.04),ID=(1.2,.05,.02),BR=(2.6,.09,.07),IN=(1.9,.03,.08),MX=(1.8,.05,.05),CN=(1.4,.02,.02),VA=(2.4,.08,.05))
RE3={'pop':'worry','temp':dict(US='worry',GB='worry',CA='happy',RU='frozen',ES='shock',FR='shock',ID='worry',MX='shock',IN='worry',VA='sweat'),'alas':'happy','tormenta':'panic','cae3':'panic','aplasta':dict(RU='flat',US='dizzy',VA='sweat'),'sube':'shock','ciudad':'love','noche':'shock'}
def des(s,k,t): return next((t-x[0] for x in s['fxs'] if x[2]==k and x[0]<=t),None)
def fx(s,k,t,cola=0,a=None): return next(((t-x[0],x[1],x[3],x[4]) for x in s['fxs'] if x[2]==k and x[0]<=t<x[0]+x[1]+cola and(a is None or x[3]==a)),None)
def lin(s,t): i=max([i for i,l in enumerate(s['L']) if l['t']<=t] or [-1]); return i,(s['L'][i] if i>=0 else None)
def pers(s,c,t):
    x,z,r=s['R'][c]; LL=s['L']; n=s['set']; i,l=lin(s,t); ha=l is not None and l['c']==c and t<l['t']+l['d']+.05; bo=boca(l,t) if ha else (0.,.5); f,am,ro=FR_[c]; ph=sum(map(ord,c)); u0=t-s['t0']; lv=RF.get(n,1.)
    h=0.; rot=ro*math.sin(t*f*2.1+ph); sq=1+.018*math.sin(t*f*2.6+ph); wd=1.; ti=None; em=ant='neutral'; te=-9
    if ha: h+=abs(math.sin((t-l['t'])*f*2.4/lv**.5))*am*(.5+bo[0])*1.5*lv; sq*=1+.05*(bo[0]-.35)
    for o in LL:
        if o['t']-.12>t: break
        if o['c']==c: ant,em,te=em,o['e'],o['t']-.12
        elif o['c']=='N' and o['k3'] in RE3: q=RE3[o['k3']]; q='happy' if n=='nubes' and o['k3']=='temp' else q; q=q.get(c,'worry') if isinstance(q,dict) else q; ant,em,te=em,q,o['t']+.35 if o['t']+.35<t else -9
    if not ha and t-te>3. and em in('panic','shock','angry'): ant,em,te=em,'worry',te+3.
    if n=='luna' and not ha: h+=.10*max(0,math.sin(t*1.7+ph))
    if fx(s,'fuego',t,.6,c): x+=.45*math.sin(t*6.5); h+=.45*abs(math.sin(t*8)); ti=(.42,(1,.25,.05)); em='panic'
    fr=0
    if em=='frozen' or(n=='pluton' and u0>4): fr=1; x+=.022*math.sin(t*63+ph); ti=(.36 if em=='frozen' else .22,(.45,.78,1))
    al_=des(s,'alas',t); vu=des(s,'vuela',t)
    if al_ is not None and al_>4.2:
        g=ss((al_-4.2)/1.2); h+=g*(.45+.22*math.sin(t*2.2+ph))
        if c=='BR' and vu is not None: g=ss(vu/.6); x+=g*2.3*math.sin(vu*1.9); z+=g*1.2*math.cos(vu*1.9); h+=g*(1.25+.5*math.sin(vu*3.1)); rot+=-g*.42*math.cos(vu*1.9)
    to=des(s,'tormenta',t)
    if to is not None: q=ss((to-1.2)/1.); x+=q*.08*math.sin(t*37+ph); rot+=q*.16+.05*q*math.sin(t*23)
    ca_=des(s,'cae3',t)
    if n=='jupiter' and (ca_ is None or ca_<.1): h+=.16+.10*math.sin(t*1.7+ph)
    if ca_ is not None and ca_>.1: a=ca_-.1; h=.55+.5*math.sin(a*1.9+ph)+1.6*math.exp(-a*3); x=x*(1.0+.14*math.sin(a*1.3+ph)); rot+=a*(1.5 if c=='BR' else -.9 if c=='US' else .6)+.3*math.sin(a*5); em='panic'; z+=1.2*math.sin(a*.8+ph)
    ap=des(s,'aplasta',t)
    if ap is not None: g=cl(ap/.16); pa=g*(1+.3*math.exp(-ap*6)*math.sin(ap*30)); sq*=1-(.60 if c=='RU' else .30)*pa; wd*=1+(.34 if c=='RU' else .14)*pa
    if n=='venus' and ap is None: ti=(.22+.1*math.sin(t*8),(1,.25,.05))
    glob=0
    if n=='nubes' and des(s,'ciudad',t) is None: g=u0; h=.55+.18*math.sin(t*1.6+ph)-4.2*(1-eo((g-.25)/1.9)); rot+=.08*math.sin(t*1.3+ph); glob=1
    if n!='nubes' and u0<1.2 and c!='VA': h+=3.4*max(0,1-u0/.85)**2
    if te>-5 and 0<=t-te<.35: sq*=1+.09*math.sin((t-te)*18)*math.exp(-7*(t-te))
    o=l['c'] if l and not ha and l['c'] in s['R'] else None; mi=mira(c,t)
    if o: mi=(cl((s['R'][o][0]-x)/2.4,-1,1)*.85,.05)
    ke=ss((t-te)/.16) if te>-5 else 1; ex=tuple(np.array(EX[MAPE.get(ant,'feliz')])*(1-ke)+np.array(EX[MAPE.get(em,'feliz')])*ke)
    if ca_ is not None and ca_>.1: ex=EX['alucina']
    return dict(x=x,z=z,r=r,h=h,rot=rot,sq=sq,wd=wd,em=em,ex=ex,bo=bo,mi=mi,ha=ha,ti=ti,fr=fr,glob=glob,ala=(al_ is not None and al_>3.4 and mue(al_-3.4,2,6)) or 0)
def capa_(): S,cx=lienzo(); cx.scale(Z,Z); return S,cx
def sombra3(F,x,y,w,op):
    x,y,w=x*Z,y*Z,int(w*Z); h=int(w*.24)
    if w<6 or h<3: return
    X,Y=int(x-w),int(y-h); a,b,c,d=max(0,X),max(0,Y),min(W,X+2*w),min(H,Y+2*h)
    if a>=c or b>=d: return
    yy_,xx_=np.mgrid[b-Y:d-Y,a-X:c-X].astype(np.float32); q=((xx_-w)/w)**2+((yy_-h)/h)**2; F[b:d,a:c]=(F[b:d,a:c]*(1-op*np.clip(1-q,0,1)**1.1)[...,None]).astype(np.uint8)
def fbm(sd,w=1200,h=700):
    r=np.random.default_rng(sd); a=np.zeros((h,w),np.float32); k=1.
    for o in(3,6,12,24,48,96): g=r.random((max(2,o*h//w)+1,o+1)).astype(np.float32); g[:,-1]=g[:,0]; a+=k*cv2.resize(g,(w,h),interpolation=cv2.INTER_CUBIC); k*=.55
    return (a-a.min())/(a.max()-a.min())
_N=[None]
def muro(F,t,k,borde,col=(41,87,168)):
    if _N[0] is None: _N[0]=fbm(4)
    n=_N[0]; a=np.roll(n,-int(t*520)%1200,1); b=np.roll(n[::-1],-int(t*860)%1200,1); m=cv2.resize(a*.6+b*.4,(480,270)); x=np.linspace(0,1,480,dtype=np.float32)[None]; q=np.clip((x-borde+(m-.5)*.35)/.10,0,1)*np.clip(.62+m*.6,0,1)*k; c=(np.array(col,np.float32)*(.55+.75*m[...,None])).clip(0,255); q3=cv2.merge([cv2.resize((q*255).astype(np.uint8),(W,H))]*3); F[:]=cv2.add(cv2.multiply(F,255-q3,scale=1/255),cv2.multiply(cv2.resize(c.astype(np.uint8),(W,H)),q3,scale=1/255))
def casco(cx,X,Y,rx,ry,t,ang=0):
    R=max(rx,ry)*1.17; cx.save(); cx.translate(X,Y); cx.rotate(ang*.5); cx.scale(rx/max(rx,ry),ry/max(rx,ry)); lw=max(2,R*.035)
    cx.save(); cx.translate(0,R*.86); cx.scale(1,.30); cx.arc(0,0,R*.62,0,7); cx.restore(); cx.set_source(lg(0,R*.68,0,R*1.05,(0,.98,.99,1),(1,.62,.66,.76))); cx.fill_preserve(); cx.set_source_rgb(.10,.09,.16); cx.set_line_width(lw); cx.stroke()
    for k in(-1,0,1): cx.arc(k*R*.26,R*.96,R*.05,0,7); cx.set_source_rgb(*((.95,.25,.2) if k==0 else (.3,.7,1))); cx.fill()
    cx.arc(0,0,R,0,7); cx.set_source(rg(0,0,R*.2,R,(0,.85,.95,1,.03),(.8,.75,.90,1,.07),(1,.75,.90,1,.40),fx=-R*.3,fy=-R*.35)); cx.fill(); cx.arc(0,0,R,0,7); cx.set_source_rgba(.92,.97,1,.88); cx.set_line_width(lw); cx.stroke()
    cx.set_line_cap(ca.LINE_CAP_ROUND); cx.set_source_rgba(1,1,1,.78); cx.set_line_width(R*.055); cx.arc(0,0,R*.90,-2.65,-2.0); cx.stroke(); cx.arc(0,0,R*.90,-1.86,-1.76); cx.stroke(); cx.set_source_rgba(1,1,1,.30); cx.set_line_width(R*.03); cx.arc(0,0,R*.88,.45,1.05); cx.stroke()
    cx.move_to(R*.52,-R*.84); cx.line_to(R*.62,-R*1.18); cx.set_source_rgb(.75,.8,.88); cx.set_line_width(lw*1.3); cx.stroke(); cx.arc(R*.62,-R*1.2,R*.055,0,7); cx.set_source_rgb(*((1,.25,.2) if math.sin(t*5)>0 else (.5,.1,.1))); cx.fill(); cx.restore()
def ala(cx,X,Y,R,sd,fl,ang):
    cx.save(); cx.translate(X,Y); cx.rotate(ang); cx.scale(sd,1); cx.translate(R*.82,-R*.1); cx.rotate(-.35+.75*fl); cx.move_to(0,R*.18); cx.curve_to(R*.5,-R*.75,R*1.3,-R*.85,R*1.9,-R*.55)
    for k in range(5): x0=1.9-k*.38; cx.curve_to(R*(x0+.05),-R*(.25-.05*k),R*(x0-.15),R*(-.02+.05*k),R*(x0-.38),-R*(.10-.06*k))
    cx.close_path(); cx.set_source(lg(0,-R*.8,0,R*.2,(0,1,1,1),(1,.80,.84,.95))); cx.fill_preserve(); cx.set_source_rgb(.10,.09,.16); cx.set_line_width(max(2,R*.045)); cx.stroke()
    for k in range(1,4): cx.move_to(R*(.35*k),-R*.10); cx.line_to(R*(.35*k+.18),-R*.42)
    cx.set_line_width(max(1.5,R*.03)); cx.stroke(); cx.restore()
def termo(cx,t,q,d,a):
    v=[float(x) for x in a.split(',') if x]; k=mue(q,2,7); sal=1-ss((q-d-.35)/.3)
    if sal<=0 or k<=0: return
    p=ss((q-.3)/.8); val=20+(v[0]-20)*p
    if len(v)>1: val+=(v[1]-v[0])*ss((q-d*.58)/.7)
    X,Y=210-420*(1-sal),500; cx.save(); cx.translate(X,Y); cx.scale(k,k); hot=val>20
    for g,o in((26,.10),(14,.16)): rr(cx,-92-g,-326-g,184+2*g,640+2*g,60); cx.set_source_rgba(0,.01,.06,o); cx.fill()
    rr(cx,-92,-326,184,640,44); cx.set_source(lg(0,-326,0,314,(0,.13,.19,.42,.94),(1,.045,.07,.20,.94))); cx.fill_preserve(); cx.set_source_rgb(1,.80,.26); cx.set_line_width(4); cx.stroke()
    rr(cx,-34,-292,68,470,34); cx.set_source_rgb(.96,.97,1); cx.fill(); cx.arc(0,206,72,0,7); cx.set_source_rgb(.96,.97,1); cx.fill(); c0,c1=((1,.62,.20),(.95,.12,.08)) if hot else ((.60,.92,1),(.12,.42,1)); cx.arc(0,206,54,0,7); cx.set_source(rg(-14,190,0,66,(0,*c0),(1,*c1))); cx.fill(); f=cl((val+260)/760); y=170-430*f; rr(cx,-18,y,36,206-y,18); cx.set_source(lg(0,y,0,206,(0,*c0),(1,*c1))); cx.fill()
    for i in range(9): cx.move_to(20,-250+i*48); cx.line_to(44 if i%2==0 else 34,-250+i*48)
    cx.set_source_rgb(.09,.06,.16); cx.set_line_width(5); cx.stroke(); cx.restore(); return rot(f'{"+" if val>0 else "-"}{abs(round(val))}°C',112,'oro' if hot else 'hielo'),(X+60)*Z,(Y+410)*Z,k
def fuegos(cx,X,Y,R,t):
    for col,e in(((.93,.16,.05),1.),((1,.50,.06),.74),((1,.88,.35),.46)):
        for k in range(9):
            b=-1+k/4; x=X+R*b; ba=Y+R*(.95-.55*b*b); al=R*e*(2.75-1.35*abs(b)+.32*math.sin(t*11+k*2.1)+.18*math.sin(t*19+k)); w=R*.30*e; d=R*.22*math.sin(t*8+k*1.3); cx.move_to(x-w,ba-al*.12); cx.curve_to(x-w*1.25,ba-al*.5,x+d*.2-w*.3,ba-al*.62,x+d,ba-al); cx.curve_to(x+d*.4+w*.5,ba-al*.66,x+w*1.3,ba-al*.48,x+w,ba-al*.12); cx.curve_to(x+w*.8,ba+w*.7,x-w*.8,ba+w*.7,x-w,ba-al*.12); cx.close_path()
        cx.set_source_rgba(*col,.96); cx.fill()
def ojos(cx,c,x,y,rpx,ex,mi,bo,bl,al,ap,sx,sy,ang):
    """cara del motor original sobre una bola: x,y,rpx en unidades 1920"""
    X=v3(*(POS.get(c) or G[c]['c'])); Q=Fals(); Q.P=X*50; co,si=math.cos(ang),math.sin(ang); p=np.array([[0,0],[co*sx,si*sx],[si*sy,-co*sy]])*[1,1]; p=np.array([[x,y]]*3)*Z+p; Q.pr=lambda _:(p,None); cx.save(); cx.identity_matrix(); cx.rectangle(x*Z-2.4*rpx*Z,y*Z-2.4*rpx*Z,4.8*rpx*Z,4.8*rpx*Z); cx.clip(); cara(cx,Q,c,ex,mi,bo[0],bo[1],bl,dict(rpx=rpx*Z),al,ap,1.,.06,(bo[0]*.6,bo[0]*.6)); cx.restore()
LU3=dict(europa=((.86,.93,1),1.),luna=((.92,.95,1),1.),pluton=((.82,.90,1),.96),mercurio=((1,.80,.60),1.),titan=((1,.84,.56),.98),marte=((1,.82,.68),1.),jupiter=((1,.90,.78),1.),venus=((1,.78,.48),.98),nubes=((1,.95,.84),1.04))
def cuadro(t):
    s=[x for x in T_['S'] if x['t0']<=t+1e-6][-1]; n=s['set']; u0=t-s['t0']; i,l=lin(s,t); P=[p for p in s['P'] if p[0]<=t+1e-6] or [s['P'][0]]; p=P[-1]; nx=next((q[0] for q in s['P'] if q[0]>p[0]+1e-6),s['t1']); _,kc,z0,z1,qu=p; u=(t-p[0])/max(.4,nx-p[0]); cae=des(s,'cae3',t); ciu=des(s,'ciudad',t); im,hor=FO[n][kc%2]
    if cae is not None and cae>.1: im,hor=CX_['cae3']
    if ciu is not None and ciu>.12: im,hor=CX_['ciudad']
    z=z0+(z1-z0)*(ss(u) if len(P)>1 else eo((t-p[0])/1.5)); amb,br=LU3[n]; noc=0.
    if des(s,'noche',t) is not None: noc=ss((des(s,'noche',t)-.12)/.25)
    if n=='mercurio' and l and s['L'][-1]['t']-.1<t: noc=ss((t-s['L'][-1]['t']+.1)/.6)*.75
    ex_,ey_=w3/2,h3/2
    if qu: a=pers(s,qu,t); X,Y,E_=pr((a['x'],a['z'],a['r']*.95+min(a['h'],1.2)*.7),hor); z*=min(1.5,(1/a['r'])**.75); ex_,ey_=X+(90 if a['x']<0 else -90)/z,Y-95/z
    else: X,Y,E_=pr((0,0,1.15+(.7 if n=='nubes' and ciu is None or fx(s,'vuela',t) else 0)),hor); ey_=Y-60/z
    if fx(s,'temp',t,.5): q=fx(s,'temp',t,.5); ex_-=190*ss(q[0]/.5)*(1-ss((q[0]-q[1])/.45))/z
    sh=0
    for a_,d_,k_,x_,_p in s['fxs']:
        if k_ in('aplasta','cae3') and 0<=t-a_<.7: sh+=20*(1-(t-a_)/.7)
        if k_=='tormenta' and 1<t-a_<d_+4: sh+=3
    ex_+=(9*math.sin(t*.9)+sh*math.sin(t*83))/z; ey_+=(6*math.sin(t*1.23)+sh*math.cos(t*71))/z; hw,hh=w3/2/z,h3/2/z; ex_,ey_=cl(ex_,hw-(200/z if fx(s,'temp',t,.5) else 0),w3-hw),cl(ey_,hh,h3-hh); I=fondo(im); k=I.shape[1]/w3; zb=1+(z-1)*.72; bx,by=(ex_-w3/2)*(z-1)/max(1e-3,z)*(zb/(max(1e-3,zb-1)) if 0 else 1)+w3/2,ey_
    M=np.array([[k/z/Z,0,(ex_-hw)*k],[0,k/z/Z,(ey_-hh)*k]],np.float32)
    if cae is not None and cae>.1: a=cae*.55; q=(1.16+.10*math.sin(cae*1.3)+.05*cae); c,s_=math.cos(a)/q,math.sin(a)/q; cxb,cyb=.505*I.shape[1],.64*I.shape[0]; r_=I.shape[1]/W*.62; M=np.array([[c*r_,-s_*r_,cxb-c*r_*W/2+s_*r_*H*.56],[s_*r_,c*r_,cyb-s_*r_*W/2-c*r_*H*.56]],np.float32)
    F=cv2.warpAffine(I,M,(W,H),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REFLECT_101)
    if z>1.35 and cae is None: F=cv2.GaussianBlur(F,(0,0),min(5.5,(z-1.25)*7)*Z)
    if n=='venus' or fx(s,'temp',t) and n=='mercurio' and not noc: yy_=np.arange(H,dtype=np.float32); d=(3.2*np.sin(yy_*.034+t*7)+2.*np.sin(yy_*.083-t*9)); F=cv2.remap(F,(np.arange(W,dtype=np.float32)[None]+d[:,None]).astype(np.float32),np.repeat(yy_[:,None],W,1),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    # vida del decorado: destello que late, nubes que derivan
    if n in('venus','jupiter') :
        q=(t*.9)%2.7; fl=math.exp(-q*9)+.6*math.exp(-abs(q-.18)*22) if q<.8 else 0
        if fl>.03: F[:int(H*.6)]=cv2.convertScaleAbs(F[:int(H*.6)],alpha=1+.30*fl,beta=16*fl)
    if noc: F=cv2.convertScaleAbs(F,alpha=1-.62*noc); F[...,0]=cv2.add(F[...,0],int(16*noc)); br=br*(1-.34*noc); amb=tuple(a*(1-noc)+b*noc for a,b in zip(amb,(.55,.70,1.)))
    A=lambda P_:(lambda a:((a[0]-ex_)*z+w3/2,(a[1]-ey_)*z+h3/2,a[2]*z))(pr(P_,hor)); to=des(s,'tormenta',t); bor=None
    if n=='marte':
        if to is not None: bor=1.12-1.55*ss((to-.1)/2.2)
        if bor is not None and bor>.0: muro(F,t,.96,bor)
    LL=[(c,pers(s,c,t)) for c in s['R']]; LL.sort(key=lambda x:-x[1]['z']); suelo=not(cae is not None and cae>.1) and n not in('jupiter',) and not(n=='nubes' and ciu is None); esf_=[]
    for c,a in LL:
        r=a['r']; rx,ry=r*a['wd'],r*a['sq']; X,Y,E_=A((a['x'],a['z'],ry+a['h']))
        if not(-500<X<w3+500 and -700<Y<h3+700): continue
        if suelo: g=A((a['x'],a['z'],0)); sombra3(F,g[0],g[1]+2,rx*E_*(1.25+.1*a['h']),.66*cl(1-a['h']/3.4,.12))
        R=r*E_
        if a['ala'] or a['glob'] or fx(s,'fuego',t,.6,c):
            S,cx=capa_()
            if a['ala']:
                for q in(-1,1): ala(cx,X,Y,R*a['ala'],q,math.sin(t*(13 if a['h']>1 else 9)+r*9),a['rot'])
            if a['glob']:
                bx_,by_=X+R*.35*math.sin(t*1.1+r*7),Y-R*2.35; cx.move_to(X,Y-R*.9); cx.curve_to(X,Y-R*1.4,bx_,by_+R*1.4,bx_,by_+R*.95); cx.set_source_rgb(.2,.15,.2); cx.set_line_width(max(2,R*.03)); cx.stroke(); co={'RU':(1,.35,.35),'US':(.35,.62,1),'VA':(1,.82,.25)}[c]; cx.save(); cx.translate(bx_,by_); cx.scale(.82,.98); cx.arc(0,0,R*.95,0,7); cx.restore(); cx.set_source(rg(bx_-R*.3,by_-R*.35,0,R*1.35,(0,*[min(1,v+.45) for v in co]),(.5,*co),(1,*[v*.55 for v in co]))); cx.fill_preserve(); cx.set_source_rgb(.12,.08,.16); cx.set_line_width(max(3,R*.05)); cx.stroke(); cx.save(); cx.translate(bx_-R*.30,by_-R*.42); cx.rotate(-.5); cx.scale(1,.6); cx.arc(0,0,R*.17,0,7); cx.restore(); cx.set_source_rgba(1,1,1,.75); cx.fill()
            if fx(s,'fuego',t,.6,c): fuegos(cx,X,Y,R*1.12,t)
            mezcla(F,S)
        d=int(2*r*E_*Z); O,al=esfera(c.lower(),min(d,1300),a['rot'],0.,amb=amb,oscuro=br,tinte=a['ti']); wh=(max(6,int(2*rx*E_*Z)),max(6,int(2*ry*E_*Z)))
        if wh!=(O.shape[1],O.shape[0]): O,al=cv2.resize(O,wh,interpolation=cv2.INTER_LINEAR),cv2.resize(al,wh,interpolation=cv2.INTER_LINEAR)
        pon(F,np.dstack([(O*255).astype(np.uint8),(al*255).astype(np.uint8)]),X*Z,Y*Z); S,cx=capa_(); gi=(a['rot']+math.pi)%(2*math.pi)-math.pi; an=gi if cae is not None else gi*.75
        ojos(cx,c,X,Y,R*.64,a['ex'],a['mi'],a['bo'],parp(c,t),1.,1.+.06*a['bo'][0],rx/r,ry/r,an)
        if a['fr']:
            for k_ in range(7): b=-2.5+k_*.33; x0,y0=X+rx*E_*.93*math.sin(b*.9+1.35),Y-ry*E_*(.10+.80*math.cos(b*.9+1.35)); cx.move_to(x0-.07*R,y0); cx.line_to(x0+.07*R,y0); cx.line_to(x0,y0+(.20+.10*(k_%3))*R); cx.close_path()
            cx.set_source_rgba(.80,.94,1,.92); cx.fill_preserve(); cx.set_source_rgba(.25,.45,.70,.8); cx.set_line_width(R*.02); cx.stroke()
        if a['em']=='sweat' or n=='venus' and a['em']=='panic':
            for k_ in range(3): q=(t*.8+k_/3)%1; dib.gota(cx,X+(-1 if k_%2 else 1)*R*(.62+.15*q),Y-R*(.60-.95*q*q),R*.085,1-q*.8)
        if a['em']=='dizzy':
            for k_ in range(4):
                b=t*4+k_*1.571; x0,y0,q=X+R*.8*math.cos(b),Y-ry*E_*1.10+R*.16*math.sin(b),R*.12
                for j in range(10): (cx.move_to if j==0 else cx.line_to)(x0+(q if j%2==0 else q*.45)*math.sin(j*.628+t*3),y0-(q if j%2==0 else q*.45)*math.cos(j*.628+t*3))
                cx.close_path(); cx.set_source_rgb(1,.86,.25); cx.fill_preserve(); cx.set_source_rgb(.35,.2,.02); cx.set_line_width(R*.02); cx.stroke()
        if n!='nubes': casco(cx,X,Y,rx*E_,ry*E_,t,gi)
        mezcla(F,S)
    if to is not None: muro(F,t*1.3,.55*ss((to-.8)/1.2),-.5)
    S,cx=capa_()
    if n=='titan':
        r_=random.Random(3)
        for k_ in range(60): x0=r_.uniform(-60,w3+60); q=(r_.random()+t*r_.uniform(.20,.30))%1.15; dib.gota(cx,x0+20*math.sin(t+k_),q*h3*1.1-40,r_.uniform(5,12),.75)
    if n in('pluton','europa'): dib.nieve(cx,t,90,.15,.8)
    if n in('venus','mercurio') and not noc:
        r_=random.Random(8)
        for k_ in range(46): x0=r_.uniform(0,w3); v_=r_.uniform(.10,.26); q=(r_.random()+t*v_)%1.; x_,y_=x0+40*math.sin(t*1.7+k_),h3*(1.02-q*.95); r2=r_.uniform(2,5.5)*(1-q*.6); cx.arc(x_,y_,r2*2.6,0,7); cx.set_source_rgba(1,.45,.08,.22*(1-q)); cx.fill(); cx.arc(x_,y_,r2,0,7); cx.set_source_rgba(1,.80,.35,.9*(1-q)); cx.fill()
    if n in('luna','marte'):
        r_=random.Random(8)
        for k_ in range(34): x0=r_.uniform(0,w3); q=(x0+t*r_.uniform(16,60))%(w3+40)-20; cx.arc(q,r_.uniform(300,h3)+12*math.sin(t+k_),r_.uniform(1.5,4),0,7); cx.set_source_rgba(1,.95,.88,.35); cx.fill()
    if cae is not None and cae>.05 or n=='nubes' and ciu is None and u0<2.6:
        r_=random.Random(int(t*30)); sg=1 if cae is not None else -1
        for k_ in range(30): x0,y0,q=r_.uniform(0,w3),r_.uniform(-200,h3),r_.uniform(180,460); cx.move_to(x0,y0); cx.line_to(x0,y0+q)
        cx.set_source_rgba(1,1,1,.30 if sg>0 else .28*(1-ss((u0-1.7)/.9))); cx.set_line_width(6); cx.stroke()
    f=fx(s,'temp',t,.7)
    mezcla(F,S); brillo_(F)
    F=cv2.multiply(F,VIG,scale=1/255)
    if f: F=termo2(F,t,f)
    f=fx(s,'pop',t,.45)
    if f and f[0]>=f[1]*f[3]-.05: q=f[0]-f[1]*f[3]+.05; e=f[1]*(1-f[3])+.30; tx_=f[2].replace('_',' '); tam=min(150,1500/ancho(tx_,1.)); golpe(F,q,tx_,960,125+5*math.sin(t*2.3),tam,'rojo' if tx_ in('NEVER',) else 'oro',-.02+.01*math.sin(t*1.7),e)
    if s['id']=='j1' and cae is not None and cae>.12 and cae<1.9: golpe(F,cae-.12,'NO FLOOR!',960,130,170,'rojo',-.04,1.6)
    if s['id']=='v3' and ciu is not None: golpe(F,ciu-.5,'FLOATING CITY',960,130,130,'oro',-.02,3.2)
    if s['id']=='v3' and fx(s,'sube',t,.5): q=fx(s,'sube',t,.5); numero(F,q[0]-.9,54,1560,200,170,'oro',suf=' km UP',dur=1.1,d=q[1]-.5)
    return F
def termo2(F,t,f):
    S,cx=capa_(); b=termo(cx,t,*f[:3]); mezcla(F,S)
    if b: pon(F,*b)
    return F
