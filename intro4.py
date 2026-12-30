import os,sys,json
from mapa import *
from esc import _n
import mapa as MP,esc as ES_
T4=json.load(open(AQ+'/tl4.json'));NL=T4['L'];S1,S2=T4['s1']/60,T4['s2']/60;F1n,F2n=T4['N1']+T4['s1'],T4['N2']+T4['s2'];FIN4=T4['F']
def t4(i):return NL[i]['t']
def e4(i):return NL[i]['t']+NL[i]['d']
def p4(i,w,k=0):
    r=[x for x in NL[i]['w'] if _n(x[2]).startswith(w)];assert r,(i,w,NL[i]['w']);return NL[i]['t']+max(0,r[min(k,len(r)-1)][0])
_OL=dict(LN);_NV={i:l for i,l in NL.items() if i[0] in 'yz'};_OK=list(MP.K)
class nuevo:
    """dentro, las bocas siguen las frases nuevas"""
    def __enter__(s):LN.clear();LN.update(_NV)
    def __exit__(s,*a):LN.clear();LN.update(_OL)
BGT.update({'rio':[(0,63)],'est':[(0,9)],'azo':[(0,60)],'fie':[(0,14)],'osc':[(0,40)],'osc2':[(0,42)],'lib':[(0,56)],'pap':[(0,57)],'nep':[(0,29)],'lon':[(0,61)],'sto':[(0,62)]});EN.HZ.update({60:.70,61:.72,62:.72,63:.66})
CO=['#ff4d5e','#ffd23f','#36c2ff','#5be08a','#c77dff']
def golpe_cam(cam,t,L):
    for a,k in L:
        x=t-a
        if 0<x<.5:q=k*(1-x/.5)**2;cam.cx+=q*math.sin(t*83);cam.cy+=q*math.cos(t*71)
    return cam
def camz(a,b,t,t0,t1,f=eo):
    k=f(cl((t-t0)/max(.01,t1-t0)));return Cam(*[lerp(x,y,k) for x,y in zip(a,b)][:3],0,lerp(a[3],b[3],k) if len(a)>3 else 0).lim()
def num(c,s,x,y,tam,u,color=AM):
    """cifra que cae de golpe"""
    if u<0:return
    z=lerp(1.9,1,eo(u/.16))*(1+.03*math.sin(u*14));c.save();c.translate(x,y);c.scale(z,z);c.rotate(-5+3*math.sin(u*9));pon_s(c,sprite(s,tam,EN._COL[color]),0,0,cl(u/.05));c.restore()
def fila(c,L,t,ex='risa',amp=.5,mira=(0,-.35),v=1.):
    for i,(cc,x,y,r) in enumerate(L):
        b=abs(math.sin(t*(5.2+.7*(i%3))*v+i*1.3));ball(c,cc,x,y-r*amp*b,r,t,ex if i%3 else 'guau' if ex=='risa' else ex,.6*max(0,math.sin(t*9+i*2)) if ex=='risa' else 0,0,mira,7*math.sin(t*5+i)*amp,.14*(1-b)*(b<.3),(),i,suelo=y)
