"""vida.py: ciudades, casas, tropas y objetos vectoriales en 3D sobre el mapa (nítidos a cualquier zoom)
e=Escena(); e.camino(...); e.ciudad(...); e.casas(...); luego e.pinta(c,v,t,k) en cada fotograma. Tamaños 'u' en grados."""
from motor import *
import motor as _m
_ag={}
def agua_en(lo,la,mar=.0):
    """True si el punto cae en mar, lago o río dibujado (mar: margen en grados)"""
    k=(round(lo,4),round(la,4),mar)
    if k in _ag:return _ag[k]
    if '_J' not in _ag:_ag['_J']=json.load(open(D+'capas.json'))
    J=_ag['_J'];y=Y(la);r=False
    N=[n for n in J if (J[n]['ppd']>300 or n=='usa') and J[n]['x0']<lo<J[n]['x1'] and J[n]['y0']<y<J[n]['y1'] and os.path.exists(D+n+'_m.png')]
    if N:
        n=max(N,key=lambda q:J[q]['ppd']);im=_m._mascara(n);z=J[n];f=im.shape[1]/(z['x1']-z['x0'])
        for dx,dy in((0,0),(mar,0),(-mar,0),(0,mar),(0,-mar)):
            a,b=int((y+dy-z['y0'])*f),int((lo+dx-z['x0'])*f)
            if 0<=a<im.shape[0] and 0<=b<im.shape[1] and im[a,b]<128:r=True
    if not r:
        for bx,L,w in _m._rios():
            if bx[0]-.05<lo<bx[2]+.05 and bx[1]-.05<y<bx[3]+.05 and np.sqrt(((L-[lo,y])**2).sum(1)).min()<w*.6+mar:r=True;break
    _ag[k]=r;return r
def pr(v,P):
    """mundo (lon,y) -> pantalla"""
    P=np.asarray(P,float);q=v.M@np.stack([P[:,0],P[:,1],np.ones(len(P))]);return (q[:2]/q[2]).T
def pol(c,q,col_,a=1.,w=0,cb='#000000',ab=.35):
    p=skia.Path();p.addPoly([skia.Point(float(x),float(y)) for x,y in q],True);c.drawPath(p,pt(col_,a))
    if w:c.drawPath(p,pt(cb,ab*a,w=w))
def alt(v,x,y):
    """px por grado de altura en ese punto"""
    a=pr(v,[(x-.001,y),(x+.001,y)]);return float(np.hypot(*(a[1]-a[0]))/.002*math.sin(math.radians(max(18,v.tilt)))*1.12)
def giro(P,x,y,an):C,S=math.cos(an),math.sin(an);return [(x+a*C-b*S,y+a*S+b*C) for a,b in P]
def prisma(c,v,P,h,muro='#b9a88c',techo='#6d5b4a',a=1.,g=1.,som=True,base=0.,borde=1.2,vent=None):
    """polígono de mundo extruido h grados. vent: (filas,cols,color)"""
    if a<=0 or g<=0:return
    P=np.asarray(P,float);q=pr(v,P);cx,cy=P.mean(0);H_=alt(v,cx,cy);up=np.array([0,-(h*g+base)*H_]);b0=np.array([0,-base*H_])
    if q[:,0].max()<-80 or q[:,0].min()>v.W+80 or q[:,1].max()<-80 or q[:,1].min()>v.H+300:return
    if som and base==0:Z=np.vstack([q,q+[h*g*H_*.55,h*g*H_*.22]]).astype(np.float32);pol(c,cv2.convexHull(Z)[:,0],'#04080c',.34*a)
    n=len(q);ctr=q.mean(0)
    for i in sorted(range(n),key=lambda i:q[i][1]+q[(i+1)%n][1]):
        p,r=q[i],q[(i+1)%n]
        if (p[1]+r[1])/2<ctr[1]-.01:continue
        nx=(p[0]+r[0])/2-ctr[0];sh=.78 if nx>abs(ctr[1]-(p[1]+r[1])/2)*.8 else 1.
        pol(c,[p+b0,r+b0,r+up,p+up],mez('#000000',muro,sh),a,borde)
        if vent and h*g*H_>9:
            f,k_,cv_=vent;wd=np.hypot(*(r-p))
            if wd>14:
                k_=max(1,min(k_,int(wd/9)))
                for z in range(k_):
                    for w in range(f):
                        s=p+(r-p)*((z+.5)/k_)+up*((w+.62)/f);dx=(r-p)/k_*.24;dy=np.array([0,-h*g*H_/f*.24]);pol(c,[s-dx-dy,s+dx-dy,s+dx+dy,s-dx+dy],cv_,a*.95)
    pol(c,q+up,techo,a,borde);return q+up
