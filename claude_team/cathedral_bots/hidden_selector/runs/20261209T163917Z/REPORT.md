# H1 — All-winding polarized inverse channels and finite charge-two recapture
2026-12-09 16:39:17 UTC. Candidate for Exact Certification and manager review; no physical gate closure.

## Provenance and assumptions
Native NOV7 geometry blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348, research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py. Verified Git blob, executed geometry prefix only excluding Delta/eta. Consulted STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00, RESEARCH_STATE 3e308e61b16e9b270f3ad036d564d14143ebaafd, PROGRAMME and registry relevant excerpts, manager allocation 684fe61c3156e679f01bcf4f026477f2d08875a2 and latest manager 161309Z report d53266dcbd3494468cad08a10cbb6e0580038002, own 154418Z report 664c6372ad1e0ec2ef2ed991239e4bbbd8da4f82 and 144103Z neutral multiparticle model, V1 161139Z f6701a300057eab68103b100185d5819da5e1fcd. Latest Energy Exchange REPORT returned 404; used Dec9 excitation replay collisions README/probe instead. Rematerialized relevant Dec8 hidden exchange and Dec9 excitation report/replay; previous lane report documents seven Dec8 package inspections, not all repeated. No measured or target inputs.

Two separate conditional models: canonical 3+1 Lorentzian Born proper widths with prior common stripped unit cubic gain; and finite discrete clock-ring charge +2 rotating-wave Hamiltonian with external canonical time and normal-ordered pair-contact term, no continuum escape. Canonical frequencies sqrt(stiffness), unit mass/hbar. Second is projected model, not full NOV7 action or literal transfer. Counterrotating and negative-charge virtual channels, neutral pair annihilation and additional particles excluded from the second model, not assumed absent in the full action. Physical absolute rate/time unresolved. Do not combine the two calculations as one measure.

## 1. All-winding proper widths
Build K=(D²+Cbridge)|vertex, R=C Plinear. SVD R restricted to each stiffness eigenspace, preserving ranks and dark multiplicities. Eight source-active bands with full multiplicities (5,3,3,8,3,3,3,3) and portal ranks (5,3,3,5,3,3,3,3); 22 of 50 vertex modes dark to portal at numerical tolerance. T_aij=sum_f Q_fa B_fi B_fj for orthonormal hidden basis Q=(Q3,Q5). A4 action from twelve coordinate rotations (cycles and even sign flips): each quartet 1+3, full rank8 retained.

For parent winding t all unordered daughter band/winding pairs i,l;j,m with l+m=t mod24; sum all l and bands. Identical group receives 1/2 factor. Vertex squared frequencies lambda_i+2r²[1-cos(theta-2pi l/24)], hidden squared frequencies mu_s+2r²[1-cos(2theta-2pi t/24)], mu3=18,mu5=16. Tensor Gram G=T T^T/(1+delta_same group). Partial proper width matrix (2/N) p G_ss/(8pi M_s²), with two-body COM momentum p and M_s>m_i+m_j. Reciprocal inverse production at corresponding invariant mass. The P3-only threshold interval is open at M3 but closed at M5 for that daughter pair; not absence of P5 production at other energies. All 24 total windings contain P3-only channels, 24–39 active pairs per winding, 732 summed. All A4 projected proper widths strictly positive; per-polarization P3 singlet .00379747–.00480548, triplet .00361971–.00452724; P5 singlet .000259835–.000305047, triplet .000282124–.000311057. P3/P5 multiplet mean rate ratio 12.1385–15.0671. A4 commutator residual <=1.13e-12. Selectivity robust across winding, but P3 also decays faster. Not occupancies.

## 2. Reciprocal finite charge-two Hamiltonian
Canonical coordinates z=(a+b†)/sqrt(omega), y=(c+d†)/sqrt(M), Fourier 1/sqrt(N). In the fixed charge +2 subspace containing precisely one hidden or two positive vertex quanta, <0|h|ij>=2T_ij/(sqrt(omega_i omega_j)*sqrt(1+delta_ij)). Summing unordered same-band/winding polarization pairs gives half ordered Gram. Define bright block B_g B_g^T=G/(N omega_i omega_j). Columns represent orthogonal compression within equal-energy pair groups. d=free pair energy diagonal, h=free hidden energies, B=concatenated B_g, C=diag(h^-1/2)B. Projected Hamiltonian
    H = [[diag(h),-C],[-C^T,diag(d)+B^TB]].
