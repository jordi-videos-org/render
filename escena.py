from base import *
from cara import *
import lav_t as Q,json,time
from lav_t import *
import base as _b;S=_b.S;D=_b.D;C=_b.C
rs=np.random.default_rng(7);GR={1:vac(),2:vac(),3:vac()}
def grupo(g):CAPA[0]=g
# ---------- materiales con tinte
def nodo(m,t):return next(x for x in m.node_tree.nodes if x.type==t)
def tela_mat(a,b,ro=.75):
    m=D.materials.new('t');m.use_nodes=True;n=m.node_tree;P=nodo(m,'BSDF_PRINCIPLED');uv=n.nodes.new('ShaderNodeUVMap');I=[]
    for f in(a,b):i=n.nodes.new('ShaderNodeTexImage');i.image=D.images.load(os.path.abspath(f),check_existing=True);n.links.new(uv.outputs[0],i.inputs[0]);I.append(i)
    at=n.nodes.new('ShaderNodeAttribute');at.attribute_name='tin';no=n.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=5;n.links.new(uv.outputs[0],no.inputs['Vector']);ma=n.nodes.new('ShaderNodeMath');ma.operation='SUBTRACT';mu=n.nodes.new('ShaderNodeMath');mu.operation='MULTIPLY';mu.inputs[1].default_value=2.0;n.links.new(at.outputs['Fac'],mu.inputs[0]);n.links.new(mu.outputs[0],ma.inputs[0]);n.links.new(no.outputs[0],ma.inputs[1])
    mr=n.nodes.new('ShaderNodeMapRange');mr.inputs[1].default_value=-.06;mr.inputs[2].default_value=.16;n.links.new(ma.outputs[0],mr.inputs[0])
    mx=n.nodes.new('ShaderNodeMix');mx.data_type='RGBA';n.links.new(mr.outputs[0],mx.inputs[0]);cs=[s for s in mx.inputs if s.type=='RGBA'];n.links.new(I[0].outputs[0],cs[0]);n.links.new(I[1].outputs[0],cs[1]);n.links.new(next(s for s in mx.outputs if s.type=='RGBA'),P.inputs['Base Color'])
    P.inputs['Roughness'].default_value=ro;P.inputs['Sheen Weight'].default_value=.25;return m
class Telas:
    """n telas de (nu x nv) en una malla; pon(P[n,nv,nu,3], tin[n])"""
    def __init__(s,n,nu,nv,m,uvf,p=None):
        s.n,s.nu,s.nv=n,nu,nv;F=[(k*nu*nv+j*nu+i,k*nu*nv+j*nu+i+1,k*nu*nv+(j+1)*nu+i+1,k*nu*nv+(j+1)*nu+i) for k in range(n) for j in range(nv-1) for i in range(nu-1)]
        s.o=malla([(0,0,0)]*(n*nu*nv),F,m,p,True);me=s.o.data;uv=me.uv_layers.new(name='UVMap');u=np.zeros((n*nu*nv,2));U,V=np.meshgrid(np.linspace(0,1,nu),np.linspace(0,1,nv))
        for k in range(n):x0,y0,x1,y1=uvf(k);u[k*nu*nv:(k+1)*nu*nv]=np.stack([x0+(x1-x0)*U,y1+(y0-y1)*V],-1).reshape(-1,2)
        li=np.zeros(len(me.loops),int);me.loops.foreach_get('vertex_index',li);uv.data.foreach_set('uv',u[li].ravel());me.attributes.new('tin','FLOAT','POINT')
    def pon(s,P,tin):
        me=s.o.data;me.vertices.foreach_set('co',np.asarray(P,np.float32).ravel());me.attributes['tin'].data.foreach_set('value',np.repeat(np.asarray(tin,np.float32),s.nu*s.nv));me.update()
def colorea(m,h,em=0):
    b=nodo(m,'BSDF_PRINCIPLED');c=(*h,1);b.inputs['Base Color'].default_value=c
    if em:b.inputs['Emission Color'].default_value=c;b.inputs['Emission Strength'].default_value=em
