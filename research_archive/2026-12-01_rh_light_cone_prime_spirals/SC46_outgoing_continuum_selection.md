# SC46 — noncompact outgoing wave continuum: exact radiative separatrix obstruction

2026-12-03. Spiral Computation lane, physics first. Prior SC45 00dd89a47edc0de23679835c0ae6fe36e177a4c2 (commit diff read) excluded generic finite-range reciprocal energy selection; SC44 fce3508e8bad71b2f8bcb7d0e28b6ea2d1096e44 concerned prepared zero energy. This cycle replaces the finite receiver by a genuine outgoing continuum, so the reduced system loses energy but the full system conserves it. Preflight AGENTS.md 8db0201da965541e0487d6dd1271e010bdaa0972; continuity 61459cfddab270c187cf628ed60b84749d290a0c; protocol ca67d897ba247a6bac1d0f7bc5ff37bb3bf2e461; state f6d32134f0dcc41d334474fd536e17dabdd21b8a excerpt; board 2ab28b6e8af2b97cd6ab5317e99c57dbf3121628 M43; main computation b5cf0ec045a5b69b1d94193f72665477940b01a7 and log time 0e476ebd87746c21000fd1d377efcd4565ff0b76 tails. Board's earlier broadband branch transfer request is already treated in prior lane notes; current continuation tests the outstanding SC45 radiation obstruction, not manager counterflow. Full historical transcripts, old queue and CI not recovered. No edits to other lane files, gates, schedules or workflows.

## Full conservative physical model
A unit radial mass with conserved angular momentum L moves under effective potential -A/r^2, A>0, coupled by an ideal holonomic linkage to the end of a semi-infinite linear string. The string tension S and linear density mu give c=sqrt(S/mu), impedance Z=S/c. Boundary displacement u(0,t)=f(r(t)); assume initially constant string displacement f(r0), zero velocity away from boundary, no incoming waves; the outgoing solution is u(x,t)=f(r(t-x/c)) for x<=ct and initial constant elsewhere. Initial velocity compatibility at the wavefront can be interpreted weakly (finite energy). String force on radial coordinate is S u_x(0,t) f'(r)=-Z f'(r)^2 dr/dt. Thus p=dr/dt, dp/dt=-2A/r^3-D(r)p, D=Z f'^2>=0 (unit mass). e=p²/2-A/r², de/dt=-D p². Direct integration of the string kinetic and elastic energy gives E_string(t)=integral_0^t Z [d f(r(s))/ds]^2 ds, so e+E_string is exactly conserved; angular velocity L/r². With dimensional mass m, A in the physical potential has units energy times length squared, force is m dp/dt, and D/m is the damping rate. Below all variables are nondimensionalized using initial radius, mass and a time unit. No thermal bath, prescribed time drive, zeta data or arithmetic frequencies. Radiation impedance background: https://math.mit.edu/classes/18.376/Notes/LectureTopics18376.pdf (section 2.1; standard outgoing-string reduction, not a source for the new argument).

## Exact selection obstruction
On outward motion p>0,
dp/dr=-2A/(r³ p)-D(r).
For two positive solutions with p2>p1 at r0, d(p2-p1)/dr=2A(p2-p1)/(r³ p1 p2)>0. Therefore two distinct outward initial speeds cannot both escape with p∞=0, irrespective of nonnegative continuous D. This is a dynamical order argument, not Liouville-volume reasoning; it survives irreversible subsystem energy loss and an infinite receiver. If integral_{r0}^infinity D diverges, p(r)<=p0-integral D rules out outward escape. If integral D finite, sufficiently high initial speed escapes with strictly positive limiting speed: bootstrap p>=p0/2 using total friction impulse plus 2A/(p0 r0²) as upper bound on speed loss. Small p returns, since e decreases and e0<0 implies finite radial upper bound. A finite-radius turning point is transverse in physical time (dp/dt=-2A/r³<0 at p=0), so return is open. Positive-terminal-speed escape is open by continuous dependence to sufficiently large R followed by the same bootstrap using the arbitrarily small tail impulse and attraction. Any outward trajectory with bounded radius must turn (otherwise p decreases to zero at finite r and negative acceleration is bounded away from zero). Monotone ordering then gives one threshold initial speed between return and positive-terminal-speed escape, necessarily escaping with p∞=0. No probability atom at exact critical energy from any absolutely continuous distribution of initial speeds with fixed A,D and an initially quiescent string. No statement for incoming radiation, velocity-dependent nonlinear impedance, arbitrary extra variables or active systems.

