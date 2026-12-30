"""v2 conquistadores: python3 comp10.py v f0 f1 out | s t,... """
import sys,os,json,math,numpy as np,cv2,skia
import comp9 as c9
from comp9 import *
B=.65626463;T0=.08665879;BT=lambda k:T0+B*k;FIN=31.62;c9.B=B;c9.T0=T0;c9.BT=BT
G={round(e['q'],2):e['t'] for e in json.load(open(H8+'golpes.json'))}
for q in range(48):G.setdefault(float(q),round(BT(q),4))
for n in range(2,12):G[4*n+.75]=round(BT(4*n+.75)+.011,4)
EV=sorted((t,q) for q,t in G.items());FR={q:round(t*60) for t,q in EV};FR[0.0]=2
kind=lambda q:{0:'K',.5:'C'}.get(q%1,'S')
def last(fi,ks='KCS'):
    r=None
    for q,f in FR.items():
        if f<=fi and kind(q) in ks and (r is None or f>r[1]):r=(q,f)
    return r
def imp(fi,ks,tau,amp=lambda q:1.):
    """suma de impulsos: máximo justo en el cuadro del golpe"""
    return sum(amp(q)*math.exp(-(fi-f)/60/tau) for q,f in FR.items() if f<=fi<f+40 and kind(q) in ks)
def osc(fi,ks,tau,hz,amp=lambda q:1.):
    return sum(amp(q)*math.exp(-(fi-f)/60/tau)*math.cos((fi-f)/60*hz*6.283)*(1 if int(q*4)%2==0 else -1) for q,f in FR.items() if f<=fi<f+40 and kind(q) in ks)
HU=[(10-.17,10),(11-.155,11),(14-.16,14),(15-.155,15)];HU=[(a+8*n,b+8*n) for a,b in HU for n in range(5) if b+8*n<48]+[(.88,1),(1.93,2),(3.9,4),(4.88,5)]
def hueco(k):
    for a,b in HU:
        if a<=k<b-.012:return (k-a)/(b-a)
    return None
R0=np.random.default_rng(3);PT=[(R0.uniform(0,W),R0.uniform(0,1),R0.uniform(.4,1.6),R0.uniform(0,6.28),R0.uniform(1.2,4.2)) for _ in range(85)]
def ceniza(c,t,fi,a=1.):
    p=skia.Paint(AntiAlias=True);g=imp(fi,'K',.12)
    for x,y,v,f,r in PT:
        Y=(y*1300-t*70*v)%1300+520;X=(x+34*math.sin(t*1.3*v+f)+t*26*v)%W
        al=a*(.16+.34*g)*(.5+.5*math.sin(t*3*v+f))*cl((Y-560)/120)*cl((1700-Y)/140)
        p.setColor(skia.Color(255,255,255,int(255*cl(al))));c.drawCircle(X,Y,r*(1+.5*g),p)
_n=cv2.GaussianBlur(np.random.default_rng(8).standard_normal((420,520)).astype(np.float32),(0,0),26);_n=(_n-_n.min())/(_n.max()-_n.min())
def humo(t,fi):
    ox=int(t*34)%(520-300);M=_n[60:340,ox:ox+290]*_n[(20+int(t*13))%130:(20+int(t*13))%130+280,200-ox//2:490-ox//2]
    return cv2.resize(np.clip((M-.18)*2.4,0,1),(W,CH),interpolation=cv2.INTER_CUBIC)*(.10+.13*imp(fi,'KC',.16))*(np.clip(np.linspace(0,4,CH),0,1)*np.clip(np.linspace(3.2,0,CH),0,1))[:,None]
def chispas(c,x,y,d,sd,n=26,v=900,dirr=None,ab=6.28):
    if d<0 or d>.42:return
    r=np.random.default_rng(sd);p=skia.Paint(AntiAlias=True,StrokeWidth=3.4,Style=skia.Paint.kStroke_Style,StrokeCap=skia.Paint.kRound_Cap)
    for _ in range(n):
        a=(r.uniform(0,6.28) if dirr is None else dirr+r.uniform(-ab/2,ab/2));s=v*r.uniform(.35,1);u=(1-math.exp(-d*6))/6;u2=(1-math.exp(-max(0,d-.035)*6))/6
        X=lambda q:(x+math.cos(a)*s*q,y+math.sin(a)*s*q+900*d*d);p.setColor(skia.Color(255,255,255,int(255*cl(1.25-d/.34))));p.setStrokeWidth(4.5*(1-d/.45)+.5);c.drawLine(*X(u2),*X(u),p)
def anillo(c,x,y,d,R=420,w=20):
    if 0<=d<.34:
        e=eo(d/.34);p=skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=w*(1-e)+1);p.setColor(skia.Color(255,255,255,int(210*(1-d/.34))));c.drawCircle(x,y,60+R*e,p)