# ---------- cuenta atrás mundial
def y_cuenta(c,t):
    a,b,d=t4('y1b')-.04,t4('y1c')-.04,t4('y2')-.05
    if t<a:
        cam=golpe_cam(camz((960,520,1.18),(960,540,1.04),t,0,a),t,[(0,10)]);plato(c,'rio',cam);[cohete(c,[620,1250,960][i%3],700,170+60*i,-.75+i*.2,t,CO[i],300,i) for i in range(4)];c.save();cam.aplica(c);fila(c,[('br',420,930,150),('ar',800,880,96),('us',1500,930,140),('mx',1160,880,100)],t);c.restore();num(c,'3',960,360,640,t+.13)
    elif t<b:
        cam=golpe_cam(camz((960,520,1.20),(960,540,1.04),t,a,b),t,[(a,16)]);plato(c,'est',cam);[cohete(c,[500,1330,960][i%3],640,170+50*i,a-.65+i*.18,t,CO[(i+2)%5],290,i) for i in range(4)];c.save();cam.aplica(c);fila(c,[('tr',430,940,150),('fr',800,890,100),('de',1150,890,100),('eg',1500,940,145)],t+3);c.restore();num(c,'2',960,360,640,t-a+.02,BL)
    else:   # en la India el cartel ya dice otra cosa
        cam=golpe_cam(camz((960,430,1.45),(960,520,1.10),t,b,d),t,[(b,16)]);plato(c,'azo',cam);c.save();cam.aplica(c);tablero(c,'1948',t-b+.2);habla(c,'IN','in',540,945,190,t,'risa',('guirnalda',),(.5,-.5),0);c.restore();num(c,'1',1520,430,640,t-b+.02)
    t>=a and destello(c,W,H,t-a if t<b else t-b,.12,a=.75)
def tablero(c,s,u,cab=None,k=1.):
    """el cartel de la azotea india (hueco en blanco del fondo 60)"""
    if u<=0:return
    texto(c,s,960,515 if cab else 490,'A',172*(1+.25*math.exp(-u*9)),'#a3261b',cl(u*8)*k,sombra=False)
    if cab:texto(c,cab,960,378,'M9',38,'#5a3a12',k,sombra=False)
# ---------- fiesta: el 2027 dura un segundo
GEN=[('us',250,900,118),('fr',470,850,92),('jp',1450,850,92),('br',1670,905,118),('de',640,810,74),('gb',1290,810,74),('mx',90,980,120),('ke',1840,985,120)]
def y_fiesta(c,t):
    a=t4('y2')-.05;im=p4('y2','seven')+.10;g=p4('y3','nineteen');f0=e4('y3')+.02;k_=t4('y4');k2=t4('y5')
    if t<im:cam=camz((960,430,1.55),(960,500,1.10),t,a,a+.7)
    elif t<g:cam=camz((960,540,1.10),(960,640,1.35,.1),t,im,g)
    elif t<f0:cam=camz((960,470,1.06),(960,520,1.16),t,g,f0)
    elif t<f0+.20:cam=camz((250,800,2.7,.2),(262,800,2.95,.2),t,f0,f0+.20)
    elif t<k_-.03:cam=camz((1670,800,2.7,.2),(1660,800,2.95,.2),t,f0+.2,k_)
    else:cam=camz((1400,690,1.75,.25),(1360,690,1.62,.25),t,k_-.03,k2)
    golpe_cam(cam,t,[(im,30),(g,18),(p4('y4','what'),14)]);hiel=t>=f0;plato(c,'fie',cam,.62 if hiel else 1);
    if not hiel:
        for i in range(12):cohete(c,[300,1620,620,1300,960][i%5]+50*math.sin(i*5),760,150+(i*83)%230,a-.5+i*.17,t,CO[i%5],240+(i*37)%130,i)
    c.save();cam.aplica(c)
    if t<im:u=t-a;z=lerp(2.2,1,eo(u/.2))*(1+.04*abs(math.sin(t*9)));rayos(c,960,300,t,'#ffe9a8',.5);c.save();c.translate(960,300);c.scale(z,z);pon_s(c,sprite('2027',400,'oro'),0,0);c.restore()
    else:
        u=t-im
        for i,q in enumerate('2027'):
            if u<1.5:vx=[-820,-330,360,850][i];c.save();c.translate(960+(i-1.5)*215+vx*u,300-430*u*(1+.3*(i%2))+1500*u*u);c.rotate((-1)**i*320*u);pon_s(c,sprite(q,360,'oro'),0,0,cl(1.6-u));c.restore()
        if g-.03<t<k_-.03:num(c,'1948',960,265,400,t-g+.03,RO)
    for i,(cc,x,y0,r) in enumerate(GEN):
        u=t-im;emp=0 if u<0 else (1 if x>960 else -1)*95*(1-math.exp(-u*5));b=abs(math.sin(t*(5.2+.5*(i%3))+i))*(u<0);j=bote(t,im+.02*i,r*1.1,.5);kk=cc=='ke' and t>k_-.1
        X,Y0,R_=(1560,960,190) if kk else (x+emp,y0,r);h,rd=voz('KE',t) if cc=='ke' else (0,0);ex='risa' if u<0 else 'grito' if kk and t>p4('y4','what')-.05 else 'guau' if (i+int(hiel))%2 or kk else 'susto'
        ball(c,cc,X,Y0-r*.85*b-j,R_,t,ex,h,rd,((960-X)/900 if u>0 else 0,-.25 if u<0 else -.05),(8*math.sin(t*4+i) if u<0 else (x-960)/60*math.exp(-u*3)),.12*(1-b)*(b<.25)+apl(t,im+.5+.02*i,.15)-.10*h,(),i,suelo=Y0)
    h,rd=voz('IN',t)
    if t>im-.3:
        k=cl((t-im+.3)/.3);y=lerp(-420,965,k*k) if t<im else 965;y-=bote(t,g,120)+bote(t,p4('y3','eight')-.1,90);ball(c,'in',960,y-14*h,235,t,'enfado' if t<t4('y3')-.05 else 'risa' if not hiel else 'listo' if t>k_+.6 else 'feliz',h,rd,(0,-.1) if t<k_ else (.6,0),5*math.sin(t*9)*h,apl(t,im,.32)+apl(t,g+.42,.14),('guirnalda',),0,suelo=965)
    c.restore();u=t-im
    if 0<u<1.1:
        for i in range(26):A_=i*.2417*math.pi;d=(120+620*((i*7)%10)/10)*eo(u);c.drawCircle(960+math.cos(A_)*d,965-abs(math.sin(A_))*d*.32,(26+i%5*13)*(1-u/1.3),pt('#e9dcff',.55*cl(1-u/1.1),blur=12))
    if not hiel:confeti(c,t+1.2,150)
    destello(c,W,H,t-a if t<im else u,.2,a=.8)
    if hiel and t<k_:destello(c,W,H,t-f0 if t<f0+.2 else t-f0-.2,.10,a=.5)
    if t>k_-.03:cartel(c,'19... WHAT?!',1210,190,190,f_(t,p4('y4','what')-.05,.25),RO if RO in EN._COL else AM,1,-5+3*math.sin(t*28)*math.exp(-max(0,t-p4('y4','what'))*4))
