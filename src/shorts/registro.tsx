import React from 'react';
import {Sequence} from 'remotion';
import {Encaje, DUR} from './Encaje';
import {crearG, DURG} from './Gancho';
export const ELEGIDA: string = 'A';
const G: Record<string, React.FC> = {A: crearG('A'), B: crearG('B'), C: crearG('C')}, EL = G[ELEGIDA];
const Todo: React.FC = () => <><Sequence durationInFrames={DURG}><EL /></Sequence><Sequence from={DURG} durationInFrames={DUR}><Encaje /></Sequence></>;
export const CORTOS: Record<string, {Comp: React.FC; DUR: number}> = {enc_ar: {Comp: Todo, DUR: DURG + DUR}, gan_A: {Comp: G.A, DUR: DURG}, gan_B: {Comp: G.B, DUR: DURG}, gan_C: {Comp: G.C, DUR: DURG}};