mzc=lambda a,b,u:tuple(x+(y-x)*u for x,y in zip(lin(a),lin(b)))
def transp(h,al,ro=.05,em=0):
    m=D.materials.new('a');m.use_nodes=True;b=nodo(m,'BSDF_PRINCIPLED');b.inputs['Alpha'].default_value=al;b.inputs['Roughness'].default_value=ro;colorea(m,lin(h),em);return m
# ========== 1. LAVANDERÍA
grupo(1)
bl=mat('#f6f8fb',.22,co=.7);gr=mat('#c9d2dc',.35,co=.3);cr=mat('#dfe6ee',.12,me=1);ne=mat('#1b2430',.35,co=.4);am=mat('#ffc83a',.3,co=.5)
CZ=2.15;MQ=vac()
R0=1.42 # hueco de la puerta
def marco(): # frente con agujero redondo
    n=64;v=[];a=np.linspace(0,2*np.pi,n,endpoint=False)
    for x in a:v.append((R0*math.cos(x),0,CZ+R0*math.sin(x)))
    for x in a:c,s=math.cos(x),math.sin(x);q=max(abs(c),abs(s));v.append((1.975*c/q,-.012,CZ+1.975*s/q))
    fr=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)];malla(v,fr,bl,MQ)
    b=len(v);v2=[(R0*math.cos(x),.35,CZ+R0*math.sin(x)) for x in a];malla([p for p in v[:n]]+v2,[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)],cr,MQ,True)
marco()
for x,y,z,a,b,c in((-1.90,1.54,2.35,.14,3.06,4.5),(1.90,1.54,2.35,.14,3.06,4.5),(0,1.5,4.62,3.9,3.0,.10),(0,.05,.12,3.9,.10,.24)):caja(x,y,z,a,b,c,bl,MQ,.04)
caja(0,.12,4.36,3.86,.30,.52,bl,MQ,.06);caja(-1.2,-.05,4.36,1.15,.06,.34,gr,MQ,.05);caja(-1.2,-.09,4.30,.5,.05,.05,ne,MQ,.02)
pan=mat('#0d1b2a',.2,co=.8);caja(.05,-.05,4.36,1.0,.06,.36,pan,MQ,.05);led=mat('#4dfcff',.4,em=3.2);num=texto3('195',.05,-.09,4.35,.30,led,MQ,.002);num.data.bevel_depth=.001;num.data.space_character=1.15
PER=torno([(.20,0),(.20,.12),(.17,.16)],cr,MQ,0,0,0,n=32);PER.rotation_euler=(math.pi/2,0,0);PER.location=(1.0,-.03,4.36);PERM=caja(0,.0,.17,.035,.30,.03,ne,PER,.01)
BOT=[esf(1.45+.22*i,-.05,4.42,.055,mat(c,.4,em=1.5),MQ,(1,.6,1),12) for i,c in enumerate(('#ff4a4a','#3fe07a'))]
for sx in(-1.5,1.5):torno([(.16,-.12),(.16,.0)],ne,MQ,sx,.4,0,n=16)
# tambor
met=mat('#9fb0c0',.30,me=.85,bump=.12,esc=40);TB=vac(0,0,CZ,MQ);tb=torno([(1.62,0),(1.62,2.3)],met,TB,0,0,0,n=48,tap=False);tb.rotation_euler=(-math.pi/2,0,0);tb.location=(0,.35,0)
fo=torno([(.01,2.28),(1.62,2.30)],met,TB,n=48,tap=False);fo.rotation_euler=(-math.pi/2,0,0);fo.location=(0,.35,0)
for i in range(3):a=i*2.094;q=caja(1.45*math.cos(a),1.5,1.45*math.sin(a),.30,2.2,.30,met,TB,.10);q.rotation_euler=(0,-a,0)
for j in range(5):
    for i in range(24):a=i*.2618+j*.13;esf(1.60*math.cos(a),.6+j*.42,1.60*math.sin(a),.045,ne,TB,(1,1,1),8)