def y_cartel(c,t):
    a=t4('y5')-.05;cam=golpe_cam(camz((960,470,1.12),(960,440,1.42),t,a,a+1.2),t,[(a+.42,14)]);plato(c,'azo',cam);[cohete(c,[250,1650][i%2]+60*i,640,150+(i*83)%200,a-.4+i*.3,t,CO[i%5],220,i) for i in range(5)];c.save();cam.aplica(c);u=t-a-.42;sy=abs(math.cos(math.pi*cl((t-a-.2)/.4)))
    c.save();c.translate(0,470);c.scale(1,max(.03,sy));c.translate(0,-470);tablero(c,'2027' if u<0 else '1948',9 if u<0 else u+.12,'JANUARY 1' if u<0 else 'PAUSHA 11');c.restore();habla(c,'IN','in',1400,905,170,t,'risa',('guirnalda',),(-.6,-.5),0,sal=(a+.1,a+.7));ball(c,'us',500,900,125,t,'guau',0,0,(.6,-.5),0,0,(),3);c.restore();destello(c,W,H,t-a,.14,a=.7);destello(c,W,H,u,.15,a=.4)
# ---------- mapa
def pais_m(c,t,K4,A,vivo=0.,dibuja=None,quien=()):
    MP.K[:]=K4
    try:v=cam_m(t)
    finally:MP.K[:]=_OK
    act={}
    for iso,(on,ex) in A.items():
        u=t-on
        if u<=0:continue
        h,r=voz(iso,t);hb=h>0;st=dict(h=v.cam.al*(.016+.020*GG.mue(u-.1,2.4,4.2)*(1-.55*ss((u-1.4)/.6))+.02*h),onda=9. if u>.8 else .001+rad(GG.G[iso]['r']*2.6)*ss(u/.7)*1.2,esc=1+.014*h,alfa=1,u=u,halo=(120,225,255,(.85*math.exp(-max(0,u-.3)*1.5)+.24+.4*h)),canto=1);act[iso]=dict(st=st,ex=ex(t) if callable(ex) else ex,h=h,r=r,mira=(0,0) if hb else (.45*math.sin(t*.9+CEN[iso][0]),.12*math.sin(t*.7+CEN[iso][1])),a=1,u=u,rmin=lerp(30,44,cl((v.s-15)/10)) if v.s>9 else 24)
    a_lienzo(c,pinta_globo(t,v.cam,act,vivo=vivo))
    for k,x in act.items():RCARA[k]=x.get('rp',36)
    if dibuja:dibuja(v)
    return v
