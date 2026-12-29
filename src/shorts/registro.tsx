import React from 'react';
import {Sequence} from 'remotion';
import {Encaje, DUR, TXAR} from './Encaje';
import {crearG, DURG, TXEU} from './Gancho';
import {HF} from './Vuelo';
const EL = crearG('A'), H = Math.round(HF * 60);
const Todo: React.FC = () => <><Sequence durationInFrames={DURG}><EL /></Sequence><Sequence from={DURG}><Sequence from={H - DURG}><Encaje /></Sequence></Sequence></>;
export const CORTOS: Record<string, {Comp: React.FC; DUR: number; W?: number; H?: number}> = {enc_ar: {Comp: Todo, DUR: H + DUR}, tx_eu: {Comp: TXEU, DUR: 1, W: 3840, H: 3960}, tx_ar: {Comp: TXAR, DUR: 1, W: 4000, H: 4720}};
