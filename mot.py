import sys,os,json,pickle,math
R0=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,R0+'/pm')
from motor import *
import motor as MT
from arte import *
from arte import fuente,ancho,texto
W,H,FPS=1920,1080,60
AM='#ffd23f';RO='#ff3b46';BL='#ffffff';VE='#2fd27a';AZ='#3aa0ff';FA='#bfe6ff';OS='#0b1a2b'
TL=json.load(open(R0+'/tl.json'));T0={l['id']:l['a'] for l in TL['L']};T1={l['id']:l['b'] for l in TL['L']};DUR=TL['total'];ENV={k:{int(i):x for i,x in v.items()} for k,v in TL['ENV'].items()}
_t,FR=pickle.load(open(R0+'/terr.pkl','rb'));
from shapely.ops import unary_union as _uu
for _k in('KZ','SU'):_t[_k]=_uu([_t[_k],paises()['KAB']['g'].buffer(.03)])
G={k:Geo(z,k) for k,z in _t.items()}
G['NO'].c=(9.6,61.3);G['SE'].c=(15.2,62.2);G['MY'].c=(102.4,4.3);G['HR'].c=(16.3,45.4);G['ID']=pais('ID');G['CR'].c=(-84.0,10.0);G['PA'].c=(-80.4,8.6);G['HU'].c=(19.2,47.1);G['AT'].c=(14.2,47.5);G['UR'].c=(30,27);G['EG'].c=(29.6,26.6);G['SY'].c=(38.4,35.);G['GC'].c=(-70,5.5);G['VE'].c=(-65.5,7.3);G['CA'].c=(-86.5,13.4);G['RU'].c=(95,62);G['SU'].c=(80,60);G['BI'].c=(78,22);G['PK'].c=(68.8,29.3);G['BD'].c=(90.2,24.1);G['SM'].c=(20.8,43.9);G['GE'].c=(43.8,42.1);G['AZ'].c=(48,40.4);G['UZ'].c=(63.5,41.8);G['HN'].c=(-86.6,14.8);G['BA'].c=(17.8,44.2);G['SK'].c=(19.5,48.75);G['EC'].c=(-78.4,-1.4);G['DW'].c=(9.3,50.4);G['DD'].c=(12.6,52.3);G['AH'].c=(18.4,47.3);G['YU'].c=(19.0,44.1);G['CS'].c=(17.4,49.3);G['KO'].c=(127.6,38.);G['RX'].c=(20.9,44.0);G['IN'].c=(77.6,25.8);G['RS'].c=(20.7,44.2);G['MK'].c=(21.6,41.6);G['SI'].c=(14.8,46.1);G['XK'].c=(20.9,42.6);G['NI'].c=(-85.1,12.9);G['GT'].c=(-90.3,15.4);G['SV'].c=(-88.9,13.7);G['ME'].c=(19.25,42.8)
# ---------- banderas históricas
CLK=0
def _sup(w,h,f):
    a=np.zeros((h,w,4),np.uint8);S=skia.Surface(a,colorType=skia.kBGRA_8888_ColorType);f(S.getCanvas(),w,h)
    if hasattr(S,'flushAndSubmit'):S.flushAndSubmit()
    return skia.Image.fromarray(a.copy(),colorType=skia.kBGRA_8888_ColorType,copy=True).withDefaultMipmaps()
def rc(c,x,y,w,h,k):c.drawRect(skia.Rect.MakeXYWH(x,y,w,h),pt(k))
def est(c,x,y,r,k,rot=0):
    p=skia.Path();p.addPoly([skia.Point(x+math.sin(math.radians(rot)+i*math.pi/5)*(r if i%2==0 else r*.4),y-math.cos(math.radians(rot)+i*math.pi/5)*(r if i%2==0 else r*.4)) for i in range(10)],True);c.drawPath(p,pt(k))