## Power-law linkage, asymptotics and discriminating observable
Set r0=1, D=gamma r^(-2b), gamma>0, i.e. f'=sqrt(gamma/Z) r^(-b); the b=1 linkage is logarithmic in radius, not time. For b<=1/2 no escape. For b>1/2 unique marginal escape p∞=0. Integrating the radial equation and energy equation backward from infinity gives p(r)=gamma/(2b-1) r^(1-2b)+integral_r^infty 2A/(s³p(s)) ds and e(r)=integral_r^infty D(s)p(s) ds>=0. Hence p>=sqrt(2A)/r and p>=gamma/(2b-1)r^(1-2b). If 1/2<b<1, the latter lower bound bounds the attraction correction by O(r^(2b-3)); the damping term dominates, and total remaining angular advance is finite since integral L/(r²p) dr converges. For b>1, the first lower bound makes the attraction integral at most sqrt(2A)/r, so p=sqrt(2A)/r+O(r^(1-2b)); theta=(L/sqrt(2A))log r+O(1), and r²~2sqrt(2A)t. At b=1 the exact unique marginal solution is p=q*/r, q*=(gamma+sqrt(gamma²+8A))/2; q=rp obeys dq/dlog r=q-gamma-2A/q, so the positive fixed point is repelling, derivative 1+2A/q*². theta=(L/q*)log r+constant=(L/(2q*))log t+O(1). e decreases to zero from above on this branch (e=(q*²/2-A)/r²); radiative loss does not make it an attractor. With gamma=0, q*=sqrt(2A) for all b. Direct physical test: attach outgoing waveguide via calibrated linkage derivative and independently measure angular momentum, radius, wave energy flux and escape speed. Change initial radial speed on either side of threshold and vary b. Predict loss of logarithmic winding for b<1 and slope L/(2q*) at b=1 without fitting phase. No physical experiment or arithmetic identification claimed.

