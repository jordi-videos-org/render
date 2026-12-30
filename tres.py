# escenas 3D: decorado de Blender + bolas con volumen, casco, caras y sucesos
import mapa,random
from mapa import *
import dib
from dib import esfera,pega,llama,gota,piel,confeti
T_=mapa.T;NV=108;TV=1.8
SET=dict(luna='luna',pluton='pluton',mercurio='mercurio',titan='titan',marte='marte',jupiter='jupiter',venus='venus',nubes='nubes')
def camd(p,o,l):p,o=np.array(p,float),np.array(o,float);f=o-p;f/=np.linalg.norm(f);r=np.cross(f,(0,0,1));r/=np.linalg.norm(r);return p,r,np.cross(r,f),f,l/36*W
C0=((0,-12,2.15),(0,0,1.35),35.);CAM=dict(A=camd(*C0),B=camd((4.6,-10.4,1.35),(-.35,0,1.55),32.),C=camd((-6.2,-10.5,4.6),(.6,0,.9),34.))
def pr(P,c):p,r,u,f,k=c;d=np.array(P,float)-p;z=max(.3,d@f);return W/2+k*(d@r)/z,H/2-k*(d@u)/z,k/z
def vcam(u):e=1-(1-u)**2.6;a=[-7,-19,7.5,-1];return camd([a[i]+(C0[0][i]-a[i])*e for i in range(3)],[a[3]*(1-e),2*(1-e),1.35+1.1*(1-e)],30+5*e)
@functools.lru_cache(4)
def placa(n,v,k):
    a=cv2.imread(f'pl/{n}_{v}_{k}.jpg');return a if a is not None else np.full((1440,2560,3),90,np.uint8)
@functools.lru_cache(3)
def frente(n,v):
    a=cv2.imread(f'pl/{n}_{v}_fg.png',-1);return None if a is None or a.shape[2]<4 or a[...,3].max()==0 else cv2.GaussianBlur(a,(0,0),5)
@functools.lru_cache(40)
def luz(n,v):
    a=cv2.resize(placa(n,v,'A'),(160,90),interpolation=cv2.INTER_AREA).astype(np.float32)/255;m=a[50:].reshape(-1,3).mean(0)[::-1]*.7+a[:40].reshape(-1,3).mean(0)[::-1]*.3;m=m/max(m.max(),.05);return tuple(.66+.34*m),float(np.clip((a[45:].mean()*1.7)**.4,.66,1.05))
NOB=[('luna','c'),('marte','c'),('nubes','d'),('nubes','c')]
# ---------------- plan de cada escena
for s in T_['S']:
    if s['k']=='mapa':continue
    s['n']=n=s['set'];L=s['L'];v='d';s['V']=[(s['t0']-1,'d')];s['fxs']=[];s['P']=[];s['R']={c:(x*(1.08 if abs(x)>1 else 1),z,r*(.82 if z>.8 else 1)) for c,x,z,r in s['cast']}
    for l in L:
        k,*a=l['fx'].split(':');l['k3']=k;l['a3']=a[0] if a else ''
        q={'noche':'n','cueva':'c','cupula':'c','camina':'s','ciudad':'c','cae3':'c'}.get(k)
        if q:s['V'].append((l['t']+(.12 if k!='cueva' else .9),q))
        if k:s['fxs'].append((l['t'],l['d'],k,l['a3'],l.get('po') or 0))
    # planos: (t, cám, zoom0, zoom1, quién)
    j=0
    for i,l in enumerate(L):
        t0=l['t']-.12 if i else s['t0']+TV;t1=L[i+1]['t']-.12 if i+1<len(L) else s['t1'];c=l['c'];d=t1-t0
        if c!='N' and c in s['R'] and l['k3'] not in('vuela','salto'):
            s['P'].append((t0,'A' if j%2 else 'AB'[j%3==0 and i>0],1.75,1.95,c))
            if d>3.3:s['P'].append((t0+d*.58,'A',1.22,1.30,None))
        elif l['k3'] in('salto','vuela'):s['P'].append((t0,'A',1.02,1.06,None));(s['P'].append((t0+3.4,'C',1.35,1.45,None)) if d>5 else 0)
        else:
            ks=['C','A','B'] if j%2 else ['A','B','C'];n_=max(1,round(d/2.9))
            for q in range(n_):
                w=ks[q%3];s['P'].append((t0+d*q/n_,w,*((1.18,1.30) if w=='A' else (1.30,1.42) if w=='B' else (1.34,1.22)),None))
        j+=1
