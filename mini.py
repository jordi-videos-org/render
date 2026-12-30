import sys
from mot import *
from e3 import trozos
O='/mnt/user-data/outputs/216_paises_desaparecidos/miniatura_';T=.5
def titulo(c,L,y=150,tam=230):
    """L: [(texto,amarillo?)], una línea centrada"""
    n='A';sep=tam*.24;w=[ancho(s,n,tam) for s,_ in L];tot=sum(w)+sep*(len(L)-1)
    if tot>1800:tam*=1800/tot;return titulo(c,L,y,tam)
    x=W/2-tot/2;f=fuente(n,tam)
    for (s_,am),q in zip(L,w):
        b=y+tam*.40
        for d in range(16,-1,-4):p=pt('#000000',1,w=tam*.17);p.setStrokeJoin(skia.Paint.kRound_Join);c.drawString(s_,x,b+d,f,p)
        p=skia.Paint(AntiAlias=True);k=(['#ffe83a','#ff8a00'] if am else ['#ffffff','#dfe9f5']);p.setShader(skia.GradientShader.MakeLinear([skia.Point(0,b-tam*.85),skia.Point(0,b)],[col(z) for z in k]));c.drawString(s_,x,b,f,p);x+=q+sep
def luz(c,x,y,r,k,a):
    p=skia.Paint();p.setShader(skia.GradientShader.MakeRadial(skia.Point(x,y),r,[col(k,a),col(k,0)]));p.setBlendMode(BM.kPlus);c.drawRect(skia.Rect.MakeWH(W,H),p)
def borde(c,v,k,dx=0,dy=0,w=16,col_='#ffffff',a=1,rot=0,alt=0):
    q=skia.Path(G[k].p(v.s));q.transform(v.m);x,y=v.xy(*G[k].c);c.save();c.translate(x+dx,y+dy-alt);c.rotate(rot);c.translate(-x,-y);p=pt(col_,a,w=w);p.setStrokeJoin(skia.Paint.kRound_Join);c.drawPath(q,p);c.restore()
def P_(c,v,k,f,dx=0,dy=0,rot=0,alt=20,**z):borde(c,v,k,dx,dy,rot=rot,alt=alt);pieza(c,v,k,f,dx=dx,dy=dy,rot=rot,alt=alt,al=.93,**z)
def A(c,m):
    v=Vista(W,H,72,62.6,186);m.fondo(c,v);oscuro(c,W,H,.16);luz(c,1050,620,900,'#3aa0ff',.25)
    # URSS: maciza por la derecha, borrada por la izquierda, de donde salen sus piezas
    pieza(c,v,'SU','SU',fant=1,a=.55)
    x0=v.xy(58,50)[0];sh=skia.GradientShader.MakeLinear([skia.Point(x0-160,0),skia.Point(x0+230,0)],[col('#ffffff',0),col('#ffffff',1)])
    c.saveLayer(None,None);borde(c,v,'SU',w=14,alt=18);pieza(c,v,'SU','SU',alt=18,al=.95);p=skia.Paint();p.setShader(sh);p.setBlendMode(BM.kDstIn);c.drawRect(skia.Rect.MakeWH(W,H),p);c.restore()
    R=np.random.default_rng(4)
    for i in range(70):
        x=x0-150+R.random()*300;y=430+R.random()*300;q=6+R.random()*26;c.save();c.translate(x-R.random()*60,y);c.rotate(R.random()*90);c.drawRect(skia.Rect.MakeXYWH(-q/2,-q/2,q,q),pt('#e01020',.95));c.restore()
    x,y=v.xy(103,61.5);cara(c,x,y,150,T,'triste',0,(-.8,.3))
    D=dict(EE=(-60,-50,-8),LV=(-170,-10,-6),LT=(-90,70,6),BY=(-20,10,5),UA=(-70,80,-5),MD=(-170,100,8),GE=(-120,60,0),AM=(-90,95,0),AZ=(-60,-10,8),KZ=(20,70,3),UZ=(0,70,-3),TM=(-80,60,-4),KG=(130,90,6),TJ=(110,85,0))
    for k,(dx,dy,r) in D.items():P_(c,v,k,k,dx,dy,r)
    for k,r in(('UA',46),('KZ',60),('BY',30)):x,y=v.xy(*G[k].c);dx,dy,_=D[k];cara(c,x+dx,y+dy-24,r,T,'feliz',0,(.5,-.3))
    titulo(c,[('COUNTRY',0),('DELETED',1)])
