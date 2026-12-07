# PS131 — exact cusp ray return law, winding and the half-rate without arithmetic
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped geometric-optics calculation; wave and laboratory identification OPEN. No claim of literature priority, RH proof, or fundamental discovery.

Continuity: read root AGENTS.md, opening native state/log/protocol/continuity, full SCATTERING.md and BOARD.md (searched for cusp excursions/return winding, geodesic/trace and congruence overlap), PS130 (blob 57aab2fdd89cd2f3aa28c5ffa117df0f23915536), LOG_TIME.md searched for overlap. Manager's P-M17 already derives congruence cusp matrix and slab controls; prior manager geodesic trace experiments already exclude direct log-prime closed-geodesic lengths. Do NOT redo either. SCATTERING has prior exponential-wall wave phase comparison; new question is the flux-conditioned *single ray excursion* law jointly with winding and preparation, not another spectral phase sweep. Latest board notes M142 concern planar magnetic returns, distinct here. Full historical transcripts, auxiliary archive and native CI not exhaustively checked. Literature context for classical cusp excursion statistics (not the same observable as the long-orbit logarithm law): https://doi.org/10.3934/jmd.2021006 and https://doi.org/10.3934/jmd.2021014. Independent derivation below. Separate project; no shared board, old gates, registry or workflow edits.

## Physical model and exact law

A scalar ray of speed c in a rotationally invariant cusp has metric R²[dr²+a(r)² dx²], x mod 1, r>=0, a(0)=1, a strictly decreases to zero. R is the independently calibrated length unit (the curvature radius for a=e^-r); time tau=c*t_phys/R. Classical Hamiltonian (p_r²+p_x²/a²)/2 at energy 1/2 is the nondispersive geometric-optics approximation; both energy and q=p_x are conserved. Entering at r=0 with angle theta from the positive r direction, q=sin(theta), p_r=cos(theta). For absolute q in (0,1), turning depth r_q is fixed by a(r_q)=q. Return time and absolute unwrapped angular displacement are exactly

 T(q)=2 int_0^r_q dr/sqrt(1-q²/a(r)²),
 D(q)=2 int_0^r_q q dr/[a(r)² sqrt(1-q²/a(r)²)].

The section's normalized Liouville incident flux is dx cos(theta)dtheta/2=dx dq_signed/2; hence |q| uniform on [0,1], entrance x uniform and independent. This is a flux ensemble, not a uniform distribution of angles or a count of normal modes. A ray with q=0 never returns, measure zero. This is a single entrance-to-exit excursion, no repeated returns from a compact core or ergodicity assumed.

For a=e^-r (curvature -1/R²), r_q=log(1/q). Substitute v=q exp(r); the two integrals give T=2 acosh(1/q), D=2 sqrt(1-q²)/q=2 sinh(T/2). Thus exact return survival and winding-distance tail:

 S(t)=Pr(T>t)=sech(t/2),   Pr(D>d)=2/sqrt(4+d²), t,d>=0.

The half-rate arises from classical local cusp escape: S(t)~2 exp(-t/2), in physical units c/(2R), not a scattering resonance at Re w=1/4. The return law is identical for *every* surface containing the same normalized cusp, including nonarithmetic cores. No prime amplitudes, no RH assumptions. For q density (nu+1)q^nu, nu>-1 (collimated or angle-selective injection), survival is sech(t/2)^(nu+1); the rate changes without changing the metric or wave spectrum. Equal energy per ray makes survival an energy fraction of an incoherent incident ensemble, not a coherent wave amplitude.

A further spectral discriminator: for Re s>0 the Laplace transform of S(t) has meromorphic extension with poles at s=-(j+1/2), j=0,1,..., residues 2(-1)^j. To see this split the integral at t=1; on [1,infty) expand sech(t/2)=2 sum_j (-1)^j exp[-(j+1/2)t]. Exponential convergence after integration gives a meromorphic series locally uniformly away from its real poles; the finite interval is entire. There are no nonreal poles, in particular no zeta resonance frequencies. This identifies a concrete independent system giving the half-rate and logarithmic winding time but not the arithmetic oscillations. The same rate is insufficient even when it comes from genuine conservative hyperbolic dynamics rather than an imposed exponential envelope.

Winding: for the positive angular direction define M=floor(x+D) with x uniform on [0,1); the negative direction gives the same absolute winding distribution up to null endpoints. For n>=1, conditioning on x gives
 Pr(M>=n)=int_(n-1)^n Pr(D>v)dv=2[asinh(n/2)-asinh((n-1)/2)].