def tri(*k):return lambda c,w,h:[rc(c,0,h*i/len(k),w,h/len(k)+1,x) for i,x in enumerate(k)]
def f_uar(c,w,h):tri('#ce1126','#ffffff','#000000')(c,w,h);est(c,w*.36,h*.5,h*.13,'#007a3d');est(c,w*.64,h*.5,h*.13,'#007a3d')
def f_yu(c,w,h):tri('#0c4076','#ffffff','#de0000')(c,w,h);est(c,w*.5,h*.5,h*.37,'#ffd23f');est(c,w*.5,h*.5,h*.30,'#de0000')
def f_dd(c,w,h):
    tri('#000000','#dd0000','#ffce00')(c,w,h);x,y,r=w/2,h/2,h*.2;c.drawCircle(x,y,r*1.02,pt('#c40000'));
    for a_ in range(-150,151,15):
        q=math.radians(a_);c.save();c.translate(x+math.sin(q)*r*.86,y+math.cos(q)*r*.86*-1);c.rotate(a_);c.drawOval(skia.Rect.MakeXYWH(-r*.07,-r*.14,r*.14,r*.28),pt('#ffce00'));c.restore()
    c.drawLine(x,y-r*.5,x,y+r*.5,pt('#ffce00',w=r*.12));c.drawRect(skia.Rect.MakeXYWH(x-r*.26,y-r*.62,r*.5,r*.22),pt('#ffce00'));p=skia.Path();p.moveTo(x-r*.42,y+r*.45);p.lineTo(x,y-r*.3);p.lineTo(x+r*.42,y+r*.45);c.drawPath(p,pt('#ffce00',w=r*.09))
def f_su(c,w,h):c.clear(col('#cc0000'));imagen(c,icono('hammer-sickle','#ffd700'),w*.2,h*.33,h*.42);est(c,w*.2,h*.075,h*.055,'#ffd700')
def f_ca(c,w,h):
    tri('#4b9cd3','#ffffff','#4b9cd3')(c,w,h);p=skia.Path();x,y,r=w/2,h/2,h*.15;p.moveTo(x,y-r);p.lineTo(x+r,y+r*.75);p.lineTo(x-r,y+r*.75);p.close();c.drawPath(p,pt('#dff0ff'));c.save();c.clipPath(p,skia.ClipOp.kIntersect,True)
    for i in range(5):
        q=skia.Path();u=x-r*.8+i*r*.4;q.moveTo(u,y+r*.0);q.lineTo(u+r*.3,y+r*.55);q.lineTo(u-r*.3,y+r*.55);q.close();c.drawPath(q,pt('#2f8f4e'))
    rc(c,x-r,y+r*.45,2*r,r*.4,'#2d6fb0');c.restore();c.drawPath(p,pt('#c9a227',w=h*.012))
def f_ah(c,w,h):
    rc(c,0,0,w,h/3+1,'#c8102e');rc(c,0,h/3,w,h/3+1,'#ffffff');rc(c,0,2*h/3,w/2,h/3+1,'#c8102e');rc(c,w/2,2*h/3,w/2+1,h/3+1,'#2f7d3b')
    for s,x in((0,w*.27),(1,w*.73)):
        q=h*.16;p=skia.Path();p.moveTo(x-q,h*.36);p.lineTo(x+q,h*.36);p.lineTo(x+q,h*.52);p.quadTo(x+q,h*.66,x,h*.70);p.quadTo(x-q,h*.66,x-q,h*.52);p.close();c.save();c.clipPath(p,skia.ClipOp.kIntersect,True);rc(c,x-q,h*.36,2*q,h*.4,'#c8102e')
        if s==0:rc(c,x-q,h*.46,2*q,h*.1,'#ffffff')
        else:[rc(c,x-q,h*(.40+.08*i),q,h*.04,'#ffffff') for i in range(4)];rc(c,x+q*.42,h*.42,q*.16,h*.2,'#ffffff');rc(c,x+q*.2,h*.47,q*.6,h*.025,'#ffffff')
        c.restore();c.drawPath(p,pt('#c9a227',w=h*.012));imagen(c,icono('imperial-crown' if s==0 else 'crown','#c9a227'),x,h*.26,h*.17)
