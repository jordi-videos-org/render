// play.mjs V render f0 f1 out | foto t... : cuantos paises caben
import * as E from './eng.mjs';import {spawn} from 'child_process';import fs from 'fs';
const{c,W,H,cl,mix,ss,sm,eo,back,pop,txt,ic,caja,TAU,S2,INK,YEL,RED,GRE,CRE,GO,WG,hs,Path2D,createCanvas}=E;
const V=process.argv[2],G=E.J(V+'/G.json'),T=E.J(V+'/tl.json'),L=T.L,EV=T.E,A=G.A,vl=V.toLowerCase();
const PAIS={DE:'GERMANY',IT:'ITALY'}[V],AD={DE:'GERMANYS',IT:'ITALYS'}[V],FU={DE:'DESTATIS 2025',IT:'ISTAT'}[V];
const NM=Object.fromEntries(`PL Poland|FR France|DK Denmark|LU Luxembourg|BE Belgium|NL Netherlands|CH Switzerland|CZ Czechia|AT Austria|ES Spain|SE Sweden|NO Norway|FI Finland|SI Slovenia|ME Montenegro|AD Andorra|MT Malta|LI Liechtenstein|SM San Marino|MC Monaco|VA Vatican City|GB United Kingdom|IE Ireland|EE Estonia|LV Latvia|LT Lithuania|IS Iceland|RO Romania|BG Bulgaria|GR Greece|RS Serbia|BA Bosnia & Herzegovina|HR Croatia|AL Albania|JP Japan|VN Vietnam|PH Philippines|BD Bangladesh|KP North Korea|KR South Korea|TW Taiwan|LK Sri Lanka|BT Bhutan|TL Timor-Leste|BN Brunei|SG Singapore|MV Maldives|SA Saudi Arabia|OM Oman|KW Kuwait|QA Qatar|CY Cyprus|LB Lebanon|DZ Algeria|CG Rep. of the Congo|GM The Gambia|MU Mauritius|KM Comoros|ST São Tomé & Príncipe|SC Seychelles|CU Cuba|DO Dominican Republic|HT Haiti|BS The Bahamas|JM Jamaica|TT Trinidad & Tobago|DM Dominica|LC Saint Lucia|AG Antigua & Barbuda|BB Barbados|VC St. Vincent & Gren.|GD Grenada|KN St. Kitts & Nevis|CL Chile|AR Argentina|EC Ecuador|CR Costa Rica|SV El Salvador|AU Australia|NZ New Zealand|SB Solomon Islands|FJ Fiji|VU Vanuatu|WS Samoa|KI Kiribati|TO Tonga|FM Micronesia|PW Palau|MH Marshall Islands|TV Tuvalu|NR Nauru|IN India|BR Brazil|US United States|RU Russia|IT Italy|DE Germany|PS Palestine|XK Kosovo|CV Cape Verde|MG Madagascar|CI Ivory Coast|GW Guinea-Bissau|GQ Equatorial Guinea|BF Burkina Faso|BI Burundi|UA Ukraine|SK Slovakia|KZ Kazakhstan|KG Kyrgyzstan|GE Georgia|AZ Azerbaijan|AM Armenia|GT Guatemala|HN Honduras|NI Nicaragua|SZ Eswatini|IL Israel|BZ Belize|DJ Djibouti|MK North Macedonia|RW Rwanda|TN Tunisia|EG Egypt|AE United Arab Emirates|JO Jordan|BH Bahrain|GA Gabon|LS Lesotho|UY Uruguay|PA Panama`.split('|').map(s=>[s.slice(0,2),s.slice(3)]));
const fn=n=>Math.round(n).toString().replace(/\B(?=(\d{3})+$)/g,',');
const M=new E.Mapa(V);await M.carga([V+'w',V+'n']);await E.carga({sn:`assets/sn_${V}n.webp`});
const us=new Set([V]);for(const e of EV)if(e.c)us.add(e.c);for(const k of us){if(!NM[k])throw Error('nombre '+k);await E.band(k.toLowerCase());await E.bola(k.toLowerCase())}
const fl=k=>E.img('f_'+k.toLowerCase());
// ---- caminos
const pth=a=>{const p=new Path2D();for(const h of a){h.forEach(([x,y],i)=>i?p.lineTo(x,y):p.moveTo(x,y));p.closePath()}return p};
const TP=pth(G.tp),SP={};const sil=k=>SP[k]??=pth(G.S[k].p);
// bandera sobre caja, sin estirar de mas
function flagBox(g,k,[x0,y0,x1,y1],mx=1.75){const im=fl(k),w=x1-x0,h=y1-y0;let r=(w/h)/(4/3),sx=0,sy=0,sw=1024,sh=768;if(r>mx){sh=768*mx/r;sy=(768-sh)/2}else if(r<1/mx){sw=1024*r*mx;sx=(1024-sw)/2}g.drawImage(im,sx,sy,sw,sh,x0,y0,w,h)}
const PX={};function pix(k){if(!PX[k]){const q=createCanvas(64,48),z=q.getContext('2d');z.drawImage(fl(k),0,0,64,48);PX[k]=z.getImageData(0,0,64,48).data}return PX[k]}
const colAt=(k,u,v)=>{const d=pix(k),i=(Math.min(47,Math.max(0,v*48|0))*64+Math.min(63,Math.max(0,u*64|0)))*4;return`rgb(${d[i]},${d[i+1]},${d[i+2]})`};
// ---- capa del objetivo (km -> px)
const[bx0,by0,bx1,by1]=G.tb,pad=12,KP=1.75,LW=Math.ceil((bx1-bx0+2*pad)*KP),LH=Math.ceil((by1-by0+2*pad)*KP);
const lienzo=()=>{const q=createCanvas(LW,LH),z=q.getContext('2d');z.scale(KP,KP);z.translate(pad-bx0,pad-by0);z.imageSmoothingQuality='high';return[q,z]};
const hexP=(z,x,y,h)=>{for(let a=0;a<6;a++){const X=x+h*S2(a*Math.PI/3),Y=y+h*Math.cos(a*Math.PI/3);a?z.lineTo(X,Y):z.moveTo(X,Y)}z.closePath()};
const[vacQ,vac]=lienzo();vac.save();vac.clip(TP);{const g=vac.createLinearGradient(0,by0,0,by1);g.addColorStop(0,'#9be86a');g.addColorStop(1,'#56bd4a');vac.fillStyle=g;vac.fillRect(bx0-9,by0-9,bx1-bx0+18,by1-by0+18);vac.strokeStyle='rgba(20,70,30,.2)';vac.lineWidth=.45;vac.beginPath();for(const[x,y]of G.C)hexP(vac,x,y,G.h);vac.stroke()}vac.restore();
const relieve=z=>{const[X,Y,w,h]=M.capas.find(q=>q.k==V+'n').b;z.save();z.clip(TP);z.globalAlpha=.42;z.drawImage(E.img('sn'),X,Y,w,h);z.restore()};
const PC=new Map();const pcam=o=>{if(!PC.has(o))PC.set(o,o.p?pth(o.p):null);return PC.get(o)};
function pieza(z,k,o,lw=1.1){const p=pcam(o);if(!p)return;z.save();z.clip(p);flagBox(z,k,o.b);z.restore();z.lineJoin='round';z.strokeStyle='rgba(12,20,34,.85)';z.lineWidth=lw;z.stroke(p)}
// ---- colocaciones por ronda: tiempo de llegada
const RO=G.R.map(()=>[]);{const ix={};for(const e of EV)if(e.k=='fit'||e.k=='fast'){const r=e.r,j=ix[r]=(ix[r]??-1)+1,o=G.R[r].o[j];if(!o||o.k!=e.c)throw Error('orden '+r+' '+e.c);const t0=e.k=='fast'?e.t+(e.d>.5?.24:.14):e.t;RO[r].push({k:e.c,o,t0,t1:t0+e.d*(e.k=='fast'?.75:1),d:e.d*(e.k=='fast'?.75:1),a:A[e.c],fast:e.k=='fast'})}}
const cap={};let capN=0;function capa(r,n){const q=cap[r]??=(()=>{for(const k in cap)delete cap[k];const[a,z]=lienzo();z.drawImage(vacQ,bx0-pad,by0-pad,LW/KP,LH/KP);return{a,z,n:0}})();if(q.n>n){delete cap[r];return capa(r,n)}while(q.n<n){const x=RO[r][q.n++];pieza(q.z,x.k,x.o)}return q.a}
// ---- estados en el tiempo
const ron=[];for(const e of EV)if(!ron.length||ron.at(-1).r!=e.r)ron.push({r:e.r,t:e.t});const rEn=t=>{let q=ron[0];for(const x of ron)if(x.t<=t)q=x;return q};
const SEC=EV.filter(e=>e.k=='sec');const secEn=t=>SEC.filter(e=>e.t<=t).at(-1);
// apariciones de paises: show -> fit/no
const AP=[];EV.forEach((e,i)=>{if(e.k!='show')return;const n=EV.slice(i+1).find(x=>(x.k=='fit'||x.k=='no')&&x.c==e.c);const sg=EV.slice(i+1).find(x=>x.t>n.t+.3&&['show','fast','sec','clear','clones','giant','fin'].includes(x.k));AP.push({k:e.c,t0:e.t,no:n.k=='no',tf:n.t,d:n.d||0,fin:n.k=='no'?Math.max(n.t+1.1,(sg?.t??1e9)-.05):n.t+n.d})});
for(const e of EV)if(e.k=='fast'){const t0=e.t,x=RO[e.r].find(q=>q.k==e.c&&Math.abs(q.t0-(e.t+(e.d>.5?.24:.14)))<1e-6);AP.push({k:e.c,t0,tf:x.t0,d:x.d,fin:x.t1,fast:1,st:e.st})}
AP.sort((a,b)=>a.t0-b.t0);
// ---- camara: solo escala; el objetivo queda siempre a la derecha
const tw=bx1-bx0,th=by1-by0,SB=Math.min(H*.775/th,W*.40/tw),tcx=(bx0+bx1)/2,tcy=(by0+by1)/2;
const CX=.705,CY=.565,IX=.285,IY=.53;
const escala=k=>{const b=G.S[k].b,w=b[2]-b[0],h=b[3]-b[1];return Math.min(SB,H*.66/h,W*.42/w)};
const KS=[[0,0,0,1/ (AP[0]?Math.min(escala(AP[0].k),SB):SB)]];{let u=null;for(const a of AP){if(a.t0<=0){u=a;continue}const s=a.fast?SB:escala(a.k);KS.push([Math.max(0,a.t0-.32),0,0,1/s]);u=a}}
for(const e of EV)if(['sec','clones','titulo','fin'].includes(e.k)&&e.t>0)KS.push([Math.max(.01,e.t-.05),0,0,1/SB]);
for(const a of AP)if(!a.fast&&a.no&&escala(a.k)<SB*.5){if(!AP.some(b=>b!=a&&b.t0>a.fin-.6&&b.t0<a.fin+.9))KS.push([a.fin+.05,0,0,1/SB])}
for(const a of AP)if(!a.fast&&!a.no&&escala(a.k)<SB*.85&&!AP.some(b=>b!=a&&b.t0>a.fin-.6&&b.t0<a.fin+.7))KS.push([a.fin+.02,0,0,1/SB]);
KS.sort((a,b)=>a[0]-b[0]);{for(let i=KS.length-1;i>0;i--)if(KS[i][0]-KS[i-1][0]<.02)KS.splice(i-1,1)}
const NF=Math.ceil(T.total*60)+2,CAM=E.pista(KS,NF,5.2);
const Sen=t=>1/CAM[Math.min(NF-1,Math.max(0,Math.floor(t*60)))*3+2];
const pon=(t)=>{const s=Sen(t);M.cam=[tcx-(CX-.5)*W/s+S2(t*.31)*5/s,tcy-(CY-.5)*H/s+S2(t*.43)*4/s,W/s];return s};
const hab=(t,q)=>{const l=L.find(l=>l.a-.02<=t&&t<l.b&&(!q||l.q==q));return l};
const talk=t=>cl((T.env[Math.min(T.env.length-1,Math.floor(t*50))]||0)*1.35);
const lleno=(r,t)=>{let s=0,n=0;for(const x of RO[r]){const u=cl((t-x.t0)/x.d);s+=x.a*eo(u);if(t>=x.t1-.02)n++}return[s,n]};
const bocaT=(t,q)=>{const l=hab(t,q);return l?Math.max(.12,talk(t)):0};
// ---- bocadillo del que habla
const tira=[];
function burbuja(t,q,x,y,col){const l=L.find(l=>l.q==q&&l.a-.05<=t&&t<l.b+.25);if(!l)return;tira.push(()=>{E.bocad.dr=V=='IT'&&q=='it'&&!GIG.some(g=>g.t<=t&&t<g.t+12)?W-530:W-30;const n=l.s.split(' ').length,vis=cl((t-l.a)/(l.b-l.a)*1.12)*n+.6;E.bocad(l.s.replace(/\.\.\. a/,'... a'),x,y,{k:pop(t-l.a+.05,l.b-l.a+.3,.22,.15),z:43,mw:520,vis})})}
// ---- pais en pantalla: silueta con bandera, cara y sombra
function silueta(k,x,y,s,t,{rot=0,kx=1,rec=null,tin=0,a=1,cara=1,m='normal',look=[1,0]}={}){const q=G.S[k],p=sil(k),z=s;c.save();c.globalAlpha*=a;c.translate(x,y);c.rotate(rot);c.scale(z*kx,z*(2-kx));
 if(rec!=null){c.beginPath();c.rect(rec,q.b[1]-9e3/z,1e5,2e4/z+1e5);c.clip()}
 c.save();c.translate(9/z,14/z);c.fillStyle='rgba(6,14,28,.38)';c.fill(p);c.restore();c.lineJoin='round';c.strokeStyle=INK;c.lineWidth=11/z;c.stroke(p);c.strokeStyle='#fff';c.lineWidth=5.5/z;c.stroke(p);
 c.save();c.clip(p);flagBox(c,k,q.b);const g=c.createLinearGradient(q.b[0],q.b[1],q.b[2],q.b[3]);g.addColorStop(0,'rgba(255,255,255,.2)');g.addColorStop(.5,'rgba(255,255,255,0)');g.addColorStop(1,'rgba(6,14,40,.3)');c.fillStyle=g;c.fillRect(q.b[0],q.b[1],q.b[2]-q.b[0],q.b[3]-q.b[1]);if(tin){c.fillStyle=`rgba(232,40,50,${tin})`;c.fillRect(q.b[0],q.b[1],q.b[2]-q.b[0],q.b[3]-q.b[1])}c.restore();
 if(cara&&rec==null){const R=cl(q.r*z*.62,17,118);c.scale(1/z,1/z);const v=E.mov(k.toLowerCase(),t);E.cara(q.c[0]*z+v.x*R,q.c[1]*z+v.y*R*.7,R,t,k.toLowerCase(),{m,look,talk:bocaT(t,k.toLowerCase()),rot:v.r*.35})}
 c.restore();return[x+q.c[0]*z*kx,y+q.c[1]*z-cl(q.r*z*.62,17,118)*.9]}
