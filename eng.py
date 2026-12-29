import json,math,sys,os,subprocess,numpy as np,cv2,shutil
D='d/'
os.makedirs(os.path.expanduser('~/.fonts'),exist_ok=True);shutil.copy(D+'lilita.ttf',os.path.expanduser('~/.fonts/'));subprocess.run(['fc-cache','-f'],capture_output=True)
import cairocffi as ca
cv2.setNumThreads(int(os.environ.get('HILOS','2')))
W,H,FPS=1080,1920,60;CY=830;TH=math.radians(17);CT,ST=math.cos(TH),math.sin(TH);DI=2900.
TL=json.load(open(D+'tl.json'));T=TL['T'];L=TL['L'];LI={l['id']:l for l in L};CAM=json.load(open(D+'plan.json'))['cam'];NF=len(CAM);I=json.load(open(D+'info.json'));ARGP=[np.array(p) for p in json.load(open(D+'arg.json'))]
bx,by,bk=json.load(open(D+'bg.json'));BG=[cv2.imread(D+'bg2.jpg')]
for _ in range(2): BG.append(cv2.resize(BG[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
AG=cv2.imread(D+'agua.png',0).astype(np.float32)/255;NUB=cv2.imread(D+'nub.png',0).astype(np.float32)/255
rs=np.random.default_rng(4)
def ruido(n,s):
    a=rs.standard_normal((n,n)).astype(np.float32);a=cv2.GaussianBlur(np.tile(a,(3,3)),(0,0),s)[n:2*n,n:2*n];return a/a.std()
N1,N2=ruido(256,2.2),ruido(256,3.1)
SP={}
for k in I:
    q=cv2.imread(f'{D}{k}.png',-1).astype(np.float32);q[...,:3]*=q[...,3:]/255;v=[q]
    while max(v[-1].shape[:2])>70: v.append(cv2.resize(v[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
    a=q[...,3].sum()/255;SP[k]=(v,(q[...,:3].sum((0,1))/a*.42).tolist())
NOM=dict(FRA='FRANCIA',ESP='ESPAÑA',DEU='ALEMANIA',PRT='PORTUGAL',CHE='SUIZA',AUT='AUSTRIA',BEL='BÉLGICA',MNE='MONTENEGRO',MKD='MACEDONIA DEL N.',LUX='LUXEMBURGO',SVK='ESLOVAQUIA',EST='ESTONIA',NLD='PAÍSES BAJOS',IRL='IRLANDA',LTU='LITUANIA',BIH='BOSNIA Y HERZ.',SVN='ESLOVENIA',LVA='LETONIA',MDA='MOLDAVIA',ALB='ALBANIA',AND='ANDORRA',MLT='MALTA',LIE='LIECHTENSTEIN',SMR='SAN MARINO',MCO='MÓNACO',VAT='VATICANO')
A=lambda i:LI[i]['a'];B=lambda i:LI[i]['b']
# aterrizajes
AT=dict(FRA=1.12,ESP=A('e1')+1.0,PRT=A('p1')+.5,CHE=A('s1')+.42,AUT=15.62,BEL=15.86,MNE=16.02,MKD=16.16,LUX=16.28,SVK=16.62,EST=16.78,NLD=17.0,IRL=17.28,LTU=17.5,BIH=17.74,SVN=17.9,LVA=18.08,MDA=18.26,ALB=18.46)
MIC='MLT AND LIE SMR MCO VAT'.split()
for i,k in enumerate(MIC): AT[k]=A('m1')-.35+.13*i
DU=dict(FRA=1.12,ESP=1.25,PRT=1.5,CHE=1.2,AUT=1.0,NLD=.95,IRL=.9);ORD=sorted(AT,key=AT.get);FIN=T-.62
cl=lambda x,a=0.,b=1.:min(b,max(a,x));ss=lambda x:(lambda x:x*x*(3-2*x))(cl(x));eo=lambda x:1-(1-cl(x))**3;ei=lambda x:cl(x)**2
def mue(x,f=2.4,k=6): return 0. if x<=0 else math.exp(-k*x)*math.sin(2*math.pi*f*x)
AR0=I['ARG0'] if 'ARG0' in I else None;S_AR=2783119.9
def n_dentro(t): return sum(1 for k in AT if t>=AT[k]) if t<FIN+.1 else 25
def pct(t): return sum(I[k]['area']*ss((t-AT[k])/.25) for k in AT)/S_AR
def cen(k): i=I[k];return i['c'][0]+i['dx'],i['c'][1]+i['dy']
class Cam:
    def __init__(s,f,t):
        s.x,s.y,s.s=CAM[min(f,NF-1)];q=0
        for k,a in(('FRA',20),('ESP',18),('PRT',7),('DEU',0)):
            if k in AT and 0<=t-AT[k]<.6: q+=a*math.exp(-9*(t-AT[k]))
        if 0<=t-TB2<.5: q+=9*math.exp(-9*(t-TB2))
        s.x+=q*math.sin(t*71)/s.s*.6;s.y+=q*math.cos(t*83)/s.s*.8
        s.t=t
    def M(s,z=0):
        h=z*s.s;k=s.s;w0=(DI-h*CT+s.y*k*ST)/DI
        return np.array([[k,0,-s.x*k],[0,k*CT,-s.y*k*CT-h*ST],[0,-k*ST/DI,w0]])
    def P(s,z=0):
        return np.array([[1,0,540],[0,1,CY],[0,0,1.]])@s.M(z)
    def pr(s,x,y,z=0):
        v=s.P(z)@np.array([x,y,1.]);return v[0]/v[2],v[1]/v[2],1/v[2]
TB1,TB2=A('a3')-.12,A('d2')+.95 # choques de Alemania
TV=A('a4')+1.15 # sale volando
DEC=I['DEU']['c'];DMAR=(985,135)
def alem(t):
    # x,y,z,rot,esc
    if t<A('d1')-.25 or t>FIN+.53: return None
    a=A('d1')-.25;R=0
    if t<TB1: # baja a escalones, muy recto
        u=(t-a)/(TB1-a);n=5;e=(math.floor(u*n)+ss((u*n%1)*1.8))/n;x,y,z=300-330*ss(u),300+110*ss(u),950*(1-e)**1.25
    elif t<TB1+.75: u=(t-TB1)/.75;x,y,z=-30+430*eo(u),410-110*eo(u),210*math.sin(math.pi*min(1,u*1.0))*.9+110*u;R=14*math.sin(u*9)*(1-u)
    elif t<TB2: u=ss((t-TB1-.75)/(TB2-TB1-.75));x,y,z=400-400*u,300+280*u,110*(1-u**4);R=-90*ss((t-TB1-.75)/(TB2-TB1-1.0))
    elif t<TB2+.7: u=(t-TB2)/.7;x,y,z=430*eo(u),580-330*eo(u),190*math.sin(math.pi*u)*.8+120*u;R=-90+90*eo(u)
    elif t<TV: x,y,z=430,250,120+14*math.sin(t*5);R=3*math.sin(t*4)
    elif t<TV+.62: u=(t-TV)/.62;x,y,z=430+(DMAR[0]-430)*u,250+(DMAR[1]-250)*u,120*(1-u)+420*math.sin(math.pi*u);R=360*u
    else: q=t-TV-.62;x,y,z=*DMAR,-0+10*math.sin(q*2.3)-0+30*math.exp(-5*q)*abs(math.sin(q*9));R=4*math.sin(q*1.7)+0
    if t>FIN: q=t-FIN;z+=16000*q*q
    return x,y,max(z,0),R
def est(k,t):
    """desplazamiento respecto al sitio final: x,y,z(km),rot,sx,sy ; None si no está"""
    i=I[k];ta=AT[k];d=DU.get(k,.72);j=ORD.index(k)
    if k=='FRA' and t>FIN: # vuelve a su sitio del primer fotograma
        u=ss((t-FIN)/(T-1/60-FIN));return -20*u,40*u,640*u,-7*u,1,1
    if t>FIN+.0+.012*(j%9): q=t-FIN-.012*(j%9);z=16000*q*q+300*q;return (0,0,z,(-1)**j*160*q,1,1) if z<4400 else None
    if t<ta-d: return None
    q=t-ta;sq=0;x=y=z=r=0.
    if q>=0:
        a=dict(FRA=.10,ESP=.07,PRT=.05).get(k,.10);sq=a*mue(q,2.6,6.5);z=0
    u=cl((t-ta+d)/d)
    if k=='FRA':
        if q<0: x,y,z,r=-20,40,640*(1-u*u),-7*(1-u)+6*math.sin(u*7)*u*(1-u)*2
        else:
            v=ss((t-AT['ESP'])/.38);x,y=-20*(1-v),40*(1-v);r=0
    elif k=='ESP': # embiste a saltos desde el Atlántico
        if q<0: e=u**1.25;x,y=2050*(1-e)-20*u,560*(1-e)+40;z=150*abs(math.sin(math.pi*3*u))*(1-u*.55)*(1 if u<1 else 0);r=-13*math.cos(math.pi*3*u)*(1-u)
        else: v=ss(q/.38);x,y=-20*(1-v),40*(1-v)
    elif k=='PRT': # camina de pie, balanceándose
        if q<0: x,z,r=-1500*(1-u),70*abs(math.sin(math.pi*4*u)),11*math.sin(math.pi*4*u)*(1-u**6)
    elif k=='CHE': # baja como en paracaídas
        if q<0: z,r,x=900*(1-u),16*math.sin(u*9)*(1-u),150*math.sin(u*9)*(1-u)
    elif k=='AUT':
        if q<0: z,r,x=800*(1-u*u),-540*(1-u),260*math.sin(u*6)*(1-u)
    elif k in('NLD','DNK'): # patina
        if q<0: x,y,z=1500*(1-eo(u)),260*math.sin(u*6)*(1-u),6;r=-22*math.sin(u*6)*(1-u)
    elif k in('IRL','SVN','MKD'): # botes
        if q<0: x=700*(1-u);z=420*abs(math.cos(math.pi*2.5*u))*(1-u)**.6;r=20*math.sin(u*14)*(1-u)
    elif k in('EST','LVA','LTU'):
        if q<0: z,y,r=1000*(1-u*u),-300*(1-u),40*(1-u)
    elif k in MIC:
        if q<0: z=260*(1-u*u)
    else:
        if q<0: z,r,x=900*(1-u*u),(-1)**j*300*(1-u),(-1)**j*200*(1-u)
    # los vecinos botan cuando alguien cae cerca
    if q>.35:
        c=cen(k)
        for m in AT:
            w=t-AT[m]
            if m!=k and m not in MIC and 0<w<.45:
                e=cen(m);ds=math.hypot(c[0]-e[0],c[1]-e[1]);lim=I[m]['r']*3+350
                if ds<lim: z+=(16+I[m]['r']*.12)*(1-ds/lim)*math.sin(math.pi*w/.45)
        z+=max(0,2.2*math.sin(t*2.6+j*1.7))
    return x,y,z,r,1+sq*.7,1-sq
def cab(t): # cabeza de Argentina: km, altura, giro, aplaste
    P0,P1,P2=(-300,-330),(-340,1090),(95,1775)
    J=[(AT['ESP']-.34,P0,P1,.66,330),(AT['EST']-.12,P1,P2,.6,260),(FIN-.35,P2,P0,.75,500)]
    p=P0;z=0;r=0;sq=0
    for a,u,v,d,h in J:
        q=(t-a)/d
        if q>=1: p=v;sq+=.16*mue(t-a-d,2.6,7)
        elif q>0: e=q;p=(u[0]+(v[0]-u[0])*e,u[1]+(v[1]-u[1])*e);z=h*4*q*(1-q);r=360*ss(q)*(1 if v[1]>u[1] else -1)
    sq+=.2*mue(t-1.12,2.8,6)
    return p[0],p[1],z,r,sq
def habla(q,t):
    for l in L:
        if l['q']==q and l['a']<=t<l['b']: j=int((t-l['a'])*60);return l['env'][min(j,len(l['env'])-1)]
    return None
FA=lambda k:.80 if I[k]['r']>150 else .92
def quien(t):
    for l in L:
        if l['a']-.05<=t<l['b']+.1: return l['q']
    return None
def animo(k,t):
    e=lambda a,b:a<=t<b
    if k=='ARG':
        if t<1.12: return 'miedo'
        if e(1.12,1.4): return 'dolor'
        if e(A('a1'),B('a2')): return 'chulo'
        if e(AT['ESP']-.5,AT['ESP']+.9): return 'miedo'
        if e(A('d1'),TB1): return 'duda'
        if e(TB1,B('a3')): return 'serio'
        if e(A('a4'),B('a4')+.3): return 'chulo'
        if e(AT['SVK']-.3,AT['EST']+.8): return 'miedo'
        if e(A('a7')+2.1,B('a7')): return 'duda'
        if e(FIN-.35,T+1): return 'miedo'
        return 'feliz'
    if k=='FRA': return 'chulo' if t<.95 else 'miedo' if t<1.35 else 'triste' if t<2.7 else 'neutral' if t<AT['ESP']-.15 else 'enfado' if t<B('f2')+.4 else 'neutral' if t<FIN else 'chulo'
    if k=='DEU': return 'serio' if t<TB1 else 'enfado' if t<TV else 'miedo' if t<TV+.7 else 'triste'
    if k=='NLD': return 'frio' if t<20 else 'neutral'
    q=t-AT[k]
    if t>FIN: return 'miedo'
    if q<0: return 'decidido' if k in('ESP','PRT') else 'feliz' if k in('AUT','IRL','CHE','VAT') else 'miedo'
    return 'feliz' if q<1.6 or (ORD.index(k)%3==0) or A('a6')<=t<B('a6') else 'neutral'
def el(c,x,y,rx,ry,r=0):
    c.save();c.translate(x,y);c.rotate(r);c.scale(max(rx,.01),max(ry,.01));c.new_sub_path();c.arc(0,0,1,0,2*math.pi);c.restore()
def cara(c,x,y,R,mo,env,look,t,sem,rot=0):
    """cara dibujada: R = radio de referencia"""
    c.save();c.translate(x,y);c.rotate(rot);lw=max(1.2,R*.075);c.set_line_width(lw);c.set_line_join(ca.LINE_JOIN_ROUND);c.set_line_cap(ca.LINE_CAP_ROUND)
    K=(.06,.05,.08);bl=(t*10/T+sem*.37)%1;ab=1.
    if bl<.035: ab=max(.08,abs(bl-.0175)/.0175)
    ey=dict(miedo=1.18,dolor=.16,chulo=.62,serio=.7,enfado=.72,triste=.85,frio=.8,duda=.95).get(mo,1.);ey*=ab;er=R*.34;ex=R*.4
    if mo=='frio': c.translate(R*.05*math.sin(t*75),0)
    for s in(-1,1):
        rr=er*(1.12 if mo=='duda' and s>0 else 1)
        if mo=='dolor':
            c.move_to(s*ex-er*.7,-R*.2-er*.5);c.line_to(s*ex+er*.6*s*-1,-R*.2);c.line_to(s*ex-er*.7,-R*.2+er*.5) if s<0 else c.line_to(s*ex+er*.7,-R*.2+er*.5)
            if s>0: c.new_path();c.move_to(s*ex+er*.7,-R*.2-er*.5);c.line_to(s*ex-er*.6,-R*.2);c.line_to(s*ex+er*.7,-R*.2+er*.5)
            c.set_source_rgb(1,1,1);c.set_line_width(lw*2.6);c.stroke_preserve();c.set_source_rgb(*K);c.set_line_width(lw*1.4);c.stroke();c.set_line_width(lw);continue
        el(c,s*ex,-R*.2,rr,rr*1.15*ey);c.set_source_rgb(1,1,1);c.fill_preserve();c.set_source_rgb(*K);c.stroke()
        if ey>.3:
            pr_=rr*(.36 if mo=='miedo' else .5);c.save();el(c,s*ex,-R*.2,rr*.94,rr*1.09*ey);c.clip();px,py=s*ex+look[0]*rr*.42,-R*.2+look[1]*rr*.45*min(1,ey);el(c,px,py,pr_,pr_);c.set_source_rgb(*K);c.fill();el(c,px-pr_*.35,py-pr_*.4,pr_*.33,pr_*.33);c.set_source_rgb(1,1,1);c.fill();c.restore()
        # cejas
        b=dict(chulo=(-.05,.02),serio=(.14,-.06),enfado=(.26,-.1),decidido=(.2,-.06),triste=(-.24,.02),miedo=(-.18,.14),duda=(.12 if s<0 else -.1,.0 if s<0 else .16),frio=(-.15,.04)).get(mo)
        if b and R>13:
            yb=-R*(.2+.34*1.15*max(ey,.5)+.1+b[1]);c.move_to(s*(ex-er*.85),yb+b[0]*R);c.line_to(s*(ex+er*.85),yb-b[0]*R*.55);c.set_source_rgb(*K);c.set_line_width(lw*1.7);c.stroke();c.set_line_width(lw)
    my=R*.42
    if env is not None and env>.13:
        w,h=R*(.26+.10*env),R*(.07+.29*min(env,1));el(c,0,my,w,h);c.set_source_rgb(.36,.05,.07);c.fill_preserve();c.set_source_rgb(*K);c.stroke()
        if h>R*.16: c.save();el(c,0,my,w*.93,h*.93);c.clip();el(c,0,my+h*.72,w*.6,h*.5);c.set_source_rgb(.93,.38,.40);c.fill();c.rectangle(-w,my-h,2*w,h*.42);c.set_source_rgb(1,1,1);c.fill();c.restore()
    elif mo=='miedo': el(c,0,my,R*.15,R*.19);c.set_source_rgb(.36,.05,.07);c.fill_preserve();c.set_source_rgb(*K);c.stroke()
    else:
        q=R*.26
        if mo in('feliz','decidido'): c.move_to(-q,my-R*.05);c.curve_to(-q*.6,my+R*.22,q*.6,my+R*.22,q,my-R*.05)
        elif mo=='chulo': c.move_to(-q*.9,my+R*.03);c.curve_to(0,my+R*.14,q*.6,my+R*.08,q*1.05,my-R*.1)
        elif mo in('triste','dolor','enfado'): c.move_to(-q,my+R*.12);c.curve_to(-q*.5,my-R*.07,q*.5,my-R*.07,q,my+R*.12)
        elif mo=='frio':
            c.move_to(-q,my)
            for i in range(1,9): c.line_to(-q+2*q*i/8,my+R*.05*(-1)**i)
        else: c.move_to(-q*.8,my+R*.02);c.line_to(q*.8,my+R*.02)
        c.set_source_rgb(1,1,1);c.set_line_width(lw*3.2);c.stroke_preserve();c.set_source_rgb(*K);c.set_line_width(lw*1.5);c.stroke()
    c.restore()
def imgsurf(f):
    q=cv2.imread(f);q=cv2.resize(q,(300,300),interpolation=cv2.INTER_AREA);q=np.dstack([q,np.full(q.shape[:2],255,np.uint8)]).copy();return ca.ImageSurface.create_for_data(memoryview(q.tobytes()) if 0 else bytearray(q.tobytes()),ca.FORMAT_ARGB32,300,300,1200)
FL={k:imgsurf(f'{D}f{k}.png') for k in['ARG']+MIC}
def bola(c,k,x,y,R,rot,sq,mo,env,look,t,sem,manos=1):
    c.save();c.translate(x,y+R*sq*.6);c.scale(1+sq*.6,1-sq)
    if manos:
        for s in(-1,1): el(c,s*R*1.12,R*.28+R*.1*math.sin(t*5+s+sem)-(R*.35 if mo=='miedo' else 0),R*.24,R*.24);c.set_source_rgb(1,1,1);c.fill_preserve();c.set_source_rgb(.06,.05,.08);c.set_line_width(max(1.2,R*.07));c.stroke()
    c.save();c.rotate(math.radians(rot));el(c,0,0,R,R);c.save();c.clip();c.scale(R/150,R/150);c.set_source_surface(FL[k],-150,-150);c.get_source().set_filter(ca.FILTER_GOOD);c.paint();c.restore();c.restore()
    g=ca.RadialGradient(-R*.35,-R*.45,R*.1,0,0,R*1.02);g.add_color_stop_rgba(0,1,1,1,.38);g.add_color_stop_rgba(.45,1,1,1,0);g.add_color_stop_rgba(1,0,0,.1,.42);el(c,0,0,R,R);c.set_source(g);c.fill_preserve();c.set_source_rgb(.06,.05,.08);c.set_line_width(max(1.4,R*.075));c.stroke()
    cara(c,0,R*.06,R*.86,mo,env,look,t,sem,math.radians(rot));c.restore()
def txt(c,s,x,y,z,col=(1,1,1),bor=(.05,.05,.1),g=.17,al='c',maxw=None,rot=0):
    c.save();c.select_font_face('Lilita One');c.set_font_size(z);e=c.text_extents(s)
    if maxw and e[4]>maxw: z*=maxw/e[4];c.set_font_size(z);e=c.text_extents(s)
    c.translate(x,y);c.rotate(rot);c.move_to(-e[4]/2 if al=='c' else 0 if al=='i' else -e[4],0);c.text_path(s)
    if bor is not None: c.set_source_rgb(*bor);c.set_line_join(ca.LINE_JOIN_ROUND);c.set_line_width(z*g*1.25);c.stroke_preserve()
    c.set_source_rgba(*col) if len(col)==4 else c.set_source_rgb(*col);c.fill();c.restore();return e[4]
def rr(c,x,y,w,h,r):
    c.new_sub_path();c.arc(x+w-r,y+r,r,-math.pi/2,0);c.arc(x+w-r,y+h-r,r,0,math.pi/2);c.arc(x+r,y+h-r,r,math.pi/2,math.pi);c.arc(x+r,y+r,r,math.pi,1.5*math.pi);c.close_path()
def fondo(cam,t):
    q=0 if cam.s>.42 else 1 if cam.s>.3 else 1
    if cam.s<.2: q=2
    f=2**q;G=np.array([[bk*f,0,bx+.5*bk*(f-1)*0],[0,bk*f,by],[0,0,1.]]);im=cv2.warpPerspective(BG[q],cam.P()@G,(W,H),flags=cv2.INTER_CUBIC if cam.s>.75 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    # agua viva y nubes, a 1/4
    S=np.diag([.25,.25,1.]);G4=np.array([[bk*4,0,bx],[0,bk*4,by],[0,0,1.]]);ag=cv2.warpPerspective(AG,S@cam.P()@G4,(W//4,H//4),borderMode=cv2.BORDER_REPLICATE)
    ks=4.2 if cam.s<1 else 1.6
    def nz(N,vx,vy):
        yy,xx=np.mgrid[0:H//4,0:W//4].astype(np.float32);Mi=np.linalg.inv(S@cam.P());w=Mi[2,0]*xx+Mi[2,1]*yy+Mi[2,2];X=(Mi[0,0]*xx+Mi[0,1]*yy+Mi[0,2])/w;Y=(Mi[1,0]*xx+Mi[1,1]*yy+Mi[1,2])/w
        return X,Y,cv2.remap(N,((X/ks+vx*t)%255.).astype(np.float32),((Y/ks+vy*t)%255.).astype(np.float32),cv2.INTER_LINEAR)
    X,Y,a=nz(N1,255/T,255/T);_,_,b=nz(N2,-255/T,255/T);br=np.clip(a*b-.8,0,1.6)*ag*7+(a+b)*ag*2.6
    cn=cv2.remap(NUB,((X*.11+430+t*5)).astype(np.float32),((Y*.11+420+t*1.2)).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    d=np.hypot(np.maximum(np.abs(X-90)-1000,0),np.maximum(np.abs(Y+150)-1950,0));fu=np.clip(d/900,0,1)
    sur=np.clip((Y-2080)/520,0,1);n=np.clip((cn-.34)*1.9,0,1)*fu*.62;n=np.maximum(n,sur**.8*np.clip(.72+cn*.5,0,1))
    n=cv2.GaussianBlur(n.astype(np.float32),(0,0),1.6)
    br=cv2.resize(br.astype(np.float32),(W,H),interpolation=cv2.INTER_LINEAR)[...,None];n=cv2.resize(n,(W,H),interpolation=cv2.INTER_CUBIC)[...,None].clip(0,1)
    tn=cv2.resize((.9+.1*np.clip(cn*1.3,0,1)).astype(np.float32),(W,H))[...,None]
    o=im.astype(np.float32)+br*np.array([1.,1.,.9],np.float32);return o*(1-n)+np.array([255,250,244],np.float32)*tn*n
def capa(im,k,cam,x,y,z,rot,sx,sy,al=1.,rojo=0.,grosor=1.):
    i=I[k];v,osc=SP[k];c=i['c'];ro=math.radians(rot);R=np.array([[math.cos(ro)*sx,-math.sin(ro)*sy,0],[math.sin(ro)*sx,math.cos(ro)*sy,0],[0,0,1.]])
    base=np.array([[1,0,c[0]+i['dx']*(k!='DEU')+x],[0,1,c[1]+i['dy']*(k!='DEU')+y],[0,0,1.]])@R@np.array([[1,0,-c[0]],[0,1,-c[1]],[0,0,1.]])
    kk=i['K'];e=cam.pr(base[0,2],base[1,2],z)[2]*cam.s*kk;q=0
    while q+1<len(v) and e*2**(q+1)<=1.02: q+=1
    f=v[0].shape[1]/v[q].shape[1],v[0].shape[0]/v[q].shape[0];G=np.array([[kk*f[0],0,i['x0']+kk*f[0]/2],[0,kk*f[1],i['y0']+kk*f[1]/2],[0,0,1.]])
    def box(M,m):
        h,w=v[q].shape[:2];p=M@np.array([[0,w,w,0],[0,0,h,h],[1,1,1,1.]]);p=p[:2]/p[2];x0,y0=np.floor(p.min(1)).astype(int)-m;x1,y1=np.ceil(p.max(1)).astype(int)+m;return max(x0,0),max(y0,0),min(x1,W),min(y1,H)
    gr=max(2,int(round(11*(cam.s/.5)**.8*grosor))) if k not in MIC else 3
    # sombra
    off=(z*.30+5/cam.s,z*.22+gr*.9/cam.s);Ms=cam.P(0)@np.array([[1,0,off[0]],[0,1,off[1]],[0,0,1.]])@base@G;sg=max(2.,min(26.,z*cam.s*.045+3));a0,b0,a1,b1=box(Ms,int(3*sg));so=(.52/(1+z/420))*al
    if a1-a0>3 and b1-b0>3 and so>.02:
        s4=2 if sg<6 else 4;Tm=np.array([[1/s4,0,-a0/s4],[0,1/s4,-b0/s4],[0,0,1.]]);m=cv2.warpPerspective(v[q][...,3],Tm@Ms,((a1-a0)//s4+1,(b1-b0)//s4+1),flags=cv2.INTER_LINEAR);m=cv2.GaussianBlur(m,(0,0),sg/s4);m=cv2.resize(m,(a1-a0,b1-b0))[...,None]/255*so
        im[b0:b1,a0:a1]*=1-m
    M=cam.P(z)@base@G;a0,b0,a1,b1=box(M,gr+3)
    if a1-a0<3 or b1-b0<3: return
    o=cv2.warpPerspective(v[q],np.array([[1,0,-a0],[0,1,-b0],[0,0,1.]])@M,(a1-a0,b1-b0),flags=cv2.INTER_LINEAR)
    al_=o[...,3];top=np.zeros_like(o);top[:-gr or None]=o[gr:];ext=cv2.dilate(top[...,3],np.ones((gr+1,1),np.uint8),anchor=(0,gr))[...,None]/255*al
    r=im[b0:b1,a0:a1];yy=np.array(osc,np.float32);r*=1-ext;r+=yy*ext
    a=top[...,3:]/255*al;co=top[...,:3]*al
    if rojo>0: co=co*(1-rojo*.6)+a*np.array([40,30,235],np.float32)*rojo*.6
    r*=1-a;r+=co
def polvo(c,x,y,R,q,sem):
    rg=np.random.default_rng(sem)
    for i in range(16):
        an=i/16*2*math.pi+rg.uniform(-.15,.15);d=R*(.75+.75*eo(q))*rg.uniform(.9,1.15);r=R*.13*rg.uniform(.6,1.2)*(1-q)**.6*(.6+q)
        el(c,x+d*math.cos(an),y+d*.72*math.sin(an),r,r);c.set_source_rgba(1,.98,.93,.75*(1-q));c.fill()
MIOF=dict(MLT=(-165,95),AND=(-215,-55),LIE=(-150,-190),SMR=(150,85),MCO=(195,-60),VAT=(90,-185))
def subt(c,t):
    for l in L:
        if l['a']-.02<=t<l['b']+.10:
            ws=l['w'];g=[];f=[]
            for w in ws:
                f.append(w)
                if sum(len(x[0])+1 for x in f)>=17 or w[0][-1] in '?!.:,': g.append(f);f=[]
            if f: g.append(f)
            if len(g)>1 and len(g[-1])==1 and len(g[-1][0][0])<6 and g[-2][-1][0][-1] not in '?!.:': g[-2]+=g.pop()
            act=[x for x in g if t>=x[0][1]-.03] or [g[0]];x=act[-1];z=88;c.select_font_face('Lilita One');c.set_font_size(z);sp=22;an=[c.text_extents(w[0])[4] for w in x];tot=sum(an)+sp*(len(x)-1);esc=min(1,960/tot);p=min(1,(t-x[0][1]+.03)/.09);e=esc*(.86+.14*eo(p)+.05*math.sin(math.pi*p))
            c.save();c.translate(540,1492);c.scale(e,e);X=-tot/2
            for j,(w,a_) in enumerate(zip(x,an)):
                on=t>=w[1]-.02 and (j+1==len(x) or t<x[j+1][1]-.02);txt(c,w[0],X,30,z,(1,.86,.16) if on else (1,1,1),al='i',g=.2);X+=a_+sp
            c.restore();return
def panel(c,t):
    u=ss((t-3.55)/.3)*(1-ss((t-(T-.32))/.25));v=1-u
    if v>.01:
        c.push_group();e=1+.0*math.sin(t*4);txt(c,'¿CUÁNTOS PAÍSES DE EUROPA',540,178,80*e,maxw=1000);txt(c,'CABEN EN',262,280,84,maxw=360);txt(c,'ARGENTINA?',742,284,108,(.52,.84,1),maxw=530);c.pop_group_to_source();c.paint_with_alpha(v)
    if u>.01:
        n=n_dentro(t);ul=max([AT[k] for k in AT if AT[k]<=t] or [-9]);p=math.exp(-8*(t-ul)) if t<FIN else 0;c.push_group();c.save();c.translate(0,-30*(1-u))
        rr(c,60,102,960,190,34);c.set_source_rgba(.04,.09,.22,.93);c.fill_preserve();c.set_source_rgb(1,1,1);c.set_line_width(6);c.stroke()
        txt(c,str(n),190,238,150*(1+.22*p),(1,.86,.16));txt(c,'PAÍSES DENTRO' if n!=1 else 'PAÍS DENTRO',330,176,62,al='i',bor=None);txt(c,'ENTEROS, SIN PISARSE',332,222,38,(.62,.86,1),al='i',bor=None)
        q=pct(t) if t<FIN else pct(FIN);rr(c,330,240,540,30,15);c.set_source_rgb(.16,.24,.42);c.fill();rr(c,330,240,max(30,540*q),30,15);c.set_source_rgb(.35,.85,.42);c.fill();txt(c,f'{round(100*q)}%',888,270,44,al='i',bor=None)
        c.restore();c.pop_group_to_source();c.paint_with_alpha(u)
def cuadro(f):
    t=f/FPS;cam=Cam(f,t);im=fondo(cam,t);Q=quien(t)
    # borde de Argentina
    def cairo_(im):
        b=np.dstack([np.clip(im,0,255).astype(np.uint8),np.full((H,W),255,np.uint8)]).copy();s=ca.ImageSurface.create_for_data(b,ca.FORMAT_ARGB32,W,H,W*4);return b,ca.Context(s),s
    b,c,s=cairo_(im);c.set_line_join(ca.LINE_JOIN_ROUND);P=cam.P()
    for p in ARGP:
        v=P@np.vstack([p.T,np.ones(len(p))]);v=v[:2]/v[2];c.move_to(*v[:,0])
        for u in v[:,1:].T: c.line_to(*u)
        c.close_path()
    c.set_source_rgba(.02,.08,.25,.55);c.set_line_width(9 if cam.s<1 else 14);c.stroke_preserve();c.set_source_rgb(1,1,1);c.set_line_width(4.2 if cam.s<1 else 8);c.stroke()
    # ondas de Alemania flotando
    dA=alem(t)
    if dA and TV+.6<t<FIN:
        q=t-TV-.62;x,y,_=cam.pr(dA[0],dA[1]+40)
        for i in range(3):
            u=((q*.5+i/3)%1);el(c,x,y,(300+240*u)*cam.s,(400+240*u)*cam.s*CT);c.set_source_rgba(1,1,1,.45*(1-u)*min(1,q*3));c.set_line_width(5*cam.s/.33);c.stroke()
    s.flush();im=b[...,:3].astype(np.float32)
    E={k:est(k,t) for k in AT};vis=[(k,e) for k,e in E.items() if e];vis.sort(key=lambda q:(q[1][2]>25,q[1][2] if q[1][2]>25 else 0,cen(q[0])[1]))
    pos={};hx,hy,hz,hr,hs=cab(t);px,py,pw=cam.pr(hx,hy,hz);HR=max(56,min(100,150*cam.s))*pw
    for k,e in vis:
        if k!='VAT': capa(im,k,cam,*e)
        cc=cen(k);x,y,w=cam.pr(cc[0]+e[0],cc[1]+e[1],e[2]);pos[k]=(x,y-(8 if k not in MIC else 2),w)
    if dA:
        ro=0
        for a in(TB1,TB2):
            if 0<=t-a<.55: ro=max(ro,abs(math.cos((t-a)*17))*(1-(t-a)/.55))
        capa(im,'DEU',cam,dA[0]-DEC[0],dA[1]-DEC[1],dA[2],dA[3],1,1,1,ro);x,y,w=cam.pr(dA[0],dA[1],dA[2]);pos['DEU']=(x,y-8,w)
    b,c,s=cairo_(im)
    pos['ARG']=(px,py-HR*.15,pw);foco=pos.get(Q) or pos['ARG']
    # sombra de la cabeza
    sx,sy,_=cam.pr(hx+hz*.3,hy+hz*.2);el(c,sx+HR*.12,sy+HR*.75,HR*.95,HR*.34);c.set_source_rgba(0,.02,.1,.36/(1+hz/300));c.fill()
    # polvo
    for k in AT:
        q=(t-AT[k])/.5
        if 0<=q<1 and k not in MIC and t<FIN: cc=cen(k);x,y,_=cam.pr(*cc);polvo(c,x,y,min(I[k]['r']*2.0,430)*cam.s*1.05,q,ORD.index(k))
    q=(t-TV-.62)/.6
    if 0<=q<1:
        x,y,_=cam.pr(*DMAR)
        for i in range(18):
            an=-math.pi*(.08+.84*i/17);d=300*cam.s/.4*eo(q)*(.7+.3*((i*7)%5)/4);r=15*(1-q);el(c,x+d*math.cos(an),y+d*math.sin(an)+260*q*q,r,r);c.set_source_rgba(.85,.96,1,.9);c.fill()
    # caras
    def mira(k):
        x,y=pos[k][:2]
        tg=foco if Q!=k else (pos['ARG'] if k!='ARG' else None)
        if k=='ARG' and t<1.12 and 'FRA' in pos: tg=pos['FRA']
        if k=='ARG' and tg is None:
            tg=pos.get({'a1':'FRA','a3':'DEU','a4':'DEU'}.get(next((l['id'] for l in L if l['a']<=t<l['b']),''),''))
            if tg is None: return (.15*math.sin(t*1.3),.05)
        if tg is None: return 0,0
        dx,dy=tg[0]-x,tg[1]-y;d=math.hypot(dx,dy);k_=min(1,d/60);return (dx/d*k_,dy/d*k_) if d>1 else (0,0)
    wide=ss((cam.s-.9)/.6)
    for k,e in vis+([('DEU',dA)] if dA else []):
        if k in MIC: continue
        x,y,w=pos[k];rr_=I[k]['r']*cam.s*w*FA(k)
        if k=='LUX': rr_=max(rr_,9*w)
        rot=(dA[3] if k=='DEU' else e[3]);rot=(rot+180)%360-180
        if k=='DEU' and abs(rot)>40 and TB1+.75<t<TB2+.7: rot*=.0
        env=habla(k,t)
        if env is not None: rr_*=1.1
        if rr_>5: cara(c,x,y,rr_,animo(k,t),env,mira(k),t,sum(map(ord,k)),math.radians(rot*.8))
    # chiquitos: chincheta con cabeza sobre su silueta real
    for j,k in enumerate(MIC):
        if E[k] is None or t>FIN+.35: continue
        x,y,w=pos[k];u=ss((cam.s-.42)/1.0);of=MIOF[k];R=7+47*u;q=t-AT[k];gx,gy=x+of[0]*u,y+of[1]*u-9*(1-u);boing=.18*mue(q,2.6,6)
        if u>.02:
            c.move_to(x,y+2);c.line_to(gx,gy);c.set_source_rgba(.05,.05,.1,1);c.set_line_width(9*u+1);c.stroke_preserve();c.set_source_rgb(1,1,1);c.set_line_width(4.5*u+.5);c.stroke();rp=(16 if k!='VAT' else 12)
            if k=='VAT': el(c,x,y+2,2.6,2.6);c.set_source_rgb(1,1,1);c.fill()
            if k in('VAT','MCO','SMR'): el(c,x,y+2,rp*(1+.18*math.sin(t*7+j)),rp*(1+.18*math.sin(t*7+j)));c.set_source_rgb(1,.86,.16);c.set_line_width(3.5*u);c.stroke()
        env=habla('VAT',t);hb=env if env is not None else None;gy-=(8*abs(math.sin(t*9+j)) if env else 0)*u
        bola(c,k,gx,gy,R,0,boing,'feliz' if t<FIN else 'miedo',hb,(0,0) if env else (0,.1),t,j,manos=0) if u>.25 else (el(c,gx,gy,R,R),c.save(),c.clip(),c.translate(gx-R,gy-R),c.scale(R/150,R/150),c.set_source_surface(FL[k],0,0),c.paint(),c.restore(),el(c,gx,gy,R,R),c.set_source_rgb(1,1,1),c.set_line_width(1.8),c.stroke())
    bola(c,'ARG',px,py-HR*.15,HR,hr,hs,animo('ARG',t),habla('ARG',t),mira('ARG'),t,3)
    # nombres
    for k in AT:
        q=t-AT[k];d=2.0 if k in('FRA','ESP','PRT') else B('m1')+.25-AT[k] if k in MIC else 1.4
        if 0<=q<d and t<FIN and k in ('FRA','ESP','PRT','CHE','NLD',*MIC):
            if k=='ESP' and q<.42: continue
            a=ss((q-(.42 if k=='ESP' else 0))/.1)*(1-ss((q-d+.15)/.15));x,y,w=pos[k];z=46 if k in('FRA','ESP') else 38 if k in('PRT','CHE','NLD') else 30
            if k in MIC: x+=MIOF[k][0];y+=MIOF[k][1]+86;z=30
            else: y+=I[k]['r']*cam.s*w*FA(k)*.95+z*.95
            c.select_font_face('Lilita One');c.set_font_size(z);tw=c.text_extents(NOM[k])[4];x=cl(x,tw/2+24,W-tw/2-24);c.push_group();rr(c,x-tw/2-14,y-z*.86,tw+28,z*1.16,z*.35);c.set_source_rgba(1,1,1,.96);c.fill_preserve();c.set_source_rgb(.05,.08,.2);c.set_line_width(3);c.stroke();txt(c,NOM[k],x,y,z,(.05,.08,.2),None);c.pop_group_to_source();c.paint_with_alpha(a)
    # lista de los que van entrando
    for k in AT:
        q=t-AT[k]
        if k in ('FRA','ESP','PRT','CHE','NLD',*MIC) or not 0<=q<1.35: continue
        up=sum(ss((t-AT[m])/.12) for m in AT if AT[m]>AT[k] and m not in ('NLD',*MIC));a=ss(q/.08)*(1-ss((q-1.2)/.15))*(1-ss((up-2.4)/.6));y=1368-50*up+50*(1-ss(q/.12));z=36
        if a<=.01: continue
        c.set_font_size(z);c.select_font_face('Lilita One');tw=c.text_extents(NOM[k])[4];x=1042-tw/2+60*(1-eo(q*7));c.push_group();rr(c,x-tw/2-16,y-z*.9,tw+32,z*1.24,14);c.set_source_rgba(1,1,1,.96);c.fill_preserve();c.set_source_rgb(.05,.08,.2);c.set_line_width(3);c.stroke();txt(c,NOM[k],x,y,z,(.05,.08,.2),None);c.pop_group_to_source();c.paint_with_alpha(a)
    # NO CABE
    for a in(TB1,TB2):
        q=(t-a)/.8
        if 0<=q<1:
            x,y,_=pos['DEU'];e=.7+.3*eo(q*5)+.1*math.exp(-6*q)*math.sin(q*25);c.push_group();txt(c,'¡NO CABE!',745,1262,104*e,(1,.25,.2),(1,1,1),g=.16,rot=-.06);c.pop_group_to_source();c.paint_with_alpha(1-ss((q-.8)/.2))
    a=A('a6')
    if a+.75<=t<B('a6')+.05:
        q=t-a-.75;e=.6+.4*eo(q*5);c.push_group();txt(c,'¡25 PAÍSES!',805,1120,96*e+1,(1,.86,.16),maxw=460);c.pop_group_to_source();c.paint_with_alpha(1-ss((t-B('a6')+.12)/.15))
    a=A('a7')
    if a+.45<=t<FIN:
        q=1-ss((t-FIN+.25)/.2);w7=LI['a7']['w'];c.push_group();e=eo((t-a-.45)*5);txt(c,'200 MILLONES',805,1090,74*e+1,(1,.86,.16));txt(c,'DE PERSONAS ADENTRO',805,1138,38*e+1,maxw=450)
        t2=w7[4][1]
        if t>t2: e=eo((t-t2)*5);txt(c,'46 MILLONES',805,1236,74*e+1,(.52,.84,1));txt(c,'EN ARGENTINA',805,1284,38*e+1)
        c.pop_group_to_source();c.paint_with_alpha(q)
    panel(c,t);subt(c,t);s.flush();return b[...,:3].copy()
if __name__=='__main__':
    m=sys.argv[1]
    if m=='foto':
        for x in sys.argv[2:]: cv2.imwrite(f'fotos/{float(x):06.2f}.jpg',cuadro(int(round(float(x)*60))),[1,92])
    if m=='trozo':
        a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','60','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','slow','-crf','15','-maxrate','24M','-bufsize','48M','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-x264-params','keyint=60:open-gop=0',o],stdin=subprocess.PIPE)
        for f in range(a,b): p.stdin.write(cuadro(f).tobytes())
        p.stdin.close();sys.exit(p.wait())
