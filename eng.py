import sys,os,json,math
AQ=os.path.dirname(os.path.abspath(__file__))
for p in(os.path.join(AQ,'plantilla_mapa'),'/home/claude/plantilla_mapa'):
    if os.path.isdir(p):sys.path.insert(0,p);break
sys.path.insert(0,AQ)
from motor import *
import motor as MT
from shapely.ops import unary_union
W,H,FPS=1920,1080,60
CRE='#fff6dc';INK='#15202e';AM='#ffc928';RO='#ff3b46';BL='#ffffff';VE='#2fd27a';NG='#0b0f14'
_im={}
def _dec(b):
    a=cv2.imdecode(np.frombuffer(b,np.uint8),cv2.IMREAD_UNCHANGED)
    if a.ndim==2:a=cv2.cvtColor(a,cv2.COLOR_GRAY2BGRA)
    if a.shape[2]==3:a=np.dstack([a,np.full(a.shape[:2],255,np.uint8)])
    return ski(a)
def ski(a,pre=True):
    a=a.astype(np.float32)
    if pre:a[...,:3]*=a[...,3:]/255
    return skia.Image.fromarray(np.ascontiguousarray(a.round().astype(np.uint8)),colorType=skia.kBGRA_8888_ColorType,copy=True).withDefaultMipmaps()
def _nepal():
    import cairosvg
    F=cv2.imdecode(np.frombuffer(cairosvg.svg2png(url=MT.D+'banderas/np.svg',output_height=700),np.uint8),cv2.IMREAD_UNCHANGED).astype(np.float32);h,w=F.shape[:2]
    o=np.empty((700,1100,3),np.float32);o[:]=(60,20,220);x=(1100-w)//2;al=F[...,3:]/255 if F.shape[2]==4 else np.ones((h,w,1));o[:,x:x+w]=o[:,x:x+w]*(1-al)+F[...,:3]*al;return o.astype(np.uint8)
def bandera(cc,px=640):
    if ('b',cc) not in _im:
        import cairosvg
        if cc=='np':_im['b',cc]=skia.Image.fromarray(np.ascontiguousarray(np.dstack([_nepal(),np.full((700,1100),255,np.uint8)])),colorType=skia.kBGRA_8888_ColorType,copy=True).withDefaultMipmaps()
        else:_im['b',cc]=_dec(cairosvg.svg2png(url=MT.D+f'banderas/{cc}.svg',output_width=960))
    return _im['b',cc]
def icono(n,color='#ffffff',px=256):
    if (n,color) not in _im:
        import cairosvg
        if MT._IC is None:MT._IC=json.load(open(MT.D+'iconos.json'))['icons']
        _im[n,color]=_dec(cairosvg.svg2png(bytestring=('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">'+MT._IC[n]['body'].replace('currentColor',color)+'</svg>').encode(),output_width=256,output_height=256))
    return _im[n,color]