def nord(f,cr,fi):
    def d(c,w,h):
        c.clear(col(f));q=h*.25 if fi else h*.2
        rc(c,w*.3125,0,q*.8,h,cr);rc(c,0,h*.4,w,h*.2,cr)
        if fi:rc(c,w*.3125+q*.2,0,q*.4,h,fi);rc(c,0,h*.45,w,h*.1,fi)
        # marca de unión en el cantón: arriba/abajo rojo noruego, lados azul sueco
        X,Y_=w*.3125,h*.4;c.save();c.clipRect(skia.Rect.MakeWH(X,Y_));c.clear(col('#ba0c2f'))
        for s in(0,1):p=skia.Path();p.moveTo(X*s,0);p.lineTo(X/2,Y_/2);p.lineTo(X*s,Y_);p.close();c.drawPath(p,pt('#006aa7'))
        e=Y_*.2;rc(c,0,Y_/2-e*.5,X,e,'#fecc00');rc(c,X/2-e*.8,0,e*1.6,Y_/2-e*.5,'#ffffff');rc(c,X/2-e*.8,Y_/2+e*.5,e*1.6,Y_/2,'#ffffff');rc(c,X/2-e*.4,0,e*.8,Y_/2-e*.5,'#00205b');rc(c,X/2-e*.4,Y_/2+e*.5,e*.8,Y_/2,'#00205b');c.restore()
    return d
FL={}
HI=dict(CS='cz',UR=f_uar,YU=f_yu,DD=f_dd,SU=f_su,CA=f_ca,AH=f_ah,GC=tri('#ffce00','#0039a6','#ce1126'),FY=tri('#0c4076','#ffffff','#de0000'),SEU=nord('#006aa7','#fecc00',None),NOU=nord('#ba0c2f','#ffffff','#00205b'),DW='de',SG='sg')
def fl(k):
    if k not in FL:
        z=HI.get(k,k.lower());FL[k]=bandera(z) if isinstance(z,str) else _sup(1200,750,z)
    return FL[k]
# ---------- piezas
MM=[None]
_mb={}
def cont(g):
    """caja del trozo principal, en mundo"""
    if g.n not in _mb:
        z=g.g;m=max(z.geoms,key=lambda q:q.area) if hasattr(z,'geoms') else z;b=m.bounds
        if g.n in('UR','AH','YU','SU','GC','CA','BI','MY','NO','PK','DD','DW','ID'):b=z.bounds
        _mb[g.n]=(b[0],Y(b[3]),b[2],Y(b[1]))
    return _mb[g.n]
_VZ={'DE':'de','DW':'de','CA':'ca'}
def _hb(k):
    q=_VZ.get(k,k[2:] if k.startswith('ah') else k).lower();return max(0,hab(q,CLK))+.0 if q in ENV else 0
