// GLOBO: dibuja la Tierra (estilo "Doubled in Size") pixel a pixel con la frontera de Indonesia a D km
import {loadImage,createCanvas} from '@napi-rs/canvas';import fs from 'fs';
const D0=new URL('.',import.meta.url).pathname,RT=6371.0088,r=Math.PI/180;
const LV={W:[-180,180,-90,90,8192/360],R:[30,180,-50,50,45.511],N:[92,146,-14,11,113.778],S:[102.6,105.,.3,2.1,800],B:[117.2,118.4,3.7,4.7,1300],A:[-82,-44,-9,17,80],E:[-12,40,33,61,60]};
const T={};let CL=null,BG=null;
const px=async f=>{const i=await loadImage(D0+f),c=createCanvas(i.width,i.height),x=c.getContext('2d');x.drawImage(i,0,0);return{w:i.width,h:i.height,d:x.getImageData(0,0,i.width,i.height).data}};
export async function carga(ls='WRNSBAE'){for(const k of ls){if(T[k])continue;const a=await px(`tex/${k}.jpg`),s=await px(`tex/${k}_s.png`),d=await px(`tex/d_${k}.png`),b=LV[k];for(let i=0,n=a.w*a.h;i<n;i++)a.d[i*4+3]=s.d[i*4];const v=new Float32Array(d.w*d.h);for(let i=0;i<v.length;i++)v[i]=d.d[i*4]*256+d.d[i*4+1];
  T[k]={k,x0:b[0],x1:b[1],y0:b[2],y1:b[3],p:a.w/(b[1]-b[0]),py:a.h/(b[3]-b[2]),w:a.w,h:a.h,c:new Uint8Array(a.d.buffer),v,dw:d.w,dh:d.h,dp:d.w/(b[1]-b[0]),dpy:d.h/(b[3]-b[2])}}
 if(ls.includes('W')&&!T.M){const a=T.W,w=a.w>>1,h=a.h>>1,c=new Uint8Array(w*h*4);for(let j=0;j<h;j++)for(let i=0;i<w;i++){const o=(j*w+i)*4,q=(j*2*a.w+i*2)*4,z=q+a.w*4;for(let k=0;k<4;k++)c[o+k]=(a.c[q+k]+a.c[q+4+k]+a.c[z+k]+a.c[z+4+k]+2)>>2}T.M={...a,k:'M',p:a.p/2,py:a.py/2,w,h,c}}
 if(!CL)CL=await px('tex/nubes.jpg')}
const v3=(lo,la)=>{const a=lo*r,b=la*r;return[Math.cos(b)*Math.cos(a),Math.cos(b)*Math.sin(a),Math.sin(b)]};
const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
export const FOC=1.5;
/** camara: lo,la centro; km = ancho visible en km en el centro; rol grados; ox,oy desplazamiento del centro en px (1920) */
export class Cam{constructor(lo,la,km,rol=0,ox=0,oy=0){Object.assign(this,{lo,la,km,rol,ox,oy});const P=v3(lo,la),e=[-Math.sin(lo*r),Math.cos(lo*r),0],n=[-Math.sin(la*r)*Math.cos(lo*r),-Math.sin(la*r)*Math.sin(lo*r),Math.cos(la*r)];const c=Math.cos(rol*r),s=Math.sin(rol*r);this.R=[0,1,2].map(i=>e[i]*c+n[i]*s);this.U=[0,1,2].map(i=>n[i]*c-e[i]*s);this.F=P.map(x=>-x);this.f=1920*FOC;this.h=km*FOC/RT;this.P=P.map(x=>x*(1+this.h));this.d=1+this.h;this.pk=1920/km}
 /** lon,lat -> [x,y,cosVisible>0] en 1920x1080 */
 pr(lo,la){const X=v3(lo,la),q=[X[0]-this.P[0],X[1]-this.P[1],X[2]-this.P[2]],z=dot(q,this.F);return[960+this.ox+dot(q,this.R)/z*this.f,540+this.oy-dot(q,this.U)/z*this.f,dot(X,this.P)-1]}
 get rad(){return this.f/Math.sqrt(this.d*this.d-1)}}
