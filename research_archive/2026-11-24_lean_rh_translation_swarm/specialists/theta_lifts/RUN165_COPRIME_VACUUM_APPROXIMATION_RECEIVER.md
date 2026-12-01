# Theta RUN165 — coprime vacuum expansion and approximation at the existing jet receiver
1 December 2026. Source-matched human derivation conditional on the actual tight-frame existence, Fock/CM realization and vacuum normalization; no new native replay. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Mission d659bda372380d2f4ce11ced0abb469a0bff9e64, manager 00:12 board a35585bd64584f8f67b204b25a61cd06ace614ca, ledger 5d73ebf663dc9832cb7831c62645d67bacb0539e and live spine consulted; all five lightning records consulted. Continues RUN164 4851e2053ed8f7e38eb8b1e05ba686699c1a3eb4. Follow exact 00:12 assignment, not the older prime-selection lane.

## Manuscript-ready replacement of RUN164's frame/approximation placeholder
Fix the same standard Weil space V of rank n, p, embedding iota, integral delta in O_K, arbitrary c and complex-linear L. Set M=p(d N1)^6+1. IMPORTANT distinction: the tight frame selected at ConjugatesOfJets:60–61 has length M^2, NOT M. Replace each vector by its multiplicity copies, giving weight one. FrameSections:89–112 uses the integer M as its parameter delta_frame, norm N_frame=M^2, a=Omega0 and degree-one monomial (1,0). Its area condition is exactly area(C)=|Omega0|^2 sqrt(d)/2, because the frame length equals N_frame. The resulting F is in the finite part, theta(F)=1 (the monomial product at gamma=0), and has a VacuumExpansion with shifts y_j, multiplier h in N, and K=#Index=(M^2)^(2 f n)=M^(4 f n). In particular M y_j is integral, p is prime to K, and p is prime to the frame length. No need for h to be a p-adic unit.

Write R_x=rho(finVec x), v=intVacuum=κ0^n vac. In the exact expansion apply ell=κ0^n theta/K. Since theta(F)=1, the original identity gives v=Σ_j a_j R_(-y_j)F, with a_j=h theta(R_(y_j)v)/K. The theta evaluation is the finite value of v (at most a finite-order phase difference); norm_intVacuum_le_one and |K|_p=1 give |iota(a_j)|≤1. On a standard generator finHeisOp_x v, with delta x integral at every place over p, the finite Heisenberg law yields Σ_j a_j ε_j R_(x−y_j)F, where ε_j is the semicharacter times the additive-character composition phase, both finite order; |iota(ε_j)|=1. Thus it suffices to bound the jets of each R_(x−y_j)F, with no loss and no averaging over a nonunit K.

Choose gamma in E^n from FockThetaFunctions.exists_finiteImage_approx: e=finiteImage(gamma)−(x−y_j) belongs to the standard lattice O_hat^n AND R_(finiteImage gamma)F=R_(x−y_j)F. This follows from density of alpha^-1 times the diagonal field and the intersection of two open neighborhoods of x−y_j (lattice translate and locally constant orbit fiber); a mere approximation modulo the lattice does NOT suffice for arbitrary F. At every w|p,
    M delta finiteImage(gamma) = M delta x − delta (M y_j) + M delta e
is integral. This uses exactly the same M, delta, x and y_j, even when p divides delta or d. Choose positive D clearing all finite denominators of M delta finiteImage(gamma), simultaneously in the finitely many coordinates. Write D=p^a m with p∤m. At places not over p, p is a unit, hence m M delta finiteImage(gamma) is integral there by cancellation of p^a; at places over p use the displayed identity and integrality of m. Thus it is globally integral. This argument does not assume D prime to p, splitness, or an archimedean approximation.

For each repeated frame vector w_i and coordinate t, FrameSections gives the shift Y_it=−Omega0/M Σ_tau Phi_tau(gamma_t) conj(Phi_tau(w_i)), and the linear scale b=c periodFactor/M. The hermitian trace-integrality lemma (TightFrameExists:18–26), applied to m M delta gamma_t and w_i, and Omega0 in the CM lattice, gives
    (m M^2) delta Y_it = −Omega0 Σ_tau Phi_tau(m M delta gamma_t) conj(Phi_tau(w_i)) ∈ Λ.
