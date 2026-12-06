# C110 — transverse Maxwell waves in an inertially expanding pair plasma: open continuum rather than arithmetic eigenmodes
2026-12-06 | Exact Certification | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING. Manager handoff: scoped obstruction, no routine user notification; no claim of RH or fundamental discovery.

Preflight: AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD 33ac32df, C109 blob 2c46046f. Relevant prior SC53 (880456bf) already derived positive scalar Milne wave virial exclusion; PS81 (f02b1210) treated a fixed hyperbolic cylinder with an attractive defect and a stability threshold. This is a different, electromagnetic polarization on a neutral inertial pair flow; no claim that Milne coordinates or hyperbolic spectrum are new. Directory name search for Milne/plasma/hyperbolic returned these reports and C109. Latest separate Cathedral CI PASS 47603967023, not this certificate. Full history and other specialist notes not exhaustively recovered. No old files, workflows, queue, gates or schedules edited.

## Physical hypothesis and derivation
Can the independently generated restoring coefficient in C109 produce discrete interacting logarithmic modes when transverse Maxwell propagation is enabled, with no reflective enclosure? Use units c=1, Minkowski coordinates (t,x,y,z), translational invariance in z (energy and number per unit axial length, not finite 3D total). Future cone proper time T=sqrt(t^2-r^2), radial rapidity chi=atanh(r/t), angle theta. Metric -dT^2+T^2(dchi^2+sinh^2(chi)dtheta^2)+dz^2. Both equal-mass opposite-charge cold species have identical inertial velocity U=partial_T and proper density n=N(chi)/T^2 by continuity, with nonnegative compact radial N. Exact unperturbed field zero; flow lines geodesic, no drive or externally imposed wall. Finite number per unit z for compact N; initial hyperbola T=T0>0 (no assertion of regularity at cone vertex).

For z-independent transverse potential A_z=A, the cyclic canonical momentum p_z+q_j A is transported along each fluid trajectory. Choose zero perturbation of this canonical momentum for each species; then delta u_z=-q_j A/m. Density and in-plane momentum are unchanged to first order because the in-plane magnetic force is quadratic in the perturbation. The linear current is J_z=-2q^2 n A/m. This sector has delta rho=0, delta J_x=delta J_y=0, and respects Maxwell constraints. Maxwell gives A_tt-Delta_xy A+2q^2 n/(m epsilon0) A=0 in c=1 units, with speed c restored in the spatial Laplacian in SI. Thus, with tau=log(T/T0), V=2q^2 N/(m epsilon0) dimensionless (N has proper-density times time-squared units), the exact linear equation is
A_tautau+A_tau-Delta_H2 A+V A=0.
Set A=e^(-tau/2) B. Then B_tautau+H B=0, H=-Delta_H2-1/4+V. Local characteristics have dchi/dtau=+/-1 along radial null rays. Log energy E=1/2(||B_tau||²+<B,H B>) is conserved with appropriate full-domain data; not the Minkowski physical perturbation energy. The latter exchanges energy with the background via second-order in-plane force, which is not included in this linear simulation. Full nonlinear energy accounting and finite axial support not tested.