def y_mapa(c,t):
    a,b,d,e=t4('y6')-.05,t4('y7')-.06,t4('y8')-.10,t4('y10')-.06;n=p4('y6','nineteen')-.05
    if p4('y6','official')-.06<=t<n:return y_papel(c,t,p4('y6','official')-.06,n)
    if p4('y7','im')-.06<=t<d:return y_nepal(c,t,p4('y7','im')-.06,d)
    if t<b:
        K4=[[a,60,20,150,0,0],[a+.75,81,22.5,58,0,0],[n-.35,82,22.8,50,0,0],[n+.25,81,26.6,37,0,0],[b+3,81,26.6,33,0,0,'l']]
        def dib(v):
            f=f_(t,p4('y6','india')+.25);cartel(c,'OFFICIAL CALENDAR',960,150,96,f_(t,p4('y6','official')-.05)*(t<n-.1),BL)
            if t>n:odom(c,960,175,lerp(2027,1948,eio(f_(t,n,.55))),230*(1+.12*math.exp(-max(0,t-n-.55)*7)*(t>n+.55)),f_(t,n,.22));cartel(c,"INDIA'S NATIONAL CALENDAR",960,360,60,f_(t,n+.2),BL)
        pais_m(c,t,K4,{'IN':(a+.25,lambda t:'listo' if t<n else 'risa')},.35*(1-f_(t,a+.4,.5)),dib)
    elif t<d:
        K4=[[b,82,25,40,0,0],[b+.45,84.2,27.6,15,0,0],[d+2,84.2,27.6,12.5,0,0,'l']]
        def dib(v):cartel(c,'2083',960,890,240*(1+.2*math.exp(-max(0,t-p4('y7','eighty'))*6)),f_(t,p4('y7','eighty')-.12,.25),AM);texto(c,'NEPAL',960,1030,'M9',58,BL,f_(t,p4('y7','eighty')),borde=TIN)
        pais_m(c,t,K4,{'IN':(b-2,'guau'),'NP':(b+.02,'listo')},0,dib)
    else:
        K4=[[d,60,36,60,0,0],[d+.5,36,38,30,0,0],[d+1.3,35.5,38.2,26,0,0,'l'],[e-.1,35,38,24,0,0,'l'],[e+1,35,38,20,0,0,'l']];w=p4('y8','actually')
        def dib(v):
            for i in range(7):cartel(c,['2027?','1948','2083','2027?','1948','2083','2027?'][i],[270,1650,250,1660,620,1330,960][i],[210,260,860,840,140,150,960][i],[110,130,130,110,100,100,130][i],f_(t,w-.2+i*.13,.22),AM if i%3 else BL,1,8*math.sin(t*7+i))
        pais_m(c,t,K4,{'TR':(d+.02,lambda t:'guau' if t<w else 'grito')},0,dib)
    destello(c,W,H,t-(a if t<b else b if t<d else d),.12,a=.6)
