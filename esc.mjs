import * as E from './eng.mjs';
const{c,W,H,k,V,set,mv,face,item,hold,fx,shk,pun,fla,sfx,say,SLOW,CONQ,IMP,cl,mix,ss,hs,EA,TAU,INK,pose,mano}=E;
await E.carga();
const Q={};export const DUR=2728;export const HITS=[];const hit=(t,q)=>HITS.push([+t.toFixed(3),q]);
const IDS=['fr','es','gb','de','at'];
// ---------- ayudas de movimiento
function cae(id,x,y,t,o={}){const d=o.d||.3;set(id,t-d,{a:1,x:o.x0??x,y,h:o.h||900,sx:.86,sy:1.16});mv(id,t-d,t,{h:0,x},'in2');mv(id,t,t+.05,{sx:1.24,sy:.74},'out');mv(id,t+.05,t+.2,{sx:.94,sy:1.08});mv(id,t+.2,t+.32,{sx:1,sy:1});fx(t,'polvo',x,y+88,{s:o.s||1.1,n:12});shk(t,o.k||13,.3);sfx(t,'thud',o.g||0)}
function salta(id,t0,t1,x,y,h=90){const m=(t0+t1)/2;mv(id,t0,t1,{x,y},'lin');mv(id,t0,m,{h,sx:.93,sy:1.08},'out');mv(id,m,t1,{h:0},'in2');mv(id,m,t1-.02,{sx:1,sy:1});mv(id,t1,t1+.05,{sx:1.13,sy:.87},'out');mv(id,t1+.05,t1+.15,{sx:1,sy:1})}
function bote(id,t,h=30){salta(id,t-.13,t+.1,V(id,'x',t),V(id,'y',t),h)}
const ARR={L:{up:[-48,38],down:[-148,-218]},R:{up:[48,-38],down:[148,218]}};
const cerca=(a,b)=>a+Math.round((b-a)/360)*360;
// choque de espadas: L a la izquierda, R a la derecha, contacto EXACTO en t
function choca(t,L,R,x,y,o={}){const pos=o.pos||'up',s=o.s||1,w=o.w||.16,rl=V(L,'r',t)/100,rr=V(R,'r',t)/100,D=1.1;for(const[id,sd,q]of[[L,-1,rl],[R,1,rr]]){const A=ARR[sd<0?'L':'R'][pos],cur=V(id,'sw',t-w),a0=cerca(A[0],cur),a1=a0+(A[1]-A[0]);const t0=t-w-(o.pre||0);
  mv(id,t0,t-w*.42,{x:x+sd*(D+.62*s**.5)*100*q,y,sw:a0,rot:sd*13,sx:.95,sy:1.06,h:0},'out');mv(id,t-w*.42,t,{x:x+sd*D*100*q,sw:a1,rot:-sd*11,sx:1.13,sy:.94},'in');const p=o.par??.05;mv(id,t+p,t+p+.09,{x:x+sd*(D+.3*s**.5)*100*q,rot:sd*6,sx:1,sy:1,sw:a1-(A[1]-A[0])*.25},'out')}
 const Y=y+(pos=='up'?-118:112)*(rl+rr)/2;fx(t,'choque',x,Y,{s});fx(t,'polvo',x,y+88,{s:.8*s,n:8,capa:'suelo'});shk(t,16*s,.24);pun(t,.035*s);sfx(t,s>1.25?'clang3':pos=='up'?'clang1':'clang2',s>1.25?1:0);hit(t,`choque ${L}-${R}${s>1.25?' fuerte':''}`);sfx(t-.09,'zas',-9)}
