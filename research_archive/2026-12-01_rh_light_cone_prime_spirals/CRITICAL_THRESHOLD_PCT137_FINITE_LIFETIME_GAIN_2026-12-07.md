# PCT137 — finite-lifetime internal pump: transient gain versus a physical critical threshold
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped two-mode model; P1/G1 OPEN. Manager handoff via this note. Prior PCT136 (52dddc40bfcbf3f8e3384d4603088b4c4e06d8b9) found boundary-induced square-root survival, not universal. Read AGENTS, leading state/log/protocol/continuity and BOARD opening, directory listing, PCT70 dark-pair Floquet, PCT98 finite pulse, PCE118 dark manifold, X99 parametric instability. These already establish parametric growth and finite visibility; do NOT re-claim them. Distinct new test here: finite lifetime of an autonomous energy reservoir, transient optimal amplification and nonlinear radiation balance versus permanent instability. Incomplete historical inspection and no current CI review; independent RH lane, no edits to Cathedral gates/registry/board/workflows/schedules.

Hypothesis: a weakly radiating internal reservoir could still create a sharp energy threshold for transfer into strongly radiating modes; distinguish a transient gain from a lasting bifurcation. Two unit masses, acoustic x and internal y, positive potential V=w²x²/2+O²(y+g x²/O²)²/2, reciprocal forces, separate initially quiescent ideal acoustic ports damping 2gx and 2gy. H=(xdot²+ydot²)/2+V, Hdot=-2gx xdot²-2gy ydot². Including two outgoing port energies conserves total energy. w,O,gx,gy inverse time; g inverse time² per displacement. All numerical parameters illustrative, no fit, no prime/zeta data. Null V harmonic; generic even-power coupling V=w²x²/2+O²y²/2+g y²x² (g then has different units, numerical magnitude merely chosen). Detuning and seeded random material frequencies. Acoustic damping fixed .04, pump initial displacement .9, zero velocity, acoustic seeds specified in code. Equal pump energy only at fixed O; not equal across detunings. 

Exact result for positive gx,gy: H proper (bounded x and y follows from square potential), dissipation vanishes only when both velocities zero. Largest invariant subset there is origin: V_y=0 requires y=-g x²/O² and V_x=w²x=0. LaSalle implies all finite initial states converge to origin (with both ports open); no finite energy threshold for permanent self-sustained oscillation in this model. Does not preclude large transient radiative transfer. On invariant x=0, y=A exp(-gy t)[cos(nu t)+gy/nu sin(nu t)], nu=sqrt(O²-gy²), O>gy. Tangent acoustic x''+2gx x'+(w²+2g y(t))x=0. With E_x=(v²+w²x²)/2, E_x'=-2gx v²-2g y xv <=2|g y| E_x/w. Hence E_x(t)/E_x(0)<=exp[2|g| A sqrt(1+gy²/nu²)/(w gy)], uniform in time for nonzero gy. This is a deliberately loose rigorous bound on tangent gain, not a bound on full nonlinear normalized gain. It diverges when gy goes to zero, so permanent-pump Floquet results cannot be imported at finite lifetime. At fixed gy, linear gain finite for any pump amplitude; arbitrary small seeds remain small in tangent dynamics. Exact full system at x=v=0 never emits through acoustic port. Continuous dependence over finite time plus global decay gives acoustic radiation tending to zero as seed tends to zero: for any desired tolerance choose finite T with dark residual energy below tolerance, then use continuity of acoustic radiation and H(T); all later radiation bounded by H(T). No uniform statement as gy tends to zero. A finite detector threshold thus depends on seed, material and observation duration, not a universal critical energy. This is a scoped physical obstruction, not RH.

Numerics: integrate 2x2 fundamental matrix in energy coordinates (w x,v). Largest squared singular value maximized over sampled times, initial unit direction from corresponding eigenvector. This is a deliberately optimized linear perturbation, not typical preparation; direct full nonlinear dynamics and radiation ledgers use this direction. Liouville determinant exp(-2gx t) independent check. Finite horizon max(120,8/gy), steps .02, central refinement .01. The maximum is sampled, not a continuous global optimization; finite horizon cannot certify asymptotic rates, but exact Lyapunov argument handles convergence. No independent CI or laboratory validation. No emitted frequency spectrum or arithmetic statistics measured. Numerical data and replay below. Next: examine the singular weak-loss limit with independent physical reservoir geometry determining gy rather than prescribing it, after checking overlap; prioritize discriminating independent observables over further parameter sweeps. No substantial fundamental discovery or decisive broad falsification; no routine notification.

