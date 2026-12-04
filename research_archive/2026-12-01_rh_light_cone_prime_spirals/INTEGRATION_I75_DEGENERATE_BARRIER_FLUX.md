# P-I75 — Conservative wave flux at a degenerate barrier maximum (2026-12-04)

Pending manager audit; P1/G1 OPEN. Preflight root AGENTS, BOARD fda76e3c (M75), manuscript 91cae25d, obligations f1b44be5, prior I74 3f9fcdc5, continuity 61459cfd, research state 91e1c96f and protocol ca67d897 retrieved. Searches of board/manuscript for barrier-top, inverted oscillator, sech, tunnelling and saddle scattering found related but not this top-order flux discriminator. Full auxiliary/historical retrieval incomplete. Distinct from M75 ray timing; follows I74 by replacing particle transit time by conserved stationary wave flux. No arithmetic input.

## Governing equation and prediction

Real, time-independent Schrödinger Hamiltonian with mass M, barrier height V0>0, half-width ell. At E=V0 take dimensionless coordinate x=x_phys sqrt(2 M V0)/hbar and L=ell sqrt(2 M V0)/hbar. Set V/V0=1-(|x|/L)^(2m) inside |x|<=L, zero outside; integer m>=1. Equation y''+ (x/L)^(2m)y=0 inside, y''+y=0 outside. Conserved current j=(hbar/M) Im(psi* partial_phys psi). The even and odd real interior solutions start (e,e')=(1,0), (o,o')=(0,1). At x=L, let a=(e,e'), b=(o,o'). Wronskian det(a,b)=1. Matching to free parity waves gives transmission T=det(a,b)^2/(||a||²||b||²) and reflection R=(a·b)^2/(||a||²||b||²), since the even and odd standing-wave phase difference controls left-to-right transmission. Check free case a=(cos L,-sin L), b=(sin L,cos L): T=1. Thus T+R=1 exactly, not a phenomenological decay or probability inferred from signed energy.

Scale x=L^(m/(m+1)) z, equation y_zz+z^(2m)y=0. For z>0 the even/odd solutions are positive real constant multiples of sqrt(z) J_{-nu}(z^(m+1)/(m+1)) and sqrt(z) J_{nu}(z^(m+1)/(m+1)), nu=1/[2(m+1)], from substitution and origin series. At edge z=L^(1/(m+1)), Bessel argument L/(m+1) tends to infinity. Standard fixed-order large-argument Bessel asymptotic gives phase cos(arg +/- nu*pi/2-pi/4); derivative in x has equal leading magnitude to amplitude at the edge since local wavenumber is 1. Thus normalized vectors have angular separation nu*pi modulo pi up to O(1/L), and T tends to sin²(pi/[2(m+1)]). For m=1,2,3,4 limits are 1/2,1/4,(2-sqrt(2))/4, (3-sqrt(5))/8, respectively. This exact asymptotic is for the pure compact power barrier, not arbitrary profiles. The 1/2 appears naturally in conservative wave scattering from a nondegenerate quadratic saddle, but not for other saddle orders. Compare classical I74 logarithmic transit law only for m=1; neither transit nor transmitted flux is a discrete spectral law. Rectangular flat top has T=1/(1+L²), tending to zero by direct constant-interior transfer.

Control with factor 1+b(1-u²), u=|x|/L, |b|<1, keeps real nonnegative kinetic wavenumber squared and same top order; may change width/curvature and monotonicity away from peak. Numerical convergence to same limit is a test, not a proof for perturbed profiles. Golden coefficient used only in a control, not in native dynamics. A random choice of b is not arbitrary spatial disorder. No fit. Lab discriminator: prepare coherent one-dimensional waves incident at independently calibrated top height, measure incoming/reflected/transmitted currents versus ell and local maximum order, independently verify equal exterior wave speeds and parity. Compare quadratic and flattened potentials, no rescaling of observed transmission to force half. Dimensional control L, not RH sigma. This is ordinary conservative wave mechanics; no evidence for prime spectra or universal RH physics. No novelty claim about Bessel asymptotics or scattering.