MT.bandera=bandera;MT.icono=icono
# ---------- bola: bandera envuelta en esfera con luz, borde y brillo
def bola_img(cc):
    if ('o',cc) in _im:return _im['o',cc]
    n=720;f=os.path.join(AQ,'cache',cc+'.png')
    if os.path.exists(f):o=cv2.imread(f,cv2.IMREAD_UNCHANGED)
    else:
        import cairosvg
        F=cv2.imdecode(np.frombuffer(cairosvg.svg2png(url=MT.D+f'banderas/{cc}.svg',output_width=1200),np.uint8),cv2.IMREAD_UNCHANGED)
        if F.ndim==2:F=cv2.cvtColor(F,cv2.COLOR_GRAY2BGRA)
        if F.shape[2]==4:F=(F[...,:3]*(F[...,3:]/255.)+255*(1-F[...,3:]/255.))
        if cc=='np':F=_nepal()
        F=F.astype(np.float32);h,w=F.shape[:2]
        y,x=np.mgrid[0:n,0:n].astype(np.float32);x=(x-n/2+.5)/(n/2-8);y=(y-n/2+.5)/(n/2-8);r=np.sqrt(x*x+y*y);z=np.sqrt(np.clip(1-r*r,0,1))
        lo=np.arctan2(x,z+1e-6);la=np.arcsin(np.clip(y,-1,1));cx=.36 if cc=='us' else .5
        u=cx*w+lo/np.pi*h*1.12;v=h/2+la/np.pi*h*1.0
        T=cv2.remap(F,u.astype(np.float32),v.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        L=np.array([-.45,-.62,.64]);d=np.clip(x*L[0]+y*L[1]+z*L[2],0,1);am=.50+.62*d;rim=np.clip(1-z,0,1)**3
        T=T*am[...,None];T+=np.array([255,190,120])*(.30*rim*np.clip(.3+y,0,1))[...,None]
        sp=np.clip(x*-.33+y*-.52+z*.79,0,1)**38;T+=255*.42*sp[...,None];T*=(1-.35*np.clip((y-.35)/.65,0,1)**2)[...,None]
        A=np.clip((1-r)*(n/2-8)+1,0,1);bo=np.clip((r-.965)*(n/2-8)/1.5,0,1);T=T*(1-bo[...,None])+np.array([22,16,14])*bo[...,None]
        o=np.dstack([np.clip(T,0,255),A*255]).astype(np.uint8);os.makedirs(AQ+'/cache',exist_ok=True);cv2.imwrite(f,o)
    _im['o',cc]=ski(o);return _im['o',cc]
LIN=MT.LIN if hasattr(MT,'LIN') else skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)
def ojos(c,r,t,ex,hab=0.,red=0.,mira=(0,0),sem=0,cejas=True,sep=.36,ey=-.10,tam=1.,ciego=False):
    """cara centrada en 0,0 para una bola/país de radio r. hab 0..1 abre la boca"""
    par=((t*.83+sem*.71)%2.9)<.10 or ((t*.83+sem*.71+.22)%8.7)<.09
    gu=ex in('guau','susto','grito');E=r*.235*tam*(1.18 if gu else 1);lw=max(2.5,r*.034)
    sm=ex=='listo';en=ex=='enfado';tr=ex in('triste','cansado');fe=ex in('feliz','risa')
    mx=mira[0]+.12*math.sin(t*1.1+sem);my=mira[1]+.10*math.sin(t*.9+sem*2)
    for s in(() if ciego else (-1,1)):
        X=s*r*sep*tam;Yy=r*ey
        c.save();c.translate(X,Yy)
        R=skia.Rect.MakeXYWH(-E,-E*1.14,2*E,2.28*E)
        if ex=='risa' or par:
            p=skia.Path();k=-1 if ex=='risa' else .55;p.moveTo(-E*.85,E*.1);p.quadTo(0,E*.95*k,E*.85,E*.1);c.drawPath(p,pt('#ffffff',.92,w=lw*3.6));c.drawPath(p,pt(NG,w=lw*1.9))
        else:
            c.drawOval(R,pt('#ffffff'));c.save();q=skia.Path();q.addOval(R);c.clipPath(q,skia.ClipOp.kIntersect,True)
            P=E*(.46 if gu else .60);px,py=mx*E*.42,my*E*.42+E*.05;c.drawCircle(px,py,P,pt('#161320'));c.drawCircle(px-P*.34,py-P*.38,P*.34,pt('#ffffff'));c.drawCircle(px+P*.34,py+P*.36,P*.15,pt('#ffffff',.85))
            if sm or tr or ex=='cansado':
                c.drawRect(skia.Rect.MakeXYWH(-E*1.2,-E*1.3,2.4*E,E*(1.02 if ex!='cansado' else 1.25)),pt('#241d2b',.93));
            c.restore();c.drawOval(R,pt(NG,w=lw*1.35))
        if cejas:
            an={'enfado':-22*s,'triste':20*s,'cansado':10*s,'susto':14*s,'listo':(-6 if s<0 else -14)}.get(ex,5*s);dy=-E*(1.62+(.42 if gu else .12 if hab>.25 else 0)+(.25 if sm and s>0 else 0))
            c.translate(0,dy);c.rotate(an);p=skia.Path();p.moveTo(-E*.95,E*.12);p.quadTo(0,-E*.30,E*.95,E*.12);b=pt(NG,w=max(4,r*.085));b.setStrokeCap(skia.Paint.kRound_Cap);c.drawPath(p,b)
        c.restore()
    # boca
    y=r*.40*tam+r*(ey+.10);w=r*.27*tam;h=hab*r*.36*tam;w*=1-.38*red*min(1,hab*2);p=skia.Path()
    if hab>.07:
        if en:p.addRoundRect(skia.Rect.MakeXYWH(-w,y-h*.35,2*w,h),w*.5,h*.45)
        elif gu:p.addOval(skia.Rect.MakeXYWH(-w*.75,y-h*.45,1.5*w,h*1.35))
        else:
            p.moveTo(-w,y-h*.12);p.quadTo(0,y-h*(.30 if tr else .02),w,y-h*.12);p.quadTo(w*.82,y+h*1.05,0,y+h*1.05);p.quadTo(-w*.82,y+h*1.05,-w,y-h*.12);p.close()
        c.drawPath(p,pt(NG,w=lw*2));c.drawPath(p,pt('#6e1220'));c.save();c.clipPath(p,skia.ClipOp.kIntersect,True);c.drawOval(skia.Rect.MakeXYWH(-w*.7,y+h*.45,w*1.4,h),pt('#f0687c'))
        if h>r*.09:c.drawRect(skia.Rect.MakeXYWH(-w,y-h*.45,2*w,h*.42),pt('#ffffff'))
        c.restore()
    elif gu:p.addOval(skia.Rect.MakeXYWH(-w*.36,y-r*.07,w*.72,r*.17));c.drawPath(p,pt(NG))
    else:
        k=-.16 if (en or tr or ex=='cansado') else .24 if (fe or ex=='orgullo') else .10
        p.moveTo(-w*.85,y);p.quadTo(w*(.25 if sm else 0),y+r*k*1.6,w*.85,y-(r*.07 if sm else 0));b=pt(NG,w=max(4,r*.052));b.setStrokeCap(skia.Paint.kRound_Cap);c.drawPath(p,pt('#ffffff',.55,w=max(4,r*.052)*1.9));c.drawPath(p,b)
    if ex in('feliz','risa'):
        for s in(-1,1):c.drawOval(skia.Rect.MakeXYWH(s*r*.60*tam-r*.11,r*.20,r*.22,r*.12),pt('#ff6f8f',.42,blur=r*.03))
