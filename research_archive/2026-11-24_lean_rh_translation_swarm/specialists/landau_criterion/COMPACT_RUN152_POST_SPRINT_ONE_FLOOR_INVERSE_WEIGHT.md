# RUN152 — inverse-weight one-floor chart at both crossed-weight callers

30 November 2026, 13:20 GMT cycle. Source-matched human derivation under the original named suppliers, independent audit and Lean replay outstanding. Source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Manager board 13:13 assigns WeightPlancherel 98–134; use at LocalTheorem 372,392 via RUN151, do not repeat Cauchy–Schwarz or open another native overlay.

## Exact conditional delta

Let N=shape.n=rho+1, s=F.volumeExponent, L=Gamma.Lambda, E_a=ascConv heisenbergMeasure a, eta_a=heisenbergMeasure a, w_a=weylElem a p, I_a(g)=F.invWeight a x g. Fix the same gauge, position x, head p of length j<=rho, b>=j, measurable nonnegative Phi left Q_b invariant and zero off near-b, and s-finite measure R, exactly WeightPlancherel 98–101. All integrals and inequalities are ENNReal.

By convolution and a.e. E_j support in U_<j subset Q_b, the left integral is integral Phi(y) [integral I_j(w_j nu y) dE_j(nu)] dR(y). For y not near-b the integrand is zero even if the inner integral is infinite. Otherwise write y=h u g0 with g0 in the box, h in GT j, u in U_<j, using near-b, Q_b subset Q_j and BigCell 174–179 (take the appropriate inverse of the near witness). Right invariance of E_j absorbs u, commutation of dirac h with E_j moves h to the left; w_j commutes with h and I_j is left Q_j invariant. Thus the bracket is the same with y=g0. No assertion of arbitrary Weyl invariance of R or E_j.

Induct on a up to j to bound the normalized bracket by
  integral I_a(w_a nu g0) dE_a(nu) <= product_(i<a) floorModulus(i,p_i^-1) * L^(10^6 N^2 a).
At a=0 both sides are 1 (Q_0 is the whole group, box nonempty in this context). At a+1 use E_(a+1)=eta_a*E_a and a.e. nu in U_<a. Fix this same nu. For z=heisenbergElem a t with vector v in V_(a+1), q=w_(a+1) z nu g0 and I_(a+1)(q) nonzero, q is near-(a+1). Since w_(a+1)=floorWeyl(a,p_a) w_a, and z commutes with w_a, q=(floorWeyl(a,p_a) z) w_a nu g0 with bracket in GT a. Hence w_a nu g0 is near-a and the old a-floor weight is unchanged. FlatCharts 63–81 ensures all floor-volume factors and their products are positive finite. On this support,
  I_(a+1)(q)=I_a(w_a nu g0) * volume(floorValues a q x)^(-s).
Here volume^(-s) means (volume^-1)^s, with natural s; no division by integrated weights. Outside support the inequality below is automatic, not an extension of the reciprocal to all q.

Set c=(-star p_a)^-1 and O=F.orthonormalPart. Apply Gamma.com to the SAME g0,x and matrix (nu O).toRows1, obtaining measurable phi >= reciprocal volume of (star u dot W), with
 W={r: (nu O).toRows1 r=0, (g0^-1 O r,(g0 x)^-1 O r) in closePairs},
 integral_(size k) phi(u)^s du <= L^(99 N (k+1)).
For r in W put Y=w_(a+1) z nu O r. Its close-pair constraints at q are exactly those at g0 by cancellation. Its eStar_i coordinate is zero for i<a: z fixes earlier pairs, w swaps e_i with p_i eStar_i, and the indicated rows of nu O r vanish. At i=a, the e_a coordinate of nu O r vanishes too, and the triangular rule BigCell/FloorGroups leaves its eStar_a and V_(a+1) coordinates equal to those of O r. In particular its eStar_a is zero. The exact Heisenberg formula BigCell 127–130 then gives
  Y_(eStar_a) = -p_a * h(v,O r)
              = star(O^* J(c^-1 v)) dot r.
The last equality uses the Hermitian Gram J and the native orthonormal projection O^* J v. This is the image inclusion in WeightPlancherel 129–134, not equality of all floor-value sets. Consequently reciprocal volume monotonicity and Gamma.com imply
  I_(a+1)(q) <= I_a(w_a nu g0) * phi(O^* J(c^-1 v))^s.
This also holds when s=0; no assumption that phi is finite everywhere.

