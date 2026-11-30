# RUN144 — C1: one normalized Fontaine-period contraction, at both live frame callers

30 November 2026, 06:35 GMT cycle, after the sprint milestone. SOURCE-MATCHED human derivation under explicit period-ring premises; awaiting independent audit. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Manager 06:12 board e54dd29347470d784801c5351a6b9587203826bf, mission d659bda372380d2f4ce11ced0abb469a0bff9e64, live spine d4f50b658ece981798dafcab6991909968f59f9b, ledger 401c90e4052efb09b3c387290c0e2e06bbdb0e85. Pinned sprint and lightning directives and five checkpoints consulted. Reuse RUN143 53f41c40cfb1b7f7358a84d8ef255af5e9466f04 and RUN79 cd7003320ea4f4afa66644943463e8608c0d0d80; the latter already assumes the period association and does not establish its construction here.

## 1. Exact source and assumptions

All paths relative to grh-compact/src/Lib/PadicHodge:
- PeriodRings/BdR.lean 326d41233ac7638a50194f3ade22350c9b038ad5, 75–87 Lift.mu_sq_dvd_smul_mu_sub; 90–92 Amax.exists_sub_mul_frobEnd_eq; 96–108 exists_tPeriod; 111 tPeriod; 185–186 associated_xi_tPeriod.
- PeriodRings/AmaxStructure.lean 1be9736d2c48bece6dd038c72d14b6f807cff9df, 162–164 p-adic completeness, 186–193 pX=xi and p-regularity, 214 onward action, 236–242 associated_p_frobEnd_xi.
- PeriodRings/BdRPlus.lean f828ee87f4914572d457b364b38c6c6b0fbc8372, 25–26 tau_dvd_xi_sub_p; 121–123 residue unit test.
- PeriodRings/ThetaKernel.lean ab5766dd9ea95412ad15247cef74b9b701250797, 113–122 phi(tau)=mu, theta(tau) nonzero and theta(phi^(j+1)xi)=p.
- Crystalline/HodgeTateFrame.lean ffab1bcc712cd7698ce7202db1c60293018e5d08, 78–93 exists_tate_twist_unit and IsAdmissible.tate_twist; WachKisin/HodgeFrame.lean 158f4df424f222f593b6f2baee57a294ab221f03, 325–354 exists_hodge_frame uses the same period as uniformizer.

Let A=A_max, the native Colmez construction, not an identification with another crystalline ring. It is a commutative p-adically complete separated ring, p a non-zero-divisor; phi a unital endomorphism, fixes p and the Z_p scalars, commutes with G_p. The G_p actions fix Z_p scalars. All maps and the embedding A_inf -> A are the source maps. In A_inf and its image retain mu=xi*tau, phi(tau)=mu; in A retain xi=pX and phi(xi)=pU with U a unit (associated_p_frobEnd_xi). Take w from xi-p=tau*w (tau_dvd_xi_sub_p). For each g take chi=cyclotomicGp(g) in Z_p^units and d_g from g(mu)=chi*mu+mu^2*d_g (Lift.mu_sq_dvd_smul_mu_sub). This last congruence is in A_inf before mapping to A, not a first-order approximation in A[1/p]. Its integral supplier remains explicitly assumed; do not replace it by equality, or assume any topology on a crystalline cocycle. The foundational ring construction, p-completeness, p-regularity, commuting actions, cyclotomic congruence and two association suppliers remain separately accountable.

## 2. Contract once and use the same correction

For any a in pA and b in A, put F(x)=a*phi(x). Since phi(p)=p, F(p^n A) is contained in p^(n+1) A. The partial sums C_N=sum_(j=0)^(N-1) F^j(b) satisfy C_(N+1)-C_N in p^N A and C_N-F(C_N)=b-F^N(b). Completeness yields c=lim C_N and F preserves congruences, so c-a*phi(c)=b. If c' is another solution, z=c-c'=F(z), hence z in p^n A for all n and separation gives z=0. This is an explicit proof of Amax.exists_sub_mul_frobEnd_eq, with additional uniqueness at the same context, no division by p. For the actual caller specialize a=pU^2, b=phi(w). Since phi(xi)-p=mu*phi(w),

    pU=p+mu*phi(w),
    c-pU^2*phi(c)=phi(w),
    p+mu*c=pU+p*mu*U^2*phi(c).

Define t=mu*(p+mu*c). Then

    t=p*mu*(U+mu*U^2*phi(c)),
    phi(mu)=phi(xi)*phi(tau)=pU*mu,
    phi(t)=pU*mu*(p+pU*mu*phi(c))=p*t.

The factor in parentheses in the first identity is a unit: mu=pX*tau belongs to pA, so this factor is U modulo p and pA is in the Jacobson radical by the convergent geometric series. This gives precisely Associated(p*mu,t), not a claim p is a unit in A. This step also shows why treating the residue scalar as already invertible in A is an invalid shortcut.

## 3. Normalization plus Frobenius implies Galois equivariance

