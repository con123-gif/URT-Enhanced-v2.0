# PA107 — inertia selects a moving physical length scale even at fixed static response

2026-12-06. Independent audit lane. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for this scoped linear result; P1/G1 OPEN. No notification, no fundamental RH discovery.

Preflight AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD 39308bf53c78c7c9fe1b1f6df97261fccbeada86 (M107), AUDIT e667c91f, previous PA105 commit 67b0bd761a8d009aafcb3651d2dfadbdf6849387. Unrelated Cathedral CI summary 36ff0c29, run 47612191793 PASS at 05:36:23Z; not a replay of this certificate. Recovered current discussion and M107; full historic/auxiliary files not exhaustively retrieved. Prior BOARD P-M43/M68/PCT20/X19 ordinary instability, PA105 fast-mediator bias; new contribution is exact maximizer and finite-ring versus infinite-medium scaling at fixed static law. No claim of literature priority. No edits to manager board or prior files, protected workflows, physical gates or schedules.

## Independent M107 review

Write r=u_x, z=y-y0, y0=-gS²/d, d=O+gS², k=b+g(O/d)², C=2gOS/d. M107 quadratic energy density is (u_t²+M z_t²+k r²+2C r z+d z²+K z_x²)/2 after dropping constant and integrated linear term. Integration by parts gives r_tt=(k r+C z)_xx, M z_tt=K z_xx-dz-Cr. For a nonzero mode q, strain kinetic term is |r_t|²/q², so mass-normalized coordinates r/q and sqrt(M) z give the symmetric matrix in M107. The q=0 strain mode is absent on the fixed-mean ring. Trace positive, determinant q²[k(d+K q²)-C²]/M: accept instability cutoff and strict growth decrease with M at fixed q, including limits. No unstable mode for C²<=kd. The exact staggered derivative has magnitude 2 sin(qa/2)/a, so Fourier normalization is correct; sign/phase absorbed by unitary phase. Manager's original and refined trajectory evidence not independently replayed.

## New exact discriminator

Use C>0 without loss (otherwise replace C by |C|), A=C²/k-d>0, x=q², y=gamma². Growth obeys (y+kx)(My+d+Kx)=C² x. Equivalently a quadratic in x,
kK x²+[k(d+My)+Ky-C²] x + y(d+My)=0.
For positive x,y divide by x to get C²=k(d+My)+Ky+kKx+y(d+My)/x. The last two terms have exact minimum 2 sqrt(kK y(d+My)) at x=sqrt(y(d+My)/(kK)). Therefore the unique maximum growth over continuous q>0 is given by
C = sqrt(k(d+M gamma_*²)) + sqrt(K) gamma_*,
q_*² = sqrt(gamma_*²(d+M gamma_*²)/(kK)).
Necessity is AM-GM; sufficiency is equality at this x, yielding the original characteristic equation and hence a positive unstable root. RHS strictly increasing from sqrt(kd) to infinity, so unique. This is an actual dynamic selection law for this material, not arithmetic. Equivalently q_*²=gamma_*(C-sqrt(K) gamma_*)/(k sqrt(K)). M107's constitutive law enforces C²/(kd) < 4gS²/d <4 (because b>0 and O>0). Hence C<2 sqrt(kd), and gamma_*< (C-sqrt(kd))/sqrt(K)<C/(2sqrt(K)). The derivative of q_*² as a function of gamma_* is strictly positive on this branch, and gamma_* strictly decreases with M. Thus increasing inertia strictly increases the selected spatial wavelength, not merely slowing a fixed pattern. In a more general matrix with C>2 sqrt(kd) this monotonic wavelength claim need not hold; material bound essential.

