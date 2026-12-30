from comun import *
T=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'tp.json')));S_=T['s'];B=T['b'];DUR=round(T['dur']+.35,2)
K=lambda n:S_[n]['k'];T0=lambda n:S_[n]['t'];F_=lambda n:S_[n]['f']
NEMO=(-123.4,-48.88);Re=6371.
# iso, punto que toca, km reales desde el Punto Nemo, rótulo, sitio
A=[('cl',-109.44,-27.2,2692,'CHILE','ISLA DE PASCUA','CL'),('gb',-124.78,-24.67,2694,'REINO UNIDO','ISLAS PITCAIRN','GB'),('fr',-144.31,-27.64,2964,'FRANCIA','POLINESIA','FR'),('nz',-176.11,-44.27,3981,'NUEVA ZELANDA','ISLAS CHATHAM','NZ'),
('ki',-151.78,-11.45,4917,'KIRIBATI','ISLA FLINT','KI'),('au',-201.12,-54.75,5104,'AUSTRALIA','ISLA MACQUARIE','AU'),('to',-174.92,-21.45,5446,'TONGA','ISLA ATA','TO'),('us',-168.16,-14.53,5574,'ESTADOS UNIDOS','SAMOA AMERICANA','US')]
TK=[K(a[6]) for a in A]
RT=[.95,*TK];RK=[1300.,2692,2694.5,2964,3981,4917,5104,5446,5574]
def radio(t):
    if t<RT[0]:return 1300.
    for i in range(8):
        if t<RT[i+1]:
            u=(t-RT[i])/(RT[i+1]-RT[i]);return lerp(RK[i],RK[i+1],ss(u) if i else u**1.3)
    return 5574.
GC=[gc(NEMO,(a[1],a[2]),90) for a in A]
for g in GC:g[:,0]=np.where(g[:,0]>-60,g[:,0]-360,g[:,0])
_bo={}
def bola(iso,R=230):
    if iso not in _bo:
        im=cv2.imdecode(np.frombuffer(__import__('cairosvg').svg2png(url=D+f'banderas/{iso}.svg',output_width=900),np.uint8),1);h,w=im.shape[:2];n=2*R+8;y,x=np.mgrid[0:n,0:n];x=(x-n/2)/R;y=(y-n/2)/R;r2=x*x+y*y;z=np.sqrt(np.clip(1-r2,0,1))
        u=np.arcsin(np.clip(x,-1,1))/np.pi*1.15;q=np.arcsin(np.clip(y,-1,1))/np.pi*1.05;mx=(u*1.0*h*1.25+w/2);my=(q+.5)*h
        if iso in('us','au','nz','to'):mx=mx-w*.10
        o=cv2.remap(im,np.clip(mx,0,w-1).astype(np.float32),np.clip(my,0,h-1).astype(np.float32),cv2.INTER_AREA).astype(float)
        l=np.clip(-.45*x-.62*y+.64*z,0,1);o=o*(.52+.62*l)[...,None];s=np.exp(-((x+.36)**2+(y+.46)**2)/.030)*.55+np.clip(1-np.abs(np.sqrt(r2)-.93)/.05,0,1)*np.clip(x*.5+y*.7,0,1)*.32;o=o+(255-o)*s[...,None]
        al=np.clip((1-np.sqrt(r2))*R+.5,0,1);b=np.dstack([np.clip(o,0,255)*al[...,None],al*255]).astype(np.uint8);_bo[iso]=skia.Image.fromarray(np.ascontiguousarray(b),colorType=skia.kBGRA_8888_ColorType,copy=True).withDefaultMipmaps()
    return _bo[iso]
def pinta_bola(c,iso,x,y,r,t,ex='guau',rot=0,sx=1,sy=1,sem=0,mira=(0,0)):
    if r<2:return
    c.save();c.translate(x,y);c.rotate(rot);c.scale(sx,sy);c.drawCircle(0,0,r+max(3,r*.045),pt('#0a0f16'));c.drawImageRect(bola(iso),skia.Rect.MakeXYWH(-r-r*4/230,-r-r*4/230,2*r+r*8/230,2*r+r*8/230),LIN,skia.Paint(AntiAlias=True));cara(c,0,-r*.12,r*.42,t,ex,1,mira,sem);c.restore()
NAR,CLA,OSC,VEN,BOR='#f2542d','#ff9a5c','#a3231d','#ffd9c2','#3d0b12'
def cinta(P,r,off=0.,k=1.):
    """polígono de ancho 2*r*k desplazado off*r por la normal"""
    d=np.gradient(P,axis=0);d/=np.linalg.norm(d,axis=1)[:,None]+1e-6;n=np.stack([-d[:,1],d[:,0]],1);q=np.vstack([P+n*((off+k)*r)[:,None],(P+n*((off-k)*r)[:,None])[::-1]]);p=skia.Path();p.addPoly([skia.Point(float(a),float(b)) for a,b in q],True);p.setFillType(skia.PathFillType.kWinding);return p,n