def pieza(c,v,k,f=None,color=None,a=1.,dx=0,dy=0,rot=0,e=1.,alt=0,al=1.,borde=BL,bw=3.4,gris=0.,fant=0.,mapa=None,clip=None,caja=None):
    """territorio k con bandera f o color; dx,dy px, alt levanta; fant 0..1 lo vuelve fantasma"""
    g=G[k] if isinstance(k,str) else k;al=1. if f else max(al,.95)
    if a<=0.01:return
    h_=_hb(k) if isinstance(k,str) and alt>0 else 0
    e*=1+.022*h_;alt+=9*h_
    if dx==dy==alt==0 and e==1 and not v.ve(g.box):return
    q=skia.Path(g.p(v.s));q.transform(v.m);cx,cy=v.xy(*g.c);mv=abs(dx)+abs(dy)+alt+abs(e-1)*100+abs(rot)>.5
    c.save();c.translate(cx+dx,cy+dy-alt);c.rotate(rot);c.scale(e,e);c.translate(-cx,-cy)
    if clip is not None:c.clipPath(clip,skia.ClipOp.kIntersect,True)
    capa=a<1 or fant>0 or gris>0
    if alt>0 and fant<.5:c.save();c.translate(alt*.3,alt*.95+6);c.drawPath(q,pt('#000000',.42*a,blur=5+alt*.16));c.restore()
    if fant>0:
        for w_,al_ in((38,.10),(20,.18)):c.drawPath(q,pt('#9fe0ff',al_*fant*a,w=w_/e,blur=9))
    if capa:
        p=skia.Paint();p.setAlphaf(a*(1-.26*fant))
        M=None
        if gris>0:s=1-gris;l=(.213*gris,.715*gris,.072*gris);b=1-.25*gris;M=[b*(l[0]+s),b*l[1],b*l[2],0,0,b*l[0],b*(l[1]+s),b*l[2],0,0,b*l[0],b*l[1],b*(l[2]+s),0,0,0,0,0,1,0]
        if fant>0:t=.38*fant;M=[1-t,0,0,0,.62*t,0,1-t,0,0,.86*t,0,0,1-t,0,1.*t,0,0,0,1,0]
        if M:p.setColorFilter(skia.ColorFilters.Matrix(M))
        c.saveLayer(None,p)
    if mv and fant<.5:
        n=max(3,int(5+alt*.10))
        for i in range(n,0,-2):c.save();c.translate(0,i);c.drawPath(q,pt('#14202c'));c.restore()
    c.save();c.clipPath(q,skia.ClipOp.kIntersect,True)
    if mapa is not None and mv:mapa.pegar(c,v,1)
    b=caja or cont(g);z=v.xyn([(b[0],inv(b[1])),(b[2],inv(b[1])),(b[2],inv(b[3])),(b[0],inv(b[3]))]);x0,y0,x1,y1=float(z[:,0].min()),float(z[:,1].min()),float(z[:,0].max()),float(z[:,1].max())
    if color:c.drawPath(q,pt(color,al))
    if f:
        im=fl(f);w,h=x1-x0,y1-y0;r=im.width()/im.height();Wf,Hf=(w,w/r) if w/h>r else (h*r,h);Rf=skia.Rect.MakeXYWH((x0+x1-Wf)/2,(y0+y1-Hf)/2,Wf,Hf);p=skia.Paint(AntiAlias=True);p.setAlphaf(al);c.drawImageRect(im,Rf,LIN,p);0
    if (f or color) and fant<.5 and MM[0]:
        m=MM[0];m.relieve(c,v)
    for w_,al_ in((26,.10),(12,.16)):c.drawPath(q,pt('#06121f',al_,w=w_/e))
    c.restore()
    if bw:c.drawPath(q,pt(TIN,1,w=bw*2.7/e));c.drawPath(q,pt(FA if fant>.5 else borde,1,w=bw/e))
    if capa:c.restore()
    c.restore()
def hab(k,t):
    e=ENV.get(k)
    if not e:return 0.
    i=int(t*60);return max(e.get(i,0),e.get(i-1,0)*.7)
