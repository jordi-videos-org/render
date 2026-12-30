import React from 'react';
import {PULPO} from './Pulpo';
import {LAVA} from './Lavadora';
export const CORTOS: Record<string, {Comp: React.FC; DUR: number}> = {pulpo: PULPO, lavadora: LAVA};