def flor(c,x,y,r,col1='#ffcf2b',col2='#8a4a10',n=9,rot=0):
    c.save();c.translate(x,y);c.rotate(rot)
    for i in range(n):c.save();c.rotate(i*360/n);R=skia.Rect.MakeXYWH(-r*.24,-r,r*.48,r*.9);c.drawOval(R,pt(col1));c.drawOval(R,pt('#00000055' if 0 else '#b06a00',.5,w=max(1,r*.05)));c.restore()
    c.drawCircle(0,0,r*.34,pt(col2));c.restore()
def acces(c,a,r,t):
    if a=='flor':flor(c,r*.52,-r*.80,r*.26,rot=12*math.sin(t*2))
    elif a=='guirnalda':
        for i in range(15):
            u=i/14;an=math.radians(18+u*144);x,y=math.cos(an)*r*.93,r*.10+math.sin(an)*r*.84;c.drawCircle(x,y,r*.105,pt('#7a2c00'));c.drawCircle(x,y,r*.09,pt('#ff9a1f' if i%2 else '#ffc52e'));c.drawCircle(x-r*.02,y-r*.03,r*.035,pt('#ffe48a',.8))
    elif a=='cinta':
        p=skia.Path();p.moveTo(-r*.87,-r*.50);p.quadTo(0,-r*.74,r*.87,-r*.50);p.lineTo(r*.94,-r*.33);p.quadTo(0,-r*.56,-r*.94,-r*.33);p.close();c.drawPath(p,pt(NG,w=r*.05));c.drawPath(p,pt('#ffffff'));c.drawCircle(0,-r*.545,r*.075,pt('#d7263d'))
        for k in(-1,1):q=skia.Path();q.moveTo(r*.88,-r*.42);q.quadTo(r*1.18,-r*(.45+.1*k),r*1.30,-r*(.32-.16*k)+r*.05*math.sin(t*6+k));b=pt(NG,w=r*.11);c.drawPath(q,b);c.drawPath(q,pt('#ffffff',w=r*.075))
    elif a=='topi':
        p=skia.Path();p.moveTo(-r*.55,-r*.72);p.lineTo(-r*.40,-r*1.17);p.quadTo(r*.05,-r*1.34,r*.46,-r*1.08);p.lineTo(r*.55,-r*.72);p.quadTo(0,-r*.90,-r*.55,-r*.72);p.close();c.drawPath(p,pt(NG,w=r*.055));c.drawPath(p,pt('#b3263a'));c.save();c.clipPath(p,skia.ClipOp.kIntersect,True)
        for i in range(9):
            for j in range(5):q=skia.Path();X=(-.6+i*.16)*r;Y0=(-1.28+j*.15)*r+(i%2)*r*.07;q.addPoly([skia.Point(X,Y0-r*.05),skia.Point(X+r*.05,Y0),skia.Point(X,Y0+r*.05),skia.Point(X-r*.05,Y0)],True);c.drawPath(q,pt(['#ffc928','#2a7de1','#ffffff'][(i+j)%3]))
        c.restore()
    elif a=='gafas':
        for s in(-1,1):
            R=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(s*r*.37-r*.30,-r*.32,r*.60,r*.42),r*.15,r*.15);c.drawRRect(R,pt('#12121a'));c.drawLine(s*r*.37-r*.16,-r*.03,s*r*.37+r*.02,-r*.25,pt('#ffffff',.65,w=r*.045))
        c.drawLine(-r*.95,-r*.24,r*.95,-r*.24,pt('#12121a',w=r*.07))
    elif a=='gorro':
        p=skia.Path();p.moveTo(-r*.80,-r*.55);p.quadTo(-r*.68,-r*1.30,0,-r*1.32);p.quadTo(r*.68,-r*1.30,r*.80,-r*.55);p.quadTo(0,-r*.86,-r*.80,-r*.55);p.close();c.drawPath(p,pt(NG,w=r*.06));c.drawPath(p,pt('#1f6fd6'));q=skia.Path();q.moveTo(-r*.80,-r*.58);q.quadTo(0,-r*.90,r*.80,-r*.58);c.drawPath(q,pt('#ffffff',w=r*.13));c.drawCircle(0,-r*1.34,r*.13,pt(NG));c.drawCircle(0,-r*1.34,r*.10,pt('#ffffff'))