punto(0,.62,CZ+1.05,46,(1,.96,.9),.35,MQ);punto(0,1.6,CZ-.2,24,(.85,.95,1),.4,MQ)
# telas del tambor
ISO=json.load(open('paises.json'));NF=195;NU,NV=7,5
def uvat(k):y,x=divmod(k,14);R=14;e=.04;return((x+e)/14,1-(y+1-e)/R,(x+1-e)/14,1-(y+e)/R)
TT=Telas(NF,NU,NV,tela_mat('te/at.jpg','te/at_t.jpg'),uvat)
IN_=rs.permutation(NF)[:118];TE=np.full(NF,-99.);TE[IN_]=np.linspace(-1.75,1.55,118)+rs.uniform(-.05,.05,118);FA=rs.uniform(0,6.283,NF);RR=.18+.98*np.sqrt(rs.uniform(0,1,NF));PY=np.sort(rs.uniform(.22,1.9,NF))[rs.permutation(NF)];VE=rs.uniform(.82,1.15,NF);GI=rs.uniform(-1,1,(NF,3));OR=np.stack([rs.uniform(-3.2,3.2,NF),rs.uniform(-7.4,-5.2,NF),rs.uniform(-1.2,6.2,NF)],1)
U,V=np.meshgrid(np.linspace(-.5,.5,NU),np.linspace(.5,-.5,NV))
def rotm(a,b,c):
    ca,sa,cb,sb,cc,sc=np.cos(a),np.sin(a),np.cos(b),np.sin(b),np.cos(c),np.sin(c);o=np.zeros((len(a),3,3));o[:,0,0]=cb*cc;o[:,0,1]=sa*sb*cc-ca*sc;o[:,0,2]=ca*sb*cc+sa*sc;o[:,1,0]=cb*sc;o[:,1,1]=sa*sb*sc+ca*cc;o[:,1,2]=ca*sb*sc-sa*cc;o[:,2,0]=-sb;o[:,2,1]=sa*cb;o[:,2,2]=ca*cb;return o
def tambor(t):
    vel=2.5;G=t*vel+.55*math.sin(t*1.3);a=FA+G*VE;cae=np.clip(np.cos(a-1.0),0,1)*.35;r=RR*(1-.35*cae)
    X=np.stack([r*np.cos(a),PY+.10*np.sin(t*3+FA),CZ-.10+r*np.sin(a)],1);u=np.clip((t-TE)/.62,0,1);e=u*u*(3-2*u);ex=np.stack([OR[:,0],OR[:,1],OR[:,2]],1);md=np.stack([X[:,0]*.45,np.full(NF,-.7),CZ+X[:,2]*0+(X[:,2]-CZ)*.45],1)
    P0=(1-e)[:,None]**2*ex+2*(e*(1-e))[:,None]*md+(e*e)[:,None]*X;es=.92*(1+.75*(1-e));es=np.where(u<=0,0,es)
    w=1.6*(1-e)+.32;c0=np.sin(t*2.2+FA*3)*w*.5+GI[:,0]*.5*e;c1=np.sin(t*1.9+FA*5)*w*.5+GI[:,1]*.5*e;c2=np.sin(a*1.0)*.9+GI[:,2]*.5
    R_=rotm(c0,c2,c1);L=np.zeros((NF,NV,NU,3));L[...,0]=U*.72;L[...,2]=V*.48;ph=FA[:,None,None]
    L[...,1]=.075*np.sin(U*8+ph*2+t*5)+.055*np.sin(V*9+ph+t*4)+.05*np.sin((U+V)*7-t*6+ph);L[...,2]+=.03*np.sin(U*9+t*5+ph);L*=es[:,None,None,None];return np.einsum('nij,nvuj->nvui',R_,L)+P0[:,None,None,:]
