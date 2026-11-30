# C1 — reciprocity_mod_ell: local Kummer coordinates and one maximal-ideal contradiction
30 November 2026, 08:27 GMT cycle. Manager 08:13 board assigns this exact interface; root AGENTS, mission, board, ledger, spine (842763faa7d9a010adacc644c85cb5e3cfa9e311), RUN125 peer delta and prior large-prime detector read. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Pin 72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Conditional human derivation, pending independent audit; no native replay or source subtraction.

## 1. Exact hypotheses and Kummer lift (ComponentBound 279–300)
Retain ALL hypotheses of reciprocity_mod_ell, including PadicIntegerRing O l, finite O-module M, N nonzero, l and q prime, q ≡ 1 mod Nl, B above q, arithmetic Frobenius phi at B, tau in its inertia, a ≡ 1 mod N with gcd(a,l)=1, x in component l e psi nu and l x=0, kappa in vanishingCocycles for chi'=cyc_l^(e+1) psi with support inertiaOff N l T, l kappa=0, the original all-place alternative H at places away from q, unit t=phi(Nl) in O, and D=2(a^e−1)x(phi)≠0. D here denotes a module element, not a new global fit parameter. No new choice of character, a, phi, B, q or support.

Let K=Q(mu_(Nl)), H_K=Gal(Qbar/K), G=Gal(Qbar/Q), A=O kappa(tau) inside M. Both cocycle actions are trivial on H_K on their l-killed values, and the whole decomposition group at B is in H_K by the splitting congruence. The finite group A is an F_l-vector space. Choose a basis b_i with coordinates b_i^*. Fix a primitive lth root zeta in Qbar. Extend zeta^(b_i^*(-)) on A additively to M with values in Qbar^×, as in native exists_extend (divisibility of Qbar^×). For the human proof it suffices to extend the F_l-linear coordinates to M[l] and exponentiate: every kappa value is in M[l], so every value used is in mu_l. Denote these maps L_i. On H_K, L_i kappa is a continuous homomorphism to mu_l, hence a multiplicative 1-cocycle. Hilbert 90 supplies r_i in Qbar^× with

    h(r_i)/r_i = L_i(kappa(h))       (h in H_K).

Precisely: the homomorphism factors through a finite Galois extension of K by its open kernel; apply finite Galois Hilbert 90 there. Put y_i=r_i^l; it lies in K^×. At every closure place C off l and q, either x kills its decomposition group, or no prime of T lies below C. In the latter case each h in inertia over K belongs to the native inertiaOff N l T, so h(r_i)=r_i and y_i/r_i^l=1 is a unit. Thus H supplies exactly the two alternatives of artin_law_component, using r_i itself in the first (local-root) alternative. Keep the independently retained artin_law_component (233–271) with m=l and the same a,q,B,phi,x. For each u in (Z/Nl)^× choose a lift s_u in G of u by cyclotomic surjectivity. Artin gives integers

    m_i(u)=ordRat_Q,B(s_u(y_i)),
    R_i D=0,   R_i=SUM_u w(u)m_i(u) in O,   w(u)=u^e psi(u),

where u denotes its native nonnegative representative. Integrality and the signed weight are supplied by that exact Artin statement, not inferred from Kummer alone. The two cocycles have their original different twists.

## 2. Single local root-normalization argument for F (301–312)
Choose pi in Qbar with pi^l=q. In the rational normalization at B, ordRat_Q,B(q)=1, hence ordRat_Q,B(pi)=1/l. Since tau is in H_K and fixes q, tau(pi)/pi=zeta^j for one j in F_l; use this same j for every coordinate and u.

For each i,u write r=s_u(r_i) and m=m_i(u) (possibly negative). Since r^l=s_u(y_i), ordRat_Q,B(r)=m/l. Therefore v=r/pi^m is a local unit. Inertia acts trivially on the residue of v, so tau(v)/v is a principal unit. Also tau fixes r^l and pi^l, so tau(v)/v is an lth root of unity. Because q≠l, reduction is injective on mu_l (or use native eq_of_mem_principalUnits, 36–39). Thus tau(v)=v and

    tau(s_u(r_i))/s_u(r_i) = zeta^(j m_i(u)).