Limits at fixed positive k,d,K,C: as M->0 gamma_* -> (C-sqrt(kd))/sqrt(K), q_*² -> (C-sqrt(kd))*sqrt(d/k)/K. As M->infinity, M gamma_*² -> A, and M^(1/4) q_* -> sqrt(C sqrt(A)/(k sqrt(K))). Wavelength therefore grows as M^(1/4) while growth time grows as M^(1/2), with independently calibrated coefficients. All powers mean ratios relative to a fixed inertia unit; dimensions follow from dispersion. Static cutoff sqrt(A/K) remains unchanged. For each fixed q in the unstable band M gamma(q)² -> A-Kq². On a fixed finite ring there are finitely many positive unstable mode indices; if any, the smallest q=2pi/L eventually wins because its limiting scaled growth is strictly greater than every other. Thus continuum quarter-power selection cannot be extrapolated to fixed ring indefinitely; need L much greater than 2pi/q_* and mesh much finer than 1/q_*. This is an experimentally distinguishable finite-size effect, not a logarithmic prime hierarchy.

Physical test: prepare same fixed strain and static material at several inertias; measure early-time growth rates versus wave number, and independently measure static cutoff. Use matched energy/geometry preparations for inertia changes, stable material controls, multiple L and mesh sizes. Compare q_peak versus M and finite-ring mode locking; no fitted frequency, zeta amplitudes or golden ratio. A measured quarter-power law by itself is non-arithmetic and not a universal exponent outside this architecture. No prediction of nonlinear saturation, stationary distribution or fundamental physical identification.

## Executed local V8 certificate

Independent direct rate evaluation on a dense grid, exact optimum, and physical strain/mediator RK4 integrations from unit strain and zero mediator/velocities. Perturbation is in linearized dynamics, not a nonlinear finite-amplitude simulation; scaling unit strain by arbitrarily small factor is allowed. Homogeneous baseline, four systematically varying parameter sets (power-law K), six seeded random material sets, stable partners. Stable controls change material/stored energy, not mass-only controls; the latter preserve static response. Fixed ring length 64, sampled M from 1/64 to 1e10. Finite ring check at the last M only. Numerical scan cannot prove global optimality; analytic AM-GM does. No independent CI or lab validation. No time-step convergence check; energy/analytic transfer residuals measured.