def trazo(c,P,r,color,a=1.,ext=0.,k=1.,desp=(0,0),blur=0):
    """grosor variable: muchos segmentos con extremos redondos (sin huecos en curvas cerradas)"""
    p=pt(color,1 if a>=1 else a,w=1,blur=blur) if blur else pt(color,a,w=1)
    if a<1 and not blur:c.saveLayerAlpha(None,int(255*a));p=pt(color,1,w=1)
    for i in range(len(P)-1):
        p.setStrokeWidth(float(max(1.,(r[i]+r[i+1])*k+2*ext)));c.drawLine(float(P[i,0]+desp[0]*r[i]),float(P[i,1]+desp[1]*r[i]),float(P[i+1,0]+desp[0]*r[i]),float(P[i+1,1]+desp[1]*r[i]),p)
    if a<1 and not blur:c.restore()
def tentaculo(c,P,r,lado,t,parte=None,sombra=True):
    if parte is not None:P,r=P[parte],r[parte]
    if len(P)<3:return
    if sombra:
        for i in range(1):trazo(c,P+np.array([[16,34]]),r,'#021018',.34)
    trazo(c,P,r,BOR,1,ext=5);trazo(c,P,r,OSC);trazo(c,P,r,NAR,1,k=.80,desp=(-.12,-.16));trazo(c,P,r,CLA,.75,k=.30,desp=(-.36,-.46));trazo(c,P,r,'#ffe3c9',.5,k=.09,desp=(-.46,-.56))
    d=np.gradient(P,axis=0);L=np.linalg.norm(d,axis=1);d/=L[:,None]+1e-6;n=np.stack([-d[:,1],d[:,0]],1)*lado;s=np.cumsum(L);nx=s[0]+20
    for i in range(1,len(P)-1): # ventosas
        if s[i]>=nx and r[i]>4.5:
            nx=s[i]+max(9,r[i]*.86);x,y=P[i]+n[i]*r[i]*.60;an=math.degrees(math.atan2(d[i,1],d[i,0]));q=r[i]*.36
            c.save();c.translate(float(x),float(y));c.rotate(an);c.drawOval(skia.Rect.MakeXYWH(-q,-q*.78,2*q,q*1.56),pt(BOR,.75));c.drawOval(skia.Rect.MakeXYWH(-q*.84,-q*.66,1.68*q,q*1.3),pt(VEN));c.drawOval(skia.Rect.MakeXYWH(-q*.42,-q*.30,.84*q,q*.62),pt('#c9675a'));c.restore()
def res(P,n):
    s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];u=np.linspace(0,s[-1],n);return np.stack([np.interp(u,s,P[:,0]),np.interp(u,s,P[:,1])],1)
def brazo(v,i,t,R):
    """curva en pantalla del brazo i + radio + centro de la bola"""
    km=min(radio(t),A[i][3]);g=GC[i];f=km/A[i][3];n=max(3,int(90*f));q=v.xyn(np.vstack([g[:n],[(lerp(g[min(89,n-1),0],g[min(89,n),0],0),g[min(89,n-1),1])]])[:n]);a0=v.xyn(g[:1])[0]
    ca=TK[i];u=t-ca;P=res(q,64);L=np.linalg.norm(np.diff(P,axis=0),axis=1).sum();s=np.linspace(0,1,64);d=np.gradient(P,axis=0);d/=np.linalg.norm(d,axis=1)[:,None]+1e-6;N=np.stack([-d[:,1],d[:,0]],1)
    am=min(L*.13,95)*(1 if u<0 else .35+.65*math.exp(-u*5));w=np.sin(2*np.pi*(s*1.25-t*.95)+i*1.9)*s**.8*(1.0-.35*s)*am+np.sin(2*np.pi*(s*2.6-t*1.7)+i)*s*am*.25
    if u>=0:
        w*=np.where(s>.75,1-(s-.75)*2.6,1);w+=math.sin(u*22)*math.exp(-u*5)*26*np.sin(np.pi*s)
    P=P+N*w[:,None];ro=R*.40*(1-s)**.8+R*.085;return P,ro,u