def ball(c,cc,x,y,r,t,ex='feliz',hab=0.,red=0.,mira=(0,0),rot=0,sq=0.,acc=(),sem=0,suelo=None,a=1.,luz=1.,somb=.42):
    """y = punto de apoyo (suelo). sq>0 aplasta. suelo: y de la sombra"""
    if a<=0 or r<2:return
    gy=y if suelo is None else suelo;al=max(0,gy-y);k=1/(1+al/r*.9)
    c.drawOval(skia.Rect.MakeXYWH(x-r*.92*(.6+.4*k),gy-r*.13,r*1.84*(.6+.4*k),r*.27),pt('#05060c',somb*k*a,blur=r*.09))
    c.drawOval(skia.Rect.MakeXYWH(x-r*.5,gy-r*.07,r,r*.13),pt('#05060c',somb*k*a,blur=r*.04))
    c.save();c.translate(x,y);bre=.012*math.sin(t*2.4+sem);sx,sy=1+sq*.55-bre,1-sq+bre;c.scale(sx,sy);c.translate(0,-r);c.rotate(rot)
    p=skia.Paint(AntiAlias=True);p.setAlphaf(a)
    if luz!=1:p.setColorFilter(skia.ColorFilters.Matrix([luz,0,0,0,0,0,luz,0,0,0,0,0,luz,0,0,0,0,0,1,0]))
    c.drawImageRect(bola_img(cc),skia.Rect.MakeXYWH(-r,-r,2*r,2*r),LIN,p)
    for q in acc:
        if q=='guirnalda':acces(c,q,r,t)
    c.save();c.translate(mira[0]*r*.10,mira[1]*r*.06);ojos(c,r,t,ex,hab,red,mira,sem,ciego='gafas' in acc);c.restore()
    for q in acc:
        if q!='guirnalda':acces(c,q,r,t)
    c.restore()