// golpe simple: gira la espada de a0 a a1 con contacto en t
function tajo(id,t,a0,a1,o={}){const w=o.w||.18;const cur=V(id,'sw',t-w);a0=cerca(a0,cur);const d=o.d||0;a1=a0+(((a1-a0)%360+540)%360-180)+d*360;mv(id,t-w,t-w*.42,{sw:a0},'out');mv(id,t-w*.42,t,{sw:a1},'in');mv(id,t+.05,t+.2,{sw:a1+(a1-a0)*.16},'out');sfx(t-.08,'zas',-5)}
function lanza(id,t,vx,vy,o={}){face(id,t,'x');mv(id,t+(o.par??.06),t+(o.d||.7),{x:V(id,'x',t)+vx,y:V(id,'y',t)+vy,rot:V(id,'rot',t)+(vx>0?1:-1)*(o.g||760)},'lin');mv(id,t+(o.d||.7),t+(o.d||.7)+.03,{a:0});const n=9;for(let i=1;i<n;i++){const u=i/n,T=t+.06+u*((o.d||.7)-.06);fx(T,'polvo',V(id,'x',T),V(id,'y',T)-V(id,'h',T),{s:.75,n:3})}const T=t+(o.d||.7);fx(T,'estrella',V(id,'x',T-.01),V(id,'y',T-.01),{s:1.2});sfx(T,'ting',-6)}
const camm=(t0,t1,x,y,z,rot=0,e='io')=>mv('cam',t0,t1,{x,y,z,rot},e);
// =================== 1. EL DESAYUNO
set('cam',0,{x:-40,y:20,z:2.05,rot:0});
set('fr',0,{a:1,x:-40,y:40,r:100,ha:112,hd:1.12,ir:-20});hold('fr',0,'cro0');face('fr',0,'happy');
const muerde=(t,i)=>{mv('fr',t-.13,t-.02,{ha:98,hd:.42,ir:-8,rot:-5},'io');mv('fr',t+.03,t+.15,{ha:112,hd:1.12,ir:-20,rot:3},'out');hold('fr',t,'cro'+i);fx(t,'trozos',10,45,{s:.4,n:9,cols:['#ffd98a','#e8993a','#c47428']});sfx(t,'cronch');mv('fr',t+.15,t+.22,{rot:0});hit(t,'mordisco')};
muerde(k(-139),1);camm(0,1.0,-30,20,1.9);say(.5,1.0,'MMM...','fr');muerde(k(-137),2);say(1.0,1.78,'CROISSANT!','fr',{z:88});
cae('at',235,60,k(-135),{h:1000});E.sombrero('at',0,'tirol');hold('at',0,'dob');set('at',0,{f:-1,sw:28});face('at',0,'smug');hit(k(-135),'cae Austria');camm(1.12,1.36,85,0,1.52,0,'out');
face('fr',1.42,'smug');set('fr',1.42,{lx:1});mv('at',1.5,1.8,{sw:-10});say(k(-133),2.44,'HEY, FRANCE!','at',{z:70});bote('at',k(-133),36);face('at',2.45,'ang');say(k(-130),3.4,"THAT'S AUSTRIAN!",'at',{z:78});mv('at',2.4,k(-130),{sw:-46,rot:-8},'back');mv('at',3.2,3.45,{sw:24,rot:0});hit(k(-130),'Austria señala');
face('fr',k(-126),'ang');bote('fr',k(-126),50);say(k(-126),4.12,"IT'S MY BREAKFAST!",'fr',{z:78});hit(k(-126),'Francia salta');
// llegan los otros
camm(3.45,3.95,-50,30,1.14,0,'out');E.sombrero('es',0,'rosa');E.sombrero('gb',0,'copa');
hold('es',0,'esp');hold('gb',0,'sab');hold('de',0,'zwe');set('es',0,{f:-1,sw:-25});set('gb',0,{f:-1,sw:-30});set('de',0,{f:1,sw:25});for(const i of['es','gb','de'])face(i,0,'ang');
cae('es',-305,330,k(-125),{k:18});cae('gb',-290,-270,k(-124),{k:20});cae('de',215,-300,k(-123),{k:24,s:1.4});['cae España','cae Reino Unido','cae Alemania'].forEach((q,i)=>hit(k(-125+i),q));
face('fr',3.72,'shock');hold('fr',k(-124),null);
// el cruasan sale volando
const CR={t0:k(-124),t1:k(-122),x0:60,y0:60,x1:75,y1:205};
say(4.45,5.28,'MY CROISSANT!','fr',{z:82,dy:1.35});face('fr',k(-122),'shock');set('fr',4.4,{ly:.9,lx:.5});hit(k(-122),'cruasán al suelo');fx(k(-122),'polvo',75,235,{s:.5,n:6});sfx(k(-122),'pop');
face('at',5.2,'smug');say(k(-118),6.25,"WE'RE TAKING IT BACK!",'at',{z:66});camm(5.0,5.35,95,70,1.55,0,'io');bote('at',k(-118),30);
mv('at',6.18,6.32,{sx:1.15,sy:.82});mv('at',6.32,6.44,{h:230,x:85,y:165,sx:.9,sy:1.12},'out');mv('at',6.44,k(-113),{h:0},'in');mv('at',k(-113),6.57,{sx:1.32,sy:.66},'out');mv('at',6.57,6.75,{sx:1,sy:1});
fx(k(-113),'choque',85,255,{s:1.1});fx(k(-113),'trozos',85,240,{s:.8,n:16,cols:['#ffd98a','#e8993a','#c47428']});fx(k(-113),'polvo',85,255,{s:1.4,n:14});shk(k(-113),30,.4);pun(k(-113),.07);sfx(k(-113),'aplasta',2);hit(k(-113),'Austria aplasta el cruasán');
mv('at',6.86,7.05,{x:268,y:60},'io');say(k(-111),7.62,'IT WAS STILL WARM...','fr',{z:66});face('fr',6.6,'sad');camm(6.7,7.0,0,80,1.75);set('fr',6.6,{lx:.6,ly:1});
// reclaman las tierras
camm(7.45,k(-108),-45,20,1.1,0,'out');say(k(-108),8.72,'AND WE WANT\nYOUR LAND!','gb',{z:72,dx:60});
for(const[i,a]of[['gb',130],['es',40],['de',215],['at',-52]]){tajo(i,k(-108),V(i,'sw',7.4),a,{w:.2});}mv('de',7.46,k(-108),{f:-1});mv('gb',7.46,k(-108),{f:1});mv('es',7.46,k(-108),{f:1});shk(k(-108),14,.3);hit(k(-108),'las 4 espadas apuntan');sfx(k(-108),'desenv',2);
set('fr',7.7,{lx:0,ly:0});face('fr',8.2,'closed');
hold('fr',k(-103)-.02,'rap');set('fr',k(-103)-.02,{sw:200,wl:.2,f:1});mv('fr',k(-103)-.02,k(-103)+.1,{wl:1},'out');mv('fr',k(-103),k(-101),{sw:-20+720},'io');face('fr',k(-103),'ang');sfx(k(-103),'desenv');hit(k(-103),'Francia desenvaina');
camm(8.7,k(-101),-40,50,1.6,0,'io');bote('fr',k(-101),70);fx(k(-101),'polvo',-40,130,{s:1.5,n:14});fx(k(-101),'onda',-40,130,{r:300,d:.4,capa:'suelo'});shk(k(-101),22,.35);pun(k(-101),.08);say(k(-101),k(-100)-.02+.12,'NON!','fr',{z:120});sfx(k(-101),'pisa',2);hit(k(-101),'NON!');
mv('fr',9.5,9.68,{sw:700-35+70},'back');say(9.72,10.36,'EN GARDE!','fr',{z:92});for(const i of['es','gb','de','at'])face(i,k(-101),'shock');for(const i of['es','gb','de','at'])face(i,9.8,'ang');
// =================== 2. UNO CONTRA CUATRO
set('es',10.1,{f:1});camm(10.05,10.45,-150,190,1.45,-3,'io');choca(k(-96),'es','fr',-165,235,{s:1.05,pre:.12});
mv('gb',10.5,10.6,{f:1});camm(10.62,10.95,-140,-120,1.45,3,'io');choca(k(-94),'gb','fr',-150,-150,{s:1.05,pre:.16});salta('es',10.7,10.95,-300,300,40);
set('fr',11.05,{f:1});camm(11.05,11.42,75,-190,1.45,-3,'io');choca(k(-92),'fr','de',70,-210,{s:1.2,pre:.14,pos:'down'});
// giro que barre a los cuatro
camm(11.55,11.85,-30,30,1.18,0,'out');mv('fr',11.52,11.72,{x:-30,y:30,h:120},'out');mv('fr',11.72,k(-90),{h:0},'in');mv('fr',11.55,k(-89),{sw:V('fr','sw',11.55)+1080},'io');for(const[i,x,y]of[['es',-190,170],['gb',-180,-120],['de',130,-150],['at',150,140]]){mv(i,11.6,11.85,{x,y},'out');mv(i,k(-90),k(-90)+.25,{x:x*1.75,y:y*1.85,rot:x>0?16:-16},'out');mv(i,12.2,12.4,{rot:0});face(i,k(-90),'shock');face(i,12.25,'ang')}
fx(k(-90),'onda',-30,110,{r:420,d:.5,s:1.4});fx(k(-90),'choque',-30,20,{s:1.2});shk(k(-90),26,.35);sfx(k(-90),'golpe',2);hit(k(-90),'giro: barre a los 4');
// Austria cae con todo
set('fr',12.15,{f:1});mv('at',12.12,12.22,{h:260,x:130,y:40},'out');mv('at',12.22,k(-88)-.02,{h:0},'in');camm(12.15,12.36,35,20,1.75,0,'out');choca(k(-88),'fr','at',35,40,{s:1.4,w:.14,par:.42});E.SPD.push([12.38,12.84,.35]);SLOW.push([12.40,12.8,.3]);
mv('cam',12.42,12.82,{z:1.95},'lin');E.SH.push([12.42,9,1.2]);
// se rompe el estoque
hold('fr',k(-86),'stub');fx(k(-86),'trozos',35,-90,{s:1.1,n:12});fx(k(-86),'choque',35,-80,{s:1.3});face('fr',k(-86),'shock');shk(k(-86),26,.3);pun(k(-86),.09);sfx(k(-86),'rompe',3);hit(k(-86),'se rompe el estoque');fla(k(-86),.55,.07);
mv('fr',k(-86),k(-85)-.03,{x:-40,rot:-14},'out');mv('at',k(-86)+.02,k(-85),{x:70,sw:120},'in');fx(k(-85),'tajo',-20,30,{a:30,r:200,col:'#ff8a7a'});shk(k(-85),18,.2);sfx(k(-85),'tajo');hit(k(-85),'tajo de Austria');mv('fr',k(-85),k(-85)+.08,{rot:14,x:-40});
camm(13.02,13.28,-35,40,1.5,0,'in2');for(const[i,x,y,a,f]of[['es',-190,150,45,1],['gb',-180,-90,135,1],['de',125,-95,225,-1],['at',130,150,-45,-1]]){set(i,12.95,{f});mv(i,12.95,13.12,{x:x*1.5,y:y*1.5},'out');mv(i,13.12,k(-84),{x,y,rot:0},'in');tajo(i,k(-84),a-150,a,{w:.22})}
for(const a of[45,-45,8,-82])fx(k(-84),'tajo',-35,40,{a,r:330,col:'#ffffff'});fx(k(-84),'choque',-35,40,{s:2});IMP.push([k(-84),.066,'#b3122a']);shk(k(-84),44,.5);pun(k(-84),.13);sfx(k(-84),'golpazo',4);hit(k(-84),'golpe de los 4 a la vez');face('fr',k(-84),'x');SLOW.push([13.42,14.1,.5]);
mv('fr',k(-84)+.07,13.72,{h:150,rot:-26},'out');mv('fr',13.72,14.14,{h:0,rot:-38},'in2');for(const i of['es','gb','de','at']){mv(i,13.42,13.62,{x:V(i,'x',13.4)*1.7,y:V(i,'y',13.4)*1.7},'out');face(i,13.5,'smug')}camm(13.38,14.2,-35,20,1.9,-7,'lin');
fx(k(-80),'polvo',0,428,{s:1,capa:'suelo'});sfx(k(-81),'cae',0);
// =================== 3. LA OSCURIDAD
const D0=k(-80),D1=k(-44);
set('cam',D0,{x:0,y:0,z:1.5,rot:0});set('fr',D0,{x:0,y:330,h:0,rot:-38,sx:1,sy:1,sw:98,f:1,lx:0,ly:0,wl:1});face('fr',D0,'closed');hold('fr',D0,'stub');