def casa(c,v,x,y,w,d,h,an=0.,muro='#a5503c',tej='#4b4642',a=1.,g=1.,vent='#2a2f3a',chim=False,t=0.):
    """casa con tejado a dos aguas. w,d,h en grados"""
    P=giro([(-w/2,-d/2),(w/2,-d/2),(w/2,d/2),(-w/2,d/2)],x,y,an);q=pr(v,P);H_=alt(v,x,y)
    if q[:,0].max()<-60 or q[:,0].min()>v.W+60 or q[:,1].max()<-60 or q[:,1].min()>v.H+200:return
    prisma(c,v,P,h,muro,tej,a,g,vent=(max(1,round(h/d*1.2)),max(1,round(w/d*1.6)),vent) if vent else None);up=np.array([0,-h*g*H_]);R=np.array([0,-(h+d*.52)*g*H_])
    m0=(q[0]+q[3])/2+R;m1=(q[1]+q[2])/2+R;T=q+up;L=[([T[0],T[1],m1,m0],1.12),([T[3],T[2],m1,m0],.9)]
    if q[0][1]>q[2][1]:L=L[::-1]
    pol(c,L[0][0],mez('#000000',tej,.8),a,1.2)
    for tri in((T[0],T[3],m0),(T[1],T[2],m1)):pol(c,tri,mez('#000000',muro,.86),a,1.)
    pol(c,L[1][0],mez(tej,'#ffffff',.08),a,1.2)
    if chim:
        z=m0*.75+m1*.25;s=max(2.,w*H_*.09);c.drawRect(skia.Rect.MakeXYWH(float(z[0]-s/2),float(z[1]-s*1.6),s,s*2),pt('#6d3b30',a))
        for i in range(4):f=(t*.35+i/4+x*50)%1;c.drawCircle(float(z[0]+f*s*4+math.sin(f*5)*s),float(z[1]-s*2-f*s*9),s*(.5+f*1.5),pt('#e9e9e6',.42*a*(1-f),blur=s*.4))
def cono(c,v,x,y,r,h,col_='#d9c49a',a=1.,g=1.,punta='#5a4630',t=0.,humo_=False):
    """tipi o choza"""
    q=pr(v,[(x-r,y),(x+r,y),(x,y+r*.8)]);H_=alt(v,x,y);p=(q[0]+q[1])/2+[0,-h*g*H_];w=float(q[1][0]-q[0][0]);b=float(q[2][1]);X0,Y0=map(float,q[0]);X1,Y1=map(float,q[1]);px,py=map(float,p)
    c.drawOval(skia.Rect.MakeXYWH(X0,Y0-w*.12,w*1.5,w*.42),pt('#04080c',.32*a))
    A=skia.Path();A.moveTo(X0,Y0);A.quadTo(px,b+w*.16,X1,Y1);A.lineTo(px,py);A.close();c.drawPath(A,pt(col_,a));B=skia.Path();B.moveTo(px,py);B.lineTo(X1,Y1);B.quadTo(px+w*.2,b+w*.06,px+w*.08,b+w*.03);B.close();c.drawPath(B,pt(mez('#000000',col_,.76),a));c.drawPath(A,pt('#000000',.4*a,w=1.4))
    D_=skia.Path();D_.moveTo(px-w*.10,b);D_.lineTo(px,b-w*.45);D_.lineTo(px+w*.07,b);D_.close();c.drawPath(D_,pt('#2a1c10',.9*a))
    if punta:[c.drawLine(px,py+w*.06,px+z*w,py-w*.14,pt(punta,a,w=max(1.4,w*.03))) for z in(-.09,0,.09)]
    if humo_:humo(c,px,py-w*.1,t+x*9,w*.12,4,'#dcdcd8',.5*a)