def var(s,t):return [v for a,v in s['V'] if a<=t][-1]
def fx(s,k,t,cola=0,a=None):return next(((t-x[0],x[1],x[3],x[4]) for x in s['fxs'] if x[2]==k and x[0]<=t<x[0]+x[1]+cola and(a is None or x[3]==a)),None)
def des(s,k,t):return next((t-x[0] for x in s['fxs'] if x[2]==k and x[0]<=t),None)
FR=dict(US=(2.,.05,.03),RU=(.9,.03,.03),GB=(1.,.02,.02),CA=(1.6,.03,.04),FR=(1.1,.02,.05),ES=(2.6,.07,.04),ID=(1.2,.05,.02),BR=(2.6,.09,.07),IN=(1.9,.03,.08),MX=(1.8,.05,.05),CN=(1.4,.02,.02),VA=(2.4,.08,.05))
def pers(s,c,t):
    x,z,r=s['R'][c];L=s['L'];n=s['n'];v=var(s,t);i,l=linact(s,t);hab=l is not None and l['c']==c and t<l['t']+l['d']+.05;bo=boca(l,t) if hab else 0.;f,am,ro=FR[c];ph=sum(map(ord,c));u0=t-s['t0']
    h=0.;rot=ro*math.sin(t*f*2.1+ph);sq=1+.018*math.sin(t*f*2.6+ph);wd=1.;ti=None;yaw=0;em='neutral';te=-9;ant='neutral';lv=dict(luna=1.6,pluton=1.9,mercurio=1.3,marte=1.3,titan=1.6).get(n,1.) if v!='c' or n!='nubes' else 1.
    if hab:h+=abs(math.sin((t-l['t'])*f*2.4/lv**.5))*am*(.5+bo)*1.5*lv;sq*=1+.05*(bo-.35);rot+=ro*.6*math.sin((t-l['t'])*f*3.1)
    for o in L:
        if o['t']-.12>t:break
        if o['c']==c:ant,em,te=em,o['e'],o['t']-.12
        elif o['c']=='N' and o['k3'] in RE:q=RE[o['k3']];q='happy' if n=='nubes' and o['k3']=='temp' else q;q=q.get(c,q['*']) if isinstance(q,dict) else q;ant,em,te=em,q,o['t']+.35 if o['t']+.35<t else -9
    if em=='x':em='neutral'
    if not hab and t-te>3. and em in('panic','shock','angry'):ant,em,te=em,'worry',te+3.
    # saltos de baja gravedad
    j=fx(s,'salto',t,.6,c)
    if j:
        D=j[1]+.6 if n=='luna' else j[1]+.4;u=cl(j[0]/D);N=1 if n=='marte' else 2;w=(u*N)%1;h+=(2.6 if n=='luna' else 3.3)*4*w*(1-w);rot+=ss(u)*6.2832;sq*=1+.10*math.cos(w*6.28)
    if n=='luna' and v!='c' and not hab:h+=.10*max(0,math.sin(t*1.7+ph))
    if fx(s,'fuego',t,.6,c):x+=.55*math.sin(t*6.5);h+=.45*abs(math.sin(t*8));ti=(.42,(1,.25,.05));em='panic'
    fr=0.
    if em=='frozen' or(n=='pluton' and u0>4):fr=1;x+=.025*math.sin(t*63+ph);ti=(.36 if em=='frozen' else .22,(.45,.78,1))
    w=des(s,'camina',t)
    if w is not None:rot+=w*2.0/r*.55;h+=.10*abs(math.sin(w*7+ph));em='tired' if w>6 and not hab else em
    al_=des(s,'alas',t);vu=des(s,'vuela',t)
    if al_ is not None and al_>4.2:
        g=ss((al_-4.2)/1.2);h+=g*(.55+.25*math.sin(t*2.2+ph))
        if c=='BR' and vu is not None and vu<8:g=ss(vu/.6)*(1-ss((vu-6.4)/1.2));x+=g*3.4*math.sin(vu*1.9);z+=g*1.4*math.cos(vu*1.9);h+=g*(1.5+.7*math.sin(vu*3.1));rot+=-g*.42*math.cos(vu*1.9)
    to=des(s,'tormenta',t)
    if to is not None and v!='c':q=ss((to-1.2)/1.);x+=q*.10*math.sin(t*37+ph);rot+=q*.16+.05*q*math.sin(t*23)
    ca_=des(s,'cae3',t)
    if ca_ is not None and ca_>.1:
        a=ca_-.1;h=.9+.6*math.sin(a*1.9+ph)+ (2.6*math.exp(-a*3));x=x*(1.05+.12*math.sin(a*1.3+ph));rot+=a*(1.5 if c=='BR' else -.9 if c=='US' else .6)+.3*math.sin(a*5);em='panic' if c!='CN' or a<1.5 else 'dizzy'
    ap=des(s,'aplasta',t);pa=0
    if ap is not None:g=cl((ap+.0)/.16);pa=g*(1+.3*math.exp(-ap*6)*math.sin(ap*30));sq*=1-(.60 if c=='RU' else .30)*pa;wd*=1+(.34 if c=='RU' else .14)*pa
    if n=='venus' and ap is None and u0>TV:ti=(.22+.1*math.sin(t*8),(1,.25,.05))
    glob=0
    if n=='nubes' and v=='d':
        g=t-s['t0'];h=.35+.22*math.sin(t*1.6+ph)-4.5*(1-eo((g-.4)/1.9));rot+=.08*math.sin(t*1.3+ph);glob=1
    if n=='nubes' and v=='c' and c=='RU' and em=='love':h+=.55+.35*math.sin(t*3)
    if u0<TV+.0 and n!='nubes':h+=3.2*max(0,1-u0/1.15)**2 if c!='VA' else 0
    if te>-5 and 0<=t-te<.35:sq*=1+.09*math.sin((t-te)*18)*math.exp(-7*(t-te))
    o=l['c'] if l and not hab and l['c'] in s['R'] else next((L[k]['c'] for k in range(i-1,-1,-1) if L[k]['c'] not in(c,'N') and L[k]['c'] in s['R']),None) if hab else None
    mi=[.35*math.sin(t*.7+ph),.12*math.sin(t*.9+ph)]
    if o:mi=[cl((s['R'][o][0]-x)/2.4,-1,1)*(.6 if hab else .85),.05]
    if l and l['c']=='IN' and 'wall' in l.get('x',''):mi=[1,-.2]
    return dict(x=x,z=z,r=r,h=h,rot=rot,sq=sq,wd=wd,em=em,ant=ant,ke=ss((t-te)/.16) if te>-5 else 1,bo=bo,mi=mi,bl=parp(c,t),hab=hab,ti=ti,fr=fr,yaw=yaw,glob=glob,ala=(al_ is not None and al_>3.4 and mue(al_-3.4,2,6)) or 0)