// ---- hexagonos en vuelo
function vuelo(x,s,t,ox,oy,zs){const u=(t-x.t0)/x.d,o=x.o,sr=G.SRC[x.k],q=G.S[x.k].b,n=o.ix.length;if(!n)return;const[X0,Y0]=M.px([0,0]),b=o.b,zo=zs/s;const hh=G.h*s;const lib=.5;
 // agrupa por color
 const lote=new Map();const m=sr?sr.length:0;
 for(let i=0;i<n;i++){const f=i/n,w=(u-f*lib)/(1-lib);if(w<=0)continue;const C=G.C[o.ix[i]],dx=C[0]*s+X0,dy=C[1]*s+Y0;let px,py,h=hh;
  if(w>=1){px=dx;py=dy}else{const src=m?sr[Math.min(m-1,Math.floor(f*m))]:[(hs(i*3.1)-.5)*(q[2]-q[0]),(hs(i*7.7)-.5)*(q[3]-q[1])];const e=w*w*(3-2*w),ax=ox+src[0]*zs,ay=oy+src[1]*zs;px=mix(ax,dx,e);py=mix(ay,dy,e)-S2(w*Math.PI)*(70+60*hs(i*1.7));h=mix(G.h*Math.min(zs,s*3),hh,e)*(1+.35*S2(w*Math.PI))}
  const col=colAt(x.k,(C[0]-b[0])/(b[2]-b[0]),(C[1]-b[1])/(b[3]-b[1]));let l=lote.get(col);if(!l)lote.set(col,l=[]);l.push(px,py,h*1.04)}
 c.save();for(const[col,l]of lote){c.beginPath();for(let i=0;i<l.length;i+=3)hexP(c,l[i],l[i+1],l[i+2]);c.fillStyle=col;c.fill();c.strokeStyle='rgba(10,18,32,.28)';c.lineWidth=1;c.stroke()}c.restore()}