Replay (Node JS):
~~~javascript
function certificate(){
 const rows=[],rng=(()=>{let s=107;return()=>((s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296)})();
 let maxScan=0,maxAsym=0,maxDyn=0,maxEnergy=0,integrations=0,scans=0;
 function one(g,O,S,K,b){
  const d=O+g*S*S,k=b+g*(O/d)**2,C=2*g*O*S/d,A=C*C/k-d;
  function rate(x,M){const a=k*x,c=(d+K*x)/M,off=C*Math.sqrt(x/M),det=x*(k*(d+K*x)-C*C)/M;return Math.max(0,-2*det/(a+c+Math.hypot(a-c,2*off)))}
  if(A<=0){for(let j=1;j<=2048;j++)if(rate(j/256,1)!==0)throw Error("stable");return {stable:true}}
  function optimum(M){let l=0,h=(C-Math.sqrt(k*d))/Math.sqrt(K);for(let i=0;i<80;i++){let m=(l+h)/2;if(Math.sqrt(k*(d+M*m*m))+Math.sqrt(K)*m>C)h=m;else l=m}let v=(l+h)/2,y=v*v,x=Math.sqrt(y*(d+M*y)/(k*K));return {x,y}}
  let last=Infinity,rec=[];
  for(const M of [.015625,1,16,256,65536,1e10]){
   let {x,y}=optimum(M),q=Math.sqrt(x);if(!(x<last&&x<A/K))throw Error("monotonic");last=x;
   let best=0;for(let j=1;j<8192;j++)best=Math.max(best,rate(A/K*j/8192,M));scans+=8191;
   let err=Math.max(Math.abs(rate(x,M)/y-1),Math.max(0,best/y-1));maxScan=Math.max(maxScan,err);if(err>1e-9)throw Error("optimum");
   let ring=0,peak=0;for(let n=1;K*(2*Math.PI*n/64)**2<A;n++){let a=rate((2*Math.PI*n/64)**2,M);if(a>peak){peak=a;ring=n}}
   if(M===1e10){let e=Math.max(Math.abs(M*y/A-1),Math.abs(q*M**.25/Math.sqrt(C*Math.sqrt(A)/(k*Math.sqrt(K)))-1));maxAsym=Math.max(maxAsym,e);if(e>.002)throw Error("asymptotic");if(K*(2*Math.PI/64)**2<A&&ring!==1)throw Error("finite ring")}
   if(M===1||M===16){
    let v=[1,0,0,0],t=2/Math.sqrt(y),tr=k*x+(d+K*x)/M,hi=tr+y,dt=t/8192;
    const F=a=>[a[2],a[3],-x*(k*a[0]+C*a[1]),-(C*a[0]+(d+K*x)*a[1])/M];
    const add=(a,f,h)=>a.map((z,i)=>z+h*f[i]),H=a=>(a[2]**2/x+M*a[3]**2+k*a[0]**2+2*C*a[0]*a[1]+(d+K*x)*a[1]**2)/2;
    let H0=H(v);
    for(let i=0;i<8192;i++){let f=F(v),j=F(add(v,f,dt/2)),l=F(add(v,j,dt/2)),m=F(add(v,l,dt));v=v.map((z,n)=>z+dt*(f[n]+2*j[n]+2*l[n]+m[n])/6);maxEnergy=Math.max(maxEnergy,Math.abs(H(v)-H0)/H0)}
    let w=(hi-k*x)/(hi+y),pred=w*Math.cosh(2)+(1-w)*Math.cos(Math.sqrt(hi)*t);let err=Math.abs(v[0]-pred)/Math.max(1,Math.abs(pred));maxDyn=Math.max(maxDyn,err);if(err>1e-6)throw Error("trajectory");integrations++;
   }
   rec.push({M,q,gamma:Math.sqrt(y),ring});
  }
  return {g,O,S,K,b,rec};
 }
 rows.push(one(1,1,1,1,1/16),one(1,1,1,1,.5));
 for(let j=0;j<4;j++){
  const g=1+.2*j,O=1,S=1.1+.15*j,K=(j+1)**.5,d=O+g*S*S,threshold=(2*g*O*S/d)**2/d-g*(O/d)**2;
  if(threshold<=0)throw Error("control construction");rows.push(one(g,O,S,K,threshold/3),one(g,O,S,K,threshold*2))
 }
 for(let j=0;j<6;j++){
  const g=.75+rng(),O=.7+.4*rng(),S=Math.sqrt(O/g)*(1.1+.5*rng()),K=.5+rng(),d=O+g*S*S,threshold=(2*g*O*S/d)**2/d-g*(O/d)**2;
  rows.push(one(g,O,S,K,threshold*(.2+.4*rng())),one(g,O,S,K,threshold*2))
 }
 if(maxEnergy>1e-6)throw Error("energy");
 return {configs:rows.length,unstable:rows.filter(r=>!r.stable).length,scans,integrations,maxScan,maxAsym,maxDyn,maxEnergy,baseline:rows[0]};
}
console.log(JSON.stringify(certificate()));
~~~

Receipt:
~~~json
{"configs":22,"unstable":11,"scans":540606,"integrations":22,"maxScan":2.7755575615628914e-15,"maxAsym":0.00012204106150048855,"maxDyn":1.5940432343342267e-13,"maxEnergy":2.6455693148089247e-13,"baseline":{"g":1,"O":1,"S":1,"K":1,"b":0.0625,"rec":[{"M":0.015625,"q":0.7277159657702363,"gamma":0.20929532104992465,"ring":7},{"M":1,"q":0.7174799570469941,"gamma":0.20145011344634356,"ring":7},{"M":16,"q":0.6303702055943221,"gamma":0.1452847075210475,"ring":6},{"M":256,"q":0.4160706054295496,"gamma":0.05739222664929955,"ring":4},{"M":65536,"q":0.1161066650199842,"gamma":0.004230635042255392,"ring":1},{"M":10000000000,"q":0.005920543532761955,"gamma":0.000010954131156529834,"ring":1}]}}
~~~

Manager handoff: account for drifting q_* and discrete mode locking before treating emergent wavelengths as autonomous hierarchy. For nonlinear coarsening experiments, use the predicted initial q_* and test whether later correlations lose this material dependence, distinguishing finite observation and fixed-ring effects. Do not infer arithmetic spectrum or RH from this result.