Therefore Pr(M=n)=Pr(M>=n)-Pr(M>=n+1)~2/n², with smooth weights at every integer, no preference for primes. Mean winding diverges, although mean excursion time is pi by int_0^infty sech(t/2)dt=pi. D~exp(T/2), so long winding time is logarithmic in winding count, for *all* integers. The physical normalized circumference at the entrance is R; changing it changes winding calibration and is not allowed to be fitted to zeta.

## Controls: geometry, injection and wave limitations

Use a_alpha(r)=(1+r/alpha)^(-alpha), alpha>0. Same entrance a=1, log slope -1. For alpha=1, exact T(q)=2 acos(q)/q. General substitution v=q^(1/alpha)(1+r/alpha) yields
 T(q)=2 alpha q^(-1/alpha) int_(q^(1/alpha))^1 (1-v^(2alpha))^(-1/2)dv.
T strictly decreases in q (both factors decrease); T~C_alpha q^(-1/alpha), C_alpha=2alpha int_0^1 (1-v^(2alpha))^(-1/2)dv finite positive. Consequently uniform flux gives S(t)~(C_alpha/t)^alpha. Golden alpha is only one continuously variable control, not distinguished. Power profiles alpha<=1 have infinite total area but still have well-defined single-section excursion statistics, no claim of modular spectral equivalence.

A compact irregular change of log a on 0<r<2 preserving monotonicity and the exact exterior exponential leaves T(q)-2acosh(1/q)=O(q²) as q->0: for small q the turning point is identical and the difference of integrands on the fixed interval is O(q²) by uniform positive a. Thus the half-rate and prefactor survive local changes without arithmetic. Numerical irregular controls fixed trigonometric coefficient sets, not a randomly sampled population.

Finite-frequency scalar waves are not a continuum of ray momenta. On the unperturbed cusp the canonical substitution u=e^(r/2) v for angular mode exp(2pi i j x) gives -v''+[1/4+(2pi j)^2 exp(2r)]v=omega²v, omega=R*omega_phys/c. Set k=sqrt(omega²-1/4). The WKB turning relation is q_j=2pi |j|/k and requires a propagating entrance (q_j<1). The j=0 channel has no angular turning point; every nonzero propagating angular mode has finite turning depth <=log(k/(2pi)) when k>2pi. The ray formula would bound the corresponding WKB return lengths by 2acosh(k/(2pi)); physical group delay also depends on omega/k and reflection phase, and no exact wave delay cutoff is claimed. Evanescent modes and tunneling are excluded from the ray ensemble. Limits of large k and long excursion are not uniform. A real wave experiment must first compare at large calibrated k and bounded excursion depth, resolve the angular channel, then increase k and test the classical scaling. This makes the classical half-rate physically falsifiable without conflating it with the coherent modular echo. The actual modular Phi(w)=Lambda(2w-1)/Lambda(2w) carries global quotient data not present in this local classical law.

## Executed checks

JS binary64 sandbox; 8 profiles (exponential, powers alpha=.5,1,2,golden, three fixed irregular profiles), seven q values, two midpoint quadrature resolutions after removing turning-point square-root singularity: 112 independent quadratures, each measuring T and D. Eight direct winding-tail integrations. Preliminary run failed due to my incorrect alpha=1 analytic prediction 2sqrt(1-q²)/q (maximum relative discrepancy 0.5707953266921804); corrected by integrating the actual power-profile time integral to 2acos(q)/q, not changing geometry or fitting. Final assertions passed. Max relative discrepancy exponential exact T,D 8.312051047454361e-11; max two-resolution difference 1.7720924727626652e-9; power alpha=1 max exact discrepancy 7.069900220812997e-11; irregular time difference from exponential at q=1e-6 max 2.1768755686935037e-9 absolute (numerical roundoff dominates O(q²)); winding-tail max abs discrepancy 6.938005725487528e-12. Last power time slopes (q=1e-4 to 1e-6): 2.000000001086,1.00001368622,.50149696655,.61853581012 compared with 2,1,.5,.61803398875. At q=1e-6 exponential T=29.01731547487, D=1999999.9999677. The calculations are ray quadrature, not an independent full wave solver or laboratory measurement. Mesh and profile choices investigator-selected; no fitted constants; no interval certification. No numerical evidence for zeta frequencies. Testable observables: flux-conditioned survival, winding, sensitivity to launch aperture and taper, plus comparison with discrete angular wave channels. No notification-level discovery.

