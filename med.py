"""med.py: fotos, documentos y vídeos históricos sobre el mapa, en el tiempo NUEVO (voz). Ver plan.py"""
import os,json
from cap import *
import cap
A_=os.path.join(os.path.dirname(os.path.abspath(__file__)),'fotos/')
RJ=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'reloj.json')));KN=RJ['K'];SS=RJ['S'];TN=RJ['T']
_kn=np.array([k[0] for k in KN]);_ko=np.array([k[1] for k in KN])
def viejo(t):return float(np.interp(t,_kn,_ko))
def nuevo(t):return float(np.interp(t,_ko,_kn))
def fr(s,desde=0):
    """índice de la primera frase que contiene s"""
    q=s.replace('*','')
    for x in SS[desde:]:
        if q in x['s'].replace('*',''):return x['k']
    raise KeyError(s)
def t0(k):return SS[k]['t']
def tf(k):return SS[k]['t']+SS[k]['d']
_im={}
def foto_im(n):
    if n not in _im:
        if len(_im)>6:_im.pop(next(iter(_im)))
        f=A_+n+'.jpg'
        if os.path.exists(f):a=cv2.imread(f)
        else:
            r=np.random.default_rng(abs(hash(n))%999);a=cv2.resize(r.integers(40,210,(6,8,3),dtype=np.uint8),(1800,1300),interpolation=cv2.INTER_CUBIC);cv2.putText(a,n,(200,700),0,5,(255,255,255),12)
        _im[n]=skia.Image.fromarray(np.dstack([a,np.full(a.shape[:2],255,np.uint8)]),colorType=skia.kBGRA_8888_ColorType,copy=True).withDefaultMipmaps()
    return _im[n]
_vd={}
def video_im(n,t):
    """fotograma del clip n en el segundo t (lectura secuencial)"""
    f=A_+n+'.mp4'
    if not os.path.exists(f):return foto_im(n)
    if n not in _vd:q=cv2.VideoCapture(f);_vd[n]=[q,-1,None,q.get(cv2.CAP_PROP_FPS) or 24,int(q.get(cv2.CAP_PROP_FRAME_COUNT))]
    q=_vd[n];i=min(q[4]-1,max(0,int(t*q[3]+1e-6)))
    if i!=q[1]:
        if i<q[1] or i>q[1]+40:q[0].set(cv2.CAP_PROP_POS_FRAMES,i);q[1]=i-1
        while q[1]<i:
            ok,a=q[0].read();q[1]+=1
            if ok:q[2]=a
        a=q[2];q.append(None) if len(q)<6 else 0;q[5]=skia.Image.fromarray(np.dstack([a,np.full(a.shape[:2],255,np.uint8)]),colorType=skia.kBGRA_8888_ColorType,copy=True).withDefaultMipmaps()
    return q[5]
_gr=None
def grano(c,t,a=.10,R=None):
    global _gr
    if _gr is None:
        r=np.random.default_rng(1);_gr=[]
        for _ in range(5):
            g=np.clip(128+cv2.GaussianBlur(r.standard_normal((512,512)).astype(np.float32),(0,0),.8)*70,0,255).astype(np.uint8);_gr.append(skia.Image.fromarray(np.dstack([g,g,g,np.full_like(g,255)]),colorType=skia.kBGRA_8888_ColorType,copy=True))
    i=int(t*24);m=skia.Matrix.Translate((i*137)%512,(i*211)%512);m.preScale(1.6,1.6);p=skia.Paint();p.setShader(_gr[i%5].makeShader(skia.TileMode.kRepeat,skia.TileMode.kRepeat,LIN,m));p.setBlendMode(BM.kOverlay);p.setAlphaf(a);c.drawRect(R or skia.Rect.MakeWH(W,H),p)
