from esc import *
from esc import _n
import eng as EN
# ================= MAPA: una sola cámara para todo el vídeo
M_=[None]
def MP():
    if M_[0] is None:M_[0]=Mapa(W,H)
    return M_[0]
S0=dict(SC)
def sc(n):return S0[n]
def fin_sc(n):
    k=[s for s,_ in SC].index(n);return SC[k+1][1] if k+1<len(SC) else FIN
TR=.42   # media transición
def Z(iso,w,dx=0,dy=0):lo,la,_=CEN[iso];return [lo+dx,la+dy,w,0,0]
K=[]
def ir(t,d,z,m=''):
    """llegar a z en t+d saliendo en t"""
    if K and t>K[-1][0]+.02:K.append([t]+K[-1][1:6])
    K.append([t+d]+z+([m] if m else []))
def deriva(t,f):
    k=K[-1];K.append([t,k[1],k[2],k[3]*f,k[4],k[5],'l'])
def entra(n,iso,w):
    """acercamiento final antes de pasar al escenario n; se queda ahí durante el escenario"""
    s=sc(n);ir(s-.75,.75+TR,Z(iso,w))
K.append([0]+[62,24,200,0,0]);deriva(T('h2')-.35,.94)
ir(T('h2')-.35,.6,[82.5,27.2,54,0,0]);ir(T('h4')-.35,.55,[84,25.5,40,0,0]);ir(T('h5')-.35,.5,[92,21,46,0,0]);ir(T('h6')-.5,.7,[116,27,82,0,0]);ir(T('h7')-.1,1.5,[95,20,150,0,0]);deriva(T('i1')-.35,.97)
ir(T('i1')-.35,1.0,[86,21,50,0,0]);deriva(T('i2')-.3,.95);ir(T('i2')-.3,.5,[88,23,30,0,0]);ir(T('i3')-.3,.5,[92.5,21.5,34,0,0]);ir(T('i4')-.3,.5,[84,24.5,34,0,0]);entra('s_in','IN',14)
a=sc('m_et');ir(a+.3,1.9,[42,9,52,0,0]);ir(T('e2')-.2,.5,[40.5,5,34,0,0]);deriva(T('e5')-.1,.9);ir(T('e5')-.1,.4,[40,7.5,26,0,0]);entra('s_et','ET',8)
a=sc('m_jp');ir(a+.3,2.1,[131,36,52,0,0]);ir(T('j2')-.2,.5,[134,36,30,0,0]);ir(T('j4')-.35,.55,[121,35.5,58,0,0]);entra('s_jp','JP',4.5)
a=sc('m_tw');ir(a+.3,1.5,[124,25,40,0,0]);ir(T('t1')+3.2,.8,[121.5,21,24,0,0]);entra('s_tw','TW',1.7)
a=sc('m_kp');ir(a+.3,1.3,[127.5,37.5,26,0,0]);deriva(fin_sc('m_kp')-.1,.80)
ir(fin_sc('m_kp')-.1,1.9,[51,33,54,0,0]);ir(T('r2')-.25,.5,[46,35,46,0,0]);ir(T('r4')-.1,.6,[54,31.5,40,0,0]);entra('s_ir','IR',10)
a=sc('m_sa');ir(a+.3,1.3,[49,27,44,0,0]);ir(T('a2')-.25,.6,[47,23.5,36,0,0]);deriva(fin_sc('m_sa')-.1,.86)
ir(fin_sc('m_sa')-.1,1.6,[82,26,44,0,0]);ir(T('n2')-.2,.6,[83,26,28,0,0]);ir(T('n3')-.2,.4,[84,27.8,19,0,0]);ir(T('n4')-.1,1.2,[84.1,28.0,13.5,0,0]);deriva(T('n5')-1.6,.84);entra('s_np','NP',3.6)
a=sc('m_th');ir(a+.3,1.7,[100,17,38,0,0]);ir(T('b2')-.2,.4,[101,17,26,0,0]);deriva(T('b5')-1.6,.93);entra('s_th','TH',5)
a=sc('m_il');ir(a+.3,1.7,[33,29,24,0,0]);ir(T('l3')-.25,.4,[33.4,30.2,14,0,0]);entra('s_il','IL',2.4)
a=sc('m_fin');ir(a+.3,1.7,[87,23,130,0,0]);deriva(FIN+1,.97)
ANIOS=dict(IN='1948',ET='2019',JP='9',TW='116',IR='1405',SA='1448',NP='2083',TH='2570',IL='5787',BD='1433',MM='1388')
# desde cuándo está encendido cada país en el mapa
ON=dict(IN=T('h2')-.25,NP=T('h4')-.25,TH=T('h5')-.2,JP=T('h6')-.2,BD=T('i2')-.3,MM=T('i3')-.3,ET=T('e1')+.7,KE=T('e2')-.35,KR=T('j2')-.3,CN=T('j4')-.3,TW=T('t1')+1.4,PH=T('t2')-.3,KP=T('t7')+.1,IR=T('r1')+1.0,TR=T('r2')-.3,SA=T('a1')+.6,LA=T('b2')-.3,EG=T('l2')-.3,IL=T('l1')+1.3)
OFF=dict(BD=sc('m_et'),MM=sc('m_et'),KE=sc('m_jp'),KR=sc('m_tw'),CN=sc('m_tw'),PH=sc('m_kp'),KP=sc('m_ir')+1.2,TR=sc('m_sa'),LA=sc('m_il'),EG=sc('m_fin'))
ON2=dict(IN=T('n2')-.3,MM=T('b4')-.3)
EXP={  # (desde, gesto)
 'IN':[(0,'enfado'),(T('h3'),'listo'),(T('h4'),'guau'),(T('h7'),'feliz'),(T('i2'),'guau'),(T('i4'),'orgullo'),(sc('s_in'),'feliz'),(T('n2'),'guau'),(T('n3'),'triste'),(sc('s_np'),'feliz')],
 'NP':[(0,'guau'),(T('h5'),'listo'),(T('h7'),'feliz'),(T('i4'),'risa'),(sc('m_et'),'feliz'),(T('n3'),'listo')],'TH':[(0,'listo'),(T('h7'),'feliz'),(T('b3'),'listo'),(T('b4'),'orgullo')],'JP':[(0,'feliz'),(T('j3'),'listo'),(T('j4'),'cansado'),(sc('s_jp'),'feliz')],
 'BD':[(0,'grito'),(T('i3'),'guau')],'MM':[(0,'cansado'),(T('b4'),'enfado')],'ET':[(0,'feliz'),(T('e2'),'guau'),(T('e3'),'listo'),(T('e4'),'guau'),(T('e5'),'grito'),(sc('s_et'),'feliz')],
 'KE':[(0,'risa'),(T('e3'),'guau'),(T('e4'),'listo'),(T('e5'),'risa')],'KR':[(0,'guau'),(T('j3'),'enfado'),(T('j4'),'risa')],'CN':[(0,'orgullo')],'TW':[(0,'feliz'),(T('t2'),'orgullo')],'PH':[(0,'guau')],'KP':[(0,'listo')],
 'IR':[(0,'orgullo'),(T('r2'),'feliz'),(T('r3'),'listo')],'TR':[(0,'guau'),(T('r3'),'guau')],'SA':[(0,'feliz'),(T('a3'),'listo')],'LA':[(0,'guau'),(T('b3'),'susto')],'EG':[(0,'orgullo'),(T('l3'),'guau'),(T('l4'),'susto')],'IL':[(0,'listo')]}