const K=4000,LN2=Math.LN2;export const vD=d=>d<=0?-1:K*Math.log2(1+d/.25);
let IDT=null;
/** opciones: D km de frontera, Dp km de la noche anterior, fr 0..1 brillo de lo recien cubierto, noc 0..1 oscuridad, lin grosor de linea, linA opacidad, t, gris 0..1 (apaga lo que no es Indonesia), dos: [lat] */
export function pinta(ctx,cam,W,H,{D=0,Dp=0,fr=0,noc=0,lin=1,linA=1,t=0,gris=0,nub=1}={}){
 if(!IDT||IDT.width!=W)IDT=ctx.createImageData(W,H);const O=IDT.data,Z=W/1920,f=cam.f*Z,cx=W/2+cam.ox*Z,cy=H/2+cam.oy*Z;const[P0,P1,P2]=cam.P,[F0,F1,F2]=cam.F,[R0,R1,R2]=cam.R,[U0,U1,U2]=cam.U;
 const d=cam.d,cc=d*d-1,kpp=cam.km/W,sdeg=111.19/kpp,vd=vD(D),vp=Dp>0?vD(Dp):-1,kv=LN2/K*(D+.25)/kpp,EK=LN2/K;
 // niveles utiles, de fino a grueso, con su peso
 const L=[];for(const k of['S','B','N','A','E','R','W','M']){const a=T[k];if(!a)continue;let q=k=='M'?1:1-Math.min(1,Math.max(0,(a.p/sdeg-1.7)/.8));if(q>0)L.push({...a,q,fe:k=='W'||k=='M'||k=='R'?k=='R'?2:0:(a.x1-a.x0)*.035,mx:a.w-1.001,my:a.h-1.001,gl:k=='W'||k=='M'})}
 const DL=['S','B','N','A','E','R','W'].map(k=>T[k]).filter(Boolean).filter(a=>a.k=='W'||a.dp/sdeg<6);
 const far=Math.min(1,Math.max(0,(cam.km-5000)/9000)),clA=nub*.42*Math.min(1,Math.max(0,(cam.km-9000)/7000)),nM=1-.27*noc,nB=14*noc,rot=t*.25;
 const LG=1.6*Z*lin,LGo=5.2*Z*lin,GLW=17*Z*lin,pul=.8+.2*Math.sin(t*5);const Cw=CL.w,Ch=CL.h,Cd=CL.d;const nL=L.length,nD=DL.length;const g2=gris;
 const sx=cam.R,bgA=1;let o=0;
 const A=new Float32Array(4);
 const smp=(a,lo,la)=>{let X=(lo-a.x0)*a.p-.5,Y=(a.y1-la)*a.py-.5;const mx=a.mx,my=a.my;X=X<0?0:X>mx?mx:X;Y=Y<0?0:Y>my?my:Y;const i=X|0,j=Y|0,u=X-i,v=Y-j,c=a.c,w=a.w*4,q=(j*a.w+i)*4,a0=(1-u)*(1-v),a1=u*(1-v),a2=(1-u)*v,a3=u*v,z=q+w;A[0]=c[q]*a0+c[q+4]*a1+c[z]*a2+c[z+4]*a3;A[1]=c[q+1]*a0+c[q+5]*a1+c[z+1]*a2+c[z+5]*a3;A[2]=c[q+2]*a0+c[q+6]*a1+c[z+2]*a2+c[z+6]*a3;A[3]=c[q+3]*a0+c[q+7]*a1+c[z+3]*a2+c[z+7]*a3};
 for(let y=0;y<H;y++){const dy=(cy-y-.5)/f;let b0=F0+U0*dy,b1=F1+U1*dy,b2=F2+U2*dy;for(let x=0;x<W;x++,o+=4){const dx=(x+.5-cx)/f;const a0=b0+R0*dx,a1=b1+R1*dx,a2=b2+R2*dx;const aa=a0*a0+a1*a1+a2*a2,bb=-(P0*a0+P1*a1+P2*a2),di=bb*bb-aa*cc;
  let R,G,B;
  if(di<=0){const m=Math.sqrt(Math.max(0,d*d-bb*bb/aa))-1;const g=Math.exp(-m*22)*.95+Math.exp(-m*6)*.28;// espacio
   const s=BG?((y*BG.h/H|0)*BG.w+(x*BG.w/W|0))*4:0;R=BG.d[s]*(1-g*.6)+92*g;G=BG.d[s+1]*(1-g*.6)+172*g;B=BG.d[s+2]*(1-g*.6)+255*g;O[o]=R;O[o+1]=G;O[o+2]=B;O[o+3]=255;continue}
  const sq=Math.sqrt(di),tt=(bb-sq)/aa,X=P0+a0*tt,Y=P1+a1*tt,Q=P2+a2*tt;const la=Math.asin(Q>1?1:Q<-1?-1:Q)/r,lo=Math.atan2(Y,X)/r;const nv=sq/Math.sqrt(aa);// coseno de incidencia
  // color mezclando niveles
  let w=1;R=G=B=0;let S=0;for(let i=0;i<nL&&w>.004;i++){const a=L[i];let q=a.q;if(!a.gl){const e=Math.min(lo-a.x0,a.x1-lo,la-a.y0,a.y1-la);if(e<=0)continue;if(e<a.fe)q*=e/a.fe}if(i==nL-1)q=1;smp(a,lo,la);const z=w*q;R+=A[0]*z;G+=A[1]*z;B+=A[2]*z;S+=A[3]*z;w-=z}
  if(w>.004&&w<1){const k=1/(1-w);R*=k;G*=k;B*=k;S*=k}
  const land=S<30?0:S>46?1:(S-30)/16;
  // distancia
  let v=1e9;for(let i=0;i<nD;i++){const a=DL[i];if(lo<a.x0||lo>a.x1||la<a.y0||la>a.y1)continue;let X_=(lo-a.x0)*a.dp-.5,Y_=(a.y1-la)*a.dpy-.5;X_=X_<0?0:X_>a.dw-1.001?a.dw-1.001:X_;Y_=Y_<0?0:Y_>a.dh-1.001?a.dh-1.001:Y_;const i_=X_|0,j_=Y_|0,u=X_-i_,e=Y_-j_,q=j_*a.dw+i_,V=a.v;v=(V[q]*(1-u)+V[q+1]*u)*(1-e)+(V[q+a.dw]*(1-u)+V[q+a.dw+1]*u)*e;break}
  let pxd=(v-vd)*kv;if(D>0&&pxd<90&&pxd>-90)pxd=(.25*Math.exp(v*EK)-.25-D)/kpp;pxd*=.35+.65*nv;// px hasta la linea
  let inn=D>0?(pxd<-.5?1:pxd>.5?0:.5-pxd):0;
  if(g2>0&&inn<1&&v>0){const q=(R*.3+G*.55+B*.15)*.62,k=g2*land*(1-inn);R+=(q*.96-R)*k;G+=(q-G)*k;B+=(q*1.16-B)*k}
  if(inn>0&&v>0){let k=(la+2.5)*sdeg+.5;k=k<0?0:k>1?1:k;const f0=250+(212-250)*k,f1=250+(20-250)*k,f2=250+(42-250)*k;
   const l=S/190,l1=l<1?l:1,l2=l>1?(l-1)*150:0;const oc=.50+(R*.1+G*.5+B*.4)/255*.62;
   const wr=R*.24+f0*.74*oc,wg=G*.24+f1*.74*oc,wb=B*.24+f2*.74*oc;let r_=land*(f0*l1+l2)+(1-land)*wr,g_=land*(f1*l1+l2)+(1-land)*wg,b_=land*(f2*l1+l2)+(1-land)*wb;
   if(fr>0&&v>vp){const h=fr*.34;r_+=(255-r_)*h;g_+=(228-g_)*h;b_+=(120-b_)*h}
   R+=(r_-R)*inn;G+=(g_-G)*inn;B+=(b_-B)*inn}
  R*=nM;G*=nM;B=B*nM+nB;
  if(D>0&&linA>0&&v>0&&!(D<.2&&cam.km<1500)){const q=pxd<0?-pxd:pxd;if(q<GLW*3){let g=Math.exp(-q/GLW*1.6)*.55*pul*linA;R+=(255-R)*g;G+=(190-G)*g;B+=(40-B)*g;let e=LGo-q+.5;if(e>0){e=(e>1?1:e)*linA;R+=(255-R)*e;G+=(205-G)*e;B+=(38-B)*e}e=LG-q+.5;if(e>0){e=(e>1?1:e)*linA;R+=(255-R)*e;G+=(250-G)*e;B+=(225-B)*e}}}
  if(clA>0){let u=((lo+180+rot)%360)/360*Cw-.5,e=(90-la)/180*Ch-.5;u=u<0?0:u>Cw-1.01?Cw-1.01:u;e=e<0?0:e>Ch-1.01?Ch-1.01:e;const i=u|0,j=e|0,du=u-i,dv=e-j,q=(j*Cw+i)*4,z=q+Cw*4;const c=((Cd[q]*(1-du)+Cd[q+4]*du)*(1-dv)+(Cd[z]*(1-du)+Cd[z+4]*du)*dv)/255*clA*.8;R+=(255-R)*c;G+=(255-G)*c;B+=(255-B)*c}
  if(far>0){const s=1-far*.62*Math.pow(1-nv,2.6);R*=s;G*=s;B*=s;const e=Math.pow(1-nv,3.2)*far*.85;R+=(95-R)*e;G+=(178-G)*e;B+=(255-B)*e}
  O[o]=R;O[o+1]=G;O[o+2]=B;O[o+3]=255}}
 ctx.putImageData(IDT,0,0)}
