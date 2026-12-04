# PCT54 — momentum-carrying conservative bath breaks bare sonic locking
2026-12-04. Manager M54 handoff. Scoped obstruction CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; finite-time numerical evidence. P1/G1 OPEN. No notification.

Preflight: root AGENTS, first 45 lines of research state/log/protocol/continuity, latest Cathedral summary PASS 47233781108 (unrelated), BOARD M54, prior PCT53 commit d64d443df7818b7185478c14c1cc56f78ce1a0bb. Board retains continuum footprint lane, not phase slips. Other specialists' full auxiliary histories not exhaustively checked. Previous PCT53 conserved total momentum by assigning heat no spatial momentum. Here replace the phenomenological Rayleigh sink with a separate propagating conservative field, not another contact placement sweep.

Hypothesis: primary-wave sonic locking can survive a reciprocal momentum-carrying bath without an externally imposed clock. Test the stronger condition that a pure co-moving primary wave is invariant when a finite-width conservative coupling to a second wave field is present. No arithmetic inputs, no zeta or golden target.

Model: ring coordinate x in radians (length unit R), time R/c, field normalization and contact mass unit chosen so M=1, primary wave speed 1. Two real mean-zero fields u,v with orthonormal sine/cosine modes k=1..K. Primary omega=k, bath Omega=sqrt(gap^2+c_b^2 k^2), with gap=2.3 and c_b=.65 chosen as material controls before inspecting response. Hamiltonian H=E_u+E_v+M Xdot^2/2+g/2 integral a(x-X)(u-v)^2 dx; a normalized nonnegative footprint, midpoint positive quadrature on moving interval [-.45,.45], g=.16. For physical units g in normalized modal frequency squared (times chosen field normalization); all reported quantities nondimensional. Equations from differentiating H, including reciprocal contact force -g integral a (u-v)(u_x-v_x). Translational symmetry gives exact J=M Xdot-integral(u_t u_x+v_t v_x), and H conserved. Same holds for finite Fourier and moving midpoint quadrature; no externally anchored grid. Symplectic velocity Verlet exactly preserves discrete angular momentum to roundoff because each kick has zero net torque and drift preserves the antisymmetric bilinear terms. Energy error bounded only empirically.

Exact continuum obstruction: if bath initially zero, its acceleration is g P[a u], where P removes constant mode. For a nonzero pure traveling sinusoid and footprint positive on an open interval and zero outside, a u is neither zero nor constant. Hence bath acceleration nonzero for g>0 even if Xdot equals primary wave speed. Bare PCT53 sonic sector is not invariant under this conservative displacement coupling. Initial bath energy grows as t^2 g^2 ||P(a u)||^2/2 to leading order for regular solutions (bounded footprint), and analogously projected finite modes. This is not proof of radiation to infinity, asymptotic relaxation, or impossibility of dressed traveling states. Coupling choice differs physically from co-moving velocity damping. At fixed J, H>=min_V [M V^2/2+vmin |J-MV|], vmin=min(1, min_k Omega/k) follows from mode energy/momentum inequalities and nonnegative coupling. In continuum optical branch infimum is c_b (for c_b<1); finite truncation changes it. This is a lower bound, not a claim of attainable minimum with positive coupling. No universal half-energy fraction.