# agua
AG=[transp('#3fc2f0',.44,.08,.12),transp('#3fc2f0',.55,.1,.10)];AO=[]
for i,y in enumerate((.10,1.0)):AO.append((malla([(0,0,0)]*(2*41),[(j,j+1,41+j+1,41+j) for j in range(40)],AG[i],MQ,True),y))
BU=[esf(0,0,-9,1,transp('#ffffff',.82,.15,.25),MQ,n=14) for _ in range(1)];BUS=[]
for i in range(54):o=D.objects.new('b',BU[0].data);link(o,MQ);BUS.append((o,rs.uniform(0,1,5)))
def agua(t,c):
    for m in AG:colorea(m,c,.12)
    ni=CZ-.10+.06*math.sin(t*2.1)
    for o,y in AO:
        r=1.40 if y<.5 else 1.58;P=[];xs=np.linspace(-1,1,41)
        for x in xs:P.append((x*r,y,max(CZ-r*math.sqrt(max(0,1-x*x)),-9)))
        for x in xs:h=ni+.13*math.sin(x*4.2+t*6.5)+.07*math.sin(x*9-t*8)+x*.22*math.sin(t*2.5);q=CZ+r*math.sqrt(max(0,1-x*x));P.append((x*r,y,max(min(h,q),CZ-r*math.sqrt(max(0,1-x*x)))))
        o.data.vertices.foreach_set('co',np.array(P,np.float32).ravel());o.data.update()
    for o,q in BUS:
        x=((q[0]*2-1)+.25*math.sin(t*1.7+q[1]*9))*1.18;h=ni+.13*math.sin(x/1.4*4.2+t*6.5)+.07*math.sin(x/1.4*9-t*8)+x/1.4*.22*math.sin(t*2.5);s=.05+.11*q[2]*(1+.2*math.sin(t*5+q[3]*9));lim=math.sqrt(max(0,1.30**2-x*x));o.location=(x,.04+.05*q[4],min(h+(q[3]-.35)*.20,CZ+lim));o.scale=(s,s*.7,s)
# puerta
PU=vac(-1.62,-.02,CZ,MQ);an=torno([(1.24,.0),(1.60,.0),(1.64,-.10),(1.52,-.24),(1.30,-.20),(1.24,-.08),(1.24,.0)],cr,PU,n=64,tap=False);an.rotation_euler=(-math.pi/2,0,0);an.location=(1.62,0,0)
an2=torno([(1.18,-.02),(1.31,-.02),(1.31,-.16),(1.18,-.16),(1.18,-.02)],mat('#2b9bd8',.25,co=.8),PU,n=64,tap=False);an2.rotation_euler=(-math.pi/2,0,0);an2.location=(1.62,0,0)
caja(1.62+1.50,-.30,0,.16,.16,.62,am,PU,.06)
gl=transp('#dff4ff',.07,.02);v=[];f_=[];nn=20
for j in range(9):
    for i in range(48):r=1.2*j/8;a=i*2*math.pi/48;v.append((1.62+r*math.cos(a),-.10-.26*math.sqrt(max(0,1-(j/8)**2)),r*math.sin(a)))
for j in range(8):
    for i in range(48):q=(i+1)%48;f_.append((j*48+i,j*48+q,(j+1)*48+q,(j+1)*48+i))
malla(v,f_,gl,PU,True)
br=transp('#ffffff',.55,.2,1.2)
for a0,a1,r0,r1 in((2.05,2.75,.90,1.04),(2.85,2.98,.90,1.04)):
    P=[(1.62+r*math.cos(a),-.10-.26*math.sqrt(1-(r/1.2)**2)-.015,r*math.sin(a)) for r in(r0,r1) for a in np.linspace(a0,a1,14)];malla(P,[(i,i+1,14+i+1,14+i) for i in range(13)],br,PU,True)
# sala
sue=mat('#e8eef2',.25,co=.4);su2=mat('#39b6c8',.3,co=.4)
for i in range(-6,7):
    for j in range(-9,5):caja(i*1.3,j*1.3,-.05,1.28,1.28,.1,sue if (i+j)%2 else su2,None,.01)
az=[mat(c,.28,co=.6) for c in('#ffd9a8','#ffcf96','#ffe3bd')]
for i in range(-7,8):
    for j in range(0,11):caja(i*.98,3.4,.45+j*.92,.95,.12,.89,az[(i*7+j*3)%3],None,.03)