def abanico(x0,y0,R,j,t,su):
    an=math.radians((-172,-150,-124,-104,-76,-56,-30,-8)[(3,4,2,0,5,1,6,7)[j]]);an-=azote2(j,t)*(1 if math.cos(an)>=0 else -1);s=np.linspace(0,1,64);L=R*(2.35+.5*math.sin(t*1.7+j*2))*(1 if j not in(0,1) else 1.12)*max(.05,su);sg=1 if math.cos(an)>=0 else -1
    th=an-sg*.55*np.sin(s*np.pi*.9)+sg*(1.5+.5*math.sin(t*2.6+j*1.3))*s**3+.34*np.sin(s*5.2-t*4.2+j*1.7)*s;d=np.stack([np.cos(th),np.sin(th)],1)*(L/63);P=np.cumsum(d,0)+np.array([x0+math.cos(an)*R*.75,y0+R*.22]);return P
AZ=[(.395,0),(.79,1),(1.185,0),(1.58,1)] # azotes al agua: (t, lado)
def azote2(j,t):
    k=(3,4,2,0,5,1,6,7)[j];o=0
    for g,l in AZ:
        if k in((0,1) if l==0 else (6,7)):
            u=t-g
            if -.32<u<-.07:o+=1.0*ss((u+.32)/.22)
            elif -.07<=u<0:o+=1.0*(1-((u+.07)/.07)**2)
            elif 0<=u<.3:o-=.16*math.exp(-u*12)
    return o
def agarre(P,r,u,rb,i,t):
    """bola en la punta con rizo alrededor. devuelve centro, detrás, delante"""
    e=P[-1]-P[-8];e/=np.linalg.norm(e)+1e-6;C=P[-1]+e*rb*.35+np.array([0,-1.])*eb(cl((u-.10)/.45))*rb*(1.05 if i!=7 else 1.75)
    C=C+np.array([math.sin(t*5.2+i)*rb*.07,math.cos(t*4.3+i*2)*rb*.06]);g=eo(cl(u/.28));sg=1 if i%2 else -1
    th=np.linspace(0,1,46);a0=math.atan2(P[-6,1]-C[1],P[-6,0]-C[0]);an=a0+sg*th*(2*np.pi*1.12)*g;rad=rb*(1.14+.10*np.sin(th*np.pi*1.0));Q=np.stack([C[0]+np.cos(an)*rad,C[1]+rb*.18+np.sin(an)*rad*.48],1)
    k=cl(u/.2);M=P.copy();dz=Q[0]-P[-1];M+=dz*(np.linspace(0,1,len(P))**2.2)[:,None];return C,M,Q,np.linspace(r[-1],r[-1]*.55,46)*1.25
def cabeza(c,x,y,R,t,mira=(0,0),ex='malo',sube=1.):
    """manto, ojos y ceja. (x,y) = centro de la base"""
    k=1+.025*math.sin(t*5);c.save();c.translate(x,y);c.scale(k,(2-k)*sube)
    def manto(d=0):
        p=skia.Path();p.moveTo(-R*.98-d,R*.30);p.cubicTo(-R*1.20-d,-R*.10,-R*.92-d,-R*.42,-R*.86-d,-R*.72);p.cubicTo(-R*1.12-d,-R*1.95-d,-R*.52,-R*2.42-d,R*.06,-R*2.40-d);p.cubicTo(R*.66,-R*2.38-d,R*1.16+d,-R*1.85-d,R*.86+d,-R*.72);p.cubicTo(R*.92+d,-R*.42,R*1.20+d,-R*.10,R*.98+d,R*.30);p.cubicTo(R*.5,R*.78+d,-R*.5,R*.78+d,-R*.98-d,R*.30);p.close();return p
    m=manto();c.drawPath(manto(8),pt(BOR));p=skia.Paint(AntiAlias=True);p.setShader(skia.GradientShader.MakeRadial(skia.Point(-R*.34,-R*1.62),R*2.7,[col('#ffa062'),col('#f85c30'),col('#c92f22'),col('#7f1519')],[0,.34,.70,1]));c.drawPath(m,p)
    c.save();c.clipPath(m,skia.ClipOp.kIntersect,True)
    for a,b,q in((.42,-1.92,.17),(.66,-1.55,.12),(.30,-1.50,.09),(-.62,-1.30,.10),(.72,-1.18,.08),(-.18,-2.08,.10),(.02,-1.72,.06)):c.drawOval(skia.Rect.MakeXYWH((a-q)*R,(b-q*.8)*R,2*q*R,1.6*q*R),pt('#a8201b',.55))
    c.drawOval(skia.Rect.MakeXYWH(-R*.72,-R*2.20,R*.62,R*.42),pt('#ffffff',.42,blur=R*.07));c.drawOval(skia.Rect.MakeXYWH(-R*1.3,-R*.05,R*2.6,R*1.1),pt('#7f1519',.55,blur=R*.18));c.restore()
    pa=(t*.8%2.7)<.10
    for s in(-1,1):
        X=s*R*.47;Yy=-R*.52;e=R*.44;c.drawOval(skia.Rect.MakeXYWH(X-e*1.08,Yy-e*1.12,2.16*e,2.24*e),pt(BOR))
        if pa:c.drawOval(skia.Rect.MakeXYWH(X-e,Yy-e*1.04,2*e,2.08*e),pt('#e0482a'));continue
        o=skia.Path();o.addOval(skia.Rect.MakeXYWH(X-e,Yy-e*1.04,2*e,2.08*e));c.drawPath(o,pt('#fff6d8'));c.save();c.clipPath(o,skia.ClipOp.kIntersect,True);px,py=X+mira[0]*e*.36,Yy+mira[1]*e*.36+e*.04;c.drawCircle(px,py,e*.62,pt('#ffb52e'));c.drawCircle(px,py,e*.62,pt('#b8560f',w=e*.09));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(px-e*.46,py-e*.17,e*.92,e*.34),e*.17,e*.17),pt('#15080a'));c.drawCircle(px-e*.25,py-e*.28,e*.15,pt('#ffffff'))
        q=skia.Path();h={'malo':.42,'loco':.12,'triste':.1}[ex];q.moveTo(X-s*e*1.3,Yy-e*(1.04-h*2.3 if ex!='triste' else 1.2)-e*.1);q.lineTo(X+s*e*1.3,Yy-e*(1.04 if ex!='triste' else .7));q.lineTo(X+s*e*1.3,Yy-e*2);q.lineTo(X-s*e*1.3,Yy-e*2);q.close();c.drawPath(q,pt('#d63d27'));c.drawLine(X-s*e*1.3,Yy-e*(1.04-h*2.3 if ex!='triste' else 1.2)-e*.1,X+s*e*1.3,Yy-e*(1.04 if ex!='triste' else .7),pt(BOR,w=R*.06));c.restore()
    p=skia.Path();p.moveTo(-R*.36,R*.10);p.quadTo(0,R*(.42+.06*math.sin(t*7)),R*.36,R*.06);c.drawPath(p,pt(BOR,w=R*.075));c.restore()