On the other hand the same left side equals s_u(L_i(kappa(s_u^-1 tau s_u))). Since tau is in H_K and the character is trivial on l-killed values there, the cocycle conjugation formula gives kappa(s_u^-1 tau s_u)=chi'(s_u)^(-1) kappa(tau), an element of A. The action of s_u on mu_l raises roots to the u power. Injectivity of zeta exponentiation gives in F_l

    j m_i(u) = u b_i^*(chi'(s_u)^(-1) kappa(tau)).

Reassemble in the SAME basis (no claim that individual coordinates are O-linear):

    SUM_i j m_i(u) b_i = u chi'(s_u)^(-1) kappa(tau).

Multiply by w(u). Native cycPowDirichlet_smul on l-killed values identifies chi'(s_u)=u^(e+1) psi(u) in the action on A. Consequently

    w(u) SUM_i j m_i(u) b_i = kappa(tau).                 (F)

This is precisely the source F u, with integer exponents reduced only on l-torsion. The extra u from action on mu_l is indispensable: the e+1 derivative twist is not the e weight of Artin. This proof uses neither an inverse for j nor division by a valuation integer; if j=0, F already forces kappa(tau)=0. The use of a local unit above works for negative m and does not assert r itself is a unit.

## 3. Exact maximal-ideal inference (313–317)
Let mathfrak m be the maximal ideal of the original local ring O. Since D≠0, R_i D=0 implies R_i is a nonunit, hence R_i in mathfrak m. Sum F over the full unit group of size t:

    t kappa(tau) = SUM_i R_i (j b_i) in mathfrak m A.

As t is a unit, kappa(tau) lies in mathfrak m A. But A is cyclic generated by kappa(tau); there is c in mathfrak m with kappa(tau)=c kappa(tau). The unit 1−c then gives kappa(tau)=0. This is the native last maximal-ideal argument, not an inference that each R_i vanishes or that O/l is a field. Valid even with ramified coefficient rings and finite modules of higher l-power exponent, since only the specified cocycles are l-killed.

## 4. Transport at the actual good-set caller
ComponentBound 426–434: keep good T, |T|≤m=v_l(X)+1, the same nonzero l-killed z annihilating decomposition at all primes of T, the new q≡1 mod Nl with not v(q,z), and any y in Y(T union {q})[l]. At EACH place above q choose its native Frobenius; W at 418–425 implies z(phi)≠0, and the original 2(a^e−1) unit makes D≠0. Away from q the alternative H holds: places over T have z killing decomposition, other places are off T union {q}. Apply sections 1–3 to y at every inertia element above q with support T union {q}; all other local vanishing already holds. Hence y is in Y(T)[l], and goodness implies y in Y(empty). This pays the previously named reciprocity_mod_ell interface in the existing detector induction, conditional on the exact Artin supplier. Do not reselect primes or alter the common twist. No RH-dependent or effective Chebotarev input added.

## Sources and remaining dependencies
- [ComponentBound 273–317](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/Cyclotomic/Kolyvagin/ComponentBound.lean#L273-L317), directly read blob 61d0f229eda03e81c8d89372f05f7444ca45b09b; [local root rigidity and character action 32–60](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/Cyclotomic/Kolyvagin/ComponentBound.lean#L32-L60); [Artin statement/body 228–271](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/Cyclotomic/Kolyvagin/ComponentBound.lean#L228-L271); [good-set caller 414–434](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/Cyclotomic/Kolyvagin/ComponentBound.lean#L414-L434).
- [DiscreteUnits 238–239](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/ClassField/GaloisCohomology/DiscreteUnits.lean#L238-L239), directly read blob 8f36777d8514e71b861507c96eee9d56f6d8fa61, supplies existence of the root pi. Classical finite Hilbert 90, cyclotomic splitting and prime-to-residue-characteristic root rigidity are explicit standard inputs.
- Prior detector 2026-11-30_C1_LARGE_PRIME_KOLYVAGIN_DETECTOR_DELTA.md §3 retained; earlier Frobenius-to-inertia accepted by RUN152, bottom/ramification pending scoped audit. No repetition of their proofs.
- Adaptive path: use normalized local unit v rather than expanding all additive local-unit differences; retain actual Artin sign and all weights. Reject cancellation of j, treating O/l as a field, or removing phi(Nl) unit. This is a human proof route, not measured O(N) discovery or a native code patch. No finite model tests or Lean replay performed. No frozen artifact, workflow, ledger, manuscript or schedule edited.
- HANDOFF editor/manager/audit: replace the unpaid reciprocity_mod_ell seam with §§1–4 after scoped review. First retained deep supplier in this argument is artin_law_component (233–271), including local Artin annihilation at l, archimedean factor 2, and off-support alternatives. Coordinate its review with translator's separate annihilator lane before any new derivation. The Jacobi construction and other detector inputs remain open; independent RH and native replacement remain open.