def fogonazo(c,x,y,d,ang=0,s=1.):
    if 0<=d<.22:
        k=1-d/.22;c.save();c.translate(x,y);c.rotate(ang);p=skia.Paint(AntiAlias=True);p.setImageFilter(skia.ImageFilters.Blur(9,9))
        for L,w,al in((430,86,.55),(300,54,.8),(170,34,1)):
            p.setColor(skia.Color(255,255,255,int(255*al*k)));q=skia.Path();q.moveTo(0,-w*.35*s);q.quadTo(L*.55*s,-w*s,L*s*(.7+.5*k),0);q.quadTo(L*.55*s,w*s,0,w*.35*s);q.close();c.drawPath(q,p)
        c.restore()
    if 0<=d<.9:
        p=skia.Paint(AntiAlias=True);p.setImageFilter(skia.ImageFilters.Blur(24,24));r=np.random.default_rng(5)
        for i in range(9):
            e=1-math.exp(-d*5);a=math.radians(ang)+r.uniform(-.35,.35);p.setColor(skia.Color(200,200,200,int(120*cl(1-d/.9)*cl(d*20))));c.drawCircle(x+math.cos(a)*e*r.uniform(60,330)*s,y+math.sin(a)*e*200*s-90*d*r.uniform(.5,1.5),(24+90*e)*s*r.uniform(.6,1.1),p)
def brillo(c,m,x,y,h,rot,d):
    """barrido de luz recortado a la silueta"""
    if not 0<=d<.30:return
    w=h*m.width()/m.height();c.save();c.translate(x,y-h/2);c.rotate(rot);r=skia.Rect.MakeXYWH(-w/2,-h/2,w,h);c.saveLayer(r)
    c.drawImageRect(m,r,LIN,skia.Paint());p=skia.Paint();p.setBlendMode(skia.BlendMode.kSrcIn);u=d/.30;D=max(w,h);X=-D*.9+1.8*D*u
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(X-D*.22,-D*.1),skia.Point(X+D*.22,D*.1)],[skia.Color(255,255,255,0),skia.Color(255,255,255,235),skia.Color(255,255,255,0)]));c.drawRect(r,p);c.restore();c.restore()
# acción de cada objeto en su golpe
AC=dict(escudo='giro',casco='salto',xifos='tajo',corona='salto',orbe='pulso',barco='mar',canon='tiro',tambor='tambor',balas='salto',scutum='golpe',spqr='mastil',gladius='tajo',brujula='gira',ancla='pend',ropera='tajo')
AS={'canon':(.44,-.36,-8)}
def accion(n,fi,qs):
    """dx,dy,rot,sx,sy a partir de los golpes qs (posiciones de compás)"""
    dx=dy=ro=0;sx=sy=1.;A=AC[n]
    for q in qs:
        d=(fi-FR[q])/60
        if d<0 or d>.62:continue
        k=math.exp(-d/.13);s=math.cos(d*7*6.283);fz=1. if kind(q)!='S' else .45
        if A=='giro':ro+=fz*46*math.exp(-d/.16)*math.cos(d*3.1*6.28);sx+=.07*k*fz
        elif A=='salto':dy-=fz*78*max(0,math.sin(min(1,(d+.075)/.30)*3.1416));sy+=.10*k*s*fz;sx-=.07*k*s*fz
        elif A=='tajo':ro+=fz*(62*math.exp(-d/.10)-9*k*s);dx-=fz*54*k;dy-=fz*26*k
        elif A=='pulso':sx+=.13*k*fz;sy+=.13*k*fz;ro+=7*k*s*fz
        elif A=='mar':ro+=fz*13*math.exp(-d/.22)*math.cos(d*2.6*6.28);dy-=fz*30*k
        elif A=='tiro':dx+=fz*92*math.exp(-d/.10);ro-=fz*7*k;sx-=.05*k
        elif A=='tambor':sy-=.13*k*s*fz;sx+=.09*k*s*fz;dy+=8*k
        elif A=='golpe':dx-=fz*70*k;sx+=.10*k*fz;sy+=.10*k*fz
        elif A=='mastil':dy+=fz*58*math.exp(-d/.09)-fz*0;ro+=fz*8*math.exp(-d/.2)*math.cos(d*4*6.28)
        elif A=='gira':ro+=fz*120*math.exp(-d/.14);sx+=.06*k*fz;sy+=.06*k*fz
        elif A=='pend':ro+=fz*24*math.exp(-d/.25)*math.cos(d*2.3*6.28)
    return dx,dy,ro,sx,sy