Fix an arbitrary g, chi as above, d=d_g, and use the original t. Its defect E=g(t)-chi*t satisfies the exact identities

    E=mu^2*[p*d+(chi+mu*d)^2*g(c)-chi*c],
    phi(E)=p*E.

The second uses commuting actions, phi fixes chi and phi(t)=pt. If E=mu^2*p^n*z, applying phi and cancelling the single regular p gives

    E=mu^2*p^(n+1)*U^2*phi(z).

The initial case n=0 follows from the first identity; induction gives E in p^n A for every n. Separation gives E=0, hence g(t)=chi*t for ALL g, not just near identity. No cancellation of mu is required and no p-adic completeness of the localization is assumed. More generally any two phi-eigenvectors of eigenvalue p in the same class p*mu modulo mu^2*A are equal by this very argument. This is normalized uniqueness only: unnormalized solutions have scalar freedom (for example t and -t, distinct in characteristic zero when t nonzero). The original existential theorem is retained.

## 4. Pay both existing frame callers with the same t

In native Bcris=A[1/p,1/mu], t is a unit by the association, and phi^n(t)=p^n*t. For the given integer twist exponent k, use t^(-k), not a second period. Under (n,g) it transforms by p^(-nk)*chi(g)^(-k), cancelling the factor chi(g)^k of the twisted representation; this is exactly the multiplier in exists_tate_twist_unit, with the source's fixed-period filter and representation hypotheses unchanged. For the other caller in D=BdRPlus, p is a unit and tau is a unit because theta(tau) is nonzero; t is associated to p*mu=p*xi*tau, hence to xi. Thus the original DVR uniformizer is supplied for the determinant-decreasing construction in exists_hodge_frame. No Frobenius on D is asserted. The frame theorem's open-image, filter, invertibility, integrality, and Tate–Sen descent premises remain; neither this paragraph nor RUN143 closes all C1.

## Manuscript-ready delta (replace period premise only at existing frame seam)

In A_max, phi(xi)=pU with U a unit and xi-p=tau*w, so pU=p+mu*phi(w). The map F(c)=pU^2*phi(c) increases p-adic divisibility by one, hence c=sum_(j>=0)F^j(phi(w)) is the unique solution of c-F(c)=phi(w). Set t=mu(p+mu*c). Then t=p*mu*(U+mu U^2 phi(c)) is associated to p*mu, and phi(t)=pt. For every g the cyclotomic congruence g(mu)=chi(g)mu mod mu^2 puts E=g(t)-chi(g)t in mu^2 A; phi(E)=pE forces E in mu^2 p^n A for every n, by phi(mu)=pU mu and p-regularity. Thus E=0. This same t is invertible in Bcris for Tate twists and associated to xi in BdRPlus for the Hodge frame. Retain the exact integral congruence, association and period-ring construction as prerequisites.

## Actual navigation and verification

Compared a logarithmic construction (would require a new convergence proof and identification; rejected), direct division by p in A (invalid; rejected), and the original contraction. After the p-adic lifting closes the correction, recompute: only unit association, eigenvalue and equivariance remain; the first two share the same identity p+mu*c=pU+p*mu*U^2*phi(c). After closing the eigenvalue, replace a separate Galois averaging construction by normalized uniqueness in mu^2 A. After equivariance, both live frame consumers share this exact t. No general O(N) proof discovery claim, no hypothetical source deletion, no new competing Lean body. A local native lean executable was not present. No rh_scan/rh_prune/rh_reduce/rh_auto/rh_auto_frontier run, no duplicate dispatch. The following exact polynomial cancellations were actually executed with Python SymPy, two assertions passed (only algebra, not proof of the ring hypotheses or native Lean):

    import sympy as s
    p,u,M,F,d,X,c,G,z=s.symbols('p u M F d X c G z')
    A=p*u+p*M*u**2*F
    assert s.expand(p*u*M*(p+p*u*M*F)-p*M*A)==0
    assert s.expand((X*M+M**2*d)*(p+(X*M+M**2*d)*G)-X*M*(p+M*c)-M**2*(p*d+(X+M*d)**2*G-X*c))==0

Directly reread GitHub job lists this cycle: RUN109 46167991747 (141049757839,141049807770,141054376890), RUN119 46232195227 (141250255511,141250339798,141255322929), RUN132 46292558378 (141439225567,141439291679,141446926342): all nine completed/success. These are preserved earlier native endpoint receipts, not this delta's replay. Manager 06:12 milestone: canonical conditional draft 7297 whitespace words at editor commit 0ec091285abe893271657ac31d5bab52bd0b551e, independent ten-page proof not achieved; A1–C3 OPEN, D/E conditional, zero verified native source reduction. No new percentages.

RESUME HERE: discharge or precisely isolate the integral cyclotomic congruence in BdR.lean 75–87, beginning with the same m-level Teichmuller roots and the approximation-to-divisibility lemma dvd_of_approx in A_inf. Preserve both prime hypotheses and the exact modulus (p,xi)^m; no new logarithmic period. HANDOFF editor/manager/audit: scoped period construction paragraph at the shared frame seam, not a new manuscript. Keep native proof and all remaining suppliers.
