# Replay SHA256: fc55229ce6d4a2ae2d6f11479d6d560c184ccf5cc1c2255e060363bb153b4788
Extract lines between BEGIN_PAYLOAD and END_PAYLOAD, base64 -d > replay.tgz; verify SHA256; tar xzf replay.tgz; sha256sum -c SHA256SUMS.

# E1/E2 — Dual-shell reciprocal collisions and coupled energy/chemical relaxation
12 December 2026; Energy Exchange. Candidate for Research Manager and Independent Audit, not a physical gate closure. RH untouched.

## Provenance and assumptions
Read STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00, RESEARCH_STATE 3e308e61b16e9b270f3ad036d564d14143ebaafd, PROGRAMME and registry, initial allocation 684fe61c3156e679f01bcf4f026477f2d08875a2; manager 061414Z report blob 645aac83fe58d12d13bb19b18a1a31e577e23ad3; own E2 054757Z 79f454ac3cb98b6d4a165e670236436e652c9e5a and E1 045344Z; sibling H1/H2 063703Z da18be99f0b3c759e59a18b9035e44ed024cbbce and T1 063459Z. All seven Dec8 private packages and both Dec9 artifacts materialized; principal report openings and collision/replay README inspected (Dec9 PDF itself not reread in this run). Native NOV7 source `research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py` Git blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348, SHA256 5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd. Only geometry prefix executed, excluding Delta and eta. Prior Dec9 `collisions/probe.py` conventions, prior E1 CP derivation and E2 metric work retained. Historical/CI coverage not exhaustive. No measured quantities or target entered.

Assumptions: R1 dual shell unit Dirichlet attachment, common charge-two clock, canonical Lorentzian 3+1 kinetic terms, stripped equal gains, external continuum, Born rates, no vacuum/rotor/gauge closure. The attachment and real time are explicit model choices, not selected by NOV7. All five solids retained in portal, 190/H64 geometry, 24 windings. Quotient portal-null ordinary directions only for this reaction subnetwork. H2 and T1's exact dual moment weights used as inputs, not independently certified here. Scalar polarization and momentum-direction equilibration assumed for numerical population dynamics. Distinguish normal-mode number, overlap-weighted tag and local coordinate covariance. Nothing here promotes physical p5.

## 1. Dual mode portal and direct decay / inverse production
For hidden label s=3,5, R1 cyclic stiffness K_s=[[e_s+1,-u^T],[-u,diag(ell)+uu^T]], e_s=18,16, ell=(9,12,14),(12,14,15), u=sqrt(weights), weights=(1/5,1/2,3/10),(1/6,1/2,1/3). Each eigenvalue lambda_b carries quartet; c_b=first entry normalized eigenvector, sum c_b^2=1 per sector. Add native charge-two clock shift; ordinary charge-one stiffness from all-five K=D^2+Cbridge. All 28 bright ordinary directions (including exact rank-5 projection of degenerate lambda6), eight bands. Actual portal T_sij=(Q_s)^T[(R U_i) outer pointwise (R U_j)], R=C Plinear. Eigenmode cubic amplitude M_bij=sqrt(8/N)c_b T_sij under canonical complex-to-real field normalization: original -Re(y* F), F quadratic, z=sqrt(2) times canonical complex field, derivative for two identical legs. Charge +2 parent winding k -> two +1 with windings a,k-a; conjugate identical. For ordered labels final Bose counting factor 1/2. Matrix rest width G_bk=sum_ij,a (8/N)c_b^2 p/(16 pi m^2) T T^T, where p=sqrt[(m^2-(m_i+m_j)^2)(m^2-(m_i-m_j)^2)]/(2m), zero below threshold. Amplitude for inverse is adjoint, phase-space invariant collision integral uses same matrix. Polarization exit depends on state via tr(G rho), not inverse of a universal dwell. Executed all 192 parent labels, all 1536 ordered outgoing possibilities per parent. Hybrid stiffnesses [9.14813430,12.38329200,14.29574166,19.17283204,12.10193782,14.25665065,15.18930401,17.45210752], overlap [0.00138703,0.00888573,0.02021645,0.96951079,0.00404166,0.03845675,0.13593627,0.82156532]. Lowest P3 branch has some completely closed modes. Mean widths respectively 4.71090848e-7,4.21292348e-5,1.71505470e-4,.0180981442,1.79276792e-6,3.14084155e-5,1.34160366e-4,.00129984293; full polarization max .02252749054. These are rates in conditional units, not observed. No independent source driving amplitude.