set('cam',D0,{x:0,y:60,z:1.32,rot:0});
// GRITO: el gallo canta
mv('cam',D0,k(-76)-.05,{z:1.5,y:10,rot:-5},'io');Q.CANTA=[[k(-76),k(-74)],[k(-62),k(-61)-.02],[k(-56),k(-55)]];
for(const[n,g]of[[-76,1.3],[-62,.9],[-56,1.2]]){shk(k(n),20*g,.4);pun(k(n),.07);sfx(k(n),'canto',2);sfx(k(n),'alas',-3);hit(k(n),'el gallo canta')}
say(k(-76),k(-74)+.17,'GET UP, FRANCE.',[540,320],{z:88,col:'#ffe9a8'});
face('fr',k(-76),'sad');mv('fr',k(-76),k(-75),{rot:-24,sx:1.06,sy:.95},'back');mv('fr',k(-75),k(-74),{sx:1,sy:1});set('fr',k(-76),{ly:-1});
// de cerca: Francia, y los trozos tiemblan
mv('cam',k(-74),k(-73),{y:262,x:-25,z:2.45,rot:6},'io');mv('cam',k(-73),k(-71)-.12,{z:2.7,rot:3},'lin');face('fr',k(-73),'closed');sfx(k(-73),'lat',2);sfx(k(-73),'tiembla',-2);sfx(k(-72),'lat',2);hit(k(-73),'los trozos de la espada tiemblan');
mv('cam',k(-71)-.12,k(-71),{x:0,y:20,z:1.62,rot:-6},'in');
// recuerdos
Q.VIS=[[k(-71),k(-66)-.1,'espada'],[k(-66),k(-62)-.04,'mapa'],[k(-60)-.14,k(-59)-.02,'cruasan']];
say(k(-71),k(-67)+.05,'THEY BROKE\nYOUR SWORD.',[540,320],{z:84,col:'#ffe9a8'});mv('cam',k(-71),k(-69),{z:1.72,rot:-3},'lin');shk(k(-69),24,.35);pun(k(-69),.08);sfx(k(-71),'recuerdo');sfx(k(-69),'rompe',2);hit(k(-71),'recuerdo: la espada');hit(k(-69),'se parte la espada');face('fr',k(-69),'sad');mv('fr',k(-69),k(-69)+.07,{sx:1.12,sy:.88},'out');mv('fr',k(-69)+.07,k(-68),{sx:1,sy:1,rot:-30},'back');mv('cam',k(-69),k(-66)-.05,{rot:4,x:14,z:1.66},'io');
say(k(-66),k(-62)-.05,'THEY CUT UP\nYOUR LAND.',[540,320],{z:84,col:'#ffe9a8'});sfx(k(-66),'recuerdo');for(let n=0;n<4;n++){sfx(k(-66+n),'tajo',0);shk(k(-66+n),11+n*3,.2);pun(k(-66+n),.035)}hit(k(-66),'recuerdo: 1er corte al mapa');hit(k(-65),'2º corte');hit(k(-64),'3er corte');hit(k(-63),'4º corte');
mv('fr',k(-66),k(-65),{rot:-10},'out');face('fr',k(-65),'ang');mv('fr',k(-64),k(-63),{rot:-26},'in');face('fr',k(-63),'sad');mv('cam',k(-66),k(-62)-.05,{rot:-5,x:-14,z:1.78},'io');
// segundo grito: se pone en pie
mv('cam',k(-62)-.05,k(-62),{x:0,y:40,z:1.5,rot:3},'out');mv('fr',k(-62),k(-61),{rot:0},'back');fx(k(-61),'polvo',0,424,{s:1,n:10,capa:'suelo'});hit(k(-61),'Francia se pone en pie');
say(k(-60),20.22,'THEY STEPPED ON\nYOUR CROISSANT.',[540,320],{z:84,col:'#ffd23f'});sfx(k(-60),'aplasta',4);shk(k(-60),30,.35);pun(k(-60),.1);hit(k(-60),'recuerdo: pisan el cruasán');set('at',k(-62),{a:1,x:0,y:-55,h:420,rot:0,sx:1,sy:1,r:100,f:-1,sw:24,lx:0,ly:0});face('at',k(-62),'smug');mv('at',k(-60)-.14,k(-60),{h:0},'in');mv('at',k(-60),k(-60)+.05,{sx:1.3,sy:.68},'out');mv('at',k(-60)+.05,k(-59),{sx:1,sy:1},'back');
// abre los ojos
mv('cam',k(-59)-.07,k(-59),{x:0,y:318,z:3.5,rot:0},'in');mv('cam',k(-59),k(-57)-.08,{z:3.9,rot:4},'lin');face('fr',k(-59),'shock');set('fr',k(-59),{lx:0,ly:0});sfx(k(-59),'lat',4);sfx(k(-58),'lat',4);hit(k(-59),'abre los ojos');face('fr',k(-58),'ang');mv('fr',k(-58)-.05,k(-58),{sx:1.12,sy:.88},'in');mv('fr',k(-58),k(-57),{sx:1,sy:1},'back');shk(k(-58),14,.25);hit(k(-58),'mirada de furia');
// los trozos suben y giran
mv('cam',k(-57)-.08,k(-57)+.05,{x:0,y:55,z:1.42,rot:7},'out');mv('cam',k(-57)+.05,k(-54),{z:1.72,rot:-7,y:70},'io');mv('fr',k(-57),k(-54),{h:60},'io');sfx(k(-57),'sube',2);hit(k(-57),'los trozos se elevan');for(const n of[-57,-56,-55]){fx(k(n),'onda',0,422,{r:330+(n+57)*90,d:.45,s:.9,capa:'suelo'});sfx(k(n),'lat',2)}
hit(k(-78),'foco y gallo');sfx(k(-78),'foco');sfx(k(-55),'sube');
// el gallo entra en Francia
hold('fr',k(-53),null);hit(k(-54),'el gallo se lanza');hit(k(-52),'estalla la tricolor');fla(k(-52),.6,.12);shk(k(-52),34,.6);sfx(k(-52),'golpazo',4);
mv('fr',k(-54),k(-52),{y:120,rot:0,h:0,r:108},'io');mv('cam',k(-54),k(-52)-.02,{x:0,y:120,z:2.5,rot:14},'in2');mv('cam',k(-52)-.02,k(-52)+.12,{x:0,y:20,z:1.5,rot:0},'out');fx(k(-52),'onda',0,120,{r:640,d:.6,s:1.6});face('fr',k(-54),'closed');
E.sombrero('fr',k(-51),'bico');mv('fr',k(-50)-.06,k(-50),{sx:1.2,sy:.8},'out');mv('fr',k(-50),k(-49),{sx:1,sy:1},'back');hit(k(-51)+.3,'cae el bicornio');sfx(k(-51)+.3,'pop',0);
face('fr',k(-50)+.234,'llama');set('fx',0,{fl:0});mv('fx',k(-49),k(-49)+.12,{fl:1},'out');mv('fx',k(-49)+.12,k(-48),{fl:0});hit(k(-49),'ojos en llamas');sfx(k(-49),'fuego',2);shk(k(-49),16,.3);mv('cam',k(-50),k(-49),{z:2.6,y:100},'in2');mv('cam',k(-48)-.12,k(-48),{z:1.42,y:40},'out');
hold('fr',k(-48),'oro');set('fr',k(-48),{sw:-150,wl:.1,f:1});mv('fr',k(-48),k(-47)-.06,{wl:1.05,sw:30},'out');fla(k(-48),.35,.08,'#ffe08a');fx(k(-48),'choque',110,60,{s:1.6});sfx(k(-48),'espada',3);hit(k(-48),'nace la espada de oro');mv('fr',k(-47),k(-46),{sw:22+720},'io');mv('fr',k(-46),k(-46)+.12,{sw:722+22},'back');shk(k(-46),18,.3);hit(k(-46),'pose');sfx(k(-46),'zas',0);
say(k(-51),k(-49),'NOW...',[540,360],{z:92,col:'#fff'});say(k(-48),D1-.02,'MAKE THEM PAY!',[540,340],{z:104,col:'#ffd23f'});
// =================== 4. REPARTO DE FRANCIA
const S3=D1;set('cam',S3,{x:0,y:20,z:1.12,rot:0});set('fr',S3,{a:0,r:108,h:0,rot:0,sx:1,sy:1});
for(const[i,x,y,f,s]of[['es',-250,270,1,-22],['gb',-250,-230,1,-26],['de',235,-250,-1,24],['at',235,215,-1,18]]){set(i,S3,{a:1,x,y,h:0,rot:0,f,sw:s,sx:1,sy:1,r:100});face(i,S3,'happy');for(const n of[-42,-40])bote(i,k(n),50)}
say(S3+.1,23.62,"IT'S ALL OURS!",'at',{z:78});hit(k(-42),'los rivales celebran');
for(const i of['es','gb','de','at'])face(i,k(-39),'shock');say(k(-39),24.44,'VIVE...',[540,420],{z:110,col:'#ffd23f'});sfx(k(-39),'sube2');hit(k(-39),'sombra en el centro');mv('cam',k(-39),k(-36),{z:1.28},'in2');
// aterriza
const LX=-10,LY=20;set('fr',k(-36)-.16,{a:1,x:LX,y:LY,h:1100,sw:180,f:1,sx:.8,sy:1.25});hold('fr',k(-36)-.2,'oro');face('fr',k(-36)-.2,'llama');mv('fr',k(-36)-.16,k(-36),{h:0},'lin');mv('fr',k(-36),k(-36)+.05,{sx:1.35,sy:.65},'out');mv('fr',k(-36)+.05,k(-35),{sx:1,sy:1});
fla(k(-36),1,.12);IMP.push([k(-36)+.034,.05,'#12309a']);fx(k(-36),'choque',LX,LY+60,{s:2.4});fx(k(-36),'onda',LX,LY+90,{r:800,d:.8,s:2});fx(k(-36),'grieta',LX,LY+95,{s:1.4,d:2,capa:'suelo'});fx(k(-36),'polvo',LX,LY+95,{s:2.4,n:18});shk(k(-36),55,.6);pun(k(-36),.14);sfx(k(-36),'golpazo',5);hit(k(-36),'Francia cae del cielo');CONQ.push([k(-36),.6,LX,LY+60,150,null]);
for(const[i,x,y]of[['es',-330,370],['gb',-330,-330],['de',320,-350],['at',330,320]]){mv(i,k(-36)+.04,k(-36)+.36,{x,y,rot:x>0?200:-200,h:0},'out');mv(i,k(-35)+.16,k(-34)+.1,{rot:x>0?360:-360},'io');set(i,k(-34)+.12,{rot:0});face(i,k(-33)+.1,'ang')}
mv('fr',k(-35),k(-34)-.03,{sw:20+360},'io');say(k(-35)+.05,k(-32)+.1,'LA FRANCE!','fr',{z:112,col:'#ffd23f',dy:2.55});
Q.SOL=[[k(-34),k(-32)+.12,'fr',330],[k(16),k(18)+.02,'fr',420],[k(36),k(40),'fr',360]];hit(k(-34),'sol de oro');shk(k(-34),12,.3);sfx(k(-34),'sol',0);
// ---------- A. ESPAÑA
const ax=-165,ay=170;camm(k(-32),k(-30)-.03,-95,140,1.42,-3,'io');set('es',k(-32),{f:1});choca(k(-30),'es','fr',ax,ay,{s:1.2,pre:.1});
set('gb',k(-31),{f:-1});mv('gb',k(-31)-.02,k(-29)-.1,{x:135,y:ay,h:0},'io');set('fr',k(-30)+.06,{});choca(k(-29),'fr','gb',45,ay,{s:1.2,w:.12,pos:'down'});
// los dos atacan, Francia salta y chocan entre ellos
mv('fr',k(-29)+.06,k(-28),{x:-60,h:330,rot:-180},'out');mv('fr',k(-29)+.05,k(-28),{sw:V('fr','sw',k(-29)+.05)+200},'lin');choca(k(-28),'es','gb',-60,ay,{s:1.35,w:.12});SLOW.push([k(-28)+.03,k(-27),.35]);face('es',k(-28)+.04,'shock');face('gb',k(-28)+.04,'shock');mv('fr',k(-28),k(-27),{h:350,rot:-300},'lin');
mv('fr',k(-27),k(-26),{h:0,rot:-360},'in');set('fr',k(-26)+.01,{rot:0});{const s0=V('fr','sw',k(-27));mv('fr',k(-27),k(-26),{sw:cerca(120,s0)+360},'in');}
fx(k(-26),'tajo',20,ay-10,{a:-55,r:300});fx(k(-26),'choque',45,ay,{s:1.7});fx(k(-26),'onda',-20,ay+90,{r:420,d:.45,s:1.3});shk(k(-26),34,.35);pun(k(-26),.08);sfx(k(-26),'golpe',3);hit(k(-26),'tajo en picado: fuera Reino Unido');lanza('gb',k(-26),620,-420,{d:.45,g:900});mv('es',k(-26)+.03,k(-26)+.2,{x:-290,rot:-14},'out');
face('es',k(-25),'ang');mv('es',k(-25),k(-25)+.1,{rot:0});choca(k(-24),'es','fr',-165,ay,{s:1.6,w:.2,par:.12});
// ole
mv('es',k(-24)+.14,k(-23)-.06,{x:-330,sw:90,rot:-8},'out');mv('es',k(-23)-.06,k(-23)+.05,{x:-40,rot:10,sw:90},'in');mv('fr',k(-23)-.1,k(-23)+.02,{x:-60,y:ay-150},'out');Q.CAPA=[k(-23)-.1,k(-22)-.03];say(k(-23)-.02,k(-22)+.12,'OLÉ!','fr',{z:112,col:'#ff4a4a',dy:2.35});sfx(k(-23),'zas',0);hit(k(-23),'olé: capotazo');face('es',k(-23)+.06,'shock');
{const s0=V('fr','sw',k(-22)-.14);mv('fr',k(-22)-.13,k(-22),{sw:cerca(125,s0)+360,y:ay-40,x:-150},'in')}
function remata(t,id,x,y,vx,vy,reg,o={}){fx(t,'tajo',x,y,{a:o.a||40,r:360});fx(t,'tajo',x,y,{a:(o.a||40)-90,r:260,col:'#5b8bff'});fx(t,'choque',x,y,{s:2.2});fx(t,'grieta',x,y+90,{s:1.1,capa:'suelo',d:1.2});fx(t,'onda',x,y+80,{r:640,d:.55,s:1.7});shk(t,46,.45);pun(t,.12);IMP.push([t,.066,o.col||'#c98a00']);sfx(t,'golpazo',5);CONQ.push([t+.05,.5,x,y,620,reg]);if(id)lanza(id,t,vx,vy,o);hit(t,o.n)}
remata(k(-22),'es',-60,ay-10,-560,330,'ESP',{n:'REMATE a España',a:-50,d:.6});
// ---------- B. ALEMANIA
const bx=190,by=-190;camm(k(-21),k(-20)-.02,175,-200,1.5,3,'io');face('de',k(-22),'ang');Q.DASH=[[k(-21),k(-20)]];mv('fr',k(-21),k(-20)-.17,{x:bx-190,y:by},'in2');set('de',k(-21),{f:-1});
choca(k(-20),'fr','de',bx,by,{s:1.35,w:.17});choca(k(-18),'fr','de',bx-15,by,{s:1.1,pos:'down',pre:.08});choca(k(-17),'fr','de',bx,by,{s:1.25,w:.12});choca(k(-16),'fr','de',bx+10,by,{s:1.6,pos:'down',w:.12});choca(k(-15),'fr','de',bx+22,by,{s:1.25,w:.12});choca(k(-14),'fr','de',bx+34,by,{s:1.8,pos:'down',w:.12});E.SPD.push([k(-18),k(-14)+.1,.22]);
hold('de',k(-13),'zwx');fx(k(-13),'trozos',bx+60,by-90,{s:1.2,n:12});fx(k(-13),'choque',bx+50,by-60,{s:1.2});face('de',k(-13),'shock');sfx(k(-13),'rompe',2);tajo('fr',k(-13),-60,60,{w:.13});shk(k(-13),20,.25);hit(k(-13),'parte el mandoble alemán');
{const s0=V('fr','sw',k(-12)-.14);mv('fr',k(-12)-.13,k(-12),{sw:s0-300,x:bx-20,sx:1.1,sy:.9},'in')}fx(k(-12),'tajo',bx+70,by-20,{a:8,r:340});fx(k(-12),'choque',bx+90,by,{s:1.5});shk(k(-12),26,.3);sfx(k(-12),'golpe',2);hit(k(-12),'gancho hacia arriba');face('de',k(-12),'x');
mv('de',k(-12)+.03,k(-11),{h:460,rot:200,x:bx+90},'out');mv('fr',k(-12)+.05,k(-11),{h:560,x:bx+60,sx:.95,sy:1.08},'out');camm(k(-12),k(-11),210,-430,1.42,0,'out');SLOW.push([k(-12)+.05,k(-10)-.13,.3]);mv('de',k(-11),k(-10)-.1,{h:475,rot:240},'lin');mv('fr',k(-11),k(-10)-.1,{h:640,sx:1,sy:1},'lin');{const s0=V('fr','sw',k(-11));mv('fr',k(-11),k(-10)-.11,{sw:cerca(-40,s0)},'io');mv('fr',k(-10)-.1,k(-10)-.03,{sw:cerca(-40,s0)+210},'in2')}
mv('de',k(-10)-.09,k(-10),{h:0,rot:180},'in2');mv('fr',k(-10)-.08,k(-10),{h:0,x:bx-20},'in2');mv('cam',k(-10)-.1,k(-10),{x:190,y:-200,z:1.42,rot:0},'in2');E.SPD.push([k(-12),k(-10),.4]);
remata(k(-10),'de',bx+90,by+30,520,-460,'DEU',{n:'REMATE a Alemania (picado)',a:0,d:.55,col:'#2a2d38'});mv('de',k(-10),k(-10)+.05,{sx:1.4,sy:.55},'out');mv('de',k(-10)+.05,k(-9),{sx:1,sy:1});
// ---------- C. REINO UNIDO
const gx=-235,gy=-190;set('gb',k(-9)-.06,{a:1,x:-420,y:gy,h:0,rot:0,sx:1,sy:1,f:1});face('gb',k(-10),'ang');Q.DASH.push([k(-9)-.05,k(-8)]);mv('fr',k(-10)+.12,k(-8)-.18,{x:gx+210,y:gy},'in2');camm(k(-9)-.12,k(-8)-.03,gx,-190,1.5,-3,'io');
choca(k(-8),'gb','fr',gx,gy,{s:1.3,w:.17});choca(k(-7),'gb','fr',gx-8,gy,{s:1.1,pos:'down',w:.12});choca(k(-6),'gb','fr',gx-16,gy,{s:1.6,w:.12});choca(k(-5),'gb','fr',gx-24,gy,{s:1.1,pos:'down',w:.12});
{const s0=V('fr','sw',k(-4)-.13);mv('fr',k(-4)-.12,k(-4),{sw:cerca(-88,s0)-360,h:70},'in')}mv('gb',k(-4)-.1,k(-4),{sx:1.12,sy:.82},'out');E.sombrero('gb',k(-4),'copax');Q.SOMB=[k(-4),gx-140,gy-150];fx(k(-4),'tajo',gx-130,gy-125,{a:88,r:300});fx(k(-4),'choque',gx-130,gy-125,{s:1.2});sfx(k(-4),'tajo',3);shk(k(-4),20,.25);hit(k(-4),'le corta la chistera');mv('gb',k(-4)+.03,k(-3),{sx:1,sy:1,x:-390});mv('fr',k(-4)+.02,k(-3),{h:0,x:gx+110,sw:V('fr','sw',k(-4))+70});face('gb',k(-4),'shock');
face('gb',k(-3)+.03,'smug');hold('gb',k(-3),'taza');set('gb',k(-3),{ha:80,hd:1.05,ir:0});mv('gb',k(-3)+.05,k(-2),{hd:.75,ir:-14});say(k(-3)+.02,k(-1)-.02,'HOW RUDE.','gb',{z:72});sfx(k(-3),'pop',-4);
hold('fr',k(-2),'bag');fx(k(-2),'choque',gx+190,gy-130,{s:1.1});{const s0=V('fr','sw',k(-2));mv('fr',k(-2),k(-1),{sw:cerca(28,s0),x:gx+150,rot:12,wl:1.08},'out')}sfx(k(-2),'espada',-2);hit(k(-2),'saca la BAGUETTE');face('gb',k(-1)-.05,'shock');mv('cam',k(-2),k(-1),{z:1.62},'io');
{const s0=V('fr','sw',k(0)-.1);mv('fr',k(0)-.1,k(0),{sw:s0-118,x:gx+20,rot:-16},'in')}remata(k(0),'gb',gx-140,gy,-430,-620,'GBR',{n:'REMATE a Reino Unido (baguettazo)',a:70,d:.6,col:'#7a1030'});fx(k(0),'trozos',gx-120,gy-20,{s:1.3,n:16,cols:['#ffd98a','#e8993a','#fff2cf']});say(k(0),k(2),'BAGUETTE!','fr',{z:112,col:'#ffd23f',dy:2.35});
// ---------- vuelo del gallo
mv('fr',k(0)+.1,k(1),{rot:0,wl:1});hold('fr',k(2),'oro');fx(k(2),'choque',-150,-420,{s:.8});Q.ALAS=[k(1),k(6)-.02];sfx(k(1),'alas',2);hit(k(1),'alas de gallo');mv('fr',k(1)-.05,k(2),{h:260,sw:cerca(20,V('fr','sw',k(1)-.05))},'out');mv('fr',k(2),k(5),{x:60,y:60,h:330},'io');camm(k(1),k(2),-200,-330,1.3,0,'io');camm(k(2),k(5),110,-100,1.15,4,'io');
const dx=175,dy=150;set('at',k(3),{a:1,x:285,y:dy,f:-1,rot:0,h:0,sw:24});face('at',k(3),'ang');face('at',k(5)-.1,'shock');
// ---------- D. AUSTRIA
{const s0=V('fr','sw',k(5));mv('fr',k(5),k(6)-.08,{sw:cerca(-50,s0),h:400,x:20,y:dy},'out');mv('fr',k(6)-.08,k(6),{h:0,x:dx-115,sw:cerca(-50,s0)+90},'in')}camm(k(5)+.05,k(6),dx,130,1.55,0,'in2');mv('at',k(6)-.1,k(6),{x:dx+110,sw:-38,rot:8,f:-1},'in');fx(k(6),'choque',dx,dy-118,{s:1.8});fx(k(6),'onda',dx,dy+90,{r:460,d:.5,s:1.4});fx(k(6),'polvo',dx,dy+90,{s:1.6,n:14});shk(k(6),34,.4);pun(k(6),.09);sfx(k(6),'clang3',3);hit(k(6),'cae en picado sobre Austria');mv('at',k(6)+.05,k(7),{x:dx+170,rot:0},'out');mv('fr',k(6)+.05,k(7),{x:dx-150},'out');face('at',k(6)+.1,'ang');
choca(k(8),'fr','at',dx,dy,{s:1.6,w:.2,pos:'down'});choca(k(9),'fr','at',dx+8,dy,{s:1.15,w:.12});choca(k(10),'fr','at',dx,dy,{s:1.3,w:.12,pos:'down'});choca(k(11),'fr','at',dx-8,dy,{s:1.15,w:.12});choca(k(12),'fr','at',dx,dy,{s:1.6,w:.12,pos:'down'});E.SPD.push([k(8),k(12)+.1,.28]);
// se cruzan a toda velocidad
mv('fr',k(12)+.08,k(13),{x:dx-240,sw:cerca(-100,V('fr','sw',k(12)+.08)),rot:-10},'out');mv('at',k(12)+.08,k(13),{x:dx+230,sw:cerca(100,V('at','sw',k(12)+.08)),rot:10},'out');mv('cam',k(12)+.1,k(13),{z:1.3},'out');
Q.DASH.push([k(14)-.09,k(14)+.06]);mv('fr',k(14)-.07,k(14)+.05,{x:dx+215,sw:V('fr','sw',k(13))+190,rot:12},'io');mv('at',k(14)-.07,k(14)+.05,{x:dx-225,sw:V('at','sw',k(13))-190,rot:-12},'io');fx(k(14),'choque',dx,dy-20,{s:1.1});fx(k(14),'tajo',dx,dy-10,{a:90,r:430});shk(k(14),30,.3);sfx(k(14),'tajo',3);hit(k(14),'se cruzan a toda velocidad');
mv('fr',k(14)+.16,k(15)-.02,{f:-1,rot:0});mv('at',k(14)+.16,k(15)-.02,{f:1,rot:0});
choca(k(16),'at','fr',dx,dy,{s:1.5,w:.24,par:.5});E.SPD.push([k(16)+.05,k(18),.5]);SLOW.push([k(16)+.05,k(18)-.02,.22]);mv('cam',k(16)-.05,k(18),{z:1.75,y:110},'lin');E.SH.push([k(16)+.1,16,1.1]);
fx(k(18),'choque',dx,dy-118,{s:1.5});mv('at',k(18),k(19),{x:dx-210,rot:-14},'out');mv('fr',k(18),k(19),{x:dx+70,rot:-6,sw:cerca(20,V('fr','sw',k(18)))},'out');shk(k(18),24,.3);sfx(k(18),'golpe',2);hit(k(18),'Francia lo empuja');face('at',k(18),'shock');mv('at',k(19),k(20)-.03,{rot:0,sw:30});
{const s0=V('fr','sw',k(19));mv('fr',k(20)-.12,k(20),{sw:s0-110,x:dx-20},'in')}hold('at',k(20),'dox');fx(k(20),'trozos',dx-140,dy-110,{s:1.2,n:12});fx(k(20),'choque',dx-130,dy-90,{s:1.4});sfx(k(20),'rompe',3);shk(k(20),24,.3);hit(k(20),'parte el sable austriaco');mv('at',k(20)+.02,k(21),{x:dx-230},'out');
// torre Eiffel
{const s0=V('fr','sw',k(20)+.05);mv('fr',k(20)+.06,k(21),{sw:cerca(4,s0),x:dx+60,sx:.92,sy:1.1,rot:0},'out')}Q.EIF=[k(20)+.1,k(22),dx-230,dy+75];camm(k(20)+.03,k(20)+.2,dx-90,-250,.95,0,'out');camm(k(22)-.1,k(22),dx-90,20,1.08,0,'in2');sfx(k(21),'sube3',0);hit(k(21),'invoca la Torre Eiffel');E.SPD.push([k(21),k(22),.3]);{const s0=V('fr','sw',k(21));mv('fr',k(22)-.09,k(22),{sw:s0-95,sx:1.12,sy:.9},'in')}
remata(k(22),'at',dx-230,dy+10,-620,-420,'AUT',{n:'REMATE a Austria (Torre Eiffel)',a:0,d:.5,col:'#0f2f9c',g:900});fla(k(22)+.066,.3,.1);fx(k(22),'onda',dx-230,dy+80,{r:1100,d:.9,s:2.6});shk(k(22)+.05,40,.7);mv('fr',k(22),k(23),{sx:1,sy:1});
// mapa entero
camm(k(23)-.05,k(25),-60,20,.98,0,'io');mv('fr',k(23),k(24),{x:-30,y:30,h:0,f:1,sw:cerca(20,V('fr','sw',k(23)))},'io');CONQ.push([k(23),.4,-30,20,900,null]);for(const[n,x,y]of[[24,-250,-120],[25,150,-200],[25,-150,250]]){fx(k(n),'estrella',x,y,{s:1.6})}hit(k(24),'Francia entera azul');sfx(k(24),'sol',2);
// =================== 5. PERDON
E.PL.t=k(25);const PI=[['de',-330,255,-8],['at',-125,262,7],['es',-300,75,9],['gb',-150,-90,-10]];
camm(k(25),k(26)-.02,-45,60,1.3,0,'io');mv('fr',k(25),k(26)-.05,{x:220,y:190,f:-1,sw:cerca(-24,V('fr','sw',k(25)))},'io');E.sombrero('at',k(23),'tirol');for(const[i,x,y,r]of PI){set(i,k(25),{a:1,x,y,h:1000,rot:r,sx:1,sy:1,lx:0,ly:0,ha:100,f:i=='de'||i=='es'?1:1});hold(i,k(25),null);face(i,k(25),'x');const t=k(26)+(i=='es'?.05:i=='gb'?.1:0);mv(i,t-.24,t,{h:0},'in2');mv(i,t,t+.05,{sx:1.2,sy:.78},'out');mv(i,t+.05,t+.2,{sx:1,sy:1},'back');face(i,k(27)-.05,'sad');set(i,k(27),{lx:.8})}
fx(k(26),'polvo',-225,350,{s:2,n:18});shk(k(26),32,.4);sfx(k(26),'pila',3);hit(k(26),'caen los 4 amontonados');say(k(27),k(31)+.05,'SORRY, FRANCE!','es',{z:86,dx:70,dy:2.9});for(const n of[29])for(const[i]of PI)mv(i,k(n)-.05,k(n),{sy:.92,sx:1.05},'out'),mv(i,k(n),k(n)+.15,{sy:1,sx:1});
mv('fr',k(31)-.05,k(32)-.1,{h:70,sw:V('fr','sw',k(31)-.05)+30},'out');mv('fr',k(32)-.1,k(32),{h:0,sw:V('fr','sw',k(31)-.05)-156},'in');fx(k(32),'grieta',160,300,{s:.8,capa:'suelo',d:1.4});fx(k(32),'choque',160,310,{s:1});fx(k(32),'polvo',160,300,{s:1.3});shk(k(32),28,.35);pun(k(32),.05);sfx(k(32),'pisa',3);hit(k(32),'clava la espada');for(const[i]of PI)face(i,k(32),'shock');
say(k(32),k(36)-.06,'NEVER TOUCH','fr',{z:92,dy:2.2});mv('cam',k(34),k(36),{x:70,y:90,z:1.55},'io');mv('fr',k(35)+.05,k(36),{sw:cerca(-20,V('fr','sw',k(35)))},'back');say(k(36),k(39)+.12,'MY BREAKFAST!','fr',{z:100,col:'#ffd23f',dy:2.5});shk(k(36),16,.3);sfx(k(36),'sol',2);hit(k(36),'sol: MY BREAKFAST!');
// se le pasa
hold('fr',k(40),null);E.sombrero('fr',k(40),null);face('fr',k(40),'normal');fx(k(40),'polvo',220,265,{s:1.5,n:18,col:'255,226,140'});sfx(k(40),'puf',0);hit(k(40),'vuelve a la normalidad');mv('fr',k(40)-.04,k(40)+.04,{sx:1.18,sy:.8,r:100},'out');mv('fr',k(40)+.04,k(41),{sx:1,sy:1},'back');set('fr',k(40),{lx:-1});for(const[i]of PI)face(i,k(41),'normal');
hold('at',k(41),'cro0');set('at',k(41),{ha:80,hd:1.1,ir:0});mv('at',k(41),k(42),{x:40,y:215,h:0,rot:0,ir:-10},'out');say(k(42),k(45)+.1,"FINE. IT'S FRENCH.",[600,1420],{z:84});sfx(k(42),'ding',2);hit(k(42),'Austria devuelve un cruasán');mv('gb',k(41),k(42),{y:-70,rot:0});mv('gb',k(42),k(43),{y:62,x:-195},'in2');mv('es',k(41),k(43),{rot:0});face('at',k(41),'sad');
hold('at',k(44)-.03,null);hold('fr',k(44)-.03,'cro0');set('fr',k(44)-.03,{ha:-95,hd:1.1,ir:0,f:-1});face('fr',k(44),'happy');bote('fr',k(44),45);face('at',k(44),'smug');mv('fr',k(45)-.12,k(45),{ha:-80,hd:.45});hold('fr',k(45),'cro1');fx(k(45),'trozos',170,195,{s:.4,n:8,cols:['#ffd98a','#e8993a']});sfx(k(45),'cronch',2);hit(k(45),'mordisco feliz');mv('fr',k(45)+.03,k(46),{ha:-100,hd:1.1});
// el ultimo pecado
hold('gb',k(43),'taza');set('gb',k(43),{ha:95,hd:1.2,ir:0,rot:0});face('gb',k(45),'smug');set('gb',k(45),{lx:.3,ly:.8});mv('cam',k(45)+.06,k(46)+.02,{x:-12,y:75,z:1.72,rot:0},'out');Q.MOJA=[k(46)-.05,k(48)];sfx(k(48),'plop',4);hit(k(48),'moja el cruasán en el té');shk(k(48),9,.2);
face('fr',k(47),'shock');face('fr',k(50)-.02,'llama');set('fr',k(47),{lx:-1});E.sombrero('fr',k(50)-.28,'bico');mv('cam',k(50)-.09,k(50),{x:220,y:165,z:3.0},'in');mv('fx',k(50)-.02,k(50)+.1,{fl:.9},'out');mv('fx',k(50)+.1,45.45,{fl:.6},'lin');set('fr',k(50)-.05,{lx:0});hold('fr',k(50)-.05,'oro');set('fr',k(50)-.05,{sw:26,f:1});fla(k(50),.7,.1,'#cfe0ff');shk(k(50),30,.7);sfx(k(50),'fuego',5);hit(k(50),'ojos en llamas: vuelve a empezar');say(k(50)+.02,45.6,'OH, NON.',[540,1450],{z:150,tem:1});mv('cam',k(50)+.01,45.5,{z:3.3},'lin');
SLOW.sort((a,b)=>a[0]-b[0]);
// =================== DIBUJO
const noche=k(-80),luz=k(-44);
const BG=(g0,g1,g2)=>{const g=c.createRadialGradient(540,900,60,540,900,1250);g.addColorStop(0,g0);g.addColorStop(.6,g1);g.addColorStop(1,g2);c.fillStyle=g;c.fillRect(0,0,W,H)};
const mundo=(C,fn)=>{c.save();c.translate(W/2+C.sx,H/2+C.sy);c.rotate(C.r);c.scale(C.z,C.z);c.translate(-C.x,-C.y);fn();c.restore()};
function sol(t){for(const[a,b,id,R]of Q.SOL){if(t<a||t>b)continue;const u=t-a,s=EA.back(cl(u/.16))*cl((b-t)/.1),p=pose(id,t);c.save();c.translate(p.x,p.y-10);c.globalAlpha=.96;c.save();c.globalCompositeOperation='lighter';const g=c.createRadialGradient(0,0,0,0,0,R*1.7);g.addColorStop(0,'rgba(255,200,70,.7)');g.addColorStop(1,'rgba(255,170,30,0)');c.fillStyle=g;c.fillRect(-R*2,-R*2,R*4,R*4);c.restore();c.rotate(t*.9);c.scale(s,s);c.drawImage(E.img('sol'),-R,-R,R*2,R*2);c.restore()}}
function alas(t,id,a){const p=pose(id,t),R=V(id,'r',t);c.save();c.translate(p.x,p.y);c.globalAlpha=a;const fl=Math.sin(t*15)*.32;for(const d of[-1,1]){c.save();c.scale(d,1);c.translate(R*.5,-R*.2);c.rotate(-.35+fl);for(let i=7;i>=0;i--){const L=R*(2.55-i*.2);c.save();c.rotate(-.55+i*.2);c.fillStyle=i%2?'#ffb726':'#ffdc62';c.strokeStyle='#7a3f04';c.lineWidth=5;c.beginPath();c.moveTo(0,-14);c.bezierCurveTo(L*.4,-40,L*.9,-30,L,4);c.bezierCurveTo(L*.8,20,L*.4,24,0,14);c.closePath();c.fill();c.stroke();c.restore()}c.restore()}c.restore()}
function rayos(t,cols,cx,cy,n=30,v=.5){c.save();c.translate(cx,cy);c.rotate(t*v);for(let i=0;i<n;i++){c.fillStyle=cols[i%cols.length];c.beginPath();c.moveTo(0,0);c.arc(0,0,1500,i*TAU/n,(i+1.02)*TAU/n);c.closePath();c.fill()}c.restore()}
function brasas(t,n,col,v=1){for(let i=0;i<n;i++){const q=(t*(.12+.2*hs(i))*v+hs(i*3))%1,x=hs(i*7)*W+Math.sin(t*1.5+i)*40,y=H*(1.05-q*1.1),r=2+5*hs(i*9);c.fillStyle=`rgba(${col},${.8*Math.sin(q*Math.PI)})`;c.beginPath();c.arc(x,y,r,0,TAU);c.fill()}}
const fuerza=t=>cl(.55*ss(t,k(-74),k(-58))+.45*ss(t,k(-58),k(-53))),pulso=t=>{const u=((t-k(-78))/.46875);return u<0?0:Math.exp(-(u-Math.floor(u))*5)};
function recuerdo([a,b,n],t){const u=t-a,p=EA.back(cl(u/.13))*cl((b-t)/.08),R=248;if(p<=.01)return;c.save();c.translate(0,-62);c.save();c.globalCompositeOperation='lighter';const g=c.createRadialGradient(0,0,R*.7,0,0,R*1.7);g.addColorStop(0,'rgba(255,200,80,.6)');g.addColorStop(1,'rgba(255,180,50,0)');c.fillStyle=g;c.fillRect(-R*2,-R*2,R*4,R*4);c.restore();c.scale(p,p);
 const borde=()=>{c.beginPath();for(let i=0;i<=60;i++){const q=i/60*TAU,z=R*(1+.035*Math.sin(q*9+t*5)+.03*Math.sin(q*17-t*7));c[i?'lineTo':'moveTo'](Math.cos(q)*z,Math.sin(q)*z)}c.closePath()};
 c.save();borde();c.clip();
 if(n=='espada'){c.fillStyle='#5a1420';c.fillRect(-R*1.2,-R*1.2,R*2.4,R*2.4);c.save();c.rotate(t*.6);for(let i=0;i<16;i+=2){c.fillStyle='#7c1c2a';c.beginPath();c.moveTo(0,0);c.arc(0,0,R*1.3,i*TAU/16,(i+1)*TAU/16);c.fill()}c.restore();const rt=k(-69),v=t-rt;c.save();c.rotate(.75);if(v<0){const tt=u*3;c.translate((hs(t*60)-.5)*tt*5,(hs(t*60+4)-.5)*tt*5);c.translate(0,165);c.scale(1.55,1.55);E.arma(c,'rap',1,t)}else{const d=EA.out(cl(v/.35))*70;c.save();c.translate(-d*.5,165+d*.45);c.rotate(-d*.004);c.scale(1.55,1.55);E.arma(c,'stub',1,t);c.restore();c.save();c.translate(d*.7,-20-d*.7);c.rotate(d*.012);c.scale(1.55,1.55);c.fillStyle='#e6edf8';c.strokeStyle=INK;c.lineWidth=5;c.beginPath();c.moveTo(-6,45);c.lineTo(0,26);c.lineTo(6,42);c.lineTo(5,-82);c.lineTo(0,-98);c.lineTo(-5,-82);c.closePath();c.fill();c.stroke();c.restore();for(let i=0;i<12;i++){const q=hs(i)*TAU,w=(120+260*hs(i*3))*EA.out(cl(v/.5));c.save();c.translate(Math.cos(q)*w,Math.sin(q)*w);c.rotate(v*9+i);c.fillStyle='#f4f8ff';c.strokeStyle=INK;c.lineWidth=3.5;c.beginPath();c.moveTo(-9,-7);c.lineTo(10,-3);c.lineTo(-2,11);c.closePath();c.fill();c.stroke();c.restore()}if(v<.12){c.fillStyle='#fff6d0';c.beginPath();for(let i=0;i<18;i++){const q=i*TAU/18,w=i%2?35:150*(1-v/.16);c[i?'lineTo':'moveTo'](Math.cos(q)*w,Math.sin(q)*w)}c.closePath();c.fill()}}c.restore()}
 else if(n=='mapa'){c.fillStyle='#16294a';c.fillRect(-R*1.2,-R*1.2,R*2.4,R*2.4);c.save();const z=.44;c.scale(z,z);c.translate(75,-30);E.trozosMapa(['GBR','DEU','AUT','ESP'].map((q,i)=>[q,t-k(-66+i)]));c.restore();for(let i=0;i<4;i++){const v=t-k(-66+i);if(v>=0&&v<.22){c.save();c.rotate([.75,-.75,.75,-.75][i]);c.translate([-40,40,40,-40][i],0);c.fillStyle='#fff';c.globalAlpha=1-v/.22;const w=22*(1-v/.22);c.beginPath();c.moveTo(0,-R*1.3);c.quadraticCurveTo(w,0,0,R*1.3);c.quadraticCurveTo(-w,0,0,-R*1.3);c.fill();c.restore()}}}
 else{c.fillStyle='#b9772c';c.fillRect(-R*1.2,-R*1.2,R*2.4,R*2.4);c.save();c.rotate(-t*.7);for(let i=0;i<16;i+=2){c.fillStyle='#cf8d3b';c.beginPath();c.moveTo(0,0);c.arc(0,0,R*1.3,i*TAU/16,(i+1)*TAU/16);c.fill()}c.restore();const v=t-k(-60);c.save();c.translate(0,120);if(v<0)c.drawImage(E.img('cro0'),-130,-98,260,195);else{c.drawImage(E.img('cross'),-190,-20,380,95)}c.restore();c.save();c.translate(0,62);E.pais('at',t);c.restore();if(v>=0)for(let i=0;i<16;i++){const q=-Math.PI*hs(i),w=(160+330*hs(i*3))*v;c.save();c.translate(Math.cos(q)*w*2,140+Math.sin(q)*w+900*v*v);c.rotate(v*14+i);c.fillStyle=['#ffd98a','#e8993a','#c47428'][i%3];c.strokeStyle=INK;c.lineWidth=3.5;c.beginPath();c.moveTo(-10,-8);c.lineTo(11,-4);c.lineTo(-2,12);c.closePath();c.fill();c.stroke();c.restore()}}
 c.fillStyle='rgba(255,190,80,.13)';c.fillRect(-R*1.2,-R*1.2,R*2.4,R*2.4);c.restore();borde();c.lineWidth=20;c.strokeStyle='#6b3a05';c.stroke();c.lineWidth=11;c.strokeStyle='#ffd23f';c.stroke();c.restore()}