def pin(c,m,x,y,h,bl,a,rot,osc_,sx=1,sy=1):
    c.save();c.translate(x,y-h/2);c.scale(sx,sy);c.translate(-x,-(y-h/2));pinta(c,m,x,y,h,bl,a,rot,'c',osc_);c.restore()
PK=dict(nudo=[(0,3),(.5,17),(1,43)],falange=[(0,0),(.5,20),(1,43)],dado=[(0,3),(.5,24),(1,43)],duelo=[(0,8),(.25,12),(.5,17),(1,40)])
def qclip(n,u):
    P=PK.get(n)
    if not P:return u*B*60
    return float(np.interp(u,[p[0] for p in P],[p[1] for p in P]))
ZC=[((.5,.45),1.24),((.36,.55),1.30),((.62,.40),1.26),((.5,.62),1.32)]
def losas(a,fi,s,am=1.,neg=.3):
    """rotura digital por bandas, como la salida del ejemplo"""
    r=np.random.default_rng(1000+fi);o=a.copy();h,w=a.shape;y=0
    while y<h:
        d=int(r.integers(14,74));k=r.random()
        if k<s:
            z=int(r.normal(0,190*am));o[y:y+d]=np.roll(a[y:y+d],z,1)
            if r.random()<neg:x0=int(r.integers(0,w-200));ww=int(r.integers(120,560));o[y:y+d//2,x0:x0+ww]=1-o[y:y+d//2,x0:x0+ww]
        y+=d
    return o
_ALF='ABCDEFGHKLMNPRSTUVXYZ0123456789#/%'
def desc(s,fi,f0,dur=8):
    """el texto se descifra en 'dur' cuadros"""
    p=(fi-f0)/dur
    if p>=1:return s
    r=np.random.default_rng(fi*7);return ''.join(ch if ch in ' "' or i/len(s)<p else _ALF[int(r.integers(len(_ALF)))] for i,ch in enumerate(s))
def cuadro(fi):
    t=fi/60;s=skia.Surface(W,H);c=s.getCanvas();c.clear(skia.ColorBLACK);k=(t-T0)/B;cap=None;inv=0;los=None;hu=hueco(k);fq=lambda q:FR[float(q)];d_=lambda q:(fi-fq(q))/60
    kk=max([q for q in range(48) if fq(q)<=fi],default=0)     # compás por cuadros exactos
    KI=imp(fi,'K',.07);CI=imp(fi,'C',.07);SI=imp(fi,'S',.05)
    shx=osc(fi,'KC',.09,11)*15;shy=osc(fi,'C',.09,9)*13;rz=osc(fi,'CS',.09,7)*.9
    HG=0 if hu is None else eo(hu*2)
    if kk<4:
        i=kk;u=d_(i)/B;S=['MOST','FAMOUS','CONQUERORS','IN THE WORLD'][i];esc=[1.75,1.5,1.05,1.0][i];half=float(i)+.5 in FR and fi>=fq(i+.5)
        z=esc*(1+.08*u+(0 if fi<2 else (.38 if i<2 else .30)*math.exp(-max(0,d_(i))/.06))+(.10 if half else 0)+(.22*math.exp(-d_(i+.5)/.05) if half else 0)-.12*HG)
        if i==2 or i==3:
            ceniza(c,t,fi)
            for j,(n,x,y,r,sx) in enumerate((('escudo',90,560,-14,-1),('corona',960,520,12,1),('spqr',120,1690,8,-1),('canon',930,1560,-8,1),('barco',540,470,0,0),('casco',540,1740,0,0))):
                d,b=desliza(t+.05,sx*500 if sx else 0,fq(2)/60);e=eo((t+.05-fq(2)/60)/.22);ax,ay,ar,qx,qy=accion(n,fi,[2.5,3.0,3.5]);D=1+.8*eo(max(0,d_(3))/.25)*(1 if i==3 else 0)
                X=540+(x+(d or 0)+sx*14*u-540)*D;Y=1050+(y+(0 if sx else (-1 if y<960 else 1)*(1-e)*300)-1050)*D
                pin(c,objeto(n),X+ax,Y+ay,(400 if n!='spqr' else 520),b,1,r+4*u+ar,1,qx,qy)
                if half:brillo(c,objeto(n),X+ax,Y+ay,(400 if n!='spqr' else 520),r+4*u+ar,d_(i+.5)-.02*j)
                if n=='canon' and i==2 and half:fogonazo(c,X+30,Y-330,d_(2.5),-60,.7)
        for g_ in(3,2,1):
            a_=.30*max(KI,CI)/g_
            if a_>.03:c.save();c.translate(W/2,960);c.scale(z*(1+.11*g_),z*(1+.11*g_));tx(c,S,0,24,'MM',74,a_,255,6);c.restore()
        c.save();c.translate(W/2+shx,960+shy);c.rotate(rz*.8);c.scale(z,z);tx(c,S if i==0 else desc(S,fi,fq(i),5),0,24,'MM',74,1-.55*HG,255,6);c.restore()
        if i in(1,3):chispas(c,540,960,d_(i),40+i,34,1500)
        anillo(c,540,960,d_(i),760,12)
        if half and i in(0,1,3):los=(max(0,.5-d_(i+.5)*7),.5)
    elif kk<8:
        E=[4,5,6,7,7.5];X=[-170,110,325,535,725];ZZ=[1000,945,890,835,780];ceniza(c,t,fi)
        z=1+.05*KI+.07*CI+.03*(k-4)/4-.03*HG
        c.save();c.translate(W/2,468);zz=1+.12*KI+.08*CI;c.scale(zz,zz);tx(c,desc('LEARNING WITH EDITS',fi,fq(4),8),0,-38,'MM',76,1,255,4,930);tx(c,desc('CONQUERORS EDITION',fi,fq(4)+3,9),0,38,'S7',50,1,235,3);c.restore()
        c.save();c.clipRect(skia.Rect.MakeLTRB(0,Y0-60,W,Y1));c.translate(W/2+shx,Y1);c.rotate(rz*.7);c.scale(z,z);c.translate(-W/2,-Y1)
        for j in range(4,-1,-1):
            q=float(E[j]);d,b=desliza(t+.05,-700 if j==0 else -420,FR[q]/60)
            if d is None:continue
            on=[g for g in FR if q<g<8 and kind(g)=='C'];jy=sum(-(30-4*j)*math.exp(-(fi-FR[g])/60/.09)*(1 if (int(g)+j)%2 else .25) for g in on if FR[g]<=fi)
            pinta(c,im(H8+f"ret_{P[j]['k']}.png"),X[j]+d*(.7 if j==0 else 1)+10*(t-BT(4)),Y1+40+jy,ZZ[j]+40,b,1,0,'l',(1-.13*j)*(1+.35*math.exp(-max(0,(fi-FR[q])/60)/.08)))
        c.restore()
        if fi-fq(4)<2:inv=1
        if fi>=fq(8)-4:los=(.9,1.4)
        elif any(kind(g)=='S' and 4<g<8 and 0<=fi-FR[g]<4 for g in FR):los=(.9,.9) if fi in FR.values() else (.5,.5)
    else:
        j=min(4,(kk-8)//8);q=P[j];b0=8+8*j;f1=fq(b0);u=kk-b0;tt=(fi-f1)/60
        z=1+.10*math.exp(-tt/.06)+.05*KI+.045*CI;c.save();c.translate(W/2+shx*.4,358);c.rotate(rz*.25);c.scale(z,z);tx(c,desc(q['n'],fi,f1,9),0,24,'MM',80,1-.45*HG,255,4,930);c.restore()
        if u<4:
            tx(c,desc(q['a'],fi,f1+4,12),W/2,478,'S7',54*(1+.05*CI),cl((fi-f1-3)/4)*(1-.4*HG),235,3)
            # cámara: empuje continuo + golpe en cada nota
            paso=sum(.028*eo((fi-FR[g])/8) for g in FR if b0<g<b0+4 and kind(g)=='C' and FR[g]<=fi)
            zc=1+.012*tt+paso+.050*KI+.085*CI+.03*SI-.045*HG
            ceniza(c,t,fi,1-.6*HG);c.save();c.clipRect(skia.Rect.MakeLTRB(0,Y0-60,W,Y1));c.translate(W/2+shx,Y1-420+shy);c.rotate(rz);c.scale(zc,zc);c.translate(-W/2,-(Y1-420))
            OX=[610,800,960];OY=[50,340,70];gs=[g for g in sorted(FR) if b0<=g<b0+4]
            for i in(2,1,0):
                fe=fq(b0+i+1);n=q['o'][i];dl=(fi-fe)/60
                if fi<fe-3:continue
                lado=1 if i!=1 else 0;e=eo((dl+.05)/.22);bl=max(0,1-(dl+.05)/.16)**2*70
                o=objeto(n);r=o.width()/o.height();h=min([750,660,590][i],[530,455,385][i]/r);h=max(h,410);br={'xifos':14,'gladius':12,'ropera':16,'spqr':4}.get(n,0)
                x0=OX[i]+(1-e)*(620 if lado else 0)+16*max(0,dl);y0=Y1-OY[i]-(0 if lado else (1-e)*620)
                qs=[g for g in gs if g>b0+i+1];ax,ay,ar,sx,sy=accion(n,fi,qs);im_=math.exp(-max(0,dl)/.09)*math.cos(max(0,dl)*8*6.28)*(dl>=0);sx+=.10*im_;sy-=.10*im_
                vx=5*math.sin(t*2.1+i*2);vr=1.6*math.sin(t*1.7+i)
                x=x0+ax+vx;y=y0+ay+4*math.sin(t*2.6+i);ro=br+ar+vr;lz=(1-.12*i)*(1-.6*HG)*(1+.5*math.exp(-max(0,dl)/.07))
                # estelas de entrada y de tajo
                if dl<.10:
                    for g_ in(1,2,3):pin(c,o,x+(150*g_*(1-e) if lado else 0),y-(0 if lado else 150*g_*(1-e)),h,bl,.28/g_,ro,lz)
                pin(c,o,x,y,h,bl if lado else 0,1,ro,lz,sx,sy)
                lq=[g for g in qs if FR[g]<=fi and kind(g)!='S']
                if lq:
                    g=lq[-1];dg=(fi-FR[g])/60;brillo(c,o,x,y,h,ro,dg)
                    if AC[n]=='tajo' and dg<.16:
                        p=skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeCap=skia.Paint.kRound_Cap);k_=1-dg/.16
                        for w_,al in((60,.18),(26,.4),(8,1)):
                            p.setStrokeWidth(w_*k_+1);p.setColor(skia.Color(255,255,255,int(255*al*k_)));R=h*.62;c.drawArc(skia.Rect.MakeXYWH(x-R,y-h*.32-R,2*R,2*R),-108+70*(1-k_),86*k_+8,False,p)
                    if AC[n]=='tiro':fogonazo(c,x+h*r*.40-ax,y-h*.86,dg,-14,1.15)
                    if AC[n]=='tambor':[anillo(c,x,y-h*.82,dg-.05*a_,210,14) for a_ in(0,1)]
                    if AC[n] in('golpe','mastil'):chispas(c,x,y-(h*.5 if AC[n]=='golpe' else 0),dg,int(g*4),22,800)
                if 0<=dl<.42:
                    chispas(c,x,y-h*.35,dl,100+i+b0,30,1050);anillo(c,x,y-h*.45,dl,300,16)
            # retrato
            e=eo((tt+.085)/.24);dx=-760*(1-e);bl=max(0,1-(tt+.085)/.21)**2*50;ry=-sum(16*math.exp(-(fi-FR[g])/60/.08) for g in gs if g>b0 and kind(g)=='C' and FR[g]<=fi)
            m=im(H8+f"ret_{q['k']}.png");LZ=(1-.55*HG)*(1+.30*KI*(tt>.3)+.42*CI)
            if tt<.12:[pinta(c,m,-70+dx-120*g_*(1-e),Y1+30,1060,bl,.3/g_,0,'l') for g_ in(1,2)]
            pinta(c,m,-70+dx+12*tt,Y1+30+ry,1060,bl,1,0,'l',LZ);c.restore()
            if fi-f1<2:inv=1
            qs_=[g for g in gs if kind(g)=='S' and 0<=fi-FR[g]<4]
            if qs_:los=(.85,.8) if fi in FR.values() else (.5,.5)
            if fi>=fq(b0+4)-4:los=(.95,1.6)
        else:
            i=u-4;b1=b0+4+i;f=(fi-fq(b1))/60;n=q['c'][i];uu=(fi-fq(b1))/((fq(b1+1) if b1<47 else 1897)-fq(b1))
            for m,l in enumerate(q['d']):
                nk=1+.035*(KI+CI);tx(c,desc(l,fi,fq(b0+4)+2*m,8),W/2,(458 if len(q['d'])==3 else 484)+m*(54 if len(q['d'])==3 else 58),'S7',44*nk,1-.35*HG,240,1)
            qq=qclip(n,uu);a0=int(qq);w_=qq-a0;x=clip(n,a0);x=x*(1-w_)+clip(n,a0+1)*w_ if w_>.05 else x
            half=float(b1)+.5 in FR and fi>=FR[b1+.5];(cx,cy),zf=ZC[(b1*3+j)%4]
            if n.startswith('m_'):(cx,cy),zf=(.5,.5),1.10
            dh=(fi-FR[b1+.5])/60 if half else 0
            zz=1+.16*math.exp(-f/.055)+.05*uu+((zf-1)*eo((dh+.02)/.10)+.13*math.exp(-dh/.05) if half else 0)+.05*SI-.04*HG
            zz=max(1.012,zz);px=cx*W if half else W/2;py=cy*CH if half else CH/2;e_=eo((dh+.02)/.10) if half else 0;px=W/2+(px-W/2)*e_*(1-1/zz)*2.4;py=CH/2+(py-CH/2)*e_*(1-1/zz)*2.4
            hx=W/2/zz;hy=CH/2/zz;px=min(max(px,hx),W-hx)-shx*.8*(zz-1)/zz*6;py=min(max(py,hy),CH-hy)-shy*.8*(zz-1)/zz*6;an=rz*.9
            M=cv2.getRotationMatrix2D((px,py),an,zz);M[0,2]+=W/2-px;M[1,2]+=CH/2-py;x=cv2.warpAffine(x,M,(W,CH),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
            if f<.075 and i%2:w9=int(110*(1-f/.08))|1;x=cv2.blur(x,(w9,1))
            if half and dh<.06:
                y_,x_=cv2.blur(x,(1,25)),cv2.blur(x,(25,1));x=.5*x+.25*(x_+y_)
            fl=.9*max(0,1-f/.075)**1.4*(1 if i in(0,2) else .4)+(.22*math.exp(-dh/.04) if half else 0)
            cap=np.clip(x*VI*(1-.62*HG)*(1+.25*math.exp(-dh/.08)*half)+fl,0,1)
            if any(kind(g)=='S' and 0<=fi-FR[g]<4 for g in FR):cap=losas(cap,fi,.95 if fi in FR.values() else .6,1.1 if fi in FR.values() else .7,.32)
            if b0+8<48 and fi>=fq(b0+8)-4:cap=losas(cap,fi,.95,1.6,.45)
    a=np.array(s.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType))[...,0].astype(np.float32)/255
    if cap is not None:a[Y0:Y1]=cap
    elif kk>=4:
        z=a[Y0-60:Y1];hm=cv2.resize(humo(t,fi),(W,Y1-Y0+60));a[Y0-60:Y1]=1-(1-z)*(1-hm*(1-z))
    if los and los[0]>.02:
        y0,y1=(700,1220) if kk<4 else (Y0-60,Y1);a[y0:y1]=losas(a[y0:y1],fi,*los)
    if inv:a[Y0-60:Y1]=.80-.62*a[Y0-60:Y1]
    # grano, rayas y parpadeo de película
    r=np.random.default_rng(fi//2);g=cv2.resize(r.standard_normal((H//2,W//2)).astype(np.float32),(W,H));a=a+g*(.034+.03*max(KI,CI)*.5)*np.clip(a*3,.10,1)
    if r.random()<.5:
        x0=int(r.integers(30,W-30));a[Y0-60:Y1,x0:x0+2]+=.10
    for _ in range(int(r.integers(0,4))):cv2.circle(a,(int(r.integers(W)),int(r.integers(Y0-60,Y1))),int(r.integers(1,4)),.55,-1)
    if t>FIN-.28:a*=1-cl((t-FIN+.28)/.25)
    return np.clip(a*255,0,255).astype(np.uint8)
if __name__=='__main__':
    o=sys.argv[1]
    if o=='s' or o=='f':
        fs=[round(float(x)*60) for x in sys.argv[2].split(',')] if o=='s' else list(range(*map(int,sys.argv[2].split(','))));n=int(sys.argv[4]) if len(sys.argv)>4 else 10;w=216;hh=384;q=np.zeros((hh*math.ceil(len(fs)/n),w*n),np.uint8)
        for i,f in enumerate(fs):q[i//n*hh:i//n*hh+hh,i%n*w:i%n*w+w]=cv2.resize(cuadro(f),(w,hh),interpolation=cv2.INTER_AREA)
        cv2.imwrite(sys.argv[3],q)
    if o=='v':
        import subprocess;f0,f1=int(sys.argv[2]),int(sys.argv[3]);p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','gray','-s',f'{W}x{H}','-r','60','-i','-','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',sys.argv[4]],stdin=subprocess.PIPE)
        for i in range(f0,f1):p.stdin.write(cuadro(i).tobytes())
        p.stdin.close();p.wait()
