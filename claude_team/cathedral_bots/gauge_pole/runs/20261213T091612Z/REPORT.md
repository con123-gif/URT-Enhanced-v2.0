# C1 2026-12-13: full 8^4 toron stability and analytic infrared certificate

Candidate mathematics, not a physical gate closure. No fitted/experimental inputs or new Delta insertion; RH and schedules untouched. Read STATE df24b282769c6db1a3a152d907f1a7b7ad06d6f2, RESEARCH_STATE 3e308e61b16e9b270f3ad036d564d14143ebaafd, PROGRAMME 678453d95629666538e0297c4b90eb3413ccbaf0, registry f777a4c9a7efccf274a2d9a72175c7632774f8fd, Dec9 allocation 684fe61c3156e679f01bcf4f026477f2d08875a2, R1 081353Z and V1 080820Z reports and C1 082500Z (3afc4f7c87a42d02e926689a3b04448bdd5f6181). Long combined retrieval partly truncated. Seven Dec8 archives and Dec9 PDF/replay retrieved privately, report openings and replay README inspected, not exhaustive re-execution. Previous private C1 replay used. Public replay contains no private source bytes/identifiers.

Inherited conditional Q161 v61 determinant S=-sum_(j,m)c_j/2 logdet(X_j²+mI), minimal theta=A/3, j=1,2,3, c=(18,18,6), AP time, 11 links, all 888 masses including 196 zeros. Inherited r=.355508034923519, M=.790940592107124, kappa=1/256 in mass bytes; SHA256 734fb2a68aaac30ee3407bffb0f210ccaa083dced58b66e7249bfc917390b71e. These inputs not independently derived. Native 190/H64/24 and positive S1/J1 clock identification remains open.

## Full compact toron 8^4
Total minimal holonomies (0,pi/2,pi/2,pi/2) replace failed temporal half-twist. Contractible loops flat, noncontractible spatial loops i (j=1), -i (physical A charge one); not gauge equivalent to trivial. Exact stationarity by p -> -p-4h/N, exchanging j1,j3 derivatives since c1*1=c3*3 and j2 self-cancels; translation gives every link gradient zero. Prior action/site -86810.07339775571. No global minimum claim.

Five Hermitian Clifford coefficients x=d+sum l_a, l=(-w cos phase,v sin phase), t=derivative l. For q=p+k, y=x(q), real centered vertex z_a=j[t_a cos(kD_a/2)-l_a sin(kD_a/2)]. Four-generator trace equals 4[(u.v)(w.z)-(u.w)(v.z)+(u.z)(v.w)]. Write A=sum_m 1/((s_p+m)(s_q+m)), B=sum_m m/((s_p+m)(s_q+m)), alpha=sum_m1/(s_p+m), s=x.x. H_ab=4 sum_j c_j/V sum_p {A[(z_a.x)(z_b.y)+(z_a.y)(z_b.x)-(z_a.z_b)(x.y)]-B(z_a.z_b)} + delta_ab 4 sum_j c_j j²/V sum_p (x.l_a)alpha. Exact similarity Ward orders with g_a=2 sin(kD_a/2). Contact included; joined-source relaxation not derived.

490 permutation/conjugation representatives cover all 4096 blocks, all 45056 links: positive 40961, exact gauge zeros 4095, negative 0. Min numerical theta eigen .00652288056767138 at k=0, nonzero-k min 623.2315711609917, Ward residual 4.23e-10, six direct complex blocks agree 1.200533e-10. 43 mass groups with all labels counted and spread <=7.37257477290143e-17 included in errors. For nonzero k delete component of largest |g_a|; for zero k retain full 11. Exact rational LDL on dyadic principal centers minus .003 I: min pivot .028186160339114485. Exact rational phase root interval error <5e-15. Rational box certificate 1/2<=s<=7 (45760 sorted boxes, 286 active). Binary64 conventional arithmetic envelope entry .00015686151767081342, norm .0017254766943789477 <.003. Thus strict quotient positivity under stated arithmetic assumptions. No inhomogeneous global dominance or Haar weight certificate.

## Analytic BZ q² derivative
Centered x(p+-k/2), full BZ translation, Hbar even and H0 D=0. Straight-segment line-integral embedding D*sinc(kD/2)/3: sinc correction vanishes at q², optical Schur starts O(k^4) given positive H0. Let P=d_u x, R=d_u² x, T=d_v x/3, G=T.T,U=T.x,V=T.P,Y=T.R; I_n=sum_m(s+m)^(-n), J_n=sum_m m(s+m)^(-n). Expansion x+-=x+-kP/2+k²R/8 gives A2=-(P.P+x.R)I3/2+(x.P)^2 I4; B2 analogous J3,J4; K=2U²-Gs, K2=(UY-V²)/2-G(x.R-P.P)/4. C_uv=4 sum_j c_j j² integral[I2 K2+A2 K-B2 G] dp/(2pi)^4. Contact independent of k under shift. No differencing huge Hessians.

Shear x'=(t,x_i+t/2), p0'=p0-sum p_i/2, temporal hops (1,+-1/2,+-1/2,+-1/2). x=(W-Tc cos p0',Tc sin p0',sin p_i), W=3r+1-M-r sum cos p_i, Tc=prod cos(p_i/2). Reflections and cubic permutations preserve BZ integral via signed hop rephasing and Clifford isometries. Ward and symmetry give Z_E|omega a-k a0|²+Z_B|k cross a|². E: u=time,v=spatial. B: u=spatial1,v=spatial2. Prior coordinate-static k=(0,q,0,0) actually physical omega=-q/2, coefficient Z_B+Z_E/4, NOT physical static. True static k_coord=(q/2,q,0,0), transverse v_coord=(.5,0,1,0). Independent original-coordinate jets N16 agree with transformed scalar (693.29151925,2020.27528528).