# ---------- escenario
def fondo_img(n):
    if ('f',n) not in _im:
        a=cv2.imread(f'{AQ}/esc/{n}.jpg');a=cv2.resize(a,(2560,1440),interpolation=cv2.INTER_LANCZOS4);b=cv2.GaussianBlur(a,(0,0),1.6);a=cv2.addWeighted(a,1.45,b,-.45,0)
        s=cv2.resize(a,(1280,720),interpolation=cv2.INTER_AREA);D=[cv2.GaussianBlur(s,(0,0),q) for q in(3,8)]
        _im['f',n]=[skia.Image.fromarray(np.ascontiguousarray(np.dstack([q,np.full(q.shape[:2],255,np.uint8)])),colorType=skia.kBGRA_8888_ColorType,copy=True).withDefaultMipmaps() for q in [a]+D]
    return _im['f',n]
class Cam:
    """encuadre sobre un plano de 1920x1080: centro cx,cy, zoom z"""
    def __init__(s,cx=960,cy=540,z=1.,rot=0,dof=0.):s.cx,s.cy,s.z,s.rot,s.dof=cx,cy,z,rot,dof
    def aplica(s,c,par=1.):
        z=1+(s.z-1)*par;c.translate(960,540);c.rotate(s.rot);c.scale(z,z);c.translate(-(960+(s.cx-960)*par),-(540+(s.cy-540)*par))
    def lim(s):
        m=960/s.z,540/s.z;s.cx=min(max(s.cx,m[0]),1920-m[0]);s.cy=min(max(s.cy,m[1]),1080-m[1]);return s
def plato(c,n,cam,luz=1.,ext=.04):
    """fondo del escenario: un poco más lejos que los personajes (paralaje) y con desenfoque en primeros planos"""
    I=fondo_img(n);c.save();k=Cam(960+(cam.cx-960)*.86,540+(cam.cy-540)*.86,1+ext+(cam.z-1)*.80,cam.rot).lim();k.aplica(c)
    R=skia.Rect.MakeXYWH(-2,-2,1924,1084)
    p=skia.Paint()
    if luz!=1:p.setColorFilter(skia.ColorFilters.Matrix([luz,0,0,0,0,0,luz,0,0,0,0,0,luz,0,0,0,0,0,1,0]))
    c.drawImageRect(I[0],R,LIN,p);d=cl(cam.dof)
    if d>0:
        p.setAlphaf(min(1,d*2));c.drawImageRect(I[1],R,LIN,p)
        if d>.5:p.setAlphaf(d*2-1);c.drawImageRect(I[2],R,LIN,p)
    c.restore()
def objeto(n):
    if ('p',n) not in _im:_im['p',n]=ski(cv2.imread(f'{AQ}/obj/{n}.png',cv2.IMREAD_UNCHANGED))
    return _im['p',n]