def gesto(iso,t):
    e='feliz'
    for a,g in EXP.get(iso,()):
        if t>=a:e=g
    return e
ORD=['CN','IN','SA','IR','ET','KE','EG','TR','MM','TH','KP','KR','JP','PH','LA','BD','NP','TW','IL']
def encendido(iso,t):
    a=ON[iso];b=OFF.get(iso,1e9)
    if a<=t<b+.4:return a,min(1,(b+.4-t)/.4)
    if iso in ON2 and t>=ON2[iso] and iso in OFF:return ON2[iso],min(1,(sc('m_il')+.4-t)/.4) if t<sc('m_il')+.4 else 0
    return a,0
_BD=[None]
def bordes(c,v,a=.5):pass
CARA_ORD=['calma','feliz','listo','feliz']
def vecinos(c,v,t,act):
    """los demás países también tienen ojos y viven"""
    for i,(iso,F) in enumerate(MP().V):
        if iso in act or F['im'] is None or iso in CEN and iso in act:continue
        x,y=v.xy(*F['c']);R=min(F['r']*v.s*.62,78)
        if R<15 or not(20<x<W-20 and 20<y<H-20):continue
        s=i*1.7;a=cl((R-15)/6)*.92;c.save()
        if a<1:c.saveLayerAlpha(skia.Rect.MakeXYWH(x-R*1.3,y-R*1.3,R*2.6,R*2.6),int(a*255))
        c.translate(x+R*.05*math.sin(t*1.3+s),y-abs(math.sin(t*(1.6+i%3*.4)+s))*R*.07);c.rotate(4*math.sin(t*(1+i%4*.25)+s));ojos(c,R*.86,t,CARA_ORD[i%4],0,0,(.5*math.sin(t*.7+s),.2),sem=s,cejas=i%3==0);c.restore()
        if a<1:c.restore()
