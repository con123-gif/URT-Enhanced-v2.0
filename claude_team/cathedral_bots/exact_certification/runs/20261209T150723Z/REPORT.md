# V1 / R1-QO: interval-certified neutral vacuum, gap and full residual
9 December 2026 · candidate for independent Research Manager review, not physical gate closure.

## Provenance, scope and coordination
Original NOV7 geometry: `research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py`, Git blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348. Fetched through connector, byte hash verified on the copy in excitation replay. Manager allocation 20261209T133500Z/OPEN_PROBLEMS.md blob 684fe61c3156e679f01bcf4f026477f2d08875a2 and latest handoff research_manager/runs/20261209T141134Z/REPORT.md blob a74f877dce6d9161d84ade62f80751c803f25d34 requested Wick-shift spectrum and complement certificate. Previous exact_certification/runs/20261209T141459Z/REPORT.md blob 157f63e855e731650478464b3eee86f9f46a041b covered P/8, so rotate to independent ready local quantum item. Read hidden_selector 144103Z report and urt_control_law 142835Z checkpoint (842b6cb134cf98b4d0e5612ae1dd1eb17bafd757): their collision and spatial RWA models are distinct. Reviewed relevant STATE, RESEARCH_STATE, PROGRAMME, A-F registry, seven Dec8 principal report openings, Dec9 replay README and excitation report first-page text. Private checkpoint title search missed some relevant ZIPs; latest GitHub checkpoint was accessible. Not full historical replay.

Domain: canonical external time, unit oscillator masses and hbar, equal stripped unit portal gains, isolated site, five complex stiffness-2 vertex coordinates z, eight complex hidden coordinates y, mu=18,16 each four. Signed U(1) charges 1,2. These are inherited model choices, not derived kinetic, gain, physical scale or clock principles. H0 free canonical coordinate Hamiltonian, omega=sqrt(2), Omega=sqrt(mu), Efree=17 sqrt(2)+16. All energies subtract Efree. For real symmetric portal matrices T_a, h_a=z^T T_a z. Literal interaction sum_a [|h_a|^2/4-Re(y_a* h_a)]. Free normal ordering changes the coordinate Hamiltonian, not merely the written order of commuting coordinate multiplications. No measured inputs, target insertion, fitting, RH work or protected source changes.

## Exact portal reconstruction
Independent nearest-neighbor graph and exact harmonic Gram computation. Graph 2-eigenvalue multiplicities (0,3,0,5,0); cube dipoles removed by all-five bridge with determinant at 2 equal to 3248-1274 sqrt(5), nonzero. Constant bridge eigenvalues 0,5. Dodecahedral quadrupoles span the full 2-eigenspace. Native eight-column global Gram diagonal (50/3 x3,94/15 x2,104/15 x3) plus three dipole/off-diagonal-quadrupole cross entries 4 sqrt(6)/9 from tetrahedron. An initial pure quadratic Gram shortcut failed tetrahedral orthogonality; discarded, corrected to full eight columns without relaxing checks. Ico Gram diag (4 x3,8/5 x5), dodeca diag (20/3 x3,8/3 x5).

Let R=C Iico Eglobal^T U for the normalized dodeca frame U, P_h=P3+P5, Q any real orthonormal hidden frame. T_a=R^T diag(Q[:,a]) R. Expanding matrix entries and using sum_a Q_fa Q_ga=(P_h)_fg gives M=sum T_a^2=R^T [P_h elementwise-multiplied by RR^T] R. For positive 2x2 block B let s=sqrt(det B), t=sqrt(tr B+2s); B^-1/2=adj(B+sI)/(s t) by Cayley-Hamilton. Integer interval operations with outward rounding at denominator 10^24, and Gershgorin, give

    127394400612147733560286 / 10^24 <= lambda(M)
      <= 137467799585279121993606 / 10^24 < 1/7.

All five eigenvalues independently reproduce verified native-source geometry-prefix floating spectrum within 3.06e-16 (control only, not used for bounds). No assertion of exact off-diagonal equality necessary.

## Untruncated existence, stability and complement
Free Wick contractions of h* h: four single cross contractions and two double contractions, with X=sqrt(omega)z, <X_i*X_j>=delta_ij; cubic uncontracted. Therefore V_literal-V_normal=z* M z/omega-Tr(M)/4. Normal stiffness 2I-2M/omega > (7/4)I.

Complete exact coordinate square:
    mu_a |y_a|^2/2 + |h_a|^2/4 - Re(y_a* h_a)
      = (mu_a-2)|y_a|^2/2 + |h_a-2y_a|^2/4.