function oscuro(t){const C=E.cam(t),trans=t>=k(-52),foc=EA.out(cl((t-k(-78))/.25));
 if(!trans){BG('#1a2340','#0c1124','#05070f');
  if(foc>0){c.save();c.translate(540,960);c.rotate(C.r);const zz=C.z/1.5;c.scale(zz,zz);c.translate(-540,-960-(C.y)*1.5);c.globalCompositeOperation='lighter';const fl=.9+.1*Math.sin(t*9),g=c.createLinearGradient(0,0,0,1500);const F=fuerza(t),lt=pulso(t);g.addColorStop(0,`rgba(255,225,150,${foc*fl*(.36+.4*F+.08*lt)})`);g.addColorStop(1,`rgba(255,200,110,${foc*fl*(.08+.24*F+.05*lt)})`);c.fillStyle=g;c.beginPath();c.moveTo(430,-160);c.lineTo(650,-160);c.lineTo(960,1560);c.lineTo(120,1560);c.closePath();c.fill();const e=c.createRadialGradient(540,0,0,540,0,420);c.restore()}
  mundo(C,()=>{const F=fuerza(t),lat=pulso(t);
   // rayos que giran y crecen
   if(foc>0){c.save();c.translate(0,-62);c.globalCompositeOperation='lighter';c.rotate(t*.35);for(let i=0;i<14;i++){const g=c.createLinearGradient(0,0,760,0);g.addColorStop(0,`rgba(255,200,80,${.05+.2*F+.05*lat})`);g.addColorStop(1,'rgba(255,190,60,0)');c.fillStyle=g;c.beginPath();c.moveTo(0,0);c.arc(0,0,760,i*TAU/14,(i+.42)*TAU/14);c.closePath();c.fill()}c.restore()}
   c.fillStyle=`rgba(255,220,150,${.12*foc+.04+.26*F+.08*lat})`;c.beginPath();c.ellipse(0,425,290+90*F,62+20*F,0,0,TAU);c.fill();
   if(F>.12){c.save();c.translate(0,425);c.scale(1,.36);c.lineCap='round';for(const[w,q]of[[15,`rgba(40,18,8,${F})`],[6,`rgba(255,205,90,${cl(F*1.1+.3*lat)})`]]){c.strokeStyle=q;for(let i=0;i<11;i++){let an2=i/11*TAU+hs(i)*.5,x=0,y=0;c.beginPath();c.moveTo(0,0);for(let j=0;j<6;j++){an2+=(hs(i*9+j)-.5)*1.1;const L=(60+34*hs(i*3))*cl(F*1.25);x+=Math.cos(an2)*L;y+=Math.sin(an2)*L;c.lineTo(x,y)}c.lineWidth=w;c.stroke()}}c.restore()}
   c.drawImage(E.img('cross'),70,400,170,42);
   // gallo o recuerdo
   const vi=Q.VIS.find(v=>t>=v[0]&&t<v[1]),cer=(t>k(-74)+.12&&t<k(-71)-.02)||(t>=k(-59)&&t<k(-57)-.05),di=EA.in(cl((t-k(-54))/(k(-52)-k(-54))));
   let vis=vi||cer?0:1;const vuelve=[k(-78),k(-62)-.04,k(-57)-.05].filter(x=>x<=t).pop();
   if(foc>0&&vis){const ab=EA.back(cl((t-vuelve)/(vuelve==k(-78)?.4:.14)));c.save();c.translate(Math.sin(t*2)*8,mix(-62+Math.sin(t*3.2)*13,190,di));const ca=Q.CANTA.find(q=>t>=q[0]&&t<q[1]),cr=ca?cl((t-ca[0])/.06)*cl((ca[1]-t)/.12):0;const sg=.9*ab*(1-di*.75)*(1+.1*cr+.025*lat);c.rotate(-.13*cr+.04*Math.sin(t*2.6)+di*t*0);c.scale(sg*(1-.05*cr),sg*(1+.07*cr));
     c.save();c.globalCompositeOperation='lighter';const g=c.createRadialGradient(0,-20,30,0,-20,470);g.addColorStop(0,`rgba(255,190,60,${.4+.3*F+.12*lat})`);g.addColorStop(1,'rgba(255,170,40,0)');c.fillStyle=g;c.fillRect(-480,-500,960,960);c.restore();
     const vf=.8+2.6*F;for(let i=0;i<6;i++){const a=t*vf*.9+i*TAU/6;c.save();c.translate(Math.cos(a)*(265+20*lat),-20+Math.sin(a)*(225+20*lat));c.rotate(Math.sin(a)*.3);E.fleur(c,25+4*lat);c.fillStyle='#ffd23f';c.fill();c.lineWidth=5;c.strokeStyle='#6b3a05';c.stroke();c.fill();c.restore()}
     // aletea siempre; a tope cuando canta
     const al=cr>0?.95+.28*Math.sin(t*34):.28+.42*Math.max(0,Math.sin((t-k(-78))/.46875*Math.PI))+F*.3*(.5+.5*Math.sin(t*17));E.gallo(c,t*(1+F),al,cr);
     if(ca){const u=t-ca[0];for(let i=0;i<4;i++){const v=u-i*.075;if(v<0||v>.42)continue;c.strokeStyle=`rgba(255,236,170,${.95*(1-v/.42)})`;c.lineWidth=11*(1-v/.42)+2;c.beginPath();c.arc(150,-172,30+v*620,-.95,.45);c.stroke()}}c.restore()}
   if(vi)recuerdo(vi,t);
   // trozos del estoque
   for(let i=0;i<7;i++){const x0=-205+i*31+(hs(i)-.5)*24-(i>3?0:0),y0=428+(hs(i*3)-.5)*30,tb=ss(t,k(-73),k(-66))*(1+lat*1.5),su=EA.io(cl((t-k(-57)-i*.03)/.7)),co=EA.in(cl((t-k(-54))/(k(-52)-k(-54)))),an2=i*TAU/7+(t-k(-57))*(2.2+3.2*su),rr2=mix(195,15,co);const ix=x0+(hs(t*60+i)-.5)*7*tb,iy=y0-Math.abs(Math.sin(t*26+i*2))*11*tb*(1-su);const x=mix(ix,Math.cos(an2)*rr2,su),y=mix(iy,mix(250,130,co)+Math.sin(an2)*rr2*.42,su),z=11+6*hs(i*7);if(su>0){c.save();c.globalCompositeOperation='lighter';const g=c.createRadialGradient(x,y,0,x,y,55);g.addColorStop(0,`rgba(255,215,110,${.75*su})`);g.addColorStop(1,'rgba(255,200,80,0)');c.fillStyle=g;c.fillRect(x-55,y-55,110,110);c.restore()}c.save();c.translate(x,y);c.rotate(hs(i*5)*3+su*(t-k(-57))*(5+i)+(hs(t*60+i*3)-.5)*.2*tb);c.fillStyle=su>.3?'#fff0b8':'#dfe6f2';c.strokeStyle=INK;c.lineWidth=4.5;c.beginPath();c.moveTo(-z*.45,-z*1.7);c.lineTo(z*.5,-z*1.3);c.lineTo(z*.45,z*1.5);c.lineTo(-z*.1,z*1.9);c.lineTo(-z*.55,z);c.closePath();c.fill();c.stroke();c.restore()}
   E.sombra('fr',t);E.dfx(t,'suelo');E.pais('fr',t);E.dfx(t,'top')});{const F=fuerza(t);brasas(t,Math.round(20+80*F),'255,215,130',.8+1.4*F);if(F>.55)E.lineas(t,(F-.55)*.7,540,960,'255,220,140',620,50)}}
 else{const u=t-k(-52);rayos(t,['#1f49c9','#1f49c9','#f4f6ff','#f4f6ff','#d5263a','#d5263a'],540,1010,36,.55);const g=c.createRadialGradient(540,1010,60,540,1010,1050);g.addColorStop(0,'rgba(255,240,190,.75)');g.addColorStop(.35,'rgba(255,210,110,.12)');g.addColorStop(1,'rgba(6,8,32,.7)');c.fillStyle=g;c.fillRect(0,0,W,H);
  mundo(C,()=>{if(t>=k(-48)){const s=EA.back(cl((t-k(-48))/.2)),p=pose('fr',t);c.save();c.translate(p.x,p.y-10);c.rotate(t*.8);c.scale(s,s);c.drawImage(E.img('sol'),-330,-330,660,660);c.restore()}E.dfx(t,'suelo');E.estela('fr',t);E.pais('fr',t);E.dfx(t,'top')});brasas(t,60,'255,225,120',3)}
 const f=cl((t-noche)/.3);if(f<1&&!trans){c.fillStyle=`rgba(3,4,10,${1-f})`;c.fillRect(0,0,W,H)}
 return C}
