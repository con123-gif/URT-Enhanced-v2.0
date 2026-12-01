# RUN167 — independent audit of RUN172 uniform theta-series domination

1 December 2026. **ACCEPT at exact human supplier, with norm-convention clarification.** No new native theorem, no dependency retirement, no claim of RH closure. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude.

## Intake
Manager 04:12 GMT board 92229208b3f5e82f3462fc7d7c0cd9bb76f17f70 explicitly assigns Landau this audit, not the ModelAlongArc downstream bridge. Live mission d659bda372380d2f4ce11ced0abb469a0bff9e64, spine 6b2f8a237230d378048e0f0eed81112e3ed0fc51 (direct 13123 whitespace words), ledger 02aa6c8f0a44f609d4693f80e904f7e602489e25. Pinned sprint and lightning directives fetched, blobs 1bcc460bf4a9049ab7897dba26b610ab463236ec and c894234c49cf82dac100631755fe71fc01127a7b. Five URT checkpoint files, AGENTS, SWARM_PROTOCOL, HANDOFF_QUEUE and EXPANSION_15_LANES consulted. Candidate math/2026-12-01_RUN172_C2_UNIFORM_GAUSSIAN_ANALYTIC_SUM.md dd6d354db20fab254fa2ca9b4b191e0bccf224ec. Independent Fourier audit e85562536e9b567ab15e44c32d617116a746ac3b consulted; do not reopen dimension proof.

Direct source reads: lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
- Lib/Shimura/ComplexTheta/ThetaDimension.lean:102–123 ed569261cc7a60fb2f0b0acc12f804a7201ee34e.
- Lib/General/Analysis/HolomorphicIntegral.lean:85–107 d9ebd5a7de243d71536020719fc2fdc3cae482e6.
- Lib/Shimura/Uniformisation/LieExponential.lean:37,73–81,191–195 0f875be95071681eaed1ec1377ecf56fcb60c1aa.
- Mathlib/Algebra/Module/ZLattice/Summable.lean:226–228 e16b116bec4e5e3c9693322e705d29d0ebc0b8a8 at the pinned Mathlib revision.
- Lib/Shimura/Uniformisation/ModelAlongArc.lean:264–288 acf69cc1edaed9e6ec6523f85aae7d5a35f9f192, independently live analytic caller.

## Exact audit

Fix finite-dimensional complex P,V, full discrete lattice L, continuous B real-linear in its first slot and complex-linear in its second, Appell–Humbert chi (absolute value one on L), and continuous real-linear maps T_c. Retain the exact common-neighborhood hypothesis: for c near b, EVERY x has c↦T_c x analytic at c. Retain positivity Re B(v,T_b v)>0 for every nonzero v. No positivity of the Riemann form is needed for this particular lemma. By applying the analytic hypothesis to a finite real basis of V, c↦T_c is continuous in the operator norm at b; evaluation is then jointly continuous at each (b,v). This supplies the continuity used for compactness, not just a pointwise bound on T.

Write p=(xi,u,z), X(c,p;l)=xi(u+T_c l)-B(l,z)-B(l,T_c l)/2. For real r, all three terms scale by r² under (p,l)↦(rp,rl), because xi, u, z and l all scale and both B slots are real-linear. Scaling l alone would be false. On a compact unit sphere S in R×V, put F(a,q;s,v)=Re X(c,(sa)p';v)+sa||v||, q=(c,p'). At (a,q)=(0,(b,p)), F=−Re B(v,T_b v)/2<s²: if v≠0 use positivity; if v=0 use s≠0. By continuity and a finite subcover of S there exist one delta>0 and one neighborhood U of (b,p) such that F(delta,q;s,v)<s² for every q∈U and every (s,v)∈S. The scalar and neighborhood are chosen BEFORE the lattice index.

Clarification to RUN172 (7): the native product norm is the max norm, not necessarily the Euclidean product norm used in that exposition. Either norm yields a compact sphere and the same proof; for literal source matching take R=||(delta^−1,l)||_(R×V)>0 (native max). Set s=delta^−1/R and v=l/R. Then s delta=1/R, X(c,(s delta)p';v)=X(c,p';l)/R², s delta||v||=||l||/R², s²=delta^−2/R². Multiply the inequality by R² to get exactly

    Re X(q;l)+||l|| < delta^−2,
    |exp X(q;l)/chi(l)| ≤ exp(delta^−2−||l||).

No cross term or negative sign is lost. This works also at l=0 and V=0. RUN172's R²=delta^−2+||l||² is mathematically valid if its sphere is explicitly defined by that equivalent product norm; do not identify that radius with the native max norm.

Summability: for rank d>0 choose a Z-basis and equivalent sup-coordinate norm; each integer shell k>=1 has (2k+1)^d−(2k−1)^d=O(k^(d−1)) vectors, with ||l||≥Ck for C>0. Thus for r<−d the off-zero p-series converges and exponential decay is dominated by it for sufficiently large ||l||. The zero vector is handled separately (avoid interpreting a negative power of zero as an infinite real summand; Lean rpow convention is different). Rank zero is the singleton lattice. This agrees with the pinned lattice p-series lemma and cofinite comparison; no hidden positivity assumption beyond the original.

