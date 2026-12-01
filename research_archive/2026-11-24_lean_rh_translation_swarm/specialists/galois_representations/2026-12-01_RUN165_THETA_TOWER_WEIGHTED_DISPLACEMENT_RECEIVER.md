# RUN165 — fixed-moment displacement estimate at the theta-tower receiver
1 December 2026. Source-matched human derivation, independent audit pending. Compact lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Manager 03:12 board explicitly assigns this lane KernelDecay:74–88 and DescentsVanishPlanes:80–109. RUN164 279a2f674c49849de6a45a024a5621bd94a7dba7 remains the exact Hecke receiver. Do not duplicate Rallis doubling or the independent rank-margin audit.

## 1. One analytic supplier: small displacements force weighted decay
Use the original Fock model on C^I with finite I, signs epsilon, sup norm and Gaussian v0(x)=exp(-sum |x_i|^2/2). Write R(y)=realHeisOp y, beta the native unit-modulus alternating bicharacter, and m_j(v)=integral (1+||x||)^j |v(x)| dx/pi^|I|. The actual reproducing formula (Model:201–204) and shift bound (MixedFockModel:34–47) give, for bounded lambda,
    |lambda(v)| <= M m_j(v), where M=sup_z |lambda(R(z)v0)|/(1+||z||)^j,
    m_j(R(z)u) <= (1+||z||)^j m_j(u).
M is finite since R(z) is isometric in the model's norm. For t>=0 assume when t<1 that |lambda(u)|<=B whenever every shift ||y||<=t satisfies |lambda(u-R(y)u)|<=B. This is exactly FockHarmonicCoeff:17–21, not pointwise cancellation or differentiability of lambda.

For ||y||<=t and w=y*conj(z) coordinatewise, the Weyl relation gives
    R(z)v0-R(y)R(z)v0 = R(z)[v0-beta(w,1)^2 R(y)v0].
The sign is beta(y,z)^2=beta(w,1)^2 in the pinned convention. The bracket tends to zero in m_j as (y,w)->0. Indeed Model:129 gives R(y)v0(x)=beta(y,x)v0(x-y); for ||y||_2<=1 its modulus is <= exp(1/2) exp(-||x||_2^2/4) by ||x-y||_2^2 >= ||x||_2^2/2-||y||_2^2. Multiply by the fixed polynomial weight and use dominated convergence; beta(w,1)^2 tends to 1. Choose integer b>=1 so m_j(bracket)<=1/2 whenever max(||y||,||w||)<=1/b. This b depends on j and the fixed model, not lambda,t,z or the input v.

If t(1+||z||)<1/b, then t<1 and the shift premise gives |lambda(R(z)v0)| <= M(1+||z||)^j/2. Otherwise the isometry bound gives |lambda(R(z)v0)|/(1+||z||)^j <= ||lambda|| ||v0|| (bt)^j. Taking the supremum yields M<=max(M/2,||lambda|| ||v0|| (bt)^j). Thus M<=||lambda|| ||v0|| b^j t^j (including j=0, 0^0=1). For finite m_j(v) the result is
    |lambda(v)| <= C_j ||lambda|| t^j m_j(v).
No extra moment of the variable input v, no attainment of a maximum, and no repeated differencing. This pays the actual Fock supplier by Gaussian domination and a scalar halving argument under its original model/reproducing premises.

## 2. At KernelDecay:80–132: one displacement, both original alternatives
Fix the original S,T,a,b, conjugate-disjoint P, Schwartz–Bruhat Psi and f0 in finitePart. Write f*=name(P,Psi)f0 and J(v)=integrated(v,f*) (fixed bounded linear map); L=ell composed with pairWeil(g,h) and lambda=L J. Let j=N+A. The native hypotheses give finite m_j(v), rho>=1, H>0, ||L||<=|Y|(rho H)^A. Finite-part stability (name_mem_finitePart and local constancy) and compact standard lattice give a fixed positive integer M with translations by M alpha^{-1} stdLattice fixing f*. Choose the fixed fundamental-domain radius R>0 for E in its adeles, with finite coordinates integral, and put
    D=max(2, 2 M R card(p) card(q) |Z| ||scaleIdele_infty^{-1}||),
    t=D rho/H.
All fixed coordinate conventions are those in KernelDecay:117–132. If t<1, then H>2, so the original short-column hypothesis supplies d,c with lattice radii x,y, xy<=2Z rho/H, one isotropic Gram, and the rational invariance. Put K=d' tensor (c'^* stdForm)^T with d'=T.coordMatrix(h,d), c'=S.coordMatrix(g,c). Isotropy makes the corresponding Heisenberg action additive (no central phase; lines 101–104). Rational invariance transported by pairWeil gives L(Rho(K(z+r))f)=L(Rho(Kz)f) for rational r (105–108).

For each z, take a rational a so z+a=M u with u in the bounded fundamental box coordinatewise, using M invertible in the adeles. This is replacement in the value of L, not equality of the original operators. Finite integrality of d',c' and u puts the finite component of K M u in M alpha^{-1} stdLattice; it fixes f*. The real-coordinate bound is precisely the sum over the p*q pairs at 125–131:
    ||realCoord(K M u)|| <= 2 M R card(p) card(q) |Z| ||scaleIdele_infty^{-1}|| rho/H <= t.
Thus rho_integrated_realCoord gives L(Rho(Kz)J(v))=lambda(R(realCoord(K M u))v), with no residual central phase or change of f*. The same representative works for the difference.