function escena(t,plano){const C=E.cam(t);const m=t<noche?'fr':'part';
 mundo(C,()=>{E.mapa(t,m);E.dfx(t,'suelo');
  // cruasan suelto
  if(t>=CR.t0&&t<k(-113)){const u=cl((t-CR.t0)/(CR.t1-CR.t0)),x=mix(CR.x0,CR.x1,u),y=mix(CR.y0,CR.y1,u)-Math.sin(u*Math.PI)*190;c.save();c.translate(x,y);c.rotate(u*TAU*1.5);c.drawImage(E.img('cro2'),-84,-62,168,126);c.restore()}
  if(t>=k(-113)&&t<noche)c.drawImage(E.img('cross'),0,222,175,44);
  // sombra de quien cae
  if(t>=k(-39)&&t<k(-36)){const u=ss(t,k(-39),k(-36));c.fillStyle=`rgba(255,205,70,${.3+.4*u})`;c.beginPath();c.ellipse(LX,LY+90,40+150*u,16+62*u,0,0,TAU);c.fill();c.save();c.globalCompositeOperation='lighter';const g=c.createLinearGradient(LX-80,0,LX+80,0);g.addColorStop(0,'rgba(255,200,80,0)');g.addColorStop(.5,`rgba(255,220,120,${.6*u})`);g.addColorStop(1,'rgba(255,200,80,0)');c.fillStyle=g;c.fillRect(LX-80,LY-1500,160,1590);c.restore()}
  for(const i of IDS)E.sombra(i,t);sol(t);
  // torre Eiffel de luz
  const e=Q.EIF;if(t>=e[0]&&t<e[1]+.85){const u=EA.in(cl((t-e[1]+.12)/.12)),ap=EA.back(cl((t-e[0])/.16)),o=t<e[1]?cl((t-e[0])/.08):1-cl((t-e[1]-.35)/.45),h=1000,w=430,y=e[3]-560*(1-u)-(1-ap)*260;c.save();c.translate(e[2],y);c.globalAlpha=o;c.save();c.globalCompositeOperation='lighter';const g=c.createRadialGradient(0,-420,40,0,-420,620);g.addColorStop(0,'rgba(255,200,80,.6)');g.addColorStop(1,'rgba(255,190,60,0)');c.fillStyle=g;c.fillRect(-620,-1050,1240,1260);c.restore();c.drawImage(E.img('eif'),-w/2,-h,w,h);c.restore()}
  // estelas de carrera
  for(const[a,b]of Q.DASH)if(t>a&&t<b+.08)for(const i of['fr','at'])if(i=='fr'||a>k(12))for(let j=4;j>=1;j--){const q=t-j*.022;if(Math.hypot(V(i,'x',q)-V(i,'x',t),V(i,'y',q)-V(i,'y',t))>18)E.pais(i,q,.16)}
  if(t>=Q.ALAS[0]&&t<Q.ALAS[1]+.1)alas(t,'fr',cl((t-Q.ALAS[0])/.1)*cl((Q.ALAS[1]+.1-t)/.1));
  const L=IDS.filter(i=>V(i,'a',t)>0).sort((a,b)=>V(a,'y',t)-V(b,'y',t)+(a=='fr'?1:0));
  if(t>=k(25)&&t<k(42))L.sort((a,b)=>['gb','es','at','de','fr'].indexOf(a)-['gb','es','at','de','fr'].indexOf(b));
  for(const i of L){E.estela(i,t);E.pais(i,t)}
  // capote
  const[q0,q1]=Q.CAPA;if(t>=q0&&t<q1){const u=(t-q0)/(q1-q0),p=pose('fr',t);c.save();c.translate(p.x-20,p.y+70);c.scale(EA.back(cl(u*4)),1);c.fillStyle='#e3172e';c.strokeStyle=INK;c.lineWidth=6;c.beginPath();c.moveTo(-95,-20);c.quadraticCurveTo(0,-45,95,-20);for(let i=0;i<=8;i++)c.lineTo(110-i*27+Math.sin(t*22+i)*7,125+Math.sin(i*2+t*25)*13+u*20);c.closePath();c.fill();c.stroke();c.strokeStyle='rgba(120,0,20,.6)';for(const x of[-50,0,50]){c.beginPath();c.moveTo(x,-20);c.quadraticCurveTo(x+Math.sin(t*20+x)*14,50,x,115);c.stroke()}c.restore()}
  // media chistera volando
  const[s0,sx,sy]=Q.SOMB;if(t>=s0&&t<s0+.8){const u=t-s0;c.save();c.translate(sx+70*u,sy-520*u+900*u*u);c.rotate(u*13);c.fillStyle='#23222c';c.strokeStyle=INK;c.lineWidth=5;c.beginPath();c.moveTo(-43,30);c.lineTo(-46,-26);c.quadraticCurveTo(0,-40,46,-26);c.lineTo(43,28);c.lineTo(20,36);c.lineTo(0,24);c.lineTo(-20,37);c.closePath();c.fill();c.stroke();c.restore()}
  // cruasan al te
  const[m0,m1]=Q.MOJA;if(t>=m0&&t<k(50)){const p=pose('gb',t),mh=mano('gb',t),hx=p.x+mh[0],hy=p.y+mh[1];const u=EA.back(cl((t-m0)/.18)),d=EA.in(cl((t-m1+.1)/.1)),sub=t>m1?Math.sin(cl((t-m1)/.3)*Math.PI)*0:0,y=hy-34-mix(150,38,d)*u-sub;c.save();c.beginPath();c.rect(hx-200,-900,400,900+hy-33+(d<1?300:0));c.clip();c.translate(hx,y+(d>=1?22:0));c.rotate(1.35);c.scale(.62*u,.62*u);c.drawImage(E.img('cro0'),-84,-62,168,126);c.restore();c.fillStyle='#22347f';c.strokeStyle=INK;c.lineWidth=5;c.beginPath();c.arc(hx+4,y-58,16,0,TAU);c.fill();c.stroke();
   if(t>=m1&&t<m1+.45){const v=t-m1;for(let i=0;i<12;i++){const a=(hs(i)-.5)*2.2,q=170+170*hs(i*3);c.fillStyle='#b5672a';c.strokeStyle='#5a2a0c';c.lineWidth=2.5;c.beginPath();c.arc(hx+Math.sin(a)*q*v,hy-34-Math.cos(a)*q*1.5*v+800*v*v,8-v*10,0,TAU);c.fill();c.stroke()}}}
  E.dfx(t,'top')});
 return C}