_g=np.random.default_rng(3).random((400,6))
def olas(c,x,y,R,t,f=1.,ch=.42):
    """anillos de espuma alrededor del cuerpo"""
    for i in range(5):
        u=(t*.55+i/5)%1;rr=R*(1.05+u*2.0);a=.55*(1-u)*f
        p=skia.Path()
        for j in range(73):
            an=j/72*2*math.pi;w=1+.035*math.sin(an*9+t*3+i*2)+.02*math.sin(an*17-t*4);p.lineTo(x+math.cos(an)*rr*w,y+math.sin(an)*rr*w*ch) if j else p.moveTo(x+math.cos(an)*rr*w,y+math.sin(an)*rr*w*ch)
        c.drawPath(p,pt('#dff8ff',a,w=R*.05*(1-u*.6)));c.drawPath(p,pt('#8fe3f2',a*.5,w=R*.16,blur=8))
    for i in range(46):
        g=_g[i];an=g[0]*6.28+t*.25;rr=R*(.95+.35*g[1]+.05*math.sin(t*4+i));q=R*(.05+.10*g[2]);c.drawOval(skia.Rect.MakeXYWH(x+math.cos(an)*rr-q,y+math.sin(an)*rr*ch-q*.6,2*q,1.2*q),pt('#ffffff',.80*f))
def chapuzon(c,x,y,R,u,n=150,pot=1.,sem=0):
    """explosión de agua a u s del golpe"""
    if u<0 or u>1.7:return
    for i in range(n):
        g=_g[(i+sem)%400];an=-math.pi/2+(g[0]-.5)*2.5;v=R*(4.2+6.5*g[1])*pot;X=x+math.cos(an)*v*u+(g[2]-.5)*R;Y_=y+math.sin(an)*v*u+R*8.5*u*u;q=R*(.03+.12*g[3]**2)*(1-u/1.9)
        if q<=.6:continue
        dx,dy=math.cos(an)*v,math.sin(an)*v+17*R*u;l=math.hypot(dx,dy);st=min(R*.35,l*.028);c.drawLine(X,Y_,X-dx/l*st,Y_-dy/l*st,pt('#bfefff',.65*cl((1.7-u)/.5),w=q*1.5));c.drawCircle(X,Y_,q,pt('#ffffff',.95*cl((1.7-u)/.5)))
    for i in range(22):
        g=_g[(i+60+sem)%400];z=(i/21-.5)*2;h=R*(1.5+1.9*g[1])*(1-.45*abs(z))*pot
        for k in range(13):
            f=k/12;uu=u-f*.10
            if uu<0:continue
            gg=_g[(i*13+k+sem)%400];X=x+z*R*(1.25+1.2*f*min(1,uu*2))+(g[2]-.5)*R*.3+(gg[0]-.5)*R*.42*f;Yy=y-h*f*1.25*math.sin(min(1,uu/1.05)*math.pi)**.75 -(gg[1]-.5)*R*.45*f if uu<1.05 else y+99999;q=R*(.27-.17*f)*(.45+.95*gg[2])*(1-uu/1.5)
            if q>1:c.drawCircle(X,Yy,q,pt('#dff7ff' if k%2 else '#ffffff',.80*(1-uu*.55)))
