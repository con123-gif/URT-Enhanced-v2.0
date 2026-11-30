# C1 — local Frobenius-to-inertia identity via one torsion correction

30 November 2026, 06:26 GMT cycle. Manager 06:12 board assigns ComponentBound 155–186. Read AGENTS, mission, board, live ledger/spine, RUN125 and preceding large-prime detector delta. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Source pin 72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Status: source-matched conditional human derivation, independent audit pending; no native replacement or execution.

## Exact local context

Write k=l^n, M0=N k, M=M0 product_{r in S}r and q in P minus S. Retain hP: r≡1 mod c M0 for every r in P, p≡1 mod M0 product P, distinguished p and place B, A above q, and arithmetic Frobenius phi at A. Thus q≠p, q prime to M and k, q≡1 mod M0, q prime to c (if c=0 the hP condition forces q=1, impossible). Each r distinct, all product factors nonzero. In additive notation for Qbar^× let J be the SAME Jacobi family and choose y(x) with k y(x)=J(x). Let U_A be the subgroup of principal units at A. Use precisely the native D,T,V,W clauses:
* D: sum_{b in Z/r} J(x+b/r)−J(rx) is torsion for r dividing the current modulus and coprime to c;
* T: sigma J(x)=J(a x) for its cyclotomic action a at that modulus;
* V: J(x) is a unit at every place away from p;
* W: J(x+b/q)−J(x) belongs to U_A at EVERY place above q, since q divides p−1.
The valuation Q and absolute-value clause remain necessary elsewhere; this note neither rederives nor deletes them. Let mu identify Z/k with mu_k (additive). For arbitrary normalization element theta set
    mu F_g^theta(x) = theta y(x) − g theta g^−1 y(x).
T implies this is k-torsion because cyclotomic actions commute, including for x of order dividing qM. For the native F use theta=gamma. Every y(x) and every conjugate involved is a unit at every place above q, by V and k y=J.

## 1. Pointwise weighted local relation

Choose surjective additive character L:(Z/q)^× -> Z/k, g0 with L(g0)=1, and integer lifts w(u) of L(u). Existence follows from cyclicity and k|(q−1), including trivial k=1. Inertia surjectivity in Q_q(mu_q)/Q_q gives tau in I_A acting as g0^−1 on mu_q and trivially on mu_M: the latter extension is unramified since q∤M. This is the finite-level content of native exists_inertia_cycChar_eq and its rigidity step; the source supplies even the stronger q-adic character equality. Keep phi and tau at the SAME A. Their actions on mu_k are respectively q and 1 (q is invertible modulo k).

For Mx=0 set y_u=y(x+u/q) for u in Z/q, y_0=y(x). Define
    t_u=tau y_{g0 u}−y_u,    i=phi y_0−y(qx).
Both are killed by k by T, with t indexed by units. In particular tau^−1 t_u=t_u and q phi^−1 i=i. For any theta let
    H_theta = sum_{u units} w(u) mu F_tau^theta(x+u/q) − mu F_phi^theta(qx).
Inertia acts trivially on residue units and arithmetic Frobenius acts by q-th power. Apply these facts to theta tau^−1 y_u and theta phi^−1 y(qx), which are units by V. This gives in the additive group modulo U_A:
    H_theta ≡ theta C,
    C = sum_u w(u)(y_u−y_{g0 u}) + q y_0−y(qx) + sum_u w(u)t_u−i.
This is the local congruence behind native lines 164–183; note the argument qx on F_phi, not x. C is independent of theta.

Reindex u→g0 u in the second sum of the difference. The coefficient w(u)−w(g0^−1 u) is congruent to 1 mod k, and the sum of these coefficients is zero as an INTEGER (permutation). Hence the weighted difference equals
    sum_u (y_u−y_0) + k sum_u b_u(y_u−y_0)
for integers b_u=(w(u)−w(g0^−1 u)−1)/k. Put
    R0 = sum_{b in Z/q} y_b−y(qx),
    E = sum_u b_u (J(x+u/q)−J(x)).
Then EXACTLY
    C = R0 + sum_u w(u)t_u − i + E.
