# C2 — dual-lattice integrality from one Heisenberg commutator
30 November 2026, manager 01:12 board assignment. Source-matched human derivation, not a new native body. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Sprint pin 6369213f644dce0fd862090490e048b4723ba17e; URT pin 915f23bed902066111065dbdf0c5c3342d15fb52. Continues f3c7a4bf1e627c21ad34a69b13bb6306e2d079b2. Latest board blob 355f82df26d729ba819a6bd4dd269e0626b3dda9, mission d659bda372380d2f4ce11ced0abb469a0bff9e64, spine 15d4770bc95aa38083e3d91d790166a2c5791e50, ledger 6292351650b581eea630a60fee6f5bba5e41c223; all five linked URT checkpoints consulted. No independent replay of graph or general proof-search complexity claim.

## Manuscript-ready replacement for the gamma-integrality placeholder
Use the SAME positive Appell–Humbert data (B,chi), lattice L, standard Weil space V, vacuum v, nonzero theta f=T v (T=entireTheta), finite image F_f=alpha^(-1) diagonal embedding, real image r=realImage and d integral with d*bar(d)=N a positive integer. Write O=stdLattice E n, A=B.dualLattice. Native hL: L={-r(bar(d) gamma): F_f(gamma) in O}. Here chi is the canonical multiplier, not an arbitrary independently chosen character. T is complex-linear; translation identity T rho(finVec F_f(gamma))=U_(-r(gamma)) T, where U denotes thetaShift. Native finite normalized Heisenberg operator H_x=sc(x) rho(finVec x), where sc=semichar is nonzero (indeed a circle-valued character evaluated on a quadratic expression). The finite commutator is
    H_x H_y = psi0(star(y) dot x) H_y H_x.
The standard lattice O is open; F_f(E^n) is dense in the finite adelic vectors, since the diagonal field is dense there and multiplication by alpha^(-1) is a homeomorphism. The character psi0 is continuous and O is self-dual for its pairing: z in O iff psi0(star(w) dot z)=1 for every w in O. This uses exactly the original WeilData.self_dual and different normalization, not the unscaled trace character.

For every a in A, the original finite-index lattice theorem supplies M>0 with M a in L. Write M a=-r(bar(d) gamma0) with F_f(gamma0) in O. Then gamma(a)=(bar(d)/M) gamma0 satisfies -r(gamma(a))=a by Q-linearity of r. No simultaneous approximation at real and finite places is assumed. Set x=F_f(gamma(a)).

For every rational y0 in E^n with w=F_f(y0) in O, put y=bar(d) w and l=-r(bar(d)y0) in L. The finite image commutes with multiplication by field elements. For any vector g, the two real-image translation formulas give T H_x g=sc(x) U_a T g and T H_y g=sc(y) U_l T g. The dual-lattice property implies U_a f is in the SAME theta space as f. Thus U_l f=chi(l) f and U_l U_a f=chi(l) U_a f, not merely equality of norms. Apply T to the finite commutator on v:
    sc(x) sc(y) chi(l) U_a f
      = psi0(star(y) dot x) sc(y) sc(x) chi(l) U_a f.
Every cancelled factor is nonzero: sc(x),sc(y),chi(l) are nonzero and U_a is invertible (U_-a U_a=I) with f nonzero. Hence
    psi0(star(w) dot (d x)) = psi0(star(bar(d)w) dot x) = 1.
This uses star(bar(d))=d and the native conjugate-first pairing. There is no division by d or by N in a valuation ring. Since O is open, F_f(E^n) intersect O is dense IN O (for each nonempty relatively open subset, openness in the ambient space follows); continuity and closedness of {1} extend the exact identity to EVERY w in O. Self-duality yields the desired native k(a):
    d F_f(gamma(a)) in O   for all a in A.
For clarity the self-duality converse follows coordinatewise: take w=bar(u)e_i for each u in O_hat, apply the scalar conductor identity to (d x)_i. No test of only one coordinate or replacement of d by bar(d) is permitted. Thus N a=-r(bar(d) d gamma(a)) is in L by hL with d gamma(a). This supplies N A subset L for the exact A/N A quotient at the existing VacuumExpansion caller. The downstream twelve-copy K=N^(2 f n) and the same normalization t=K0 L0 T0 remain unchanged. No new finite part or choice of F, d, N, L, chi or vacuum.

## Adaptive local search and boundary
Initial alternatives: obtain finite integrality by dividing by M or N, or compare real theta norms. Neither suffices (the prime may divide M or N; norms erase the commutator phase). After extracting the dual-lattice invariance, the exact commutator comparison of the two scalar eigenvalues closes the phase for rational integral w; the sole remaining local gap is propagation to all integral w. Openness plus density closes that gap, and conductor self-duality converts the same phase equality to coordinatewise integrality. No need for an independent approximation in both real and finite variables, extra phase estimate, or a new frame. Reused previous finite quotient and orthogonality delta; do not reprove rank-one trace. This is a compact exposition of the native proof, not novelty or a new terminal reduction. Retain primitive standard Weil realization, nonzero vacuum, translation identity, canonical multiplier product formula, Appell–Humbert positivity and full lattice, finite density and conductor self-duality at their scoped native/classical sources. The two cancellations concern complex scalars only, not p-adic units.

