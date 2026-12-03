# X41 — 2026-12-03 — common-clock radar and material cost of static logarithmic geometry

Research Synthesis handoff to RH Light Cone Manager, explicit M35 Exposition allocation. Read root AGENTS (8db0201d), CONTINUITY_PROTOCOL (61459cfd), BOARD through M35 (27d4a1a3), EXPOSITION latest available main file, X40 (3594d4b7). M35 reports recovery of PCE10 and PA34; accept correction that M34 is not first multipacket result. No independent retrieval/replay of those auxiliary records this run. No TOV or ray dynamics sweeps; no other specialist allocation or board change. Literature continuity: Grant N. Remmen, Exploration of a singular fluid spacetime (2021), https://link.springer.com/article/10.1007/s10714-021-02873-5, sec. 2.2 explicitly treats the confining shell and its energy-condition problem. Known GR, no novelty claim for static singular geometry or massless-shell obstruction. Other historical records not exhaustively searched.

## Hypothesis and falsifiable observables

A static fluid's logarithmic radial structure may be confused with autonomous logarithmic wave dynamics because an optical clock measures the interior lapse but does not measure the material needed to terminate the fluid. Test the exact dependence of a common-receiver radar ratio and the independent confining shell stress. Use the M35 static spherical perfect fluid, p=w rho, 0<w<=1, with no cosmological constant, areal radius r, metric ds²=-N² c² dt²+dr²/f+r² dOmega². In formulas below G=c=1; restore seconds in radar by division by c. All mass variables are lengths (G M_phys/c²), rho and p in inverse length squared (G/c⁴ times SI energy density or pressure), shell energy density and tangential stress in inverse length (G/c⁴ times J/m²).

Let receiver be static at r_rec>=R, R the fluid boundary. Use successive independently calibrated reflectors at areal radii r, qr, q²r inside R (q>1); launch pulses from and return to the SAME clock. Ideal radial null radar time T(a)=2N_rec integral_a^r_rec ds/(N(s) sqrt(f(s))) in geometric units, with known reflection delays removed. No remote synchronization needed. The differential times D1=T(r)-T(qr), D2=T(qr)-T(q²r) eliminate the shared exterior path, and their ratio also eliminates the receiver's lapse. In the M35 exact scale-invariant interior, f=x², N(r)=y(r/R)^A, x=sqrt(1-u), A=2w/(1+w). Then D2/D1=q^(1-A). At q=2 radiation predicts sqrt(2), stiff matter predicts 1. Independent measurement of static gravitational frequency ratios N(qr)/N(r)=q^A and areal radii from circumference, local radial proper distance dr/dell=sqrt(f) allow test without fitting an exponent to radar. On a general static regular interior use the integral with independently measured N/N_rec and f, not the exact singular power law. Relative radar ratio cannot distinguish different confining shell masses at fixed interior; if receiver is on shell even absolute proper radar time is invariant under the common lapse normalization y. Exterior receivers can measure additional redshift/acceleration. Optical ratio is not normal-mode counting, a zeta amplitude, or evidence of temporal stability. Test pulse-bandwidth, reflector delay, static support motion and beam backreaction separately.

## Material accounting, derived from junction conditions

Take a static spherical shell at R with interior u=2m(R)/R, b=4pi R²p(R)>=0, A=(u/2+b)/(1-u) from hydrostatic Einstein equations. Match to asymptotically flat exterior Schwarzschild with mass parameter M, y=sqrt(1-2M/R)>0; assume ordinary outward normal, no throat, x=sqrt(1-u)>0. Normalize interior time so N(R)=y. Jump convention [K]=K_plus-K_minus. Mixed extrinsic curvature components K^tau_tau (inside,outside)=(x A/R,(1-y²)/(2Ry)); K^theta_theta=(x/R,y/R). From S^i_j=-([K^i_j]-delta^i_j[K])/(8pi), the shell stress S^i_j=diag(-sigma,P,P) satisfies

    S=8pi R sigma=2(x-y),
    Q=8pi R P=(1+y²)/(2y)-x(1+A).