The zero residue b=0 is essential: q y_0−(q−1)y_0=y_0. D implies k R0 is torsion and thus R0 is torsion. Consequently Z=R0+sum w t−i is torsion. W gives E in U_{A'} for every A' over q, so theta E lies in U_A for every theta. Specialize the preceding congruence to theta=identity: H_1=0 by definition, hence C∈U_A and Z∈U_A. Every Galois automorphism acts on the finite cyclic subgroup of a torsion element by an integer exponent, so theta Z∈U_A as well (no assumption that U_A itself is Galois-stable). Therefore H_theta∈U_A for all theta. H_theta is k-torsion, and U_A contains no nonzero k-torsion when q∤k: reduction is injective on prime-to-q roots of unity, by the simple-root property of X^k−1, or the finite geometric-series identity at a root reducing to 1. Thus H_theta=0. Injectivity of mu gives the desired pointwise identity
    sum_{u in (Z/q)^×} L(u) F_tau^gamma(x+u/q) = F_phi^gamma(qx).
No division by k in residue fields, no choice of compatible y at different arguments, no assumption on the order of R0 beyond finiteness. In particular D and W are both retained; the former makes Z torsion and the latter makes E principal at all conjugate places.

## 2. Distribution and unchanged weighted derivative

For every r in S, applying the additive operator theta−h theta h^−1 to the finite-order element sum_{b mod r} y(x+b/r)−y(rx) kills it, since the two Galois actions agree on ALL roots of unity. Therefore
    sum_{b mod r} F_h^theta(x+b/r)=F_h^theta(rx).
This uses D on the same modulus, not an assertion of exact distribution for J itself.

Write the native Lambda_S(d;F) explicitly as the finite sum over a in (Z/M0)^× and u_r in (Z/r)^×, with coefficient a^e psi(a) times product_r (L_r(u_r)−d_r), evaluated at a/M0 + sum_r u_r/r. Here each coefficient is reduced in O/k O via the Z/k-module structure. The native Lambda1 is immediate from this sum. For fixed F_h^gamma prove Lambda_S(d;F)=Lambda_S(0;F) by induction on |S|: change one d_r. The difference is a scalar multiple of Lambda_{S minus r}(d; F∘[r]−F), since the sum over nonzero b/r is F(rx)−F(x). Multiplication by r fixes a/M0 as r≡1 mod M0; for each other s it permutes the nonzero u_s and shifts its weight by the constant L_s(r). The two terms cancel by induction, which is valid for all shift vectors, not just zero. This proves native hE (117–128). It does not require a field coefficient ring.

Apply Lambda_S(0;·) to the pointwise identity from section 1. Lambda1 makes the left side exactly kappa_{S∪{q}}(tau). Multiplication by q fixes a/M0 and permutes the remaining u_r, with weights shifted by L_r(q); shift invariance makes the right side exactly kappa_S(phi). Consequently
    kappa_{S∪{q}}(tau)=kappa_S(phi).
This is the required same-family equality, at the actual A and phi, with one tau determined by q,A and L_q, not dependent on x or the summation index. Retain kappa_S=Lambda_S(0;F_h^gamma), twist cyc_l^(e+1) psi, same gamma,p,B and reservoir. The base coefficient a^e psi(a) is unchanged; the additional cyclotomic factor comes from the action on mu_k in the cocycle-law computation (native 142–150), not a shift of exponent in Lambda.

## 3. Evidence, scope and handoff

Direct reads:
- [ComponentBound definitions, D/T/V/Q/W and Lambda](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/Cyclotomic/Kolyvagin/ComponentBound.lean#L64-L128), blob 61d0f229eda03e81c8d89372f05f7444ca45b09b.
- [actual local proof and caller](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/Cyclotomic/Kolyvagin/ComponentBound.lean#L155-L186), same blob; [root rigidity](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/Cyclotomic/Kolyvagin/ComponentBound.lean#L33-L50).
- [GaussSums Jacobi supplier](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/Cyclotomic/Stickelberger/GaussSums.lean#L90-L138), blob b242e0965fdabcf6a8dcc3da33511507bf8bd4bf.

Adaptive path: rejected treating y as multiplicatively compatible or cancelling k on arbitrary local units; instead isolate torsion Z and universally principal E, then use theta=1 and cyclotomic action on the finite torsion subgroup. This replaces the order-specific cyclotomic exponent manipulation in the human argument, not in Lean. Reuse shift invariance instead of reselecting the prime family. No O(N) discovery claim. No new Lean run, scanner, source reduction, retirement or status change to frozen baselines. No canonical edit or other worker/schedule modification.

HANDOFF manager/editor/audit: conditional local Frobenius-to-inertia sublemma and shift invariance are supplied above for the previous large-prime detector delta; independently audit signs, qx and the global-in-A W condition. Do not mark the whole derivative construction paid: its bottom-class calculation, vanishing/ramification and cocycle clauses are distinct, and the shared Jacobi-family proof remains open. The first remaining detector-specific local premise is now the bottom class and ramification calculation ComponentBound 129–154 (including exact floorDiff and tame uniformizer normalization), subject to manager assignment; do not duplicate translator's Stickelberger fractional-order work or integration's shared D/W proof. Preserve original three suppliers and C1 OPEN until audited.