export function cuadro(t){c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.globalCompositeOperation='source-over';c.fillStyle='#16294a';c.fillRect(0,0,W,H);const osc=t>=noche&&t<luz;const C=osc?oscuro(t):escena(t);
 for(const[a,b,o]of E.SPD)if(t>=a&&t<b)E.lineas(t,o*cl((t-a)/.06)*cl((b-t)/.06),540,960,'255,255,255',560);
 if(!osc){const g=c.createRadialGradient(540,960,620,540,960,1230);g.addColorStop(0,'rgba(6,10,28,0)');g.addColorStop(1,'rgba(6,10,28,.62)');c.fillStyle=g;c.fillRect(0,0,W,H);if(t>k(-36))brasas(t,26,'255,215,110',2);
  if(t>=k(50)){c.save();c.globalAlpha=.3;c.globalCompositeOperation='lighter';E.lineas(t,.9,540,960,'120,160,255',500,60);c.restore()}
  if(t>13.75&&t<noche){c.fillStyle=`rgba(3,4,10,${ss(t,13.8,14.22)})`;c.fillRect(0,0,W,H)}}
 // cuadro de impacto: siluetas
 for(const[a,d,col]of IMP)if(t>=a-1e-6&&t<a+d){const B=t<a+d*.5;c.save();c.fillStyle=B?'#ffffff':col;c.fillRect(0,0,W,H);E.lineas(t,1,540,960,B?hex(col):'255,255,255',300,90);c.restore();mundo(C,()=>{for(const i of IDS)if(V(i,'a',t)>0)E.pais(i,t);E.dfx(t,'top')})}
 for(const[a,o,d,col]of E.FLA){const u=t-a;if(u>=0&&u<d*4){c.globalAlpha=o*Math.exp(-u/d);c.fillStyle=col;c.fillRect(0,0,W,H);c.globalAlpha=1}}
 E.textos(t,C)}
const hex=s=>[1,3,5].map(i=>parseInt(s.slice(i,i+2),16)).join(',');