// ---- objetivo
function objetivo(t,s,r,vac_){const n=RO[r].filter(x=>t>=x.t1).length;const[x0,y0]=M.px([bx0-pad,by0-pad]);const P=k=>{c.save();const[a,b]=M.px([0,0]);c.translate(a,b);c.scale(s,s);k();c.restore()};
 P(()=>{c.lineJoin='round';c.strokeStyle='rgba(4,12,26,.4)';c.lineWidth=26/s;c.stroke(TP);c.strokeStyle=INK;c.lineWidth=13/s;c.stroke(TP);c.strokeStyle='#fff';c.lineWidth=7/s;c.stroke(TP)});
 if(vac_!=null){c.save();c.drawImage(capa(r,n),x0,y0,LW/KP*s,LH/KP*s);c.restore()}else c.drawImage(capa(r,n),x0,y0,LW/KP*s,LH/KP*s);
 return P}
function relieveP(P){P(()=>relieve(c))}
function caraT(t,s,r,mood){const R=cl(G.r*s*(V=='IT'?1.12:.72),20,118),[x,y]=M.px(G.c),v=E.mov(vl,t),ob=AP.filter(a=>a.t0<=t&&t<a.fin).at(-1);const l=hab(t,vl);const m=mood||'normal';E.cara(x+v.x*R*.6,y+v.y*R*.6,R,t,vl,{m,look:ob?[-1,0]:[S2(t*.7)*.5,0],talk:l?Math.max(.12,talk(t)):0,rot:v.r*.4});burbuja(t,vl,x,y-R*.95)}
// ---- HUD
function hud(t,r,cl_=null){let alfa=1,[s,n]=lleno(r,t);if(cl_){n=cl_[0];s=cl_[1]}const w=476,x=W-w-34,y=30,h=164,p=s/G.T;const l=RO[r].findLast(q=>t>=q.t1-.02&&t<q.t1+.3);const k=1+(l?.1*S2((t-l.t1+.02)/.32*Math.PI):0);c.save();c.globalAlpha*=alfa;caja(x,y,w,h,{r:24,f:'#fffaf0'});c.save();E.rr(x+20,y+18,60,42,7);c.clip();c.drawImage(fl(V),x+20,y+18,60,42);c.restore();E.rr(x+20,y+18,60,42,7);c.strokeStyle=INK;c.lineWidth=3;c.stroke();txt('INSIDE '+PAIS,x+94,y+41,31,{f:INK,lw:0,al:'left'});txt(n>999?'':String(n),x+w-26,y+46,66,{f:GRE,lw:.14,al:'right',k});
 E.rr(x+20,y+80,w-40,36,18);c.fillStyle='#dfe5ec';c.fill();c.save();E.rr(x+20,y+80,w-40,36,18);c.clip();const cc=p>.995?'#ff3d6e':p>.85?'#ff9a1a':'#39b54a';c.fillStyle=cc;c.fillRect(x+20,y+80,(w-40)*cl(p),36);c.fillStyle='rgba(255,255,255,.3)';c.fillRect(x+20,y+82,(w-40)*cl(p),11);c.restore();E.rr(x+20,y+80,w-40,36,18);c.strokeStyle=INK;c.lineWidth=4;c.stroke();const pc=p*100;txt((pc>=99.9999?'100':pc>=99?(Math.floor(pc*100)/100).toFixed(2):pc.toFixed(1))+'% FULL',x+w/2,y+98,27,{lw:.24});txt(fn(Math.max(0,G.T-s))+' km² free',x+w/2,y+138,24,{f:'#4a5668',lw:0});c.restore()}