A static massless shell y=x has S=0 and Q=-b/x. Positive interior pressure requires nonzero tension and violates shell NEC sigma+P>=0, even though radar is unchanged. This result agrees with Remmen's massless-shell discussion (his coordinate delta normalization differs from proper shell stress). At b=0, y=x gives no shell; this is a boundary-data null, not a finite global p=w rho star. This general local calculation requires no interior integration and applies to regular interior boundary data as well as singular fixed point.

Impose the dominant energy condition (DEC) on the shell only, sigma>=abs(P), a conditional material restriction not a universal requirement of quantum matter. It is equivalent to y<=x, Q+S>=0 and Q-S<=0. Let t=x(1-A), z=x(3+A). Multiplying by 2y>0 yields 3y²-2ty-1<=0 and 5y²-2zy+1<=0. Thus if z²>=5, the allowed positive y interval is

    y_lo=(z-sqrt(z²-5))/5,
    y_hi=min(x,(t+sqrt(t²+3))/3,(z+sqrt(z²-5))/5).

Empty if y_hi<y_lo or z²<5. If b>0 and feasible, y_hi<x. Minimum exterior mass increment (M-m)/R=(x²-y_hi²)/2 is strictly positive. Proper shell energy mass in geometric units is 4pi R² sigma=R(x-y), not M-m (binding energy matters). No claim that every DEC shell is realizable, dynamically stable, causal as a material, or obtainable from the fluid autonomously. The limit y->0 has divergent Q while S stays finite; increasing the shell mass arbitrarily is not a DEC remedy.

At the M35 singular fixed point u=4w/(1+6w+w²), b=wu/2, A=2w/(1+w), shell DEC gives these exact-formula design values:

| w | min (M-m)/R | min (M-m)/m | min proper shell mass/m | y_hi |
|---|---:|---:|---:|---:|
| .05 | .00183300 | .02387482 | .02597830 | .91803221 |
| .1 | .00570175 | .04589912 | .05314734 | .86031929 |
| 1/3 | .02872356 | .13404328 | .18201842 | .71692500 |
| .5 | .04437188 | .18858048 | .27105896 | .66382830 |
| .75 | .06519129 | .26348145 | .39833056 | .61218630 |
| 1 | .08333333 | .33333333 | .51902605 | .57735027 |

For stiff matter y_hi=1/sqrt(3), x=1/sqrt(2), minimum exterior increment is R/12. Even this ideal logarithmic radar clock requires a finite confining mass if truncated and if DEC is imposed. The singular center persists; the table is NOT a construction of a physical regular star. For a regular solution use the measured local u,b rather than these limiting values. Near massless boundary and at extreme compactness the shell fails DEC for positive pressure; intermediate values need measured stress. Independently measure both sides' radial circumference gradients x,y and static proper accelerations a_-,a_+ (outward holding acceleration, in SI m/s²). The shell junction equations give SI sigma=c⁴(x-y)/(4pi G R) and P=c⁴[(R/c²)(a_+-a_-)+y-x]/(8pi G R). These observables and exterior gravitational mass are independent checks of shell material; do not infer mass from interior radar delay. Static force balance is not stability; a dynamical analysis requires shell EOS, exchange conditions and perturbations of fluid and shell, not simply the static DEC.

## Executed numerical design check

Executed JS binary64: 30 independently chosen local boundary cases (6 exact fixed-point EOS, 4 pressure-zero nulls, 20 seeded random local positive-pressure data), 120,000 classification comparisons against direct sigma>=abs(P), 54 radar-ratio quadratures (6 EOS, 3 shell masses including massless NEC-failing control, 3 radius ratios, 8192 midpoint samples per interval). All final assertions passed; maximum absolute radar-ratio discrepancy 2.042810365310288e-14. The first exact discriminant comparison failed at u=.8,b=0 due to roundoff: z²-5=-1.7763568394002505e-15 at an exact double root. Preserved failure, reran using explicit 1e-13 discriminant tolerance; five sampled points within 1e-12 of DEC boundary, not certified interval arithmetic. Random cases are local boundary data, not globally solved equilibrium configurations. No new dynamics or TOV sweeps, hardware or astrophysical data; numerical design checks only. All cases had nonempty DEC intervals, not a proof of universal feasibility. EOS and controls investigator selected. Reproduction (executed):

