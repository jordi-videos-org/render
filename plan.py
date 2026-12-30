# decorados de los mundos: python3 plan.py nombre modo W H SP [N a b]   modo p: fotos A,B,C + primer plano | v: llegada
from esc import *
import esc,time
q=random.Random(7)
def niebla(col,d0,d1,mx=.9,em=1.,pot=1.):
    for m in list(D.materials):
        n=m.node_tree
        if not n: continue
        o=next((x for x in n.nodes if x.type=='OUTPUT_MATERIAL'),None)
        if not o or not o.inputs[0].links: continue
        s=o.inputs[0].links[0].from_socket; c=n.nodes.new('ShaderNodeCameraData'); r=n.nodes.new('ShaderNodeMapRange'); r.inputs[1].default_value=d0; r.inputs[2].default_value=d1; r.inputs[3].default_value=0; r.inputs[4].default_value=1; p=n.nodes.new('ShaderNodeMath'); p.operation='POWER'; p.inputs[1].default_value=pot; k=n.nodes.new('ShaderNodeMath'); k.operation='MULTIPLY'; k.inputs[1].default_value=mx
        e=n.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(*lin(col),1); e.inputs[1].default_value=em; x=n.nodes.new('ShaderNodeMixShader'); n.links.new(c.outputs['View Distance'],r.inputs[0]); n.links.new(r.outputs[0],p.inputs[0]); n.links.new(p.outputs[0],k.inputs[0]); n.links.new(k.outputs[0],x.inputs[0]); n.links.new(s,x.inputs[1]); n.links.new(e.outputs[0],x.inputs[2]); n.links.new(x.outputs[0],o.inputs[0])
def estrellas(n=420,e=14,z0=2):
    m=[mat('#ffffff',.4,em=e),mat('#bcd4ff',.4,em=e*.7),mat('#ffe2b8',.4,em=e*.7)]
    for i in range(n): a=q.uniform(.1,3.04); h=q.uniform(.01,1.2); R_=300; esf(R_*math.cos(a)*math.cos(h),R_*math.sin(a)*math.cos(h),z0+R_*math.sin(h),q.choice([.22,.3,.3,.45,.7]),m[i%3],n=6)