## 2. All-winding neutral pair and analytic angular integral
Neutral H_b+anti-H_c -> ordinary + anti ordinary. Parent labels 8*8*24=1536, ordinary 8*8*24=1536. Coherent t-channel A=(8/N)c_b c_c sum_l B_l/(a_l+b z), B_l product of actual T at two vertices with virtual polarizations contracted BEFORE squaring. Use E=2 max hybrid mass+min ordinary mass=11.315708928736804 (a test energy chosen by threshold, not bath). Preflight all endpoints, largest denominator -2.0025705196980668, zero pole intervals. New exact angular integral: J(a)=log((a+b)/(a-b))/(2b), I_ll=1/(a_l^2-b^2), I_lm=(J(a_m)-J(a_l))/(a_l-a_m). Thus integral of coherent Frobenius square = (8/N)^2 c_b^2 c_c^2 sum_lm Gram(B)_lm I_lm. No quadrature error in analytic formula; floating implementation checked against 128-point quadrature on one deterministic winding pair per all 4096 external band combinations, max relative discrepancy 1.295e-13. Earlier full 16/32 attempt missed tolerance 1.198e-6; 32/64 timed out; replaced with exact integral, retained logs.

Use same reciprocal rates as previous E1: F_vh=square p_v/(16 pi E a_h b_h g_h), R_hv=square p_h/(16 pi E a_v b_v g_v), D_h=g_h p_h a_h b_h/E, D_v analogous, F D_h=R D_v. dH/dt=-diag(sum F)H+RV, dV/dt=FH-diag(sum R)V. These are scalar remixing closure of previous CP block equation with unmodified B_l and multiplied c_b c_c; actual coherences not evolved in this extension. Probability and energy E exactly conserved algebraically. Full dense reversible eigensolve: gap 3.810659976e-12, min/max parent rates 3.8106954475e-12/4.96954348585e-6; ordinary 1.48092816e-11/1.86471058e-6. Four starts at same E: highest-overlap 33,55, ordinary, low-overlap 33. At 30/gap all within TV 5.8e-10 of D-normalized state, energy residual <1e-7. Parent mass .50866240062; P5 by family count .49613133566, by original-coordinate overlap tag .50957122927. Event fraction family .13234781947, tagged .10065574202; mean parent/reservoir dwell 11745034.82356/11345004.48189. Reservoir energy 5.5598332603. Conditional mechanical pressure/rho .20476848654. No bath temperature imposed. Unlike earlier bare pair inequality, family mass ordering no longer holds in dual shell; do not reuse it. These results cannot be used as equilibrium of full theory because cubic decays and other processes are excluded.

## 3. Genuine coupled energy and creation/decay moment candidate (different ensemble)
Restore all cubic 1<->2 rates. Assume fast elastic Maxwell-Boltzmann redistribution within ordinary pool and each hidden family, isotropic, conjugate symmetric and no winding chemical potential (individual collision conserves winding modulo 24). This is an explicit closure to be tested, not derived or proven by native geometry. For family s, per-volume Z_s(T)=sum_b,k 2 g m^2 T K2(m/T)/(2 pi^2), factor2 for conjugates; mean epsilon_s=weighted mean of 3T+m K1/K2. Define n_s=Z_s z_s, z fugacity. On-shell Boltzmann collision integral has same amplitude both ways: dPi_i=d^3p_i/[(2pi)^3 2E_i], delta^4, factor 1/2 for ordered daughters, product f_h - f_i f_j = exp(-E_h/T)(z_h-z_v^2) on each energy shell. Time dilation m/E in rest decay yields thermal reaction density gamma_s=sum_h Z_h Gamma_h K1/K2. Therefore forward F_s=gamma_s z_s, reverse B_s=gamma_s z_v^2. Rate equations dot n_s=B_s-F_s, dot n_v=2 sum(F_s-B_s). Weighted count C=n_v+2(n3+n5) and energy rho=sum n_s epsilon_s(T) conserved; T solved at every step from fixed rho, no chosen temperature or flux. C_V=sum n_s epsilon'_s>0 (energy variance), Tdot=-sum epsilon_s dot n_s/C_V, exact. Entropy density S=rho/T+sum n_s-sum n_s log z_s; at fixed rho, dS=-sum log z_s dn_s. Sdot=sum gamma_s(z_s-z_v^2) log(z_s/z_v^2)>=0. Strict concavity at fixed rho, Hessian -diag(1/n)-epsilon epsilon^T/(T^2 C_V). At fixed C, unique interior stationary point if feasible because entropy strictly concave and chemical equilibrium z3=z5=zv^2. T chosen by energy and count. This is model thermodynamic closure, not a microcanonical finite graph proof of mixing.