TONO=skia.ColorFilters.Matrix([1.10,.03,.0,0,-.018, .02,1.07,.01,0,-.022, .0,.03,.98,0,-.018, 0,0,0,1,0])
NEUT=skia.ColorFilters.Matrix([1.06,0,0,0,-.015, 0,1.06,0,0,-.015, 0,0,1.06,0,-.015, 0,0,0,1,0])
def cubre(c,im,R,fx=.5,fy=.5,z=1.,filt=None,a=1.):
    """dibuja im llenando R, centrada en el foco (fx,fy) con zoom z"""
    w,h=im.width(),im.height();s=max(R.width()/w,R.height()/h)*z;sw,sh=R.width()/s,R.height()/s;x=cl(fx*w-sw/2,0,w-sw);y=cl(fy*h-sh/2,0,h-sh)
    p=skia.Paint(AntiAlias=True);p.setAlphaf(cl(a))
    if filt:p.setColorFilter(filt)
    c.drawImageRect(im,skia.Rect.MakeXYWH(x,y,sw,sh),R,CUB if s>.9 else LIN,p,skia.Canvas.kFast_SrcRectConstraint);return x,y,s
def polvo(c,t,a=1.,n=30,sem=0):
    r=np.random.default_rng(sem).random((n,5))
    for q in r:
        z=.4+q[2]*1.6;x=(q[0]*W+t*26*z+60*math.sin(t*.5+q[3]*9))%W;y=(q[1]*H-t*18*z)%H;c.drawCircle(x,y,2+5*z,pt('#fff3d8',.20*a*(.5+.5*math.sin(t*1.3+q[4]*9)),blur=2+3*z,bm=BM.kPlus))
def luz_barre(c,t,d,a=.5):
    x=lerp(-.4,1.4,t/d)*W;p=skia.Paint();p.setShader(skia.GradientShader.MakeLinear([skia.Point(x-900,0),skia.Point(x+900,500)],[col('#ffffff',0),col('#fff0d0',.55*a),col('#ffffff',0)],[0,.5,1]));p.setBlendMode(BM.kSoftLight);c.drawRect(skia.Rect.MakeWH(W,H),p)
def pie(c,s,sub,t,d,x=64,y=262):
    """rótulo de la foto: sitio y fecha + qué es"""
    k=env(t,.25,d,.4,.25)
    if k<=0 or not s:return
    g=eo((t-.25)/.45);w=max(ancho(s,'M9',50),ancho(sub or '','M6',38));c.save();c.translate(-50*(1-g),0)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x-22,y-58,w+66,130 if sub else 82),14,14),pt('#04101e',.62*k));c.drawRect(skia.Rect.MakeXYWH(x-22,y-58,9,(130 if sub else 82)*g),pt(ORO,k))
    texto(c,s,x+8,y,'M9',50,'#ffffff',k,'l');
    if sub:texto(c,sub,x+8,y+50,'M6',38,'#d5e2ee',k,'l')
    c.restore()