def obj(c,n,x,y,h,rot=0,a=1.,ancla='b',flip=False,sombra=0.,sx=1.,sy=1.):
    """objeto recortado; ancla b=base, c=centro, t=arriba"""
    im=objeto(n);w=h*im.width()/im.height()
    if sombra:c.drawOval(skia.Rect.MakeXYWH(x-w*.46,y-h*.035,w*.92,h*.08),pt('#05060c',sombra*a,blur=h*.02))
    c.save();c.translate(x,y);c.rotate(rot);c.scale(-sx if flip else sx,sy);o={'b':-h,'c':-h/2,'t':0}[ancla];p=skia.Paint(AntiAlias=True);p.setAlphaf(cl(a));c.drawImageRect(im,skia.Rect.MakeXYWH(-w/2,o,w,h),LIN,p);c.restore()
# ---------- rótulos
def cartel(c,s,x,y,tam,f=1.,color=AM,a=1.,rot=0,sub=None,z2=0,fuera=0.):
    """rótulo grande con canto 3D; f=0..1 entrada con rebote"""
    if f<=0 or a<=0:return
    z=eb(f);c.save();c.translate(x,y-fuera*40);c.rotate(rot);c.scale(z,z);w=ancho(s,'A',tam);tam=min(tam,tam*1650/max(w,1));texto(c,s,0,tam*.36,'A',tam,color,a,borde='#15202e')
    if sub:texto(c,sub,0,tam*.36+tam*.52,'M9',tam*.32,BL,a,borde='#15202e',bw=tam*.07)
    c.restore()
def anio(c,cc,val,t,f=1.,x=70,y=62,a=1.,dig=None,tam=92,golpe=0.):
    """contador del año, arriba a la izquierda: bandera + odómetro + referencia 2027"""
    if f<=0 or a<=0:return
    s=str(int(round(val)));n=max(len(s),dig or 0);wd=ancho('0','A',tam)*1.03;w=wd*max(n,1)+(150 if cc else 0)+62;hh=tam*1.22
    c.save();c.translate(x-(1-eo(f))*620,y);z=1+.10*golpe;c.scale(z,z);R=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(0,0,w,hh),26,26);c.save();c.translate(0,8);c.drawRRect(R,pt('#0a121e',.35*a));c.restore();c.drawRRect(R,pt(CRE,a));c.drawRRect(R,pt(INK,a,w=6))
    x0=30
    if cc:im=bandera(cc);bw=112;bh=bw*im.height()/im.width();q=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(26,hh/2-bh/2,bw,bh),9,9);c.save();c.clipRRect(q,skia.ClipOp.kIntersect,True);p=skia.Paint();p.setAlphaf(a);c.drawImageRect(im,skia.Rect.MakeXYWH(26,hh/2-bh/2,bw,bh),LIN,p);c.restore();c.drawRRect(q,pt(INK,a,w=4));x0=26+bw+24
    # rodillos
    c.save();c.clipRect(skia.Rect.MakeXYWH(x0,6,wd*n+8,hh-12));v=max(0,val);D=len(str(max(1,int(round(v)))))
    for i in range(D):
        e=10**(D-1-i);q=v/e;fr=q%10
        if e>1:
            r=(v%e)/e;lim=1-1/e;fr=math.floor(q)%10+(max(0,(r-lim)/(1-lim)) if lim<1 else 0)
        k=math.floor(fr);u=fr-k
        for j,o in((k,-u),(k+1,1-u)):
            if abs(o)<.999:texto(c,str(int(j)%10),x0+wd*(i+.5),hh*.5+tam*.36+o*hh,'A',tam,INK,a,sombra=False)
    c.restore();c.restore()
def ref2027(c,t,f=1.,y=214,x=70,a=1.):
    if f<=0:return
    s='REST OF THE WORLD: 2027';c.save();c.translate(x-(1-eo(f))*620,y);w=ancho(s,'M9',27)+44;R=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(0,0,w,46),14,14);c.drawRRect(R,pt('#1b2b57',a));c.drawRRect(R,pt(INK,a,w=4));texto(c,s,22,33,'M9',27,CRE,a,'l',sombra=False);c.restore()