def vista(t):
    lo,la,w,ti,ro=camara(K,t);return Vista(W,H,lo+.004*w*math.sin(t*.55),la+.003*w*math.sin(t*.7),w,ti,ro+.35*math.sin(t*.4))
def etiq2(c,v,iso,s,f,tam=54,col_=AM,dy=0):
    """año pegado bajo la cara del país; nunca más pequeño que un mínimo legible"""
    if f<=0:return
    lo,la,r=CEN[iso];x,y=v.xy(lo,la)
    if not(-80<x<W+80 and -60<y<H+60):return
    R=(v.xy(lo+r,la)[0]-x)*1.55;cartel(c,s,x,y+(max(R,40)*1.18+tam*.55 if iso!='NP' else -max(R,30)*1.25-tam*.62)+dy,tam*1.18,f,col_)
DESV=dict(NP=-95,IL=0)
def m_todo(c,t,limpio=False):
    v=vista(t);MP().fondo(c,v)
    if v.w<11:suelo(c,v,MP(),'prado',.6,t=t,rios=False)
    bordes(c,v,.42)
    vecinos(c,v,t,{i_ for i_ in ORD if encendido(i_,t)[1]>.02})
    ac=max((s for s in SC if s[1]<=t),key=lambda s:s[1])[0]
    for iso in ORD:
        a,al=encendido(iso,t)
        if al<=0:continue
        f=f_(t,a,.35);h,r=voz(iso,t);u=t-a;lev=10*eb(f)+(9 if h>0 or any(l['c']==iso and l['t']<=t<l['t']+l['d'] for l in LN.values()) else 0)
        sal=0
        for l in LN.values():
            if l['c']==iso and l['t']<=t<l['t']+.36 and l['sc'][0]=='m':sal=(t-l['t'])/.36
        pinta_pais(c,v,iso,t,gesto(iso,t),h,r,(0,0) if h else (.45*math.sin(t*.9+CEN[iso][0]),.1),al*f,min(lev,16),True,.6,sal)
        destella=cl(1-u/.4)
        if destella>0:
            c.save();c.concat(v.m);c.drawPath(G_(iso).p(v.s),pt('#ffffff',.7*destella*al));c.restore()
    return v,ac
def reloj_dig(c,x,y,s,f,tam=150):
    if f<=0:return
    c.save()
    if tarjeta2(c,x,y,ancho('00:00:00','A',tam)+90,tam*1.5,f,1,'#0b0f1c','#5be08a'):
        w=ancho('0','A',tam)*1.02;n=len(s);X=-(sum(w if q!=':' else w*.55 for q in s))/2
        for q in s:
            d=w if q!=':' else w*.55;texto(c,q,X+d/2,tam*.36,'A',tam,'#5be08a',1,sombra=False);X+=d
    c.restore()
def et_anios(c,v,t,L,tam=54):
    for iso,ti in L:etiq2(c,v,iso,ANIOS[iso],f_(t,ti),tam)
