// «¿Cuántos países de Europa caben en Argentina?» con el motor de la aguja (kit.tsx): encaje real, misma escala
import React, {useEffect, useState} from 'react';
import {continueRender, delayRender, staticFile, useCurrentFrame} from 'remotion';
import {back, Ballena, Barco, C, camara, Cam, camino, Cara, cl, Confeti, ease, Etq, FPS, letra, Marco, mez, O, ORO, Panel, pos, proy, rnd, Rostro, Suelo, suave, suave5, Svg, tiempos, Titulo, vis} from './kit';
import {Arg, camGan, camVta, centro, enPose, Fondo, HF, LOC, Mar, Plano2, poseVta, R0, R1, RotA, TV0, DV, Viento, vta} from './Vuelo'; import {Caida, EuropaCae} from './Gancho'; import G0 from './enc_geo.json'; import S from './enc_g.json'; import D from './enc_dur.json'; import P from './enc_pal.json';
type Pa = {r: number[][][]; c: number[]; cr: number; a: number};
export const G = G0 as unknown as {C: number[]; rect: number[]; E: number; ar: Pa; pais: Record<string, Pa>; vec: Record<string, Pa>}, E = G.E;
export const T = tiempos('enc', S, D, P, 0.42), {L, W} = T, FIN = T.FIN;
const X = (km: number) => (km - G.rect[0]) * E, Y = (km: number) => (km - G.rect[2]) * E;
const NOM: Record<string, string> = {FR: 'Francia', ES: 'España', PT: 'Portugal', CH: 'Suiza', AT: 'Austria', BE: 'Bélgica', ME: 'Montenegro', MK: 'Macedonia del Norte', LU: 'Luxemburgo', SK: 'Eslovaquia', EE: 'Estonia', NL: 'Países Bajos', IE: 'Irlanda', LT: 'Lituania', BA: 'Bosnia', SI: 'Eslovenia', LV: 'Letonia', MD: 'Moldavia', AL: 'Albania', AD: 'Andorra', MT: 'Malta', LI: 'Liechtenstein', SM: 'San Marino', MC: 'Mónaco', VA: 'Vaticano'};
const MIC = ['MT', 'AD', 'LI', 'SM', 'MC', 'VA'];
const S1 = L('s1').t0, N1 = L('n1').t0;
export const AT: Record<string, number> = {FR: 1.12, ES: L('e1').t0 + 1.0, PT: L('p1').t0 + 0.5, CH: L('s1').t0 + 0.42, AT: S1 + 0.76, BE: S1 + 0.98, ME: S1 + 1.13, MK: S1 + 1.27, LU: S1 + 1.4, SK: N1 + 0.08, EE: N1 + 0.27, NL: N1 + 0.48, IE: N1 + 0.7, LT: N1 + 0.93, BA: N1 + 1.14, SI: N1 + 1.35, LV: N1 + 1.55, MD: N1 + 1.75, AL: N1 + 1.95};
MIC.forEach((k, i) => {AT[k] = L('m1').t0 - 0.35 + 0.13 * i;});
const ORD = Object.keys(AT).sort((a, b) => AT[a] - AT[b]), DU: Record<string, number> = {FR: 1.12, ES: 1.25, PT: 1.5, CH: 1.2, AT: 1.0, NL: 0.95, IE: 0.9};
export const SALE = R0, TB1 = L('a3').t0 - 0.12, TB2 = L('d2').t0 + 0.95, TV = L('a4').t0 + 1.15; // despegue final y choques de Alemania
const TOTAL = ORD.reduce((a, k) => a + G.pais[k].a, 0), SA = 2783119.9;
const seno = Math.sin, pi = Math.PI;
type Es = {x: number; y: number; z: number; r: number; sx: number; sy: number};
// desplazamiento (km) respecto al sitio encajado: cada país llega a su manera
export const est = (k: string, t: number): Es | null => {
  const ta = AT[k], d = DU[k] ?? 0.72, j = ORD.indexOf(k), s = j % 2 ? 1 : -1, q = t - ta, u = cl((q + d) / d), n = 1 - u; let x = 0, y = 0, z = 0, r = 0;
  const ts = SALE + 0.008 * (j % 9); if (t > ts) {const w = t - ts; z = 24000 * w * w + 300 * w; return z < 5200 ? {x: 0, y: 0, z, r: s * 160 * w, sx: 1, sy: 1} : null;}
  if (t < ta - d) return null;
  if (k === 'FR') {if (q < 0) {x = -20; y = 40; z = 560 * (1 - u * u); r = -7 * n + 12 * seno(u * 7) * u * n;} else {const v = suave((t - AT.ES) / 0.38); x = -20 * (1 - v); y = 40 * (1 - v);}}
  else if (k === 'ES') {if (q < 0) {const e = Math.pow(u, 1.25); x = 1900 * (1 - e) - 20 * u; y = 520 * (1 - e) + 40; z = 140 * Math.abs(seno(pi * 3 * u)) * (1 - u * 0.55); r = -13 * Math.cos(pi * 3 * u) * n;} else {const v = suave(q / 0.38); x = -20 * (1 - v); y = 40 * (1 - v);}}
  else if (q < 0) {
    if (k === 'PT') {x = -1300 * n; z = 70 * Math.abs(seno(pi * 4 * u)); r = 11 * seno(pi * 4 * u) * (1 - Math.pow(u, 6));}
    else if (k === 'CH') {z = 800 * n; r = 16 * seno(u * 9) * n; x = 150 * seno(u * 9) * n;}
    else if (k === 'AT') {z = 700 * (1 - u * u); r = -540 * n; x = 260 * seno(u * 6) * n;}
    else if (k === 'NL') {x = 1500 * (1 - ease(u)); y = 260 * seno(u * 6) * n; z = 6; r = -22 * seno(u * 6) * n;}
    else if (['IE', 'SI', 'MK'].includes(k)) {x = 700 * n; z = 400 * Math.abs(Math.cos(pi * 2.5 * u)) * Math.pow(n, 0.6); r = 20 * seno(u * 14) * n;}
    else if (['EE', 'LV', 'LT'].includes(k)) {z = 900 * (1 - u * u); y = -300 * n; r = 40 * n;}
    else if (MIC.includes(k)) z = 200 * (1 - u * u);
    else {z = 800 * (1 - u * u); r = s * 300 * n; x = s * 200 * n;}
  }
  const sq = q >= 0 ? (k === 'FR' ? 0.09 : 0.08) * Math.exp(-6.5 * q) * seno(2 * pi * 2.6 * q) : 0;
  if (q > 0.35 && !MIC.includes(k)) {const c = G.pais[k].c; ORD.forEach((m) => {const w = t - AT[m]; if (m === k || MIC.includes(m) || w <= 0 || w >= 0.45) return; const e = G.pais[m].c, ds = Math.hypot(c[0] - e[0], c[1] - e[1]) / E, lim = G.pais[m].cr / E * 3 + 350; if (ds < lim) z += (16 + G.pais[m].cr / E * 0.12) * (1 - ds / lim) * seno(pi * w / 0.45);}); z += Math.max(0, 5 * seno(t * 2.6 + j * 1.7));}
  return {x, y, z, r, sx: 1 + sq * 0.7, sy: 1 - sq};
};
const MARDE = [1200, 20];
const alem = (t: number): Es | null => {
  const a = L('d1').t0 - 0.25; let x = 0, y = 0, z = 0, r = 0; if (t < a || t > SALE + 0.46) return null;
  if (t < TB1) {const u = (t - a) / (TB1 - a), n = 5, e = (Math.floor(u * n) + suave(((u * n) % 1) * 1.8)) / n; x = 300 - 330 * suave(u); y = 300 + 110 * suave(u); z = 900 * Math.pow(1 - e, 1.25);}
  else if (t < TB1 + 0.75) {const u = (t - TB1) / 0.75; x = -30 + 500 * ease(u); y = 410 - 110 * ease(u); z = 190 * seno(pi * u) + 100 * u; r = 14 * seno(u * 9) * (1 - u);}
  else if (t < TB2) {const u = suave((t - TB1 - 0.75) / (TB2 - TB1 - 0.75)); x = 470 - 470 * u; y = 300 + 280 * u; z = 100 * (1 - Math.pow(u, 4)); r = -90 * suave((t - TB1 - 0.75) / (TB2 - TB1 - 1));}
  else if (t < TB2 + 0.7) {const u = (t - TB2) / 0.7; x = 520 * ease(u); y = 580 - 330 * ease(u); z = 150 * seno(pi * u) + 110 * u; r = -90 + 90 * ease(u);}
  else if (t < TV) {x = 520; y = 250; z = 110 + 14 * seno(t * 5); r = 3 * seno(t * 4);}
  else if (t < TV + 0.62) {const u = (t - TV) / 0.62; x = mez(520, MARDE[0], u); y = mez(250, MARDE[1], u); z = 110 * (1 - u) + 380 * seno(pi * u); r = 360 * u;}
  else {const q = t - TV - 0.62; x = MARDE[0]; y = MARDE[1]; z = 10 + 9 * seno(q * 2.3); r = 4 * seno(q * 1.7);}
  if (t > SALE) z += 24000 * (t - SALE) ** 2;
  return {x, y, z, r, sx: 1, sy: 1};
};
// la cara de Argentina va por donde queda sitio en su silueta: km, y si se ve
const T_ES = AT.ES - 0.34, T_SK = AT.SK - 0.2;
const caraAR = (t: number) => {if (t > SALE - 0.1) {const v = back((t - SALE + 0.1) / 0.25); return {x: -300, y: -330, v, z: 0, r: 0};} const u = cl((t - T_ES) / 0.62), v = 1 - suave((t - T_SK) / 0.16); return {x: mez(-300, -330, u), y: mez(-330, 1000, u), v, z: 320 * 4 * u * (1 - u), r: 360 * suave(u)};};
const med = (cs: string[]) => {let x = 0, y = 0; cs.forEach((k) => {x += G.pais[k].c[0]; y += G.pais[k].c[1];}); return [x / cs.length, y / cs.length];};
const [MX, MY] = med(MIC);
const INC = 24, SY = 900, K = (x: number, y: number, z: number, rot = 0): Cam => C(X(x), Y(y), z / E, INC, rot, SY);
// planos: [frase, x km, y km, px/km, adelanto, giro]
const PL: [string, number, number, number, number, number][] = [['a1', 60, -720, 0.6, -0.1, 1.2], ['a2', 60, -690, 0.64, -0.1, -1.2], ['e1', 260, -420, 0.46, -0.05, 1.4], ['f2', 150, -640, 0.54, -0.1, -1], ['d1', 330, 0, 0.375, -0.3, 1], ['d2', 330, 40, 0.4, -0.1, -1.4], ['a4', 340, 10, 0.385, -0.1, 1], ['p1', 300, 20, 0.39, -0.1, -1], ['s1', 90, -740, 0.5, -0.15, 1.3], ['n1', 220, 620, 0.44, -0.12, -1.2], ['a5', 390, 20, 0.292, -0.35, 0.6], ['a6', 420, 20, 0.29, -0.05, -0.6], ['a7', 420, 20, 0.298, 0, 0.6], ['a9', 420, 20, 0.305, 0, -0.4]];
const ini = (t: number): Cam => K(60, -760, 0.55 * (1 + 0.01 * Math.min(t, 1.5)), -1);
const segs = PL.map(([f, x, y, z, d, r]) => ({a: L(f).t0 + d, d: 0.75, f: (q: number) => K(x, y, z * (1 + 0.012 * q), r + r * 0.25 * q)})).concat([{a: L('a5').t0 + 1.35, d: 0.85, f: (q: number) => C(MX, MY + 20, 1.95 * (1 + 0.012 * q), INC, 1 + 0.4 * q, SY)}]).sort((a, b) => a.a - b.a);
export const camE = camara(ini, segs, FIN + 3);
export const cam = (t: number): Cam => (t >= R0 ? camVta(t, camE) : camE(t));
const caja = (r: number[][]) => {let a = 1e9, b = 1e9, c = -1e9, d = -1e9; r.forEach(([x, y]) => {a = Math.min(a, x); b = Math.min(b, y); c = Math.max(c, x); d = Math.max(d, y);}); return [a, b, c, d];};
// la silueta con bandera de los Shorts de la aguja
export const Sil: React.FC<{k: string; f: string; p: Pa; w: number; cont?: string; ajuste?: number}> = React.memo(({k, f, p, w, cont = '#fff', ajuste}) => {const [x0, y0, x1, y1] = caja(p.r[0]), B = ajuste ?? Math.max(x1 - x0, (y1 - y0) * 4 / 3) * 1.03, d = camino(p.r), id = 'en' + k, e2 = f.startsWith('e_') ? 2 : 1; return <g strokeLinejoin="round"><clipPath id={id}><path d={d} /></clipPath><path d={d} fill={cont} stroke={O} strokeWidth={w * 2.6} /><path d={d} fill="#fff" /><g clipPath={`url(#${id})`}><image href={staticFile(`flags/${f}.png`)} x={(x0 + x1) / 2 - B * (e2 / 2)} y={(y0 + y1) / 2 - B * 0.375 * e2} width={B * e2} height={B * 0.75 * e2} preserveAspectRatio="none" /></g><path d={d} fill="none" stroke={cont} strokeWidth={w * 0.8} /></g>;});
const PIN: Record<string, [number, number]> = {MT: [-165, 95], AD: [-215, -50], LI: [-160, -185], SM: [160, 90], MC: [200, -55], VA: [100, -190]};
const LISTA = ORD.filter((k) => !['FR', 'ES', 'PT', 'CH', 'NL', ...MIC].includes(k));
const BOLA: Record<string, string> = {p1: 'pt', s1: 'ch', n1: 'nl', a5: 'ar', m1: 'va', a6: 'ar', a7: 'ar', a9: 'ar'};
const golpes: [number, number][] = [[TV0 + DV * 0.93 - HF, 9], [AT.FR, 24], [AT.ES, 20], [AT.PT, 9], [TB1, 8], [TB2, 12], ...LISTA.map((k) => [AT[k], 5] as [number, number])];
export const Encaje: React.FC = () => {
  const t = useCurrentFrame() / FPS, vu = t >= R0, uv = vta(t), PA = poseVta(t), vel = vu ? Math.sin(Math.PI * uv) : 0, tg = t - R1 + 34, c = cam(t), pr = proy(c), [h] = useState(() => delayRender('b'));
  useEffect(() => {Promise.all([document.fonts.load('60px "Luckiest Guy"'), document.fonts.load('900 60px "Rubik"'), ...['ar', 'e_ar', 'e_de', ...Object.keys(G.vec), ...ORD, ...ORD.map((k) => 'e_' + k)].map((k) => new Promise<void>((ok) => {const i = new Image(); i.onload = i.onerror = () => ok(); i.src = staticFile(`flags/${k.toLowerCase()}.png`);}))]).then(() => continueRender(h));}, [h]);
  const w = 2.2 / c.z, n = t > SALE + 0.15 ? ORD.length : ORD.filter((k) => t >= AT[k]).length, ult = Math.max(-9, ...ORD.map((k) => (t >= AT[k] ? AT[k] : -9))), llen = Math.round(100 * ORD.reduce((a, k) => a + G.pais[k].a * suave((t - AT[k]) / 0.25), 0) / SA);
  const vivos = ORD.map((k) => ({k, e: est(k, t)})).filter((q) => q.e) as {k: string; e: Es}[]; vivos.sort((a, b) => (a.e.z > 40 ? 1 + a.e.z : 0) - (b.e.z > 40 ? 1 + b.e.z : 0) || G.pais[a.k].c[1] - G.pais[b.k].c[1]);
  const A = alem(t), hay = T.TS.some((m) => t >= m.t0 - 0.1 && t < m.t1 + 0.15);
  const libre = (y: number, R: number) => (hay ? 1 - suave((R * 1.02 + 62 - Math.abs(y - 1492)) / 22) : 1); // nunca una cara bajo el subtítulo
  const pinta = (k: string, f: string, p: Pa, e: Es, cont?: string, rojo = 0) => {const px = p.c[0] + e.x * E * (k === 'DE' ? 0 : 1), py = p.c[1] + e.y * E * (k === 'DE' ? 0 : 1), [ox, oy] = k === 'DE' ? [X(e.x) - X(0) + p.c[0], Y(e.y) - Y(0) + p.c[1]] : [px, py], z = e.z * E, ss = 1 + e.z / 1500, m = (dx: number, dy: number, s: number) => `translate(${ox + dx} ${oy + dy}) rotate(${e.r}) scale(${e.sx * s} ${e.sy * s}) translate(${-p.c[0]} ${-p.c[1]})`;
    return {x: ox, y: oy - z, s: ss, n: <g key={k}><path d={camino(p.r)} fill="#06122e" opacity={0.36 / (1 + e.z / 500)} transform={m(z * 0.3 + 3 * w, z * 0.25 + 5 * w, 1)} /><g transform={m(0, -z, ss)}><Sil k={k} f={'e_' + f} p={p} w={Math.min(2.2 / 0.5 * E, p.cr * 0.2)} cont={cont} />{rojo > 0 && <path d={camino(p.r)} fill="#e4233b" opacity={rojo * 0.6} />}</g></g>};};
    const cuerpos = vivos.map(({k, e}) => ({k, e, ...pinta(k, k.toLowerCase(), G.pais[k], e)}));
  const rojo = [TB1, TB2].reduce((a, q) => (t >= q && t < q + 0.55 ? Math.abs(Math.cos((t - q) * 17)) * (1 - (t - q) / 0.55) : a), 0), dA = A ? pinta('DE', 'de', G.pais.DE, A, '#ffd84a', rojo) : null;
  const H = T.hab(t), foco = (() => {if (H?.quien === 'fr') return G.pais.FR.c; if (H?.quien === 'es') return G.pais.ES.c; if (H?.quien === 'de' && dA) return [dA.x, dA.y]; return null;})();
  const mira = (x: number) => (foco && Math.abs(foco[0] - x) > 30 ? cl((foco[0] - x) / 400, -1, 1) : undefined);
  const car = caraAR(t), caraP = (k: string, e: Es): Cara => {const q = t - AT[k]; if (k === 'FR') return t > SALE ? 'chulo' : t < 0.95 ? 'chulo' : t < 1.5 ? 'miedo' : t < 2.7 ? 'triste' : t < AT.ES - 0.15 ? 'pasota' : t < L('f2').t1 + 0.4 ? 'enfado' : ['neutral', 'duda'][Math.floor(t / 4) % 2] as Cara; if (t > SALE) return 'miedo'; if (k === 'NL' && t < 20) return 'nervioso'; if (q < 0) return k === 'ES' ? 'decidido' : ['AT', 'IE', 'CH', 'PT'].includes(k) ? 'feliz' : 'miedo'; if (q < 1.4 || (t >= L('a6').t0 && t < L('a6').t1)) return 'feliz'; return (['neutral', 'duda', 'chulo', 'feliz'] as Cara[])[ORD.indexOf(k) % 4];};
    const bola = H && BOLA[H.id] ? H : null, micro = suave((c.z * E - 0.5) / 0.8);
  return <Marco T={T} t={t} golpes={golpes} fondo="#2c6892" encima={<>
    <Titulo T={{...T, FIN: 99}} t={t} hasta={3.7} top={92}><div style={{fontSize: 76}}>¿CUÁNTOS PAÍSES DE EUROPA</div><div style={{fontSize: 92}}><ORO>CABEN EN ARGENTINA?</ORO></div></Titulo>
    <Panel v={vis(t, 3.55, SALE - 0.02, 0.25, 0.25)} h={172}><div style={{position: 'absolute', left: 26, top: 22, display: 'flex', alignItems: 'center', gap: 20}}><img src={staticFile('flags/ar.png')} style={{width: 150, height: 112, objectFit: 'cover', borderRadius: 18, border: `6px solid ${O}`}} /><div><div style={{fontSize: 40, color: '#7a5a3a'}}>{n === 1 ? 'PAÍS DENTRO' : 'PAÍSES DENTRO'}</div><div style={{fontSize: 38, marginTop: 6}}>enteros, sin pisarse</div></div></div><div style={{position: 'absolute', right: 34, top: 2, fontFamily: 'Luckiest Guy', fontSize: 150, lineHeight: 1.25, color: '#1b9a4b', transform: `scale(${1 + 0.22 * Math.max(0, 1 - (t - ult) / 0.2)})`, transformOrigin: '100% 50%'}}>{n}</div></Panel>
    {[TB1, TB2].map((q) => (t > q && t < q + 0.85 ? <div key={q} style={{position: 'absolute', left: 560, top: 1200, width: 500, ...letra(118, '#ff5a4a', 24), transform: `rotate(-5deg) scale(${back((t - q) / 0.16) * (1 - suave((t - q - 0.7) / 0.13))})`}}>¡NO CABE!</div> : null))}
    {t > L('a6').t0 + 0.35 && t < L('a6').t1 + 0.1 && <div style={{position: 'absolute', left: 560, top: 360, width: 500, ...letra(140, '#7dff9a', 28), transform: `rotate(-4deg) scale(${back((t - L('a6').t0 - 0.35) / 0.25) * (1 - suave((t - L('a6').t1 + 0.05) / 0.13))})`}}>¡25<br />PAÍSES!</div>}
    <Confeti t={t} a={L('a6').t0 + 0.35} y={900} />
    {(() => {const a = L('a7').t0 + 0.4, v = vis(t, a, L('a9').t1 + 0.05, 0.2, 0.15), b = W('a7', 4); if (v < 0.02) return null; const fila = (y: number, tx: string, num: string, fr: number, col: string, q: number) => <div style={{position: 'absolute', left: 520, top: y, width: 520, height: 70, opacity: v * suave(q / 0.15), background: 'rgba(255,247,226,.96)', border: `6px solid ${O}`, borderRadius: 18, overflow: 'hidden', fontFamily: 'Rubik', fontWeight: 900, fontSize: 38, color: O}}><div style={{position: 'absolute', left: 0, top: 0, bottom: 0, width: `${100 * fr * suave(q / 0.5)}%`, background: col}} /><span style={{position: 'absolute', left: 18, top: 9}}>{tx}</span><span style={{position: 'absolute', right: 18, top: 9}}>{num}</span></div>; return <>{fila(1286, 'Los 25', '200 millones', 1, '#ff9c90', t - a)}{t > b && fila(1364, 'Argentina', '46 millones', 0.23, '#8fb2f7', t - b)}</>;})()}
    {t > L('a9').t0 + 0.1 && t < SALE && <div style={{position: 'absolute', left: 540, top: 330, width: 500, textAlign: 'center', transform: `scale(${back((t - L('a9').t0 - 0.1) / 0.3) * (1 - suave((t - SALE + 0.15) / 0.13))})`}}><span style={{display: 'inline-block', background: '#ffd84a', border: `6px solid ${O}`, borderRadius: 26, padding: '14px 30px', fontFamily: 'Rubik', fontWeight: 900, fontSize: 52, lineHeight: 1.1, color: O, boxShadow: '0 10px 18px rgba(0,0,0,.35)'}}>¿Qué país<br />llenamos ahora?</span></div>}
    {t > R1 - 0.55 && (() => {const v = ease((t - R1 + 0.55) / 0.5); return <RotA t={0} dx={-1150 * (1 - v)} r={-8 * (1 - v)} />;})()}
  </>}>
    {vu && <Fondo f={Math.min(299, 200 + Math.round((t - R0) * FPS))} />}
    <Capa vu={vu} c={c} t={t}>
      <Mar t={t} z={c.z} ce={vu ? centro(1 - uv) : G.C} />
      {!vu && <g opacity={0.5}>{Object.entries(G.vec).map(([k, p]) => <Sil key={k} k={'v' + k} f={k.toLowerCase()} p={p} w={2} />)}</g>}
      {vu && <EuropaCae t={t} w={w} />}
      {vu ? <Arg p={PA} w={w} Sil={Sil} vel={vel} dir={-1} /> : <><path d={camino(G.ar.r)} fill="#06122e" opacity={0.4} transform={`translate(${6 * w} ${11 * w})`} /><Sil k="AR" f="e_ar" p={G.ar} w={3.6} cont="#ffd84a" /></>}
      {A && t > TV + 0.6 && t < SALE && [0, 1, 2].map((i) => {const u = ((t - TV - 0.62) * 0.5 + i / 3) % 1; return <ellipse key={i} cx={X(MARDE[0])} cy={Y(MARDE[1] + 30)} rx={(290 + 230 * u) * E} ry={(390 + 230 * u) * E} fill="none" stroke="#fff" strokeWidth={5 * w / 2.2 * 1.4} opacity={0.45 * (1 - u)} />;})}
      {cuerpos.filter((q) => q.k !== 'VA' || c.z > 1).map((q) => q.n)}{dA?.n}
      {ORD.filter((k) => !MIC.includes(k)).map((k) => {const p = G.pais[k], d = t - AT[k], e = ease(cl(d / 0.5)); if (d < 0 || d > 0.5 || t > SALE) return null; return <g key={'g' + k} opacity={1 - d / 0.5}><circle cx={p.c[0]} cy={p.c[1]} r={p.cr * (0.5 + 1.1 * e)} fill="none" stroke="#fff" strokeWidth={(16 - 13 * e) * w} />{Array.from({length: 9}, (_, i) => {const a = i * 0.698 + p.cr, R0 = p.cr * (0.7 + e); return <path key={i} d="M0,-16 L5,-5 L16,0 L5,5 L0,16 L-5,5 L-16,0 L-5,-5 Z" fill={i % 2 ? '#ffd84a' : '#fff'} stroke={O} strokeWidth={2.5} transform={`translate(${p.c[0] + Math.cos(a) * R0} ${p.c[1] + Math.sin(a) * R0}) rotate(${d * 500}) scale(${(1.5 - e) * w * 0.55})`} />;})}</g>;})}
    </Capa>
    <Viento t={t} v={vel} dir={-1} />
    {vu && <EuropaCae t={t} w={w} caras={pr} pose={PA} />}{vu && <Caida t={t - R1} />}
    {(() => {const fp = vu ? enPose(PA, mez(-300, -190, uv), mez(-330, -560, uv)) : [X(car.x), Y(car.y) - car.z * E], q = pr(fp[0], fp[1]), R = cl(mez(215, 390, uv) * q.e * E * (vu ? PA.s : 1), 62, mez(128, 330, uv)) * car.v; return R > 8 ? <Rostro T={T} t={t} id="ar" x={q.x} y={q.y} R={R * (T.habla('ar', t) ? 1.12 : 1)} rot={vu ? PA.r : car.r} op={vu ? 1 : libre(q.y, R)} cara={t > R1 - 0.3 ? 'grito' : t > SALE - 0.1 ? 'chulo' : t < 1.12 ? 'miedo' : t < 1.45 ? 'grito' : Math.abs(t - AT.ES) < 0.8 ? 'miedo' : t > TB1 && t < TB1 + 1.2 ? 'decidido' : t < TV + 1 && t > L('d1').t0 ? 'chulo' : 'feliz'} sem={3} mirar={vu ? mez(0, 0.25, uv) : foco ? mira(X(car.x)) : undefined} /> : null;})()}
    {[...cuerpos.filter((q) => !MIC.includes(q.k)).map((q) => ({...q, p: G.pais[q.k], cara: caraP(q.k, q.e)})), ...(dA && A ? [{k: 'DE', e: A, ...dA, p: G.pais.DE, cara: (t < TB1 ? 'chulo' : t < TV ? 'enfado' : t < TV + 0.7 ? 'miedo' : 'triste') as Cara}] : [])].map((q) => {const s = pr(q.x, q.y), hb = T.habla(q.k.toLowerCase(), t), R = q.p.cr * s.e * q.s * 0.88; if (R < 9 || s.x < -160 || s.x > 1240 || s.y < 150 || s.y > 2000) return null; const rot = q.k === 'DE' && t > TB1 + 0.7 && t < TB2 + 0.7 ? 0 : (((q.e.r + 180) % 360) + 360) % 360 - 180, RR = cl(R, 10, 150) * (hb ? 1.2 : 1); return <Rostro key={q.k} T={hb && !bola ? T : undefined} t={t} id={q.k.toLowerCase()} x={s.x} y={s.y} R={RR} rot={rot} op={libre(s.y, RR)} cara={hb && !bola ? hb.cara : q.cara} sem={ORD.indexOf(q.k) + 4} mirar={mira(q.x)} />;})}
    {MIC.map((k, j) => {const q = cuerpos.find((z) => z.k === k); if (!q || t > SALE + 0.3) return null; const s = pr(q.x, q.y), u = micro, o = PIN[k], gx = s.x + o[0] * u, gy = s.y + o[1] * u - 9 * (1 - u) - (T.habla('va', t) ? 9 * Math.abs(seno(t * 9 + j)) * u : 0), R = 9 + 41 * u, bo = back((t - AT[k] + 0.2) / 0.3); return <React.Fragment key={k}>{u > 0.05 && bo > 0.6 && <Svg><path d={`M${s.x},${s.y}L${gx},${gy}`} stroke={O} strokeWidth={10 * u} strokeLinecap="round" /><path d={`M${s.x},${s.y}L${gx},${gy}`} stroke="#fff" strokeWidth={5 * u} strokeLinecap="round" />{['VA', 'MC', 'SM'].includes(k) && <circle cx={s.x} cy={s.y} r={15 + 3 * seno(t * 7 + j)} fill="none" stroke="#ffd84a" strokeWidth={5 * u} />}{k === 'VA' && <circle cx={s.x} cy={s.y} r={3} fill="#fff" stroke={O} strokeWidth={1.5} />}</Svg>}<div style={{position: 'absolute', left: gx, top: gy, transform: `translate(-50%,-50%) scale(${bo})`}}><div style={{width: 2 * R, height: 2 * R, borderRadius: R, border: `${Math.max(2, R * 0.09)}px solid ${O}`, boxShadow: `0 0 0 ${Math.max(1.5, R * 0.06)}px #fff`, overflow: 'hidden', boxSizing: 'border-box'}}><img src={staticFile(`flags/${k.toLowerCase()}.png`)} style={{width: '100%', height: '100%', objectFit: 'cover', display: 'block'}} /></div></div>{u > 0.4 && <Rostro T={undefined} t={t} id={k.toLowerCase()} x={gx} y={gy} R={R * 0.84 * cl(bo, 0, 1)} cara={T.habla('va', t) ? (seno(t * 23 + j) > 0 ? 'risa' : 'feliz') : 'feliz'} sem={j} />}{u > 0.6 && t > AT[k] && <Etq x={gx} y={gy + R + 30} v={back((t - AT[k]) / 0.2) * suave((u - 0.6) / 0.2)} tam={30}>{NOM[k]}</Etq>}</React.Fragment>;})}
    {(['FR', 'ES', 'PT', 'CH', 'NL']).map((k) => {const q = cuerpos.find((z) => z.k === k), d = t - AT[k] - (k === 'ES' ? 0.35 : 0); if (!q || d < 0 || d > 1.7 || t > SALE) return null; const s = pr(q.x, q.y); return <Etq key={k} x={cl(s.x, 170, 900)} y={s.y + G.pais[k].cr * s.e * 0.88 + 34} v={back(d / 0.2) * (1 - suave((d - 1.5) / 0.18)) * libre(s.y + G.pais[k].cr * s.e * 0.88 + 34, 50)} tam={42}>{NOM[k]}</Etq>;})}
    {LISTA.map((k) => {const d = t - AT[k]; if (d < 0 || d > 1.35) return null; const up = LISTA.reduce((a, m) => a + (AT[m] > AT[k] ? suave((t - AT[m]) / 0.12) : 0), 0), y = 1366 - 70 * up + 70 * (1 - suave(d / 0.12)), v = back(d / 0.16) * (1 - suave((d - 1.2) / 0.13)) * (1 - suave((up - 2.6) / 0.4)) * (1 - suave((t - L('a5').t0 + 0.06) / 0.12)); return <div key={k} style={{position: 'absolute', right: 36, top: y - 34, transformOrigin: '100% 50%', transform: `scale(${v})`, background: '#fff6df', border: `6px solid ${O}`, borderRadius: 18, padding: '6px 18px 4px', fontFamily: 'Rubik', fontWeight: 900, fontSize: 36, color: O, boxShadow: '0 10px 18px rgba(0,0,0,.35)'}}>{NOM[k]}</div>;})}
    {bola && (() => {const q = bola, u = back((t - q.t0 - (q.id === 'a6' ? 0.42 : 0)) / 0.22) * (1 - suave((t - q.t1 + 0.08) / 0.12)), k = q.quien, b = q.id === 'm1' ? [890, 1260] : ['a7', 'a9'].includes(q.id) ? [810, 1152] : q.id === 's1' ? [890, 960] : q.id === 'n1' ? [850, 985] : [840, 1200]; return <div style={{position: 'absolute', left: b[0], top: b[1], transform: `translate(-50%,-50%) scale(${u}) rotate(${seno(t * 9) * 5}deg)`}}><div style={{width: 236, height: 236, borderRadius: 160, border: `12px solid ${O}`, boxShadow: '0 0 0 8px #fff, 0 22px 30px rgba(0,0,0,.4)', overflow: 'hidden'}}><img src={staticFile(`flags/${k}.png`)} style={{width: '100%', height: '100%', objectFit: 'cover'}} /></div><div style={{position: 'absolute', left: 128, top: 138}}><Rostro T={T} t={t} id={k} x={0} y={0} R={102} cara={q.cara} /></div></div>;})()}
  </Marco>;
};
export const DUR = Math.round(R1 * FPS);
const Capa: React.FC<{vu: boolean; c: Cam; t: number; children: React.ReactNode}> = ({vu, c, t, children}) => vu ? <Plano2 c={c}>{children}</Plano2> : <Suelo m={{id: 'enc_m', C: G.C, rect: G.rect, E}} c={c} t={t}>{children}</Suelo>;
export const TXAR: React.FC = () => <div style={{position: 'relative', width: 4000, height: 4720}}><img src={staticFile('shorts/enc_m/region.jpg')} style={{position: 'absolute', left: 0, top: 0, width: 4000, height: 4720}} /><svg width={4000} height={4720} style={{position: 'absolute', left: 0, top: 0}}><g opacity={0.5}>{Object.entries(G.vec).map(([k, p]) => <Sil key={k} k={'v' + k} f={k.toLowerCase()} p={p} w={2} />)}</g></svg></div>;