## Executed JavaScript (Node replay)
~~~javascript
function experiment(){
const w=1,g=.2,gx=.04,A=.9;
function ck(b,m){if(!b)throw Error(m)}
function rk(f,t,z,h){let a=f(t,z),b=f(t+h/2,z.map((x,i)=>x+h*a[i]/2)),c=f(t+h/2,z.map((x,i)=>x+h*b[i]/2)),d=f(t+h,z.map((x,i)=>x+h*c[i]));return z.map((x,i)=>x+h*(a[i]+2*b[i]+2*c[i]+d[i])/6)}
function pump(t,O,gy){let nu=Math.sqrt(O*O-gy*gy);return A*Math.exp(-gy*t)*(Math.cos(nu*t)+gy/nu*Math.sin(nu*t))}
function lin(O,gy,kind,h=.02){
let z=[1,0,0,1],max=1,tm=0,dir=[1,0],deterr=0, T= Math.max(120,8/gy),n=Math.ceil(T/h);h=T/n;
const f=(t,z)=>{let y=pump(t,O,gy),k=w*w+(kind==="quadratic"?2*g*y*y:kind==="linear"?0:2*g*y);return [w*z[2],w*z[3],-k*z[0]/w-2*gx*z[2],-k*z[1]/w-2*gx*z[3]]}
for(let j=0;j<n;j++){let t=j*h;z=rk(f,t,z,h);let [a,b,c,d]=z;let aa=a*a+c*c,bb=b*b+d*d,ab=a*b+c*d;let l=(aa+bb+Math.hypot(aa-bb,2*ab))/2;if(l>max){max=l;tm=t+h;let u=ab,v=l-aa;if(Math.hypot(u,v)<1e-30){u=1;v=0}let norm=Math.hypot(u,v);dir=[u/norm,v/norm]}deterr=Math.max(deterr,Math.abs(a*d-b*c-Math.exp(-2*gx*(t+h))))}
let bound=Math.exp(2*g*A*Math.sqrt(1+gy*gy/(O*O-gy*gy))/(w*gy));if(kind==="cubic")ck(max<=bound*(1+1e-8),"gain bound");ck(deterr<2e-7,"Wronskian");return {O,gy,kind,h,T,max,tm,dir,deterr,bound:kind==="cubic"?bound:null}
}
function full(row,eps,h=.02){
let {O,gy,kind,dir}=row;let x=eps*dir[0]/w,v=eps*dir[1],z=[x,v,A,0,0,0];
function V(x,y){return kind==="quadratic"?w*w*x*x/2+O*O*y*y/2+g*y*y*x*x:kind==="linear"?w*w*x*x/2+O*O*y*y/2:w*w*x*x/2+O*O*(y+g*x*x/(O*O))**2/2}
function f(t,z){let [x,v,y,u]=z;let fx=w*w*x,fy=O*O*y;if(kind==="cubic"){fx+=2*g*x*(y+g*x*x/(O*O));fy+=g*x*x}else if(kind==="quadratic"){fx+=2*g*y*y*x;fy+=2*g*y*x*x}return [v,-fx-2*gx*v,u,-fy-2*gy*u,2*gx*v*v,2*gy*u*u]}
const en=z=>(z[1]**2+z[3]**2)/2+V(z[0],z[2]);let E=en(z),T=row.T,n=Math.ceil(T/h);h=T/n;let err=0,max=1;
for(let j=0;j<n;j++){z=rk(f,j*h,z,h);err=Math.max(err,Math.abs(en(z)+z[4]+z[5]-E)/E);max=Math.max(max,(w*w*z[0]**2+z[1]**2)/(eps*eps))}
ck(err<1e-5,"energy ledger");return {O,gy,kind,eps,h,max,acoustic:z[4]/E,pump:z[5]/E,residual:en(z)/E,err}
}
let rows=[];for(let gy of [.004,.01,.025,.06])rows.push(lin(2,gy,"cubic"));for(let O of [1.8,2.2])rows.push(lin(O,.01,"cubic"));for(let kind of ["linear","quadratic"])rows.push(lin(2,.01,kind));let seed=137;for(let i=0;i<4;i++){seed=(Math.imul(seed,1664525)+1013904223)>>>0;rows.push(lin(1.7+.6*seed/4294967296,.01,"cubic"))}
let refine=lin(2,.01,"cubic",.01);ck(Math.abs(refine.max/rows[1].max-1)<.001,"gain convergence");
let trials=[];for(let row of rows.slice(0,8))for(let eps of [1e-6,.01])trials.push(full(row,eps));trials.push(full(rows[1],1e-6,.01),full(rows[1],.01,.01));ck(Math.abs(trials[2].max/rows[1].max-1)<.005,"small signal");
return {rows,refine,trials,maxLedger:Math.max(...trials.map(x=>x.err)),maxWronskian:Math.max(...rows.map(x=>x.deterr))}
}
console.log(JSON.stringify(experiment(),null,2));
~~~
## Output
~~~json
{
  "rows": [
    {
      "O": 2,
      "gy": 0.004,
      "kind": "cubic",
      "h": 0.02,
      "T": 2000,
      "max": 6334.036424589769,
      "tm": 201.32000000000002,
      "dir": [
        -0.70241980300322,
        0.7117628961591898
      ],
      "deterr": 2.3617632849415315e-9,
      "bound": 1.2206229873416723e+39
    },
    {
      "O": 2,
      "gy": 0.01,
      "kind": "cubic",
      "h": 0.02,
      "T": 800,
      "max": 33.39497952354312,
      "tm": 81.94,
      "dir": [
        -0.7041039860318379,
        0.710096878499038
      ],
      "deterr": 2.352472383559956e-9,
      "bound": 4313172074282247.5
    },
    {
      "O": 2,
      "gy": 0.025,
      "kind": "cubic",
      "h": 0.02,
      "T": 320,
      "max": 4.101997877045051,
      "tm": 31.68,
      "dir": [
        -0.7088984152655302,
        0.7053105960029382
      ],
      "deterr": 2.3328483034212866e-9,
      "bound": 1796094.4792848218
    },
    {
      "O": 2,
      "gy": 0.06,
      "kind": "cubic",
      "h": 0.019999000049997502,
      "T": 133.33333333333334,
      "max": 1.8188898493253662,
      "tm": 12.859357032148393,
      "dir": [
        -0.7247952947748229,
        0.6889642811294918
      ],
      "deterr": 2.3014081196315317e-9,
      "bound": 404.52026084832687
    },
    {
      "O": 1.8,
      "gy": 0.01,
      "kind": "cubic",
      "h": 0.02,
      "T": 800,
      "max": 2.335001208422873,
      "tm": 13.959999999999999,
      "dir": [
        -0.9631614850390477,
        0.2689236950091527
      ],
      "deterr": 2.3706798191192036e-9,
      "bound": 4313627396664246
    },
    {
      "O": 2.2,
      "gy": 0.01,
      "kind": "cubic",
      "h": 0.02,
      "T": 800,
      "max": 2.0539635054390732,
      "tm": 11.98,
      "dir": [
        -0.291114640871501,
        0.956688175880865
      ],
      "deterr": 2.348894079240438e-9,
      "bound": 4312835220726242.5
    },
    {
      "O": 2,
      "gy": 0.01,
      "kind": "linear",
      "h": 0.02,
      "T": 800,
      "max": 1,
      "tm": 0,
      "dir": [
        1,
        0
      ],
      "deterr": 2.2378615627260956e-9,
      "bound": null
    },
    {
      "O": 2,
      "gy": 0.01,
      "kind": "quadratic",
      "h": 0.02,
      "T": 800,
      "max": 1.078308202246403,
      "tm": 0.48000000000000004,
      "dir": [
        -0.9238403457189177,
        0.38277802395376664
      ],
      "deterr": 2.8891394832086803e-9,
      "bound": null
    },
    {
      "O": 1.873497593216598,
      "gy": 0.01,
      "kind": "cubic",
      "h": 0.02,
      "T": 800,
      "max": 4.237664870813205,
      "tm": 30.2,
      "dir": [
        -0.9276417282980158,
        0.3734713160609128
      ],
      "deterr": 2.358461925755506e-9,
      "bound": 4313443053611459
    },
    {
      "O": 2.122989641549066,
      "gy": 0.01,
      "kind": "cubic",
      "h": 0.02,
      "T": 800,
      "max": 3.6628844158176213,
      "tm": 27.18,
      "dir": [
        -0.3644620348330874,
        0.9312182478695988
      ],
      "deterr": 2.3528207715450833e-9,
      "bound": 4312953701401440.5
    },
    {
      "O": 2.074740242306143,
      "gy": 0.01,
      "kind": "cubic",
      "h": 0.02,
      "T": 800,
      "max": 9.496370486210562,
      "tm": 51.96,
      "dir": [
        -0.5106922740394291,
        0.859763572871308
      ],
      "deterr": 2.353720107706181e-9,
      "bound": 4313034750719161.5
    },
    {
      "O": 2.1434654164593665,
      "gy": 0.01,
      "kind": "cubic",
      "h": 0.02,
      "T": 800,
      "max": 2.901613060938371,
      "tm": 21.06,
      "dir": [
        -0.3223049288265153,
        0.94663590300291
      ],
      "deterr": 2.352054995213848e-9,
      "bound": 4312920949329557
    }
  ],
  "refine": {
    "O": 2,
    "gy": 0.01,
    "kind": "cubic",
    "h": 0.01,
    "T": 800,
    "max": 33.39555947553766,
    "tm": 81.93,
    "dir": [
      -0.70410395008595,
      0.7100969141415571
    ],
    "deterr": 1.557243778371742e-10,
    "bound": 4313172074282247.5
  },
  "trials": [
    {
      "O": 2,
      "gy": 0.004,
      "kind": "cubic",
      "eps": 0.000001,
      "h": 0.02,
      "max": 6334.017606042911,
      "acoustic": 2.093589313362454e-8,
      "pump": 0.9999995641403217,
      "residual": 1.1275944352344115e-7,
      "err": 3.0216434169587015e-7
    },
    {
      "O": 2,
      "gy": 0.004,
      "kind": "cubic",
      "eps": 0.01,
      "h": 0.02,
      "max": 1429.3732066984992,
      "acoustic": 0.28663757123678296,
      "pump": 0.7133621898145862,
      "residual": 2.13140058216513e-8,
      "err": 2.1763462504418883e-7
    },
    {
      "O": 2,
      "gy": 0.01,
      "kind": "cubic",
      "eps": 0.000001,
      "h": 0.02,
      "max": 33.39496502303639,
      "acoustic": 7.007394607303395e-11,
      "pump": 0.9999997979765046,
      "residual": 1.1308410737846262e-7,
      "err": 8.886931423949955e-8
    },
    {
      "O": 2,
      "gy": 0.01,
      "kind": "cubic",
      "eps": 0.01,
      "h": 0.02,
      "max": 32.95036984000573,
      "acoustic": 0.006860562855066196,
      "pump": 0.9931392401696691,
      "residual": 1.0866605285314881e-7,
      "err": 8.830921172376436e-8
    },
    {
      "O": 2,
      "gy": 0.025,
      "kind": "cubic",
      "eps": 0.000001,
      "h": 0.02,
      "max": 4.101997640637856,
      "acoustic": 5.376900055223229e-12,
      "pump": 0.9999998852559095,
      "residual": 1.1121366415897571e-7,
      "err": 3.525049525252405e-9
    },
    {
      "O": 2,
      "gy": 0.025,
      "kind": "cubic",
      "eps": 0.01,
      "h": 0.02,
      "max": 4.100230158823342,
      "acoustic": 0.0005371953542131086,
      "pump": 0.999462690357207,
      "residual": 1.1076177893282112e-7,
      "err": 3.5268013694247165e-9
    },
    {
      "O": 2,
      "gy": 0.06,
      "kind": "cubic",
      "eps": 0.000001,
      "h": 0.019999000049997502,
      "max": 1.8188898389837935,
      "acoustic": 1.5119252308988215e-12,
      "pump": 0.9999999200264488,
      "residual": 1.0977969114653305e-7,
      "err": 2.9807651957117607e-8
    },
    {
      "O": 2,
      "gy": 0.06,
      "kind": "cubic",
      "eps": 0.01,
      "h": 0.019999000049997502,
      "max": 1.8188169370856913,
      "acoustic": 0.0001511673936069964,
      "pump": 0.9998487395024593,
      "residual": 1.2290627227430435e-7,
      "err": 2.98023386431305e-8
    },
    {
      "O": 1.8,
      "gy": 0.01,
      "kind": "cubic",
      "eps": 0.000001,
      "h": 0.02,
      "max": 2.3350008048381734,
      "acoustic": 1.5966506315607435e-12,
      "pump": 0.9999998463920213,
      "residual": 1.1302467298167919e-7,
      "err": 4.058171062819362e-8
    },
    {
      "O": 1.8,
      "gy": 0.01,
      "kind": "cubic",
      "eps": 0.01,
      "h": 0.02,
      "max": 2.334841199832292,
      "acoustic": 0.00015963334792277835,
      "pump": 0.999840213071335,
      "residual": 1.1300526310362164e-7,
      "err": 4.0575479916402055e-8
    },
    {
      "O": 2.2,
      "gy": 0.01,
      "kind": "cubic",
      "eps": 0.000001,
      "h": 0.02,
      "max": 2.053963759174254,
      "acoustic": 9.732703183631133e-13,
      "pump": 0.9999997131321966,
      "residual": 1.1303910761792942e-7,
      "err": 1.7382772250024052e-7
    },
    {
      "O": 2.2,
      "gy": 0.01,
      "kind": "cubic",
      "eps": 0.01,
      "h": 0.02,
      "max": 2.0538981878390072,
      "acoustic": 0.00009731628418868371,
      "pump": 0.9999023968763818,
      "residual": 1.1302726852963476e-7,
      "err": 1.7381216112694583e-7
    },
    {
      "O": 2,
      "gy": 0.01,
      "kind": "linear",
      "eps": 0.000001,
      "h": 0.02,
      "max": 1,
      "acoustic": 3.086419761724006e-13,
      "pump": 0.9999997980462749,
      "residual": 1.1308410742435636e-7,
      "err": 8.886930916811528e-8
    },
    {
      "O": 2,
      "gy": 0.01,
      "kind": "linear",
      "eps": 0.01,
      "h": 0.02,
      "max": 1,
      "acoustic": 0.00003086324504795884,
      "pump": 0.9999689348078549,
      "residual": 1.1308061728188256e-7,
      "err": 8.886648002486966e-8
    },
    {
      "O": 2,
      "gy": 0.01,
      "kind": "quadratic",
      "eps": 0.000001,
      "h": 0.02,
      "max": 1.0783082005639903,
      "acoustic": 3.40630761084315e-13,
      "pump": 0.9999997980462539,
      "residual": 1.1308410742435492e-7,
      "err": 8.886929820294202e-8
    },
    {
      "O": 2,
      "gy": 0.01,
      "kind": "quadratic",
      "eps": 0.01,
      "h": 0.02,
      "max": 1.0783079456666027,
      "acoustic": 0.000034061723355578464,
      "pump": 0.9999657363296306,
      "residual": 1.130801884196862e-7,
      "err": 8.886682533374613e-8
    },
    {
      "O": 2,
      "gy": 0.01,
      "kind": "cubic",
      "eps": 0.000001,
      "h": 0.01,
      "max": 33.39555908080029,
      "acoustic": 7.007397962729305e-11,
      "pump": 0.9999998857349743,
      "residual": 1.1308416707763061e-7,
      "err": 1.1107874565278892e-9
    },
    {
      "O": 2,
      "gy": 0.01,
      "kind": "cubic",
      "eps": 0.01,
      "h": 0.01,
      "max": 32.95038414275991,
      "acoustic": 0.006860566060484746,
      "pump": 0.9931393241673367,
      "residual": 1.0866610803811688e-7,
      "err": 1.1060730496928451e-9
    }
  ],
  "maxLedger": 3.0216434169587015e-7,
  "maxWronskian": 2.8891394832086803e-9
}
~~~
