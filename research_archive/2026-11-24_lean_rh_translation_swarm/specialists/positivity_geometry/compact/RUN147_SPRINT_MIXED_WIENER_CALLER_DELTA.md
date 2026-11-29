# RUN147 — one compact overlap bound at the mixed-model Wiener caller
29 November 2026, positivity lane. Source-matched human derivation; independent review pending, no new Lean compilation or source retirement. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207. Manager board 23:12 GMT; mission blob d659bda372380d2f4ce11ced0abb469a0bff9e64; latest spine cb0ac00cf5e862c0e3a61821d2b2bed5c31fdab1, ledger 4945b9182833599bd3a13e3690ca48954be2ae3e. Continue RUN146, not an alternate counting or Siegel–Weil route.

## Manuscript-ready insertion at C_N (ZeroTerm 583–591)
Fix the original splitting D of V over V0, W the additive adelic coordinates of V, W1=A_E^p, with their native Haar measures. Put T=D.zeroTerm, kappa(x)=D.lAdelic*x, t(z)=D.lCoord*z, rho the original Heisenberg representation. Then D.mixedTerm(x)=T rho(kappa(x)), t(kappa(x))=x. Choose g adapted to the identity GL_p parameter; use u=omega(g)vac_V, not an arbitrary vector. Its value u(0) is nonzero by the exact identity conjugate(Delta(g))*u(0)=1 (WeilOperators 81–82). The mixed-model vacuum identity (ZeroTerm 491 onward) gives
    T rho(kappa(x))u = c |vacuumFn(x)|^2 vac_V0.
Here c may be zero; do not need later nonzero-c theorem (which itself uses theta expansion). The norm is the native L1 coefficient-model norm, not an assumed Hilbert norm. The mixed law at x=0 and unit-modulus Heisenberg phase, with isometric rho0, yields the exact uniform equality
    ||T rho(z+kappa(x))u|| = G(t(z)+x),
    G(y)=|c| |vacuumFn(y)|^2 ||vac_V0||.
The norm integral of G is finite by the original squared-vacuum integrability. All data fixed before the additive map phi or the input f.

For clarity, the Wiener proof (OrthogonalSum 37–59) is just smoothing plus compact overlap. Choose a compact neighbourhood K of 0 in W1 such that a=integral_K |u(-kappa(k))| dk>0, by continuity and u(0) != 0; a finite because compact. Let B=K-K. For any additive homomorphism phi:I -> W1 (not necessarily injective or continuous), define m=#phi^{-1}(B) as extended cardinal. For each i, use the reproducing identity integral f(z) rho(z) w dz=w(0)f with w=rho(kappa(k))u (Model 213–215). Since |w(0)|=|u(-kappa(k))| and all multiplication phases have absolute value one, apply T rho(kappa(phi(i))) and triangle inequality to obtain
    |u(-kappa(k))| ||D.mixedTerm(phi(i)) f||
       <= integral_W |f(z)| G(t(z)+phi(i)+k) dz.
Integrate k in K. For each y in W1, whenever y lies in phi(i0)+K, the map i -> i-i0 injects the indices satisfying y in phi(i)+K into phi^{-1}(K-K). Thus the sum of these translated indicators is <=m, INCLUDING multiplicities of noninjective phi. No topology on I, or choice of a measurable i0(y), is required. It suffices to prove this for every finite subset of indices; Tonelli for the resulting nonnegative finite sums and translation invariance then give
    a sum_{i in J} ||D.mixedTerm(phi(i)) f||
       <= integral_W |f(z)| integral_W1 G(t(z)+y) sum_{i in J} 1_(phi(i)+K)(y) dy dz
       <= m ||G||_1 ||f||.
Take supremum over finite J. If m infinite and f nonzero the desired bound with strictly positive M is automatic; f=0 is immediate, including extended 0*infinity convention. Otherwise divide by a and choose M=1+||G||_1/a, independent of phi,f. This proves the precise native interface
    sum'_i ||D.mixedTerm(phi(i)) f||_e <= #phi^{-1}(B) M ||f||_e.