function chip(t){const e=secEn(t);if(!e||t<e.t+1.1)return;const k=pop(t-e.t-1.1);const a=e.tipo=='FINAL'?'FINAL ROUND':'ROUND '+e.n;c.save();c.translate(34,30);c.scale(k,k);const w1=E.an(a,34)+44,w2=E.an(e.tit,34)+44;caja(0,0,w1+w2,64,{r:18,f:'#fffaf0'});c.save();E.rr(0,0,w1+w2,64,18);c.clip();c.fillStyle=RED;c.fillRect(0,0,w1,64);c.restore();E.rr(0,0,w1+w2,64,18);c.strokeStyle=INK;c.lineWidth=6;c.stroke();txt(a,w1/2,33,34,{lw:0});txt(e.tit,w1+w2/2,33,34,{f:INK,lw:0});c.restore()}
function ficha(t,a){const k=pop(t-a.t0-.1,1e9,.25);if(k<=0)return;const n=NM[a.k].toUpperCase(),w=Math.max(E.an(n,40),E.an(fn(A[a.k])+' km²',29))+162,no=a.no&&t>a.tf+.3,si=!a.no&&t>a.tf+a.d*.75;c.save();c.translate(34,H-36);c.scale(k,k);caja(0,-104,w+(no||si?70:0),104,{r:20,f:no?'#ffd9dc':si?'#dcf7dd':'#fffaf0'});E.rr(18,-82,84,60,8);c.save();c.clip();c.drawImage(fl(a.k),18,-82,84,60);c.restore();E.rr(18,-82,84,60,8);c.strokeStyle=INK;c.lineWidth=3;c.stroke();txt(n,120,-68,40,{f:INK,lw:0,al:'left'});txt((A[a.k]<1?'0.44':fn(A[a.k]))+' km²',120,-28,29,{f:'#4a5668',lw:0,al:'left'});if(no||si){c.save();c.translate(w+20,-52);const q=pop(t-(no?a.tf+.3:a.tf+a.d*.75));c.scale(q,q);c.fillStyle=no?RED:GRE;c.beginPath();c.arc(0,0,33,0,TAU);c.fill();c.strokeStyle='#fff';c.lineWidth=9;c.lineCap='round';c.lineJoin='round';c.beginPath();if(no){c.moveTo(-12,-12);c.lineTo(12,12);c.moveTo(12,-12);c.lineTo(-12,12)}else{c.moveTo(-15,1);c.lineTo(-4,12);c.lineTo(15,-11)}c.stroke();c.restore()}c.restore()}
function sello(t,a,r){const u=t-a.tf-.42;if(u<0||t>a.fin)return;const[s]=lleno(r,t),d=A[a.k]-(G.T-s),k=pop(u,a.fin-a.tf-.42,.24,.15)*(1+.5*Math.exp(-u*16));c.save();c.translate(W*IX,H*.745);c.rotate(-.055);c.scale(k,k);const z=E.an("DOESN'T FIT!",84)+90;c.fillStyle='rgba(6,14,28,.4)';E.rr(-z/2+8,-86+12,z,168,22);c.fill();E.rr(-z/2,-86,z,168,22);c.fillStyle=RED;c.fill();c.lineWidth=8;c.strokeStyle='#fff';c.stroke();txt("DOESN'T FIT!",0,-26,84,{lw:.14});txt(fn(d)+' km² too big',0,44,46,{f:'#ffe14d',lw:.18});c.restore()}
// lista de los que ya estan dentro
function lista(t,r,a=1,fin=false){const N=RO[r].filter(x=>t>=x.t1-.05);if(!N.length||a<=0)return;const T_=RO[r].length,col=T_>24?9:T_>12?6:Math.min(4,Math.max(2,Math.ceil(Math.sqrt(T_)))),fw=T_>24?(V=='IT'?76:86):T_>12?112:T_>6?132:168,fh=fw*.7,gx=fw+14,gy=fh+14,fil=Math.ceil(T_/col),x0=V=='IT'&&T_>24?40:W*IX-(col*gx-14)/2,y0=T_>24?170:H*.47-(fil*gy)/2;c.save();c.globalAlpha*=a;if(T_<=24)txt('INSIDE: '+N.length,W*IX,y0-52,56,{});N.forEach((x,i)=>{const X=x0+(i%col)*gx,Y=y0+Math.floor(i/col)*gy,k=pop(t-x.t1+.05,1e9,.25);c.save();c.translate(X+fw/2,Y+fh/2);c.scale(k,k);E.rr(-fw/2,-fh/2,fw,fh,8);c.save();c.clip();c.drawImage(fl(x.k),-fw/2,-fh/2,fw,fh);c.restore();c.strokeStyle=INK;c.lineWidth=4.5;E.rr(-fw/2,-fh/2,fw,fh,8);c.stroke();c.restore()});c.restore()}
// ---- fondo mar para los gigantes
function mar(t){const g=c.createLinearGradient(0,0,0,H);g.addColorStop(0,'#2f7fb8');g.addColorStop(1,'#1b4f80');c.fillStyle=g;c.fillRect(0,0,W,H);c.strokeStyle='rgba(255,255,255,.22)';c.lineWidth=3;c.lineCap='round';for(let i=0;i<70;i++){const x=(hs(i*3.3)*2200+t*(8+12*hs(i)))%2100-90,y=hs(i*7.1)*H,l=20+26*hs(i*2.2);c.globalAlpha=.35+.4*Math.abs(S2(t*.8+i));c.beginPath();c.moveTo(x,y);c.quadraticCurveTo(x+l/2,y-9,x+l,y);c.stroke()}c.globalAlpha=1}
const GIG=EV.filter(e=>e.k=='giant');
function gigante(t,e,u){mar(t);const k=e.c,q=G.S[k],w=q.b[2]-q.b[0],h=q.b[3]-q.b[1],s=Math.min(W*.80/w,H*.66/h),g=G.GI[k],en=back(cl(u/.45)),x=W*.5,y=H*.565;const v=cl((u-.62)/e.d),n=Math.round(g.n*Math.pow(v,.85));
 c.save();c.translate(x,y);c.scale(en,en);c.translate(-x,-y);silueta(k,x,y,s,t,{cara:0});c.save();c.translate(x,y);c.scale(s,s);c.clip(sil(k));for(let i=0;i<n;i++){const o=g.o[i];const vi=Math.pow((i+1)/g.n,1/.85)*e.d+.62,z=back(cl((u-vi+.05)/.2));const mx=(o.b[0]+o.b[2])/2,my=(o.b[1]+o.b[3])/2;c.save();c.translate(mx,my);c.scale(z,z);c.translate(-mx,-my);pieza(c,V,o,4/s);c.restore()}c.restore();
 const R=cl(q.r*s*.6,40,120),X=x+q.c[0]*s,Y=y+q.c[1]*s,m=E.mov(k.toLowerCase(),t);E.cara(X+m.x*R*.5,Y+m.y*R*.4,R,t,k.toLowerCase(),{m:v>=1?'orgullo':'normal',talk:bocaT(t,k.toLowerCase())});burbuja(t,k.toLowerCase(),X,Y-R);c.restore();
 const kk=pop(u-.5);if(n>0){txt(`${n} ${n==1?PAIS:AD}`,W/2,H*.915,118,{g:GO,k:kk*(1+(v>=1?.12*Math.exp(-(u-.62-e.d)*7):0))})}
 // cartel del pais
 const nn=NM[k].toUpperCase(),z=E.an(nn,56)+150;c.save();c.translate(W/2-z/2,34);c.scale(1,cl(u/.3));caja(0,0,z,92,{r:22,f:'#fffaf0'});c.save();E.rr(20,17,84,58,8);c.clip();c.drawImage(fl(k),20,17,84,58);c.restore();txt(nn,120,48,56,{f:INK,lw:0,al:'left'});c.restore();
 // el protagonista mira desde la esquina
 const l=hab(t,vl);{const sx=W-170,sy=H-210,S=260/Math.max(tw,th);c.save();c.translate(sx,sy);c.scale(S,S);c.translate(-tcx,-tcy);c.lineJoin='round';c.strokeStyle=INK;c.lineWidth=12/S;c.stroke(TP);c.strokeStyle='#fff';c.lineWidth=6/S;c.stroke(TP);c.save();c.clip(TP);flagBox(c,V,G.tb);c.restore();c.restore();E.cara(sx,sy,46,t,vl,{m:u>1.5?'sorpresa':'normal',look:[-1,-.3],talk:l?Math.max(.12,talk(t)):0});burbuja(t,vl,sx-20,sy-60)}}
