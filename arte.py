"""estilo Atlas of War: mar azul, relieve suave, todos los países con su bandera, paneles crema, letra Lilita"""
from motor import *
import motor as MT
TIN='#15202e';CRE='#fff6dc';NAV='#152a5c'
MT._T['Lil']=skia.Typeface.MakeFromFile(D+'fuentes/Lil.ttf')
_f0=MT.fuente
_ESC={'A':.86,'B':.95,'M9':1.06,'M8':1.06,'M6':1.04}
def _lil(s):return all(MT._T['Lil'].unicharToGlyph(ord(q)) for q in s if q!=' ')
def _fu(n,tam,s=None):
    if n not in _ESC or (s is not None and not _lil(s)):return _f0(n,tam)
    k=('Lil',n,round(tam*4))
    if k not in MT._F:f=skia.Font(MT._T['Lil'],tam*_ESC[n]);f.setSubpixel(True);f.setEdging(skia.Font.Edging.kAntiAlias);MT._F[k]=f
    return MT._F[k]
def fuente(n,tam):return _fu(n,tam)
def ancho(s,n,tam):return _fu(n,tam,s).measureText(s)
def texto(c,s,x,y,n='M8',tam=40,color='#ffffff',a=1.,al='c',borde=None,bw=None,sombra=True,extr=0,extc='#10243c'):
    if a<=0:return 0
    f=_fu(n,tam,s);w=f.measureText(s);x0=x-(w/2 if al=='c' else w if al=='r' else 0);b=skia.TextBlob.MakeFromString(s,f)
    if not b:return 0
    if borde and str(borde).lower() in('#ffffff','#fff'):
        c.drawTextBlob(b,x0,y+tam*.05,pt(TIN,a,w=tam*.26));c.drawTextBlob(b,x0,y,pt('#ffffff',a,w=tam*.15))
    elif borde:c.drawTextBlob(b,x0,y+tam*.05,pt(TIN,a,w=tam*.2));c.drawTextBlob(b,x0,y,pt(TIN,a,w=tam*.2))
    p=pt(color,a)
    if borde and color in('#ffd23f','#ffffff'):
        k=('#ffe14d','#ff9a1a') if color=='#ffd23f' else('#ffffff','#e4ecf5');p.setShader(skia.GradientShader.MakeLinear([skia.Point(0,y-tam*.62),skia.Point(0,y)],[col(q,1) for q in k]));p.setAlphaf(a)
    c.drawTextBlob(b,x0,y,p);return w
MT.fuente,MT.ancho,MT.texto=fuente,ancho,texto
class _C2(Capa):
    @property
    def im(s):
        if s._i is None:
            a=cv2.imread(D+s.pre+'_'+s.nom+'.jpg',cv2.IMREAD_REDUCED_COLOR_2 if s.nom=='mundo' and s.pre=='r' and os.environ.get('LIGERO') else cv2.IMREAD_COLOR);h,w=a.shape[:2];al=np.full((h,w),255,np.uint8)
            if s.nom!='mundo':
                n=int(min(h,w)*.05);r=np.clip(np.arange(w)/n,0,1);r=np.minimum(r,r[::-1]);q=np.clip(np.arange(h)/n,0,1);q=np.minimum(q,q[::-1]);r,q=[z*z*(3-2*z) for z in(r,q)];al=(np.outer(q,r)*255).astype(np.uint8)
            b=np.dstack([a,al]);del a;s._i=skia.Image.fromarray(b,colorType=skia.kBGRA_8888_ColorType,copy=True).withDefaultMipmaps()
        return s._i
# territorios sin bandera propia o en disputa: gris neutro
GRISES={'EH','KAS','CYN','SOL','BRT','SPI'}
_BF={}
def _flag(k):
    if k not in _BF:
        f=D+'banderas/'+k.lower()+'.svg';_BF[k]=bandera(k.lower()) if os.path.exists(f) and k not in GRISES else None
    return _BF[k]