def tienda(c,v,x,y,w,a=1.,g=1.,col_='#efe9dc'):casa(c,v,x,y,w,w*.8,w*.02,0,mez('#000000',col_,.8),col_,a,g,None)
def monticulo(c,v,x,y,w,h,a=1.,g=1.,niv=1,choza=False,col_='#7f9440'):
    b=0.;W_=w
    for i in range(niv):
        P=[(x-W_/2,y-W_*.4),(x+W_/2,y-W_*.4),(x+W_/2,y+W_*.4),(x-W_/2,y+W_*.4)];q=pr(v,P);H_=alt(v,x,y);z=W_*.68;T=pr(v,[(x-z/2,y-z*.4),(x+z/2,y-z*.4),(x+z/2,y+z*.4),(x-z/2,y+z*.4)])-[0,(b+h)*g*H_];q=q-[0,b*g*H_]
        if i==0:pol(c,q+[W_*H_*.05,W_*H_*.03],'#04080c',.32*a)
        pol(c,[q[1],q[2],T[2],T[1]],mez('#000000',col_,.62),a,1.);pol(c,[q[0],q[3],T[3],T[0]],mez(col_,'#ffffff',.12),a,1.);pol(c,[q[3],q[2],T[2],T[3]],mez('#000000',col_,.84),a,1.);pol(c,T,mez(col_,'#f4e6a8',.34),a,1.2)
        if i==0:s=(q[3]+q[2])/2;r=(T[3]+T[2])/2;l=(q[2][0]-q[3][0])*.07;pol(c,[s-[l,0],s+[l,0],r+[l*.8,0],r-[l*.8,0]],'#d9c58e',.9*a)
        b+=h;W_=z*.82
    if choza:
        H_=alt(v,x,y);c.save();c.translate(0,-float(b*g*H_));cono(c,v,x,y,w*.10,w*.17,'#b08a4c',a,g,None);c.restore()
def gente_(c,v,x,y,px,col_='#ffffff',a=1.,ic='person',t=0.,flip=False,anda=True,ang=0.):
    q=pr(v,[(x,y)])[0];s=px*v.W/2560;X,Y_=map(float,q)
    if not(-60<X<v.W+60 and -60<Y_<v.H+60) or s<=0:return
    b=abs(math.sin(t*8+x*999))*s*.10 if anda else 0
    if ic=='musket':
        sg=-1 if flip else 1;gente_(c,v,x,y,px,col_,a,'person',t,flip,anda,ang)
        if not ang:X+=sg*s*.16;Y0=Y_-s*.56-b;[c.drawLine(X-sg*s*.16,Y0+s*.16,X+sg*s*.34,Y0-s*.30,pt(co,a,w=w_)) for co,w_ in(('#0a1420',s*.11),('#e9d3a6',s*.055))]
        return
    c.drawOval(skia.Rect.MakeXYWH(X-s*.30,Y_-s*.07,s*.72,s*.2),pt('#000000',.42*a));imagen(c,icono(ic,'#0a1420'),X+1.6,Y_-s*.5-b+1.6,s*1.08,.8*a,ang,flip);imagen(c,icono(ic,col_),X,Y_-s*.5-b,s,a,ang,flip)