Optical H0: seven nonempty Walsh sign characters on eight temporal directions, multiplicities 3,3,1 for |S|=1,2,3. Reflections diagonalize. First field derivative from complex temporal sum exp(it)i^|S| prod_(i in S)sin(p_i/2) prod_(i not in S)cos(p_i/2)/sqrt8. Second derivative -temporal contribution/8. H0 diagonal=576 integral[2 I2(x.x')²-I1(|x'|²+x.x'')]. Positive on complement to D; not asserted orthonormal quotient eigenvalues.

## Error bound and outputs
Real s extrema in time (W+-|Tc|)²+4 sum x_i(1-x_i), x_i=cos²(p_i/2). Exact rational 64-partition boxes and squaring comparisons give 1/2<=s<=7. One original momentum coordinate complex at a time |Im|<=.3: affected hop weights <=1.5; Re delta norm<=.069, Im<=.4575, Re s>=s-2sqrt(s)*.069-.4575²>.19, norm<3.2. Rational Taylor exp/cosh/sinh bounds. Acoustic sup <235732529244, optical <68371016. Contour trapezoidal error 2B/(exp(.3N)-1) per coordinate, telescope four. N112 quadrature errors .004821864 and 1.398516e-6. Exact reflection weights and parity half-step in shear preserve periodic grid: 157351936 weights, 10463405 reduced samples. High precision root interval <1e-15. Rational roundoff envelope including binary64 power relative <=gamma8 gives .003753279 and 1.573592e-5.

Z_E=693.24274923895 +/-.009
Z_B=2019.4161194211 +/-.009
Walsh optical=1310.2853813049,1939.6801359285,2343.9399171082 +/-.00002
Z_B/Z_E=2.912999986856091; sqrt ratio=1.7067512961342937; 1/Z_E=.0014424961546266712; Z_B+Z_E/4=2192.7268067308637 (central values).

Gaussian transverse inverse 1/(Z_E omega²+Z_B |k|²), static temporal conserved source 1/(Z_E |k|²) in declared A and coordinate units. Positive leading coefficient all directions. No physical speed, alpha, positive time transfer, full thermodynamic all-k stability, compact nonperturbative pole or actual finite-volume extrapolation certified. No measurements made.

## Replay
Prior C1 044447Z replay parts00-04 concatenate base64 decode, archive SHA256 4ac6c7363d3fe90fdad9c58caccac87ea40e541f6e588925f3cc0cf79940b5e5 supplies compact_hmc.py and masses.npy. Prior 082500Z replay.b64.txt SHA256 c2636df9f16e3a8225ffbafd7b2277903c10630471e7e87b93230cd349278e6f supplies spatial.py and fast_blocks.py. Extract into same directory. Concatenate new replay.part01.b64 and replay.part02.b64, base64 -d > replay.tar.xz, verify SHA256 64cd268df786cb64cbf231f27b30e5890fc251600415294edd726c3cdcf02656, tar -xJf. Both public chunks read back exactly, local git blob hashes agree. Commits 54a4f182f1a6387319bb16b8457c47a1d00ea902 and c8df3a8bc7c805160a0e3d4696885d33d54d2b9e.
Python NumPy SciPy mpmath; OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1.
```
python gap.py
python root8.py
python error8.py
START=0 END=245 python -u clifford_grouped.py stable 8 0 .5 .5 .5
START=245 END=490 python -u clifford_grouped.py stable 8 0 .5 .5 .5
python -u physical_optical.py 112 0 15
python -u physical_optical.py 112 15 30
python -u physical_optical.py 112 30 45
python -u physical_optical.py 112 45 57
python quadrature_bound.py
```
Concatenate clifford_8_*npz out arrays and weight by multiplicities; sum physical_112_*npz sums and divide by 112**4. Outputs bundled. Ungrouped timed out at rep300, grouped one-call at rep400; split halves completed. N112 float root table failed strict tolerance, high precision repair. Last new calculation about 09:27 UTC, elapsed proxy ~654s since 09:16:12 incl coding/retrieval, not metered active duration or 80% constructive fraction. No idle padding. Initial report publication 409 due concurrent branch movement; retried append-only.

## Manager register
C1-IR-COFRAME: C1 owner V1/N1 checker. Independently reproduce errors/symmetry; certify all-k integral stability away from small q, exact winding Schur soft modes 10^4+ and nonuniform competitors; inputs same stencil/spectrum/source normalization. Closure actual stable gauge inequivalent vacuum, error-bounded finite-volume connected pole and actual charge-one probe.
C1-POSITIVE-TIME: N1/S1/J1 with C1, V1/D2 check. Fixed spatial fibre negative curvature at 6^4 identity versus positive charge trace remains. Need common Gauss trace identical graph and grading; integrate spatial sector weights, derive same-source joined Ward/contact/relaxation and physical response. Closure nonnegative normalized weights and matching connected response, or independently justified native action replacement.
C1-PATCH-COMPACT: C1/V1. Next prioritize spatial integration/omitted-region bounds and inhomogeneous gauge minima, not repeat same homogeneous example. Closure global Haar weights with errors. Preserve all-five 190/H64/24 hidden and R1 orientation chronology upstream; no promotion, no notification.