Executed JS velocity Verlet, initially a pure traveling primary harmonic of energy .5 and V=1; bath at rest. Test 5 harmonic orders, generic power-law and random bath dispersions, fast/equal speed, uncoupled, alternative phase, timestep and mode refinements. Bath energy and momentum recorded separately; positive peak transfer is not irreversible heat. All ledger assertions succeeded for these cases. Initial attempt failed at JS parsing (unparenthesized negative exponentiation); corrected before executing, no numerical results from failed attempt. Results (dimensionless):
```json
[
  {
    "h": 2,
    "kind": "optical",
    "coupling": 0.16,
    "dt": 0.008,
    "T": 60,
    "phase": 0.31,
    "Km": 8,
    "vmin": 0.710743448791475,
    "detuning": 0.6419689627245813,
    "initialH": 1.001871812689854,
    "initialJ": 1.5,
    "maxE": 0.04214000247374055,
    "maxJ": 0.041898509101785324,
    "meanE": 0.026894498504781834,
    "meanJ": 0.02671246315950478,
    "minV": 1,
    "peakV": 1.0477759271919662,
    "maxHerror": 7.950576788710723e-7,
    "maxJerror": 1.9539925233402755e-14,
    "final": {
      "H": 1.001871157099069,
      "J": 1.5000000000000187,
      "Eb": 0.04214000247374055,
      "Jb": 0.041898509101785324,
      "V": 1.0365372931566066
    }
  },
  {
    "h": 3,
    "kind": "optical",
    "coupling": 0.16,
    "dt": 0.008,
    "T": 60,
    "phase": 0.31,
    "Km": 8,
    "vmin": 0.710743448791475,
    "detuning": 0.015377256662920225,
    "initialH": 1.0006752716396727,
    "initialJ": 1.5,
    "maxE": 0.019714859735393137,
    "maxJ": 0.019613711895617968,
    "meanE": 0.014386806395533379,
    "meanJ": 0.014309825013351098,
    "minV": 1,
    "peakV": 1.0309471453378416,
    "maxHerror": 6.204084568074049e-7,
    "maxJerror": 6.217248937900877e-15,
    "final": {
      "H": 1.0006754086908531,
      "J": 1.5000000000000062,
      "Eb": 0.019714859735393137,
      "Jb": 0.019613711895617968,
      "V": 1.0309471453378416
    }
  },
  {
    "h": 4,
    "kind": "optical",
    "coupling": 0.16,
    "dt": 0.008,
    "T": 60,
    "phase": 0.31,
    "Km": 8,
    "vmin": 0.710743448791475,
    "detuning": -0.528689008458044,
    "initialH": 1.0004368050125807,
    "initialJ": 1.5,
    "maxE": 0.016798231119963092,
    "maxJ": 0.016718998875610555,
    "meanE": 0.010335307067573572,
    "meanJ": 0.010283066890388564,
    "minV": 0.9938496031101769,
    "peakV": 1.002508436453101,
    "maxHerror": 5.87057271225166e-7,
    "maxJerror": 7.771561172376096e-15,
    "final": {
      "H": 1.0004364033839306,
      "J": 1.5000000000000036,
      "Eb": 0.016798231119963092,
      "Jb": 0.016718998875610555,
      "V": 1.002508436453101
    }
  },
  {
    "h": 5,
    "kind": "optical",
    "coupling": 0.16,
    "dt": 0.008,
    "T": 60,
    "phase": 0.31,
    "Km": 8,
    "vmin": 0.710743448791475,
    "detuning": -1.0184801896763092,
    "initialH": 1.0003106523826577,
    "initialJ": 1.5,
    "maxE": 0.01192977238529943,
    "maxJ": 0.01187204418722326,
    "meanE": 0.0070740643148511,
    "meanJ": 0.007037886373523105,
    "minV": 0.9982500462860673,
    "peakV": 1,
    "maxHerror": 0.0000011131039329238674,
    "maxJerror": 5.995204332975845e-15,
    "final": {
      "H": 1.0003117469612266,
      "J": 1.4999999999999967,
      "Eb": 0.01192977238529943,
      "Jb": 0.01187204418722326,
      "V": 0.9997731038078856
    }
  },
  {
    "h": 6,
    "kind": "optical",
    "coupling": 0.16,
    "dt": 0.008,
    "T": 60,
    "phase": 0.31,
    "Km": 8,
    "vmin": 0.710743448791475,
    "detuning": -1.4723074309312922,
    "initialH": 1.000198436465489,
    "initialJ": 1.5,
    "maxE": 0.0028400735701955265,
    "maxJ": 0.0028270656189274784,
    "meanE": 0.0024596702910464124,
    "meanJ": 0.002447899582934829,
    "minV": 1,
    "peakV": 1.0088059768774758,
    "maxHerror": 0.00000139514926372749,
    "maxJerror": 7.993605777301127e-15,
    "final": {
      "H": 1.000199291882365,
      "J": 1.4999999999999973,
      "Eb": 0.002740916037629068,
      "Jb": 0.002728215222302296,
      "V": 1.004435282579667
    }
  },
  {
    "h": 3,
    "kind": "power",
    "coupling": 0.16,
    "dt": 0.008,
    "T": 60,
    "phase": 0.31,
    "Km": 8,
    "vmin": 0.85,
    "detuning": 0.1766138960195689,
    "initialH": 1.0006752716396727,
    "initialJ": 1.5,
    "maxE": 0.017371827792089373,
    "maxJ": 0.01780987909799248,
    "meanE": 0.012024519868787803,
    "meanJ": 0.012339216049972065,
    "minV": 1,
    "peakV": 1.0400462258713266,
    "maxHerror": 7.924563163481927e-7,
    "maxJerror": 2.5979218776228663e-14,
    "final": {
      "H": 1.0006755992529617,
      "J": 1.5000000000000193,
      "Eb": 0.017371827792089373,
      "Jb": 0.01780987909799248,
      "V": 1.0269185078766303
    }
  },
  {
    "h": 3,
    "kind": "random",
    "coupling": 0.16,
    "dt": 0.008,
    "T": 60,
    "phase": 0.31,
    "Km": 8,
    "vmin": 0.7099646261893214,
    "detuning": -0.8701061214320358,
    "initialH": 1.0006752716396727,
    "initialJ": 1.5,
    "maxE": 0.01059339888536013,
    "maxJ": 0.010475515156237028,
    "meanE": 0.006388616274539082,
    "meanJ": 0.006301050306561141,
    "minV": 1,
    "peakV": 1.0136701854116579,
    "maxHerror": 0.0000025080408247688046,
    "maxJerror": 9.547918011776346e-15,
    "final": {
      "H": 1.000672799318154,
      "J": 1.4999999999999982,
      "Eb": 0.01059339888536013,
      "Jb": 0.010475515156237028,
      "V": 1.0136701854116579
    }
  },
  {
    "h": 3,
    "kind": "fast",
    "coupling": 0.16,
    "dt": 0.008,
    "T": 60,
    "phase": 0.31,
    "Km": 8,
    "vmin": 1.5,
    "detuning": 1.5,
    "initialH": 1.0006752716396727,
    "initialJ": 1.5,
    "maxE": 0.00013971423025531754,
    "maxJ": 0.00008702683657025353,
    "meanE": 0.00006613892530690702,
    "meanJ": 0.000040669315743732415,
    "minV": 1,
    "peakV": 1.032417451026461,
    "maxHerror": 9.893740220692164e-7,
    "maxJerror": 1.2656542480726785e-14,
    "final": {
      "H": 1.0006749141785407,
      "J": 1.4999999999999878,
      "Eb": 0.00004498294512555243,
      "Jb": 0.000027500466171048375,
      "V": 1.032417451026461
    }
  },
  {
    "h": 3,
    "kind": "equal",
    "coupling": 0.16,
    "dt": 0.008,
    "T": 60,
    "phase": 0.31,
    "Km": 8,
    "vmin": 1,
    "detuning": 0,
    "initialH": 1.0006752716396727,
    "initialJ": 1.5,
    "maxE": 0.09787261028217129,
    "maxJ": 0.0978567222699691,
    "meanE": 0.06893975641710308,
    "meanJ": 0.06892697639990802,
    "minV": 0.9930241710247639,
    "peakV": 1.0083091976395433,
    "maxHerror": 0.0000014271989109639336,
    "maxJerror": 6.661338147750939e-15,
    "final": {
      "H": 1.000676695727177,
      "J": 1.5000000000000018,
      "Eb": 0.09787261028217129,
      "Jb": 0.0978567222699691,
      "V": 0.9930241710247639
    }
  },
  {
    "h": 3,
    "kind": "optical",
    "coupling": 0,
    "dt": 0.008,
    "T": 60,
    "phase": 0.31,
    "Km": 8,
    "vmin": 0.710743448791475,
    "detuning": 0.015377256662920225,
    "initialH": 1,
    "initialJ": 1.5,
    "maxE": 0,
    "maxJ": 0,
    "meanE": 0,
    "meanJ": 0,
    "minV": 1,
    "peakV": 1,
    "maxHerror": 5.1846567039604e-9,
    "maxJerror": 4.440892098500626e-15,
    "final": {
      "H": 1.000000003349254,
      "J": 1.499999999999996,
      "Eb": 0,
      "Jb": 0,
      "V": 1
    }
  },
  {
    "h": 3,
    "kind": "optical",
    "coupling": 0.16,
    "dt": 0.008,
    "T": 60,
    "phase": 1.7,
    "Km": 8,
    "vmin": 0.710743448791475,
    "detuning": 0.015377256662920225,
    "initialH": 1.0006270006827767,
    "initialJ": 1.5,
    "maxE": 0.024303852295270875,
    "maxJ": 0.024180951389754853,
    "meanE": 0.014239692094701805,
    "meanJ": 0.01416172903851862,
    "minV": 0.9941585162040657,
    "peakV": 1.0016778954381345,
    "maxHerror": 0.0000036035527334964147,
    "maxJerror": 1.176836406102666e-14,
    "final": {
      "H": 1.0006234652610875,
      "J": 1.50000000000001,
      "Eb": 0.024303852295270875,
      "Jb": 0.024180951389754853,
      "V": 1.0016778954381345
    }
  },
  {
    "h": 3,
    "kind": "optical",
    "coupling": 0.16,
    "dt": 0.004,
    "T": 60,
    "phase": 0.31,
    "Km": 8,
    "vmin": 0.710743448791475,
    "detuning": 0.015377256662920225,
    "initialH": 1.0006752716396727,
    "initialJ": 1.5,
    "maxE": 0.019650248922813942,
    "maxJ": 0.019549320011086477,
    "meanE": 0.014369338784740658,
    "meanJ": 0.01429246441015766,
    "minV": 1,
    "peakV": 1.0310113872379976,
    "maxHerror": 1.5415612977405525e-7,
    "maxJerror": 3.019806626980426e-14,
    "final": {
      "H": 1.0006753086923077,
      "J": 1.5000000000000013,
      "Eb": 0.019650248922813942,
      "Jb": 0.019549320011086477,
      "V": 1.0310113872379976
    }
  },
  {
    "h": 3,
    "kind": "optical",
    "coupling": 0.16,
    "dt": 0.004,
    "T": 60,
    "phase": 0.31,
    "Km": 12,
    "vmin": 0.6776696179637326,
    "detuning": 0.015377256662920225,
    "initialH": 1.0006752716396727,
    "initialJ": 1.5,
    "maxE": 0.02039915203461994,
    "maxJ": 0.02029548826160617,
    "meanE": 0.014625055315532012,
    "meanJ": 0.014546614107757608,
    "minV": 1,
    "peakV": 1.030317838851913,
    "maxHerror": 1.8795880440922634e-7,
    "maxJerror": 1.7763568394002505e-14,
    "final": {
      "H": 1.0006752798321477,
      "J": 1.5000000000000029,
      "Eb": 0.02039915203461994,
      "Jb": 0.02029548826160617,
      "V": 1.030317838851913
    }
  }
]
```
Reproduction (executed JS; Node or browser console):
```js
function experiment(){
const K=8,N=16,M=1,g=.16,w=.65,pi=Math.PI;
function run({h=3,kind="optical",coupling=g,dt=.008,T=60,phase=.31,Km=K}={}){
const d=2*Km,n=2*d+1,x=new Float64Array(n),v=new Float64Array(n),f=new Float64Array(n),a=new Float64Array(Km),b=new Float64Array(Km),C=new Float64Array(d),S=new Float64Array(d);
let seed=314159;
for(let j=0;j<Km;j++){let k=j+1;a[j]=k;seed=(Math.imul(1664525,seed)+1013904223)>>>0;b[j]=kind==="optical"?Math.hypot(2.3,w*k):kind==="power"?.85*k**1.2:kind==="random"?k*(.65+.7*seed/4294967296):kind==="fast"?1.5*k:k;}
let A=Math.sqrt(.5)/h;x[2*(h-1)]=A;v[2*(h-1)+1]=h*A;x[n-1]=phase;v[n-1]=1;
function potential(force){
let E=0;if(force)f.fill(0);
for(let j=0;j<Km;j++)for(let l=0;l<2;l++){let i=2*j+l;E+=.5*(a[j]**2*x[i]**2+b[j]**2*x[d+i]**2);if(force){f[i]=-(a[j]**2)*x[i];f[d+i]=-(b[j]**2)*x[d+i];}}
if(coupling===0)return E;
for(let m=0;m<N;m++){let z=x[n-1]+.45*(2*(m+.5)/N-1),D=0,Dx=0;
for(let j=0;j<Km;j++){let k=j+1,c=Math.cos(k*z)/Math.sqrt(pi),s=Math.sin(k*z)/Math.sqrt(pi),i=2*j;C[i]=c;C[i+1]=s;S[i]=-k*s;S[i+1]=k*c;D+=c*(x[i]-x[d+i])+s*(x[i+1]-x[d+i+1]);Dx+=S[i]*(x[i]-x[d+i])+S[i+1]*(x[i+1]-x[d+i+1]);}
let F=coupling*D/N;E+=.5*F*D;if(force){for(let i=0;i<d;i++){f[i]-=F*C[i];f[d+i]+=F*C[i];}f[n-1]-=F*Dx/M;}}
return E;}
function measure(){let H=potential(false),J=M*v[n-1],Eb=0,Jb=0;for(let i=0;i<n-1;i++)H+=.5*v[i]**2;H+=.5*M*v[n-1]**2;
for(let j=0;j<Km;j++){let i=2*j,k=j+1;J+=k*(x[i]*v[i+1]-x[i+1]*v[i]);let jb=k*(x[d+i]*v[d+i+1]-x[d+i+1]*v[d+i]);J+=jb;Jb+=jb;Eb+=.5*(v[d+i]**2+v[d+i+1]**2+b[j]**2*(x[d+i]**2+x[d+i+1]**2));}
return {H,J,Eb,Jb,V:v[n-1]};}
let init=measure(),maxE=0,maxJ=0,maxHerror=0,maxJerror=0,meanE=0,meanJ=0,count=0,minV=1,peakV=1;
potential(true);let steps=Math.round(T/dt);
for(let s=0;s<steps;s++){for(let i=0;i<n;i++){v[i]+=.5*dt*f[i];x[i]+=dt*v[i];}potential(true);for(let i=0;i<n;i++)v[i]+=.5*dt*f[i];if(s%10===0||s===steps-1){let r=measure();maxE=Math.max(maxE,r.Eb);maxJ=Math.max(maxJ,Math.abs(r.Jb));minV=Math.min(minV,r.V);peakV=Math.max(peakV,r.V);maxHerror=Math.max(maxHerror,Math.abs(r.H-init.H)/init.H);maxJerror=Math.max(maxJerror,Math.abs(r.J-init.J));if(s>=steps/2){meanE+=r.Eb;meanJ+=r.Jb;count++;}}}
if(maxHerror>.001||maxJerror>1e-9)throw Error("ledger failed "+JSON.stringify({h,kind,maxHerror,maxJerror}));
return {h,kind,coupling,dt,T,phase,Km,vmin:Math.min(...Array.from(b,(o,i)=>o/(i+1))),detuning:b[h-1]-h,initialH:init.H,initialJ:init.J,maxE,maxJ,meanE:meanE/count,meanJ:meanJ/count,minV,peakV,maxHerror,maxJerror,final:measure()};
}
return [...[2,3,4,5,6].map(h=>({h})),...["power","random","fast","equal"].map(kind=>({kind})),{coupling:0},{phase:1.7},{dt:.004},{Km:12,dt:.004}].map(run);
}
console.log(JSON.stringify(experiment(),null,2));
```

Limitations: conservative finite ring with returns, finite Fourier projection and fixed 16-node footprint approximation, no thermalization, no outgoing boundary, no microscopic material identification, no experimental data. Investigator chose all material parameters and controls; no statistical significance or novelty claim. The mode and phase controls are deterministic; no claim of arithmetic selectivity. Bath frequencies near primary frequency can produce transfer by ordinary coupled-mode physics. Pure-wave sonic invariance fails for this new coupling, not a contradiction of PCT53 under its own Rayleigh assumptions. No broad RH falsification. Manager audit requested: sign of contact torque, invariance obstruction, finite-mode momentum, and distinction between closed bath transfer and irreversible radiation. RESUME HERE: if assigned, test dressed traveling solutions using a continuum bath with outgoing conditions and independent energy/momentum flux, or a distinct mechanism from manager; do not repeat passive nodal or sonic parameter sweeps. No schedule or protected workflow changes.