def y_papel(c,t,a,b):
    cam=golpe_cam(camz((960,540,1.0),(1010,520,1.16,.1),t,a,b),t,[(a+.30,16)]);plato(c,'pap',cam);c.save();cam.aplica(c);habla(c,'IN','in',470,975,200,t,'orgullo',('guirnalda',),(.6,-.4),0,sal=(a+.05,a+.85))
    ball(c,'us',1700,960-bote(t,a+.55,60),100,t,'guau',0,0,(-.7,-.4),0,0,(),3);c.restore();u=t-a;q=cl(u/.30);z=lerp(2.3,1,ei(q));x=6*math.sin(t*44)*(u>1.0)
    c.save();c.translate(1130+x,520);c.scale(z,z);ficha(c,0,0,620,'OFFICIAL CALENDAR',str(int(1000+abs(math.sin(math.floor(t*22)*7.3))*8999)) if u>.35 else '????',1,'#ff8a1f',cl(u/.08),-4+2*math.sin(t*3));c.restore();destello(c,W,H,u,.12,a=.6)
def y_nepal(c,t,a,d):
    n=p4('y7','eighty')-.10;cam=golpe_cam(camz((960,560,1.02),(960,540,1.14),t,a,d),t,[(n,22)]);plato(c,'nep',cam);c.save();cam.aplica(c);habla(c,'NP','np',480,980,215,t,'listo' if t<n else 'risa',(),(.4,-.3),2,ent=a+.02,sal=(n,));ball(c,'in',1560,975-bote(t,n+.08,150),150,t,'listo' if t<n else 'guau',0,0,(-.7,-.35),0,apl(t,n+.5,.15),('guirnalda',),1,suelo=975);c.restore();num(c,'2083',1130,320,410,t-n);destello(c,W,H,t-a,.12,a=.6)
# ---------- promesa: sin decir quién
def tapado(c,x,y,r,t,u,ex='listo'):
    """país a oscuras: solo se ven los ojos"""
    if u<=0:return
    y-=bote(u,0.,90)+0;q=eb(cl(u/.3));c.drawCircle(x,y-r,r*1.25,pt('#5aa0ff',.30,blur=60));ball(c,'jp',x,y,r*q,t,ex,0,0,(.5*math.sin(t*2.3),-.1),4*math.sin(t*3),apl(u,.42,.18),(),4,luz=.02)
    c.drawCircle(x,y-r*q,r*q,pt('#9cc8ff',.8,w=5));cartel(c,'?',x+r*1.05,y-r*2.05,150,cl(u/.3),AM,1,14*math.sin(t*5))