RE={'pop':'worry','temp':dict(US='worry',GB='worry',CA='happy',RU='frozen',ES='shock',FR='shock',ID='worry',BR='frozen',MX='shock',IN='worry',VA='sweat'),'alas':'love','tormenta':'panic','cupula':'happy','patatas':dict(MX='shock',**{'*':'happy'}),'cae3':'panic','aplasta':dict(RU='flat',US='dizzy',VA='sweat'),'sube':'shock','ciudad':'love','cueva':'happy','camina':'think'}
RE['temp']['*']='worry'
def lienzo():S=ca.ImageSurface(ca.FORMAT_ARGB32,W,H);return S,ca.Context(S)
def vuelca(F,S,op=1.):
    S.flush();b=np.frombuffer(S.get_data(),np.uint8).reshape(H,W,4);ys=np.where(b[::4,:,3].max(1)>0)[0]
    if len(ys)==0:return
    a,c=max(0,ys[0]*4-4),min(H,ys[-1]*4+8);b=b[a:c].astype(np.float32)/255;F[a:c]*=1-b[...,3:]*op;F[a:c]+=b[...,:3]*op
def sombra(F,x,y,w,op):
    w=int(w);h=int(w*.26)
    if w<6 or h<3:return
    X,Y=int(x-w),int(y-h);a,b,c,d=max(0,X),max(0,Y),min(W,X+2*w),min(H,Y+2*h)
    if a>=c or b>=d:return
    yy,xx=np.mgrid[b-Y:d-Y,a-X:c-X].astype(np.float32);q=((xx-w)/w)**2+((yy-h)/h)**2;F[b:d,a:c]*=(1-op*np.clip(1-q,0,1)**1.1)[...,None]
