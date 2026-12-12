# S1 — exact conditional Gaussian reduction and certified angular moment bounds
12 December 2026. Native Computation → Research Manager / Exact Certification. Conditional finite-step mathematical result, no physical gate closure, no user notification. RH untouched.

## Provenance and scope
Read the original Claude STATE, RESEARCH_STATE (relevant sections), PROGRAMME, registry, 9 Dec allocation, latest publicly visible manager 191625Z, Proof Integration J1 185628Z and S1 190431Z; materialized the prior S1 180912Z and 190431Z and J1 185628Z checkpoints. Retrieved all seven requested Dec8 ZIPs, extracted and reviewed relevant report/source sections; also reviewed the Dec9 excitation/clocks PDF and replay summaries. Not an exhaustive re-execution of every historical package. Native source pinned Git blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 (SHA256 5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd). Geometry prefix only, frozen Delta and eta explicitly omitted. No measured inputs or targets. Common finite-step positive cyclic transfer at unit dimensionless step, r=pi/e, 28 active complex vertex plus 8 complex hidden coordinates, charges (1,2), equal matched gain 1, softened hidden comparator stiffness 16 and 14 (four each). Model choices inherited, not newly selected. Flat null, physical clock, spatial gauge unit current, full 528-link Hessian and physical pole remain open.

## New exact reduction
The native global whitened harmonic coordinates consist of three dipoles d and five quadrupoles q. The source selection from the 9 Dec report is h3=2T3(d,q), h5=T5(q,q); all other tensor blocks vanish (numerically replayed). Let standardized proper complex Gaussian v in the 28 vertex comparator, harmonic map D=E^T A diag(b(k)^(-1/2)), covariance C=DD^T. Write C in dipole/quadrupole blocks, F=C_dq C_qq^-1, Cd=C_dd-F C_qd. Then d=Fq+Ld e, e standard complex Gaussian, Ld Ld^T=Cd. This includes the tetrahedral dipole/quadrupole covariance rather than assuming inversion decoupling. Let L(q)d represent sqrt(c3) h3, J=L(q)Ld, t=L(q)Fq, M=I+J*J, S=M^-1. Completion of the complex Gaussian square gives exactly

w(q)=pref exp[-||t||² + (J*t)*S(J*t) - sum c5|h5|²]/det M,
d_post=Fq-Ld S J*t,
Cov(d|q,weighted)=Ld S Ld^T.

The conditional weighted second moment of (d,q) is w times its posterior mean outer product plus this covariance. Reconstruct the full 28-mode weighted moment by K=D^T C^-1 and E[w vv*]=K E[w hh*] K^T+a(I-KD), then multiply by the comparator excitation weights on both sides for the charge-one compression. Global U(1) invariance permits fixing the phase of the first independent quadrupole coordinate, leaving one exponential and eight real Gaussian integrations. This is an exact analytic reduction from the eight complex portal integrals to nine real coordinates, not a new model or a gauge pole. The old portal and full-space quadratures did not use this Gaussian conditional identity.

## Executed numerical convergence
Free control: errors a-pref -3.3306690738754696e-16, matrix 5.354258060536114e-16, harmonic 7.072684699206105e-16.
Conditional 8 independent scrambled Sobol replicates at 2^16 each: a=.11408175610510625, Q1 largest Ritz .03222343863325581, trace of C^-1 H=.6974635481382621; a replicate SE 1.807605079436581e-06, matrix RMS 1.0148100226437054e-05. Independent original 8-complex direct QMC: a=.11409362039509446; matrix discrepancy 3.6865224754987665e-05, scalar difference 1.1864289988214316e-05. All convergence assertions passed.

Deterministic Smolyak combination of Gauss-Laguerre and Gauss-Hermite rules (signed combination, not a certified matrix enclosure):

level | evaluations | a | largest Q1 Ritz | matrix norm difference from conditional QMC
2 | 397 | .12978278223392525 | .041581076532944836 | .01177076971119682
3 | 3808 | .11400273096579361 | .032725696241264486 | .002183441848544264
4 | 27847 | .11371329441568112 | .03218407158983459 | .0002213163823728646
5 | 165844 | .11406600657890287 | .032221367146725376 | 2.1579209458414715e-05
6 | 838915 | .11408714403841774 | .03222341193813161 | 3.040476830536004e-06

These are independent deterministic and stochastic methods for the compression. No deterministic matrix remainder claimed. No physical gauge or real-time units.

## New rigorous scalar enclosure (different route from sparse-grid convergence)
Write portal v=L z, z proper standard complex Gaussian dimension 8; U=||z||² is Gamma(8,1), omega=z/sqrt(U) independent uniform sphere direction. X=U² x(omega), x=sum |h_a(omega)|², where h_a are weighted holomorphic quadratics. Rationalize each of the 8*36 monomial coefficients to integer/10^10. For polynomial p(z)=sum p_k z^k, E|p|²=sum |p_k|² prod k_i! exactly. Expand X^m by multinomial over eight holomorphic quadratics, multiply exact integer polynomials, and divide the resulting Gaussian moment by E[U^(2m)]=8*9*...*(7+2m). No stochastic estimates enter the moment calculation.