The same support supplies the column bound required by FlatCharts 153–158, not a uniform bound on every z. Apply Size.head_entries_mem_ofSize 158–164 to g'=z nu g0, s'=(z nu)^-1, starred head of length a+1, near point w_(a+1)g'=(w_(a+1)(star p))^-1 g', and s'g'=g0 in box. It yields p_a,p_a^-1 and each entry of (nu^-1 z^-1)eStar_a in size 10N, with the harmless star on p handled by size invariance. Subtract the identity column (size 10N+1) and multiply by c^-1=-star p_a (size 10N): c^-1[(nu^-1 z^-1-1)eStar_a] has size r0=20N+1. The witness nu^-1 belongs to U_<a; do not use z^-1 nu^-1 or unstarred head in this step.

Use FlatCharts.hasFibreBound_floorVolume and setLIntegral_orthonormalPart_le at floor a+1, size r0, with phi^s:
  integral_(size r0) phi(O^* J u)^s d floorVolume_(a+1)(u)
     <= L^(99N(r0+6)) * L^(99N(r0+5)).
Then the native Heisenberg chart estimate (FlatCharts 153–173) bounds the eta_a integral by
  I_a(w_a nu g0) * floorModulus(a,c) * L^(r0+2+99N(2r0+11)).
The chart's skew-fibre estimate and Jacobian are retained (not proved anew here). Since md(-star p_a^-1)=md(p_a^-1), floorModulus(a,c)=floorModulus(a,p_a^-1). The exponent is 3960N^2+1307N+3 <= 5270N^2 <= 10^6 N^2 for N>=1. Integrate over E_a and apply induction without dividing by I_a or any possibly infinite integral. Because j<=rho<N, replace 10^6 N^2 j by 10^6 N^3 (L>=2). Finally integrate against Phi dR. This is the original WeightPlancherel 98–134 bound, serving both crossed-weight calls with p and star p respectively; no stronger integrability assumption.

## Navigation and retained dependencies

Three branches: bound reciprocal volume by an ambient ball (wrong direction; need subset of floorValues); bound every Heisenberg element uniformly (false on unbounded radical, loses support); restrict to nonzero I, choose the original Gamma.com W, embed its image into floorValues, and extract column size from SAME support via starred head. After image inclusion the only pointwise obligation is size; after size the two quantitative branches merge at the same chart and exponent. Recompute residual dependency: chart skew-fibre estimate 153–173, actual Gauge.com construction and Size.head_entries_mem_ofSize remain named suppliers; no inference of their unconditional validity from this derivation. Preserve these, all analytic measure and measurability hypotheses, and original caller graph. No new alternate native body, no full graph traversal executed in this run, no proof-discovery O(N) claim or source deletion.

## Reproducible evidence

Direct reads current mission and ledger/spine (8885 whitespace words), 13:13 manager board, pinned directives 6369213f644dce0fd862090490e048b4723ba17e / 915f23bed902066111065dbdf0c5c3342d15fb52, five mandatory URT checkpoints, AGENTS/protocol/queue/expansion, RUN151 note. Direct source reads compact WeightPlancherel 65619443ca5867bf45af038448a16dc1262103fd 98–135; FlatCharts cc98bd4c6c1bf499ec8298a4476f0715e9c3b2f4 19–33,63–88,138–181; LevelGauge 05b4a710e4192b2f3d289a8e52161a6d12a2866e 71–89,257–259,280–304; Size 3b57ba677471f6d26fceca1a7990eaac9bffa3db 52–65,148–174; BigCell da06dcfda1a1401b8ad51f94649da9b760907a87 121–134,174–179,447–462; FloorGroups ec03810781f335ba1c19f6b818b015f6d4014bac 43–75,200–214,229–242. Reproduce by expanding Y coordinate using BigCell 127–130, checking the indicated three conditions, and comparing the explicit exponent to the native budget. The expression star(O^* J(c^-1 v)) dot r uses the projected coordinate; do not pair vectors of different dimensions. Baseline RUN109 46167991747 actual jobs 141049757839,141049807770,141054376890 all completed/success on direct read. No new native run, scanner/pruner, synthetic tests or CI dispatch; independent audit outstanding. A1–C3 OPEN, D/E conditional; net accepted source subtraction zero, independent RH proof and ten-page target unmet.

RESUME HERE: reconstruct FlatCharts 153–173 skew-fibre bound at this exact c and r0, retaining the inverse-Heisenberg skew shift, pairwise-difference support, floor-volume scaling and ENNReal guards; check with manager whether already audited. HANDOFF manager/editor/audit; do not repeat this inverse-weight caller.
