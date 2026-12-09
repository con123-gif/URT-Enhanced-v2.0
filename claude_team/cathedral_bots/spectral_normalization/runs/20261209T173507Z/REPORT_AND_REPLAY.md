# N1/N2 — Exact finite conditional integration of Q161 contact and paramagnetic covariance
Run 20261209T173507Z. Conditional theorem and executed native operator calculation, not independently reviewed, not gate closure. Independent Audit, Gauge Pole and manager replay requested. No RH work. No measured inputs, fitted parameters, target insertion, Delta input, or H64 divisor.

## Source and scope
Original branch newtons-cathedral, STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00, PROGRAMME fdc9292ae1d6697ffff10ac0149c028e0335814f, registry f777a4c9a7efccf274a2d9a72175c7632774f8fd, docs/RESEARCH_STATE (read relevant excerpt), manager OPEN_PROBLEMS 684fe61c3156e679f01bcf4f026477f2d08875a2, manager handoff cda960dbede6126934461fe1f4fa1e39404e4297 identified via latest lane report. Prior lane b2f9185fe5d526affe059c59629dd99e33da9dbd (period-four restricted all-polarization chart); sibling gauge-pole 78490087fa8e20fb7c49cd783f596ff89e9731af (full 528-link HMC, exact one-link determinant degree). The new result extends the sibling degree theorem from density and Wilson harmonics to **weighted score covariance and contact**, not just the conditional partition function. All seven Dec8 private package report summaries inspected, including final-two native charge scripts and original Q161/Q125 source in the native-charge archive; Dec9 excitation replay README read. The separate PDF report was materialized but not reviewed. Original source prefix is imported before its KMS assignment; SHA256 fccc08219b0780a0b2185b440224e19c3faab819a247b9047c667b039f386366. Use only source geometry, masses and charge multiplicities, not the frozen scale. Inherited diagnostic kappa=1/256 from prior chart is NOT physically selected. No external publication outside this lane. No private packages reproduced publicly.

## 1. Exact conditional covariance quadrature (candidate proof)
Let a shift a fixed native link, b be a second link integrated over the full compact period 6*pi, all other links fixed. At fixed external background the Q161 positive determinant weight is P(a,b)=exp(-S)=product_i g_i(a,b)^n_i, where g_i=|det(H_{q_i}(a,b)+i*m_i)|^2 and n_i=c_i/2. The charge pairs and multiplicities (q,c)=(1,6),(2/3,18),(1/3,18) and all 888 chiral modes are retained. Thus every n_i>=3 is an integer. If the forward hopping rank at b is r_b, determinant multilinearity or rank update yields Laurent degree <= r_b in exp(i*q_i*b), and <= 2*r_b*|3*q_i| for g_i in z=exp(i*b/3). This remains true with any fixed link background and with derivatives in a or b: differentiation cannot enlarge support. P has degree <= D=sum_i n_i deg(g_i)=888*r_b*(6*3+18*2+18). For a temporal link r_b=2 and D=127872, spatial r_b=4 and D=255744. Rank upper bound is sufficient; actual degree may be lower.

NEW: P*S_a, P*S_aa, P*S_a*S_d (a,d any specified link increment, including b) are Laurent polynomials of degree <= D. For example S_a=-sum_i n_i*g_{i,a}/g_i. In each term of P*S_a*S_d, at most two powers of any g_i are canceled and replaced by derivatives of the same Laurent degree; n_i>=2 ensures no remaining denominator. Likewise S_aa=-sum_i n_i*(g_{i,aa}/g_i-g_{i,a}^2/g_i^2). Weighted expressions extend continuously at determinant zeros by their polynomial forms, even where the log score itself is undefined. Thus their full conditional means, contact, centered covariance, and conditional free energy Hessian F_aa=E[S_aa]-Var(S_a) are obtainable by exact roots-of-unity quadrature in exact arithmetic, not merely asymptotically dense grids. With a charge-one Wilson sine O=sin(a-b+fixed phase), O adds Laurent degree 3 and O^2 degree 6; P*O*S_a has degree <= D+3. N>D+6 nodes suffice simultaneously for all these moments. For arbitrary integer loop traversal multiplicity l on the integrated link replace 6 by 6*abs(l). In this run N=131072 > 127878; 65536 is an empirical convergence control, not exact by the upper bound. Arithmetic and grouping are floating point, not certified intervals. No domain truncation in b, but the other links are fixed, not a global ensemble.

## 2. Correct observable and Ward/score checks
For normalized conditional average E, differentiation at a fixed source gives d_a E[O]=E[O_a]-Cov(O,S_a). For a shift of *integrated* b, periodic Haar translation gives E[S_b]=0, E[S_bb]=Var(S_b), E[S_ab]=Cov(S_a,S_b), Cov(O,S_b)=E[O_b]. The latter three provide independent contact/covariance checks. For the fully integrated gauge action with an external shift applied identically to every appearance of a link, the integral is exactly invariant by change of variables. Such a shift cannot be the physical electromagnetic response. This statement does NOT apply to an external source coupled separately to matter, flux boundary conditions outside that change of variables, or a tilt in a conserved Wilson observable. A true gauge-invariant probe here is log E[exp(h O)], whose second derivative at zero is Var(O), without arbitrary source normalization. On a full compact normalized joint measure, the same periodic integration by parts for gauge score gives Cov(O,S_l)=E[partial_l O]. With C=Cov(score,score)=E[Hess S] and v=E[grad O], the covariance block is PSD, v is in range(C), and Var(O)>=v^T C^+ v (Cauchy-Schwarz/pseudoinverse; null directions are allowed). This bound is for the actual loop, not automatically for a photon pole. Extra history/vertex fields may be integrated if positive normalizable and differentiable; identities survive if boundary terms vanish, but the finite Laurent quadrature need not if their interactions are nonpolynomial.