caja(0,3.1,6.35,12,.75,.14,mat('#8a5a34',.5,bump=.2),None,.04)
def bote(x,z,c,h=.9):caja(x,3.0,z+h/2,.55,.36,h,mat(c,.35,co=.5),None,.10);torno([(.12,0),(.12,.18)],bl,None,x,3.0,z+h,n=16);caja(x,2.80,z+h*.48,.40,.02,h*.4,bl,None,.02)
for x,c,h in((-3.4,'#ff5a7a',.95),(-2.6,'#3fd08a',.8),(-1.0,'#4aa8ff',1.0),(.5,'#ffb52e',.85),(1.4,'#b56bff',1.0),(3.1,'#ff7a3a',.9)):bote(x,6.42,c,h)
for s_ in(-1,1): # máquinas vecinas
    x=s_*4.35;caja(x,1.7,2.35,3.8,3.0,4.5,mat('#e6edf4',.3,co=.5),None,.10);q=torno([(1.1,0),(1.45,0),(1.45,.2),(1.1,.2),(1.1,0)],cr,None,n=48,tap=False);q.rotation_euler=(math.pi/2,0,0);q.location=(x,.22,2.15);q=torno([(.01,0),(1.15,0)],mat('#20354a',.1,co=1),None,n=40,tap=False);q.rotation_euler=(math.pi/2,0,0);q.location=(x,.15,2.15)
ce=mat('#ffb347',.75,bump=.5,esc=26);q=torno([(.62,0),(.80,.75),(.86,.80)],ce,None,2.75,-1.1,0,n=28,on=lambda a,j:.03*math.sin(a*14));
LUZ1=[area(-3.5,-6,8,0,0,2.2,520,4,(1,.95,.88)),area(4.5,-5,5.5,0,0,2.2,240,4,(.85,.93,1)),area(0,-3.0,9,0,1,3,160,5,(1,1,1))]
# ========== 2. TENDEDERO
grupo(2);JA=jardin(True,3);JA.location=(GA,3.5,0);J2=jardin(True,5);J2.location=(GA+18,3.5,0)
cu=mat('#f4efe4',.8);pa=mat('#8a5a34',.6,bump=.4);pz=mat('#ffc83a',.45,co=.3)
def poste(x,h):torno([(.11,0),(.10,h)],pa,None,x,.1,0,n=14);caja(x,.1,h-.12,1.1,.13,.13,pa,None,.03)
for x in(-2.6,2.7,11.4):poste(GA+x,4.35)
def cuerda(x0,x1,z,s=.16):tubo([(x0+(x1-x0)*i/12,.0,z-s*4*(i/12)*(1-i/12)) for i in range(13)],.022,cu)
cuerda(GA-2.6,GA+2.7,4.2);cuerda(GA+2.7,GA+11.4,4.2)
for x in(12.75,19.65):torno([(.12,0),(.11,7.75)],pa,None,GA+x,.1,0,n=14)
FL={}
def colg(k_,cs_,x,z,w_):
    m=tela_mat(f'te/{k_}.png',f'te/{k_}_t.png');T_=Telas(1,22,15,m,lambda i:(0,0,1,1));FL[cs_]=(T_,x,z,w_)
    for s in(-.44,.44):caja(x+s*w_,-.03,z+.02,.07*w_**.5,.09,.20*w_**.5,pz,None,.02)
colg('jp','jp',GA,4.03,3.2);colg('ru','ru',GA+5.15,4.06,2.75);colg('th','th',GA+8.55,4.06,2.75)
for i,c in enumerate(QU):x,z=pose_q(i);colg(c,'q%d'%i,x,z,1.72)
for r in range(5):cuerda(GA+12.75,GA+19.65,7.28-r*1.30,.02)
UU,VV=np.meshgrid(np.linspace(-.5,.5,22),np.linspace(0,-1,15))
def ondea(x,z,w_,t,ph,g=0.):
    h=w_*2/3;d=-VV;a=(.05+.05*math.sin(t*.8+ph));y=w_*d*(.11*np.sin(UU*5.5-t*3.6+ph)+.05*np.sin(UU*11-t*5.4+ph*2)+a+g*.5);return np.stack([x+UU*w_*(1-.02*d)+.03*w_*d*np.sin(t*2+ph),-.02-y,z+VV*h*(1-.03*np.sin(UU*6-t*3))],-1)[None]
