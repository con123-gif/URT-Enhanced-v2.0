# RUN147 — C1 all-Frobenius intersection and shift-difference at the existing caller

30 November 2026, post-sprint, manager 09:15 GMT assignment. **Source-matched human derivation; independent audit pending.** Read current ONE_EQUATION_MISSION d659bda372380d2f4ce11ced0abb469a0bff9e64, LIVE_PROOF_SPINE f9a4e97ff848ae980ba0546fd0eb7bed354308e4, LIVE_OBLIGATIONS 021216680c2d827422767917558f9952aec3c147, RH_MANAGER_BOARD 6a9d3fc8bee3679270e2c8ed3077d2504d5327dc, all five URT checkpoints, and RUN146 b76c0aa8486a4cb22f595f00a66494fa8f4951b6. Credit Alpöge, Sernau, Claude and collaborators. Classical period-ring argument, not an independent RH discovery.

## Scope and source

Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
- Lib/PadicHodge/PeriodRings/ThetaKernel.lean ab5766dd9ea95412ad15247cef74b9b701250797, lines 44–57, 108–163, 164–201, 223–248. Actual targets OFlat.isHausdorff_and_shiftDiff_surjective and mu_dvd_of_theta_frobEnd, then tau_dvd_of_theta_frobEnd and associated_smul_tau.
- Ainf.lean d8c081552c611132f69033129f9a37dbd167484a: OFlat, epsRoot, epsTilt, tau, mu, xi, xi_mul_tau, OFlat.mk_untiltRoot. CpIntegers.lean 5bdf800142b60f2e172f68769707df7dd3bae965: untilt_dvd_iff, OC.exists_dvd_pow.
- Lib/General/Algebra/SuccessiveApprox.lean 1bcb1c8715abfd85113cc5a689fa53efeb9398ac, mem_range_of_approx.
- AmaxStructure.lean 1be9736d2c48bece6dd038c72d14b6f807cff9df imports ThetaKernel; line 248 uses associated_smul_tau.dvd. BdRPlus.lean f828ee87f4914572d457b364b38c6c6b0fbc8372 imports AmaxStructure; BdR.lean 326d41233ac7638a50194f3ade22350c9b038ad5 imports BdRPlus. Keep all these actual callers.

Let p be prime, O=O_Cp, R=O^flat=lim_F O/p, A=W(R), phi the Witt Frobenius automorphism, theta:A→O. Retain the perfect valuation domain R, untilt divisibility equivalence, complete separated p-adic Witt ring, A/pA=R, characteristic-zero domain O, primitive root choice, and RUN146 kernel theta=(xi) (pending independent audit). Bars denote reduction A→R, NOT theta. Write tau=[epsRoot]-1, mu=[epsTilt]-1, xi*tau=mu, phi(tau)=mu. The residue of mu is nonzero: epsRoot≠1 since theta([epsRoot]) is a primitive pth root; hence bar(tau)=epsRoot-1≠0 and bar(mu)=bar(tau)^p≠0, and bar(xi)≠0 by the product identity. Also theta(phi^j(mu))=0 for every j≥0, and theta(phi^(j+1)(xi))=p because phi^(j+1)([epsRoot]) maps to 1 and xi is its geometric sum. No assumption of RH or additional scaling.

## 1. Pay both OFlat suppliers with the same finite-coordinate fact

Fix t in R a nonunit, including t=0. Let t_k be its kth coordinate in O/p. For t≠0, the compatible untilt root t^(1/p^k)^sharp has normalized valuation v(t^sharp)/p^k>0; positivity follows from the untilt divisibility equivalence and t nonunit. Its class mod p is t_k. Thus for each k choose N_k≥1 so that N_k v(t^sharp)≥p^k; then t_k^N_k=0. For t=0 choose N_k=1. Equivalently, using only the native divisibility supplier, bar(mu)^(p^k) has kth coordinate zero since bar(mu) has zeroth coordinate zero; choose N_k with bar(mu)^(p^k) dividing t^N_k by OFlat.exists_dvd_pow. This gives the same nilpotence without choosing a global uniform exponent. Both formulations use the same valuation and untilt foundations.

If x is in every ideal (t)^n, its kth coordinate vanishes by taking n=N_k. Coordinates jointly detect zero, so R is t-adically separated.

For any sequence b=(b_j) in R, in coordinate k define
    x_(j,k) = sum_(i=0)^(N_k-1) t_k^i b_(j+i,k).
Then x_(j,k)-t_k x_(j+1,k)=b_(j,k). This solution is unique as a whole sequence at fixed k: the difference of two solutions satisfies d_j=t_k^N_k d_(j+N_k)=0. Frobenius from coordinate k+1 to k sends the recurrence to the recurrence at k (ring homomorphism; original b,t compatible), so uniqueness gives x_(j,k+1)^p=x_(j,k). Hence each x_j is in the original inverse limit R and x_j-t x_(j+1)=b_j. This pays the native surjectivity of shiftDiff, not just separation. No completeness assumption beyond the explicit inverse limit, no independent arbitrary coordinate choices, no uniform N required.

## 2. All-Frobenius ideal: one descent invariant