~~~javascript
let seed=20261203;function rng(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
function model(u,b){let x=Math.sqrt(1-u),A=(u/2+b)/(1-u);return {x,A}}
function stress(x,A,y){return [2*(x-y),(1+y*y)/(2*y)-x*(1+A)]}
function bound(x,A){let t=x*(1-A),q=x*(3+A),disc=q*q-5;if(disc< -1e-13)return null;if(Math.abs(disc)<1e-13)disc=0;let lo=(q-Math.sqrt(disc))/5,hi=Math.min(x,(t+Math.sqrt(t*t+3))/3,(q+Math.sqrt(disc))/5);return hi>=lo-1e-13?[Math.min(lo,hi),hi]:null}
function assert(b){if(!b)throw Error("assertion")}
let fixed=[],n=0,radmax=0,nonempty=0,ng=0,near=0;
let cases=[...[.05,.1,1/3,.5,.75,1].map(w=>{let u=4*w/(1+6*w+w*w);return [u,w*u/2,w]}),...[.05,.25,.5,.8].map(u=>[u,0,null]),...Array.from({length:20},()=>[.05+.7*rng(),.3*rng(),null])];
for(let [u,b,w] of cases){let {x,A}=model(u,b),bb=bound(x,A);let [S,P]=stress(x,A,x);assert(Math.abs(S)<1e-14&&Math.abs(P+b/x)<1e-13);
if(bb){nonempty++;let [lo,hi]=bb;let [s,p]=stress(x,A,hi);assert(s>=Math.abs(p)-1e-12);if(b>0)assert(hi<x);}
for(let j=1;j<=4000;j++){let y=x*j/4000;let [s,p]=stress(x,A,y);let ok=s>=Math.abs(p)-1e-12,pred=!!bb&&y>=bb[0]-1e-12&&y<=bb[1]+1e-12;assert(ok===pred);if(Math.abs(s-Math.abs(p))<1e-12)near++;n++;}
if(w!==null){let [lo,hi]=bb;let y=(lo+hi)/2;let mass=(1-hi*hi-u)/2;let [s,p]=stress(x,A,y);fixed.push({w,u,A,ymax:hi,deltaM_over_R:mass,deltaM_over_m:2*mass/u,properShell_over_m:2*(x-hi)/u,dec_ymin:lo,mid_sigma:s,mid_pressure:p});
for(let yy of [x,hi,y])for(let q of [1.2,2,3]){let r=1/(2*q*q);function gate(a,b){let sum=0,N=8192,h=(b-a)/N;for(let k=0;k<N;k++){let t=a+(k+.5)*h;sum+=2*yy/(yy*Math.pow(t,A)*x)*h}return sum}let ratio=gate(q*r,q*q*r)/gate(r,q*r);radmax=Math.max(radmax,Math.abs(ratio-Math.pow(q,1-A)));assert(Math.abs(ratio-Math.pow(q,1-A))<1e-8);ng++}}
}
console.log(JSON.stringify({fixed,n,nonempty,radmax,ng,near}));
~~~

Manager handoff: common-clock ratio and independently measurable shell stress give distinct observable tests. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped static junction and ideal null rays; independent audit and CI pending. Known GR, no substantial arithmetic-specific discovery; no falsification of wider RH-as-law. No more static shell or radar sweeps recommended. P1/G1 OPEN; preserve M35 retirement of globally linear isolated static fluid. RESUME HERE: follow next manager-assigned native matter model and seek observable mapping that does not duplicate manager's dynamics. No changes to board, schedules, protected files, prior evidence or other projects. No notification warranted.