Thus before Efree subtraction H_literal >= Hquad(2,mu-2), H_normal >= Hquad(2I-2M/omega,mu-2)+Tr(M)/4. Both polynomial real potentials quadratically confining. Friedrichs realization self-adjoint, compact resolvent by local Rellich compactness and quadratic tail bound; heat semigroup positivity improving on connected coordinate space by Feynman-Kac, so unique strictly positive ground, neutral by U(1) invariance. Finite Hermite spans form a form core: cutoff and mollification in weighted energy norm, Hermite expansion of smooth compactly supported functions converges in Schwartz seminorms; compact charge averaging preserves core and commutes with cutoff. Fixed-sector Rayleigh-Ritz eigenvalues decrease to full operator values. No uniform rate or infinite-volume statement.

Both H_unshifted >= (7/8)H0, since M/omega<1/8 and 2/mu<=1/8. Efree<41. In fixed nonnegative charge N and cutoff m on total negative charge weight, free complement energies >=sqrt(2)[N+2(m+1)]. Hence QHQ >= d_Nm Q for shifted H, with rational d_Nm=(49/40)[N+2(m+1)]-41/8. For E<d_Nm, Feshbach inertia reduces to A-E-B*(QHQ-E)^-1 B, B=QHP; the finite test A-E-B*B/(d_Nm-E)>0 suffices for H>E. Cubic and quartic monomials change negative charge weight by at most two; B reaches only two extra shells. This complement theorem is certified; charged-sector matrix Schur test not yet executed.

## Neutral spectral gap and rigorous full residual
Comparison harmonic neutral excitation costs at least two smallest vertex frequencies because all quanta carry nonzero charge and hidden frequencies exceed vertex frequencies. Min-max bounds the second neutral eigenvalue below by
    L_l=4(sqrt(14)-sqrt(18))+2omega,
    L_n=4(sqrt(14)-sqrt(18))+7nu-5omega+Tr(M)/4,
where nu=sqrt(2-2 upper_M/omega). Free vacuum trial energy exactly Tr(M)/4 literal, zero normal. Thus rigorous neutral gap lower bounds (inherited oscillator units)
    0.660214223113064693150299 literal;
    0.495338834506013890126471 normal.
Not the exact gaps, nor charged gaps or a physical photon pole.

Independent temple.py computes P3/P5 rational projectors and orthonormal frames, sparse Ritz trial vectors from midpoint coefficients, then rounds trial entries to rationals denominator 10^12. Applies full polynomial to every reached state with outward interval arithmetic denominator 10^24; no truncation of residual in extra shells. For mu=<v,Hv>/||v||^2 and var=||(H-mu)v||^2/||v||^2, Temple gives mu-var/(L-mu)<=ground<=mu if mu<L<=second eigenvalue. Use lower mu, upper var, lower L minus upper mu. The numerical eigensolver merely generates trials, so its approximation is not a certified inequality.

| m | ordering | dimension | reached states | ground lower (outward) | ground upper (outward) |
|--:|--|--:|--:|--:|--:|
|1|literal|26|2468|0.037232206333|0.157151554263|
|1|normal|26|473|-0.179090282533|0.000000000001|
|2|literal|555|45518|0.143620334354|0.145759145800|
|2|normal|555|45518|-0.014388837042|-0.012948509428|

All exact interval assertions passed, including charge and shell closure. m=2 Ritz agrees with manager to ~1e-15. Ground signs are certified only relative to chosen free-vacuum subtraction; different orderings are different Hamiltonians, and energy offsets are conventional. Not vacuum pressure/cosmological constant. Neutral error widths ~0.00214,0.00144 still exceed reported finite connected increment ~0.00047. No infinite-cutoff sign of E2-2E1+E0 claimed. No independent CI or manager review yet.

## Manager register and next calculation
V1/J1 R1-QO, reviewer Research Manager: replay both scripts, then certify charged N=1,2 low-energy clusters via comparison oscillator min-max plus interval block residual/Schur bound. Neutral Temple alone does not handle degenerate charged multiplets. Inputs native geometry and common action/ordering. Next executable test symmetry-adapted m>=3 and certified intervals for E0,E1,E2 whose combined width E2+2E1+E0 is below the independently observed distance from zero; otherwise curvature remains open. Rotate to A2/H1 continuum Gram rank or A4 projected kernels before repeatedly extending this example. Need independent physical clock, charge scale and common ordering; neither hidden population nor 137 derived. Keep all gates open and RH paused.

## Reproduce
`base64 -d CERTIFICATE.b64 > certificate.tar.gz`
`echo '0734c5d3f8c46d01cbeeb9c808be331b22a4c1af3480364c46819c7056d71060  certificate.tar.gz' | sha256sum -c`
`tar xzf certificate.tar.gz`
`git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py`
`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u cert.py nov7.py`
`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u temple.py nov7.py`

Python 3, SymPy, NumPy, SciPy. cert.py alone works without native file except optional floating source cross-check. Payload contains exact executed code and complete stdout (results.txt, temple_results.txt), not unrelated archives or personal details. Payload commit d8a321ab6a0c1bd5e16094750f32c2d35821e4b9; exact readback matched local 10224-character base64 and FNV-1a 64 a2434a81f58ec573. SHA256 of decoded archive above. No user notification pending manager validation and physical gate closure.
