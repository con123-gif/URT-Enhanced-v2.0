# RUN146 — C1 Fontaine kernel generator at the existing period caller

30 November 2026, post-sprint. **Human source-matched derivation; scoped independent audit pending.** Manager board 08:13 GMT assigns ThetaKernel.lean 91–105, 131–163; this is the exact unpaid premise of RUN145, not a competing construction. Read live mission d659bda372380d2f4ce11ced0abb469a0bff9e64, spine 842763faa7d9a010adacc644c85cb5e3cfa9e311, ledger 9f29b598133c1956099b0faead5f725a5fa77962, manager board, five URT checkpoints and previous RUN145 commit 13cc722081cc758dcc8e7e1abad38c658aa60679. Credit Alpöge, Sernau, Claude and collaborators for the source; this is classical period-ring mathematics, not a new theorem of RH.

## Exact setting and sources

Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src. Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
- Lib/PadicHodge/PeriodRings/Ainf.lean d8c081552c611132f69033129f9a37dbd167484a, 26–46, 65–96, 151–153.
- Lib/PadicHodge/PeriodRings/ThetaKernel.lean ab5766dd9ea95412ad15247cef74b9b701250797, 18–28, 44–57, 91–94, 108–138, 150–160. Actual target theta_eq_zero_iff_xi_dvd; actual residue supplier associated_p_xi_sub_teichmuller.
- Lib/PadicHodge/PeriodRings/CpIntegers.lean 5bdf800142b60f2e172f68769707df7dd3bae965, 38–71; untilt_dvd_iff.
- Lib/General/Algebra/SuccessiveApprox.lean 1bcb1c8715abfd85113cc5a689fa53efeb9398ac, mem_range_of_approx.
- Pinned Mathlib Mathlib/RingTheory/Perfectoid/Untilt.lean b2561417272ae2afdccd98d35fc687f3fefa9b31, 49–77, and FontaineTheta.lean b66a2b6d7ccd3afa4f9151c89ebd601d075ef1ff, 166–184, read directly. These are named existing foundations, not new formal checks.

Let p be any prime including 2, O=O_Cp, R=O^flat, A=W(R), k=R/m_R. O is the p-adically complete valuation ring in C_p, a characteristic-zero domain. R is the original perfect characteristic-p valuation domain. Retain the standard Witt facts: A is p-adically complete and separated, A/pA=R by zeroth coordinate, Teichmuller lifts multiplicative, a Witt vector is a unit iff its zeroth coordinate is a unit. The residue field k is perfect: Frobenius is surjective by lifting in R and injective since k is a field. Thus p is a nonzerodivisor in W(k). Retain the ring map theta:A→O and theta([x])=x^sharp. No use of the desired kernel equality in these inputs.

## 1. Exact primitive residue payment

Put e=epsRoot, E=[e], tau=E-1, mu=E^p-1, xi=sum_{i=0}^{p-1} E^i. By the original primitive-root choice theta(E)=zeta with zeta primitive of order p, and theta(E^p)=1. Consequently theta(tau)=zeta-1≠0, theta(mu)=0, and xi*tau=mu. As O is a domain, theta(xi)=0. Equivalently the geometric sum at zeta vanishes.

Let rho=W(R→k). Since phi(tau)=mu, the ring map theta∘phi takes tau to 0, so tau is not a unit. Its zeroth coordinate e-1 is therefore in m_R; hence rho(E)=1 and rho(xi)=p. Write c0=xi mod p in R. Its residue in k is zero (the zeroth coordinate of p in W(k) is zero). Therefore rho([c0])=0. Since xi and [c0] have equal zeroth coordinates, choose u in A with xi-[c0]=p*u. Apply rho to obtain exactly

    p*rho(u)=p, hence rho(u)=1 in W(k).

Cancellation is in the characteristic-zero Witt ring, NOT in k and NOT modulo p. Hence the zeroth coordinate of u has residue 1, and u is a unit in A. Applying theta gives

    c0^sharp=-p*theta(u), with theta(u) a unit in O.

In particular (c0^sharp)=(p) as ideals of O; this is stronger than the needed divisibility c0^sharp | p. No division by tau in A, no use of ker(theta)=(xi), no assumed convergence of a binomial expansion. Includes p=2 without a separate cyclotomic valuation argument.

## 2. Transfer to the exact kernel