- In the first (full-support nonvanishing) alternative of 85–86, average L(Rho(Kz)f) over the rational vector quotient of volume one. Continuity and periodicity make this a bounded invariant functional; name_eq_zero_of_invariant at 60–72 makes its value on J(v) zero using integrated_name. Consequently lambda(v) equals the quotient mean of the difference lambda(v)-L(Rho(Kz)J(v)), so a bound B for every difference bounds |lambda(v)|.
- In the second alternative, the stipulated difference domination in 86–87 gives the identical conclusion directly. Both branches merge only for this same L,J, K and t. For t>=1 no short vector is needed.

Apply section 1 at j=N+A with ||lambda||<=||J|| |Y|(rho H)^A. The exact cancellation, rather than an additional analytic growth argument, is
    (rho H)^A (D rho/H)^(N+A) H^N = D^(N+A) rho^(N+2A).
It proves the source conclusion with C=C_(N+A)||J|| |Y| D^(N+A). Retain the original finite-part, support alternative or difference premise, rational covariance, isotropy, short-column radii and fundamental-domain/stabilizer suppliers. Constants may depend on the fixed datum and j but not v,g,h,ell,rho,H. No uniformity in the varying datum is asserted.

## 3. Actual caller (replace the unpaid majorant sentence of RUN164)
At DescentsVanishPlanes:80–109 fix the integrated polynomial P and finite datum y (not a varying family); set ell=theta-theta composed with zeroTerm on the native one-plane stage. Its quotient mean gives the difference bound (81–83). For each g with H=height(g)>2, a short isotropic vector and rational Witt transport gamma align it with the adapted stage. For g'=ratEmbed(gamma) g, use the SAME H by rational height invariance, and the short basis on V from u(h); V is definite, so height(h)=1. Covariance, rational theta invariance and the same moderate growth constants give ||L f||<= (C0+C0)||f|| H^A; the source second alternative follows from cov and zeroTerm_rho_kAdelic, with the actual change of variable Y^{-1} V.x V.dualFrame^{-1} vecToMat(b) at 100–104. Therefore choose N=0,rho=1 and fixed polynomial moment m_A(v_P)<infinity. The displacement estimate gives
    |(theta-theta zeroTerm)(pairWeil(g',h) integrated(v_P,f*))| <= C m_A(v_P)
uniformly in g,h. Multiplication by bounded automorphic Y gives the native integrable majorant on V's quotient (definite group, finite quotient measure); induction kills the integrated zero term and rational invariance identifies the original lift, giving a uniform bound for F. Apply RUN164's strict Hecke coefficient contraction, including its rank-equality edge and separate p=0 case. This pays the analytic estimate inside the original caller, conditional on the retained source geometry, period/quotient integration and covariance; it does not independently establish those suppliers or all comparison-form hypotheses.

## Navigation / audit
Backtrack from moderate growth alone (H^A remains) and from repeatedly differentiating a general Fock input (would change the moment premise). The source-matched Gaussian difference/halving route pays the single Fock moment supplier. Recompute: the two original adelic alternatives now meet in exactly one difference-domination interface; rational transport and fixed finite stabilizer reduce it to one real displacement bound. Cancel H before taking the global bound. The first still-unpaid local input for independent reconstruction is the precise zeroTerm_rho_kAdelic + rational covariance receiver used at DescentsVanishPlanes:98–104, plus its adapted splitting premises; do not treat it as proved by the analytic estimate. No global dependency retirement or native overlay.

Direct pinned full source reads and blob IDs:
- Lib/Weil/DualPair/KernelDecay.lean:57–132 591247fdbe42900da1ac55c3c9d2ff733f235804
- New/SiegelWeil/DescentsVanishPlanes.lean:80–109 837e8a95ebb14d58a1e379cbba0426fc79b652b3
- Lib/Weil/Fock/FockHarmonicCoeff.lean:17–39 a2d4e8450b0f5daea826885ad4ec55ddbc3bf076
- Lib/Weil/Fock/MixedFockModel.lean:21–56 a2617ad4e9dd8d0a5fc48f535464511e658bdf91
- Lib/General/LinearAlgebra/HuaIntegral.lean:22–30 d62ceebe4b3b49aae6bc6eb3d247280abbbd8a37
- Lib/Weil/Construction/Model.lean:129,201–204 714d037c13a76e24c2ea54b2237a37dbe08996ad
- Lib/Weil/Construction/Projections.lean:40–51 7a187f8be18a00b889082b56818393f20a7f88e4
- Lib/Weil/MixedModel/Names.lean:30–33,94–99 7dc9e83b6974266a3ed74a0ab24b47ec63a3e953
- Lib/Adelic/Adeles/RationalPoints.lean:102–108 aebdd974ccdf94b1d9b9ea4ead153261ee1717cd
- Lib/Adelic/Adeles/AdeleTopology.lean:87–93 4ef9cd90918e4a0bae2e3d42e99c29cad9da8aa2
FinitePart local-constancy located by connector search (blob 174ee272107a50267fcde8c0ea06aa73f5572fe5); the actual stabilizer construction is directly read at KernelDecay:89–92. Both mission pins, current mission, spine, ledger, manager board, swarm/handoff/lanes, five URT checkpoint files fetched. Historical RUN109 46167991747 jobs 141049757839,141049807770,141054376890 directly reread completed success. No fresh Lean compilation, rh_scan/prune/reduce/auto/frontier execution, graph propagation benchmark, or numerical test claimed; finite regression cannot establish analytic uniformity. Native zero-line subtraction unchanged; independent audit pending. Manager's canonical count at intake 12644 whitespace words; no spine/ledger modification by specialist.

RESUME HERE: independently audit sections 1–3, especially the Weyl phase, fixed M and exact adelic-to-real displacement normalization at KernelDecay:117–132; then source-match zeroTerm_rho_kAdelic at DescentsVanishPlanes:98–104 under original adapted splitting and covariance. HANDOFF manager/editor/formal audit; use section 3 at the existing RUN164 unpaid majorant, not a competing manuscript or native wrapper.