// ---- clones
const CLO=EV.filter(e=>e.k=='clones');
function clones(t,s,e,P){const u=t-e.t,v=cl((u-.15)/e.d);if(e.c=='VA'){const n=Math.floor(G.T/.44*Math.pow(v,1.6));const x=mix(bx0-2,bx1+2,v);P(()=>{c.save();c.clip(TP);c.beginPath();c.rect(bx0-5,by0-5,x-bx0+5,by1-by0+10);c.clip();const ps=26;for(let i=bx0;i<bx1;i+=ps)for(let j=by0;j<by1;j+=ps)c.drawImage(fl('VA'),i,j,ps-1,ps-1);c.restore()});return n}
 const g=G.CL[e.c],n=Math.round(g.n*Math.pow(v,.9));P(()=>{for(let i=0;i<n;i++){const o=g.o[i],vi=Math.pow((i+1)/g.n,1/.9)*e.d+.15,z=back(cl((u-vi+.05)/.2)),mx=(o.b[0]+o.b[2])/2,my=(o.b[1]+o.b[3])/2;c.save();c.translate(mx,my);c.scale(z,z);c.translate(-mx,-my);pieza(c,e.c,o,1.1);c.restore()}});return n}
// ---- titulo y dato
const TI=EV.find(e=>e.k=='titulo'),DA=EV.find(e=>e.k=='dato'),FI=EV.find(e=>e.k=='fin'),CLR=EV.filter(e=>e.k=='clear'||e.k=='sec');
export function cuadro(t){c.setTransform(E.SC,0,0,E.SC,0,0);tira.length=0;E.bocad.top=20;E.bocad.dr=W-30;
 const g=GIG.filter(e=>e.t<=t).at(-1),sg=g&&EV.find(e=>e.t>g.t+.01&&['sec','giant'].includes(e.k));
 if(g&&t<(sg?.t??1e9)){const u=t-g.t;gigante(t,g,u);chip(t);tira.forEach(f=>f());E.G(()=>{});vin(t);tarjeta(t);return}
 let{r,t:tr}=rEn(t);const s=pon(t);M.fondo(t);c.fillStyle='rgba(8,24,54,.44)';c.fillRect(0,0,W,H);
 const P=objetivo(t,s,r);
 // al cambiar de ronda, lo anterior se vacia deshaciendose
 const lim=t-tr;const pr=ron.findIndex(x=>x.r==r&&x.t==tr)-1;if(pr>=0&&lim<.5&&RO[ron[pr].r].length&&RO[r]!=RO[ron[pr].r]){const R0=ron[pr].r,w=sm(lim/.5);P(()=>{c.save();c.beginPath();c.rect(bx0-9,mix(by0,by1,w),bx1-bx0+18,by1-by0+20);c.clip();c.clip(TP);for(const x of RO[R0])pieza(c,x.k,x.o);c.restore()})}
 const e=CLO.filter(e=>e.t<=t).at(-1),ec=e&&e.r==r?e:null;let nc=0;if(ec)nc=clones(t,s,ec,P);
 const[sm_,nd]=lleno(r,t),act=AP.filter(a=>a.t0<=t&&t<a.fin+(a.no?.0:.0));const mos=act.filter(a=>!a.fast),fas=act.filter(a=>a.fast);
 const vol=RO[r].filter(x=>t>=x.t0&&t<x.t1);
 if(TI){const u=t-TI.t;const q=ss(u,0,.35)*(1-ss(u,TI.d-.1,TI.d+.4));if(q>0)P(()=>{c.save();c.clip(TP);c.beginPath();c.rect(bx0-5,by0-5,(tw+10)*q,th+10);c.clip();flagBox(c,V,G.tb);c.restore()})}
 relieveP(P);
 // paises de dentro que hablan
 for(const l of L)if(l.q!='na'&&l.q!=vl&&l.a-.05<=t&&t<l.b+.25&&!mos.some(a=>a.k.toLowerCase()==l.q)){let o=null;if(ec&&ec.c.toLowerCase()==l.q)o=G.CL[ec.c]?.o[Math.floor(G.CL[ec.c].n*.3)];else o=RO[r].find(x=>x.k.toLowerCase()==l.q)?.o;if(o?.b){const[a,b]=M.px([(o.b[0]+o.b[2])/2,(o.b[1]+o.b[3])/2]),R=cl(Math.min(o.b[2]-o.b[0],o.b[3]-o.b[1])*s*.42,34,72);c.save();c.beginPath();c.arc(a,b,R*1.15,0,TAU);c.save();c.clip();c.drawImage(E.img('b_'+l.q),a-R*1.15,b-R*1.15,R*2.3,R*2.3);c.restore();c.lineWidth=6;c.strokeStyle='#fff';c.stroke();c.lineWidth=2.5;c.strokeStyle=INK;c.stroke();c.restore();E.cara(a,b,R*.95,t,l.q,{m:'feliz',talk:bocaT(t,l.q)});burbuja(t,l.q,a,b-R*1.1)}}
 const p=sm_/G.T;let md=p>.93?'miedo':p>.8?'duda':'normal';if(mos.some(a=>a.no&&t>a.tf+.4))md='risa';if(FI&&t>FI.t)md='miedo';if(r==G.R.length-1&&p<.4)md='orgullo';if(p>=.9999&&secEn(t)?.tit=='THE PERFECT FIT')md=V=='DE'&&t>(L.find(l=>l.id=='p9')?.a??1e9)?'duda':'feliz';
 // lista de dentro cuando no hay nadie delante
 const fin=secEn(t)?.tipo=='FINAL';const libre=1-Math.max(0,...AP.map(a=>a.fast&&RO[r].length>12?0:ss(t,a.t0-.35,a.t0-.1)*(1-ss(t,a.fin+.05,a.fin+.3))));const ti=TI&&t>TI.t-.3&&t<(DA.t+DA.d+.0),sc=secEn(t),cart=sc&&t<sc.t+1.4;
 if(!ti&&!ec&&!cart&&!(FI&&t>FI.t))lista(t,r,fin?1:libre);
 const vis=!FI||t<FI.t;
 caraT(t,s,r,md);
 for(const a of act){const q=G.S[a.k],mn=a.fast?(RO[r].length>12?96:190):290,mh=Math.max((q.b[2]-q.b[0]),(q.b[3]-q.b[1]))*s;let zs=s*Math.max(1,mn/mh);const zoom=zs/s,u=t-a.t0,peq=fin&&zoom>=1&&a.fast;
  let x=W*IX,y=fin?H*.80:H*IY;if(a.fast&&!fin&&RO[r].length>12)y=H*.80;if(fin&&!a.fast){y=H*.785;zs=Math.min(zs,H*.30/(q.b[3]-q.b[1]))}
  const en=back(cl(u/(a.fast?.2:.42)));let ox=x-(1-en)*(a.fast?160:W*.45),oy=y,rot=0,kx=1,tin=0,m='normal';
  if(a.no){const w=t-a.tf;if(w>0){m=w<.42?'orgullo':'triste';const[cx_,cy_]=M.px(G.c);const f=w<.3?ss(w,0,.3):w<.42?1:1-back(cl((w-.42)/.34))*1;const d=.62;ox=mix(x,mix(x,cx_,d),f);oy=mix(y,mix(y,cy_,d),f);tin=w>.36?.30*cl(1.6-(w-.4)*.7):0;kx=w>.3&&w<.5?.86:1;rot=w>.42?S2(w*26)*.07*Math.exp(-(w-.42)*4):0;const o=a.fin-t;if(o<.28){oy+=(1-o/.28)**2*H*.7;rot+=(1-o/.28)*.5}}}else if(u>.5||a.fast)m='feliz';
  const w=a.no?0:(t-a.tf)/a.d;
  if(w>=0&&!a.no){const q0=G.S[a.k].b,re=mix(q0[0]-2,q0[2]+2,cl(w/.5));if(w<.52)silueta(a.k,ox,oy,zs,t,{rec:re,cara:0})}
  else{const[fx,fy]=silueta(a.k,ox,oy,zs,t,{rot,kx,tin,m});burbuja(t,a.k.toLowerCase(),fx,fy)}
  const x2=vol.find(v=>v.k==a.k&&Math.abs(v.t0-a.tf)<1e-6);if(x2)vuelo(x2,s,t,ox,oy,zs);
  if(zoom>1.6&&u>.1&&w<.3&&!a.no||zoom>1.6&&a.no&&u>.1&&t<a.tf)txt('ZOOM ×'+(zoom>10?Math.round(zoom/5)*5:Math.round(zoom)),ox,oy+(q.b[3]*zs)+36,32,{f:YEL,k:pop(u-.1)});
 }
 if(ec){const u=t-ec.t;txt('×'+fn(nc),W*IX,H*.50,ec.c=='VA'?170:250,{g:GO,k:pop(u,1e9)*(1+.05*S2(t*9)*(u<ec.d+.15?1:0))});const z=NM[ec.c].toUpperCase();txt(z,W*IX,H*.32,74,{k:pop(u)});c.save();c.translate(W*IX,H*.70);const k=pop(u-.1);c.scale(k,k);E.rr(-90,-62,180,124,12);c.save();c.clip();c.drawImage(fl(ec.c),-90,-62,180,124);c.restore();c.strokeStyle=INK;c.lineWidth=6;c.stroke();c.restore()}
 for(const a of act)if(a.no)sello(t,a,r);
 if(t>TI.t&&r>1||t<TI.t-.8)hud(t,r,ec?[nc,Math.min(G.T,nc*A[ec.c])]:null);chip(t);
 const au=act.filter(a=>!a.fast||1).at(-1)||AP.filter(a=>a.t0<=t&&t<a.fin+.55&&!a.no).at(-1);if(au&&!(p>=.9999&&secEn(t)?.tit=='THE PERFECT FIT'))ficha(t,au);
 // llegada: porcentaje
 for(const x of RO[r])if(!x.fast||x.a/G.T>.05){const u=t-x.t1;if(u>0&&u<.9){const[a,b]=M.px([(x.o.b?x.o.b[0]+x.o.b[2]:0)/2,x.o.b?x.o.b[1]:0]);txt('+'+(x.a/G.T*100).toFixed(1)+'%',a,Math.max(230,b)-u*34,54,{f:'#fff',k:pop(u,.9,.2,.2)})}}
 demo(t);poblacion(t,r);cola(t);
 // perfecto
 const PF=secEn(t)?.tit=='THE PERFECT FIT';if(PF&&t>secEn(t).t+1.2&&!(FI&&t>FI.t))txt('National figures, rounded. Sources differ by a few km².',W-34,H-26,25,{al:'right',lw:.18});
 if(PF&&p>=.9999&&!ec){const u=t-RO[r].at(-1).t1;if(u>0){conf(t,cl(u*2));txt(G.T-sm_<1?'100%':fn(G.T-sm_)+' km² LEFT',W*IX,H*.80,G.T-sm_<1?230:120,{g:GO,k:pop(u)*(1+.04*S2(t*7))})}}
 // titulo
 if(TI){const u=t-TI.t;if(u>0&&u<TI.d+.2){const k=pop(u,TI.d,.3,.2);txt('HOW MANY COUNTRIES',W*.335,H*.27,104,{k,rot:-.02});txt('FIT INSIDE',W*.335,H*.405,104,{k:pop(u-.12,TI.d-.12),rot:-.02});txt(PAIS+'?',W*.335,H*.60,190,{g:GO,k:pop(u-.28,TI.d-.28),rot:-.02})}
  const d=t-DA.t;if(d>0&&d<DA.d+.1){const k=pop(d,DA.d);c.save();c.translate(W*IX+20,H*.47);c.scale(k,k);caja(-400,-200,800,400,{r:34,f:'#fffaf0'});txt(PAIS,0,-128,78,{f:INK,lw:0});txt(fn(G.T*sm(cl(d/1.1)))+' km²',0,-20,122,{g:GO});c.beginPath();hexP(c,-262,96,44);c.fillStyle='#7ed957';c.fill();c.strokeStyle=INK;c.lineWidth=6;c.stroke();txt('= 100 km²',-196,98,68,{f:INK,lw:0,al:'left'});txt('SOURCE: '+FU,0,166,26,{f:'#6a7688',lw:0});c.restore()}}
 if(FI){const u=t-FI.t;if(u>0){c.fillStyle=`rgba(6,16,40,${.35*cl(u*3)})`;c.fillRect(0,0,W*.56,H);conf(t,cl(u*2));const N=RO[r].length;txt('THE ANSWER',W*.30,H*.18,72,{k:pop(u)});txt(String(N),W*.30,H*.45,430,{g:GO,k:pop(u-.12)*(1+.02*S2(t*5))});txt('COUNTRIES',W*.30,H*.72,120,{k:pop(u-.25)});txt('fit inside '+PAIS,W*.30,H*.83,64,{f:YEL,k:pop(u-.35)})}}
 vin(t);tira.forEach(f=>f());tarjeta(t)}