def y_raro(c,t):
    a=t4('y10')-.06;b=p4('y10','one')-.10;d=p4('y10','another')-.10;e=p4('y10','and',1)-.10
    if t<b:   # el planeta gira entero
        K4=[[a-.1,-95,10,185,0,0],[b+.3,60,22,120,0,0]]
        pais_m(c,t,K4,{},.9,lambda v:cartel(c,'IT GETS WEIRDER',960,540,190,f_(t,p4('y10','weird')-.1,.25),AM,1,-4))
    elif t<d:
        n=p4('y10','nine')-.05;cam=golpe_cam(camz((960,560,1.0),(900,600,1.16,.1),t,b,d),t,[(n,22)]);plato(c,'osc',cam);c.save();cam.aplica(c);tapado(c,560,960,210,t,t-b);c.restore();texto(c,'YEAR',1330,190,'M9',120,BL,f_(t,p4('y10','year')-.05),borde=TIN);num(c,'9',1330,610,540,t-n)
    elif t<e:
        n=p4('y10','fifty')-.05;cam=golpe_cam(camz((960,560,1.02),(1020,600,1.16,.1),t,d,e),t,[(n+.75,22)]);plato(c,'osc2',cam);c.save();cam.aplica(c);tapado(c,1370,960,210,t,t-d,'dientes');c.restore();val=lerp(9,5787,eio(cl((t-n)/.75)))
        if t>n-.1:odom(c,640,470,val,290*(1+.14*math.exp(-max(0,t-n-.75)*7)*(t>n+.75)),f_(t,n-.1,.25))
    else:
        n=p4('y10','disappear')-.02;cam=golpe_cam(camz((960,540,1.02),(960,540,1.12,.35),t,e,e+2.6),t,[(n,20)]);plato(c,'lib',cam,.8);M=['JAN','FEB','MAR','APR','MAY','JUN','JUL','AUG','SEP','OCT','NOV','DEC']
        for i in range(12):
            x=390+(i%4)*380;y=230+(i//4)*300;f=f_(t,e+.02+i*.035,.25)
            if i<9 or t<n:q=1.12 if i>8 and t>p4('y10','three')-.05 else 1;ficha(c,x,y,215*q,M[i],i+1,f,'#e2463d' if q>1 else '#2a7de1',1,3*math.sin(t*3+i)+(7*math.sin(t*50+i) if q>1 else 0))
            else:
                u=t-n-(i-9)*.09
                if u<0:ficha(c,x,y,240,M[i],i+1,1,'#e2463d')
                else:
                    for j in range(14):A_=j*.45+i;c.drawCircle(x+math.cos(A_)*210*eo(u*1.8),y+math.sin(A_)*180*eo(u*1.8),44*cl(1-u*1.3),pt('#ffffff',.75*cl(1-u*1.4),blur=9))
        cartel(c,'3 MONTHS: GONE',1150,835,150,f_(t,n+.22,.25),AM,1,-3)
    x=a if t<b else b if t<d else d if t<e else e;destello(c,W,H,t-x,.13,a=.7)
def y_yo(c,t):
    a=t4('y11')-.05;cam=golpe_cam(camz((960,600,1.05),(960,640,1.75,.25),t,a,a+.5),t,[(a,8)]);plato(c,'azo',cam);c.save();cam.aplica(c);tablero(c,'1948',9,'PAUSHA 11');u=p4('y11','weird');habla(c,'IN','in',960,985,230,t,'guau' if t<u else 'enfado',('guirnalda',),(.0,-.1) if t<u else (.5*math.sin(t*5),0),0,sal=(u,));c.restore();destello(c,W,H,t-a,.12,a=.6)
# ---------- "¿quién tiene razón?" y enlace con la primera parte: mismo globo y misma cámara que el resto
UN=(17.511*60//1+1)/60
def y_enlace(c,t):
    o=t-S1;a=t4('y12')-.05-S1;q=[x for x in _OK if x[0]<=UN][-1];MP.K[:]=_OK;v0=None
    fin=cam_clave(UN);MP.K[:]=[[a,60,26,200,0,0],[a+.75,105,20,176,0,0],[UN]+fin,[UN+9]+fin]
    ex=MP.m_extra
    def mio(c,v,t_,s):
        et_anios(c,v,t_,[('IN',a+.05),('NP',a+.12),('TH',a+.19)],54);w=p4('y12','who')-S1-.08
        cartel(c,"WHO'S RIGHT?",960,915,200,f_(t_,w,.25)*(t_<UN-.12),AM,1,-3+2*math.sin(t_*6))
    MP.m_extra=mio
    try:
        TNOW[0]=o;mundo(c,o,'m_hook')
    finally:MP.K[:]=_OK;MP.m_extra=ex
    destello(c,W,H,o-a,.12,a=.6)
def cam_clave(t):
    """valor interpolado de la cámara vieja en t"""
    for a,b in zip(_OK,_OK[1:]):
        if a[0]<=t<b[0]:f=(t-a[0])/(b[0]-a[0]);f=f if len(b)>6 and b[6]=='l' else eio(f);return [a[i]+(b[i]-a[i])*f for i in range(1,6)]
# ---------- bloque: 2027 tampoco puede reírse
def z_lon(c,t):
    a=F1n/60;bed=p4('z1','september');b=p4('z1','woke')-.12;n=p4('z1','fourteenth')-.08;osc=dentro(t,p4('z1','second')+.25,b+.02,.25,.04);cam=golpe_cam(camz((960,540,1.0),(820,610,1.25,.05),t,a,b-.1) if t<b else camz((800,640,1.7),(960,560,1.08),t,b,b+.55),t,[(b,16),(n,22)]);plato(c,'lon',cam,1-.62*osc if t<b else 1.12);c.save();cam.aplica(c)
    dor=t>p4('z1','second') and t<b
    if t<b:x=lerp(1250,770,eio(f_(t,p4('z1','went')-.05,.8)));y=985-abs(math.sin((t-a)*7))*70*(1-f_(t,p4('z1','went')+.8,.2))
    else:x=770;y=985-bote(t,b,190,.5)-bote(t,n,130,.45)
    ball(c,'gb',x,y,185,t,'cansado' if t<b else 'guau' if t<n else 'grito',0 if t<n else .8*math.exp(-(t-n)*2),0,(.3,-.3) if t<b else (.7,-.4),(6*math.sin(t*5)) if not dor else -14+3*math.sin(t*2),apl(t,b+.5,.25),(),1,suelo=985)
    c.restore()
    if t>=b:c.drawRect(skia.Rect.MakeWH(W,H),pt('#ffcf80',.22));rayos(c,1230,330,t,'#fff0b8',.55,9,1700)
    if dor:
        for i in range(3):u=((t*.8+i*.33)%1);texto(c,'Z',900+110*u+i*14,520-230*u,'A',70+50*u,'#dfeaff',math.sin(math.pi*u),borde=TIN)
    cartel(c,'1752',290,150,170,f_(t,p4('z1','fifty')-.05,.25)*(t<b),AM);x0,y0=1420,520
    if t<b:ficha(c,x0,y0,430,'SEPTEMBER','2',f_(t,bed-.05,.3),'#c8102e',1,2*math.sin(t*2.2))
    else:   # vuelan once hojas
        ficha(c,x0,y0,430*(1+.16*math.exp(-max(0,t-n)*7)*(t>n)),'SEPTEMBER','14' if t>=n else str(3+int(cl((t-b)/(n-b))*10.99)),1,'#c8102e',1,-3)
        for i in range(11):
            u=t-b-i*(n-b)/11
            if 0<u<1.1:ficha(c,x0-60*i%130+(90+(i*173)%620)*u*(1 if i%4 else -.35),y0-(520+(i*97)%300)*u+1150*u*u,330*(1-.25*u),'SEPTEMBER',str(3+i),1,'#c8102e',cl(1.9-2.2*u),(-1)**i*330*u)
        cartel(c,'11 DAYS: GONE',620,190,140,f_(t,n+.1,.25),AM,1,-4)
    destello(c,W,H,t-b,.2,a=.85)
def z_sto(c,t):
    a=t4('z2')-.06;n=p4('z2','thirtieth')-.06;cam=golpe_cam(camz((960,560,1.22),(960,560,1.04),t,a,a+.6),t,[(n,24)]);plato(c,'sto',cam);c.save();cam.aplica(c);ball(c,'se',570,975-bote(t,n,150)-bote(t,a+.1,110),200,t,'orgullo' if t<n else 'risa',0,0,(.6,-.3),5*math.sin(t*4),apl(t,n+.42,.2)+apl(t,a+.52,.16),(),2,suelo=975)
    for i,(cc,x) in enumerate((('no',1010),('fi',1720))):ball(c,cc,x,905,86,t,'guau',0,0,(-.6 if x<1200 else -.5,-.3),0,0,(),i+5)
    c.restore();nieve(c,t,150);ficha(c,1370,470,470*(1+.18*math.exp(-max(0,t-n)*7)*(t>n)),'FEBRUARY','30' if t>n else str(1+int(cl((t-p4('z2','february')+.1)/(n-p4('z2','february')+.1))*28.9)),f_(t,p4('z2','once')-.1,.3),'#0a5fb4',1,3*math.sin(t*2));cartel(c,'1712',300,150,170,f_(t,p4('z2','sweden'),.25),AM);destello(c,W,H,t-a,.14,a=.7);destello(c,W,H,t-n,.14,a=.5)
def z_yo(c,t):
    a=t4('z3')-.05;u=p4('z3','laughing')-.05;cam=golpe_cam(camz((960,560,1.05),(960,620,1.42,.15),t,a,a+.7),t,[(u,16)]);plato(c,'fie',cam);c.save();cam.aplica(c);enc=eo(f_(t,u,.4))
    for i,(cc,x,y,r) in enumerate((('gb',420,930,150),('se',1500,930,150),('us',160,900,100),('fr',1750,900,100))):ball(c,cc,x+(-40 if x<960 else 40)*enc,y,r*(1-.16*enc),t,'susto' if t>u else 'guau',0,0,(.6 if x<960 else -.6,.25*enc),0,.18*enc,(),i,suelo=y)
    habla(c,'IN','in',960,985,240,t,'enfado' if t<u+.15 else 'risa',('guirnalda',),(.5*math.sin(t*6),0),0,sal=(a+.05,u+.2));c.restore();destello(c,W,H,t-a,.12,a=.6)
# ---------- reparto
E1=[(t4('y1a')-9,y_cuenta),(t4('y2')-.05,y_fiesta),(t4('y5')-.05,y_cartel),(t4('y6')-.05,y_mapa),(t4('y10')-.06,y_raro),(t4('y11')-.05,y_yo),(t4('y12')-.05,y_enlace)]
E2=[(0,z_lon),(t4('z2')-.06,z_sto),(t4('z3')-.05,z_yo)]
def barrido4(c,f,A,B):
    """barrido rápido entre dos dibujos"""
    x=1920*eio(f)
    c.save();c.translate(-x,0);c.save();c.clipRect(skia.Rect.MakeWH(1920,1080));A(c);c.restore();c.translate(1920,0);c.save();c.clipRect(skia.Rect.MakeWH(1920,1080));B(c);c.restore();c.restore()
    for i,(y,z,w,q) in enumerate(alea(22,4,71)):c.drawRect(skia.Rect.MakeXYWH(1920*(1-f*1.6)+z*900,y*1080,500+600*w,2+5*q),pt('#ffffff',.35*math.sin(math.pi*f)))
def viejo(o):
    def d(c):cuadro(c,o)
    return d
_kf=[x for x in _OK if x[0]>444.6][0];_KF=[[442,20,14,215,0,0],[443.5,55,20,205,0,0],list(_kf[:6])]+[x for x in _OK if x[0]>_kf[0]]
def fin4(o):
    """vuelta al globo del final: entra desde lejos y acaba en la misma cámara de siempre"""
    def d(c):
        MP.K[:]=_KF
        try:TNOW[0]=o;mundo(c,o,'m_fin')
        finally:MP.K[:]=_OK
    return d
TWF=443.80+S2
def fz(t):
    f=[e for e in E2 if e[0]<=t][-1][1]
    def d(c):
        TNOW[0]=t
        with nuevo():f(c,t)
        vineta(c,W,H,.30)
    return d
TB=.26
def cuadro4(c,t):
    k=int(round(t*60))
    if t-S1<UN:
        TNOW[0]=t;f=[e for e in E1 if e[0]<=t][-1][1]
        if f is y_enlace:f(c,t);return   # usa las frases viejas (nadie habla)
        with nuevo():f(c,t)
        if f not in(y_mapa,):vineta(c,W,H,.30)
    elif k<F1n:cuadro(c,t-S1)
    elif k<F2n:
        a=F1n/60;b=TWF
        if t>=b:fin4(t-S2)(c)
        elif t<a+TB:barrido4(c,(t-a+1/60)/TB,viejo(t-S1),fz(t))
        elif t>=b-TB:barrido4(c,(t-b+TB+1/60)/TB,fz(t),fin4(t-S2))
        else:fz(t)(c)
    else:cuadro(c,t-S2)