export function fondo(){if(BG)return;const w=1920,h=1080,c=createCanvas(w,h),x=c.getContext('2d');x.fillStyle='#0b0a1e';x.fillRect(0,0,w,h);const H=n=>{const s=Math.sin(n*127.1+311.7)*43758.5453;return s-Math.floor(s)};
 for(let i=0;i<46;i++){const a=H(i)*w,b=H(i+50)*h,q=180+H(i+90)*420,g=x.createRadialGradient(a,b,0,a,b,q),p=H(i+7);g.addColorStop(0,p<.5?'rgba(74,48,128,.20)':p<.8?'rgba(38,44,120,.2)':'rgba(110,56,120,.15)');g.addColorStop(1,'rgba(20,16,50,0)');x.fillStyle=g;x.fillRect(0,0,w,h)}
 for(let i=0;i<620;i++){const q=Math.pow(H(i+.3),5)*2.6+.5;x.globalAlpha=.25+.75*H(i+.7);x.fillStyle=['#fff','#cfe2ff','#ffe9d0'][i%3];x.beginPath();x.arc(H(i*1.7)*w,H(i*2.9+5)*h,q,0,7);x.fill()}x.globalAlpha=1;BG={w,h,d:x.getImageData(0,0,w,h).data}}
/** distancia (km) de un punto a Indonesia */
export const dist=(lo,la)=>{const a=T.W,i=Math.max(0,Math.min(a.dw-1,((lo-a.x0)*a.dp)|0)),j=Math.max(0,Math.min(a.dh-1,((a.y1-la)*a.dpy)|0));return .25*(Math.pow(2,a.v[j*a.dw+i]/K)-1)};