def globo_txt(c,s,x,y,f,punta=(0,60),tam=44,a=1.,col='#ffffff',tx='#15202e'):
    if f<=0 or a<=0:return
    z=eb(f);w=ancho(s,'M9',tam)+tam*1.3;h=tam*1.75;c.save();c.translate(x,y);c.scale(z,z);p=skia.Path();p.addRoundRect(skia.Rect.MakeXYWH(-w/2,-h/2,w,h),h*.42,h*.42);q=skia.Path();q.moveTo(-tam*.35,h*.30);q.lineTo(punta[0],punta[1]);q.lineTo(tam*.35,h*.30);q.close();o=skia.Op(p,q,skia.PathOp.kUnion_PathOp) or p;c.save();c.translate(4,8);c.drawPath(o,pt('#0a121e',.35*a));c.restore();c.drawPath(o,pt(col,a));c.drawPath(o,pt('#15202e',a,w=5));texto(c,s,0,tam*.36,'M9',tam,tx,a,sombra=False);c.restore()
def rayo_punt(c,P,t,color,r,a=1.):
    for x,y in P:c.drawCircle(x,y,r*2.4,pt(color,.22*a,blur=r));c.drawCircle(x,y,r,pt(color,a))
_R={}
def alea(n,m=4,s=0):
    if (n,m,s) not in _R:_R[n,m,s]=np.random.default_rng(s).random((n,m))
    return _R[n,m,s]
def petalos(c,t,n=60,cols=('#ff9a1f','#ffc52e','#ff5f7a'),v=110,a=1.,s=1,tam=9,w=1920,h=1080,viento=40):
    for i,(x,y,z,q) in enumerate(alea(n,4,s)):
        Y=(y*1300+t*v*(.6+.8*z))%1300-110;X=(x*(w+300)+math.sin(t*1.3+q*9)*50+t*viento*(.5+z))%(w+300)-150;r=tam*(.6+.8*z);c.save();c.translate(X,Y);c.rotate(q*360+t*140*(q-.5));c.scale(1,.35+.65*abs(math.sin(t*2.2+q*7)));c.drawOval(skia.Rect.MakeXYWH(-r,-r*.6,2*r,1.2*r),pt(cols[i%len(cols)],a*.95));c.restore()
def nieve(c,t,n=130,a=.9,s=3,v=85):
    for x,y,z,q in alea(n,4,s):c.drawCircle((x*2100+math.sin(t*.9+q*8)*36+t*18)%2100-90,(y*1200+t*v*(.5+z))%1200-60,1.6+4.4*z*z,pt('#ffffff',a*(.45+.55*z)))
def motas(c,t,n=50,color='#ffe9a8',a=.6,s=5,y0=0,y1=900):
    for x,y,z,q in alea(n,4,s):c.drawCircle((x*1960+math.sin(t*.5+q*9)*60)%1960-20,y0+(y*(y1-y0)-t*22*(.4+z))%(y1-y0),1.5+3.2*z,pt(color,a*(.3+.7*abs(math.sin(t*1.7+q*20))),blur=1.2))
def agua_ch(c,x0,y0,x1,y1,u,n=34,s=7,ab=70,color='#9be4ff',arco=160):
    """chorro de agua de (x0,y0) a (x1,y1); u=segundos desde que empieza"""
    if u<0:return
    for x,y,z,q in alea(n,4,s):
        f=(u*1.5+x)%1
        if f>u*1.5:continue
        X=lerp(x0,x1,f)+(y-.5)*ab*f;Y_=lerp(y0,y1,f)-math.sin(f*3.1416)*arco+(q-.5)*ab*f;r=5+11*z*(.4+f);c.drawCircle(X,Y_,r,pt(color,.75*(1-f*.35)));c.drawCircle(X-r*.3,Y_-r*.3,r*.35,pt('#ffffff',.9))
def salpica(c,x,y,u,n=26,s=9,R=170,color='#aeeaff'):
    if not 0<=u<.7:return
    for a_,b,z,q in alea(n,4,s):
        an=-math.pi*(.08+.84*a_);d=R*(.4+.9*b)*eo(u/.7);X=x+math.cos(an)*d;Y_=y+math.sin(an)*d+420*u*u;c.drawCircle(X,Y_,(4+9*z)*(1-u/.8),pt(color,.9*(1-u/.7)))