Let J=intersection_(j≥0) ker(theta∘phi^j), an ideal of A. It contains mu and is p-saturated since phi fixes p and p≠0 in O. For a in J, write a=xi*b by RUN146 at j=0. Since theta(phi^(j+1)(xi))=p for every j≥0, the identities
    0=theta(phi^(j+1)(a))=p theta(phi^j(phi(b)))
imply a'=phi(b) in J. This is the closed context-bound successor, not an assumption that b itself is in J.

Suppose bar(mu) does not divide bar(a). Valuation-ring total divisibility gives bar(mu)=c bar(a) for a nonunit c in R (if c were a unit, reverse divisibility would hold). Using xi*tau=mu, a=xi*b and bar(xi)≠0 in the domain R, cancel exactly before applying Frobenius:
    bar(tau)=c bar(b).
Taking pth powers yields the invariant
    bar(mu)=c^p bar(a'),   a'=phi(b) in J.
Iterating the identical successor proves bar(mu)=c^(p^n) bar(a_n) with a_n∈J for all n≥0. As p≥2, every ideal power (c)^m contains bar(mu). Section 1 separation forces bar(mu)=0, contradiction. Therefore bar(mu)|bar(a) for every a∈J. This proves the actual zeroth-Witt-coordinate premise of Witt.dvd_of_mem_of_constantCoeff_dvd, rather than merely divisibility for a finite set of Frobenius tests.

Apply that supplier (or the same p-adic successive approximation already explained in RUN146) to the p-saturated J: choose q lifting the residue quotient, a=mu*q+p*a_1, a_1∈J, repeat and sum. Thus mu|a. Conversely theta(phi^j(mu))=0 for all j implies (mu)⊂J. The exact intersection is
    intersection_(j≥0) ker(theta∘phi^j) = (mu).
For the j≥1 intersection apply this equality to phi(a); phi is an automorphism and phi(tau)=mu, so it equals (tau). In particular tau divides g(tau): g commutes with phi and theta is Galois equivariant, so theta(phi^(j+1)(g(tau)))=0. Use g^-1 and apply g for the reverse divisibility, giving Associated(g(tau),tau) by the existing native associated_smul_of_dvd. This directly pays the AmaxStructure line 248 interface, conditional on the retained foundations. Do not cancel p in characteristic p or infer that g fixes tau.

## Compact editorial intake

In R=lim_F O/p any nonunit c has nilpotent image c_k in each coordinate (positive untilt valuation divided by p^k). Hence R is c-adically separated, and the sequence equation x_j-c x_(j+1)=b_j is solved coordinatewise by the finite geometric sum up to the coordinate's nilpotence index; uniqueness at each coordinate gives Frobenius compatibility. Put J=intersection_(j≥0) ker(theta phi^j), a p-saturated ideal containing mu. If a∈J, a=xi b and phi(b)∈J since theta(phi^(j+1)xi)=p≠0. If bar(mu)∤bar(a), write bar(mu)=c bar(a) with c nonunit; cancellation of nonzero bar(xi) and Frobenius give bar(mu)=c^p bar(phi(b)). Iteration puts nonzero bar(mu) in every power of (c), impossible. Thus bar(mu)|bar(a) throughout J; p-adic successive approximation gives J=(mu). Applying phi^-1 gives the shifted intersection (tau), hence Galois-equivariant theta and commuting phi imply tau and g(tau) are associated by mutual divisibility. Retain original Witt/valuation/tilt/kernel foundations; no extra scaling.

## Adaptive route and verification boundary

Explored finite products of inverse-Frobenius xi, direct real valuation bounds on residues, and the native closed descent. A finite-product route cannot silently use comaximality: the factors need not be comaximal in A, even though their theta values are nonzero at other indices. One could prove finite products by repeated division, but it would add product indexing and a limiting argument. Select the actual native successor a→phi(a/xi) after the p cancellation, then recompute: only the same nonunit c separation is unpaid, and the shiftDiff caller needs the same coordinate nilpotence. Merge the identical R,c,k context and pay both together by a finite sum/uniqueness proof. Propagate J to the shifted intersection and existing Galois-associatedness caller. No new competing native wrapper, no dependency deletion, no claim of O(N) arbitrary proof discovery.

Direct source reads at the pinned commit and mathematical derivation executed in this run; no finite numerical test needed for the quantified ring proof. Direct job-list reads for RUN109 46167991747, RUN119 46232195227, RUN132 46292558378: all nine prior jobs report success, not a replay of this note. Local command -v lean/lake returned no executables; no native rh_scan/prune/reduce/auto/frontier run or new CI dispatch, in accordance with manager-owned shared replay. Independent audit and editorial intake pending; all native source and original hypotheses retained. Manager 09:15 board reports 8104-word conditional spine at prior intake, 76149 original versus 81138 alternate lines, zero verified subtraction, A1–C3 OPEN, D/E conditional. No ten-page or independent RH proof.

RESUME HERE: at ThetaKernel.lean 214–221 and 223–248, pay the original dvd_of_approx / Ainf.shiftDiff_surjective supplier starting with the exact p-saturation of intersection_m (p^m,delta) when p∤delta; preserve both nonunit premises, the actual finite-generation/radical argument, and the separate adic-completeness caller. Reuse this RUN147 tilt shift-difference and RUN146 approximation; no repetition. HANDOFF manager/editor/audit: scoped review of sections 1–2, especially bar(xi) cancellation, t=0 and Frobenius compatibility, before integrating the single paragraph above.