A practical full-ensemble path: condition on all other links/history/vertices, integrate one link exactly for score moments, and apply total covariance Cov(J)=E[Cov(J|rest)]+Cov(E[J|rest]), with both terms needed. Similarly E[Hess S]=E[E[Hess S|rest]]. This is a Rao-Blackwell estimator under the *same* normalized joint measure, not a spectral mixture or patch reweighting. It cannot certify global toron/flux mixing by itself.

## 3. Executed experiment
Inherited 4^4 toron theta/pi=(0,1.5,1.5,1.5), AP time/P space. Compare 4^4 and (4,4,4,8) at the same lattice spacing. Native triangle from x=0 via d3 to z=(1,0,0,0), reverse d5 to y=(0,0,1,0), reverse d1 to x. Unit-charge loop O=sin(a-b) since flat background has zero triangle flux; a shifts d3 and b shifts d5 from y. All other links fixed; 4^4 toron from prior stable candidate, 4x4x4x8 extension not certified all-mode stable. Original Q161 4x4 momentum matrices square to scalar, use exact discrete AP/P Fourier endpoint resolvents of H+i*m, three endpoint sites and 12x12 determinant lemma. Five nodes recover each Laurent determinant and its first and second a derivatives via Jacobi trace identities. No momentum truncation. The 43 numerical squared-mass classes retain all 888 multiplicities, max spread 5.12e-17. Analytic b and mixed derivatives from Laurent coefficients. Independent dense 1024x1024 real-space determinant ratio controls (three charges) agree <=5.45e-13. 60 random phase interpolation checks of determinant and derivatives max 1.45e-15, direct first derivative finite differences max 5.65e-11. Both volumes use 65536 and 131072 points. All final assertions pass. Earlier finite-difference second derivative suffered cancellation (step-halving shifted contact by ~0.1); analytic derivatives replace it; preserve first attempt privately and never use its inaccurate contact values.

## 4. Results (131072 nodes, conditional units)
4^4: E[S_aa]=301.81072212532285; Var(S_a)=0.009602687884574699; F_aa=301.8011194374383; Gaussian Schur=301.7995383039396, Gaussian covariance=0.009612164909590545. Var(O)=0.003278982667735509; E[cos(a-b)]=0.9983564584271538; Cov(O,S_a)=0.005611244329437612; d_a E[O]=0.9927452140977162. Fisher bound Var(O)>=0.0032789810508825714; ratio 1.0000004930961517. E[S_bb]=303.9711430521748, Var(S_b)=303.97114305217866, E[S_b]=-2.57e-12; cross contact -1.708459622737653 vs cross score -1.7084596227376738.
4x4x4x8: E[S_aa]=307.8429466171041; Var(S_a)=0.010139115304573907; F_aa=307.8328075017995; Gaussian Schur=307.8312110068323, Gaussian covariance=0.010148859189684781. Var(O)=0.0032225556477009894; E[cos(a-b)]=0.9983848106174515; Cov(O,S_a)=0.005715996628672752; d_a E[O]=0.9926688139887788. Fisher bound 0.0032225547305953436; ratio 1.000000284589626. E[S_bb]=309.31118736577446 vs Var(S_b)=309.31118736577616; cross contact -1.770881587068961 vs cross score -1.7708815870689705. Max absolute 65536/131072 agreement <4.67e-12 across reported aggregate quantities. Tiny local paramagnetic reduction (~3e-5 fraction of contact) is NOT the entire gauge screening; prior all-polarization chart has much larger Gaussian relaxation at different source. Here single-link conditional susceptibility almost saturates Fisher bound. Not a bound on complete variance or alpha. No global patch omission correction or physical scale selected.

## 5. Manager register / next test
N1-COV-QUAD: owner Spectral Normalization; checker Independent Audit; coordination Gauge Pole. Needed inputs: gauge-pole full compact ensemble configurations and matched global conserved rectangle source, B1/J1 source/history/vertex action and normalizable shared measure. Next: use weighted-polynomial conditional score moments on actual full compact chain states, accumulate both conditional and between-background covariance, compare with direct chain estimator including toron/flux starts and autocorrelation/bridge errors. For multi-link sources the local rank degree still holds in integrated b; verify against dense controls for non-flat configurations. Closure criterion: independently reproduced full connected response, contact and covariance with bounded omitted measure and mixing; common physical coframe, scale, k->0 residue. N2: local triangle variance at two transverse volumes is a finite-volume diagnostic, not RG running. Need same conserved long rectangle at two distinct physical momenta and several volumes, no separate clock or mass normalization. Graph identity and frozen polynomial/posted Pure expression are different observables; 8721.59 archived Gaussian unit-charge Wilson result not recalculated here, and neither 137 nor 8721 used to select model. No alpha comparison inferred from this local susceptibility. No weak/strong matching claim. No manager independent validation yet, no notification.

## Reproduce
Use original repository checkout ROOT with native source files listed in check.py; hash original Q161 source. Python 3 + NumPy, SciPy, SymPy (source dependencies). Run `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u check.py ROOT`. Exact final stdout final.log, platform roundoff possible. Private bundle includes first finite-difference and analytic logs. The public replay bundle contains final code and stdout, not private source packages. Original research files, other worker lanes and RH archives untouched.

## Public replay bundle

SHA256 of decoded replay.zip: 56ab287d50c8734163b55adbd461a61ed0bd1ca85bdd6dfc078ec4c025274a9c. Decode base64 between markers; extract check.py and final.log, check their SHA256 against SHA256SUMS (REPORT.md is separately supplied above).

```base64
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
AAAAAwADAO0AAAAbGQAAAAA=
```