# ---- textos sincronizados con la voz (inicio en la toma)
def fr(n,*L):
    o=S_[n];r=[]
    for i,(a,s) in enumerate(L):r.append((o['t']+a-o['a'],(o['t']+L[i+1][0]-o['a']) if i+1<len(L) else o['f']+.12,s))
    return r
SUB=fr('ini',(0,'¡Un *PULPO GIGANTE*'),(1.04,'sale del *PACÍFICO!*'))+fr('CL',(16.3,'Por la *ISLA DE PASCUA*'))+fr('GB',(18.8,'*¡SÍ!*'),(19.34,'Tiene las *PITCAIRN.*'))+fr('FR',(21.68,'Por la *POLINESIA*'))+fr('crecen',(10.7,'Sus brazos crecen'),(11.66,'*A LA VEZ*'))+fr('nemo',(6.55,'Sale del *PUNTO NEMO*'))+fr('regla',(12.45,'Costa del Pacífico'),(13.36,'que tocan…'),(13.98,'*¡PAÍS QUE SE LLEVAN!*'))+fr('queda',(28.3,'Queda *1 BRAZO.*'),(29.82,'¿Perú?'),(30.46,'¿Japón?'),(31.26,'¿México?'))+fr('US',(33.5,'Por *SAMOA AMERICANA*'))+fr('PE',(35.18,'*PERÚ* se salva'),(35.92,'por *150 KM.*'))+fr('atl',(38.0,'¿Y si sale'),(38.62,'del *ATLÁNTICO?*'))
def subs(c,t):
    for a,b,s in SUB:
        if a<=t<b:
            z=eb(cl((t-a)/.13),2.2);tam=92;pz=[];cla=False
            for q in s.split('*'):
                if q:pz.append((q,cla))
                cla=not cla
            w=sum(ancho(q,'M9',tam) for q,_ in pz)
            if w>960:tam*=960/w;w=960
            c.save();c.translate(540,1560);c.scale(.75+.25*z,.75+.25*z);x=-w/2
            for q,k in pz:texto(c,q,x,0,'M9',tam,AM if k else BL,1,'l',borde='#061018',bw=tam*.24);x+=ancho(q,'M9',tam)
            c.restore()
def hud(c,t):
    n=sum(t>=k for k in TK);a=ss((t-2.2)/.2)*(1-ss((t-DUR+.9)/.3))
    if a<=0:return
    for i in range(8):
        x=540+(i-3.5)*118;u=t-TK[i];y=215-(1-eb(cl((t-2.12-i*.03)/.2)))*200;R=skia.Rect.MakeXYWH(x-51,y-36,102,72);z=1+.45*math.exp(-u*7)*(u>=0)
        c.save();c.translate(x,y);c.scale(z,z);c.translate(-x,-y);c.drawRRect(skia.RRect.MakeRectXY(R,14,14),pt('#04121f',.72*a));
        if u>=0:
            c.save();c.clipRRect(skia.RRect.MakeRectXY(R,14,14),skia.ClipOp.kIntersect,True);im=bandera(A[i][0]);c.drawImageRect(im,skia.Rect.MakeXYWH(x-54,y-40.5,108,81),LIN,skia.Paint(AntiAlias=True));c.restore()
        else:texto(c,'?',x,y+22,'A',60,AM,a,sombra=False)
        c.drawRRect(skia.RRect.MakeRectXY(R,14,14),pt('#ffffff' if u<0 else AM,a,w=5));c.restore()
def _c(j,w,u0=.03,mx=.0,my=0.,til=26,rot=0):
    q=A[j];lo=lerp(q[1],NEMO[0],.13)+mx;la=inv(lerp(Y(q[2]),Y(NEMO[1]),.13))+(300 if u0<.1 else 330 if j!=7 else 400)*w/1080*math.cos(math.radians(q[2]))+my;return [TK[j]+u0,lo,la,w,til,rot]