FO=[]
def pon(tipo,a,b,**k):FO.append(dict(tipo=tipo,a=a,b=b,**k))
def capa_llena(c,e,t,v):
    """foto o vídeo a pantalla completa con cámara viva; entra desde un punto del mapa o barriendo"""
    d=e['b']-e['a'];u=cl(t/d);en=e.get('en','iris');sa=e.get('sa','zoom');te=.55
    ge=1. if en=='corte' else eio(t/te);gs=0. if sa=='corte' else ei((t-d+.42)/.42);K=e.get('K') or [(.5,.5,1.02),(.5,.5,1.16)]
    n=len(K)-1;q=u*n;i=min(n-1,int(q));f=q-i;f=ss(f) if n>1 else f;fx,fy,z=[lerp(a,b,f) for a,b in zip(K[i],K[i+1])]
    R=skia.Rect.MakeWH(W,H);im=video_im(e['n'],e.get('v0',0)+t*e.get('vel',1.)) if e.get('vid') else foto_im(e['n'])
    c.save();al=1.
    if ge<1 and en=='iris':
        x,y=v.xy(*e['de']) if e.get('de') and not isinstance(v,Globo) else (W/2,H*.45);x=cl(x,W*.1,W*.9);y=cl(y,H*.12,H*.88);r=skia.Rect.MakeLTRB(lerp(x-4,0,ge),lerp(y-3,0,ge),lerp(x+4,W,ge),lerp(y+3,H,ge));rr=skia.RRect.MakeRectXY(r,40*(1-ge),40*(1-ge))
        c.drawRRect(rr,pt('#000000',.7*(1-ge),blur=60));c.clipRRect(rr,skia.ClipOp.kIntersect,True);z*=1+.5*(1-ge)
    elif ge<1:
        s_=1 if en=='der' else -1;c.translate(s_*W*(1-ge),0)
    if gs>0:
        if sa=='zoom':z*=1+.55*gs;al=1-gs
        elif sa=='izq':c.translate(-W*gs,0)
    if al<1:c.saveLayerAlpha(None,int(255*al))
    fl=None if e.get('tono')==0 else NEUT if e.get('color') else TONO;ar=im.width()/im.height()
    if not e.get('cub') and ar<1.05:
        cubre(c,im,R,.5,.5,1.25,skia.ColorFilters.Compose(filtro(.7,.42),fl) if fl else filtro(.7,.42));c.drawRect(R,pt('#02080f',.35));hh=H*e.get('alto',.80)*(.97+.06*u);ww=hh*ar
        if ww>W*.86:ww=W*.86*(.97+.06*u);hh=ww/ar
        cx=W*e.get('cx',.5);Q=skia.Rect.MakeXYWH(cx-ww/2,H*.44-hh/2,ww,hh);c.drawRect(Q.makeOutset(14,14),pt('#000000',.7,blur=40));c.drawRect(Q.makeOutset(12,12),pt('#f3ead6'));cubre(c,im,Q,fx,fy,max(1.,z*.98),fl)
    else:
        x0,y0,s=cubre(c,im,R,fx,fy,z,fl)
        for m in e.get('marca',()):
            g=eo((t-m[0])/.6)
            if g>0:X0,Y0,X1,Y1=[(m[1]*im.width()-x0)*s,(m[2]*im.height()-y0)*s,(m[3]*im.width()-x0)*s,(m[4]*im.height()-y0)*s];c.drawRect(skia.Rect.MakeLTRB(X0,Y0,lerp(X0,X1,g),Y1),pt('#ffd92e',.75,bm=BM.kMultiply))
    luz_barre(c,t,d,.6 if not e.get('color') else .3);grano(c,t,.16 if not e.get('color') else .06)
    if not e.get('color'):polvo(c,t,1.,26,len(e['n']))
    vineta(c,W,H,.42)
    if not e.get('tit'):degrada(c,W,H,0,H*.26,'#02080f',.62,True)
    if e.get('tit'):oscuro(c,W,H,.42,'#04101e')
    if al<1:c.restore()
    if ge<1 and en=='iris':c.restore();c.save();c.drawRRect(rr,pt('#ffffff',1-ge*.9,w=9))
    c.restore()
def capa_marco(c,e,t,v):
    """una o varias copias en papel que caen sobre el mapa oscurecido; L: (foto, x, y, ancho, giro, retraso, rótulo)"""
    d=e['b']-e['a'];k=env(t,0,d,.35,.35);oscuro(c,W,H,.50*k)
    for j,(n,x,y,w,gi,dt,s) in enumerate(e['L']):
        z=t-dt
        if z<=0:continue
        im=video_im(n,z) if e.get('vid') else foto_im(n);g=eb(z/.5,1.1);so=ei((t-d+.35)/.35);A=w*W;ar=im.width()/im.height();ar=ar if e.get('libre') else min(max(ar,.72),1.75);h=A/ar;b=A*.028
        c.save();c.translate(W*x,H*y+so*H*.9-(1-eo(z/.45))*H*.25);r=math.radians(lerp(gi*4,gi,eo(z/.6))+.5*math.sin(t*.7+j));ti=.10*math.sin(t*.55+j*2);f=2600.
        c.scale(1.25-.25*g+.012*z,1.25-.25*g+.012*z);c.concat(skia.Matrix.MakeAll(math.cos(r),-math.sin(r),0,math.sin(r),math.cos(r),0,ti/f*1.6,.04/f,1));aa=cl(z/.12)
        Q=skia.Rect.MakeXYWH(-A/2-b,-h/2-b,A+2*b,h+2*b+(76 if s else 0));c.save();c.translate(18,34);c.drawRect(Q,pt('#000000',.6*aa,blur=34));c.restore();c.drawRect(Q,pt('#f6efdf',aa));R=skia.Rect.MakeXYWH(-A/2,-h/2,A,h);cubre(c,im,R,.5,.5,1.02+.015*z,NEUT if e.get('color') else TONO,aa)
        p=skia.Paint();p.setShader(skia.GradientShader.MakeLinear([skia.Point(-A/2,-h/2),skia.Point(A/2,h/2)],[col('#ffffff',.18*aa),col('#ffffff',0),col('#000000',.18*aa)],[0,.45,1]));c.drawRect(R,p)
        if s:texto(c,s,0,h/2+b+44,'Mi',46,'#2a2622',aa,sombra=False)
        c.restore()