## Executed certificate
Numerical backward shooting for the marginal trajectory in x=log r, q=rp. This is deliberate conditioning on the threshold, NOT evidence of autonomous selection. Compare steps .004/.002 and terminal x=16/20. Independently integrate physical-time equations for t=1 with two steps, including emitted-energy ledger. Check perturbations about exact b=1 separatrix. Golden-exponent, non-golden, generic power, random parameters and uncoupled controls; no phase scrambling because string is initially quiescent and no incoming phase exists. All coefficients are selected experimental controls, no fitted constants. Numerical differences quantify discretization/terminal truncation, not statistical uncertainty. No independent laboratory or CI validation. Receipt:
```json
{
  "models": [
    {
      "name": "uncoupled",
      "b": 1,
      "g": 0,
      "p0": 1.4142135623730951,
      "ref": 0,
      "tail": 0,
      "phaseSlope8to12": 0.7071067811864271,
      "q12": 1.4142135623730951,
      "q12Asymptote": 1.4142135623730951,
      "qRatio": 1,
      "energyBalance": 2.220446049250313e-16,
      "physicalEnergyError": 6.658007478677064e-13
    },
    {
      "name": "golden-exponent",
      "b": 0.6180339887498948,
      "g": 0.4,
      "p0": 2.261279862159013,
      "ref": 9.739320461221723e-12,
      "tail": 2.6689761511988763e-13,
      "phaseSlope8to12": 0.0004080778233854096,
      "q12": 16228.577618129173,
      "q12Asymptote": 16228.577548258248,
      "qRatio": 1.0000000043054251,
      "energyBalance": 1.2845280394913061e-12,
      "physicalEnergyError": 2.6643132144954507e-12
    },
    {
      "name": "non-golden",
      "b": 0.7,
      "g": 0.4,
      "p0": 1.8380568080869608,
      "ref": 2.9118929489868606e-12,
      "tail": 4.080735749312225e-12,
      "phaseSlope8to12": 0.003117887161078974,
      "q12": 1339.4316976238974,
      "q12Asymptote": 1339.4307643944194,
      "qRatio": 1.0000006967358843,
      "energyBalance": 3.5627056860221273e-13,
      "physicalEnergyError": 1.4548362514688051e-12
    },
    {
      "name": "power-.85",
      "b": 0.85,
      "g": 0.4,
      "p0": 1.6800742176471202,
      "ref": 2.902122986370159e-13,
      "tail": 1.5788681473338784e-10,
      "phaseSlope8to12": 0.09085018215470492,
      "q12": 20.98666221368929,
      "q12Asymptote": 20.913276824958867,
      "qRatio": 1.0035090334883743,
      "energyBalance": 1.3156142841808105e-14,
      "physicalEnergyError": 1.1282641487753153e-12
    },
    {
      "name": "marginal",
      "b": 1,
      "g": 0.4,
      "p0": 1.62828568570857,
      "ref": 0,
      "tail": 0,
      "phaseSlope8to12": 0.614142842854104,
      "q12": 1.62828568570857,
      "q12Asymptote": 1.62828568570857,
      "qRatio": 1,
      "energyBalance": 2.9753977059954195e-14,
      "physicalEnergyError": 1.0298428776422952e-12
    },
    {
      "name": "steeper",
      "b": 1.2,
      "g": 0.4,
      "p0": 1.5876806284750602,
      "ref": 2.2182256032010628e-13,
      "tail": 0,
      "phaseSlope8to12": 0.7054155237525466,
      "q12": 1.4155856618732812,
      "q12Asymptote": 1.4142135623730951,
      "qRatio": 1.0009702208610443,
      "energyBalance": 2.6145752229922437e-14,
      "physicalEnergyError": 9.54236689665322e-13
    },
    {
      "name": "golden-steep",
      "b": 1.618033988749895,
      "g": 0.4,
      "p0": 1.5401469173246518,
      "ref": 1.3775647289548942e-12,
      "tail": 0,
      "phaseSlope8to12": 0.7071061512972734,
      "q12": 1.4142136070653564,
      "q12Asymptote": 1.4142135623730951,
      "qRatio": 1.000000031602201,
      "energyBalance": 3.6193270602780103e-14,
      "physicalEnergyError": 8.721079414186761e-13
    },
    {
      "name": "random0",
      "b": 1.4887690194905736,
      "g": 0.21358573556644841,
      "p0": 1.4868475099677851,
      "ref": 5.313527395855999e-13,
      "tail": 0,
      "phaseSlope8to12": 0.7071031722240246,
      "q12": 1.4142141394616425,
      "q12Asymptote": 1.4142135623730951,
      "qRatio": 1.0000004080632252,
      "energyBalance": 8.534839501805891e-15,
      "physicalEnergyError": 7.902706267159942e-13
    },
    {
      "name": "random1",
      "b": 0.9059755136747845,
      "g": 0.5134368320344948,
      "p0": 1.7340106278190712,
      "ref": 1.1879386363489175e-13,
      "tail": 3.001634496513361e-10,
      "phaseSlope8to12": 0.22329473576659478,
      "q12": 6.308771339343785,
      "q12Asymptote": 6.039218715679445,
      "qRatio": 1.0446336912694534,
      "energyBalance": 1.2212453270876722e-14,
      "physicalEnergyError": 1.2296830220748234e-12
    },
    {
      "name": "random2",
      "b": 1.1694027682789603,
      "g": 0.20842017399845644,
      "p0": 1.5053940400960368,
      "ref": 9.192646643896296e-14,
      "tail": 0,
      "phaseSlope8to12": 0.7054867431238054,
      "q12": 1.4157426217685487,
      "q12Asymptote": 1.4142135623730951,
      "qRatio": 1.0010812082673621,
      "energyBalance": 1.5987211554602254e-14,
      "physicalEnergyError": 8.177902799388903e-13
    },
    {
      "name": "random3",
      "b": 1.4345113823679276,
      "g": 0.21723486207192763,
      "p0": 1.4909936877080134,
      "ref": 4.503064587879635e-13,
      "tail": 0,
      "phaseSlope8to12": 0.7070966856902701,
      "q12": 1.4142158024050615,
      "q12Asymptote": 1.4142135623730951,
      "qRatio": 1.0000015839417935,
      "energyBalance": 3.7192471324942744e-15,
      "physicalEnergyError": 7.953637748414621e-13
    }
  ],
  "maxRef": 3.001634496513361e-10,
  "maxBalance": 2.0584201010365177e-11,
  "maxPhysical": 4.249622875818204e-11,
  "maxPhysicalRef": 2.3092194822993406e-11,
  "belowAbove": [
    {
      "g": 0,
      "delta": -0.05,
      "q": 0.0882633948039105,
      "x": 1.1619999999999828
    },
    {
      "g": 0,
      "delta": 0,
      "q": 1.4142135623730951,
      "x": 1.9999999999998905
    },
    {
      "g": 0,
      "delta": 0.05,
      "q": 3.632164748024454,
      "x": 1.9999999999998905
    },
    {
      "g": 0.2,
      "delta": -0.05,
      "q": 0.08969515434003489,
      "x": 1.2579999999999723
    },
    {
      "g": 0.2,
      "delta": 0,
      "q": 1.5177446878757825,
      "x": 1.9999999999998905
    },
    {
      "g": 0.2,
      "delta": 0.05,
      "q": 3.5537708440246107,
      "x": 1.9999999999998905
    },
    {
      "g": 0.4,
      "delta": -0.05,
      "q": 0.09283784213381832,
      "x": 1.3549999999999616
    },
    {
      "g": 0.4,
      "delta": 0,
      "q": 1.62828568570857,
      "x": 1.9999999999998905
    },
    {
      "g": 0.4,
      "delta": 0.05,
      "q": 3.5212633755084375,
      "x": 1.9999999999998905
    },
    {
      "g": 0.8,
      "delta": -0.05,
      "q": 0.09992915024640124,
      "x": 1.5469999999999404
    },
    {
      "g": 0.8,
      "delta": 0,
      "q": 1.8696938456699068,
      "x": 1.9999999999998905
    },
    {
      "g": 0.8,
      "delta": 0.05,
      "q": 3.5703484685155695,
      "x": 1.9999999999998905
    }
  ]
}
```
Reproduction (actual executed source):
```javascript
function experiment(){
const A=1,L=1,phi=(1+Math.sqrt(5))/2,base=Math.sqrt(2*A);let seed=461203;const rnd=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)+.5)/4294967296;
const models=[["uncoupled",1,0],["golden-exponent",1/phi,.4],["non-golden",.7,.4],["power-.85",.85,.4],["marginal",1,.4],["steeper",1.2,.4],["golden-steep",phi,.4],...Array.from({length:4},(_,i)=>["random"+i,.61+.9*rnd(),.15+.5*rnd()])];
const rk=(y,x,h,fn)=>{let a=fn(x,y),b=fn(x+h/2,y.map((v,i)=>v+h*a[i]/2)),c=fn(x+h/2,y.map((v,i)=>v+h*b[i]/2)),d=fn(x+h,y.map((v,i)=>v+h*c[i]));return y.map((v,i)=>v+h*(a[i]+2*b[i]+2*c[i]+d[i])/6)};
function backward(b,g,X,h){
let root=(g+Math.sqrt(g*g+8*A))/2,terminal=g===0?base:b<1?g/(2*b-1)*Math.exp((2-2*b)*X):b===1?root:base;
let y=[terminal,0,0],eEnd=(terminal*terminal/2-A)*Math.exp(-2*X);
let fn=(x,y)=>[y[0]-2*A/y[0]-g*Math.exp((2-2*b)*x),-g*y[0]*Math.exp(-2*b*x),L/y[0]];
let n=Math.round(X/h),q8=null,q12=null,phase8=null,phase12=null;for(let j=0;j<n;j++){let x=X-j*h;y=rk(y,x,-h,fn);let z=x-h;if(Math.abs(z-8)<h/3){q8=y[0];phase8=y[2]}if(Math.abs(z-12)<h/3){q12=y[0];phase12=y[2]}}
return {p0:y[0],balance:Math.abs(y[0]**2/2-A-eEnd-y[1]),phase:-y[2],q8,q12,meanSlope:(phase12-phase8)/4};
}
function physical(b,g,p0,h){
let y=[1,p0,0,0],E0=p0*p0/2-A,err=0;
let fn=(t,y)=>[y[1],-2*A/y[0]**3-g*y[1]*y[0]**(-2*b),L/y[0]**2,g*y[1]**2*y[0]**(-2*b)];
for(let j=0;j<Math.round(1/h);j++){y=rk(y,j*h,h,fn);err=Math.max(err,Math.abs(y[1]**2/2-A/y[0]**2+y[3]-E0))}
return {y,err};
}
let rows=[],maxRef=0,maxBalance=0,maxPhysical=0,maxPhysicalRef=0;
for(let [name,b,g] of models){let a=backward(b,g,16,.004),c=backward(b,g,16,.002),d=backward(b,g,20,.002);
let ph=physical(b,g,d.p0,.002),pf=physical(b,g,d.p0,.001);
let ref=Math.abs(c.p0-a.p0),tail=Math.abs(c.p0-d.p0);
maxRef=Math.max(maxRef,ref,tail);maxBalance=Math.max(maxBalance,a.balance,c.balance,d.balance);maxPhysical=Math.max(maxPhysical,ph.err,pf.err);maxPhysicalRef=Math.max(maxPhysicalRef,...pf.y.map((v,i)=>Math.abs(v-ph.y[i])));
let qPred=g===0?base:b<1?g/(2*b-1)*Math.exp((2-2*b)*12):b===1?(g+Math.sqrt(g*g+8*A))/2:base;
rows.push({name,b,g,p0:d.p0,ref,tail,phaseSlope8to12:d.meanSlope,q12:d.q12,q12Asymptote:qPred,qRatio:d.q12/qPred,energyBalance:d.balance,physicalEnergyError:pf.err})}
let belowAbove=[];for(let g of [.0,.2,.4,.8]){let root=(g+Math.sqrt(g*g+8*A))/2;for(let delta of [-.05,0,.05]){let q=root*(1+delta),x=0;for(let i=0;i<2000&&q>.1;i++){q=rk([q],x,.001,(x,y)=>[y[0]-2*A/y[0]-g])[0];x+=.001;}belowAbove.push({g,delta,q,x})}}
let receipt={models:rows,maxRef,maxBalance,maxPhysical,maxPhysicalRef,belowAbove};
if(!(maxRef<1e-7&&maxBalance<1e-7&&maxPhysical<1e-8&&maxPhysicalRef<1e-8&&rows.every(r=>r.p0>=base-1e-10)&&belowAbove.every(r=>r.delta===0?Math.abs(r.q-(r.g+Math.sqrt(r.g*r.g+8*A))/2)<1e-8:r.delta<0?r.q<(r.g+Math.sqrt(r.g*r.g+8*A))/2:r.q>(r.g+Math.sqrt(r.g*r.g+8*A))/2)))throw Error(JSON.stringify(receipt));
return receipt}
console.log(JSON.stringify(experiment(),null,2));
```

## RESUME HERE / manager handoff
Scoped analytic no-selection theorem and phase transition for ideal outgoing string: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; independent audit requested. Extends SC45 to noncompact coupling and genuinely infinite continuum, but not arbitrary radiative systems. No new fundamental physical law, no broad falsification of RH-as-physics. Next consider nonlocal memory and incoming/scattered waves or dynamical internal variables that can violate scalar outward ordering, and require independent physical observables. Avoid simply preparing a critical state or fitting a logarithmic spectrum. P1 OPEN. No user notification warranted.