const PO=V=='DE'?['r4a','84 MILLION PEOPLE']:['m1','59 MILLION PEOPLE'],PL_=L.find(l=>l.id==PO[0]),POB={JP:'123 MILLION PEOPLE',VN:'100 MILLION PEOPLE',PH:'110+ MILLION PEOPLE',BD:'170+ MILLION PEOPLE'};const RPO=EV.find(e=>e.k=='sec'&&e.tit.startsWith('MORE PEOPLE')).r;
function poblacion(t,r){const u=t-PL_.a,d=PL_.b-PL_.a;if(u>.9&&u<d+.1){const k=pop(u-.9,d-.8);c.save();c.translate(W*IX,H*.5);c.scale(k,k);caja(-390,-200,780,400,{r:34,f:'#fffaf0'});c.save();E.rr(-90,-168,180,122,12);c.clip();c.drawImage(fl(V),-90,-168,180,122);c.restore();E.rr(-90,-168,180,122,12);c.strokeStyle=INK;c.lineWidth=5;c.stroke();txt(PO[1],0,30,76,{g:GO});txt(u>3.4?'WHO HAS MORE... AND FITS?':PAIS,0,130,50,{f:INK,lw:0});c.restore()}
 if(secEn(t)?.r==RPO||secEn(t)?.tit.startsWith('MORE PEOPLE')){const a=AP.filter(a=>a.t0<=t&&t<a.fin&&POB[a.k]).at(-1);if(a&&a.t0>PL_.a)txt(POB[a.k],W*IX,H*.155,64,{f:YEL,k:pop(t-a.t0-.25)})}}