def cara(c,x,y,r,t,ex='normal',h=0.,mira=(0,0),sem=0,a=1.):
    """cara de cómic: ojos grandes, cejas gruesas, boca que habla con la voz h 0..1"""
    if a<=0 or r<4:return
    K='#0c0f14';y+=math.sin(t*2.6+sem)*r*.05-h*r*.07;pa=((t*.8+sem*.37)%3.3)<.12;er=r*.5
    if a<1:c.saveLayerAlpha(None,int(255*cl(a)))
    else:c.save()
    c.translate(x,y);c.rotate(math.sin(t*1.7+sem)*2+h*math.sin(t*13)*1.5)
    ab={'guau':1.25,'triste':.95,'enfado':.85,'picaro':.8,'feliz':1.,'dormido':0,'serio':.85}.get(ex,1.)
    for s in(-1,1):
        X=s*r*.62
        if pa or ex=='dormido':
            p=skia.Path();p.moveTo(X-er*.75,0);p.quadTo(X,er*.55,X+er*.75,0);c.drawPath(p,pt(K,w=max(3,r*.13)))
        else:
            R=skia.Rect.MakeXYWH(X-er*.86,-er*1.1*ab,er*1.72,er*2.2*ab);c.drawOval(R,pt(BL));c.drawOval(R,pt(K,w=max(3,r*.11)));px=X+(mira[0]*.33+math.sin(t*.9+sem)*.08)*er;py=(mira[1]*.4)*er;q=er*(.36 if ex=='guau' else .47);c.save();o=skia.Path();o.addOval(R);c.clipPath(o,skia.ClipOp.kIntersect,True);c.drawCircle(px,py,q,pt(K));c.drawCircle(px-q*.3,py-q*.35,q*.32,pt(BL))
            if ex in('serio','picaro'):c.drawRect(skia.Rect.MakeXYWH(X-er,-er*1.3,er*2,er*.75),pt('#1b2530',.9))
            c.restore()
        d={'enfado':(.42,-.75),'triste':(-.38,-1.0),'guau':(-.12,-1.5),'picaro':(.25*s,-1.05),'serio':(.12,-.95)}.get(ex,(-.05,-1.32));yb=d[1]*er*1.28-h*er*.3;yi,yo=yb+d[0]*er,yb-d[0]*er;p=skia.Path();p.moveTo(X-er*.82,yo if s<0 else yi);p.quadTo(X,yb-er*.22,X+er*.82,yi if s<0 else yo);c.drawPath(p,pt(K,w=max(4,r*.17)))
    by=r*.86
    if h>.06:
        w_=r*(.34+.10*h);hh=r*(.10+.52*h);R=skia.Rect.MakeXYWH(-w_,by-hh*.35,2*w_,hh);c.drawRRect(skia.RRect.MakeRectXY(R,w_*.7,hh*.5),pt('#5d1020'));c.save();o=skia.Path();o.addRRect(skia.RRect.MakeRectXY(R,w_*.7,hh*.5));c.clipPath(o,skia.ClipOp.kIntersect,True);c.drawCircle(0,by+hh*.72,w_*.62,pt('#ff7a8a'));c.drawRect(skia.Rect.MakeXYWH(-w_*.6,by-hh*.35,w_*1.2,hh*.17),pt(BL));c.restore();c.drawRRect(skia.RRect.MakeRectXY(R,w_*.7,hh*.5),pt(K,w=max(3,r*.1)))
    elif ex=='guau':c.drawOval(skia.Rect.MakeXYWH(-r*.17,by-r*.12,r*.34,r*.42),pt(K))
    else:
        p=skia.Path();q={'triste':-.22,'enfado':-.16,'serio':0,'picaro':.16,'dormido':.05}.get(ex,.3)
        p.moveTo(-r*.36,by-(q*r*.3));p.quadTo(r*.05,by+q*r*1.2,r*.38,by-(q*r*(.3 if ex!='picaro' else 1.1)));c.drawPath(p,pt(K,w=max(3,r*.13)))
    c.restore()
def C(c,v,k,r,t,ex='normal',quien=None,dx=0,dy=0,mira=(0,0),a=1.,pos=None):
    x,y=v.xy(*(pos or G[k].c));q=quien or k.lower();cara(c,x+dx,y+dy,r*1.42,t,ex,hab(q,t),mira,sum(map(ord,k))%7,a)
# ---------- interfaz
def ban(c,k,x,y,w,f=1.,a=1.,rot=0,onda_=0,t=0):
    if f<=0 or a<=0:return
    z=eb(f);im=fl(k);h=w*im.height()/im.width();c.save();c.translate(x,y);c.rotate(rot);c.scale(z,z);R=skia.Rect.MakeXYWH(-w/2,-h/2,w,h);c.save();c.translate(0,6);c.drawRect(R,pt('#000000',.5*a,blur=9));c.restore()
    p=skia.Paint(AntiAlias=True);p.setAlphaf(a);c.drawImageRect(im,R,LIN,p)
    p=skia.Paint();p.setShader(skia.GradientShader.MakeLinear([skia.Point(-w/2,0),skia.Point(w/2,0)],[col('#ffffff',.18*a),col('#000000',.22*a),col('#ffffff',.14*a),col('#000000',.2*a)]));p.setBlendMode(BM.kSoftLight);c.drawRect(R,p);c.drawRect(R,pt(BL,a,w=max(3,w*.018)));c.restore()