def B(c,m):
    v=Vista(W,H,17.6,45.15,22.5);m.fondo(c,v);oscuro(c,W,H,.10);luz(c,960,640,800,'#ffd23f',.16)
    D=dict(SI=(-150,-10,-10),HR=(-80,20,-5),BA=(-20,60,0),RX=(110,10,6),ME=(20,110,-5),MK=(150,40,8))
    hueco(c,v,'YU',1)
    for k,(dx,dy,r) in D.items():
        g=G[k];P_(c,v,k,'YU',dx,dy,r,caja=cont(G['YU']))
    for k,r,ex,mi in(('RX',80,'guau',(-.8,.1)),('BA',68,'guau',(.8,0)),('SI',36,'guau',(.8,.4)),('MK',32,'guau',(-.6,-.6)),('ME',22,'triste',(.2,-.5))):
        x,y=v.xy(*G[k].c);dx,dy,_=D[k];cara(c,x+dx,y+dy-22,r,T,ex,.75 if r>60 else 0,mi)
    titulo(c,[('ONE',0),('COUNTRY?',1)])
def C_(c,m):
    v=Vista(W,H,17.6,50.0,14.8);m.fondo(c,v,skia.ColorFilters.Matrix([.10,.22,.05,0,-.02,.22,.50,.10,0,.05,.38,.95,.25,0,.20,0,0,0,1,0]));luz(c,960,600,900,'#3aa0ff',.30)
    for i,(x,y,k) in enumerate(((150,360,AM),(1780,330,'#ff6b8a'),(1500,430,FA),(330,900,'#ff6b8a'),(1700,960,AM))):fuegos_art(c,x,y,.62,230,k,i)
    hueco(c,v,'CS',1)
    P_(c,v,'CZ','CZ',-90,10,-4);P_(c,v,'SK','SK',150,-70,6)
    x,y=v.xy(15.2,49.75);cara(c,x-90,y-14,118,T,'guau',.8,(.8,.1));x,y=v.xy(19.75,48.75);cara(c,x+150,y-100,88,T,'guau',.8,(-.8,0))
    c.save();c.translate(1010,948);R=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-300,-108,600,216),34,34);c.drawRRect(R,pt('#000000',.6,blur=24));c.drawRRect(R,pt('#0a0d12'));c.drawRRect(R,pt('#ffffff',w=20));c.drawRRect(R,pt(RO,w=12));texto(c,'00:00',0,74,'A',186,'#ff3340',sombra=False);c.restore()
    titulo(c,[('LAST',0),('SECOND',1)])
if __name__=='__main__':
    a,S_=lienzo(W,H);m=Mapa(W,H);MM[0]=m
    for n,f in(('A',A),('B',B),('C',C_)):
        if n in sys.argv[1]:
            c=S_.getCanvas();c.resetMatrix();c.save();f(c,m);c.restore();vineta(c,W,H,.25);S_.flushAndSubmit() if hasattr(S_,'flushAndSubmit') else 0
            h=cv2.cvtColor(a[...,:3].copy(),cv2.COLOR_BGR2HSV).astype(np.float32);h[...,1]=np.clip(h[...,1]*1.14,0,255);h[...,2]=np.clip(h[...,2]*1.06,0,255);cv2.imwrite(O+n+'.jpg',cv2.cvtColor(h.astype(np.uint8),cv2.COLOR_HSV2BGR),[1,94])