def textu(f,ro=.9,em=0,bump=0,esc=1.):
    m=D.materials.new('t'); m.use_nodes=True; n=m.node_tree; b=next(x for x in n.nodes if x.type=='BSDF_PRINCIPLED'); im=n.nodes.new('ShaderNodeTexImage'); im.image=D.images.load(os.path.abspath(f)); n.links.new(im.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=ro
    if em: n.links.new(im.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=em
    return m
def globo(x,y,z,r,f,em=.06,rz=0,rx=0):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=96,ring_count=48,radius=r,location=(x,y,z),rotation=(rx,0,rz)); o=C.object; o.data.materials.append(textu(f,.8,em)); [setattr(p,'use_smooth',True) for p in o.data.polygons]; return o
def cratf(L):
    def f(x,y):
        z=0
        for a,b,r,h in L:
            d=math.hypot(x-a,(y-b))/r
            if d<1.7: z+=h*((-.75+.95*d*d) if d<1 else .20*max(0,1-(d-1)/.7)**2)
        return z
    return f
def suelo(col,L,am=.05,al=4,ini=16,sd=0,bump=1.,esc=5,var=.2,n=(520,420),ro=.97,co=0):
    f=cratf(L); return ter(lambda x,y:am*rui(x,y,.9,sd)*(1+.05*max(0,y))+f(x,y)+(al*ss((y-ini)/40)*(1+.7*rui(x,y,.08,sd)) if y>ini else 0),col,x=(-75,75),y=(-10,130),n=n,bump=bump,esc=esc,var=var,ro=ro,co=co)
def crat_l(n,sd,x=(-40,40),y=(5,70),r=(.5,3.2),k=.16):
    p=random.Random(sd); L=[]
    for i in range(n):
        a,b=p.uniform(*x),p.uniform(*y)**1.; s=p.uniform(*r)*(1+b*.03); 
        if b<4.5 and abs(a)<4.5: continue
        L.append((a,b,s,s*k))
    for i in range(16): s=p.uniform(.25,.7); L.append((p.uniform(-6,6),p.uniform(-6.5,4.),s,s*.13))
    return L
def rocas(n,col,x=(-12,12),y=(2.4,16),r=(.08,.55),sd=3):
    p=random.Random(sd)
    for i in range(n): a,b=p.uniform(*x),p.uniform(*y); s=p.uniform(*r)*(.5+p.random()); piedra(a,b,s,col if i%3 else esc_(col),i)
def esc_(h): return '#'+''.join('%02x'%int(int(h[i:i+2],16)*.8) for i in(1,3,5))
def cupula(x,y,r,p=None,col='#dfe8f2',luz_='#ffd98a',aro=True):
    """cúpula de cristal con costillas"""
    g=vac(x,y,0,p); m=mat(col,.35,me=.5); torno([(r*1.06,-.1),(r*1.06,.22),(r*.98,.3)],mat('#c8d0dc',.5),g,n=48); torno([(r*1.07,.1),(r*1.07,.16)],mat(luz_,.4,em=6),g,n=48)
    for i in range(6):
        a=i/6*math.pi; tubo([(r*math.cos(b)*math.cos(a),r*math.cos(b)*math.sin(a),.2+r*math.sin(b)) for b in [k/14*math.pi for k in range(15)]],.035*r**.5,m,g)
    for k in(.35,.75): z=r*math.sin(k); rr_=r*math.cos(k); tubo([(rr_*math.cos(j/24*6.2832),rr_*math.sin(j/24*6.2832),.2+z) for j in range(26)],.03*r**.5,m,g)
    v=D.materials.new('vid'); v.use_nodes=True; n=v.node_tree; b=next(z for z in n.nodes if z.type=='BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value=(.75,.9,1,1); b.inputs['Roughness'].default_value=.05; b.inputs['Alpha'].default_value=.10; e=esf(0,0,.2,r,v,g,(1,1,1),48); return g
def modulo(x,y,l=3,r=.8,rz=0,col='#eef1f6',lu='#ffd98a'):
    g=vac(x,y,r+.35); g.rotation_euler=(0,0,rz); t=torno([(r*.5,-l/2-.3),(r,-l/2),(r,l/2),(r*.5,l/2+.3)],mat(col,.45,co=.4),g,n=36); t.rotation_euler=(0,math.pi/2,0)
    for a in(-.33,0,.33): u=torno([(r*1.03,-.05),(r*1.03,.05)],mat('#c23b30',.5),g,a*l*1.2,0,0,n=36); u.rotation_euler=(0,math.pi/2,0)
    for a in(-.25,.05,.35): e=esf(a*l*.8+.2,-r*.93,.12,.22,mat(lu,.4,em=8),g,(1,.35,1),20)
    for a in(-1,1): [caja(a*l*.35,b*r*.6,-r-.05,.09,.09,.7,mat('#8a92a0',.5,me=.6),g,.01) for b in(-1,1)]
    return g
def nave(x,y,s=1.,rz=0):
    """módulo de aterrizaje de invención propia"""
    g=vac(x,y,0); g.scale=(s,)*3; g.rotation_euler=(0,0,rz); O=mat('#e0a63a',.35,me=.7,bump=.5,esc=6); Wh=mat('#eef1f6',.45,co=.3); G=mat('#9aa3b2',.4,me=.7)
    torno([(1.2,1.0),(1.35,1.2),(1.35,1.9),(1.15,2.1)],O,g,n=8,liso=False); torno([(.9,2.1),(1.05,2.4),(.95,3.1),(.5,3.6),(.2,3.7)],Wh,g,n=32); torno([(.35,.55),(.2,1.05)],G,g,n=20)
    for k in range(4): a=k*1.5708+.785; tubo([(1.1*math.cos(a),1.1*math.sin(a),1.7),(1.7*math.cos(a),1.7*math.sin(a),.9),(2.1*math.cos(a),2.1*math.sin(a),.1)],.07,G,g); torno([(.36,0),(.36,.08)],G,g,2.1*math.cos(a),2.1*math.sin(a),0,n=20)
    esf(0,-.93,2.75,.36,mat('#ffca70',.2,em=5),g,(1,.4,1),24); tubo([(0,0,3.6),(0,0,4.5)],.03,G,g); esf(0,0,4.5,.09,mat('#ff4040',.4,em=20),g,n=10); return g
def panel(x,y,rz=.3,p=None): g=vac(x,y,0,p); g.rotation_euler=(0,0,rz); caja(0,0,.7,.1,.1,1.4,mat('#9aa3b2',.4,me=.7),g); [caja(-1.0+.68*i,0,1.5,.62,.05,1.1,mat('#1d3f9a',.2,co=1),g,.01,rx=-.6) for i in range(4)]; return g
def torre_ant(x,y,h): g=vac(x,y,0); m=mat('#c9d0da',.4,me=.7); [tubo([(a*.5,b*.5,0),(0,0,h)],.04,m,g) for a in(-1,1) for b in(-1,1)]; esf(0,0,h,.12,mat('#ff4040',.4,em=22),g,n=10); o=torno([(.02,0),(.5,.14),(.72,.34)],mat('#eef1f6',.5),g,0,-.2,h*.7,n=30); o.rotation_euler=(1.0,0,.4)
CAMS={'A':CAM0,'B':((4.6,-10.4,1.35),(-.35,0,1.55),32.),'C':((-6.2,-10.5,4.6),(.6,0,.9),34.)}
def luna():
    V=esc.VAR
    if V=='c':
        cielo('#0a0c18','#10131f',.25); col='#4c4a52'
        ter(lambda x,y:.05*rui(x,y,1.1)+.010*x*x*(abs(x)>6),'#5a5860',y=(-10,60),n=(120,120),bump=1,esc=4,var=.2)
        v=[];f=[];N=64;K=60
        for j in range(K):
            yy=-14+j*1.5
            for i in range(N): a=math.pi*i/(N-1); R_=9.4+.7*math.sin(j*.7+3*a)+.5*math.sin(a*11+j*1.3)+.25*math.sin(a*23+j); v.append((R_*math.cos(a)+1.4*math.sin(yy*.06),yy,R_*math.sin(a)*.80-.6))
        malla(v,[(j*N+i,j*N+i+1,(j+1)*N+i+1,(j+1)*N+i) for j in range(K-1) for i in range(N-1)],mat(col,.95,bump=1.,esc=1.6,var=.25),None,True)
        modulo(-6.2,8.5,4,1.,.5); modulo(6.4,10.5,4,1.,-.4); modulo(0,17,5,1.2,0); cupula(1.2,7.8,1.7); [hojas(1.2+.8*math.cos(i*1.05),7.8+.8*math.sin(i*1.05),.2,.95,8,i) for i in range(6)]; arbol(1.2,7.8,1.8,'#4fa23c',sd=4,z=.1)
        for i in range(9): y=1+i*5; bomb([(-7,y,5.2),(-2,y,6.2),(3,y,6.2),(7.4,y,5.2)],9,('#ffd98a','#ffe9c0'),.1,.7)
        for y in(3,11,22,36): punto(0,y,5.4,760,(1,.80,.52),.5)
        area(0,-10,5.5,0,0,1,620,6,(1,.86,.70)); area(-7,-4,3,0,1,1,220,3,(.55,.75,1)); rocas(40,'#4a4850',x=(-9,9),y=(3,24)); torre=0; fg(piedra(-6.6,-4.4,1.2,'#26242c',3,None,-.4)); fg(piedra(6.8,-4.4,1.0,'#26242c',5,None,-.4)); return
    cielo('#000105','#010208',.4); estrellas(420,18 if V=='n' else 9)
    if V=='n': sol(.5,.9,.42,(.55,.72,1),.02); area(-3,-12,6,0,0,1,170,6,(.5,.68,1)); punto(-6.5,6,2.4,260,(1,.75,.4))
    else: sol(.98,-.85,4.3,(1,.97,.92),.006); area(4,-12,5,0,0,1.5,230,6,(.8,.86,1))
    L=crat_l(130,5)+[(-5,8.5,2.4,.4),(5.4,14,3.6,.5),(-14,22,6,.9),(2,30,7,1.)]; suelo('#8d8d93',L,am=.05,al=6,ini=26,sd=2,esc=6,var=.16)
    for x,y,r,h,s in((-34,92,30,13,3),(4,104,34,17,6),(44,96,30,15,9),(-70,100,28,15,2)): monte(x,y,r,h,'#8a8a90',sd=s,pico=1.3)
    globo(-9.5,60,16.5,5.6,'as/earth_eq.jpg',.9 if V=='n' else .35,2.2,.3); nave(6.6,9.4,1.05,.35); rocas(70,'#7c7c82'); panel(-7.6,9.5,.5); fg(piedra(-6.5,-4.4,.9,'#5a5a62',3,None,-.5)); fg(piedra(6.9,-4.4,1.1,'#5a5a62',5,None,-.5))
def pluton():
    cielo('#04050f','#141a38',.8); estrellas(420,12); sol(1.0,-.7,2.3,(.92,.95,1),.004); area(3,-12,5,0,0,1.5,330,6,(.72,.84,1)); area(-9,4,4,0,2,0,160,5,(.6,.75,1))
    L=crat_l(30,8,k=.10); suelo('#d8cfc8',L,am=.05,al=3,ini=20,sd=4,esc=3,var=.10,ro=.45,co=.35)
    for x,y,r,h,s in((-24,54,13,13,3),(-9,66,14,18,5),(9,60,13,14,8),(27,56,15,16,2),(-46,64,18,15,6),(46,66,18,18,4)): monte(x,y,r,h,'#cfd8ea' if s%2 else '#b89a8a',nieve='#f4f8ff',sd=s,pico=1.25)
    p=random.Random(5)
    for i in range(26): x=p.uniform(-13,13); y=p.uniform(5,20); h=p.uniform(.5,2.6); o=torno([(h*.28,-.1),(h*.22,h*.55),(.01,h)],mat('#bfe0ff',.08,co=1,em=.08),None,x,y,0,n=6,liso=False); o.rotation_euler=(p.uniform(-.25,.25),p.uniform(-.25,.25),p.random())
    globo(8.5,60,18,3.6,'as/moon_eq.jpg',.12); esf(-13,150,58,.9,mat('#fffbe8',.4,em=160),n=20); caja(-6.4,8.6,1.3,2.8,.14,1.3,mat('#3a6ea8',.5),None,.08); texto3('NO HEATING',-6.4,8.5,1.35,.42,mat('#ffffff',.5,em=.6)); [caja(-6.4+a,8.6,.5,.12,.12,1.,mat('#8a92a0',.5),None) for a in(-1,1)]; nave(6.4,9.2,1.,-.3); rocas(40,'#c8d4e6',r=(.06,.35))
    fg(piedra(-6.5,-4.4,.9,'#9fb0c8',3,None,-.5)); fg(piedra(6.8,-4.4,.9,'#9fb0c8',5,None,-.5))
def mercurio():
    V=esc.VAR; L=crat_l(150,12)+[(-5.6,9,2.6,.45),(6,13,3.4,.5),(-12,24,6,.9)]
    if V=='s':
        cielo('#05060f','#120c14',.5); estrellas(260,9); sol(1.46,-.05+math.pi*0,3.6,(1,.66,.34),.02); area(-3,-12,6,0,0,1.2,900,6,(.80,.78,1)); esf(0,170,7,17,mat('#fff0c0',.4,em=34),n=48); esf(0,176,7,21,mat('#ffb050',.4,em=3.4),n=48); area(0,26,5,0,0,0,2600,12,(1,.6,.28))
    else: cielo('#05050c','#0a0810',.4); estrellas(180,6); sol(.86,-.6,4.8,(1,.90,.74),.02); area(4,-12,5,0,0,1.5,330,6,(1,.86,.72)); esf(-15,150,58,12,mat('#fff6d8',.4,em=40),n=48); esf(-15,156,58,15.5,mat('#ffc060',.4,em=4),n=48)
    suelo('#8e7c6c',L,am=.06,al=6,ini=26,sd=6,esc=5,var=.2)
    for x,y,r,h,s in((-34,92,30,14,3),(6,108,32,12,6),(44,96,30,16,9),(-72,100,28,15,2)): monte(x,y,r,h,'#7c6a5c',sd=s,pico=1.3)
    rocas(80,'#6e5e52'); fg(piedra(-6.5,-4.4,1.1,'#4a3e36',3,None,-.5)); fg(piedra(6.9,-4.4,.9,'#4a3e36',5,None,-.5))
    if V!='s':
        g=vac(5.6,7.6,0); caja(0,0,.55,2.6,1.1,.12,mat('#3a8ad0',.6),g,.05); caja(1.1,0,.95,.9,1.1,.1,mat('#3a8ad0',.6),g,.05,ry=-.8); [caja(a,b,.25,.1,.1,.55,mat('#f0e8d8',.6),g,.01) for a in(-1.1,.9) for b in(-.4,.4)]; torno([(.05,0),(.05,3.1)],mat('#f0e8d8',.6),g,-.3,.7,0,n=10); torno([(1.5,2.5),(.9,2.95),(.03,3.2)],mat('#e0392b',.7),g,-.3,.7,0,n=12,liso=False)
def titan():
    cielo('#d08a2a','#ffd27a',1.05); sol(.7,-.5,1.0,(1,.80,.50),.5); area(3,-12,5,0,0,1.5,430,6,(1,.86,.62)); suelo('#94602f',[],am=.10,al=4,ini=34,sd=3,esc=4,var=.18)
    agua('#3a2412',.0,(12,60),.04,.25,1.2,(-60,60)); 
    for x,y,r,h,s in((-30,74,24,12,3),(2,84,30,15,6),(38,76,24,13,9)): monte(x,y,r,h,'#a8702e',sd=s,pico=1.2)
    p=random.Random(9)
    for i in range(120): x=p.uniform(-12,12); y=p.uniform(1.8,11.6); s=p.uniform(.08,.42); esf(x,y,s*.35,s,mat(['#f0e6d4','#cfc0a8','#ffffff'][i%3],.35,co=.4,bump=.2,esc=6),None,(1.3,1.05,.62),20)
    g=vac(-6.6,8,0); torno([(.05,0),(.05,3.2)],mat('#f0e8d8',.6),g,n=10); torno([(1.7,2.55),(1.,3.05),(.03,3.35)],mat('#e0592b',.7),g,n=12,liso=False); caja(.9,-.4,.4,1.9,.8,.1,mat('#3a8ad0',.6),g,.04); nave(6.8,9,1.,-.3)
    niebla('#f2b45a',14,95,.90,.95,.9); fg(piedra(-6.5,-4.4,.9,'#6a4420',3,None,-.5)); fg(piedra(6.8,-4.4,.9,'#6a4420',5,None,-.5))
def marte():
    V=esc.VAR
    if V=='c':
        cielo('#c98a5a','#f0c79a',.9); sol(.8,-.6,2.2,(1,.93,.84),.1); area(3,-12,5,0,0,1.5,430,6,(1,.95,.88)); suelo('#b5583a',[],am=.05,al=5,ini=24,sd=3,esc=5,var=.2)
        ter(lambda x,y:.10*math.sin(x*4.2),'#5a3420',x=(-13,13),y=(1.6,14),n=(200,40),bump=1,esc=7,var=.2).location=(0,0,.10); p=random.Random(3)
        for j in range(7):
            for i in range(17): hojas(-12+i*1.5,2.6+j*1.6,.16,.62,7,i*7+j,'#3f9a3c')
        for i in range(60): esf(p.uniform(-9,9),p.uniform(1.5,3.4),.12,p.uniform(.12,.2),mat('#c89a5a',.8,bump=.4,esc=9,var=.15),None,(1.3,1,.9),16)
        m=mat('#eef2f8',.35,me=.4)
        for k in range(9): a=k/8*math.pi; tubo([(15*math.cos(a)*math.cos(b),13+15*math.sin(b)*(1 if 1 else 0)-2,15*math.sin(a)*math.cos(b)*.62) for b in [i/10*1.5708 for i in range(11)]],.09,m)
        for b in(0,.45,.85): tubo([(15*math.cos(a)*math.cos(b),11+15*math.sin(b),15*math.sin(a)*math.cos(b)*.62) for a in [i/20*math.pi for i in range(21)]],.09,m)
        monte(-20,80,26,13,'#b0583a',sd=4,pico=1.2); monte(24,86,30,17,'#a84e34',sd=8,pico=1.2); niebla('#e8b888',26,120,.7,.8); [bomb([(-9,y,5),(0,y,6),(9,y,5)],14,('#ffe9c0',),.09,.5) for y in(4,9)]; fg(piedra(-6.6,-4.4,.8,'#7a4028',3,None,-.5)); return
    cielo('#c08050','#f2c898',.95); sol(.82,-.75,3.1,(1,.91,.78),.02); area(3,-12,5,0,0,1.5,400,6,(1,.92,.84)); L=crat_l(34,5,k=.12)+[(-5.5,10,2.4,.3)]; suelo('#b5512e',L,am=.08,al=5,ini=26,sd=5,esc=5,var=.22)
    R_=mat('#b0502e',.95,bump=.7,esc=2,var=.22); R2=mat('#94402a',.95,bump=.7,esc=2,var=.22)
    for x,y,w,h in((-27,66,13,13),(-7,82,8,16),(14,72,15,11),(38,80,12,16)):
        for k in range(5): torno([(w*(.64-.03*k)+(k%2)*.6,h*k/5),(w*(.62-.03*k)+(k%2)*.6,h*(k+1)/5)],R_ if k%2 else R2,None,x,y,0,n=30,on=lambda a,j,x=x:.10*math.sin(a*5+x)+.05*math.sin(a*11))
        monte(x,y-2,w*1.25,h*.4,'#b0522e',sd=int(x),n=40)
    rocas(120,'#8a3c22'); cupula(-7,12,2.2); modulo(6.6,10,3.6,.9,-.35); panel(3.6,12.5,.2); torre_ant(-3.2,16,4.4); niebla('#e8b080',24,130,.75,.85); fg(piedra(-6.6,-4.4,1.,'#5c2816',3,None,-.5)); fg(piedra(6.8,-4.4,.9,'#5c2816',5,None,-.5))
def nubela(n,x,y,z,r,cols,sd=3,al=.42):
    p=random.Random(sd); M=[mat(c,1,em=.22,bump=.3,esc=1.3) for c in cols]
    for i in range(n):
        a,b=p.uniform(*x),p.uniform(*y); s=p.uniform(*r)*(1+max(0,b)*.012); zc=p.uniform(*z)-s*al*.6; m=M[int((b*.35+p.random()*1.2))%len(M)]; esf(a,b,zc,s,m,None,(1.5,1.1,al*1.3),28)
        for k in range(9 if b<45 else 4): w=p.uniform(0,6.283); g_=p.uniform(.25,.95); esf(a+s*1.45*g_*math.cos(w),b+s*1.0*g_*math.sin(w),zc+s*al*1.3*(1-g_*g_)**.5,s*p.uniform(.22,.42),m,None,(1.15,1,.8),16)
def jupiter():
    V=esc.VAR; B=['#e8c49a','#c8794a','#f2dcc0','#a85a3a','#e0a872']
    if V=='c':
        cielo('#8a4a30','#d89060',.8); sol(.5,-.4,2.6,(1,.86,.66),.2); area(0,-12,6,0,0,1,430,7,(1,.86,.7)); p=random.Random(4); M=[mat(c,1,em=.12,bump=.5,esc=1.2) for c in B]
        for i in range(420): a=p.uniform(0,6.283); k=p.uniform(0,1); R_=8.5+16*k; X,Y,Z,s_,m=R_*math.cos(a)*1.25,8+34*k,1.35+R_*math.sin(a),p.uniform(1.6,3.4)*(1+k*.5),M[int(a*4+k*5)%5]; esf(X,Y,Z,s_,m,None,(1.25,1.1,.8),24); [esf(X+s_*p.uniform(-1.2,1.2),Y-s_*p.uniform(.2,.8),Z+s_*p.uniform(-.7,.7),s_*p.uniform(.3,.55),m,None,(1.1,1,.9),18) for _ in range(8)]
        niebla('#f0bc88',14,60,.8,.9); return
    cielo('#1c2a5a','#e8b080',.85); sol(.95,-.8,3.2,(1,.88,.70),.05); area(3,-12,5,0,0,1.5,430,6,(1,.9,.8)); nubela(900,(-75,75),(3.5,120),(-1.6,.1),(2.2,5.2),B,3); nubela(110,(-10,10),(-8,4.2),(-.25,-.1),(1.0,1.9),['#f2dcc0','#e8c49a'],5,.40)
    for x,y,s,sd in((-30,80,6,2),(26,90,8,4),(-4,104,7,6)): [esf(x+(i-2)*s*.8,y,2+abs(2-i)*-1.2+s*.5*(i%2),s*(.8+.1*(i%3)),mat('#f6e6d0',1,em=.1),None,(1.1,.8,1.1),24) for i in range(5)]
    globo(17,150,48,11,'as/titan_eq.jpg',.2); globo(-26,170,64,6,'as/moon_eq.jpg',.2); niebla('#f0c496',30,130,.75,.9)
def venus():
    cielo('#b8601c','#ffc05a',1.0); sol(.75,-.6,1.4,(1,.72,.36),.4); area(3,-12,5,0,0,1.5,470,6,(1,.80,.55)); suelo('#8a4a24',crat_l(14,5,k=.08),am=.07,al=5,ini=26,sd=8,esc=3,var=.22)
    monte(-17,58,20,15,'#6e3418',sd=3,crater=.17); monte(15,70,26,20,'#6a3016',sd=6,crater=.14); monte(46,78,24,13,'#7a3c1c',sd=9); Lv=mat('#ff3300',.6,em=1.5,var=.3,esc=2,bump=.6)
    for x,y,s in((-17,58,1),(15,70,1.3)): esf(x,y-2.8*s,13.4*s-.4,2.2*s,Lv,None,(1.2,1,.5),20); tubo([(x,y-4*s,12.4*s),(x+1.5,y-9*s,8*s),(x-1,y-14*s,4*s),(x+1,y-20*s,1)],.5*s,Lv)
    p=random.Random(4)
    for i in range(60): x=p.uniform(-13,13); y=p.uniform(2.4,16); w=p.uniform(.5,1.7); caja(x,y,.07,w,w*.8,.2,mat(['#7a4020','#93532c','#66341a'][i%3],.9,bump=.6,esc=5,var=.15),None,.05,rz=p.random()*3)
    tubo([(-14,13,.06),(-8,10.5,.06),(-5,12,.06),(-1,9.6,.06),(4,11.4,.06),(12,9.4,.06)],.35,Lv); punto(-6,9.5,1,420,(1,.5,.15)); punto(7,9.5,1,420,(1,.5,.15))
    g=vac(6.6,8,0); g.rotation_euler=(.12,.25,.3); torno([(.95,.0),(1.1,.2),(.8,.34)],mat('#8a8a90',.5,me=.6,bump=.6,esc=8),g,n=28); esf(0,0,1.0,.72,mat('#a09a92',.5,me=.6,bump=.6,esc=8),g,(1,1,.8),28); torno([(.95,1.55),(.95,1.63)],mat('#8a8a90',.5,me=.6),g,n=28); tubo([(0,0,1.6),(.3,0,2.3),(.9,0,2.2)],.05,mat('#8a8a90',.5,me=.6),g)
    niebla('#f0952e',13,85,.92,.8,.8); fg(piedra(-6.5,-4.4,1.,'#40200e',3,None,-.5)); fg(piedra(6.8,-4.4,.9,'#40200e',5,None,-.5))
def nubes():
    V=esc.VAR; B=['#fff2cc','#f6d890','#ffe9b8','#eec67a']; cielo('#5a8ad8','#ffe2a0',1.); sol(.8,-.7,3.4,(1,.93,.78),.05); area(3,-12,5,0,0,1.5,420,6,(1,.94,.84)); nubela(900,(-85,85),(9 if V=='d' else 27,125),(-3.2,-1.6) if V=='d' else (-2.6,-1.2),(2.6,5.8),B,3)
    if V=='d': nubela(120,(-11,11),(-8,8),(-.35,-.15),(1.0,2.),['#fff2cc','#ffe9b8'],5,.40); [nube(x,y,z,s,sd=i) for i,(x,y,z,s) in enumerate(((-24,60,16,5),(20,74,22,6),(2,96,30,6)))]; niebla('#ffe6b0',34,140,.75,1.); return
    torno([(12.5,-1.2),(13,-.35),(13,-.02),(12.6,0)],mat('#b9a283',.8,bump=.35,esc=5,var=.14),None,0,4,0,n=80); torno([(6.2,-.02),(6.2,.03),(6.0,.035)],mat('#6fa84e',.95,bump=.8,esc=9,var=.2),None,0,11,0,n=60); torno([(13.05,-.3),(13.05,-.18)],mat('#4ad0ff',.4,em=9),None,0,4,0,n=80); [tubo([(12.6*math.cos(a),4+12.6*math.sin(a),0),(12.6*math.cos(a),4+12.6*math.sin(a),.9)],.04,mat('#c9d0da',.4,me=.7)) for a in [i/60*6.2832 for i in range(60)] if math.sin(a)>-.35]; tubo([(12.6*math.cos(a),4+12.6*math.sin(a),.9) for a in [-.35+i/40*3.84 for i in range(41)]],.05,mat('#c9d0da',.4,me=.7))
    p=random.Random(8)
    for i,(x,y,w,h) in enumerate(((-7.6,10,2.4,4.6),(-4.6,12.4,2.2,6.8),(4.8,12.4,2.4,6.),(7.8,9.8,2.2,4.2),(0,14,2.6,8.4))): casa(x,y,w,2.2,h,['#f4efe4','#8fc8e8','#ffd0a0','#f2b0b0','#dfe8f2'][i],(3,int(h/1.2)),toldo=None)
    [arbol(x,y,2.1,c,sd=i) for i,(x,y,c) in enumerate(((-9.6,6.6,'#4fa23c'),(9.4,6.4,'#3f8f3a'),(-2.6,9.4,'#6aa83a'),(2.6,9.4,'#4fa23c')))]; [farola(x,6.6,2.8) for x in(-5,5)]
    g=vac(0,8,0); m=mat('#ffffff',.35,me=.3)
    for k in range(9): a=k/8*math.pi; tubo([(13.4*math.cos(a)*math.cos(b),13.4*math.sin(b),14*math.sin(a)*math.cos(b)) for b in [i/10*1.5708 for i in range(11)]],.07,m,g)
    for b in(.0,.5,.95): tubo([(13.4*math.cos(a)*math.cos(b),13.4*math.sin(b),14*math.sin(a)*math.cos(b)) for a in [i/20*math.pi for i in range(21)]],.07,m,g)
    for x,y,z,s in((-26,60,5,1.),(24,70,10,1.3),(-6,90,16,1.2)):
        k=vac(x,y,z); k.scale=(s*2.6,)*3; esf(0,0,1.5,1.9,mat('#fff6e6',.35,co=.6),k,(1,1,.9),32); torno([(1.5,-.3),(1.7,0),(1.7,.1)],mat('#c8d0dc',.5),k,n=40); [caja(math.cos(a),math.sin(a),.5,.4,.4,.9,mat('#8fc8e8',.5),k) for a in(0,1.5,3,4.6)]
    niebla('#ffe6b0',34,140,.75,1.)
if __name__=='__main__':
    n,modo,W,H,sp=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:6]); n,esc.VAR=n.split('_'); globals()[n](); 
    for a in esc.FG: a.location.x*=.72
    os.makedirs('fr',exist_ok=True); z=time.time(); N_=f'{n}_{esc.VAR}'
    if modo=='p':
        for k,cc in CAMS.items():
            if len(sys.argv)>6 and k not in sys.argv[6]: continue
            camara(*cc); prep(W,H,sp); tapa(False); S.render.filepath=os.path.abspath(f'fr/{N_}_{k}.jpg'); bpy.ops.render.render(write_still=True); print('CUADRO',N_,k,round(time.time()-z,1),flush=True)
        if esc.FG and len(sys.argv)<7: camara(*CAMS['A']); prep(W,H,24,True); tapa(True); S.render.filepath=os.path.abspath(f'fr/{N_}_fg.png'); bpy.ops.render.render(write_still=True)
    else:
        N,a,b=map(int,sys.argv[6:9]); prep(W,H,sp); tapa(False)
        for i in range(a,b): camara(*vuelo(n,i/(N-1))); S.render.filepath=os.path.abspath(f'fr/{N_}_v{i:03d}.jpg'); bpy.ops.render.render(write_still=True); print('CUADRO',i,round(time.time()-z,1),flush=True)