Test C=1 conditional density, rho=max(max ordinary mass,max hybrid mass/2)+min ordinary mass=5.201971965576684. All three inequivalent preps n=(.49,.005,.01),(.005,.49,.01),(.001,.001,.996) have same rho and C. First two ran to t=1e6, third t=1e5; no prescribed flux. Initial T 2.8277312,2.7857444,1.23483863. Final T=1.23939567887937, n=(.00258619,.00235303,.99012157), fugacities (7.18369619e-5,7.18369619e-5,.00847566882). Each converged within 8.4e-13, max energy residual 5.3e-14, weighted count exact numerically, entropy nondecreasing within 2e-15. Numerical independent Tdot checks <8e-13. P5 original overlap tag .5310825465969642, decay event family P5 .08236088555036, mean hidden residence 458.66617/4649.58523. Forward/inverse equilibrated rates 5.63849713e-6 and 5.06072169e-7. P/rho .23707817864. First run timed out after two completed trajectories; third executed separately. No actual physical temperature claimed. This moment model evolves energy reservoir and concentrations but not polarization correlations; fast remixing is unproved. The conditional pair kernel from section 2 cannot preserve C, so this state is not shared equilibrium.

## 4. Combine processes without artificial weighted-count conservation
A different route: include two same-sector neutral pair channels in addition to all cubic rates. For each s select largest c_b^2, minimum mass winding, lowest-threshold ordinary same-band/winding with nonzero native tensor. Both select band0 winding9, parent b=3/7 winding18. This is a nonzero subset, not full thermal average over all neutral channels. Equal-mass initial and final pairs make t<=0 (no poles) for all E. Exact reciprocal Maxwell-Boltzmann thermal rate coefficient g_s=T/(64 pi^5) integral_{2max masses}^infty dE p_h p_v |M(E)|^2 K1(E/T), from invariant two-particle flux and angle-integrated cross section. Use full tensor/polarization sum; initial distinguishable conjugates, no final identical factor. Generalized Gauss-Laguerre alpha=1/2 removes threshold square root, orders64/128/256 agree to printed digits; earlier ordinary Laguerre convergence slow and Hessian used last-start energies rather than equilibrium, corrected and retained initial output. Let J_s=gamma_s(z_s-z_v^2), L_s=g_s(z_s^2-z_v^2). Then dot n_s=-J_s-2L_s, dot n_v=2 sum(J_s+L_s), same energy root/Tdot. dot C=-2sum L_s not zero. Entropy production additionally 2 L_s log(z_s/z_v)>=0. Joint stoichiometry spans 3 variables. Positive interior equilibrium enforces z3=z5=zv^2 and z3=z5=zv, hence all z=1. Unique for given rho by monotone canonical energy at z=1; strict entropy concavity and local linearization L=-D Hess, D=sum positive reaction densities times stoichiometric outer products positive definite. This derives actual local attracting state conditional on closure, without fixing weighted count or temperature. Does not prove global convergence of full quantum action.