def m_extra(c,v,t,s):
    q=lambda n:t-sc(n)
    if s=='m_hook':
        g=P('h3','1948');k=T('h2')-.3
        if t<g+.62:   # contador grande
            f=1;y=lerp(540,250,eio(f_(t,k,.5)));z=lerp(1.6,1,eio(f_(t,k,.5)));val=2027 if t<g-.45 else lerp(2027,1948,eio(f_(t,g-.45,.75)));u=f_(t,g+.35,.27);sh=12*math.exp(-(t-k)*7)*math.sin(t*70) if t>k else 0
            tam=230;w=ancho('0','A',tam)*1.05;c.save();c.translate(960+sh,y);c.scale(z*(1-u),z*(1-u));R=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w*2-45,-tam*.72,w*4+90,tam*1.44),44,44);c.save();c.translate(6,14);c.drawRRect(R,pt('#0a121e',.38));c.restore();c.drawRRect(R,pt(INK,w=22));c.drawRRect(R,pt('#1b2b57'));c.drawRRect(R,pt(AM if t>g-.3 else CRE,w=9));c.save();c.clipRRect(R)
            for i in range(4):
                e=10**(3-i);r_=(val%e)/e;fr=math.floor(val/e)%10+(max(0,(r_-(1-1/e))*e) if e>1 else val%1);kk=math.floor(fr);uu=fr-kk
                for j,o in((kk,-uu),(kk+1,1-uu)):
                    if abs(o)<.99:texto(c,str(j%10),(i-1.5)*w,tam*.36+o*tam*1.4,'A',tam,AM if t>g-.3 else BL,1,sombra=False)
            c.restore();c.restore()
        et_anios(c,v,t,[('IN',g+.35),('NP',P('h4','2083')),('TH',P('h5','2570')),('JP',P('h6','nine'))],72 if t<T('h7')-.1 else 72)
        if t>T('h7'):
            for w_,s_,x in(('planet','SAME PLANET',480),('day','SAME DAY',1440)):cartel(c,s_,x,150,96,f_(t,P('h7',w_)-.05),BL)
            for i in range(3):
                cc=[(300,900),(960,960),(1620,900)][i];cartel(c,'?',cc[0],cc[1],170,f_(t,P('h7','why')+i*.12),AM,1,12*math.sin(t*4+i*2))
    elif s=='m_in':
        et_anios(c,v,t,[('IN',0),('NP',0),('TH',0),('BD',P('i2','1433')),('MM',P('i3','1388'))],54)
        a=P('i1','gazette')-.25;b=T('i2')-.35
        if a<t<b+.3:
            f=f_(t,a)*(1-ei(f_(t,b,.3)));c.save()
            if tarjeta2(c,1430,560,680,760,max(.001,f),1,'#fff6dc','#8a7a5a'):
                texto(c,'OFFICIAL GAZETTE',0,-285,'M9',50,'#15202e',1,sombra=False);c.drawLine(-290,-255,290,-255,pt('#15202e',w=5))
                for i in range(7):c.drawRect(skia.Rect.MakeXYWH(-290,150+i*28,[580,560,580,520,575,580,340][i],10),pt('#cfc7b4'))
                for n_,y0,s1,s2,ti,cc in((0,-170,'JANUARY 1','2027',P('i1','two')-.1,'#2a7de1'),(1,10,'PAUSHA 11','1948',P('i1','this')-.1,'#e2612d')):
                    z=f_(t,ti)
                    if z>0:
                        e=eb(z);c.save();c.translate(0,y0);c.scale(e,e);c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-290,-70,580,150),18,18),pt(cc,.13));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-290,-70,580,150),18,18),pt(cc,w=5));texto(c,s1,-262,22,'M9',42,'#15202e',1,'l',sombra=False);texto(c,s2,262,42,'A',112,cc,1,'r',sombra=False);c.restore()
            c.restore()
    elif s=='m_et':
        et_anios(c,v,t,[('ET',P('e3','2019'))],80)
        if t<T('e2')-.2:cartel(c,'7 YEARS LATE',960,170,120,f_(t,P('e1','seven')-.1),AM)
        k=dentro(t,T('e4'),T('e5')+.9);
        if k>0:x,y=v.xy(37.9,.7);globo_txt(c,'2020 . . .',x+330,y-60,f_(t,P('e4','2020')-.1)*(t<T('e5')),(-190,60),70)
        if t>T('e5')-.05:cartel(c,'NO SPOILERS!',960,175,130,f_(t,P('e5','no')-.15 if any(_n(w[2])=='no' for w in LN['e5']['w']) else T('e5')+.4),RO,1,-4+2*math.sin(t*30)*cl(1-(t-T('e5'))))
    elif s=='m_jp':
        a=P('j1','nine')-.08;et_anios(c,v,t,[('JP',a)],130)
        if t>T('j2'):
            x,y=v.xy(*CEN['KR'][:2])
            for i in range(3):cartel(c,'?',x-150-i*70,y-90-60*i+10*math.sin(t*6+i),90+20*i,f_(t,T('j2')+.1+i*.13)*(t<T('j3')+.2),AM,1,15*math.sin(t*5+i))
        if t>T('j4')-.2:obj(c,'tetera',560,900,300*eb(f_(t,P('j4','teapot')-.35)),6*math.sin(t*5),1,'b',sombra=.4) if P('j4','teapot')-.35<t else None
    elif s=='m_tw':
        et_anios(c,v,t,[('JP',0)],70);x,y=v.xy(120.95,23.75);cartel(c,'YEAR 116',x+max(230,.9*v.s*2.2),y,92,f_(t,P('t1','one')),AM)
    elif s=='m_kp':
        a=P('t7','birth')-.2;b=P('t7','stopped')-.1;k=P('t7','same')-.1;x,y=v.xy(127,40.1);cartel(c,'116?',1500,330,150,f_(t,k)*(t<a),BL,1,0,'IF IT WERE STILL RUNNING' if 0 else None)
        if t>a:ficha(c,1500,430,330,'1912','YEAR 1',f_(t,a),'#5b6472',1,2*math.sin(t*2))
        sello(c,'STOPPED · OCT 2024',560,880,86,t-b)
    elif s=='m_ir':
        a=P('r1','seconds')-1.1
        if t<T('r2')-.15 and t>a:
            u=max(0,t-a);z=23*3600+54*60+max(0,min(59,40+u*6));z=int(z);reloj_dig(c,960,160,f'{z//3600:02d}:{z//60%60:02d}:{z%60:02d}',f_(t,a))
        if T('r3')<t<T('r4')-.1:reloj_dig(c,1130,150,'23:54:54',f_(t,P('r3','eleven')))
        et_anios(c,v,t,[('IR',P('r4','1405')-.05)],110)
        if t>P('r4','exact')-.2:   # la línea de luz: primavera
            cartel(c,'SPRING = NEW YEAR',960,170,110,f_(t,P('r4','exact')-.1),AM);petalos(c,t,46,('#ffd0dc','#ffb3c7','#ffffff'),110,cl((t-P('r4','exact'))*2))
    elif s=='m_sa':
        et_anios(c,v,t,[('IR',0),('SA',P('a1','1448')-.05)],84)
        if t<T('a2')-.2:cartel(c,'SAME START: 622',480,945,96,f_(t,P('a1','same')-.1),BL)
        a=T('a2')-.1;b=T('a3')-.25
        if a<t<b+.3:   # el año lunar se desliza por las estaciones
            f=eb(f_(t,a+.2))*(1-ei(f_(t,b,.3)));c.save();c.translate(1440,520);c.scale(max(.001,f),max(.001,f));R=300
            for i,(cc,n_) in enumerate((('#6fb7ff','snowflake-1'),('#5bd16a','flowers'),('#ffc93c','sun'),('#e8873a','oak-leaf'))):
                c.drawArc(skia.Rect.MakeXYWH(-R-70,-R-70,2*R+140,2*R+140),-90+i*90+1,88,True,pt(cc));an=math.radians(-45+i*90);ico(c,n_ if n_ in IC() else 'sun',math.cos(an)*(R+22),math.sin(an)*(R+22),76,1,'#ffffff')
            c.drawCircle(0,0,R-26,pt('#1b2b57'));c.drawCircle(0,0,R-26,pt('#ffffff',w=5));gi=-(t-P('a2','eleven'))*26 if t>P('a2','eleven') else 0
            for i in range(12):an=math.radians(gi+i*30-90);luna(c,math.cos(an)*(R-78),math.sin(an)*(R-78),33 if i else 44,(i/12)%1)
            an=math.radians(gi-90);c.drawCircle(math.cos(an)*(R-78),math.sin(an)*(R-78),52,pt(AM,w=7));texto(c,'−11',0,10,'A',120,AM,1,sombra=False);texto(c,'DAYS A YEAR',0,58,'M9',32,'#cfe3ff',1,sombra=False);c.restore()
        if t>T('a3')-.1:ficha(c,1440,430,300,'DEADLINES','2027',f_(t,P('a3','official')-.1),'#2a7de1',1,2*math.sin(t*2));cartel(c,'SINCE NOV 2023',1440,720,72,f_(t,P('a3','2023')),BL)
    elif s=='m_np':
        et_anios(c,v,t,[('IN',0)],70);etiq2(c,v,'NP','2083',f_(t,T('n1')+1.7),110 if t<T('n2') else 100)
        if t<T('n2')-.2:cartel(c,'THE FUTURE',960,170,130,f_(t,P('n1','future')-.1),AM)
        if T('n4')<t:
            for i,(w_,n_,cc) in enumerate((('newspapers','newspaper','#5b6472'),('schools','graduate-cap','#2a7de1'),('taxes','coins','#1fa35b'))):
                f=f_(t,P('n4',w_)-.08);ico(c,n_ if n_ in IC() else 'papers',480+i*480,800,150,f,'#ffffff',4*math.sin(t*3+i),1,cc);cartel(c,'2083',480+i*480,965,70,f,AM)
    elif s=='m_th':
        et_anios(c,v,t,[('NP',0),('IN',0)],60);etiq2(c,v,'TH','2570',f_(t,P('b3','2570')-.05),120)
        if t<T('b2')-.1:
            k=f_(t,P('b1','very')-.2);cartel(c,'EVEN FURTHER',960,170,120,k,AM)
        elif t<T('b3'):cartel(c,'? ? ? ?',480,900,150,f_(t,T('b2')),BL)
    elif s=='m_il':
        x,y=v.xy(*CEN['IL'][:2]);cartel(c,'5787',x-270,y-110,150,f_(t,P('l3','5787')-.05),AM)
        if t<T('l2')-.1:cartel(c,'THE BIGGEST NUMBER',960,170,115,f_(t,P('l1','biggest')-.1),AM)
        if T('l2')<t<T('l3'):
            x,y=v.xy(29.6,26.4)
            for i in range(3):ico(c,'great-pyramid' if 'great-pyramid' in IC() else 'pyramid' if 'pyramid' in IC() else 'papers',600+i*150,985-abs(math.sin(t*5+i))*22,120,f_(t,P('l2','pyramids')-.1+i*.1),AM)
    elif s=='m_fin':
        L=[('IN','1948',0),('ET','2019',0),('JP','nine',0),('TW','116',0),('IR','1405',0),('NP','2083',0),('TH','2570',0),('IL','5787',0)];W_=[w for w in LN['f1']['w']]
        L.append(('SA','1448',0));PF_=PF+[PF[-1]+.55]
        q3=T('f3')-.15;q2=T('f2')-.15
        for i,(iso,w_,k) in enumerate(L):
            ti=PF_[i];f=f_(t,ti,.3)
            if f<=0:continue
            lo,la,r=CEN[iso];x,y=v.xy(lo,la);ox,oy={'IN':(0,95),'ET':(0,105),'JP':(-10,105),'TW':(110,55),'IR':(-10,95),'NP':(20,-95),'TH':(30,110),'IL':(-20,-75),'SA':(-20,88)}[iso]
            s_=ANIOS[iso]
            if iso=='SA' and q2-.1<t<q3+.2:continue
            if t>q3:s_=str(int((int(s_)+abs(math.sin(i*7))*9000+(t-q3)*4300*(1+i%3*.3))%10000))
            cartel(c,s_,x+ox,y+oy,84*(1+.30*math.exp(-(t-ti)*6)),f,AM)
        if q2<t:
            f=eo(f_(t,q2,.4))*(1-ei(f_(t,q3-.05,.3)))
            if f>0:
                y=lerp(1400,800,f);c.drawCircle(300,y,250,pt('#7fc8ff',.35,blur=50));G=GT();G.X=300;G.Yc=y;G.lon=20+22*math.sin((t-q2)*.9);c.save();p=skia.Path();p.addCircle(300,y,214);c.clipPath(p,skia.ClipOp.kIntersect,True);G.fondo(c);c.restore();h,r=voz('TI',t);c.save();c.translate(300,y);ojos(c,200,t,'cansado' if t<P('f2','stopped') else 'risa',h,r,(.3,-.2),sem=3);c.restore();cartel(c,'4,500,000,000',1000,905,120,f_(t,P('f2','four' if any(_n(w[2])=='four' for w in W2) else '4')),BL)
        if t>q3:cartel(c,'YOUR YEAR 1?',960,175,170,f_(t,P('f3','what')-.2),BL)