class Mapa2(Mapa):
    """fondo + todos los países pintados. fuera: claves que hoy no se pintan (son protagonistas de la escena)"""
    def __init__(s,W,H,G):
        super().__init__(W,H);J=json.load(open(D+'capas.json'));s.L={}
        for pre in 'br':
            s.L[pre]=[];
            for n in J:q=_C2(n,J);q.pre=pre;s.L[pre].append(q)
            s.L[pre].sort(key=lambda z:z.ppd)
        s.P={k:Geo(v['g'],k) for k,v in paises().items() if k not in('AQ','KAB')};[s.P.__setitem__(k,G[k]) for k in('UA','RU','IN','PK','KZ')];s.P['KAS']=G['KAS'];s.C={}
        for k,g in s.P.items():
            m=max(g.g.geoms,key=lambda q:q.area) if hasattr(g.g,'geoms') else g.g;b=m.bounds;s.C[k]=(b[0],Y(b[3]),b[2],Y(b[1]))
        s.O=sorted(s.P,key=lambda k:-s.P[k].g.area)
    def capas(s,c,v,pre,p):
        c.save();c.concat(v.m)
        for z in s.L[pre]:
            if z.nom!='mundo' and (v.s<z.ppd*.45 or not v.ve((z.x0,z.y0,z.x1,z.y1))):continue
            q=skia.Paint(p);a=1 if z.nom=='mundo' else ss((v.s/z.ppd-.45)/.3)
            if pre=='r' and z.nom=='mundo' and any(k.nom!='mundo' and v.s>k.ppd*.75 and k.x0+k.fx<v.vb[0] and k.x1-k.fx>v.vb[2] and k.y0+k.fx<v.vb[1] and k.y1-k.fx>v.vb[3] for k in s.L[pre]):continue
            q.setAlphaf(p.getAlphaf()*a)
            for off in((0,360,-360) if z.nom=='mundo' else(0,)):
                if z.x1+off<v.vb[0] or z.x0+off>v.vb[2]:continue
                c.drawImageRect(z.im,skia.Rect.MakeLTRB(z.x0+off,z.y0,z.x1+off,z.y1),LIN,q)
        c.restore()
    def fondo(s,c,v,fuera=(),t=0,al=1.,osc=.30):
        c.clear(col('#26588b'));s.capas(c,v,'b',skia.Paint())
        N=col('#0d2550');k_=1-osc;F_=skia.ColorFilters.Matrix([k_,0,0,0,osc*13/255,0,k_,0,0,osc*37/255,0,0,k_,0,osc*80/255,0,0,0,1,0]);s.olas(c,v,t);bw=max(1.1,min(2.6,v.s*.03))
        c.save();c.concat(v.m)
        for off in(0,360,-360):
            if off and not(v.vb[0]<-180 and off<0 or v.vb[2]>180 and off>0):continue
            c.save();c.translate(off,0)
            for k in s.O:
                g=s.P[k];b=g.box
                if b[2]+off<v.vb[0] or b[0]+off>v.vb[2] or b[3]<v.vb[1] or b[1]>v.vb[3] or max(b[2]-b[0],b[3]-b[1])*v.s<2.5:continue
                p=g.p(v.s)
                if k in fuera:c.drawPath(p,pt('#8fb56b',.0));continue
                im=_flag(k)
                if k=='NP':c.drawPath(p,pt(mez('#dc143c','#0d2550',osc),al))
                if im is None:c.drawPath(p,pt(mez('#8a93a0','#0d2550',osc),al))
                else:
                    q=s.C[k];w,h=q[2]-q[0],q[3]-q[1];r=im.width()/im.height();Wf,Hf=(w,w/r) if w/h>r else(h*r,h);R=skia.Rect.MakeXYWH((q[0]+q[2]-Wf)/2,(q[1]+q[3]-Hf)/2,Wf,Hf)
                    # la bandera como textura con bordes repetidos: cubre también islas y territorios lejanos
                    m=skia.Matrix();m.setScale(Wf/im.width(),Hf/im.height());m.postTranslate(R.left(),R.top());z=skia.Paint(AntiAlias=True);z.setShader(im.makeShader(skia.TileMode.kClamp,skia.TileMode.kClamp,LIN,m));z.setAlphaf(al);z.setColorFilter(F_);c.drawPath(p,z)
                c.drawPath(p,pt(TIN,.85,w=bw/v.s))
            c.restore()
        c.restore()
        q=skia.Paint();q.setBlendMode(BM.kSoftLight);q.setAlphaf(1.);s.capas(c,v,'r',q)
    def olas(s,c,v,t):
        """rizos blancos que respiran, solo se ven en el mar porque los países van encima"""
        st=2**round(math.log2(230/v.s));x0,y0,x1,y1=v.vb;L=pt('#ffffff',.20,w=2.6)
        for i in range(int(x0//st),int(x1//st)+1):
            for j in range(int(y0//st),int(y1//st)+1):
                h=math.sin(i*127.1+j*311.7)*43758.5453;h-=math.floor(h)
                if h>.5:continue
                X,Y_=v.xy(*((i+h*1.6)*st,inv((j+.3+h)*st))) if abs((j+.3+h)*st)<130 else(-99,-99);X+=math.sin(t*.8+h*40)*9;r=9+6*h;p=skia.Path();p.moveTo(X-r*2,Y_);p.quadTo(X-r,Y_-r,X,Y_);p.quadTo(X+r,Y_-r,X+r*2,Y_);c.drawPath(p,L)
    def relieve(s,c,v):
        q=skia.Paint();q.setBlendMode(BM.kSoftLight);q.setAlphaf(1.);s.capas(c,v,'r',q)
    def pegar(s,c,v,a=1):s.capas(c,v,'b',skia.Paint())
def panel(c,R,r=20,f=CRE,b=TIN,lw=6,sh=8,a=1.):
    if sh:c.save();c.translate(sh*.5,sh);c.drawRRect(skia.RRect.MakeRectXY(R,r,r),pt('#0a121e',.35*a));c.restore()
    q=skia.RRect.MakeRectXY(R,r,r);c.drawRRect(q,pt(f,a));c.drawRRect(q,pt(b,a,w=lw))
OSCU={'#ffffff':TIN,'#ffd23f':'#e8730c','#bfe6ff':'#2f7fd6','#8fd3f5':'#2f7fd6','#2fd27a':'#239a4c','#3aa0ff':'#2f7fd6','#ff3b46':'#e8323c'}