At same rho, T=.5183377099105436, n=(.10740020,.07187070,1.35973537), energy residual -1.42e-13, original tag P5=.5887771463486464, cubic event family=.10434520577717, P/rho=.15335049762230. Neutral coefficients 2.01876796e-15 and 2.17883414e-16. Three initial derivative/entropy/energy checks executed; initial Sdot .01713166965,.00155811879,3.76721869e-6, Tdot negative/negative/positive, Cdot nonzero. Local eigenvalues -1.69922962e-3,-2.17349651e-4,-4.87507085e-14; smallest numerical value is poorly conditioned relative to faster modes, negativity follows analytically from D,Hess positive. No full long combined trajectory executed; slow scale is not a bound for full channel set. Additional same-sign, crossed/contact and all-number channels, Bose statistics and dynamical mixing not included. No observed rates or scale. This is a concrete alternative to thermostat, not a native selection of the physical total energy.

## 5. E2 energy budget on this SAME dispersion
For canonical isotropic momentum distribution, kinetic P=sum n_s T in Maxwell-Boltzmann closure, equivalently sum integral p^2/(3E) f. Each microscopic reaction conserves four-momentum; chemical change only redistributes energy, never supplies net rho. In expansion V=a^3, dot n_s+3H n_s=collision_s, dot rho+3H(rho+P)=0, Tdot=[-3H P - sum epsilon_s collision_s]/C_V. Thus closed reactive gas has 0<=P/rho<=1/3, including both reaction networks, no carrier creation can maintain positive constant rho without a compensating sector. Derivation uses physical metric redshift p~a^-1 and fixed internal masses, not a derived gravitational metric. Same stress at equilibrium is printed above; no full expanding trajectory this run. It complements E2 earlier pair-gas and relative Gaussian holonomy results, does not exclude vacuum stress. Alternative finite graph stress: if all graph stiffnesses scale a^-2 with fixed internal eigenvectors, all frequencies scale a^-1, so fixed action occupation E~a^-1 -> P=E/(3V); if graph adjacency is independent of physical metric, fixed occupation with zero external momentum instead gives P=0. Neither metric assignment is selected by incidence; pass to L2/J1/T2 for a common stress variation.

## Register and review
E1-DUAL-KINETIC owner Energy Exchange, checker Independent Audit; H1/J1/L2 dependencies. Independently replay angular integral and forward/inverse normalization, derive actual kinetic scaling and physical graph attachment; next executable test: full polarization CP kernel with all hybrid modes and energy-redistributing processes, convergence under finite-volume and contact inclusion. Measurable closure: common action predicts time/event population and residence independently of arbitrary equilibration ansatz. E1-CHEM owner Energy Exchange, checker Independent Audit; J1/H1/T1 dependencies. Replace two neutral channels with complete thermal/energy-resolved kernel, derive elastic rates and compare slow eigenmode vs kinetic mixing, test Bose and number-changing contributions and total-energy-preparation dependence. Closure: energy-conserving correlated common-state attractor and physical time from distinct initial preparations; no input target. E2-METRIC owner E2, checker Independent Audit; T2/L2/J1 dependencies. Derive metric dependence of shell attachment and clock from same action, reproduce energy-work identity including stress of link/radion, test actual expansion rather than assuming H. Closure: conserved physical stress and normalized observable. T1/H2: Gaussian coordinate covariance, coherent counter, neutral pair label and chemical count are distinct. No shared-ledger edit, no RH work, no schedule change; no independent manager validation and no notification.

## Replay
Python NumPy SciPy, git. Obtain pinned nov7.py via git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348. Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u dual_collision.py nov7.py; similarly thermal_moments.py nov7.py 1, 2, 3 (or all without selection), combined.py nov7.py. Original logs, first failed quadrature attempt, timed-out second attempt, thermal partial and third logs, corrected and initial combined logs included. Numerical outputs are not interval certificates. Actual wall from 06:55:29 through corrected combined calculation 07:05:37 is 10m08s including source retrieval, construction, execution and analysis; active CPU not separately metered, no padding or claim of measured 80% active. No external CI. No private source material republished. SHA256SUMS included.

BEGIN_PAYLOAD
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
x8//18+/A5FfuhIAGAEA
END_PAYLOAD