LUZ2=[sol(.75,.55,3.4,(1,.95,.85),.06),area(GA,-8,6,GA,0,2.5,500,6,(1,1,1)),area(GA+7,-8,6,GA+7,0,2.5,500,6,(1,1,1)),area(GA+16,-10,7,GA+16,0,3.5,800,7,(1,1,1))]
# ========== 3. RUEDA DE SOSPECHOSAS
grupo(3);pw=mat('#d9e3ea',.7);caja(LI,3.6,5,16,.2,12,pw,None,.0);caja(LI,-2,-.08,18,14,.16,mat('#46566a',.35,co=.3),None,.02);ln=mat('#2a3d52',.6)
for i in range(1,10):
    caja(LI,3.48,i*.8,14,.02,.045 if i%2 else .08,ln,None,.0)
    for s in(-3.7,3.7):texto3(str(i*20),LI+s,3.45,i*.8+.17,.34,ln,None,.004).data.bevel_depth=0
caja(LI,2.7,.85,5.6,1.5,1.7,mat('#33475e',.45,co=.3),None,.08);caja(LI,1.92,1.62,5.6,.05,.08,am,None,.01)
TERM={}
roj=mat('#e01826',.25,co=.6,em=.25)
for c in('vn','ma','cn'):
    x,y,z=RU[c];g=vac(LI+x,1.35,.0);torno([(.36,0),(.36,.10)],cr,g,n=32);torno([(.27,0),(.27,3.6)],transp('#eaf6ff',.16,.05),g,0,0,.1,n=32);q=torno([(.22,0),(.22,1.)],roj,g,0,0,.1,n=28);torno([(.30,0),(.30,.10)],cr,g,0,0,3.68,n=32);TERM[c]=(g,q)
for c in RU:pass
def bola_t(c):
    m=bandera(f'fl/{c}.png');b=bandera(f'fl/{c}_t.png');n=m.node_tree;I=nodo(m,'TEX_IMAGE');J=n.nodes.new('ShaderNodeTexImage');J.image=nodo(b,'TEX_IMAGE').image;J.extension=I.extension;n.links.new(I.inputs[0].links[0].from_socket,J.inputs[0]);mx=n.nodes.new('ShaderNodeMix');mx.data_type='RGBA';cs=[s for s in mx.inputs if s.type=='RGBA'];P=nodo(m,'BSDF_PRINCIPLED');L_=P.inputs['Base Color'].links
    src=L_[0].from_socket if L_ else I.outputs[0]
    n.links.new(src,cs[0]);n.links.new(J.outputs[0],cs[1]);n.links.new(next(s for s in mx.outputs if s.type=='RGBA'),P.inputs['Base Color']);P.inputs['Coat Weight'].default_value=.6;return m,mx.inputs[0]
BM={}
for c,g in(('jp',2),('ru',2),('th',2),('ch',3),('tr',3),('vn',3),('ma',3),('cn',3)):
    grupo(g);m,x=bola_t(c);o=esf(0,0,-50,1,m,n=96);BO[c]=o;BM[c]=(x,Cara(o,c));o['c']=g