## Executed receipt and replay
Piecewise constant midpoint transfer, exact per-cell solution, 128 and 256 cells per dimensionless length; fixed model parameters and seeded profile controls. Wronskian and flux check, absolute grid refinement and limiting numerical check. The flux check is algebraically redundant given the formula; Wronskian check independent of flux formula. No laboratory or CI replay. Finite width range only; no rigorous numerical enclosure. External search did not locate a directly relevant prior derivation of this precise family; not a literature novelty determination.
```json
{
  "seed": 751204,
  "rows": [
    {
      "name": "power1",
      "m": 1,
      "b": 0,
      "target": 0.4999999999999999,
      "ts": [
        0.49721189200967963,
        0.5093926366491784,
        0.4980997703595197,
        0.49931199218501776
      ],
      "error": 0.0006880078149821278
    },
    {
      "name": "power2",
      "m": 2,
      "b": 0,
      "target": 0.24999999999999994,
      "ts": [
        0.2732838850528424,
        0.23973489057962896,
        0.2470458026020837,
        0.24961798098066532
      ],
      "error": 0.00038201901933462845
    },
    {
      "name": "power3",
      "m": 3,
      "b": 0,
      "target": 0.14644660940672624,
      "ts": [
        0.11272988927361895,
        0.1346538380598092,
        0.14771199968591903,
        0.1464117747601307
      ],
      "error": 0.000034834646595538477
    },
    {
      "name": "power4",
      "m": 4,
      "b": 0,
      "target": 0.09549150281252627,
      "ts": [
        0.061341582759772834,
        0.10719047871179406,
        0.09720816293326572,
        0.09490451405161597
      ],
      "error": 0.0005869887609103036
    },
    {
      "name": "golden curvature control",
      "m": 1,
      "b": 0.6180339887498949,
      "target": 0.4999999999999999,
      "ts": [
        0.49643642244791963,
        0.5040388575580287,
        0.5006928012864612,
        0.5004358497151968
      ],
      "error": 0.0004358497151969454
    },
    {
      "name": "random0",
      "m": 1,
      "b": -0.2127976942807436,
      "target": 0.4999999999999999,
      "ts": [
        0.508674690535239,
        0.5017545975552805,
        0.49940312055325103,
        0.5006583686241227
      ],
      "error": 0.0006583686241228293
    },
    {
      "name": "random1",
      "m": 2,
      "b": -0.3043638981878758,
      "target": 0.24999999999999994,
      "ts": [
        0.23593793095038196,
        0.24936153903069724,
        0.24581999401937224,
        0.24929037205030682
      ],
      "error": 0.0007096279496931202
    },
    {
      "name": "random2",
      "m": 3,
      "b": -0.13992241732776164,
      "target": 0.14644660940672624,
      "ts": [
        0.10553326481410862,
        0.13155772780846564,
        0.14825034868371012,
        0.14592010134380196
      ],
      "error": 0.0005265080629242858
    },
    {
      "name": "random3",
      "m": 1,
      "b": 0.016006264090538024,
      "target": 0.4999999999999999,
      "ts": [
        0.49649895655756504,
        0.5085662302618639,
        0.49744363153582816,
        0.5002679654472545
      ],
      "error": 0.00026796544725460336
    },
    {
      "name": "random4",
      "m": 2,
      "b": 0.004444059357047081,
      "target": 0.24999999999999994,
      "ts": [
        0.2736997983114868,
        0.23967633547537986,
        0.24721136022546497,
        0.2494237286785024
      ],
      "error": 0.0005762713214975401
    },
    {
      "name": "random5",
      "m": 3,
      "b": -0.7743899546563626,
      "target": 0.14644660940672624,
      "ts": [
        0.0723037059155147,
        0.12366000802884741,
        0.12372409994562106,
        0.1327528497100599
      ],
      "error": 0.013693759696666336
    }
  ],
  "rect": [
    0.015384615384615385,
    0.000975609756097561,
    0.000061031431187061336,
    0.0000038146827137652828
  ],
  "maxdet": 1.5420997812043424e-13,
  "maxflux": 4.440892098500626e-16,
  "ref": 7.068827426737201e-7,
  "evaluations": 88,
  "cells": 2872320
}
```
```javascript
function experiment(){
let seed=751204;const rand=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
const profiles=[...Array.from({length:4},(_,i)=>({name:`power${i+1}`,m:i+1,b:0})),{name:"golden curvature control",m:1,b:(Math.sqrt(5)-1)/2},...Array.from({length:6},(_,i)=>({name:`random${i}`,m:i%3+1,b:.8*(2*rand()-1)}))];
let maxdet=0,maxflux=0,ref=0,rows=[];
function run(L,m,b,N){
let A=1,B=0,C=0,D=1,h=L/N;
for(let i=0;i<N;i++){
let u=(i+.5)/N,k=u**m*Math.sqrt(1+b*(1-u*u)),z=k*h,c=Math.cos(z),s=Math.sin(z),v=s/k,w=-k*s;
[A,B,C,D]=[c*A+v*C,c*B+v*D,w*A+c*C,w*B+c*D];
}
let det=A*D-B*C,den=(A*A+C*C)*(B*B+D*D),T=det*det/den,R=(A*B+C*D)**2/den;
maxdet=Math.max(maxdet,Math.abs(det-1));maxflux=Math.max(maxflux,Math.abs(T+R-1));return T;
}
for(let p of profiles){
let ts=[],target=Math.sin(Math.PI/(2*(p.m+1)))**2;
for(let L of [8,32,128,512]){
let n=L*128,a=run(L,p.m,p.b,n),b=run(L,p.m,p.b,2*n);ref=Math.max(ref,Math.abs(a-b));ts.push(b);}
rows.push({...p,target,ts,error:Math.abs(ts[3]-target)});
}
let rect=[8,32,128,512].map(L=>1/(1+L*L));
if(maxdet>1e-7||maxflux>1e-10||ref>1e-4||rows.some(p=>p.error>.015))throw Error(JSON.stringify({rows,maxdet,maxflux,ref}));
return {seed:751204,rows,rect,maxdet,maxflux,ref,evaluations:profiles.length*8,cells:profiles.length*3*128*(8+32+128+512)};
}
console.log(JSON.stringify(experiment(),null,2));
```
Next: independently audit parity phase relation and Bessel limit; if warranted compare physically calibrated near-top frequency-dependent scattering phase/time delay across top orders, not more generic static half thresholds. Do not promote until manager audit.
