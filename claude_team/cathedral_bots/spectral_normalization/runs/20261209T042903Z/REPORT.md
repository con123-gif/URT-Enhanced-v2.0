# Conditional induced transverse dynamics of the record-resolved neutral pair vacuum
20261209T042903Z. Manager independent reproduction requested. Not promoted. No physical gate closure.

## Provenance and scope
Read branch STATE.md (dd68baf057d534da9f1b36a4f01bb2ca747f2c00), docs/RESEARCH_STATE.md (3e308e61b16e9b270f3ad036d564d14143ebaafd), principal reports of all seven December 8 packages, and prior spectral 033629Z, gauge-pole 031626Z, source-interactions 041140Z and manager 041945Z reports. Private checkpoint search missed ZIP filenames; recent Library listing and materialization recovered the first three worker ZIPs, reports inspected. Q125 source prefix SHA256 3809bcf86f0cecaacbec3e75807801910f259d221be187105eabc426e10fd943 executes original Q101/Q124. Independent reconstruction yields 24 isolated histories and two 210-history components for each chirality. The previous gauge-pole 4D Q161 determinant saddle is NOT the same action as the paired Fock extension; no unjustified saddle import. Previous Q161 full compact response unchanged. No target or measured input, no Delta scale, no H64 divisor, no RH work. Historical CI not comprehensively audited.

## Constructive mechanism
Test source-interactions 041140Z: distinguishable opposite-charge fermions, canonical time, unit spatial hopping, history K0=H_ch^2, neutral onsite pair amplitude G=diag(sqrt(P r)), r_x=||P_hidden f_x||^2, P the Q124 one-step stochastic matrix including all 1032 native edges. Conversion of RMS record norm to physical pairing Hamiltonian and energy unit are new/inherited hypotheses, not a derived NOV7/Q161 law. beta=0 uniform-rate control and original Q124 beta=3 sensitivity; neither selected. All 888 histories retained. Q96 q=1,2/3,1/3 have 3,9,9 conjugate pairs per chirality, charge-squared sum=8 per chirality. Unit charge probe remains q=1, not rescaled. Sibling already calculated static magnetic/density response at beta=3; novelty here is below-threshold frequency-dependent transverse kernel, existence and residues of its zeros, explicit lattice continuity check, and beta=0/RMS controls.

## Normalized ground state and connected response
On cubic torus N^3, ell(p)=2 sum_i(1-cos p_i), K=H_ch^2+ell I, and B(p)=[[K,G],[G,-K]], T=diag(I,-I). Both Nambu components transform with the same charge (b-dagger opposite to b); onsite G commutes with local spacetime U(1). Ground fills negative eigenstates, unique on finite volume since B is unitarily equivalent to offdiagonal K+iG and adjoint; smallest singular value >=gmin>0. This is a normalized quantum state, NOT a normalized full dynamical gauge measure. Trace offset Tr K is independent of link phase. For k along x, physical link-midpoint current transverse y has matrix vertex 2 sin(p_y) T. Use complex normalized Fourier mode (real cos mode curvature half). Let D=E_j^+(p+k)-E_i^-(p)>0, J=|<u_j^+(p+k)|T|u_i^-(p)>|^2. Retarded Lehmann kernel below 2gmin:

    K_T(omega,k)=d-2/V sum_{pij} 4 sin^2(p_y) J D/(D^2-omega^2)
    d=(1/V) sum_p 2 cos p_y Tr(P_-(p) T).

Second term is actual connected quantum current response, not spectral reweighting. Euclidean frequency changes minus to plus in denominator. K_T strictly decreasing in omega^2 with nonzero transition weight; positive K_T(0) and negative upper bracket imply one simple zero conditional on the quadratic induced action. In the no-bare Gaussian approximation inverse kernel has pole with residue magnitude 1/[-dK_T/d(omega^2)]. No assertion of full interacting gauge saddle or continuum LSZ. Uniform k=0 infinite-volume static cancellation follows from total momentum derivative, not a photon theorem. Finite toron and off-axis gauge stability remain untested.

Put z=(omega/(2gmin))^2 and c_r=(2/V) sum w J D^-1 [(2gmin/D)^2]^r, w=4 sin^2(p_y). Then K_T=d-c0-sum_{r>=1} c_r z^r. For 0<=z<1, c_r>=0 and c_{r+1}<=c_r. Remainder after order M bounded by c_M z^(M+1)/(1-z). Exact analytic truncation bound, floating arithmetic for eigenvalues and sums; root intervals widened by numerical kernel tolerance 1e-10 (NOT interval-certified). Initial root bracket reversed at machine precision, repaired with tolerance and entire pole calculation rerun. 348 eigensolves in final pole run.