let CO=null;const leeCosta=()=>{const b=fs.readFileSync(D0+'costa.bin'),n=b.readUInt32LE(0);let o=4;CO=[];for(let i=0;i<n;i++){const q=b.readUInt32LE(o+16),m=q&0x3fffffff;const f=new Float32Array(m*2);for(let j=0;j<m*2;j++)f[j]=b.readFloatLE(o+20+j*4);CO.push({x0:b.readFloatLE(o),y0:b.readFloatLE(o+4),x1:b.readFloatLE(o+8),y1:b.readFloatLE(o+12),id:q>>>30,f});o+=20+m*8}};
/** contorno nitido de costas y fronteras (x ya escalado a 1920x1080) */
export function costa(x,cam,D,noc=0){const km=cam.km,al=1-Math.min(1,Math.max(0,(km-2100)/900));if(al<=0)return;if(!CO)leeCosta();const ry=km*.5625/111.2*.56+.2,rx=km/111.2*.56/Math.max(.2,Math.cos(cam.la*r))+.2;const paso=km>1400?3:km>800?2:1;let lo0=((cam.lo+180)%360+360)%360-180;
 const F=cam.F,R=cam.R,U=cam.U,P=cam.P,f=cam.f,cx=960+cam.ox,cy=540+cam.oy;const traza=sel=>{x.beginPath();for(const q of CO){if(q.id!=sel||q.y1<cam.la-ry||q.y0>cam.la+ry||q.x1<lo0-rx||q.x0>lo0+rx||(km>700&&Math.max(q.x1-q.x0,q.y1-q.y0)*111.2*cam.pk<(km>1200?15:9)))continue;const a=q.f,n=a.length/2,st=n>24&&Math.max(q.x1-q.x0,q.y1-q.y0)/n<.007?paso:1;for(let i=0;i<n;i+=st){if(i+st>=n&&i<n-1)i=n-1;const l=a[i*2]*r,b=a[i*2+1]*r,cb=Math.cos(b),X=cb*Math.cos(l)-P[0],Y=cb*Math.sin(l)-P[1],Z=Math.sin(b)-P[2],z=X*F[0]+Y*F[1]+Z*F[2],u=cx+(X*R[0]+Y*R[1]+Z*R[2])/z*f,v=cy-(X*U[0]+Y*U[1]+Z*U[2])/z*f;i?x.lineTo(u,v):x.moveTo(u,v)}}};
 const w=km<300?6.5:km<900?5:3.6;x.save();x.globalAlpha=al;x.lineJoin=x.lineCap='round';traza(0);x.lineWidth=w;x.strokeStyle='#15101c';x.stroke();traza(1);x.lineWidth=w;x.strokeStyle='#15101c';x.stroke();if(D>0&&D<.2&&km<1500){x.lineWidth=w*2.6;x.strokeStyle='rgba(255,205,46,.45)';x.stroke();x.lineWidth=w*1.15;x.strokeStyle='#ffcf2e';x.stroke();x.lineWidth=w*.4;x.strokeStyle='#fff6d0';x.stroke()}x.restore()}