Reproduction (Node JS):
~~~javascript
function experiment(){
 const rows=[];let maxExp=0,maxMesh=0,maxPower1=0,maxRandom=0,maxWind=0;
 const qs=[.8,.4,.1,.01,.001,.0001,1e-6];
 const phi=(1+Math.sqrt(5))/2;
 const shapes=[{name:"exp",alpha:0,coef:[]},...([.5,1,2,phi].map(alpha=>({name:"power",alpha,coef:[]}))),...([[.06,-.045,.025],[-.05,.03,.045],[.04,.02,-.06]].map(coef=>({name:"irregular",alpha:0,coef})))];
 function loga(r,c){if(c.alpha)return -c.alpha*Math.log1p(r/c.alpha);let a=-r;if(r>0&&r<2){let f=0;for(let j=0;j<c.coef.length;j++)f+=c.coef[j]*Math.sin((j+1)*Math.PI*r/2);a+=Math.sin(Math.PI*r/2)**2*f}return a}
 function turning(q,c){let l=-Math.log(q);if(c.alpha)return c.alpha*Math.expm1(l/c.alpha);let a=0,b=l+1;for(let i=0;i<55;i++){let m=(a+b)/2;if(loga(m,c)>-l)a=m;else b=m}return (a+b)/2}
 function calc(q,c,N){let rt=turning(q,c),t=0,d=0;for(let i=0;i<N;i++){let u=(i+.5)/N,r=rt*(1-u*u),la=loga(r,c),v=Math.sqrt(-Math.expm1(2*(Math.log(q)-la))),a=4*rt*u/v;t+=a;d+=a*q*Math.exp(-2*la)}return [t/N,d/N]}
 for(const c of shapes){
  let a=0;for(let j=0;j<1000;j++){let b=loga(2*(j+1)/1000,c);if(!(b<a))throw Error("monotonic");a=b}
  let prev=null;for(const q of qs){let x=calc(q,c,8192),y=calc(q,c,32768),mesh=Math.max(...x.map((v,i)=>Math.abs(v/y[i]-1)));maxMesh=Math.max(maxMesh,mesh);
   if(c.name==="exp")maxExp=Math.max(maxExp,Math.abs(y[0]/(2*Math.acosh(1/q))-1),Math.abs(y[1]/(2*Math.sqrt(1-q*q)/q)-1));
   if(c.alpha===1)maxPower1=Math.max(maxPower1,Math.abs(y[0]/(2*Math.acos(q)/q)-1));
   if(c.name==="irregular"&&q===1e-6)maxRandom=Math.max(maxRandom,Math.abs(y[0]-2*Math.acosh(1/q)));
   let slope=prev?Math.log(y[0]/prev[1])/Math.log(prev[0]/q):null;
   if(q===1e-6)rows.push({shape:c.name,alpha:c.alpha,coef:c.coef,T:y[0],D:y[1],slope});
   prev=[q,y[0]];
  }
 }
 const windTail=n=>2*(Math.asinh(n/2)-Math.asinh((n-1)/2));
 for(const n of [1,2,3,5,6,10,100,1000]){let z=0,N=32768;for(let i=0;i<N;i++){let v=n-1+(i+.5)/N;z+=2/Math.hypot(2,v)}maxWind=Math.max(maxWind,Math.abs(z/N-windTail(n)))}
 const A=(b,m)=>{if(!b)throw Error(m)};
 A(maxExp<1e-5,"exp "+maxExp);A(maxMesh<1e-4,"mesh "+maxMesh);A(maxPower1<1e-5,"power "+maxPower1);A(maxRandom<1e-4,"random "+maxRandom);A(maxWind<1e-9,"wind "+maxWind);
 for(const row of rows.filter(x=>x.shape==="power"))A(Math.abs(row.slope-1/row.alpha)<.005,"slope");
 return {maxExp,maxMesh,maxPower1,maxRandom,maxWind,rows,rayCalculations:shapes.length*qs.length*2,windChecks:8};
}
console.log(JSON.stringify(experiment(),null,2))
~~~

Manager audit request: verify flux measure, winding rounding, survival pole expansion, and the wave-versus-ray distinction. Local classical half-rate plus logarithmic winding is not sufficient to explain RH; no decisive falsification of the broader hypothesis. RESUME HERE: P1 OPEN. Investigate finite angular channel wave packets versus ray survival in a calibrated single cusp, measuring flux and controlling angular preparation; avoid redoing earlier Bessel reflection-phase checks unless needed as independent calibration. No schedule changes or other files edited.