def coche(c,v,x,y,u,an,col_='#d23b34',a=1.,largo=2.2,alto=.7,cab=True,vent='#bfe3f2'):
    P=giro([(-u*largo/2,-u/2),(u*largo/2,-u/2),(u*largo/2,u/2),(-u*largo/2,u/2)],x,y,an);prisma(c,v,P,u*alto*.62,col_,col_,a,1.,borde=1.)
    if cab:P=giro([(-u*largo*.28,-u*.42),(u*largo*.22,-u*.42),(u*largo*.22,u*.42),(-u*largo*.28,u*.42)],x,y,an);prisma(c,v,P,u*alto*.5,vent,mez(col_,'#ffffff',.15),a,1.,som=False,base=u*alto*.62,borde=1.)
def arbolito(c,v,x,y,u,col_='#4d7d38',a=1.,palm=False):
    X,Y_=map(float,pr(v,[(x,y)])[0]);s=u*alt(v,x,y)
    if s<=0:return
    c.drawOval(skia.Rect.MakeXYWH(X-s*.3,Y_-s*.12,s*1.1,s*.36),pt('#04080c',.32*a));c.drawLine(X,Y_,X+(s*.15 if palm else 0),Y_-s*(1.5 if palm else .5),pt('#5a4128',a,w=max(1.5,s*.12)))
    if palm:
        X+=s*.15;Y_-=s*1.5
        for i in range(7):an=i*.9;p=skia.Path();p.moveTo(X,Y_);p.quadTo(X+math.cos(an)*s*.5,Y_-s*.35+math.sin(an)*s*.2,X+math.cos(an)*s*.85,Y_+s*.15+math.sin(an)*s*.25);c.drawPath(p,pt('#4f8a35',a,w=max(2,s*.13)))
    else:
        for dx,dy,r,k in((0,-.75,.48,.72),(-.08,-.85,.38,.95),(-.16,-.95,.22,1.2)):c.drawCircle(X+dx*s,Y_+dy*s,s*r,pt(mez('#000000',col_,k) if k<1 else mez(col_,'#ffffff',.18),a))