_gt=[None]
def GT():
    if _gt[0] is None:_gt[0]=Globo(W,H,0,12,214)
    return _gt[0]
W2=LN['f2']['w']
# instante de cada año en f1
def _pf():
    r=[];j=0;W_=LN['f1']['w'];k=['1948','2019',('nine','9'),('116','one'),'1405','2083','2570','5787']
    for q in k:
        q=(q,) if isinstance(q,str) else q
        while j<len(W_) and not any(_n(W_[j][2]).startswith(z) for z in q):j+=1
        if j>=len(W_):print('f1 falta',q,[w[2] for w in W_]);r.append(T('f1')+LN['f1']['d']*(len(r)+1)/9);j=0;continue
        r.append(T('f1')+W_[j][0]-.05);j+=1
    return r
PF=_pf()
# ================= marcador
MARC=[('m_in','IN',1948),('s_in','IN',1948),('m_et',None,0),('s_et','ET',2019),('s_jp','JP',9),('s_tw','TW',116),('s_ir','IR',1405),('m_sa',None,0),('s_np','NP',2083),('s_th','TH',2570),('s_il','IL',5787)]
def hud(c,t,s):
    m={a:(b,v) for a,b,v in MARC}
    if s in m and m[s][0]:
        iso,val=m[s];a=sc(s);f=min(f_(t,a+.45,.45),1-ei(f_(t,fin_sc(s)-.45,.3)))
        if s=='m_in':f=min(f_(t,T('i1')+.3),1-f_(t,fin_sc(s)-.4,.2)) if 0 else 0
        V=lerp(2027,val,eio(f_(t,a+.8,.9)))
        if s=='s_jp':
            r=P('j5','back')
            if t<T('j6')-.2:V=lerp(2027,31,eio(f_(t,a+.6,.7))) if t<r else lerp(31,1,eio(f_(t,r,.45)))
            else:V=lerp(1,9,eio(f_(t,T('j6')-.2,.5)))
        anio(c,iso.lower(),V,t,f,golpe=math.exp(-max(0,t-a-1.7)*6) if t>a+1.7 else 0);ref2027(c,t,f)