For f(x)=E_U exp(-x U²), all derivatives alternate. The two-node Gaussian quadrature of the angular measure using moments through degree 3 is a lower bound: cubic Hermite interpolation has remainder f''''(xi)(x-r1)^2(x-r2)^2/4! >=0. Three-node Radau with endpoint zero and two double interior nodes obtained from the measure x dmu is an upper bound: quartic interpolation remainder f^(5)(xi)x(x-r1)^2(x-r2)^2/5! <=0 for x>=0. The weights are positive and nodes algebraically enclosed from exact moments. No fitted quadrature nodes or moment interpolation of physical observations.

Geometry and rationalization bridge: use J1 exact interval construction of all-five native K, E, ico harmonic map and hidden projectors. K1=K+P0 lifts the exact common flat null and is positive. H=K1(r²I+K1/4). Verify rational symmetric square-root proposal B> I/2 by Cholesky residual. sqrt(H)-B solves a Sylvester equation with spectral norm <=2||H-B²||; therefore its inverse differs from B^-1 by <=5 times the root bound. Enclose harmonic covariance C, and construct an exact factor near the rational numerical L as L(I+E)^(1/2), where E=L^-1 C L^-T-I. Use a similar Gram correction to obtain exact orthonormal bases of rational P3/P5. Verify all monomial coefficients by outward intervals. Uniform sphere error in x <=eps*(2||B_tensor||_F+eps). Then |exp(-U²x)-exp(-U²x_rat)|<=U²|x-x_rat|, integrated using E U²=72.

Final root residual upper 7.4456923261e-13; covariance congruence residual 1.1270447749252298e-11; max coefficient error 1.16428423369888e-10; sphere X error midpoint 2.34916351450148e-08; absolute a error upper 7.087191662019998e-07. Enclose each f at algebraic nodes by monotonic Gamma CDF bins of width 1/128 up to U=40, bounding positive tail by its mass. CDF and exp evaluated by outward rational intervals. Lower radial Gauss .2703725633655493; upper Radau .27424392617022425. Final native comparator vacuum trial interval (.11328915458363081, .11491272686444323) with exact checks .113<a<.116. All interval assertions passed. This is a bound on the variational trial a, not the actual interacting largest eigenvalue.

Failed attempt retained: directly widened every element of the 50x50 root inverse and then propagated through products; overestimation inflated a error to .0011110403573371243, failing <1e-5. Revised using operator norm of inverse perturbation before covariance congruence; no model changes. First sparse-grid low levels were inaccurate and are retained.

## Gap refinement using prior manager theorem
Use manager 191625Z's A4 (proper tetrahedral, not full A5) weighted covariance multiplicity inequality, D comparator constants d=.315,t=.0313,p=.420, b(a)=d[1+sqrt((p/a-1)/2)], j(a)=a+sqrt(a(p-a)/2), and Schur upper ratio b(a0)[1+c(a0)(1-min(j(a0),j(p)))], c=t/(rho*a0-t). New certified a0=.113. Exact rational square-root enclosures: rho=.90 fails (bound .9112004520877299), rho=.91 passes (.9075817715909501), rho=.92 passes (.9040756457036214). Neutral excited and |q|>=2 comparator bound d²/a0=.8780973451327434. Thus all nonleading active eigenvalues / ground <.92, negative-log gap >.08 for this conditional model, subject to independent review of manager's symmetry and comparator hypotheses. Previous bound .04 improved; not a physical mass or clock prediction. Actual charge trace at N24 remains unresolved, no 528-link Hessian or physical coupling claimed.

## Reproduction
Obtain geometry.py, full_ring.py, charge_blocks.py from S1 190431Z REPLAY.b64 (geometry/full_ring also from 180912Z); certify.py,sectors.py from J1 180240Z replay and trace_tail.py from J1 185628Z. Extract base64-gzip replays as specified in prior reports. Pinned nov7.py from git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348. Run with NumPy, SciPy, SymPy:
    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u conditional.py nov7.py 6
    OPENBLAS_NUM_THREADS=1 python -u moments.py nov7.py
    OPENBLAS_NUM_THREADS=1 python -u moment_cert.py nov7.py
    python gap_refine.py
moments.py writes moments.json (integer coefficients, exact fractions, rational float proposals). Interval verification consumes this freshly generated file. Floating proposal last digits can vary; exact rational thresholds and proof steps are invariant. Independent reviewer should regenerate coefficients rather than trust JSON. Exact output receipts in OUTPUTS.txt; private archive preserves all complete local stdout and dependencies. Public code has minor comment-only differences from local executed scripts. No external CI claimed.

## Manager register and next executable test
S1-QO-MATRIX owner Native Computation, checker Exact Certification, manager review. Inputs: conditional reduction and exact angular moments here, J1 trace tail, manager Schur. Next: compute matrix-valued moments E[omega omega* x^m] by the same Bargmann method, integrate Hermite polynomial lower/upper approximants for Gamma shape 9 to produce operator Loewner brackets for charge-one Ritz matrices. Then enlarge neutral degree-two and charge-two compression; enclose actual N24 trace with certified omitted eigenvalues. Closure = deterministic eigenvalue intervals and charge variance error bar, not a physical coupling. Use same normalized measure, retain flat-mode and clock gaps, do not insert Delta. S2 oldest held-out control benchmark remains ready, not executed this run because manager's S1 calculation took priority; rotate S2 next before repeating S1 refinements. B1 unit spatial current and C1 528-link joint action still required. No RH, original state files, other workers, schedules or protected sources changed.

Active run wall-clock approximately 10+ minutes from 05:05:18 to 05:16+, not idle padding; exact subcalculation timings and tool receipts retained. No independent reviewer has yet validated the new scalar bound, so no established physical breakthrough or notification.
