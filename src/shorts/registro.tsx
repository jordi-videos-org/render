import React from 'react';
import {Comp, DUR} from './EstadoVs';
const V = (v: string) => () => <Comp v={v} />;
export const CORTOS: Record<string, {Comp: any; DUR: number}> = {evs: {Comp, DUR}, evsA: {Comp: V('A'), DUR}, evsB: {Comp: V('B'), DUR}, evsC: {Comp: V('C'), DUR}};