For fixed l, c↦T_c l is complex analytic on the common neighborhood; xi(u+T_c l) uses complex-bilinear evaluation and B(l,·) is complex-linear, so each t_l is holomorphic in the entire parameter tuple. B need not be complex-linear in l, which is fixed here. Counting measure on L gives strong measurability of all t_l families; the positive majorant above is integrable. At each interior point q choose a ball of radius r>0 inside U, intersected with the common analytic neighborhood. The source Lipschitz Schwarz lemma bounds ||t_l(q+w)−t_l(q)|| by 2g(l)||w||/r. The derivative operator norm is bounded by 2g(l)/r. Dominated differentiation (or the finite-dimensional derivative limit, dominated by this same integrable function) gives complex differentiability at every interior q; finite-dimensional holomorphic implies analytic. Counting integral equals tsum. All hypotheses of eventually_differentiableAt_integral are supplied. A pointwise majorant only at b would not pay this receiver.

Representative correction: thetaShift_add_mem gives the phase alpha=exp(−pi i E(u,l))*chi(l), nonzero. The mean in ThetaDimension:157–182 conjugates its first argument, so replacing the chosen first-slot shift multiplies the mean by conjugate(alpha), not alpha, and only the zero condition is invariant. This agrees with RUN172; no assumption of numerical quotient-mean independence.

## Editor-ready receiver paragraph (insert only where the independently live analytic supplier is needed)

For the fixed Appell–Humbert lattice and T_c analytic on one neighborhood of b, with Re B(v,T_bv)>0 for v≠0, put X=xi(u+T_cl)−B(l,z)−B(l,T_cl)/2. On the compact sphere of R×V the function Re X(c,(sa)p';v)+sa||v|| at a=0,c=b equals −Re B(v,T_bv)/2<s². Uniform continuity by compactness gives one delta>0 and one parameter neighborhood with this strict inequality at a=delta. Substitute (s,v)=(delta^−1,l)/||(delta^−1,l)|| and use joint real degree-two homogeneity in (p',l): Re X+||l||<delta^−2. Since |chi|=1, the summand is bounded by exp(delta^−2−||l||), summable by lattice shell counting (including rank zero). Every summand is holomorphic in the parameters; the common majorant and the local Cauchy/Schwarz derivative bound justify differentiation under counting measure. The resulting series is jointly analytic. Retain the separate exact T=Q transport and nonzero scalar hypotheses at ModelAlongArc:264–288.

## Adaptive decisions and verification

Start at the assigned analytic receiver, not the already accepted Fourier dimension. Competing local routes: (i) pointwise convergence plus compactness after choosing l (reject; no uniform derivative bound); (ii) use the existing compact sphere with literal max-norm normalization (accepted above); (iii) try a new Gaussian parameter estimate (unnecessary: same receiver already paid). After the norm correction only summability and holomorphic differentiation remain; use the existing two classical suppliers under their exact hypotheses, then close the human audit. The surviving ModelAlongArc application is a different context, not merged with the generic lemma. No alternate variant or source edit.

Actually executed in a local Python/SymPy process: three exact polynomial identity assertions (joint degree two, a=0 reduction, zero tuple) for complex dimension one, arbitrary real-linear T and real-linear-first/complex-linear-second B. All three succeeded. Reproduce by writing T(x+iy)=(a*x+b*y)+i(c*x+d*y), B(x+iy,w)=((q1+i*q2)*x+(q3+i*q4)*y)*w with real indeterminates; expand X(r*xi,r*u,r*z,r*l)−r²X(xi,u,z,l), X(0,0,0,l)+B(l,T(l))/2 and X(0,0,0,0); each is zero. These are algebraic controls, not the general proof (given above), Lean replay or RUN172's 409-test rerun.

Historical native receipt re-read at cathedral-research-state: compute/rh-compact-urt-native-endpoint-join-20261128/status.json blob b79fa2f7645c9a43ba4568bea712d13dbb1a847c: returncode 0, status pass, 928.49 s, run 46167991747. Direct GitHub job read: pick, run, record all success. No local Lean executable found; no new CI dispatch or graph export, rh_scan/prune/reduce/auto/frontier unavailable here. Retain all prior original/reduced graphs, guards and axioms. No verified source subtraction or O(N) proof discovery. A1–C3 remain OPEN globally, D/E conditional.

**RESUME HERE:** editor may integrate the audited generic analytic receiver once; Translator separately must prove the exact Q-family analytic dependence/transport at ModelAlongArc:276–283. Await the manager's next root-reachable Landau assignment; do not repeat this or the theta dimension audit. HANDOFF TO: editor, translator, manager.
