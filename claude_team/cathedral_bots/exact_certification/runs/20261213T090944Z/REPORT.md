# V1 — Independent uniform global P/8 KL contraction, sharp negative-beta bracket
20261213T090944Z. Conditional mathematics, not a physical Gate promotion. No fit, measured input, Delta insertion, RH work or schedule changes. Owner T1/V1; checker R1/D2.

## Provenance
Read original STATE, RESEARCH_STATE, PROGRAMME, A–F registry and Dec9 allocation (combined retrieval partly truncated, targeted Q167–183 entries inspected); manager 081353Z CROSSWALK blob 4a395826d9b1c59f2982eb241f0541a90d2cc2d8; V1 080820Z REPORT 8215260a14c15420bd336127ea4de6aeab551123; V1 220557Z, 061205Z and 070508Z KL reports; H1 084147Z REPORT 3bf278387bd81cb9884efd57dfc7e0b930263378 and B1 071253Z REPORT 90731f4fd3194d72de9d157275535915a15aa973. All seven specified Dec8 archives and both Dec9 excitation inputs materialized; report openings, final-two exchange and charge report, excitation pp1–2 and replay README inspected. Not exhaustive historical replay. No private source bytes published. Native 190/H64/24 amplitude/energy transfer, hidden Fock preparation and five-orbit probability bath are distinct measures.

Archived Q167/Q168/Q181 P/8 level-resolved heat bath, orbit-invariant starts. Q168 script blob a458fdf51976ea9ae655a24d0591b4ec05618a24; Q181 e28512536e46fa3f7f7171ce71202d0bd959ca2d; Q183 08e65926f6c64352eeea2f5f6fabf73a8fb28fbe. Five-orbit lumping inherited, not independently derived from 444 histories. Unlike earlier V1 exterior covers, independently prove the local radius-half theorem too.

## 1. Statement and exact outputs
Let g1=sqrt(5)-1, u=1/(1+exp(beta*g1)), x=u/(1-u), sizes (60,120,120,24,120), levels l=(0,1,1,2,2), N rows [[0,4,2,0,0],[2,0,0,1,2],[1,0,0,0,2],[0,5,0,1,0],[0,2,2,0,1]]. T_ij=N_ji*(u if l_i>l_j else 1-u)/13 for distinct levels, diagonal completes columns, same-level offdiagonal zero. Reversible pi proportional to size*x^l. L rows [[1,0,0,0,0],[0,1,1-p,0,0],[0,0,p,0,0],[0,0,0,1/2,3/4],[0,0,0,1/2,1/4]], p=490/739+105sqrt5/1478. q=L pi, D(w)=KL(Lw||q).

For every u in [1/2,3089/4096] and every probability vector w,
 D(Tw) <= (1-10^-12) D(w).
Strict decrease off pi; L invertible, det=-p/4. Includes every beta in [-0.9068,0]. Previously established positive-beta CI slabs not re-executed. Closes old negative-beta gaps through -0.9 in this finite bath. General microscopic starts outside orbit-invariant domain remain refuted Q167. No physical time or temperature selected.

267 adjacent exact dyadic u slabs, 41,068,143 cells, 20,534,205 leaves (588,167 local-cube, 12,158,690 strengthened); max depth51. Tree identity cells=2*leaves-267. Independent local shell proof on [1/2,397/512], 282 adjacent slabs, 1,560,754 boxes, max depth20, upper bound both polynomials -1.8806893065451133e-10. Includes all beta [-1,0], independently reproduces Q181. Minimum logged exterior lower 1.4940700558131603e-11.

Exact Fraction atanh/exp control: beta=-11337/12500=-0.90696, w=(2862,23648,8500,64990,0)/100000 gives D(Tw)-D(w) in (7.12968356509580749e-9,7.12968356509580753e-9). Original Q168 beta=-227/250 witness (2856,23631,8491,65022,0)/100000 yields (0.000002084637970688254400146211939720641,0.000002084637970688254400170719418356128). All Fraction checks passed. Certified beta(3089/4096) approx -0.9068043348774562. Remaining onset band width <0.00016, not a proof of unique threshold or monotonicity. Float optimizer used only to find rational counterexample, not parameter selection.