CAM=[[0.,-123.4,-37,44,32,0],[.75,-123.4,-35,50,32,3],[1.45,-122,-33,60,28,-3],_c(0,46,til=28,rot=4),_c(0,40,1.25,til=30,rot=6),_c(1,44,til=28,rot=-1),_c(1,38,2.3,til=30,rot=-3),_c(2,46,til=28,rot=-4),_c(2,40,1.6,til=30,rot=-6),
[S_['crecen']['t']+.55,-136,-31,92,20,-2],_c(3,52,til=24,rot=-6),_c(3,45,.9,til=26,rot=-7),[S_['nemo']['t']+.35,-126,-31,62,26,0],[S_['nemo']['t']+1.0,-126,-29,58,28,1],_c(4,50,til=26,rot=3),_c(4,44,.9,til=28,rot=4),[S_['regla']['t']+.75,-138,-29,96,20,-2],[S_['regla']['t']+2.0,-141,-31,88,22,-4],_c(5,54,til=22,rot=-7),_c(5,48,.95,til=24,rot=-8),_c(6,50,til=26,rot=-4),_c(6,45,.7,til=28,rot=-4),
[K('queda')-.3,-132,-16,126,17,2],[TK[7]-.55,-138,-16,112,19,-2],_c(7,46,til=28,rot=-5),_c(7,38,2.4,til=31,rot=-7),[T0('PE')+.5,-97,-22,70,24,6],[T0('PE')+2.4,-95,-22,62,26,7],[T0('atl')+.35,-124,-33,78,26,0],[DUR-.45,-123.4,-37,52,31,0],[DUR,-123.4,-37,44,32,0]]
class Vd:
    nom='pulpo';dur=DUR;N=round(DUR*FPS);M=None
    def cuadro(s,i,a,S):
        if s.M is None:s.M=Mapa(W,H)
        c=S.getCanvas();t=i/FPS;c.resetMatrix();k=camara(CAM,t);sh=sum(math.exp(-(t-q)*9)*(t>=q) for q in[0,*TK])+.45*sum(math.exp(-(t-q[0])*11)*(t>=q[0]) for q in AZ);k=[k[0]+k[2]*(.005*math.sin(t*1.1)+.012*sh*math.sin(t*71)),inv(Y(k[1])+k[2]*(.004*math.cos(t*.9)+.012*sh*math.cos(t*83))),k[2]*(1-.05*sh),k[3],k[4]]
        v=Vi(k);c.save();s.M.fondo(c,v);borde_mapa(c,v)
        # agua viva: brillos que corren
        p=pt('#bff3ff',.10,w=3)
        for j in range(70):
            g=_g[j+200];x=(g[0]*W*1.3+t*40*(g[2]+.4))%(W*1.2)-60;y=(g[1]*(H+200)+math.sin(t+j)*14);l=20+60*g[3];c.drawLine(x,y,x+l*(.6+.4*math.sin(t*2+j)),y,p)
        if 42<v.w<130:nubes(c,v,t,.10)
        x0,y0=v.xy(*NEMO);w_=k[2];R=216*(54/w_)**.62
        tr_=t;t=t-DUR if t>DUR-.35 else t;hun=1-ss((t-DUR+1.15)/.55) if t>1 else 1.;na=eb(cl((t+.30)/.55),1.4) if t<2 else 1.;su=na*hun
        # anillo de alcance en km reales
        km=radio(t)
        if t>RT[0] and t<T0('atl'):
            aa=ss((t-RT[0])/.4);r2=km;C=circ(*NEMO,r2,240);C[:,0]=np.unwrap(np.radians(C[:,0]))*57.29578;C[:,0]-=360*round((C[:,0].mean()+123)/360);q=v.xyn(C);p=skia.Path();ok=False
            for a_,b_ in zip(C,q):
                if a_[1]<-76 or b_[1]>2300:ok=False;continue
                (p.lineTo if ok else p.moveTo)(float(b_[0]),float(b_[1]));ok=True
            c.drawPath(p,pt('#041018',.5*aa,w=11));pp=pt(AM,aa,w=6);pp.setPathEffect(skia.DashPathEffect.Make([26,18],-t*60));c.drawPath(p,pp)
        # bolas en su isla antes de que las cojan
        for j,q in enumerate(A):
            u=t-TK[j]
            if (-1.6<u<0 and j>=3) or (j<3 and .25<t<TK[j]):
                x,y=v.xy(q[1],q[2]);f=cl((u+1.6)/.2) if j>=3 else cl((t-.25-j*.12)/.22);tb=ss((t-1.) if j<3 else (u+1.2));x+=math.sin(t*46+j)*5*tb+((-1)**j)*26*math.sin(t*3+j)*tb;y-=abs(math.sin(t*9+j))*22*tb
                if j==7 and u<-.35:continue
                pinta_bola(c,q[0],x,y-34,lerp(44,84,cl((88-w_)/42))*eb(f),t,'guau',math.sin(t*30+j)*5*tb,sem=j,mira=(cl((x0-x)/300,-1,1),cl((y0-y)/300,-1,1)))
        olas(c,x0,y0+R*.25,R,t,cl(su))
        BR=[]
        if su>.02:
            for j in range(8):
                P,r,u=brazo(v,j,t,R)
                fb=ss((t-1.45)/.55)
                if fb<1:Pa=abanico(x0,y0,R,j,t,su);P=Pa+(P-Pa)*fb;r=R*.36*(1-np.linspace(0,1,64))**.75+R*.075
                if hun<1:P=P[0]+(P-P[0])*max(.02,hun)
                BR.append((j,P,r,u))
            BR.sort(key=lambda z:9e9 if z[0]==7 and z[3]>0 else z[1][-1][1])
            for j,P,r,u in BR:
                if u<0:
                    # punta que tantea
                    tentaculo(c,P,r,1 if j%2 else -1,t);continue
                rb=lerp(66,150,cl((88-w_)/42))*(1+.25*math.exp(-u*4))*max(.05,hun);C,M,Q,rq=agarre(P,r,u,rb,j,t);n=len(Q);sg=1 if j%2 else -1;y=Q[:,1]>C[1]+rb*.18
                c.drawOval(skia.Rect.MakeXYWH(C[0]-rb*.8+14,C[1]+rb*1.25,rb*1.6,rb*.5),pt('#021018',.35,blur=12))
                tr=np.where(~y)[0]
                for a_ in np.split(tr,np.where(np.diff(tr)>1)[0]+1):
                    if len(a_)>2:tentaculo(c,Q,rq,sg,t,a_,False)
                tentaculo(c,M,r,sg,t);ex='guau' if u<1.0 else('enfado' if j%3==1 else 'guau' if j%3==0 else 'normal');ro=math.sin(u*17)*math.exp(-u*2.6)*24+math.sin(t*3+j)*5
                pinta_bola(c,A[j][0],C[0],C[1],rb,t,'gafas' if j==7 and u>.9 else ex,ro,1+.18*math.exp(-u*9)*math.sin(u*40),1-.18*math.exp(-u*9)*math.sin(u*40),j,(cl((x0-C[0])/300,-1,1),cl((y0-C[1])/300,-1,1)))
                tr=np.where(y)[0]
                for a_ in np.split(tr,np.where(np.diff(tr)>1)[0]+1):
                    if len(a_)>2:tentaculo(c,Q,rq,sg,t,a_,False)
                for q in range(9): # gotas del tirón
                    g=_g[q+j*11];uu=u*1.4
                    if uu<.8:c.drawCircle(C[0]+(g[0]-.5)*rb*5*uu*1.6,C[1]+rb*.6+(-g[1]*rb*5*uu+rb*8*uu*uu),rb*.10*(1-uu),pt('#ffffff',.9))
            f=[z for z in range(8) if -1.2<t-TK[z]<1.4];tg=v.xy(A[f[0]][1],A[f[0]][2]) if f else (x0+math.sin(t*1.3)*400,y0-300);dx,dy=tg[0]-x0,tg[1]-y0;l=math.hypot(dx,dy)+1
            c.save();c.clipRect(skia.Rect.MakeLTRB(-50,-900,W+50,float(y0+R*.62)),skia.ClipOp.kIntersect,True);cabeza(c,x0,y0+R*2.6*(1-su)+math.sin(t*2.2)*R*.05,R,t,(dx/l,dy/l),'loco' if T0('atl')<t or t<.9 else 'triste' if T0('PE')<t<T0('PE')+2.4 else 'malo',1);c.restore()
            for j in range(20):
                g=_g[j+330];xx=x0+(j/19-.5)*R*2.3;q=R*(.13+.08*g[0]);c.drawOval(skia.Rect.MakeXYWH(xx-q,y0+R*(.48+.05*math.sin(t*3+j))-q*.6+R*.10*math.cos((j/19-.5)*3),2*q,1.25*q),pt('#f4fdff',.95*cl(su*2)))
        chapuzon(c,x0,y0+R*.3,R,t+.16,150,1.);chapuzon(c,x0,y0+R*.3,R,tr_-(DUR-.98),110,.55,90);t=tr_
        for g,l in AZ:
            if g<=t<g+1.2:chapuzon(c,x0+(-1 if l==0 else 1)*R*2.1,y0+R*.35,R*.62,t-g,70,.8,40*l)
        # rótulos por país
        for j,q in enumerate(A):
            u=t-TK[j];d={0:T0('GB'),1:T0('FR'),2:T0('crecen'),3:T0('nemo'),4:T0('regla'),5:TK[6]-.12,6:TK[6]+1.0,7:T0('PE')}[j]-TK[j]
            if 0<=u<d:
                o=1-ss((u-d+.12)/.12);c.save();z=eb(cl(u/.16),1.6);c.translate(540,475);c.scale(z,z);nm=q[4];tm=min(170,170*890/ancho(nm,'A',170));texto(c,nm,0,0,'A',tm,BL,o,borde='#071320',bw=tm*.17,extr=7);c.restore()
                if j not in(1,):eti(c,f'{q[5]} · {q[3]:,} km'.replace(',','.'),540,565,cl((u-.14)/.16),q[0],44,BL,o)
                else:
                    eti(c,f'{q[5]} · {q[3]:,} km'.replace(',','.'),540,565,cl((u-1.35)/.2),q[0],44,BL,o)
        a_=S_['nemo']
        if a_['t']<t<TK[4]-.25:eti(c,'a 2.688 km de la tierra más cercana',540,430,cl((t-a_['t']-.35)/.2),None,46)
        for a_ in(S_['crecen'],S_['regla']):
            if a_['t']+.12<t<a_['f']+.05:texto(c,f'{int(km):,} km'.replace(',','.'),540,450,'A',150*eb(cl((t-a_['t']-.12)/.2)),AM,1,borde='#071320',bw=25)
        if T0('queda')+1.15<t<TK[7]-.12: # sospechosos
            for j,(iso,s_,x_) in enumerate((('pe',29.835,240),('jp',30.475,540),('mx',31.275,840))):
                o=S_['queda'];tt=o['t']+s_-o['a'];u=t-tt
                if u>0:pinta_bola(c,iso,x_,640+math.sin(t*6+j)*10,112*eb(cl(u/.2)),t,'guau',math.sin(t*14+j)*4,sem=j,mira=(0,1))
            q=TK[7]-t
            if q<1.25:n=int(q/.395)+1;tit(c,str(min(3,n)),540,500,260,RO,cl((1-(q/.395)%1)/.4))
        if T0('PE')+.2<t<T0('atl'):
            P0,P1=(-79.2,-17.9),(-75.16,-15.39);u=t-T0('PE');x,y=v.xy(-75.5,-10.5);relleno(c,v,pri('PE'),'#ff5050',.45*cl(u/.3),glow=.8,bw=4);pinta_bola(c,'pe',x+18,y-50,98*eb(cl(u/.2)),t,'feliz' if u>1 else 'guau',sem=2)
            g=gc(NEMO,(-75.16,-15.39),90);k0=int(89*5574/5728);q=v.xyn(g[[k0,89]]);f=cl((u-.7)/.3);linea(c,v.xyn(g[:k0+1]),1,AM,6,.6,.65,guion=2.5);linea(c,np.array([q[0],q[0]+(q[1]-q[0])*max(.05,f)]),1,RO,16,1.2)
            if f>0:eti(c,'¡150 km!',q[0][0]-90,q[0][1]+90,f,None,62,AM,punta=(float(q[0][0]),float(q[0][1])))
        if S_['GB']['t']+.35<t<TK[1]+1.3:
            u=t-S_['GB']['t']-.35;x,y=v.xy(-124.78,-24.67);z=eb(cl(u/.2));c.save();c.translate(cl(x+230,330,820),y-440);c.scale(z,z);R_=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-205,-78,410,140),40,40);p=skia.Path();p.addRRect(R_);p.moveTo(-130,50);p.lineTo(-165,130);p.lineTo(-70,55);c.drawPath(p,pt('#0a0f16',w=12));c.drawPath(p,pt('#ffffff'));texto(c,'¡Si yo soy',0,-14,'M9',50,'#0a0f16',1,sombra=False);texto(c,'europeo!',0,42,'M9',50,RO,1,sombra=False);c.restore()
        c.restore();vineta(c,W,H,.36);degrada(c,W,H,1230,1920,a=.42);degrada(c,W,H,0,330,a=.35,arriba=True);hud(c,t);subs(c,t)
        if t<2.12:
            z=1 if t<.05 else 1;tit(c,'¿QUÉ 8 PAÍSES|*AGARRA?',540,330,170,BL,1)
        if t<.12 or t>DUR-.2:destello(c,W,H,0 if t>1 else t+.02,.16,'#eafcff',.30*(1 if t<1 else ss((t-DUR+.2)/.2)))
        S.flushAndSubmit() if hasattr(S,'flushAndSubmit') else None;return a
    render=Vid.render;foto=Vid.foto
V=Vd()