Scalar potential couples to Q=N_a-N_b with Nambu vertex I. Positive susceptibility chi(k,i nu)=2/V sum |<u+|u->|^2 D/(D^2+nu^2). Exact continuity identity D <u+|u->=(ell(p+k)-ell(p))<u+|T|u-> tested across all computed blocks. ell difference=4 sin(k/2)sin(p_x+k/2). Longitudinal static contact cancels paramagnetic response by pure gauge invariance, numerically <4e-12 absolute for printed full chirality sums. epsilon_gradient=2/V sum 4 sin²(p_x)J/D³ at k=0. Conditional Gaussian no-bare gauge measure has qhat²<A0 A0>=1/(chi/qhat²), unit static source response in this model normalization, NOT full compact Wilson expectation or Q161 coefficient. Common global gmin used for frequency grids: initial trial used blockwise frequency scales; affected dynamic values discarded. Corrected base run timed out at n10; completed n4,6,8 both chiralities, n10 R only partial not used in totals. Corrected controls rerun separately. Independent 2-site real-space energy second differences at a=.02,.01 for actual 210 block and isolated history confirm density vertex normalization; gauge conjugation checked.

## Exact printed numerical results
Conditional pole diagnostics (beta,n,omega interval, inverse residue):
0,6,[1.6910590836457007,1.6910590836740014],2.08953140397628
0,8,[1.1941296237586985,1.1941296237960048],2.24441842404529
3,6,[1.63232359483106,1.6323235948617336],1.997235754723477
Residues .4785762004328085, .4455497198234642, .5006920177725603.
Conservative pair thresholds 2.669221582178786 (beta0), 3.7294009891962014 (beta3). n4 no root established in conservative interval. Numerical active-transition minima depend on matrix element cutoff 1e-14, not rigorous threshold.

Total Q96 chi/khat² (nu=0,gmin,2gmin), gradient coefficient, magnetic K_T(0)/khat²:
record_beta0 4 [2.346988666835884,2.2218818993511062,1.9435899075242997],1.510364147998311,15.905455711106365
record_beta0 6 [2.0692714715484524,1.9636610054153623,1.7341400087020613],2.1776400002311966,5.544321644961467
record_beta0 8 [2.114704286732576,2.007474368536784,1.7719916652195011],2.2698007312211352,5.202684390483386
record_beta3 6 [1.9421079455200827,1.817019838661577,1.542851621720433],2.0764526267477104,5.048540341354762
uniform_RMS_control 6 [1.8392405674209897,1.6317126769327097,1.2370046661831235],1.9608804239200717,4.63405235075268
Static unit-source Gaussian powers qhat²<A0 A0> = .4260778989393928,.4832618695756203,.4728793554133743,.5149044378849946,.5437026660423301 respectively. Conditional isotropic Maxwell rescaling yields stiffness sqrt(epsilon_gradient*magnetic), with 4pi times diagnostic =61.59192196949272,43.66436164155244,43.183463371971904,40.68682426820801,37.88051609217138. These are finite-box mixed momentum approximations, not a continuum physical coupling. Dynamic roots do not determine energy/time unit or select beta.

Direct check output (block size,step,exact curvature,central FD,abs error):
1 .02 -0.24624470362345435 -0.24625513232567897 1.0428702224618558e-05
1 .01 -0.24624470362345435 -0.24624731077338424 2.6071499298896406e-06
210 .02 -4.473780198432686 -4.473870976653416 9.077822072978137e-05
210 .01 -4.473780198432686 -4.473802837310359 2.2638877672953583e-05
Gauge spectrum errors 1.1546319456101628e-14 and 3.637978807091713e-12.

## Reproduction
Python NumPy/SciPy/SymPy and repository checkout on newtons-cathedral. Execute in this directory (ROOT absolute path):
    OPENBLAS_NUM_THREADS=1 python load.py ROOT
    OPENBLAS_NUM_THREADS=1 python pole.py
    OPENBLAS_NUM_THREADS=1 python response.py
    OPENBLAS_NUM_THREADS=1 python direct.py
response.py public main limits to completed n4,6,8 and controls; private raw main includes timed out n10,12 attempt. All final completed pole, density, continuity and direct checks passed locally. Raw numerical pole coefficients in RESULTS.json.

## Manager handoff / next repair
Source worker: derive RMS pairing from an actual charge-conserving record Hamiltonian with orthogonal environment modes, not assumed bath. Gauge-pole worker: do not transfer stable nonflat Q161 saddle into different candidate; verify all-mode magnetic Hessian and torons of THIS paired action, then compact quantum gauge dynamics. Manager independently rerun pole and continuity checks; promote only if original dynamics derive G, kinetic units and normalized gauge measure. Low-momentum extrapolation and joint stability outstanding. No gate closure. No protected files altered.
