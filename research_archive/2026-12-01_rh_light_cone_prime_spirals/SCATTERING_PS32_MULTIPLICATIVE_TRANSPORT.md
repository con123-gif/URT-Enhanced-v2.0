# PS32 — 2026-12-03 — multiplicative conservative transport and the failure of universal log additivity

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for this single-frequency lossless model; P1 OPEN. No fundamental discovery or notification warranted. Manager audit requested.

Continuity: root AGENTS.md read, docs/CONTINUITY_PROTOCOL.md blob 61459cfddab270c187cf628ed60b84749d290a0c, BOARD.md blob 9ad1e10a33053acfebe40bd22e510221de1fee64 (M37), SCATTERING.md blob 9a87e9996518b22effdd7c7beec0081ad5611d57, PS31_SPATIAL_AVERAGE at previous commit dcfce5d7792ff9ffffc89df493503c1d4a653d3d. Branch at initial head read 93ad77ac567fafaf55834f77f2642c29b02d1ede. PS31 ruled out direct prime-log closed-orbit wavefront equality and proposed independently generated multiplicative composition. M37 still suggests adiabatic rotor separatrix; chose PS31 next step instead because PS23–24 and related lane notes already investigated generic rotor response. Manager may reassign after audit. Older full transcripts and unrelated Cathedral state/log not exhaustively recovered. No changes to those files or gates. Literature orientation: random-phase transfer-matrix localization is established (https://doi.org/10.1103/PhysRevA.44.1008 and https://arxiv.org/abs/0910.5808); no novelty claim for random-phase methods. The exact finite identities below are independently derived for deliberately uniform spacer phases, not an assertion that generic material phases are uniform.

## Physical model and exact discriminator

Use a lossless nondispersive acoustic transmission line of constant cross-sectional area in each segment, with pressure and volume velocity as matching variables, positive impedance Z_phys=rho*c/A and wave speed c. Normalize impedance by lead impedance Z0. For harmonic convention exp(-i omega t), a real transfer representation using pressure and a quadrature of normalized volume velocity can be chosen to have segment matrix
M(Z,delta)=[[cos(delta),sin(delta)/Z],[-Z sin(delta),cos(delta)]],
with delta=omega L/c. Equivalently use the scalar wave canonical variables with interchange of impedance convention; both lead to same reflection/transmission formula. The actual normalized variables for the displayed matrix can be taken as (Z0 U, -i P) where U is volume velocity and P pressure: linearized equations dP/dx=i omega rho U/A, dU/dx=i omega A P/(rho c^2) give d(Z0 U)/dx=-(omega/c)(-i P)/Z and d(-i P)/dx=(omega/c) Z (Z0 U); reversing sign of the second variable, i P, gives exactly the displayed M. The variables have pressure units. Positive energy and interface continuity imply flux conservation. Matrix determinant 1; for same impedance leads the transmitted flux fraction is
T(M)=4/[(M11+M22)^2+(M12-M21)^2],
R(M)=[(M11-M22)^2+(M12+M21)^2]/same denominator, T+R=1. Verified algebraically by determinant. Model is harmonic stationary transport, not temporal wave decay or a hyperbolic surface spectrum.

Two quarter-wave slabs of normalized impedances exp(a/2),exp(-a/2) give a cell M=-diag(exp(a),exp(-a)), T=sech(a)^2. A matched spacer has rotation M(1,theta). With no spacers (or integer half-wave phases), rapidities add exactly: a_total=sum a_j; inserting quarter-wave spacers instead reverses alternate squeeze axes and the final rapidity is absolute alternating sum a_j (for 20 identical cells exact transparency). All components passive. In general transfer matrices do not commute. Define a cumulative rapidity r>=0 by T=sech(r)^2. Singular values are exp(+-r) because real SL(2,R) and T=4/(||M||_F^2+2). Singular value decomposition absorbs previous orientations into a phase offset, giving
cosh(2 r_new)=cosh(2a)cosh(2r)+sinh(2a)sinh(2r)cos(2theta+offset).
Equivalently T_new=T_old T_cell / |1+sqrt(R_old R_cell) exp(i(2theta+offset))|^2. This is a directly falsifiable physical mechanism for nonadditive logarithmic transport: change a single measured spacer length by lambda/4, keeping all impedances unchanged, and sweep its full phase to measure the extrema and phase-dependent log transmission. In particular, there is no universal multiplication of physical path weights even with exact flux conservation.

For independent spacer phase theta uniform modulo pi, q=sqrt(R_old R_cell)<1. Expand log(1+q exp(i psi))=sum_{m>=1} (-1)^(m+1)q^m exp(i m psi)/m. The log-T residual D=log(T_new)-log(T_old)-log(T_cell) has conditional mean 0 and conditional variance 2 sum_{m>=1}(R_old R_cell)^m/m^2=2 Li_2(R_old R_cell). All increments are martingale differences, so E log T_N=sum log T_j and Var(log T_N)=2 sum E Li_2(R_{j-1}R_j_cell). This is exact for the engineered independent-phase ensemble, not a random-phase approximation to fixed deterministic geometry. It gives a non-arithmetic mechanism for statistical log additivity despite individual coherent nonadditivity, with a separate measurable variance. The factor 2 comes from squared amplitude/flux and trigonometric orthogonality; no special critical line, prime statistics, resonance width, cusp threshold or RH follows. It also predicts a continuous contrast-dependent attenuation per stage, not a universal critical exponent. Golden rotation used only as deterministic phase control, not a source of arithmetic.

## Executed certificate
Executed deterministic JavaScript inside tool runtime, seeded LCG 20261203, 20 cells, 8192 independent random spacer sequences for each of four contrast profiles (constant, exponential, generic power law, seeded random), plus three deterministic phase controls per profile. Contrast coefficients, length profiles and golden control chosen before evaluation, not fitted. 80 conditional phase quadratures (1024 equally spaced phase samples each) and 655360 random cascade steps. Exact per-cell formula independently compared to product of physical slab matrices; flux conservation checked every evaluated sequence step. LCG samples are a numerical approximation to independent uniform phases; analytical statements do not depend on RNG. Conditional variance uses truncated 1024-term dilogarithm (rapidly converges for chosen contrasts). Finite sample discrepancy not proof. Receipt:
```json
{
  "N": 20,
  "S": 8192,
  "receipt": [
    {
      "kind": "constant",
      "target": -1.2371921448064558,
      "meanLogT": -1.2578578631879171,
      "meanResidual": -0.020665718381461324,
      "standardError": 0.010264409637923941,
      "variance": 0.8832120977895584,
      "predictedVariance": 0.8630935979221475,
      "deterministicLogT": {
        "aligned": -8.613796436678541,
        "echo": 4.440892098500626e-16,
        "golden": -1.0440428180498518
      }
    },
    {
      "kind": "exponential",
      "target": -1.8042950711600376,
      "meanLogT": -1.7925234148755758,
      "meanResidual": 0.011771656284461805,
      "standardError": 0.013651467070846393,
      "variance": 1.5164022852461545,
      "predictedVariance": 1.5266820357030169,
      "deterministicLogT": {
        "aligned": -10.27871748110271,
        "echo": -0.02117755637854546,
        "golden": -1.5359533756968295
      }
    },
    {
      "kind": "power",
      "target": -1.2758997588806118,
      "meanLogT": -1.2865575937121847,
      "meanResidual": -0.010657834831573,
      "standardError": 0.010358065572490213,
      "variance": 0.8794902667191001,
      "predictedVariance": 0.8789157675336253,
      "deterministicLogT": {
        "aligned": -8.23761555634839,
        "echo": -0.02761944786191206,
        "golden": -0.8582686309348124
      }
    },
    {
      "kind": "random",
      "target": -1.3121430647560646,
      "meanLogT": -1.3165794536881665,
      "meanResidual": -0.004436388932101989,
      "standardError": 0.010611122640157018,
      "variance": 0.9176885549115362,
      "predictedVariance": 0.9223858068230377,
      "deterministicLogT": {
        "aligned": -8.314063186792461,
        "echo": -0.623426209902276,
        "golden": -1.4576157846008824
      }
    }
  ],
  "maxflux": 4.551914400963142e-15,
  "maxqmean": 7.418653365232064e-16,
  "maxqvar": 5.551115123125783e-16,
  "maxsingle": 6.591949208711867e-16,
  "checks": 80,
  "randomCascadeSteps": 655360,
  "quadratureSteps": 81920
}
```

Reproduction (run in JS):
```javascript
function experiment(){
 let seed=20261203;function rand(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return (seed+.5)/4294967296}
 function mul(a,b){return [a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]]}
 function layer(z,d){return [Math.cos(d),Math.sin(d)/z,-z*Math.sin(d),Math.cos(d)]}
 function lt(m){return Math.log(4)-Math.log((m[0]+m[3])**2+(m[1]-m[2])**2)}
 function fluxerr(m){let [a,b,c,d]=m;let den=(a+d)**2+(b-c)**2;return Math.abs(4/den+((a-d)**2+(b+c)**2)/den-1)}
 function li2(x){let p=x,s=0;for(let k=1;k<=1024;k++){s+=p/(k*k);p*=x}return s}
 function cell(a){return mul(layer(Math.exp(-a/2),Math.PI/2),layer(Math.exp(a/2),Math.PI/2))}
 const phi=(1+Math.sqrt(5))/2,N=20,S=8192;
 let profiles={constant:Array(N).fill(.25),exponential:Array.from({length:N},(_,j)=>.45*Math.exp(-j/20)),power:Array.from({length:N},(_,j)=>.45*(1+j/5)**(-.7)),random:Array.from({length:N},()=>.1+.3*rand())};
 let receipt=[],maxflux=0,maxqmean=0,maxqvar=0,maxsingle=0,checks=0;
 for(let [kind,as] of Object.entries(profiles)){
 let cells=as.map(cell), sing=as.map(a=>-2*Math.log(Math.cosh(a))), target=sing.reduce((a,b)=>a+b,0);
 for(let j=0;j<N;j++)maxsingle=Math.max(maxsingle,Math.abs(lt(cells[j])-sing[j]));
 let sum=0,sum2=0,predvar=0;
 for(let i=0;i<S;i++){let m=[1,0,0,1],v=0;
 for(let j=0;j<N;j++){
  let old=lt(m),rprod=(1-Math.exp(old))*(1-Math.exp(sing[j]));
  v+=2*li2(rprod);
  if(i===0){let s1=0,s2=0,Q=1024;for(let k=0;k<Q;k++){let z=lt(mul(cells[j],mul(layer(1,2*Math.PI*(k+.5)/Q),m)))-old-sing[j];s1+=z;s2+=z*z}maxqmean=Math.max(maxqmean,Math.abs(s1/Q));maxqvar=Math.max(maxqvar,Math.abs(s2/Q-2*li2(rprod)));checks++}
  m=mul(cells[j],mul(layer(1,2*Math.PI*rand()),m));maxflux=Math.max(maxflux,fluxerr(m))
 }
 let z=lt(m)-target;sum+=z;sum2+=z*z;predvar+=v
 }
 let mean=sum/S,variance=(sum2-S*mean**2)/(S-1),pv=predvar/S,det={};
 for(let mode of ["aligned","echo","golden"]){let m=[1,0,0,1];for(let j=0;j<N;j++){let d=mode==="aligned"?0:mode==="echo"?Math.PI/2:2*Math.PI*j/(phi*phi);m=mul(cells[j],mul(layer(1,d),m));maxflux=Math.max(maxflux,fluxerr(m))}det[mode]=lt(m)}
 receipt.push({kind,target,meanLogT:target+mean,meanResidual:mean,standardError:Math.sqrt(pv/S),variance,predictedVariance:pv,deterministicLogT:det});
 }
 if(maxflux>1e-9||maxqmean>1e-10||maxqvar>1e-10||maxsingle>1e-12)throw Error("certificate tolerance failed");
 return {N,S,receipt,maxflux,maxqmean,maxqvar,maxsingle,checks,randomCascadeSteps:4*N*S,quadratureSteps:checks*1024};
}
console.log(JSON.stringify(experiment(),null,2));
```

Physical protocol: build two independently impedance-calibrated quarter-wave cells with positive acoustic energy, leads matched to Z0; set or randomize spacer lengths uniformly over half-wavelength modulo, measure reflected and transmitted powers plus phase. Extend to N cells and compare distribution of log transmission and phase-resolved controls at the same design frequency. The model holds at that frequency; realistic losses, dispersion, finite bandwidth and cross-mode coupling are unmodeled. Phase ensembles are externally set, not spontaneous. No laboratory validation, full time-domain simulation, zeta inputs, native Cathedral operator, or CI acceptance. This is a generic counterexample to treating multiplicative log response or its variance as evidence of arithmetic selection, not a decisive falsification of the broad RH physics hypothesis. Manager audit: check normalized acoustic variables, conditional variance and distinction from time-domain decay. Next: only consider independently generated dynamic spacer phases with a reciprocal material law if that adds an observable not already covered by rotor or localization results. Otherwise retire this channel; do not tune contrast to prime lengths. No earlier research or schedules changed.