def capa_bolsa(c,e,t,v):
    """índice Dow Jones 1921-1932 dibujándose"""
    d=e['b']-e['a'];k=env(t,0,d,.35,.35);oscuro(c,W,H,.55*k);X0,X1,Y0,Y1=W*.12,W*.88,H*.28,H*.76;D_=e['D'];a0,a1=D_[0][0],D_[-1][0];mx=400
    f=lerp(e['f0'],e['f1'],eio(t/e.get('sube',d*.8)));px=lambda a,b:(lerp(X0,X1,(a-a0)/(a1-a0)),lerp(Y1,Y0,b/mx))
    for y in(100,200,300):yy=px(a0,y)[1];c.drawLine(X0,yy,X1,yy,pt('#8fb0cc',.25*k,w=2));texto(c,str(y),X0-24,yy+14,'M8',40,'#9fb8cc',k,'r')
    for y in range(int(a0)+1,int(a1)+1,2):texto(c,str(y),px(y,0)[0],Y1+62,'M8',40,'#9fb8cc',k)
    A_=np.linspace(a0,lerp(a0,a1,f),160);B_=np.interp(A_,*zip(*D_));P=np.array([px(a,b) for a,b in zip(A_,B_)]);cae=A_[-1]>1929.68;cc='#ff5a4a' if cae else '#5fe08a'
    q=skia.Path();q.addPoly([skia.Point(*map(float,p)) for p in P]+[skia.Point(float(P[-1][0]),Y1),skia.Point(X0,Y1)],True);p=skia.Paint(AntiAlias=True);p.setShader(skia.GradientShader.MakeLinear([skia.Point(0,Y0),skia.Point(0,Y1)],[col(cc,.45*k),col(cc,.03*k)]));c.drawPath(q,p);linea(c,P,1.,cc,11,.8,k);c.drawCircle(*map(float,P[-1]),18,pt('#ffffff',k));c.drawCircle(*map(float,P[-1]),44+10*math.sin(t*6),pt(cc,.35*k))
    texto(c,'DOW JONES INDUSTRIAL AVERAGE',X0,Y0-66,'M9',54,'#ffffff',k,'l');texto(c,f'{B_[-1]:.0f}',X1,Y0-46,'A',120,cc,k,'r',extr=4)
def capa_pobl(c,e,t,v):
    """población 1790-2025"""
    d=e['b']-e['a'];k=env(t,0,d,.35,.35);oscuro(c,W,H,.60*k);X0,X1,Y0,Y1=W*.10,W*.90,H*.20,H*.77;Q=[p for p in POB if 1790<=p[0]<=2025.5];f=eio(t/(d*.8));px=lambda a,b:(lerp(X0,X1,(a-1790)/235.5),lerp(Y1,Y0,b/3.7e8))
    for y in(1e8,2e8,3e8):yy=px(1790,y)[1];c.drawLine(X0,yy,X1,yy,pt('#8fb0cc',.25*k,w=2));texto(c,f'{y/1e6:.0f}M',X0-20,yy+14,'M8',40,'#9fb8cc',k,'r')
    for y in range(1800,2026,50):texto(c,str(y),px(y,0)[0],Y1+62,'M8',42,'#9fb8cc',k)
    A_=np.linspace(1790,lerp(1790,2025.5,f),200);B_=np.interp(A_,*zip(*Q));P=np.array([px(a,b) for a,b in zip(A_,B_)]);q=skia.Path();q.addPoly([skia.Point(*map(float,p)) for p in P]+[skia.Point(float(P[-1][0]),Y1),skia.Point(X0,Y1)],True);p=skia.Paint(AntiAlias=True);p.setShader(skia.GradientShader.MakeLinear([skia.Point(0,Y0),skia.Point(0,Y1)],[col(ORO,.55*k),col(ORO,.05*k)]));c.drawPath(q,p);linea(c,P,1.,ORO,11,.8,k);c.drawCircle(*map(float,P[-1]),18,pt('#ffffff',k))
    texto(c,f'{B_[-1]/1e6:.1f} MILLION',W*.40,H*.36,'A',190,'#ffffff',k,extr=6);texto(c,'PEOPLE IN THE UNITED STATES',W*.40,H*.36+74,'M9',52,ORO,k)
