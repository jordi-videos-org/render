import fs from 'fs';
export const COD=process.env.PAIS||fs.readFileSync('pais.txt','utf8').trim();export const D='p/'+COD+'/';
const m=await import('./'+D+'pais.mjs');export const P=m.default;