## Exact spectral obstruction
Known spectral lower bound -Delta_H2 >=1/4 (free spectrum [1/4,infinity); e.g. Borthwick, Spectral Theory of Infinite-Area Hyperbolic Surfaces, ch.4; Borthwick and Crompton, Resonance asymptotics for Schrödinger operators on hyperbolic space, https://ems.press/content/serial-article-files/33523). Positive V implies H>=0. Weyl sequences supported far outside the cloud give essential spectrum [0,infinity). At zero an L2 eigenfunction would have zero free shifted form and zero V form; free Laplacian has no threshold eigenfunction, so it must vanish. For radial compact V, angular Fourier m separates and u=sqrt(sinh chi) B_m satisfies u_tautau-u_chichi+[(m²-1/4)csch² chi+V]u=0 with regular origin branch. For positive eigenvalue k² the exterior potential is exponentially integrable; variation of constants in the sine/cosine basis gives asymptotic nonzero sinusoidal coefficients for any nonzero solution (fundamental matrix tends to invertible limit by integrability and unit determinant). Such a solution is not L2. Hence no positive L2 eigenvalues in any m, and by angular decomposition none in this radial sector. Same exterior argument applies to the integrable radial power-law control. No exclusion of scattering resonances or finite-time trapping, nonzero transported canonical momentum, nonlinear collective modes, nonradial clouds or other polarization sectors. In particular resonance poles are not the eigenvalues excluded here. No connection from the continuum edge to RH established.

## Executed numerical certificate
Local JavaScript V8 computation (not CI): 90 tridiagonal Sturm spectrum evaluations (5 profiles x 3 angular sectors x 3 box lengths x 2 mesh spacings), 10 leapfrog wave integrations (5 profiles x 2 meshes). Profiles: vacuum, smooth, shell, fixed-seed randomized nonnegative bumps, generic integrable power-law. m=1,2,3 avoid the critical origin singularity of m=0 in this discretization; analytic argument includes m=0. Artificial reflecting Dirichlet wall chi=L only for numerical spectral tests. Every lowest k decreases when L doubles; count below k=2 grows with L. Over all profiles and m, first k spans 0.275450..0.311690 at L=12, 0.134308..0.143375 at L=24, 0.066296..0.068608 at L=48. Counts below k=2 at those L are 6..7, 14..15, 29..30. Max first-k grid difference 4.11214e-6. Wave integrations L=32, tau=18, initial compact pulse chi=.4..1.6, zero initial velocity. Outer wall beyond physical domain of dependence (discrete scheme not exactly continuum lightcone). Exact leapfrog modified quadratic energy invariant, maximum sampled relative deviation 2.62013e-14. Positive approximate local energy diagnostic chi<=3 at final time relative to initial: vacuum 5.59148e-8, smooth 4.86721e-8, shell .0015027391, random 4.81358e-8, power 5.04961e-8. Max absolute mesh difference in local ratio 3.81876e-5 (tiny ratios not relatively converged). Shell delays escape but not evidence of an L2 mode. All assertions passed. Seed, shape, material coefficients, numerical mesh and observation windows investigator-selected; no prime or zeta inputs. Finite difference and wall trends not rigorous continuum spectral bounds; proof above independent. No lab validation, second-order reciprocal energy simulation or independent CI replay.

Falsifiable physical prediction: in a cold nearly z-invariant neutral inertial expansion with initial transverse canonical momentum zero, rescaled transverse signals can exhibit logarithmic-frequency scattering but no isolated normalizable log-frequency eigenmodes for compact radial density and open exterior. Reflecting enclosure modes drift with its hyperbolic size; a shell can give finite-time delayed release. Must independently measure density, velocity field and boundary reflection, distinguish transient resonance from bound modes. Not a universal exclusion or fundamental discovery; do not send routine update. Next: test the second-order reciprocal response or a genuinely independently generated trapping mechanism, without adding artificial walls to obtain desired frequencies.

Replay: run following standalone JS with Node.js or V8. The first eigenvalue bisection uses floating-point Sturm counts, not interval arithmetic. All output rows retained on replay.
~~~javascript
function run(){
const check=(b,m)=>{if(!b)throw Error(m)};
const bump=(x,a,b)=>x>a&&x<b?Math.sin(Math.PI*(x-a)/(b-a))**2:0;
let seed=1101206; const rand=()=>((seed=(Math.imul(1664525,seed)+1013904223)>>>0)/4294967296);
const weights=Array.from({length:4},()=>.5+2*rand());
const profiles=[
["vacuum",x=>0],
["smooth",x=>4*bump(x,0,2)],
["shell",x=>8*bump(x,.8,1.8)],
["random",x=>weights.reduce((s,w,j)=>s+w*bump(x,.15+j*.4,.8+j*.4),0)],
["power",x=>4/(1+x*x)**2]
];
const pot=(x,m,f)=>(m*m-.25)/Math.sinh(x)**2+f(x);
function spectrum(L,h,m,f){
 const n=Math.round(L/h)-1, a=1/h**2;
 const d=Array.from({length:n},(_,i)=>2*a+pot((i+1)*h,m,f));
 function count(e){let q=d[0]-e,k=q<0?1:0; if(Math.abs(q)<1e-12)q=-1e-12;
 for(let i=1;i<n;i++){q=d[i]-e-a*a/q;if(Math.abs(q)<1e-12)q=-1e-12;if(q<0)k++;}return k;}
 function eig(j){let lo=0,hi=100;for(let k=0;k<55;k++){let mid=(lo+hi)/2;if(count(mid)>=j)hi=mid;else lo=mid;}return (lo+hi)/2;}
 return {k1:Math.sqrt(eig(1)),counts:[1,4,9].map(count)};
}
let rows=[],ref=0;
for(const [name,f] of profiles)for(const m of [1,2,3])for(const L of [12,24,48]){
 let a=spectrum(L,.04,m,f),b=spectrum(L,.02,m,f);
 ref=Math.max(ref,Math.abs(a.k1-b.k1));
 check(b.k1>=Math.PI/L*.999,"positive potential lower bound"); rows.push({name,m,L,...b});
}
for(const [name] of profiles)for(const m of [1,2,3]){
 let r=rows.filter(x=>x.name===name&&x.m===m);
 check(r[2].k1<r[1].k1&&r[1].k1<r[0].k1,"box trend");
 check(r[2].counts[1]>r[1].counts[1],"mode proliferation");
}
check(ref<.001,"spectral grid");
function wave(h,f){
 const L=32,m=1,n=Math.round(L/h),dt=.2*h,steps=Math.round(18/dt);
 const V=Float64Array.from({length:n+1},(_,i)=>i>0&&i<n?pot(i*h,m,f):0);
 let u=Float64Array.from({length:n+1},(_,i)=>bump(i*h,.4,1.6)), p=u.slice(),w=new Float64Array(n+1);
 function Lu(u,i){return (2*u[i]-u[i-1]-u[i+1])/h**2+V[i]*u[i];}
 for(let i=1;i<n;i++)p[i]=u[i]-.5*dt*dt*Lu(u,i);
 function E(a,b){let e=0;for(let i=1;i<n;i++)e+=((a[i]-b[i])/dt)**2+V[i]*a[i]*b[i];for(let i=0;i<n;i++)e+=(a[i+1]-a[i])*(b[i+1]-b[i])/h**2;return e*h/2;}
 function local(a,b){let e=0;for(let i=1;i<=Math.round(3/h);i++)e+=((a[i]-b[i])/dt)**2+V[i]*a[i]**2+((a[i+1]-a[i])/h)**2;return e*h/2;}
 const E0=E(u,p);let err=0;const l0=local(u,p);
 for(let j=0;j<steps;j++){for(let i=1;i<n;i++)w[i]=2*u[i]-p[i]-dt*dt*Lu(u,i);let tmp=p;p=u;u=w;w=tmp;
 if(j%20===0||j===steps-1)err=Math.max(err,Math.abs(E(u,p)/E0-1));}
 check(err<1e-10,"discrete energy");
 return {err,localRatio:local(u,p)/l0};
}
let waves=[];for(const [name,f] of profiles){let a=wave(.04,f),b=wave(.02,f);waves.push({name,...b,refine:Math.abs(a.localRatio-b.localRatio)});check(Math.abs(a.localRatio-b.localRatio)<.02,"wave refinement");}
return {weights,ref,rows,waves};
}
console.log(JSON.stringify(run(),null,2));
~~~