Cubic from -Re(y*h), quartic from |h|²/4 normal-ordered pair part. Retains coherent contact paths between bands/windings, mixed parity and crossed-sector terms. Omits normal-order contractions and counterrotating channels; manager finite-step model is distinct. H Hermitian and positive by square completion with h>1; norm and energy conserved. Dark vectors per pair group decouple in this projection. For selected even t, full pair dim 30050, active-band dim 11563, portal-active pair dim 9436, bright 5248, dark 24802; add eight hidden states. D2 character projectors computed from sign subgroup, each contains one P3 and one P5. Restrict Gram to each 2D frame before bright compression; singlet block dimension 828, each triplet character 1476; sum 5256. A4 forces equality of three triplet outcomes (verified).

## 3. Finite and asymptotic time populations
Winding 0,18 (native hidden phase minimum),6 (maximum), chosen independently of target. Eight basis parents and eight inverse bright pair states B†e_a normalized. Unitary expm_multiply, no reset. 64 periods 2pi/min(hidden frequency), 257 samples with trapezoid/alternate stride. Max parent norm residual 2.42e-13, bright norm 1.23e-13, energy drift 9.60e-13, grid difference <=8.76e-6 in mean parent retention. Conditional finite-time P5 from P3 parents .00020683,.00025029,.00054696; from P5 parents .9999416,.9998751,.9998800.

Infinite-time Cesaro map rho_bar=sum_E Pi_E rho Pi_E, exact finite-H CPTP unital energy-preserving idempotent map; not a unique attractor. Numerical evaluation via D2 blocks, eigenvalue grouping at 1e-10; no merged degeneracies inside blocks, max eig residual 2.67e-14, triplet equality <1e-8. Infinite-time means across quartet input polarizations:

|t|total hidden from P3|total hidden from P5|conditional P5 from P3|conditional P5 from P5|conditional P5 from bright3|conditional P5 from bright5|
|---|---:|---:|---:|---:|---:|---:|
|0|.05130576|.21796071|.00398813|.99906124|.01297737|.99388558|
|18|.09115880|.20973358|.00802961|.99651000|.01629654|.97771179|
|6|.04831014|.27436810|.02755837|.99514758|.03972679|.98769959|

Suppression is weaker at asymptotic averaging than short windows. Strong memory, not a preparation-independent hidden selector; dephasing unitality cannot select P3 from all states. Compare 6.196 ppm only afterward: not derived. No jump/event fraction or lab identification. Candidate repair is selective P3 inverse production with independently generated source power and export/recycling boundary. Near-degenerate eigenmodes may affect numerical estimates, no interval-certified gap. Combined wrapper timed out after finite-time tests; Cesaro-only rerun passed. Both exact stdout logs preserved. No full-charge-sector completion.

## 4. Manager register
H1-R4 owner Hidden Selector, checker Exact Certification. Inputs: pinned NOV7 tensors, H1 144103Z neutral reaction weights, E1 elapsed-time energy reservoir, J1 finite-step transfer and A4 projection, V1 isolated charge-two cluster. Next executable test: add crossed charge channels and spectators via V1 charge-two projection and second-order virtual resolvent; derive spectral bath coupling on shared energy shell, compare time average with irreversible coarse graining; enforce same physical clock and charge/energy. Closure requires independently specified reservoir/preparation and normalized full-state transition law with positive attraction; predict occupation and event counts before reference. H2 next ready: local vs complete throat graph at fixed per-edge normalization and physically identified interface; source covariance not hidden-particle population. No original/RH archive or schedule changes.

## Reproduction
REPLAY.tgz.b64 byte-for-byte readback FNV-1a64 b731935ed8e8ad6a, length 10204. Archive decoded SHA256 8f10f7f2667a14b73ae4d7f1a99534003d9745e9e74d40f82baaa527887b8792.
    base64 -d REPLAY.tgz.b64 > REPLAY.tgz
    tar xzf REPLAY.tgz
    git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py
    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u selector.py nov7.py --dynamics-only
    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u selector.py nov7.py --cesaro-only
NumPy/SciPy/mpmath/git. Separate dynamics-only switch added after the successful finite-time path to avoid rerunning Cesaro. Exact stdout files results.txt and cesaro.txt. Last digits may vary.
SHA256:
selector.py 3fc6a849ea9fc08562418afd0fbae8ca0119f5688e26a7593a9dd0fb2f69678a
results.txt ebfbfe5a2b0ad0f1e3d515f68bb0f9de5ce5fedbb671c660f054f6fbd8ead51e
cesaro.txt e5d4685482a98b09d2208b4550f82f1e59a57673de1be6b82747aebf9a59eff4

Private checkpoint saved. Independent manager reproduction pending. No promotion or user notification.