## 2. Exterior proof
Cell w=sum lambda_j v_j; z_j=L v_j, y_j(u)=LT(u)v_j, z_c=average z_j, ell_i=log(c_i x^l_i), c_i=(L size)_i. Common log Z cancels. Define B_j=sum_i z_ji log z_ci -sum_i y_ji log y_ji +sum_i(y_ji-z_ji)ell_i. Zero terms use continuous convention.
Exact gap decomposes into sum lambda_j B_j + KL(z||z_c) + Jensen gap of sum y log y. Hessians bounded below by 1/M_i,1/M'_i with M_i=max_j z_ji, M'_i=max over cell/slab endpoints y_ji. Therefore lower bound:
 sum lambda_j B_j + sum_i (sum_j lambda_j(z_ji-z_ci))^2/(2 M_i) + sum_i sum_{j<k} lambda_j lambda_k(y_ji-y_ki)^2/(2 M'_i).
Each coefficient of its homogeneous Bernstein quadratic positive suffices. Affine y differences: lower-bound square by squared distance of endpoint hull from zero. M=0 terms zero. Continuity at boundaries. Exact longest-edge bisection partitions cells.

B'' <=15<16 on u=[1/2,4/5]: E=sum l_i(y_ji-z_ji)=(u*n_up-(1-u)*n_down)/13; n_up+n_down<=6. h=log(u/(1-u)), h'<=25/4, 0<=h''<=25; E'<=6/13, E<=.8*6/13; -sum ylogy concave. Thus 2E'h'+Eh''<=15. Matched endpoints minus 2*(slab width)^2 lower-bound B_j throughout. Standard tangent test accepts all vertex lower bounds >EPS=2^-26. Else use Bernstein correction. Local cube only if all vertices satisfy .5*pi_i<=w_i<=1.5*pi_i throughout slab, using exact endpoint monotonicity of orbit weights for x>=1 (level1 maximum at sqrt(5/12)<1). No beta endpoint monotonicity of KL asserted.

## 3. Independent local theorem
a=w/pi-1, t=K a, tp=KT^T a, K=L diag(pi)/q beta-free rows [1], [1/(2-p),(1-p)/(2-p)], [1], [2/17,15/17], [2/7,5/7] in corresponding blocks. Reversibility gives row stochastic matrices. Let r=||a||inf<=rho=.5, v=a/r, sum pi_i v_i=0. h(t)=(1+t)log(1+t)-t=t^2/2-t^3/6+t^4 psi(t), 0<=psi<=1/[12(1-rho)]. Quotient [D(Tw)-D(w)]/r^2 upper-bounded by convex quadratic in r, hence endpoint tests on shell, now t=Kv,tp=KT^Tv,d=tp-t:
 Q=sum_i q_i d_i(t_i+tp_i)/2;
 F=Q-sum_i q_i d_i(t_i^2+t_i tp_i+tp_i^2)/12+sum_i q_i tp_i^4/24.
Independent interval code factors K(T^T-I) from counts; ten shell faces, eliminates coord4 except face4 eliminates1 by exact pi ratios; three free coords [-1,1]^3. Discard only if eliminated interval misses [-1,1] or both Q,F upper bounds negative. Natural and mean-value center plus interval-gradient bounds, exact polynomial derivatives, width-scored splits. No logs in local proof.

## 4. Quantitative rate and arithmetic
Exterior min tested coefficient >10^-11, conservative including tests on later subdivided cells. Exact Fraction q>1/40, D<=log40<4. Local D<=r^2 and decrease >=1e-10*r^2, hence common 1-10^-12. Irreducibility and reversibility imply unique attracting pi.

IEEE binary64 nearest, no FMA or fast-math. Log calls nonzero normal, exponent -90..16 asserted. Outward nextafter interval endpoints; sqrt5 checked by exact dyadic squares. Coefficient interval relative width <2^-45, midpoint error <2^-44. Positive dots and centroid relative error <2^-44+2^-49<.6*2^-43; values <=1, brackets +/-2^-43 safe. Structural zeros exact. frexp reduction m in [1,2), m-1 exact; t=(m-1)/(m+1), 24-term atanh tail <2^-80, <=160 positive rounded operations cumulative relative <2^-45, LN2 literal abs error<2^-53 by Fraction check. Including input relative error, log abs error <2^-38. Log magnitude <64, ell magnitude <12. Each endpoint B term error <=64*2^-43+2^-38 for z log center and y log y, <=24*2^-43+2^-38 for (y-z)ell; sum and roundoff <2^-30, far below EPS. Strengthened test subtracts EPS, outward pair arithmetic. Difference brackets +/-2^-41 safe. Midpoints exact dyadic at depth<=51; local depth<=20. Deep cap raised 48→52 only last slab. No libm log in certificate.

## 5. Reproduction
Replay compressed source and exact outputs accompany report. Concatenate numbered CODE.part*.b64 and RESULTS.part*.b64 respectively, base64 -d, check SHA256 and tar -xJf. Code archive SHA256 9680c4279c90a5d0c05e9df1f4a7049a85b02d16d1a3373b86d602cf778425be; results archive 6ce32ea144ed5b94b8f9bebf5c0e60bdd638c35da832649e009c2c7a28e2f9c0.
Compile g++ -O3 -ffp-contract=off -fno-fast-math -std=c++17 kl_u.cpp -o kl_u; likewise local.cpp -o local, kl_u_deep.cpp -o kl_deep.
python local_sweep.py 512 794 > local_sweep.out
python sweep.py 512/1024 665/1024 1/1024 3 > sweep_d.out
python sweep.py 665/1024 700/1024 1/1024 3 > sweep_a.out
python sweep.py 700/1024 764/1024 1/1024 3 > sweep_b.out
python sweep.py 764/1024 771/1024 1/1024 3 > sweep_c.out
python sweep.py 771/1024 772/1024 1/4096 3 > near_sweep.out
python sweep.py 193/256 12355/16384 1/16384 3 > near2.out
./kl_deep 0x1.8218p-1 0x1.822p-1 1 3000000 > deep.out
python exact_control.py
Actual broad sweeps timed out after completed contiguous prefix (sweep_b 64/71, near2 3/4); replay commands cover verified prefixes; last slab rerun deep. Initial broad 0.005 and near-boundary 1/1024 slabs inconclusive, narrow slabs pass. Initial local compile name collision fixed; no failed result counted. boundary_probe.py exploratory only. TSV exact per-slab results and Fraction controls in results archive. Private full backup includes initial attempts.

## Handoff
V1-KL-SLAB T1/V1 owner, R1/D2 checker. Independently rerun arithmetic and coverage, recover actual 444-state lumping and same physical measurement/clock. Remaining band needs refined certificate and moving-maximizer analysis, not assumed monotone threshold. Physical entropy identification open. H1-FOCK-ORIENTATION, B1-ROTOR-GAUSS and R1-ORIENTATION-ORDER queued; next rotate to actual orientation-index Fock covariance and source-vs-field ordering, original 190 injection. Prior 194-mode positive completion not the 190 carrier. No physical breakthrough or manager validation. Pickup 09:09:44Z, last new exact calculation 09:18:06Z (502s wall proxy including retrieval and coding; proof writing and publication thereafter). Active minutes and 80% fraction not metered, ten active minutes not certified, no padding. RH unchanged.
