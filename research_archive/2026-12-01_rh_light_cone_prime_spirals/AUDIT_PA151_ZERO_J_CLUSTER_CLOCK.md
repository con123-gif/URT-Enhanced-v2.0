# PA151 — clustered escape with zero total angular momentum (2026-12-08)

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, scoped theorem. P1/G1 OPEN. Manager handoff. Preflight root AGENTS, continuity protocol, BOARD M151 blob 5e597627cec9835cf4045b40fb47c8002a5b2371, earlier M70/M71 excerpts and PA150 commit e07ebb5dd890ca07525a309b4239d8ebf9c8b3ef (file name verified); main manuscript and prime-geometry tail consulted. Full historical transcripts, auxiliary records, old Cathedral state/CI not exhaustively recovered. Separate project; no old gate/workflow/queue/schedule modifications.

## Audit M151

ACCEPT virial I''=4H+2(2-p)A+2(k-2)B, using Euler identities. For finite pair potentials with positive short-range divergence and finite lower bounds, fixed energy bounds individual pair potential above and total speed; global collision-free trajectories follow. At E>=0 strict convexity plus lower bound on A on bounded I establishes eventual outward growth. dD/dz=I I'' (on I'>0), Jensen for three equal masses gives A>=3 R^-p/p. Gram matrix for equilateral relaxed springs has diagonal 2 and off diagonal 1/2, so nonzero eigenvalues 3c, 1.5c twice. The frequency ratio sqrt(2) applies only to equal masses and infinitesimal vibrations. J/sqrt(D) is the rotational projection, not a bound on every relative angle. No independent replay of M151 author experiments. The following independent counterexample makes the qualification essential.

## Exact clustered counterexample

Three unit masses with identical pair potential U(r)=-r^(-p)/p+r^(-k)/k, 0<p<2<k. Units bond minimum length, common force scale, mass. Use Jacobi coordinates x=q2-q1, Y=q3-(q1+q2)/2, r=|x|, R=|Y|; COM zero. K=|xdot|²/4+|Ydot|²/3, I=r²/2+2R²/3. Initial r=1, tangential xdot of speed s in [.35,.45], R=100, Ydot=(3,-3s/(4R)) in radial/tangential components. Total J=Jb+2Y cross Ydot/3=0, Jb=x cross xdot/2=s/2>0. Initial total energy positive for the three tested exponent pairs (.5,3),(1,4),(1.5,6). Neither prime nor zeta input.

Define F(d)= (|d|^(-p-2)-|d|^(-k-2))d. Relative tidal force delta=F(Y-x/2)-F(Y+x/2). xddot=-2F(x)+delta and Yddot=-3/2[F(Y-x/2)+F(Y+x/2)]. Binary energy Eb=|xdot|²/4+U(r) obeys Eb'=xdot·delta/2, Jb'=x cross delta/2. On bootstrap region .6<r<2, R>=100+2t, |Eb-Eb0|<.02, Jb>Jb0/2, the mean-value bound is |delta|<=r B(t) with B(t)=(p+1)(99+2t)^(-p-2)+(k+1)(99+2t)^(-k-2); integral B over t>=0 equals Bint=(99^(-p-1)+99^(-k-1))/2. Bound follows from radial and tangential eigenvalues of DF and distance >=R-1. R''>=-|Yddot|; integral |Yddot| <= 1.5(99^-p/p+99^-k/k)<1. Thus R'>2. For the stated exponents and speed interval, U(.6),U(2)>Eb0+.02 and v_max=2 sqrt(Eb0+.02-U(1)); |Eb-Eb0|<=v_max Bint<.02; |Jb-Jb0|<=2 Bint<Jb0/2. Strict margins (also checked per numerical case) close bootstrap by continuity for all forward time. Consequently binary never dissociates, and unwrapped relative angle theta satisfies theta'=2Jb/r²>Jb0/4 uniformly, with a finite upper bound. It winds indefinitely despite J=0 and identically zero rotational projection in the manager's formula. Ydot converges by integrable acceleration and |Ydot_infty|>=2. Therefore total scale sqrt(I) is asymptotic to sqrt(2/3)|Ydot_infty| t. In z=log(sqrt(I)/sqrt(I0)), theta grows on order exp(z), not linearly in z. This is an autonomous clustered escape with ordinary internal recurrence, not a finite-frequency log-radius oscillator. It directly falsifies extending the total projection to every internal angle; it does not contradict M151, which explicitly qualified the claim, or PA150, which required all pair distances proportional to total scale. No claim that the binary is exactly periodic: integrable tides guarantee bounded radial motion and continued winding only.

Physical test: prepare an isolated bound pair and departing third body with independently calibrated central attraction/repulsion, match opposite Jacobi angular momenta; track relative bearing, total inertia, total J and binary energy. Expect continued internal winding, zero total projected rotation, bounded internal radius, and increasing angular frequency per unit log total scale. Vary force exponents and initial orientations/speeds. Selected normalized parameters, deliberately prepared separation and angular cancellation; no universal constants inferred.

## Executed independent control

Direct Cartesian pair-force RK4, not manager Jacobi/force or SciPy implementation. Six preparations, two time steps (.02,.01), duration 200. Three exponent pairs, fixed and deterministic seeded random phases/speeds, equal masses; no claim of statistical population. Every step checked escape and aggregate drift/confinement; coarse/fine angle difference < .0002. Finite numerical tolerances, no independent CI/lab. Rows below are fine-step results; 'logSlope' is interval-average angle/log total scale, not an asymptotic fit. 'vr' trapezoid integrated virial residual, 'he' absolute total energy discrepancy, 'je' absolute total J discrepancy, 'eb','jb' maximum binary drifts.

```json
[
  {
    "p": 0.5,
    "k": 3,
    "phase": 0,
    "s": 0.4,
    "dt": 0.01,
    "energy": 0.9733332500316447,
    "he": 2.5756508037488857e-11,
    "je": 1.4059864383852982e-12,
    "eb": 0.000005604994683494624,
    "jb": 0.000015428667881345337,
    "vr": 6.679231632754759e-9,
    "minr": 0.9999910659171619,
    "maxr": 1.0668230418786777,
    "minJ": 0.19998457133211867,
    "ang": 74.95270229416303,
    "R": 681.780724758875,
    "Bint": 0.0005076000612932996,
    "impulse": 0.3015118598828397,
    "logSlope": 39.0480088552246
  },
  {
    "p": 0.5,
    "k": 3,
    "phase": 0.5730895950933919,
    "s": 0.4131050994154066,
    "dt": 0.01,
    "energy": 0.975999243257659,
    "he": 2.8467117552111176e-11,
    "je": 1.936450999551198e-12,
    "eb": 0.000004193085135772989,
    "jb": 0.000011609278291968561,
    "vr": 7.084506641912931e-9,
    "minr": 0.9999935166067988,
    "maxr": 1.0714784903542007,
    "minJ": 0.20654094042941182,
    "ang": 77.05347161404228,
    "R": 681.7807751105743,
    "Bint": 0.0005076000612932996,
    "impulse": 0.3015118598828397,
    "logSlope": 40.142443364243135
  },
  {
    "p": 1,
    "k": 4,
    "phase": 0,
    "s": 0.4,
    "dt": 0.01,
    "energy": 2.2700025049887493,
    "he": 3.61897178891013e-11,
    "je": 2.27018404075352e-12,
    "eb": 6.458791510510764e-7,
    "jb": 0.0000017627720675650327,
    "vr": 7.211412309825684e-9,
    "minr": 0.999999184903825,
    "maxr": 1.0568620716295005,
    "minJ": 0.19999823722793245,
    "ang": 75.6386303707175,
    "R": 698.647798928268,
    "Bint": 0.00005101525510713968,
    "impulse": 0.015151519055341487,
    "logSlope": 38.9099637943421
  },
  {
    "p": 1,
    "k": 4,
    "phase": 2.4637140492249805,
    "s": 0.4411123065277934,
    "dt": 0.01,
    "energy": 2.278648465103488,
    "he": 4.8124615403821736e-11,
    "je": 3.2202018829252665e-12,
    "eb": 3.452986303553729e-7,
    "jb": 7.350103350678427e-7,
    "vr": 8.584850064155168e-9,
    "minr": 0.9999997781983924,
    "maxr": 1.0701506876049902,
    "minJ": 0.22055541825356145,
    "ang": 82.35339944045178,
    "R": 698.6478507630774,
    "Bint": 0.00005101525510713968,
    "impulse": 0.015151519055341487,
    "logSlope": 42.36416718538063
  },
  {
    "p": 1.5,
    "k": 6,
    "phase": 0,
    "s": 0.4,
    "dt": 0.01,
    "energy": 2.538669604164949,
    "he": 8.743405999211973e-11,
    "je": 3.2965852270194773e-12,
    "eb": 7.16170245884662e-8,
    "jb": 1.937116446137921e-7,
    "vr": 8.851717245050698e-9,
    "minr": 0.9999999448736218,
    "maxr": 1.0382987951143676,
    "minJ": 0.1999998062883554,
    "ang": 77.01526803657534,
    "R": 699.894560518303,
    "Bint": 0.0000051272207749757565,
    "impulse": 0.0010151897126485817,
    "logSlope": 39.58182992666498
  },
  {
    "p": 1.5,
    "k": 6,
    "phase": 2.2386972037301693,
    "s": 0.35375874289311465,
    "dt": 0.01,
    "energy": 2.5299553166210362,
    "he": 5.920242074353155e-11,
    "je": 1.8457457784393227e-12,
    "eb": 5.0469855850110434e-8,
    "jb": 1.4668536960082967e-7,
    "vr": 7.080807113674155e-9,
    "minr": 0.9999999999999976,
    "maxr": 1.029457743457628,
    "minJ": 0.17687935496512425,
    "ang": 68.71052055448456,
    "R": 699.8945040057876,
    "Bint": 0.0000051272207749757565,
    "impulse": 0.0010151897126485817,
    "logSlope": 35.313623640988226
  }
]
```

Replay executed in JavaScript:
```js

function run(){
 const rows=[];let seed=15108;
 const rand=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296};
 const dot=(a,b)=>a[0]*b[0]+a[1]*b[1], cross=(a,b)=>a[0]*b[1]-a[1]*b[0], norm=a=>Math.hypot(...a);
 function check(c,m){if(!c)throw Error(m)}
 function trial(p,k,phase,s,dt){
  const R0=100,T=200, x=[Math.cos(phase),Math.sin(phase)], v=[-s*x[1],s*x[0]], Y=[R0,0], V=[3,-.75*s/R0];
  // COM zero: q1=-Y/3-x/2, q2=-Y/3+x/2, q3=2Y/3.
  let z=[-Y[0]/3-x[0]/2,-x[1]/2,-Y[0]/3+x[0]/2,x[1]/2,2*Y[0]/3,0,
   -V[0]/3-v[0]/2,-V[1]/3-v[1]/2,-V[0]/3+v[0]/2,-V[1]/3+v[1]/2,2*V[0]/3,2*V[1]/3];
  const pot=r=>-(r**(-p))/p+r**(-k)/k;
  function rhs(z){const a=new Array(6).fill(0);for(let i=0;i<3;i++)for(let j=0;j<i;j++){
   const dx=z[2*i]-z[2*j],dy=z[2*i+1]-z[2*j+1],r=Math.hypot(dx,dy),f=-(r**(-p-2))+r**(-k-2);
   a[2*i]+=f*dx;a[2*i+1]+=f*dy;a[2*j]-=f*dx;a[2*j+1]-=f*dy;
  }return z.slice(6).concat(a)}
  function obs(z){
   const x=[z[2]-z[0],z[3]-z[1]],v=[z[8]-z[6],z[9]-z[7]],Y=[z[4]-(z[0]+z[2])/2,z[5]-(z[1]+z[3])/2];
   let H=0,J=0,I=0,Ip=0,A=0,B=0;
   for(let i=0;i<3;i++){const q=z.slice(2*i,2*i+2),u=z.slice(6+2*i,8+2*i);H+=dot(u,u)/2;J+=cross(q,u);I+=dot(q,q);Ip+=2*dot(q,u);for(let j=0;j<i;j++){let r=Math.hypot(z[2*i]-z[2*j],z[2*i+1]-z[2*j+1]);A+=r**(-p)/p;B+=r**(-k)/k;}}
   return {x,r:norm(x),R:norm(Y),Eb:dot(v,v)/4+pot(norm(x)),Jb:cross(x,v)/2,H:H-A+B,J,I,Ip,Ipp:4*(H-A+B)+2*(2-p)*A+2*(k-2)*B};
  }
  let o=obs(z),ini=o, minr=o.r,maxr=o.r,minJ=o.Jb,ang=0,he=0,je=0,eb=0,jb=0,vr=0,int=0;
  const add=(a,b,h)=>a.map((v,i)=>v+h*b[i]);
  const Bint=.5*(99**(-p-1)+99**(-k-1));
  const impulse=1.5*(99**(-p)/p+99**(-k)/k);
  check(impulse<1 && Bint<.005,"bootstrap bound");
  check(ini.Eb+.02<Math.min(pot(.6),pot(2)),"binary confinement");
  const vmax=2*Math.sqrt(ini.Eb+.02-pot(1));
  check(vmax*Bint<.02 && 2*Bint<ini.Jb/2,"drift margin");
  for(let n=1;n<=Math.round(T/dt);n++){
   const a=rhs(z),b=rhs(add(z,a,dt/2)),c=rhs(add(z,b,dt/2)),d=rhs(add(z,c,dt));
   z=z.map((u,i)=>u+dt*(a[i]+2*b[i]+2*c[i]+d[i])/6);
   const q=obs(z);ang+=Math.atan2(cross(o.x,q.x),dot(o.x,q.x));int+=dt*(o.Ipp+q.Ipp)/2;o=q;
   minr=Math.min(minr,o.r);maxr=Math.max(maxr,o.r);minJ=Math.min(minJ,o.Jb);he=Math.max(he,Math.abs(o.H-ini.H));je=Math.max(je,Math.abs(o.J));eb=Math.max(eb,Math.abs(o.Eb-ini.Eb));jb=Math.max(jb,Math.abs(o.Jb-ini.Jb));vr=Math.max(vr,Math.abs(o.Ip-ini.Ip-int)/Math.max(1,Math.abs(o.Ip)));
   check(o.R>=100+2*n*dt-1e-7,"escape");
  }
  check(he<2e-6&&je<2e-6&&minr>.6&&maxr<2&&minJ>ini.Jb/2&&eb<vmax*Bint+2e-6&&jb<2*Bint+2e-6&&ang>T*ini.Jb/4&&vr<2e-6,"trajectory");
  return {p,k,phase,s,dt,energy:ini.H,he,je,eb,jb,vr,minr,maxr,minJ,ang,R:o.R,Bint,impulse,logSlope:ang/Math.log(Math.sqrt(o.I/ini.I))};
 }
 for(const [p,k] of [[.5,3],[1,4],[1.5,6]])for(const [phase,s] of [[0,.4],[2*Math.PI*rand(),.35+.1*rand()]]){
   const a=trial(p,k,phase,s,.02),b=trial(p,k,phase,s,.01);
   check(Math.abs(a.ang-b.ang)<.0002,"refinement");rows.push(b);
 }
 return rows;
}
console.log(run())
```

Next: manager can distinguish a bounded internal physical clock from genuine autonomous log-scale phase locking in clustered dynamics; look for scale exchange through a nonintegrable tidal tail or changing cluster size, not a further matched-angle sweep. This scoped conventional mechanical result is not an independently generated arithmetic law or decisive broad RH falsification. No notification.