The same B,M enter ZeroTermHeight 126–142, then RUN146's N(h) for ALL x and the same datum; diagonal rational phi also gives summability (ZeroTerm 592 onward) by compact lattice discreteness. No norm/unitarity claim for omega(g), no nonzero c assumption, no fresh reduction-theory count. C_E remains separate.

## Adaptive branch decisions and remaining foundations
First considered applying the Gaussian pointwise to arbitrary f, rejected: the identity is only for adapted vacuum u. Use integrated_eq_smul to reconstruct f instead. After deriving the shifted envelope, a direct sum of samples of an integrable function still has no uniform bound (even continuous integrable functions can have arbitrarily high narrow peaks). Pivot to the actual compact smoothing supplier. Once overlap was derived, both the rational theta expansion and variable-map C_N caller share exactly the same bound (do not restrict to rational full-rank matrices). Using c!=0 would reopen hasSum_theta_mixedTerm and introduce a circular presentation; reject. Keep existing general Wiener theorem rather than add new wrappers or rerun native code. The proof here explains existing mathematics and the exact caller, not a novel theorem or a measured source reduction. Local adaptive source navigation, no general O(N) proof discovery claim.

Remaining primitive: the adapted-vacuum identity itself, especially omega_projReal_of_isMixedLaw and omega_projOn_of_isMixedLaw, and the existence/boundedness of the zero-term map. Model reproducing identity and Haar normalization explicitly retained; no independent derivation of all classical representation foundations. The primitive C_E operator estimate and final Siegel–Weil formula are not certified by this paragraph.

## Reproducible finite control
Executed JS enumeration of all nonempty subsets K of cyclic W1=Z/NZ, 2<=N<=12, all cyclic I=Z/mZ, 1<=m<=12, all additive maps phi(i)=ai mod N with am=0 mod N, and all translations y: 2,976,978 overlap inequalities checked, no failure, maximum observed overlap 12. Includes maps with nontrivial kernel. Code:
```js
let n=0,max=0;
for(let N=2;N<=12;N++)for(let m=1;m<=12;m++)
for(let a=0;a<N;a++){
 if(a*m%N)continue;
 for(let mask=1;mask<(1<<N);mask++){
 const K=Array.from({length:N},(_,i)=>i).filter(i=>mask>>i&1);
 const diff=new Set(K.flatMap(k=>K.map(j=>(k-j+N)%N)));
 const B=Array.from({length:m},(_,i)=>i).filter(i=>diff.has(a*i%N)).length;
 for(let y=0;y<N;y++){
  const count=Array.from({length:m},(_,i)=>i).filter(i=>K.includes((y-a*i%N+N)%N)).length;
  if(count>B)throw Error("overlap");
  n++;max=Math.max(max,count)
 }
 }
}
console.log(n,max)
```
Finite combinatorial control only, not Lean verification or adelic analysis. Actual RUN132 job list 46292558378 directly retrieved again: pick 141439225567, run 141439291679, record 141446926342 all success. Prior independent audit retained; not rerun. No additional build dispatched. No physical source deletion.

## Pinned sources directly read
- Lib/Weil/MixedModel/ZeroTerm.lean e26a6037c53efb630f1dd8cf959aef3e0855fc5d, 129–147,253,491 onward,563–600.
- Lib/Weil/Construction/OrthogonalSum.lean f2f76ad7b60fe708d566078b6509d9a788873666,37–59.
- Lib/Weil/Construction/Model.lean 714d037c13a76e24c2ea54b2237a37dbe08996ad,65,129,176–215.
- Lib/Weil/Construction/WeilOperators.lean 78ab91ea471ba9b7f57c1955b05e2cf04edaafef,81–82.
- RUN146 source-matched caller checkpoint f87e20ed5fd102c71c774cb744b35e42c74fba74. Five mandatory URT checkpoints fetched from integration; manager assignment followed.

RESUME HERE: audit the exact archimedean adapted-vacuum identity in ZeroTerm.lean (omega_projReal_of_isMixedLaw), starting from the normalized Gaussian integral and measure-preserving frame, keeping finite projection separate and retaining all model/Haar hypotheses. HANDOFF editor/manager: use the compact overlap paragraph in the existing C_N supplier, not a separate variant; remaining primitive identities OPEN. Preserve accepted RUN109/119/132.