const Z1=L.find(l=>l.id=='z1'),QF=RO[RO.length-1].map(x=>x.k);
function cola(t){const u=t-Z1.a-.7,d=Z1.b-Z1.a-.75;if(u<0||u>d)return;const k=pop(u,d,.3,.2);c.save();c.translate(W*IX,H*.5);c.scale(k,k);txt('197 COUNTRIES',0,-200,108,{g:GO});txt('SMALLEST FIRST',0,-100,58);c.beginPath();c.rect(-W*IX,-60,W*.53,190);c.clip();for(let i=0;i<QF.length;i++){const x=-420+i*150-u*330,z=.62+.38*i/QF.length;if(x<-700||x>620)continue;const y=30-Math.abs(S2(t*6+i*1.3))*16;c.save();c.translate(x,y);c.scale(z,z);E.rr(-64,-45,128,90,10);c.save();c.clip();c.drawImage(fl(QF[i]),-64,-45,128,90);c.restore();c.strokeStyle=INK;c.lineWidth=5;c.stroke();E.cara(0,-2,34,t+i,QF[i].toLowerCase(),{m:'normal',look:[1,0]});c.restore()}c.restore()}
const DM=L.find(l=>l.id=='c6'),GU=L.find(l=>l.id=='c7'),DK_=V=='DE'?'NL':'CH';
function demo(t){const x=W*IX,y=H*.5;
 if(t>DM.a-.1&&t<DM.b+.12){const u=t-DM.a+.1,d=DM.b-DM.a+.2,k=pop(u,d,.3,.18),q=G.S[DK_],s=430/Math.max(q.b[2]-q.b[0],q.b[3]-q.b[1]),sr=G.SRC[DK_],n=sr.length,w=sm(cl((u-.9)/1.3))*(1-sm(cl((u-d+1.15)/.7)));const col=Math.ceil(Math.sqrt(n*1.25)),h=G.h*s,dx=h*1.76,dy=h*1.54;c.save();c.translate(x,y);c.scale(k,k);
  if(w<.02)silueta(DK_,0,0,s,t,{m:'feliz'});else{const lo=new Map();for(let i=0;i<n;i++){const[a,b]=sr[i],e=sm(cl(w*1.5-.5*(i/n))),j=Math.floor(i/Math.ceil(n/col)),f=i%Math.ceil(n/col);const X=mix(a*s,(j-col/2+.5+(f%2)*.5)*dx,e),Y=mix(b*s,(f-Math.ceil(n/col)/2+.5)*dy,e)-S2(e*Math.PI)*46*hs(i);const k2=colAt(DK_,(a-q.b[0])/(q.b[2]-q.b[0]),(b-q.b[1])/(q.b[3]-q.b[1]));let l=lo.get(k2);if(!l)lo.set(k2,l=[]);l.push(X,Y)}for(const[k2,l]of lo){c.beginPath();for(let i=0;i<l.length;i+=2)hexP(c,l[i],l[i+1],h*1.02);c.fillStyle=k2;c.fill();c.strokeStyle='rgba(10,18,32,.45)';c.lineWidth=1.4;c.stroke()}}
  c.restore();txt(fn(A[DK_]??0)+' km²',x,y+300,66,{f:YEL,k});txt('SAME SIZE. SAME AREA.',x,y-300,58,{k:pop(u-1.6,d-1.6)})}
 if(t>GU.a-.05&&t<GU.b+.25){const u=t-GU.a+.05,d=GU.b-GU.a+.25,k=pop(u,d);const q=cl(u/d);c.save();c.translate(x,y);c.scale(k,k);caja(-330,-215,660,430,{r:36,f:'#fffaf0'});txt('YOUR GUESS',0,-140,74,{f:INK,lw:0});const n=u>d-.75?'?':String(5+Math.floor(hs(Math.floor(t*11))*88));c.save();c.beginPath();c.rect(-300,-90,600,240);c.clip();txt(n,0,30+(u>d-.75?0:((t*11)%1-.5)*-34),220,{g:GO,k:u>d-.75?1+.06*S2(t*14):1});c.restore();E.rr(-270,162,540,22,11);c.fillStyle='#dfe5ec';c.fill();c.save();c.clip();c.fillStyle=RED;c.fillRect(-270,162,540*(1-q),22);c.restore();c.strokeStyle=INK;c.lineWidth=4;c.stroke();c.restore()}}