def confeti(c,t0,n=120,s=4,cols=('#ffc928','#ff4d5e','#36c2ff','#5be08a','#ffffff')):
    if t0<0:return
    for i,(x,y,z,q) in enumerate(alea(n,4,s)):
        X=x*1920+math.sin(t0*2+q*9)*40;Y_=-80-y*700+t0*(330+260*z)
        if -30<Y_<1110:c.save();c.translate(X,Y_);c.rotate(q*360+t0*300*(q-.5));c.scale(1,math.cos(t0*6+q*9));c.drawRect(skia.Rect.MakeXYWH(-8,-5,16,10),pt(cols[i%len(cols)]));c.restore()
# ---------- mapa
_P={}
def G_(iso,n=0):
    if (iso,n) not in _P:
        g=pais(iso).g
        if n:q=sorted(g.geoms if hasattr(g,'geoms') else [g],key=lambda z:-z.area)[:n];g=unary_union(q);_P[iso,n]=Geo(g)
        else:_P[iso,n]=pais(iso)
    return _P[iso,n]
CEN=dict(IN=(82.75,22.4,3.3),NP=(84.3,28.15,.72),TH=(101.3,15.9,1.1),JP=(138.2,36.25,.8),BD=(89.9,24.25,.62),MM=(95.9,21.4,.85),KE=(37.9,.7,1.15),ET=(39.4,8.7,1.5),KR=(128.0,36.35,.55),KP=(127.0,40.1,.55),CN=(103,34.6,3.4),TW=(120.95,23.75,.26),PH=(121.1,16.6,.46),IR=(54.4,32.6,2.0),TR=(35.2,39.0,1.35),SA=(44.6,24.2,2.0),LA=(103.1,18.9,.62),EG=(29.6,26.4,1.5),IL=(34.93,31.25,.115),SD=(30,15.6,1.6),PK=(69.3,29.6,1.2))
def pinta_pais(c,v,iso,t,ex='feliz',hab=0.,red=0.,mira=(0,0),a=1.,al=0.,cara=True,brillo=0.,salto=0.,k=1.):
    """país con su bandera, realzado y con cara que habla"""
    G=G_(iso);cc=iso.lower()
    if al>0:q_=skia.Path(G.p(v.s));q_.transform(v.m);c.save();c.translate(al*.55,al*.95);c.drawPath(q_,pt('#0a121e',.42*a,blur=3+al*.25));c.restore()
    rellena_img(c,v,G,bandera(cc) if cc!='sa' else _im.setdefault(('b','sa_'),ski(np.dstack([np.full((60,100,3),(56,108,22),np.uint8),np.full((60,100),255,np.uint8)]))),.93*a,a,3.2+3*brillo)
    if not cara:return
    lo,la,r=CEN[iso];x,y=v.xy(lo,la);R=v.xy(lo+r,la)[0]-x;R=max(R*1.55*k,lerp(30,48,cl((v.s-15)/10)) if v.s>9 else 0)
    if R<7:return
    c.save();c.translate(x,y-abs(math.sin(salto*3.1416))*R*.35);c.rotate(3*math.sin(t*5)*min(1,hab*2));ojos(c,R,t,ex,hab,red,mira,sem=lo);c.restore()
def etiq(c,v,iso,s,f=1.,dy=1.9,tam=58,col=BL):
    if f<=0:return
    lo,la,r=CEN[iso];x,y=v.xy(lo,la);R=(v.xy(lo+r,la)[0]-x)*1.55;cartel(c,s,x,y+R*dy*.62+tam*.8,tam,f,col)
def senda_pais(v,iso):
    g=G_(iso,1).g;q=np.array(g.exterior.coords if hasattr(g,'exterior') else g.geoms[0].exterior.coords);P=v.xyn(q) if hasattr(v,'xyn') else np.array([v.xy(*p) for p in q]);p=skia.Path();p.addPoly([skia.Point(float(a),float(b)) for a,b in P],True);return p