def fbm(sd,w=1200,h=700):
    r=np.random.default_rng(sd);a=np.zeros((h,w),np.float32);k=1.
    for o in(3,6,12,24,48,96):g=r.random((max(2,o*h//w)+1,o+1)).astype(np.float32);g[:,-1]=g[:,0];a+=k*cv2.resize(g,(w,h),interpolation=cv2.INTER_CUBIC);k*=.55
    return (a-a.min())/(a.max()-a.min())
_N=[None]
def polvo_(F,t,k,borde):
    """muro de polvo que llega por la derecha: k opacidad, borde x 0..1"""
    if _N[0] is None:_N[0]=fbm(4)
    n=_N[0];a=np.roll(n,-int(t*520)%1200,1);b=np.roll(n[::-1],-int(t*860)%1200,1);m=cv2.resize(a*.6+b*.4,(480,270));x=np.linspace(0,1,480,dtype=np.float32)[None];q=np.clip((x-borde+(m-.5)*.35)/.10,0,1)*np.clip(.62+m*.6,0,1)*k;q=cv2.resize(q,(W,H))[...,None];c=np.array((.16,.34,.66),np.float32)*(.55+.75*cv2.resize(m,(W,H))[...,None]);F*=1-q;F+=c*q
def casco(cx,X,Y,rx,ry,t,ang=0):
    R=max(rx,ry)*1.17;cx.save();cx.translate(X,Y);cx.rotate(ang*.5);cx.scale(rx/max(rx,ry),ry/max(rx,ry));lw=max(2,R*.035)
    # collar
    cx.save();cx.translate(0,R*.86);cx.scale(1,.30);cx.arc(0,0,R*.62,0,7);cx.restore();cx.set_source_rgb(.93,.95,.98);cx.fill_preserve();cx.set_source_rgb(.10,.09,.16);cx.set_line_width(lw);cx.stroke()
    for k in(-1,0,1):cx.arc(k*R*.26,R*.96,R*.05,0,7);cx.set_source_rgb(*((.95,.25,.2) if k==0 else (.3,.7,1)));cx.fill()
    g=ca.RadialGradient(-R*.3,-R*.35,R*.2,0,0,R);g.add_color_stop_rgba(0,.85,.95,1,.03);g.add_color_stop_rgba(.8,.75,.90,1,.07);g.add_color_stop_rgba(1,.75,.90,1,.38);cx.arc(0,0,R,0,7);cx.set_source(g);cx.fill()
    cx.arc(0,0,R,0,7);cx.set_source_rgba(.92,.97,1,.85);cx.set_line_width(lw);cx.stroke()
    cx.set_line_cap(ca.LINE_CAP_ROUND);cx.set_source_rgba(1,1,1,.75);cx.set_line_width(R*.055);cx.arc(0,0,R*.90,-2.65,-2.0);cx.stroke();cx.arc(0,0,R*.90,-1.86,-1.76);cx.stroke()
    cx.move_to(R*.52,-R*.84);cx.line_to(R*.62,-R*1.18);cx.set_source_rgb(.75,.8,.88);cx.set_line_width(lw*1.3);cx.stroke();cx.arc(R*.62,-R*1.2,R*.055,0,7);cx.set_source_rgb(1,.25,.2) if math.sin(t*5)>0 else cx.set_source_rgb(.5,.1,.1);cx.fill();cx.restore()
def ala(cx,X,Y,R,sd,fl,ang):
    cx.save();cx.translate(X,Y);cx.rotate(ang);cx.scale(sd,1);cx.translate(R*.82,-R*.1);cx.rotate(-.35+.75*fl);n=5
    cx.move_to(0,R*.18);cx.curve_to(R*.5,-R*.75,R*1.3,-R*.85,R*1.9,-R*.55)
    for k in range(n):x0=1.9-k*.38;cx.curve_to(R*(x0+.05),-R*(.25-.05*k),R*(x0-.15),R*(-.02+.05*k),R*(x0-.38),-R*(.10-.06*k))
    cx.close_path();cx.set_source_rgb(1,.98,.92);cx.fill_preserve();cx.set_source_rgb(.10,.09,.16);cx.set_line_width(max(2,R*.045));cx.stroke()
    for k in range(1,4):cx.move_to(R*(.35*k),-R*.10);cx.line_to(R*(.35*k+.18),-R*.42)
    cx.set_line_width(max(1.5,R*.03));cx.stroke();cx.restore()
def termo(cx,t,q,d,a):
    """termómetro grande con número"""
    v=[float(x) for x in a.split(',') if x];k=mue(q,2,7);sal=1-ss((q-d-.35)/.3)
    if sal<=0 or k<=0:return
    p=ss((q-.3)/.8);val=20+(v[0]-20)*p
    if len(v)>1:val+=(v[1]-v[0])*ss((q-d*.58)/.7)
    X,Y=250,560;cx.save();cx.translate(X-420*(1-sal),Y);cx.scale(k*1.,k*1.);caliente=val>20
    dib.rr(cx,-46,-300,92,470,46);cx.set_source_rgb(.96,.97,1);cx.fill_preserve();cx.set_source_rgb(.09,.06,.16);cx.set_line_width(12);cx.stroke();cx.arc(0,190,84,0,7);cx.set_source_rgb(.96,.97,1);cx.fill_preserve();cx.set_source_rgb(.09,.06,.16);cx.stroke();col=(1,.25,.12) if caliente else(.25,.62,1)
    cx.arc(0,190,62,0,7);cx.set_source_rgb(*col);cx.fill();f=cl((val+260)/760);y=150-410*f;dib.rr(cx,-24,y,48,190-y,24);cx.fill();cx.rectangle(-46,-306,92,474);
    for i in range(8):cx.move_to(18,-240+i*50);cx.line_to(40,-240+i*50)
    cx.new_path();cx.restore();rotulo(cx,f'{"+" if val>0 else "−" if False else "-"}{abs(round(val))}°C',X+20-420*(1-sal),Y+345,120,'rojo' if caliente else 'azul' if 'azul' in COL else 'blanco',k,0,1)
COL=getattr(dib,'COL',getattr(dib,'GR',{}))
def fuegos(cx,X,Y,R,t):
    for col,e in(((.93,.16,.05),1.),((1,.50,.06),.74),((1,.88,.35),.46)):
        for k in range(9):
            b=-1+k/4;x=X+R*1.0*b;base=Y+R*(.95-.55*b*b);al=R*e*(2.75-1.35*abs(b)+.32*math.sin(t*11+k*2.1)+.18*math.sin(t*19+k));w=R*.30*e;d=R*.22*math.sin(t*8+k*1.3)
            cx.move_to(x-w,base-al*.12);cx.curve_to(x-w*1.25,base-al*.5,x+d*.2-w*.3,base-al*.62,x+d,base-al);cx.curve_to(x+d*.4+w*.5,base-al*.66,x+w*1.3,base-al*.48,x+w,base-al*.12);cx.curve_to(x+w*.8,base+w*.7,x-w*.8,base+w*.7,x-w,base-al*.12);cx.close_path()
        cx.set_source_rgba(*col,.96);cx.fill()
def papa(cx,x,y,r,a):
    cx.save();cx.translate(x,y);cx.rotate(a);cx.scale(1.3,1);cx.arc(0,0,r,0,7);cx.restore();cx.set_source_rgb(.80,.60,.33);cx.fill_preserve();cx.set_source_rgb(.25,.14,.06);cx.set_line_width(max(2,r*.1));cx.stroke()
    for k in range(4):cx.arc(x+r*.6*math.cos(k*1.9+a),y+r*.5*math.sin(k*1.9+a),r*.08,0,7);cx.set_source_rgb(.45,.28,.12);cx.fill()
def cuadro(t):
    s=[x for x in T_['S'] if x['t0']<=t+1e-6][-1];n=s['n'];v=var(s,t);u0=t-s['t0'];i,l=linact(s,t);vu=u0<TV
    if vu:
        kf=u0/TV*(NV-1);k=int(kf);cam=vcam(kf/(NV-1));a=cv2.imread(f'vu/{n}_d_v{k:03d}.jpg')
        if a is None:a=placa(n,'d','A');cam=CAM['A']
        F=cv2.resize(a,(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)/255;z=1.;ex,ey=W/2,H/2;kc='A'
    else:
        P=[p for p in s['P'] if p[0]<=t+1e-6] or [s['P'][0]];p=P[-1];nx=next((q[0] for q in s['P'] if q[0]>p[0]+1e-6),s['t1']);_,kc,z0,z1,quien=p;u=(t-p[0])/max(.4,nx-p[0]);cam=CAM[kc];z=z0+(z1-z0)*ss(u);ex,ey=W/2,H/2
        if len(P)==1:z=1+(z-1)*ss((t-p[0])/.7)
        if quien:
            q=s['R'][quien];a=pers(s,quien,t);X,Y,E=pr((q[0]*.7+a['x']*.3,q[1],q[2]*.95+min(a['h'],1.2)*.6),cam);z*=min(1.5,(1/q[2])**.75);ex,ey=X+(60 if q[0]<0 else -60)/z,Y-20/z
        else:X,Y,E=pr((0,.2,1.05+(.9 if fx(s,'vuela',t) or n=='nubes' and v=='d' else 0)),cam);ex,ey=X,Y-40/z
        if des(s,'camina',t) is not None:w=des(s,'camina',t);z=max(z,1.3);ex=W/2+(-260+min(520,w*58))/z*.9 if not quien else ex
        sh=0
        for a_,d_,k_,x_,_p in s['fxs']:
            if k_ in('aplasta','cae3') and 0<=t-a_<.7:sh+=20*(1-(t-a_)/.7)
            if k_=='tormenta' and 1<t-a_<d_+4 and v!='c':sh+=3
        ex+=(5*math.sin(t*.9)+sh*math.sin(t*83))/z;ey+=(4*math.sin(t*1.23)+sh*math.cos(t*71))/z;hw,hh=W/2/z,H/2/z;ex,ey=cl(ex,hw,W-hw),cl(ey,hh,H-hh)
        I=placa(n,v,kc);k=I.shape[1]/W;M=np.array([[k/z,0,(ex-hw)*k],[0,k/z,(ey-hh)*k]],np.float32);wa=lambda I:cv2.warpAffine(I,M,(W,H),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
        cf=des(s,'cae3',t)
        if cf is not None and v=='c':
            y=int((cf*900)%I.shape[0]);J=np.vstack([I,I[::-1]]);y=int((cf*1500)%(2*I.shape[0]));I=np.roll(J,-y,0)[:I.shape[0]]
        F=wa(I).astype(np.float32)/255;tv=[a for a,_ in s['V'] if a<=t][-1]
        if t-tv<.5 and len(s['V'])>1 and v!='d':pv=[b for a,b in s['V'] if a<tv][-1];f=ss((t-tv)/.5);F=F*f+wa(placa(n,pv,kc)).astype(np.float32)/255*(1-f)
        if z>1.4:F=cv2.GaussianBlur(F,(0,0),min(4.5,(z-1.3)*4.5))
    if n=='venus' or fx(s,'temp',t) and n=='mercurio' and v=='d':
        yy=np.arange(H,dtype=np.float32);d=(2.6*np.sin(yy*.045+t*7)+1.6*np.sin(yy*.11-t*9));mx=np.arange(W,dtype=np.float32)[None]+d[:,None];F=cv2.remap(F,mx.astype(np.float32),np.repeat(yy[:,None],W,1),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    amb,br=luz(n,v);A=lambda P:(lambda a:((a[0]-ex)*z+W/2,(a[1]-ey)*z+H/2,a[2]*z))(pr(P,cam));to=des(s,'tormenta',t);bor=None
    if n=='marte' and v!='c':
        l_=next((x for x in s['L'] if x['c']=='IN' and x['t']-.4<=t),None)
        if l_:q=t-l_['t']+.4;bor=1.12-.32*ss(q/2.6)
        if to is not None:bor=.8-1.25*ss((to-.3)/2.2)
        if bor is not None and bor>.0:polvo_(F,t,.96,bor)
    L=[(c,pers(s,c,t)) for c in s['R']];L.sort(key=lambda x:-x[1]['z']);cae=des(s,'cae3',t);suelo=not(cae is not None and cae>.1) and not(n=='nubes' and v=='d')
    for c,a in L:
        r=a['r'];rx,ry=r*a['wd'],r*a['sq'];X,Y,E=A((a['x'],a['z'],ry+a['h']))
        if not(-500<X<W+500 and -600<Y<H+600):continue
        if suelo:g=A((a['x'],a['z'],0));sombra(F,g[0],g[1]+2,rx*E*(1.15+.1*a['h']),.6*cl(1-a['h']/3.4,.12))
        R=r*E
        if a['ala'] or a['glob']:
            S,cx=lienzo()
            if a['ala']:
                for q in(-1,1):ala(cx,X,Y,R*a['ala'],q,math.sin(t*(13 if a['h']>1 else 9)+r*9),a['rot'])
            if a['glob']:
                bx,by=X+R*.35*math.sin(t*1.1+r*7),Y-R*2.35;cx.move_to(X,Y-R*.9);cx.curve_to(X,Y-R*1.4,bx,by+R*1.4,bx,by+R*.95);cx.set_source_rgb(.2,.15,.2);cx.set_line_width(max(2,R*.03));cx.stroke();co={'RU':(1,.35,.35),'US':(.35,.62,1),'VA':(1,.82,.25)}[c];cx.save();cx.translate(bx,by);cx.scale(.82,.98);cx.arc(0,0,R*.95,0,7);cx.restore();cx.set_source_rgb(*co);cx.fill_preserve();cx.set_source_rgb(.12,.08,.16);cx.set_line_width(max(3,R*.05));cx.stroke();cx.arc(bx-R*.28,by-R*.36,R*.16,0,7);cx.set_source_rgba(1,1,1,.7);cx.fill()
            vuelca(F,S)
        if fx(s,'fuego',t,.6,c):
            S,cx=lienzo()
            fuegos(cx,X,Y,R*1.12,t)
            vuelca(F,S)
        d=int(2*r*E);O,al=esfera(c.lower(),min(d,1000),a['rot'],a['yaw'],amb=amb,oscuro=br,tinte=a['ti']);wh=(max(6,int(2*rx*E)),max(6,int(2*ry*E)))
        if wh!=(O.shape[1],O.shape[0]):O,al=cv2.resize(O,wh,interpolation=cv2.INTER_LINEAR),cv2.resize(al,wh,interpolation=cv2.INTER_LINEAR)
        pega(F,O,al,X,Y);S,cx=lienzo();gi=(a['rot']+math.pi)%(2*math.pi)-math.pi;gira=des(s,'camina',t) is not None or cae is not None or fx(s,'salto',t,.6,c);an=gi if gira else gi*.75
        cara(cx,X,Y,R,a['em'] if a['em'] in EM else 'neutral',a['mi'],a['bo'],a['bl'],t,(rx/r,ry/r),an,a['ant'] if a['ant'] in EM else 'neutral',a['ke'],piel(c.lower()))
        if a['fr']:
            for k in range(7):b=-2.5+k*.33;x0,y0=X+rx*E*.93*math.sin(b*.9+1.35),Y-ry*E*(.10+.80*math.cos(b*.9+1.35));cx.move_to(x0-.07*R,y0);cx.line_to(x0+.07*R,y0);cx.line_to(x0,y0+(.20+.10*(k%3))*R);cx.close_path()
            cx.set_source_rgba(.80,.94,1,.9);cx.fill_preserve();cx.set_source_rgba(.25,.45,.70,.8);cx.set_line_width(R*.02);cx.stroke()
        if a['em']=='sweat' or n=='venus' and a['em']=='panic':
            for k in range(3):q=(t*.8+k/3)%1;gota(cx,X+(-1 if k%2 else 1)*R*(.62+.15*q),Y-R*(.60-.95*q*q),R*.085,1-q*.8)
        if a['em']=='dizzy':
            for k in range(4):
                b=t*4+k*1.571;x0,y0,q=X+R*.8*math.cos(b),Y-ry*E*1.08+R*.16*math.sin(b),R*.12
                for j in range(10):(cx.move_to if j==0 else cx.line_to)(x0+(q if j%2==0 else q*.45)*math.sin(j*.628+t*3),y0-(q if j%2==0 else q*.45)*math.cos(j*.628+t*3))
                cx.close_path();cx.set_source_rgb(1,.86,.25);cx.fill_preserve();cx.set_source_rgb(.35,.2,.02);cx.set_line_width(R*.02);cx.stroke()
        if (n,v) not in NOB:casco(cx,X,Y,rx*E,ry*E,t,gi if gira else a['rot'])
        vuelca(F,S)
    if not vu and suelo:
        I=frente(n,v)
        if I is not None and z<1.6 and kc=='A':
            e=ss((u0-TV)/.4)*(1-cl((z-1.3)/.3));k=I.shape[1]/W;zz=z*1.05;x0,y0=(W/2+(ex-W/2)*1.3-W/2/zz)*k,(H/2+(ey-H/2)*1.2-H/2/zz)*k;M=np.array([[k/zz,0,x0],[0,k/zz,y0]],np.float32);J=cv2.warpAffine(I,M,(W,H),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP).astype(np.float32)/255;q=J[...,3:]*e;F*=1-q;F+=J[...,:3]*q
    if bor is not None:
        if to is not None:polvo_(F,t*1.3,.62*ss((to-.8)/1.2),-.5)
    S,cx=lienzo()
    if n=='titan' and u0>TV-.6:
        r_=random.Random(3)
        for k in range(46):x0=r_.uniform(-60,W+60);q=(r_.random()+t*r_.uniform(.20,.30))%1.15;gota(cx,x0+20*math.sin(t+k),q*H*1.1-40,r_.uniform(5,12),.75)
    if n=='pluton':dib.nieve(cx,t,70,.15,.8)
    if n=='luna' and v!='c' and False:pass
    cam_=des(s,'camina',t)
    if cae is not None and cae>.05 or n=='nubes' and v=='d' and .3<u0<3.2:
        r_=random.Random(int(t*20));sg=1 if cae is not None else -1
        for k in range(30):x0,y0,q=r_.uniform(0,W),r_.uniform(-200,H),r_.uniform(180,460);cx.move_to(x0,y0);cx.line_to(x0,y0+q)
        cx.set_source_rgba(1,1,1,.34 if sg>0 else .28*(1-ss((u0-2.2)/1)));cx.set_line_width(6);cx.stroke()
    pt=des(s,'patatas',t)
    if pt is not None:
        r_=random.Random(5)
        for k in range(40):
            x0,t1,q,sp=r_.uniform(40,W-40),r_.uniform(1.4,4.6),r_.uniform(22,52),r_.uniform(2,6);dt=pt-t1
            if dt>0:
                y=-80+900*dt*dt;ys=r_.uniform(900,1050)
                if y>ys:b=math.sqrt((ys+80)/900);g=dt-b;y=ys-abs(math.sin(min(g*7,3.14)))*90*(g*7<3.14)
                if g if False else True:papa(cx,x0,y,q,dt*sp if y<ys-2 else x0)
    f=fx(s,'pop',t,.45)
    if f and f[0]>=f[1]*f[3]-.05:
        q=f[0]-f[1]*f[3]+.05;e=1-ss((f[0]-f[1]-.15)/.3);tx=f[2];tam=min(150,1500/ancho(tx,1.)) if True else 150;rotulo(cx,tx,960,170+6*math.sin(t*2.3),tam,'rojo' if tx in('NO AIR','ACID CLOUDS','NEVER',"FOREVER") else 'oro',mue(q,2.2,7)*max(.01,e),-.02+.01*math.sin(t*1.7),e)
        if tx=='JUST VISITING':
            pass
    f=fx(s,'temp',t,.7)
    if f:termo(cx,t,f[0],f[1],f[2])
    vuelca(F,S)
    return np.clip(F*255,0,255).astype(np.uint8)