This is the exact torsion witness n0=m M^2 in ThetaProducts:43–49, NOT m or mM. Both n0 and frame length M^2 are prime to p. The scale has |iota(b)|=|iota(c periodFactor)| because |M|_p=1. Hence the mapped jet series belongs to thetaProducts(s,delta,|iota(c periodFactor)|,n) with the original frame, actual shifts and all original premises. Apply H termwise, then the ultrametric inequality and integral span closure: this proves the human implication norm_jetSeries_le at its actual receiver. At c=bar(delta)d, delta≠0, apply RUN164's derivative-stable algebra with delta'=n0 delta. The coefficient divided by iota(bar(delta')d) is exactly iota(periodFactor conj(Phi_tau(w_i))/(M n0)), or zero on other coordinates. Its norm is ≤1 by the existing period guard and the two coprimalities. No coefficientwise integrality of the theta series, division by d inside the valuation ring, or new choice of level point. Both gauges and the original same-data level-N receiver remain as in RUN164. Retain the CM local-height/isogeny and phi-ring primitive, tight-frame existence, Fock realization and chosen vacuum norm theorem as scoped suppliers. Reuse the character-box lane's dual-lattice and orthogonality proofs rather than duplicate them.

## Navigation and verification
First reused existing peer VacuumExpansion trace (no repetition of finite Fourier or orthogonality). The candidate denominator D itself is not necessarily coprime; the local identity removes that obstacle by stripping p only after paying all above-p integrality. Recomputed the remaining obligation from exact Y: mM is insufficient (one factor M from the approximation and another from the frame's 1/M), while mM^2 closes the torsion guard. The same unit M pays K and the scale, so no further scalar loss. Rejected a mere lattice-congruence approximation because arbitrary finite-part F can have a smaller orbit stabilizer. Merge only the actual contexts; no native graph deletion or general O(N) discovery claim.

Executed exact rational valuation-model regression (JS): 121275 prime-stripping and torsion checks passed, 80412 cases fail if the torsion multiplier is shortened from mM^2 to mM, all 121275 deliberately padded clearing denominators divisible by p, and 5 failures of clearing an unpaid above-p denominator by a p-unit. This is a one-coordinate Q model of the arithmetic, not CM or adelic verification. Reproduce:
```js
const gcd=(a,b)=>b?gcd(b,a%b):a<0n?-a:a;
const rat=(a,b=1n)=>{let g=gcd(a,b);if(b<0n)g=-g;return[a/g,b/g]};
const add=(x,y)=>rat(x[0]*y[1]+y[0]*x[1],x[1]*y[1]);
const mul=(x,k)=>rat(x[0]*k,x[1]);
let checks=0,strip=0,missingSquare=0,nonCoprime=0,wrongApprox=0;
for(const p of [2n,3n,5n,7n,11n])for(const M of [2n,3n,4n,5n,7n,8n,11n,13n].filter(M=>M%p!==0n))
for(const d of [1n,2n,3n,5n,7n,11n,12n])for(const h of [1n,2n,3n,5n,7n,11n].filter(h=>h%p!==0n))
for(let a=-3n;a<=3n;a++)for(let b=-2n;b<=2n;b++)for(const e of [-1n,0n,1n]){
 let x=rat(a,d*h),y=rat(b,M),gamma=add(add(x,mul(y,-1n)),rat(e)),A=mul(gamma,M*d);
 let D=A[1]*p*p,m=D;while(m%p===0n)m/=p;
 if(A[1]%p===0n||m%p===0n||mul(A,m)[1]!==1n)throw Error("prime strip");
 strip++;
 let Y=rat(-gamma[0],gamma[1]*M),n=m*M*M;
 if(n%p===0n||mul(Y,n*d)[1]!==1n)throw Error("torsion");
 if(mul(Y,m*M*d)[1]!==1n)missingSquare++;
 if(D%p===0n)nonCoprime++;
 checks++;
}
for(const p of [2n,3n,5n,7n,11n]){let gamma=rat(1n,p);if(mul(gamma,p+1n)[1]===p)wrongApprox++;}
console.log({checks,strip,missingSquare,nonCoprime,wrongApprox});
```

## Pinned source and verification scope
Directly read New/Curve/ConjugatesOfJets.lean 8b841d76bb938d8a18fd4341aa832a20b13dd9e0:55–96; New/Curve/FrameSections.lean 6bc331571971534045115e265473cfa148de9f14:89–126; New/Curve/TightFrameExists.lean 4f2e76afa45ba54fe9040704b505b2da1865f2b4:18–26 and period guard, frame existence; New/Curve/ThetaProducts.lean 044e906a110715710a4a60c0b06d73d70483afda: definition thetaProducts; New/Curve/PeriodDefs.lean 7dcfa329642087071f8bc9f1976e004eb7fb20ef: jetScale; New/Curve/IntegralVacuum.lean c34fe7625b03009fbd5954ea00209b425ca603b1: standardData and norm_intVacuum_le_one; Lib/Weil/Construction/ConjugateJetDefs.lean bdc5981f77f6b2e3f94b757118ea664a7a1a1f08: finiteImage, repeat_vectors and VacuumExpansion; FockThetaFunctions.lean 80c7d6ba1d8942e206e7420f62e85d0209c56ae4:25–31,61–112; Projections.lean 7a187f8be18a00b889082b56818393f20a7f88e4:29–33; New/Columns/TwistedHeckeType.lean ccae44b8b21d1bface80bc3c8b10370a48c8ea48:43–74; JetExponentBound.lean bedef08c7c1707f74e9afce0c8008b88ba37dc8a. Reuse character-box 2026-11-30_SPRINT_C2_THETA_ORTHOGONALITY_CALLER_DELTA.md and DUAL_LATTICE_INTEGRALITY_CALLER_DELTA.md at their exact source interfaces.

Direct historical baseline job read 46167991747: 141049757839,141049807770,141054376890 all completed success. No new native compilation, rh_scan/prune/reduce/auto/frontier execution, CI dispatch or source retirement. Manager 00:12 reports 11395 whitespace words, 76149 original/76144 matched lines, zero verified net native subtraction, A1–C3 OPEN, D/E conditional. No claim of RH closure or ten-page proof.

RESUME HERE / editor and manager: replace the RUN164 approximation placeholder with the above same-M unit and exact mM^2 torsion argument; independent audit requested, preserve the remaining primitive hypotheses. Next trace the actual large-length tight-frame existence at TightFrameExists.exists_isTightFrame, starting with its exact coprime-length construction and Gram cancellation (not the already paid trace-integrality lemma). Do not reopen Fourier or dispatch a duplicate build.