For completeness the existing untilt divisibility interface can be seen directly in this particular O. For x,y in R set x_n=(phi_R^{-n}x)^sharp and y_n similarly. These satisfy x_n^(p^n)=x^sharp, x_(n+1)^p=x_n, and x_n mod p is the nth pretilt coordinate by pinned Untilt and Ainf.mk_untiltRoot. If x^sharp=0 all x_n=0 by the domain property, so x=0; if also x^sharp divides y^sharp, y=0 and x|y. Otherwise all x_n≠0. If x^sharp|y^sharp, the norm inequality gives |y_n/x_n|^(p^n)=|y^sharp/x^sharp|≤1, so z_n=y_n/x_n belongs to O and z_(n+1)^p=z_n. Their residues form an element z of the same inverse limit R. Coordinatewise x*z=y. The reverse implication is multiplicativity of sharp. This uses no additivity of sharp and no choice of unrelated roots; the inverse Frobenius is on R.

Now for every a in K=ker theta, put a0=a mod p. Since a-[a0] lies in pA, theta(a)=0 implies a0^sharp∈pO directly (the pinned mk_fontaineTheta also supplies this). By §1 c0^sharp divides a0^sharp. The above transfer gives c0|a0 in R. Choose b0 in A lifting a0/c0, meaning choose any quotient in R and take its Teichmuller lift. Then a-xi*b0=p*a1. Applying theta and using p≠0 in O and theta(xi)=0 shows a1∈K. This is the original p-saturation premise.

Iterate with the same xi: a_j=xi*b_j+p*a_(j+1), all a_j∈K. The partial sums B_N=sum_{j=0}^{N-1} p^j*b_j satisfy

    a=xi*B_N+p^N*a_N.

They form a p-adic Cauchy sequence in A and converge to B. The remainder is in p^N A, so separatedness implies a=xi*B. The converse follows from theta(xi)=0. This proves the precise target theta(a)=0 iff xi|a for every a in the original A, under the cited foundations. It also spells out the general native Witt.dvd_of_mem_of_constantCoeff_dvd argument; no new general helper is needed. The same xi pays RUN145 and all existing period callers.

## Manuscript-ready delta (replace the unpaid kernel premise at RUN145)

For E=[epsRoot], theta(E) is a primitive pth root, hence theta(xi)=0 for xi=1+E+...+E^(p-1). Since theta(phi(E-1))=0, E-1 is not a unit. Reduction rho to Witt vectors of the tilt residue field gives rho(E)=1. With c0=xi mod p write xi-[c0]=pu. Then rho(xi)=p and rho([c0])=0, so p rho(u)=p, hence rho(u)=1 and u is a unit. Applying theta yields c0^sharp=-p theta(u), a generator of (p) in O. For a in ker theta, a0^sharp belongs to pO, so c0|a0 in the tilt by the untilt divisibility equivalence (compatible inverse-Frobenius roots and their ratios in O). Thus a=xi*b+pa' with a' again in ker theta. Iteration and p-adic completeness give xi|a; the reverse follows from theta(xi)=0. Retain the original Witt, untilt and primitive-root foundations.

## Adaptive navigation, evidence and boundaries

Explored direct valuation of (e-1)^sharp via the primitive root, Witt-residue route, and general ideal closure. Rejected the tempting argument that sharp is additive or that a congruence modulo p determines valuation at p=2 (two lifts congruent mod p can have valuations 1 and 2, e.g. p and p²). Select actual Witt-residue route because it preserves the existing caller and works uniformly. After rho(E)=1, resistance drops to the unit test on u; after theta(u) unit, only tilt transfer and p-saturation remain. Merge identical A,xi,c0 contexts and propagate the now supplied kernel interface to RUN145. The general approximation is already native; do not claim a source cut or independent discovery. Retain the original generic helper and all native bodies. No evidence for general O(N) proof search.

Verification this run: direct pinned source reads, exact human derivation, and direct GitHub job-list reads of RUN109 46167991747, RUN119 46232195227, RUN132 46292558378, all 9 jobs completed/success. These are accepted previous jobs, not this lemma's new replay. Local command -v lean and lake returned no executables. No fresh native build approved by manager, no rh_scan/prune/reduce/auto/frontier execution, no numerical regression (not a finite problem), no claimed new kernel PASS or dependency retirement. Independent audit and editorial intake pending. The manager 08:13 ledger reports A1–C3 OPEN, D/E conditional, 8016-word conditional draft; original 76149 vs alternate 81138 code lines, zero verified subtraction; ten-page proof not achieved.

RESUME HERE: at ThetaKernel.lean 164 onward, trace the actual OFlat.isHausdorff_and_shiftDiff_surjective / mu_dvd_of_theta_frobEnd supplier, first establish the exact all-Frobenius divisibility intersection under the just-paid xi kernel and original valuation/separation premises. Do not repeat xi kernel or RUN145. HANDOFF manager/editor/audit: replace the explicit unpaid kernel premise with the single scoped paragraph above after review; retain all named foundations and accepted native evidence.