## Executed exact orientation/annihilator regression (finite split ring model, not an adelic proof)
Let d=(a,b), conjugation swap coordinates, x=(u/m,v/m), w=(s,t) integral and phase exp(2pi i*(a*t*u+b*s*v)/m). The phase is exactly one iff the integer numerator is divisible by m; no numerical approximation. Test all w mod m to decide d*x integral, including nonunit a,b and composite m. Wrong-conjugation and single-coordinate tests provide counterexamples. Actual JS execution: 13,200/13,200 annihilator cases; 1,151,700/1,151,700 orientation comparisons; 736 wrong-conjugation discrepancies; 2,308 false positives from testing only one coordinate. Reproduce:
```js
let checks=0,phaseChecks=0,wrongConj=0,missingTest=0;
for(const m of [2,3,4,5,6,7,8,9,10,12])
for(const a of [1,2,3,4,6])for(const b of [1,2,3,4,6])
for(let u=0;u<m;u++)for(let v=0;v<m;v++){
 let all=true,bad=true;
 for(let s=0;s<m;s++)for(let t=0;t<m;t++){
  let phase=(a*t*u+b*s*v)%m===0;
  let direct=(t*(a*u)+s*(b*v))%m===0;
  if(phase!==direct)throw Error("phase orientation");phaseChecks++;
  all&&=phase;bad&&=(b*t*u+a*s*v)%m===0;
 }
 let int=(a*u)%m===0&&(b*v)%m===0;
 if(all!==int)throw Error("annihilator");checks++;
 if(bad!==int)wrongConj++;
 if((a*u)%m===0&&!int)missingTest++;
}
console.log({checks,phaseChecks,wrongConj,missingTest});
```
Example m=2,d=(2,1),x=(1/2,0): d*x integral, bar(d)*x not integral. The model does not independently verify the adelic density, CM realization, or native theorem.

## Source anchors, status and handoff
Direct pinned file reads:
- Lib/Weil/Construction/FockThetaFunctions.lean 80c7d6ba1d8942e206e7420f62e85d0209c56ae4, 25–26 density, 40–55 translation/product formula, 61–100 actual L,hv, Appell–Humbert, gamma/k and span, 102–112 quotient.
- Lib/Weil/Construction/PairDefs.lean 8a5eaed1249fcc1c482e3af4f15373682fa34af1, 139–140 normalized operator.
- Lib/Weil/Construction/Projections.lean 7a187f8be18a00b889082b56818393f20a7f88e4, 111–113 commutator, 131–134 vacuum invariance.
- Lib/Weil/Construction/FiniteVacuum.lean b775c3efc7afae92b21402691f615e0dfbf73ee1, 62–64 coordinate self-duality.
- Lib/Weil/Construction/FiniteHeisenberg.lean be448ff4db1da9bfa0fe7bd637272be079be2285, 20–22 psi0, 41–47 conductor self-duality, 69–70 semichar.
- Lib/Shimura/Uniformisation/LieExponential.lean 0f875be95071681eaed1ec1377ecf56fcb60c1aa, 158–159 composition, 191–201 lattice scalar action and dual invariance.
- Lib/Weil/Construction/FinitePart.lean 174ee272107a50267fcde8c0ea06aa73f5572fe5, 18–29 finitePart and nonzero semichar.

Actual GitHub job list re-read this run: 46167991747 pick/run/record completed success (IDs 141049757839,141049807770,141054376890); RUN132 46292558378 pick/run/record completed success (141439225567,141439291679,141446926342). No new Lean execution, no native graph/dependency removal, no source reduction claim. For native validation in authenticated compact environment (not executed here): import Lib.Weil.Construction.FockThetaFunctions; #check Space.exists_entireTheta_eq; #check Space.finHeisOp_comm; #check stdLattice.mem_stdLattice_iff_psi₀; #print axioms Space.exists_entireTheta_eq. Manager/integration own any shared replay. Human RH remains OPEN.

RESUME HERE: after next board, reconstruct the canonical multiplier product formula and Appell–Humbert data at FockThetaFunctions 45–87, starting with semichar_finiteImage and the actual beta_vecAtPoint_eq_one; retain traceOne, CM normalization and the SAME lattice and vacuum. HANDOFF editor/manager: replace gamma-integrality placeholder by the displayed commutator/closed phase argument, preserving finite density and self-dual conductor as explicitly sourced primitives; do not mark overall C2 closed.