# ================= director
def cuadro(c,t):
    i=max(k for k,(s,a) in enumerate(SC) if a<=t);s,a=SC[i];b=SC[i+1][1] if i+1<len(SC) else FIN+9;sig=SC[i+1][0] if i+1<len(SC) else None
    def mapa_(q):
        v,_=m_todo(c,t);m_extra(c,v,t,q);return v
    # entrada al escenario: el país se abre como ventana, del instante a-TR..a+TR
    def ventana(esc_n,iso,f):
        v=vista(t);lo,la,r=CEN[iso];x,y=v.xy(lo,la);R=max(6,(v.xy(lo+r,la)[0]-x)*.75);p=senda_pais(v,iso);k=math.exp(math.log(max(1.02,1500/R))*ei(f)) if f>0 else 1;m=skia.Matrix();m.setTranslate(-x,-y);m.postScale(k,k);m.postTranslate(lerp(x,960,f),lerp(y,540,f));q=skia.Path();p.transform(m,q);c.save();c.clipPath(q,skia.ClipOp.kIntersect,True);ESC[esc_n](c,t);c.restore();c.drawPath(q,pt('#ffffff',.95*(1-f*.5),w=7))
    if s[0]=='s':
        iso={'s_in':'IN','s_et':'ET','s_jp':'JP','s_tw':'TW','s_ir':'IR','s_np':'NP','s_th':'TH','s_il':'IL'}[s]
        if t<a+TR:mapa_(SC[i-1][0]);ventana(s,iso,(t-a+TR)/(2*TR))
        elif t>b-TR:m_todo(c,t);ventana(s,iso,1-(t-b+TR)/(2*TR))
        else:ESC[s](c,t)
        hud(c,t,s)
    else:
        mapa_(s)
        if sig and sig[0]=='s' and t>b-TR:ventana(sig,{'s_in':'IN','s_et':'ET','s_jp':'JP','s_tw':'TW','s_ir':'IR','s_np':'NP','s_th':'TH','s_il':'IL'}[sig],(t-b+TR)/(2*TR))
        elif i and SC[i-1][0][0]=='s' and t<a+TR:ps=SC[i-1][0];ventana(ps,{'s_in':'IN','s_et':'ET','s_jp':'JP','s_tw':'TW','s_ir':'IR','s_np':'NP','s_th':'TH','s_il':'IL'}[ps],1-(t-a+TR)/(2*TR))
    if t>FIN-.35:c.drawRect(skia.Rect.MakeWH(W,H),pt('#000000',cl((t-FIN+.35)/.35)))
    vineta(c,W,H,.32 if s[0]=="s" else .20)