grupo(3);agr=mat('#ff4f74',.12,co=.9);esp=mat('#fff4f7',.5,em=.12);pom=transp('#ffd9e6',.30,.03,.25)
PUD=torno([(.01,.012),(1,.012),(1.03,.0)],agr,None,LI,0,0,n=64,on=lambda a,j:.09*math.sin(a*5+1)+.05*math.sin(a*9),tap=False)
ESP=[(esf(0,0,-50,1,esp,None,(1,1,.75),16),rs.uniform(0,1,4)) for _ in range(46)];GOT=[(esf(0,0,-50,1,pom,None,(1,1,1),20),rs.uniform(0,1,4)) for _ in range(12)]
LUZ3=[area(LI-3,-8,8,LI,0,1.6,900,2.2,(1,.96,.9)),area(LI+5,-6,4,LI,0,1.6,260,4,(.7,.85,1)),area(LI,-1,9,LI,1,1,260,3,(1,1,1))]
grupo(0)
w_=D.worlds.new('W');S.world=w_;w_.use_nodes=True;BG=nodo(w_,'BACKGROUND')
OB=[(o,o.get('c')) for o in D.objects];ult=[None]
def pinta(t):
    q=plano(t);tt=fase(t) if q==1 else t
    if ult[0]!=q:
        for o,g in OB:
            if g in(1,2,3):o.hide_render=(g!=q);o.hide_viewport=(g!=q)
        ult[0]=q;BG.inputs[0].default_value=(*lin({1:'#ffe9cf',2:'#7cc8ff',3:'#5a6c84'}[q]),1);BG.inputs[1].default_value={1:.55,2:1.0,3:.55}[q]
    p,o,l=cam(t);p,o=Vector(p),Vector(o);CAM.location=p;CAM.rotation_euler=(o-p).to_track_quat('-Z','Y').to_euler();cd.lens=l
    if q==1:
        u=tin_ag(t);TT.pon(tambor(tt),np.full(NF,u*.80));agua(tt,mzc('#45c6f2','#e0182a',u));TB.rotation_euler=(0,-(tt*2.5+.55*math.sin(tt*1.3)),0)
        ab=1.9*(1-ss((tt-TI_IN+.32)/.32)) if tt>0 else 1.9;x=tt-TI_IN;ab+= .10*math.exp(-9*x)*abs(math.sin(22*x)) if x>0 else 0;PU.rotation_euler=(0,0,-ab)
        v=ss((tt-TI_IN)/.4) if tt>0 else 0;MQ.location=(.018*v*math.sin(tt*43),0,.014*v*abs(math.sin(tt*37)));MQ.rotation_euler=(0,.006*v*math.sin(tt*39),0);PER.rotation_euler=(math.pi/2,0,0);PERM.rotation_euler=(0,0,-1.8*ss((tt-TI_IN-.1)/.4) if tt>0 else 0)
    if q==2:
        for i,(k_,(T_,x,z,w)) in enumerate(FL.items()):
            tq=t0('jp') if k_=='jp' else t0('ruta') if k_ in('ru','th') else None;u=ss((t-Q.w('jp',10.45))/.9) if k_=='jp' else ss((t-Q.w('ruta',11.9))/.9) if tq else tin_q(int(k_[1:]),t);g=math.exp(-3*abs(t-(tq or 0)-.2))*.5 if tq else .4*math.exp(-5*max(0,t-(k('quince')-.15+int(k_[1:])*.105)))*(u>0)
            T_.pon(ondea(x,z,w,t,i*1.3,g),[u*.85])
        X=t-Q.w('jp',10.9);pj=(GA+.0,-1.35);h=.45*abs(math.sin(max(0,X)*6.5))*math.exp(-1.6*max(0,X)) if X>0 else 0
        for c,x,y,r,ex,mi,h in(('jp',GA-.55,-1.25,.80,[(0,'feliz'),(Q.w('jp',10.5),'sorpresa'),(Q.w('jp',11.0),'pena')],(.2,1),h),('ru',GA+5.95,-1.1,.80,[(0,'feliz'),(Q.w('ruta',12.35),'sorpresa'),(Q.w('ruta',13.1),'duda')],(1,.15),.12*abs(math.sin(t*6))),('th',GA+7.95,-1.1,.80,[(0,'feliz'),(Q.w('ruta',12.5),'sorpresa'),(Q.w('ruta',13.1),'duda')],(-1,.15),.12*abs(math.sin(t*6+1.2)))):
            P,s=bola(x,y,r,t,x,0,h);BO[c].location=P;BO[c].scale=s;BO[c].rotation_euler=(0,.07*math.sin(t*2.3+x),0);a,ca=BM[c];a.default_value=ss((t-(Q.w('jp',10.5) if c=='jp' else Q.w('ruta',12.0)))/.8);ca.pon(expr(ex,t),mi,0,parpa(t,ca.sd))
    if q==3:
        J1,J2_=Q.w('inoc',21.72),Q.w('inoc',22.45)
        for i,(c,(x,y,z)) in enumerate(RU.items()):
            h=.10*abs(math.sin(t*5.2+i*1.7))*(t<t0('inoc'));dx=0;a,ca=BM[c];kv={'vn':k('vn'),'ma':k('ma'),'cn':k('cn')}.get(c);ex=[(0,'miedo' if i%2 else 'duda')];mi=(.6*math.sin(t*1.9+i*2),.1)
            if c in('ch','tr'):
                a.default_value=ss((t-Q.w('inoc',20.2)-.1*i)/.8);ex+=[(Q.w('inoc',20.3),'susto'),(J1,'euforia')];u=t-J1
                if u>0:h=.5*abs(math.sin(u*7+i));
                if t>J2_:u=t-J2_;dx=(-1 if c=='ch' else 1)*9*u*u;h=.35*abs(math.sin(u*9))
            else:
                ex+=[(t0('masrojo'),'susto')]
                if kv:ex+=[(kv,'miedo' if c!='cn' else 'susto'),(kv+1.4,'orgullo' if c!='cn' else 'verguenza')]
                if c=='cn' and t>Q.w('cn',31.3):mi=(0,-.3)
                if c!='cn' and t>k('cn'):ex+=[(k('cn'),'sorpresa')];mi=(1,0)
            P,s=bola(LI+x+dx,y,.98 if y<1 else .92,t,i,z,h);BO[c].location=P;BO[c].scale=s;BO[c].rotation_euler=(0,.06*math.sin(t*2.1+i)+dx*.6,0);ca.pon(expr(ex,t),mi,0,parpa(t,ca.sd))
        for c,(g,o_) in TERM.items():
            pc={'vn':92.3,'ma':96.5,'cn':97.2}[c];s=eo((t-t0('masrojo')-.2)/.5);g.scale=(1,1,max(.001,s));o_.scale=(1,1,max(.01,3.55*pc/100*eo((t-k(c)+.05)/.75)))
        u=ss((t-k('cn')-.1)/3.0);PUD.location=(LI+2.15,-.15,0);PUD.scale=(max(.001,2.1*u),max(.001,1.5*u),1)
        for i,(o_,q_) in enumerate(ESP):
            an_=i*2*math.pi/46+q_[0]*.2;r=1+.09*math.sin(an_*5+1)+.05*math.sin(an_*9);s=(.07+.13*q_[1])*ss(u*4-q_[2])*(1+.1*math.sin(t*4+i));o_.location=(LI+2.15+math.cos(an_)*2.1*u*r,-.15+math.sin(an_)*1.5*u*r,.03);o_.scale=(max(.001,s),max(.001,s),max(.001,s*.75))
        for i,(o_,q_) in enumerate(GOT):
            v=(t*.42+q_[0])%1;s=(.05+.12*q_[1])*min(1,v*6)*(v<.93) if t>k('cn') else 0;lado=-1 if i%2 else 1;o_.location=(LI+2.12+lado*(1.05+.35*q_[2])+.12*math.sin(t*3+i),-.25-.3*q_[3],.2+2.9*v);o_.scale=(max(.001,s),)*3
if __name__=='__main__':
    W,H,sp=map(int,sys.argv[1].split('x'));prep(W,H,sp);S.render.use_persistent_data=True;out=sys.argv[2];os.makedirs(out,exist_ok=True);F=[round(float(a)*60) for a in sys.argv[4:]] if sys.argv[3]=='f' else range(int(sys.argv[4]),int(sys.argv[5]))
    for i in F:
        z=time.time();pinta(i/60);C.view_layer.update();S.render.filepath=os.path.abspath(f'{out}/{i:05d}.jpg')
        if not os.path.exists(S.render.filepath):bpy.ops.render.render(write_still=True)
        print('CUADRO',i,round(time.time()-z,1),flush=True)
