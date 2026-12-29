// base de miniatura: 1280x720 x2, sin texto
import * as B from './base.mjs';import * as Q from './props.mjs';import {G} from './gorros.mjs';import {E} from './esc.mjs';import * as P from './play.mjs';import fs from 'fs';
const{c,cam}=B;await P.carga(0,1);await B.cargaBg('us1');for(const k of['br','jp','fr','it','eg','in','gb','de','id'])await B.cargaBola(k);
cam.x=960;cam.y=560;cam.s=1.12;B.REL.v=.8;B.fondo('us1',3,{des:.55});const g=c.createRadialGradient(960,520,100,960,540,1100);g.addColorStop(0,'rgba(255,214,120,.55)');g.addColorStop(.5,'rgba(255,170,80,.12)');g.addColorStop(1,'rgba(30,8,30,.6)');c.fillStyle=g;c.fillRect(0,0,1920,1080);
const o=(m,l,x={})=>({m1:m,m0:m,look:l,luz:'rgba(255,200,120,.6)',calma:0,...x});
const at=[['gb',170,350],['de',1750,350],['eg',330,235],['in',1590,235],['id',500,150],['jp',1420,150]];for(const[k,x,y]of at)B.bola(k,x,y+60,120,1,{...o('f',[x<960?.7:-.7,.5]),gorro:G[k],sombra:0});
B.bola('fr',250,800,205,1.2,{...o('d',[.8,-.1]),gorro:G.fr});B.bola('it',1670,800,205,1.3,{...o('e',[-.8,-.1],{talk:.8}),gorro:G.it});
const e={bunB:1,lettuce:1,patty:1,pepper:1,cheese:1,ketchup:1,tomato:1,basil:0,bunT:1,name:0};B.brilloL(960,820,520,'#ffe2a0',.6);
B.bola('us',960,470,290,1.1,{...o('m',[0,.75],{talk:0}),gorro:G.us,sombra:0,sinm:1});Q.burger(960,1052,196,e,1,{plato:1});for(const[x,y,r]of[[752,905,.35],[1168,905,-.35]])B.guante(x,y,56,r);
fs.writeFileSync(process.argv[2],B.cv.toBuffer('image/jpeg',94));