def caja(c,s,x,y,tam,f=1.,color=BL,fondo=OS,borde=AM,a=1.,rot=0,ic=None,bn=None,n='M9'):
    if f<=0 or a<=0:return
    z=eb(f);ex=tam*1.5 if ic or bn else 0;w=ancho(s,n,tam)+tam*1.1+ex;h=tam*1.62;c.save();c.translate(x,y);c.rotate(rot);c.scale(z,z)
    panel(c,skia.Rect.MakeXYWH(-w/2,-h/2,w,h),h*.27,lw=max(3,tam*.11),sh=max(3,tam*.14),a=a)
    if ic:imagen(c,icono(ic,OSCU.get(borde.lower(),TIN)),-w/2+tam*1.15,0,tam*1.2,a)
    if bn:ban(c,bn,-w/2+tam*1.2,0,tam*1.35)
    texto(c,s,ex/2,tam*.36,n,tam,OSCU.get(color.lower(),color),a,sombra=False);c.restore()
def tit(c,s,x,y,tam,f=1.,color=BL,a=1.,rot=0,borde='#071320',al='c'):
    if f<=0 or a<=0:return
    if c.getTotalMatrix().isIdentity() and al=='c':
        w=ancho(s,'A',tam)+tam*.3
        if w>1840:tam*=1840/w;w=1840
        x=max(w/2+34,min(W-w/2-34,x))
    z=eb(f);c.save();c.translate(x,y);c.rotate(rot);c.scale(z,z);texto(c,s,0,tam*.36,'A',tam,color,a*min(1,f*3),al,borde=borde,bw=tam*.17,extr=tam*.08,extc=borde);c.restore()
def sello(c,s,x,y,tam,t,color=RO,rot=-8):
    if t<0:return
    f=cl(t/.12);z=lerp(2.4,1,ei(f));a=cl(t/.07);w=ancho(s,'A',tam);c.save();c.translate(x,y);c.rotate(rot);c.scale(z,z);R=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2-tam*.35,-tam*.68,w+tam*.7,tam*1.32),tam*.18,tam*.18);c.drawRRect(R,pt('#fff8e6',.95*a));c.drawRRect(R,pt(color,a,w=tam*.1));texto(c,s,0,tam*.36,'A',tam,color,a,sombra=False);c.restore()
def ico(c,n,x,y,w,f=1.,color=BL,rot=0,flip=False,a=1.):
    if f<=0 or a<=0:return
    z=eb(f)
    for dx,dy in((-3,0),(3,0),(0,-3),(0,4)):imagen(c,icono(n,'#07131f'),x+dx,y+dy,w*z,a,rot,flip)
    imagen(c,icono(n,color),x,y,w*z,a,rot,flip)
def lapida(c,n,años,t,num,a=1.):
    """placa del fantasma, arriba a la izquierda: pestaña roja con el número y panel crema"""
    if t<0 or a<=0:return
    f=eo(t/.45);x=lerp(-900,44,f);k=f'{num}/11' if num else '';wk=ancho(k,'A',54)+136;w=max(ancho(n,'A',58),ancho(años,'M9',38))+64
    c.save();c.translate(x,0);panel(c,skia.Rect.MakeXYWH(0,40,wk+w,132),24,a=a)
    c.save();c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(0,40,wk+w,132),24,24),skia.ClipOp.kIntersect,True);c.drawRect(skia.Rect.MakeXYWH(0,40,wk,132),pt('#e8323c',a));c.drawLine(wk,40,wk,172,pt(TIN,a,w=6));c.restore();c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(0,40,wk+w,132),24,24),pt(TIN,a,w=6))
    imagen(c,icono('ghost','#ffffff'),56,104+math.sin(t*3)*4,78,a);texto(c,k,102,126,'A',54,BL,a,'l',borde=TIN);texto(c,n,wk+32,101,'A',58,TIN,a,'l',sombra=False);texto(c,años,wk+32,154,'M9',38,'#e8730c',a,'l',sombra=False);c.restore()