TIPOS=dict(colonial=(('#a5503c','#b25d46','#cdbb98','#8f4636'),('#4b4642','#5a4a3e','#3e4248'),'#cbb68c',(1.,1.5)),cabana=(('#7a5a3a','#8a6845'),('#a08a58','#8d7748'),'#c0a878',(.7,.9)),moderna=(('#c9ccd2','#a9b2bd','#d8cdb8','#8f9aa8','#b98f74'),('#6b727c','#8a8f98'),'#4c5057',(1.,3.2)),torres=(('#b8c4d2','#8fa3b8','#d2c4a6','#a7b0ba','#7f93a8'),('#5f6873','#77818c'),'#4c5057',(3.,11.)),suburbio=(('#f0e6d2','#dbe6ee','#f2d9c4','#e6ecd6'),('#a8493c','#5b6b7c','#7c5a44','#4c5a4a'),'#565b62',(.75,.95)),latino=(('#e8c98e','#e6a878','#f0e2c4','#d98f6a','#bcd4cf'),('#b8583a','#a04a32'),'#d3bd94',(1.,1.9)))
class Escena:
    """objetos ordenados por profundidad con entrada escalonada"""
    def __init__(s):s.o=[];s.s=[]
    def mete(s,lo,la,f,ini=0.,yy=None):s.o.append((lo,Y(la) if yy is None else yy,f,ini))
    def mueve(s,pos,f,ini=0.):s.o.append((pos,None,f,ini))
    def suelo(s,f):s.s.append(f)
    def pinta(s,c,v,t,k=1.):
        if isinstance(v,Globo) or k<=0:return
        for f in s.s:f(c,v,t,k)
        L=[];m=v.w*.08
        for a,b,f,i in s.o:
            if t<i:continue
            if b is None:
                q=a(t)
                if q is None:continue
                x,y=q[0],Y(q[1])
            else:x,y=a,b
            if v.vb[0]-m<x<v.vb[2]+m and v.vb[1]-m<y<v.vb[3]+m*2:L.append((y,x,f,i))
        for y,x,f,i in sorted(L,key=lambda z:z[0]):f(c,v,x,y,t,k,eb((t-i)/.45) if t-i<.45 else 1.)
    # --- piezas
    def camino(s,L,w,col_='#cbb68c',ini=0.,d=1.2,borde='#6e5b3c',curva=True):
        q=np.asarray(L,float);q=ruta(q,60) if len(q)>2 and curva else q;q=np.c_[q[:,0],YA(q[:,1])]
        def f(c,v,t,k):
            g=eio((t-ini)/d)
            if g<=0:return
            c.save();c.concat(v.m);p=skia.Path();n=max(1,(len(q)-1)*g);p.moveTo(float(q[0][0]),float(q[0][1]))
            for i in range(1,math.ceil(n)+1):z=q[i] if i<=n else q[i-1]+(q[i]-q[i-1])*(n-i+1);p.lineTo(float(z[0]),float(z[1]))
            z=max(w,2.4/v.s);c.drawPath(p,pt(borde,.55*k,w=z*1.35));c.drawPath(p,pt(col_,k,w=z));c.restore()
        s.suelo(f)
    def ciudad(s,lo,la,nx,ny,u,kind='colonial',ini=0.,dur=1.6,an=0.,sem=0,hueco=.12,cae=.6,calle=None,mar=.0,evita=(),noche=False,h=1.):
        """cuadrícula de manzanas de casas centrada en lo,la. u: lado de una casa en grados"""
        r=np.random.default_rng(sem);X0,Y0=lo,Y(la);pas=u*4.2;K=TIPOS[kind];tejado=kind in('colonial','cabana','suburbio');cc=calle or K[2];Lm=[]
        for i in range(nx+1):Lm.append(((i-nx/2)*pas,-ny*pas/2,(i-nx/2)*pas,ny*pas/2))
        for j in range(ny+1):Lm.append((-nx*pas/2,(j-ny/2)*pas,nx*pas/2,(j-ny/2)*pas))
        Sg=[]
        for a,b,d,e in Lm:
            A=giro([(a,b),(d,e)],X0,Y0,an);n=30;Sg.append([(None if agua_en(lerp(A[0][0],A[1][0],q/n),inv(lerp(A[0][1],A[1][1],q/n))) else (lerp(A[0][0],A[1][0],q/n),lerp(A[0][1],A[1][1],q/n))) for q in range(n+1)])
        def malla(c,v,t,k):
            g=eo((t-ini+.3)/.9)
            if g<=0:return
            p=skia.Path()
            for S_ in Sg:
                pen=False
                for z in S_[:int(len(S_)*g)]:
                    if z is None:pen=False;continue
                    (p.lineTo if pen else p.moveTo)(*z);pen=True
            c.save();c.concat(v.m);c.drawPath(p,pt('#3a3324',.4*k,w=u*1.24));c.drawPath(p,pt(cc,k,w=u*.95));c.restore()
        s.suelo(malla);N=0
        for i in range(nx):
            for j in range(ny):
                for a in range(3):
                    for b in range(3):
                        if a==1 and b==1 and kind!='torres':continue
                        x=(i-nx/2)*pas+u*(.85+a*1.25);y=(j-ny/2)*pas+u*(.85+b*1.25);R=math.hypot(x/(nx*pas/2),y/(ny*pas/2))
                        if r.random()<hueco+max(0,R-.75)*cae*2:continue
                        (X,Y_),=giro([(x,y)],X0,Y0,an);L_=inv(Y_)
                        if agua_en(X,L_,mar+u*.6) or any(math.hypot(X-e[0],Y_-Y(e[1]))<e[2] for e in evita):continue
                        m=K[0][r.integers(len(K[0]))];tj=K[1][r.integers(len(K[1]))];hh=u*r.uniform(*K[3])*h*(1.25-.6*min(1,R) if kind in('torres','moderna') else 1);w=u*r.uniform(.8,1.05);d=u*r.uniform(.7,.95);ch=r.random()<.16;vt='#ffd76a' if noche and r.random()<.7 else '#2c3340'
                        def f(c,v,x,y,t,k,g,m=m,tj=tj,hh=hh,w=w,d=d,ch=ch,vt=vt):
                            if tejado:casa(c,v,x,y,w,d,hh,an,m,tj,k,g,vt,ch,t)
                            else:prisma(c,v,giro([(-w/2,-d/2),(w/2,-d/2),(w/2,d/2),(-w/2,d/2)],x,y,an),hh,m,tj,k,g,vent=(max(1,int(hh/u*1.6)),3,vt))
                        s.mete(X,None,f,ini+dur*min(1,R/1.4)*r.uniform(.7,1.1)+.1,Y_);N+=1
        s.dat=(X0,Y0,nx,ny,pas,an);return N
    def trafico(s,n,u,ini=0.,vel=1.,cols=('#d23b34','#f0c33c','#e9edf2','#3b6fb8','#4a4f57'),kind='coche',dat=None,sem=3):
        """vehículos (coche, carro) o peatones (kind=tamaño en px) por las calles de la última ciudad"""
        X0,Y0,nx,ny,pas,an=dat or s.dat;r=np.random.default_rng(sem)
        for i in range(n):
            h=r.random()<.5;k=(r.integers(1,max(2,ny if h else nx))-(ny if h else nx)/2)*pas+u*.25*(1 if r.random()<.5 else -1);L=(nx if h else ny)*pas;f0=r.random();ve=vel*pas*.32*r.uniform(.7,1.2)*(1 if r.random()<.5 else -1);co=cols[r.integers(len(cols))]
            def pos(t,h=h,k=k,L=L,f0=f0,ve=ve):
                z=((f0*L+t*ve)%L)-L/2;(x,y),=giro([(z,k) if h else (k,z)],X0,Y0,an);la=inv(y);return None if agua_en(round(x,3),round(la,3)) else (x,la)
            A=an+(0 if h else math.pi/2)
            if kind=='coche':s.mueve(pos,lambda c,v,x,y,t,k,g,co=co,A=A:coche(c,v,x,y,u*.42,A,co,k),ini)
            elif kind=='carro':s.mueve(pos,lambda c,v,x,y,t,k,g,A=A:coche(c,v,x,y,u*.42,A,'#8a6238',k,2.,.5,True,'#e9e0cc'),ini)
            else:s.mueve(pos,lambda c,v,x,y,t,k,g,co=co,ve=ve:gente_(c,v,x,y,kind,co,k,'walk',t,ve<0),ini)
    def tropa(s,lo,la,nx,ny,dx,dy,col_,ic='person',px=44,a=None,mv=(0.,1.),ini=0.,cae=None,fuego_=0.,an=0.,sem=0,flip=False):
        """formación nx por ny; a=(lon,lat) destino entre mv segundos; cae=(t0,t1,frac) bajas; fuego_: disparos por segundo"""
        r=np.random.default_rng(sem);A=a or (lo,la)
        for j in range(ny):
            for i in range(nx):
                (ox,oy),=giro([((i-(nx-1)/2)*dx,(j-(ny-1)/2)*dy)],0,0,an);m=r.random();ph=r.random()*9
                def pos(t,ox=ox,oy=oy,m=m):
                    q=t if not cae or m>cae[2] else min(t,lerp(cae[0],cae[1],m/cae[2]));g=eio((q-mv[0])/max(.01,mv[1]-mv[0]));return lerp(lo,A[0],g)+ox,inv(Y(lerp(la,A[1],g))+oy)
                def f(c,v,x,y,t,k,g,m=m,ph=ph):
                    mu=0 if not cae or m>cae[2] else cl((t-lerp(cae[0],cae[1],m/cae[2]))/.35);an_=mv[0]<t<mv[1] and not mu;gente_(c,v,x,y,px*g,col_,k*(1-.45*mu),ic,t+ph,flip,an_,mu*82*(-1 if flip else 1))
                    if fuego_ and not mu:
                        q=(t*fuego_+ph)%1;p=pr(v,[(x,y)])[0];s_=px*v.W/2560;sg=-1 if flip else 1
                        if q<.12:c.drawCircle(float(p[0]+sg*s_*.5),float(p[1]-s_*.6),s_*.2,pt('#fff0a8',k,blur=3))
                        elif q<.6:c.drawCircle(float(p[0]+sg*s_*(.6+q)),float(p[1]-s_*(.6+q*.8)),s_*(.15+q*.5),pt('#efece6',.4*k*(1-q/.6),blur=5))
                s.mueve(pos,f,ini)
    def arboles(s,n,lo,la,rx,ry,u,ini=0.,sem=0,palm=False,col_='#4d7d38'):
        r=np.random.default_rng(sem)
        for _ in range(n):
            x,y=lo+rx*r.uniform(-1,1),la+ry*r.uniform(-1,1)
            if agua_en(x,y,u*.3):continue
            z=u*r.uniform(.8,1.3);s.mete(x,y,lambda c,v,x,y,t,k,g,z=z:arbolito(c,v,x,y,z*g,col_,k,palm),ini+r.random())
    def casas(s,L,u,muro='#7a5a3a',tej='#a08a58',ini=0.,paso=.12,chim=True,noche=False):
        for i,q in enumerate(L):s.mete(q[0],q[1],lambda c,v,x,y,t,k,g,an=(q[2] if len(q)>2 else 0):casa(c,v,x,y,u*1.25,u,u*.75,an,muro,tej,k,g,'#ffd76a' if noche else '#2c2a26',chim,t),ini+i*paso)
    def tiendas(s,L,u,ini=0.,paso=.08,col_='#efe9dc'):
        for i,q in enumerate(L):s.mete(q[0],q[1],lambda c,v,x,y,t,k,g:tienda(c,v,x,y,u,k,g,col_),ini+i*paso)
    def tipis(s,L,u,ini=0.,paso=.15,col_='#e2cfa6'):
        for i,q in enumerate(L):s.mete(q[0],q[1],lambda c,v,x,y,t,k,g,i=i:cono(c,v,x,y,u*.5,u*1.15,col_,k,g,t=t,humo_=i%2==0),ini+i*paso)
    def hogueras(s,L,r=16,ini=0.):
        for i,(a,b) in enumerate(L):s.mete(a,b,lambda c,v,x,y,t,k,g:fuego(c,*map(float,pr(v,[(x,y)])[0]),t+x*50,r*v.W/2560,k),ini+i*.1)
    def bloque(s,lo,la,w,d,h,muro,techo,ini=0.,an=0.,vent=None,base=0.,dy=0.):s.mete(lo,la,lambda c,v,x,y,t,k,g:prisma(c,v,giro([(-w/2,-d/2),(w/2,-d/2),(w/2,d/2),(-w/2,d/2)],x,y,an),h,muro,techo,k,g,vent=vent,base=base),ini,Y(la)+dy)
    def poli(s,P,h,muro,techo,ini=0.,base=0.):
        Q=[(a,Y(b)) for a,b in P];yy=max(q[1] for q in Q);s.mete(sum(q[0] for q in Q)/len(Q),None,lambda c,v,x,y,t,k,g:prisma(c,v,Q,h,muro,techo,k,g,base=base),ini,yy)
    def iglesia(s,lo,la,u,ini=0.,muro='#f1ece0'):
        def f(c,v,x,y,t,k,g):
            casa(c,v,x,y,u*1.9,u*1.,u*1.,0,muro,'#4b4642',k,g);X=x-u*.95;prisma(c,v,giro([(-u*.3,-u*.3),(u*.3,-u*.3),(u*.3,u*.3),(-u*.3,u*.3)],X,y+u*.05,0),u*1.9,muro,muro,k,g);q=pr(v,[(X-u*.3,y+u*.05),(X+u*.3,y+u*.05)]);H_=alt(v,X,y);z=u*1.9*H_*g;pol(c,[q[0]-[0,z],q[1]-[0,z],(q[0]+q[1])/2-[0,z+u*1.2*H_*g]],'#5a5f66',k,1.)
        s.mete(lo,la,f,ini)