function vin(){const g=c.createRadialGradient(W/2,H/2,620,W/2,H/2,1150);g.addColorStop(0,'rgba(4,10,24,0)');g.addColorStop(1,'rgba(4,10,24,.3)');c.fillStyle=g;c.fillRect(0,0,W,H)}
function conf(t,a){c.save();c.globalAlpha*=a;for(let i=0;i<90;i++){const u=(t*(.22+.2*hs(i))+hs(i*2.7))%1;c.save();c.translate(hs(i*1.3)*W+S2(t*2+i)*40,-40+u*(H+80));c.rotate(t*4*(hs(i)-.5)+i);c.fillStyle=['#e8323c','#fff','#2f7fd6','#ffc928','#39b54a'][i%5];c.fillRect(-9,-14*Math.abs(S2(t*5+i)),18,26*Math.abs(S2(t*5+i))+3);c.restore()}c.restore()}
// cartel de ronda: barrido diagonal con titulo
function tarjeta(t){const e=secEn(t);if(!e)return;const u=t-e.t;if(u>e.d)return;const a=ss(u,0,.2),b=ss(u,e.d-.24,e.d);const y=H*.5,h=250;c.save();const X0=-200+(W+400)*b,X1=-200+(W+400)*a;c.beginPath();c.moveTo(X0+60,y-h/2);c.lineTo(X1+60,y-h/2);c.lineTo(X1-60,y+h/2);c.lineTo(X0-60,y+h/2);c.closePath();c.save();c.shadowColor='rgba(0,0,0,.5)';c.shadowBlur=30;c.fillStyle='#142850';c.fill();c.restore();c.clip();c.fillStyle=YEL;c.fillRect(-300,y-h/2,W+600,12);c.fillRect(-300,y+h/2-12,W+600,12);let z=122;const w=E.an(e.tit,z);if(w>W-240)z*=(W-240)/w;const dx=(1-a)*-200;txt(e.tipo=='FINAL'?'FINAL ROUND':'ROUND '+e.n,W/2+dx,y-66,56,{f:YEL});txt(e.tit,W/2-dx,y+30,z,{});c.restore()}
// ---- salida
const md=process.argv[3];
if(md=='dur')console.log(T.total);
if(md=='foto')for(const x of process.argv.slice(4)){cuadro(+x);fs.writeFileSync(`/dev/shm/cab/f_${V}_${x}.jpg`,E.cv.toBuffer('image/jpeg',82))}
if(md=='mide'){for(const x of process.argv.slice(4)){const a=Date.now();for(let i=0;i<20;i++)cuadro(+x+i/60);E.cv.data?.();console.log(x,(Date.now()-a)/20,'ms')}}
if(md=='prueba'){const N=Math.round(T.total*60);for(let f=0;f<N;f+=+process.argv[4]||60){try{cuadro(f/60)}catch(e){console.log('ERR',f/60,e.message)}}console.log('ok')}
if(md=='render'){const f0=+process.argv[4],f1=+process.argv[5],WW=Math.round(W*E.SC),HH=Math.round(H*E.SC);const ff=spawn('ffmpeg',['-v','error','-y','-f','rawvideo','-pix_fmt','rgba','-s',`${WW}x${HH}`,'-r','60','-i','-','-c:v','libx264','-preset',process.env.PR||'faster','-crf',process.env.CRF||'18','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709:out_range=tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-g','120','-bf','2',process.argv[6]],{stdio:['pipe','inherit','inherit']});
 for(let f=f0;f<f1;f++){cuadro(f/60);const b=c.getImageData(0,0,WW,HH).data;if(!ff.stdin.write(Buffer.from(b.buffer,b.byteOffset,b.byteLength)))await new Promise(r=>ff.stdin.once('drain',r));if(f%600==0)global.gc?.()}ff.stdin.end();await new Promise(r=>ff.on('close',r))}