CAPAS=dict(llena=capa_llena,marco=capa_marco,bolsa=capa_bolsa,pobl=capa_pobl)
def tapa(e,t):
    """¿la foto cubre del todo el mapa?"""
    return e['tipo']=='llena' and t-e['a']>=(0 if e.get('en')=='corte' else .56) and t<e['b']-(0 if e.get('sa')=='corte' else .43)
def pinta_fotos(c,t,v):
    for e in FO:
        if e['a']<=t<e['b']:
            n=c.save()
            try:CAPAS[e['tipo']](c,e,t-e['a'],v)
            except Exception as x:
                import traceback;print('ERROR foto',round(t,2),e.get('n'),repr(x)[:120],traceback.extract_tb(x.__traceback__)[-1][1],flush=True)
            c.restoreToCount(n)
def pies(c,t):
    for e in FO:
        if e['a']<=t<e['b'] and e.get('pie') and e['tipo']=='llena':pie(c,*e['pie'],t-e['a'],e['b']-e['a'],64,H*.77 if e.get('bajo') else 262)
def con_foto(t):return any(e['a']+.15<=t<e['b']-.2 and e['tipo'] in('llena','bolsa','pobl') for e in FO)
def con_marco(t):return any(e['a']<=t<e['b']-.1 and e['tipo']=='marco' for e in FO)
def subt(c,t):
    """subtítulo con cada palabra en su momento real"""
    i=int(np.searchsorted([x['t'] for x in SS],t,side='right'))-1
    if i<0:return
    x=SS[i];u=t-x['t'];d=x['d'] if i+1<len(SS) and abs(SS[i+1]['t']-x['t']-x['d'])<.05 else min(x['d'],x['h']+.6)
    if u>=d:return
    if 'P' not in x:
        P=[];on=False
        for w in x['s'].split():
            on=on or w.startswith('*');P.append((w.replace('*',''),on));on=on and not w.rstrip('.,!?:;’”"').endswith('*')
        # trozos de hasta 2 líneas: se parte la frase larga por la puntuación
        n='M8';tam=82;sp=ancho(' ',n,tam)*1.05;q=[ancho(w,n,tam)+sp for w,_ in P];TT=sum(q);T_=max(1,math.ceil(TT/(W*.72)));tro=[];ini=0;ac=0
        for j,(w,o) in enumerate(P):
            ac+=q[j];resto=len(P)-1-j
            if len(tro)<T_-1 and resto>=2 and (ac>=TT/T_*1.02 or (ac>=TT/T_*.72 and w[-1] in ',.;:?!…')):tro.append((ini,j+1));ini=j+1;ac=0
        tro.append((ini,len(P)));x['P'],x['tr']=P,tro
    P=x['P'];j=max([m for m,(a,b) in enumerate(x['tr']) if x['w'][a]-.06<=u] or [0]);a,b=x['tr'][j];fin=x['w'][x['tr'][j+1][0]]-.06 if j+1<len(x['tr']) else d;n='M8';tam=82;sp=ancho(' ',n,tam)*1.05;q=[ancho(w,n,tam) for w,_ in P[a:b]];X=(W-sum(q)-sp*(b-a-1))/2;y=H*.905;f=1-ei((u-fin+.12)/.12) if fin-u<.12 else 1
    for m in range(a,b):
        g=cl((u-x['w'][m]+.04)/.13);w,o=P[m];act=cl((u-x['w'][m]+.04)/.13)*(1-cl((u-x['w'][m]-.28)/.2))
        en=cl((u-x['w'][a]+.16)/.14)
        if g<1:texto(c,w,X+q[m-a]/2,y,n,tam,'#c9d6e2',.50*en*(1-g)*f,'c',borde='#06111d',bw=tam*.17)
        if g>0:
            e=1+.07*act;c.save();c.translate(X+q[m-a]/2,y);c.scale(e,e);texto(c,w,0,0,n,tam,'#ffd23f' if o else '#ffffff',eo(g)*f,'c',borde='#06111d',bw=tam*.17);c.restore()
        X+=q[m-a]+sp