def año(c,s,t=1.,a=1.,color=BL,x=1870,y=128,tam=120):
    if a>0:texto(c,str(s),x,y,'A',tam,color,a,'r',borde='#071320',bw=16,extr=8,extc='#071320')
def chincheta(c,v,lon,lat,s,f=1.,color='#ffd23f',sub=None,dx=0,dy=-120,tam=44,a=1.,ic=None):
    if f<=0 or a<=0:return
    k=.75;x,y=v.xy(lon,lat);g=eb(f);tx,ty=x+dx*k*g,y+dy*k*g
    for q,w_ in((TIN,11),(BL,5)):c.drawLine(x,y,tx,ty,pt(q,a,w=w_*k))
    c.drawCircle(x,y,13*k,pt(TIN,a));c.drawCircle(x,y,8*k,pt('#e8323c',a));caja(c,s,tx,ty-tam*.55*k,tam*k*1.05,min(1,f),a=a)
def rot3(c,s,y=1010,f=1.,a=1.,tam=38):caja(c,s,W/2,y,tam,f,a=a,borde='#8fd3f5')
def fantasma(c,v,k,f,t,a=1.,esc=1.,ex='triste',dx=0,dy=0,r=60,quien=None,cara_=True):
    """el país antiguo flota encima de su sitio"""
    if a<=0:return
    y=-70+math.sin(t*1.8)*12+dy;x=math.sin(t*1.1)*10+dx;pieza(c,v,k,f,a=a,dx=x,dy=y,e=esc,fant=1.,al=.9)
    if cara_:X,Y_=v.xy(*G[k].c);cara(c,X+x,Y_+y,r,t,ex,hab(quien or k.lower(),t),a=a)

class _Todo:
    def __init__(s):s.L=[q['g'] for q in paises().values()];s._p={}
    def p(s,esc):
        t=.004 if esc>90 else .02 if esc>28 else .07
        if t not in s._p:s._p[t]=senda(s.L,t)
        return s._p[t]
TODO=_Todo()
def fronteras(c,v,a=.32):
    if a<=.45:return # los bordes ya van en el fondo
    p=skia.Path(TODO.p(v.s));p.transform(v.m);A=pt('#000000',.35*a,w=3.4);B=pt(BL,a,w=1.5);[z.setStrokeJoin(skia.Paint.kRound_Join) for z in(A,B)];c.drawPath(p,A);c.drawPath(p,B)
def hueco(c,v,k,a=1.,color='#06131f'):
    if a<=0:return
    g=G[k];p=skia.Path(g.p(v.s));p.transform(v.m);c.drawPath(p,pt(color,.62*a));B=pt('#8fd3f5',.55*a,w=2);B.setStrokeJoin(skia.Paint.kRound_Join);c.drawPath(p,B)
SFX=[]
def S(t,n,db=-14):SFX.append((round(t,3),n,db))
s=lambda i,o=0:T0[i]+o
e=lambda i,o=0:T1[i]+o
F=lambda t,a,d=.5:cl((t-a)/d)
def W_(i,n):
    for l in TL['L']:
        if l['id']==i:return l['w'][n]
def res(x):
    """0..1 con muelle"""
    x=cl(x);return 1-math.cos(x*7.5)*math.exp(-5*x) if x<1 else 1.
def temb(t,t0,d=.5,k=14):
    f=1-F(t,t0,d);return (math.sin(t*91)*k*f*f,math.cos(t*77)*k*f*f) if t>=t0 and f>0 else (0,0)
def polvo(c,x,y,t,r=60,sem=0,color='#d9d2c4'):
    if 0<=t<.9:
        R=rnd(24,sem);f=eo(t/.9)
        for i in range(12):a=R[i]*6.28;d=r*(.4+R[i+12])*f;c.drawCircle(x+math.cos(a)*d,y+math.sin(a)*d*.6,r*.18*(1+f),pt(color,.5*(1-f),blur=r*.08))
