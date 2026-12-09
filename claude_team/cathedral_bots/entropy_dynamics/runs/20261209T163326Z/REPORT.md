# Entropy Dynamics — 20261209T163326Z — T1 finite-step charge measure, record clock and exact contact occupancy; T2 finite-step stress
Conditional finite-model research, locally executed. No physical gate closure or RH work. Independent Exact Certification and manager review requested.

## Provenance and queue
Read manager 161309Z REPORT blob d53266dcbd3494468cad08a10cbb6e0580038002 (new finite-step transfer and same-measure charge entropy handoff), assignment 133500Z blob 684fe61c3156e679f01bcf4f026477f2d08875a2, manager all-N proof 135223Z commit 577caf647ecdea5653b38cff5634710ed1ff1f21 blob 880c6d6fda1a4e1dcb99804b9e0ee0f628b68c69. Prior own 153916Z commit 2baec6a45bf95e1eb4d6418fb7b910a5a2efe395 (private title search recovered), 143814Z full canonical spatial signed Gauss test, and 133319Z native pair contact. Read STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00, RESEARCH_STATE 3e308e61b16e9b270f3ad036d564d14143ebaafd, registry f777a4c9a7efccf274a2d9a72175c7632774f8fd, PROGRAMME fdc9292ae1d6697ffff10ac0149c028e0335814f relevant sections. Seven Dec8 archives retrieved and principal reports read earlier; Dec9 excitation/clock report and replay inspected earlier, unchanged. Current V1 161139Z private checkpoint read: charge-two spectral clusters interval certified in canonical unit-mass Hamiltonian, combined negative local curvature intervals using our E1 lower bounds, independent partial replay (not full reproduction of E1). J1 155741Z REPORT common interacting active ring and unconstrained radial flat modes, E2 155207Z REPORT native observability and reciprocal scale/clock work, A2 162109Z REPORT coherent reservoir/clock experiment openings inspected. The current finite-step reduced site is a DIFFERENT operator from previous canonical unit-mass H or J1 closed 24-clock active-ring marginal; do not mix occupancies, eigenvalues or scales. Manager step transfer chooses literal coordinate ordering; its physical time, kinetic measure, overall gain and full joint action remain conditional. No target or measured coefficients. Original NOV7 geometry hash 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348, only prefix excluding Delta/eta executed. No shared file or RH archive edits.

## 1. Exact finite-step contact threshold, not imported N>=94
Use manager's finite-step positive transfer A_g=M_g G M_g, M_g=exp(-V_g/2), Gaussian variance 1/r², r=pi/e, V_g=|z|²+sum mu|y|²/2−g Re(y*h)+g²|h|²/4, h_a=z^T T_a z with native stiffness-2 quintet and hidden quartets mu=(18,16). g perturbative bookkeeping, stripped unit candidate g=1. Manager derived free spacing e(k)=acosh(1+k/(2r²)), width b(k)=sqrt(k(r²+k/4)). For one step the exact second-order connected two-body weights
 c_step,a=[1−2/(mu_a−8−4/r²)]/(4 b_v²), b_v²=2r²+1.
Canonical previous weights c_can,a=[1−2/(mu_a−8)]/8. Same all-N kernel (manager theorem states dim2 for N>=4) because all weights positive. Use already certified canonical K4>=147/10^6 n_t, n_t total transverse (non-diagonal doublet) particles. Since K4_step>=min_a(c_step,a/c_can,a) K4_can, sum over 4-subsets gives K_N_step>=((N−1)/3) c4_step n_t; combinatorial multiplicity ratio binom(N−1,3)/binom(N−2,2)=(N−1)/3. For one-body finite-step L=sum ell_a M_a, M_a=T_a² summed per quartet, ell_a=[1−(w(e_h)+w(e_h+2e_v))/b_h]/b_v² with w(d)=.5 coth(d/2). Exact A4 makes each M block scalar on diagonal doublet and transverse triplet. Compute exact gap L_doublet−L_triplet from V1 interval R and rational P3,P5, not from target nor rounded manager numbers.

New interval certificate: Machin formula and alternating series enclose pi; factorial series with geometric tail encloses e; all algebraic sqrt and rational operations use V1 integer outward intervals denominator 10^24. Hyperbolic functions reduced to Ch=1+mu/(2r²), Sh=sqrt(Ch²−1), Cv2=2Cv²−1, Sv2=2Cv Sv, and w(h+2v)=(Cplus+1)/(2Splus), no unbounded transcendental error. Native tensor M_s=R^T[P_s elementwise (RR^T)]R from independent V1 exact geometry. Results:
 - min pair ratio enclosed around .43610898539381711707408 (P5);
 - one-body circular disadvantage per particle .0024165246439913934294;
 - four-body transverse coefficient .000064108020852891116209.
At N=115 the pair penalty (N−1)c4/3 strictly exceeds disadvantage, exact integer assertion; at 114 this sufficient bound alone does not. Thus **N>=115 suffices for exactly the two circular condensates as lowest eigenspace of the finite-step SECOND-ORDER effective operator**, not N>=94 copied from canonical H. Proof: shift by N L_doublet, residual >= [(N−1)c4/3−gap]n_t; equality requires n_t=0 and vanishing contact, whose exact all-N kernel is known. Does NOT imply finite-coupling g=1 or physical selection at high occupancy. No assumed occupation. Exact cert executed independently on existing prior math, all assertions passed. This complements rather than contradicts V1 canonical finite coupling attractive ground increment (both orderings) and explicit spatial recoil. Manager to replay and verify finite-step constant calculation.

## 2. Constructive finite-coupling transfer Galerkin matrix, same measure
Use manager K_g=G^(1/2)e^-V_g G^(1/2), positive trace class, nonzero spectra of A_g; choose g=1 (equal gain stripped). Let f_i be free oscillator eigenfunctions in A_0 with eigenvalue t_i, and psi_i=G^(1/2)M_0 f_i/sqrt(t_i). These form orthonormal free K_0 basis; injective/dense range via positive Gaussian and multiplication makes completeness. G^(1/2) psi_i=sqrt(t_i) M_0^-1 f_i. Therefore exact matrix
 <psi_i,K_g psi_j>=sqrt(t_i t_j)<f_i,exp[-(V_g−V_0)] f_j>.
Normalize entire matrix by original free vacuum t_0 (only common spectral scale, cancels all state probabilities), diagonal prefactors d_i=exp[-.5 sum e_k(n_k^++n_k^-)]. Complex oscillator coordinate u=√b z, Gaussian ground probability π^-1 exp(-|u|²) and normalized complex Hermite basis H_pq(u,u*)/sqrt(p!q!), H_pq=sum_{j<=min(p,q)}(-1)^j j! binom(p,j)binom(q,j)u^(p-j)u*^(q-j). Charge p−q. Transfer changed from continuous H, no canonical unit mass inserted.

Analytically integrate all eight hidden complex Gaussian coordinates at every vertex sample: for h_a(z)=z^T T_a z, exp(Re(y_a* h_a)−|h_a|²/4) times hidden ground law with b_h shifts dimensionless variable u_y to m_a=h_a/(2√b_h), yields weight W=exp[-Σ_a (1−1/b_h)|h_a|²/4] ≤1. Complex Hermite addition H_pq(u+m)=sum binom(p,i)binom(q,j) H_ij(u) m^(p-i)m*^(q-j); include normalization ratios. Orthogonality integrates hidden polynomial product as sum over residual hidden indices of outer products of coefficients. Vertex-only feature columns multiplied by √W, so numerical matrix is positive by construction. No approximation to hidden Gaussian integral, no fitted thermal temperature. Conditional vertex integral approximated with scrambled 10-dimensional Sobol normal samples (five complex modes), two independent scrambles at fine resolution and one coarse. Symmetrize under conjugation and exact native C3 cyclic vertex rotations (verify quartet tensor Gram invariant); D2 parity block and U1 charge. Prior parity-adapted T numerical source with exact symmetry zeros (<1e-13 removed), exact parity proof in 153916Z. C3 maps p1,2,3 sectors, reflected ±N identical. All m<=1 states in signed charge N=0,1,2, parity p0,p1, then m<=2 N0 p0 and N1 p0,p1. In m1 hidden antiparticle magnitude2 omitted for all charges; m2 controls include it. Basis dimensions 8,6,33,29,104,98, and higher 147,471,458. Finite transfer virtual mix includes actual couplings projected from same local action. Not full spatial Gauss or 24 temporal winding; no substitution for prior 143814Z ring and 153916Z infinite local canonical bound.

Numerical checks: native e_v=1.15788228732697, e_h3=2.7350902500, e_h5=2.6323764323, widths b_v=1.9160927467, b_h3=10.2490342339, b_h5=9.2396586145. m1 fine (2^14) neutral p0 top λ=.9265436168 (other scramble .9265911686); N1 p0 doublet .2823110274, p1 .2828600828. m2 fine (2^13), p0 neutral .9266261389 / .9270053777; N1 p0 .2823187513 / .2824684911, p1 .2828728297 / .2832488581. Indicative triplet preference at sampled finite cutoff, NOT certified exact ordering at g=1 since quadrature and truncation uncertainty. N2 top ~.08635–.08639, near small curvature, no claim of exact sign. Coarse/fine changes printed all spectra. Actual state preparation not derived.

Rigorous FORM of discarded spectral tail (evaluated floating): manager square completion yields K_g<=K_c free comparator hidden stiffness mu−2, so sorted eigenvalues of EACH charge/parity satisfy λ_i<=λ_i^c. Enumerate comparator counts by absolute weighted charge and parity (integer DP on occupations; no finite state approximation in counted m<=8). Relative comparator vacuum ratio exp(Dvac), Dvac=Σ(e_h−e_h,c)≈.869346. For i>rank P use sum (λ_i^c)^l, plus bound on unseen m>8:
 exp[l Dvac−(l/2)e_v(N+2(8+1))] ∏_j(1−exp[-l e_j,c/2])^-2.
Follows from splitting exponential in half, lower free excitation energy e_v total absolute charge (hidden e_h,c/2>e_v), and summing half-weight over all signed oscillator occupations. Verify first rank comparator entries lie below unseen threshold. Tail controls uncomputed FULL eigenvalues beyond rank, NOT error of retained Ritz top eigenvalues, and numerical values not interval-certified. m1 p0 charge2 at l4 tail/approximate retained trace 4.17e-5; m2 charge1 p0 l4 ~3.14e-8; at l1 tail bound large, no accurate full one-step thermodynamics. This is constructive trace-tail machinery appropriate to positive transfer, not arbitrary finite cutoff. Next use exact Gaussian moment/interval bounds on retained matrix and comparison Schur residual for top eigenvalues (or deterministic quadrature with bound), then full spatial common measure.

## 3. Operational record, BKM and entropy on one specified transfer state
For positive compression K_P define spectral preparation rho_l=K_P^l/Tr K_P^l, l=1,2,4,8 diagnostic transfer length (not selected physical inverse temperature). Compute S=-tr rho log rho, hidden free-transfer-basis number expectation for P3/P5 oscillators: explicitly basis number readout in psi_i representation, NOT physical coordinate projectors or observed channels. In N2 p0 m1 l4 numerical S=1.99952946, mean free-basis H3=.03626185,H5=.05679576. N1 p0 m2 l4 H3=.00004685,H5=.00050813. No derivation of frozen ratio or equilibrium hidden occupation. For N2 p0 l4 define a probing source exp(log rho+xi H5hat) normalized, not physical gain/temperature. Compute connected BKM matrix using logarithmic means L_ij=(p_i−p_j)/(log p_i−log p_j) and matrix elements in transfer spectral basis. Numeric BKM [[.03493641655,-.00205950352],[-.00205950352,.05260840977]], PSD; independent ±1e-4 finite source derivative [-.002059503527,.052608409826] agrees <1e-7. This is a genuine same-state susceptibility calculation with named mathematical source, not native gravity coefficient.

Construct one explicit binary quantum non-demolition readout candidate K_yes=K_P/λmax, K_no=sqrt(I−K_yes²) determined by spectral operator; λmax uses maximum contraction convention, not derived physical detector. Both outcomes retained; trace-preserving unconditioned instrument. Sector-local diagnostics first, then joint charge-restricted |N|<=2 direct sum with actual multiplicities parity p1 triple and ±N factor2, common GLOBAL contraction normalization (neutral max), zero chemical potential (charge conjugate weights), single rho_l. For a density diagonal in K spectrum, each hidden spectral index I has Bernoulli success probability s_i=(λ_i/λmax)². Overall activity E[s]=sum p_i s_i per measurement, stationary unconditional rho exactly unchanged, von Neumann entropy production zero. Repeating selected successes updates rho_l→rho_(l+2); average selective entropy loss equals classical mutual information I(I;O)=S(rho)-Σ_y p_y S(rho_y), not thermodynamic dissipation. Multiple starts uniform, one eigenstate, rho_1: exact recurrence no unconditional mixing, success conditioning changes distribution only by evidence. For general states unconditional channel dephases coherences, not a unique Gibbs state. No state-reset dynamics posited.

Important operational entropy-rate distinction: conditional on static spectral label I (QND), outcomes iid Bernoulli(s_i); unconditional record is a mixture, not iid. H(O_1...O_n)=n Σ_i p_i H_2(s_i)+I(I;O^n), with 0<=I<=S(rho), so asymptotic record entropy/step exists exactly =Σ p_i H_2(s_i), generally lower than marginal H_2(Activity). Compute exact finite binomial count mixture b_k=Σ p_i binom(n,k)s_i^k(1-s_i)^(n-k), sequence entropy H(b)+Σ b_k log binom(n,k), expected successes n Activity. Verify all identities for n=1,8,64,256. This is a finite measurement-record law in the SAME state that supplies charge traces and BKM, not a derived real-time clock. A record may accumulate activity even at zero stationary quantum entropy production. Joint l2 (m1 compression, charge-restricted): success .408680149, spectral entropy 3.36453677 nats, marginal record entropy .676374565, average conditional entropy loss .55857556, asymptotic record entropy .117799005 nats/step; n256 entropy/step .122378648; mean successes104.622118. Unconditional entropy change exactly zero. Joint l4 success .923920364, asymptotic record entropy .0247601882, marginal .269088476, charge BKM variance .088922998; l1 success .062018176, record rate .058667287. Exact conditional identity for each finite approximated spectral matrix. Joint charge fractions at l1 [0.15355,.41307,.43339], l2 [.45454,.40543,.14003], l4 [.91817,.07946,.002366], l8 [.99925,.0007493,1.74e-7]; computed after restricting to |N|<=2, not true full charge partition (tail at l1 huge). Opposite charge weights equal and mean signed charge zero, susceptibility to named signed-charge source exactly variance. No primitive arrow selected, no observed event duration in seconds or horizon area map; entropy and activity are conditional diagnostics, not physical gate closure. Dec9 ion readout counts not these eigenlabels. T1 closure requires actual shared spatial Gauss/clock and independent physical instrument selection and calibration; area scaling cannot be deduced from isolated transfer action.

## 4. T2 rotation — finite-step stress from same free transfer family
E2 conformal scale action and previous 153916Z fixed physical mass extension had different canonical dynamics. Now test the same finite-step Gaussian spacing used above on native 3D open-cube Wilson phase spectra L_f, f=-theta or pi-theta. Use native r=pi/e, scale a and declared fixed transfer duration tau (dimensionless), fixed physical mass squared mu=0,2,16,18 (the latter hypotheses from native stiffness, not derived physical masses). At fixed a, stiffness k_i=mu+r² lambda_i(L_f)/a². Mehler e_tau(k)=2 asinh(tau sqrt(k)/(2r))/tau, per model time unit, with derivative e_tau'=1/sqrt(k*(tau² k+4r²)). For fixed number of complex modes, energy U=sum e_tau(k_i), density U/(V0 a³), pressure P=−U'(a)/(3V0 a²). Then w=Σ 2(r²lambda_i/a²)e_tau'(k_i)/(3Σ e_tau(k_i)), nonnegative and <=1/3 because 2k e'(k)<=e(k) follows asinh x>=x/sqrt(1+x²). At large a fixed positive mass yields U→mode_count e_tau(mu), rho∝a^-3 and w→0; massless U∝a^-1 and w→1/3. At finite-step native tau=1 massless w differs from 1/3 at moderate a; e.g. n4,a1 .26191835, a8 .33114788. Thus fixed step changes finite-a stress compared to conformal continuous Hamiltonian; no fitted expansion scale or physical step selection. Treat step .5 only refinement/control. If scale/step are both dynamical, time-derivative of tau contributes additional work; fixed tau hypothesis explicit.

Relative flux energy moment matching: all traces powers 0..3 independent of f, ΔTr L^4=16 (#plaquettes)cos theta (<0), verified on each volume n2,4,6. For positive mu, e_tau'(k)=(1/tau) k^-1/2(k+4r²/tau²)^-1/2 completely monotone; e_tau''''<0, hence Delta U=(e''''(mu)/24)(r²/a²)^4 ΔTr L^4+O(a^-10)>0 eventually. Relative density scales a^-11, relative w→8/3, a difference of two phases not positive fluid or sound speed. Massless relative U∝a^-1. Executed 96 cases (n=2,4,6; mu=0,2,16,18; tau=1,.5; a=1,2,4,8) and analytic pressure vs independent centered finite difference dU/dlog a all match 1e-8 relative. n4,mu16,tau1,a8 U_diff per carrier 8.4168477e-12, w_rel2.6516442, leading ratio .97762658, absolute w=.0012764, rho/rho_initial=.00177270. n4,mu0,tau1,a8 rho ratio .0002816463, w_abs .33114788, w_rel .33414140. Tiny computed relative magnitudes from floating eigenspectra are diagnostic; exact expansion coefficient uses moment identity. This tied free-transfer stress to same finite-step convention, not J1 interacting full ring; cannot infer physical cosmological constant, 9/13 or acceleration. STATE exact look-elsewhere G13 invariant sectors remain a reason not to insert 4:9 cut. No chosen physical mass or timestep, no observational comparison claimed. Coordinate with E2/J1/L2: derive actual scale metric/time and interacting stress with same transfer then compare physical units or independently normalized observable. No assumption of hidden entropy horizon identity.

## 5. Manager register and closure criteria
- T1 finite-step contact owner Entropy Dynamics, checker Exact Certification: independently replay interval N>=115 and comparison, distinguish canonical N>=94; extend finite coupling with certified top eigenvalue intervals via deterministic vertex quadrature, exact comparator tail and joint spatial gauge flux. Derive orientation lifting at N>=4 and physical pressure with bounded errors; do not use sampled p1>p0 as proof. V1 current canonical charge2 interval work is compatible but different model. Existing 143814Z spatial recoil m1 remains truncated; no claim to have solved finite-step spatial analogue.
- T1 clock/entropy owner Entropy Dynamics, checker Exact Certification, dependencies J1/A2/E1 plus physical measurement D1: derive actual monitored instrument from native joint unitary or transfer with common spatial state, count event intensity and record entropy rate (mixture distinction) rather than assign temperature. Need physical time unit and horizon area response; evidence is jointly predicted event rate/entropy/area with verified detector/measure. Current QND is explicit conditional measurement, not selected physical.
- T2 stress owner Entropy Dynamics, checker Exact Certification with E2/L2/J1: independently identify scale, finite step and mass units; compute actual coupled scale/phase stress and physical abundance before observational comparison. Current finite-step Gaussian branch has positive absolute pressure and cannot provide constant-density vacuum without new scale source. Keep 9/13 unselected. Full programme open.
- No user-facing notification: results are model mathematics and numerical candidate measurements, not independently validated physical mechanism.

## Reproduction
Source dependencies unchanged: previous own 133319Z commit 6c1493bdfafe208b651eac305c057d3bf2fa2890 REPORT.md code entropy_nonrwa_density.py SHA256 cb3f10d8f29905c7cac05a0db2eea9b4bf46564538bc795965102cd32bb077e1; 143814Z 42331d47060519dae1ca66df6286bfc20520548c REPORT.md code entropy_contact_finite_parity.py SHA256 e6a836bbf6ff63756a9d6c7e647549e702756de7d15290a90ef74b143e62f9b1 and entropy_expansion_budget.py SHA256 72bbdb321aeeee5e7ef2b983c39d44509cdbabd0a012634e58e50e08edd95711. Sibling exact_certification 150723Z public payload d8a321ab6a0c1bd5e16094750f32c2d35821e4b9 REPORT 221ccf613a073ff48c06feb90598a867886d5df3, extract cert.py as entropy_v1_cert_1539.py SHA256 c591b5354c2620183d20149e190a87c1c322c5b778323cd383983b037f3fafab. Original git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py. Save three scripts below alongside those dependencies. Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u entropy_finite_transfer_measure.py nov7.py and same with higher argument; then python -u entropy_transfer_contact_bound.py, then entropy_transfer_stress.py. The higher run preceded adding extra joint/BKM record diagnostics (higher skips joint record loop and no N2 so numeric operator unchanged). All final runs exited zero/all reached assertions passed; exact arithmetic only in contact certificate, others numerical. Initial lower-resolution test successful, final repeated with BKM and global record. Code SHA256 d3d8ba42077740a7c183197606783efdb2ea31cca11bb246bcfbebd27d4c139f (measure), e8f4308846008faaa61b063707a1ec2c879f171f2a16418a61dd78187197cfab (bound), effd606c7a37455829ab37b6c918e3f0a84a28f53426ae4947a1a49555f9e930 (stress). No external CI or physical validation. Exact local stdout below, last digits of numerical runs may vary.

### entropy_finite_transfer_measure.py
```python
"""Finite-step NOV7 transfer: conditional hidden integration, charge entropy.
Requires prior entropy_contact_finite_parity.py and its source dependencies.
OPENBLAS_NUM_THREADS=1 python -u entropy_finite_transfer_measure.py nov7.py
"""
import sys,itertools,math
from pathlib import Path
from functools import lru_cache
import numpy as np
from scipy.linalg import eigh
from scipy.special import ndtri
from scipy.stats import qmc
# exact pinned original source geometry; parity-adapted tensor from prior run
exec(Path(__file__).with_name('entropy_contact_finite_parity.py').read_text().split('def matrices(')[0])
from collections import Counter
r=float(r);mu=np.repeat([18.,16.],4);kappa=np.r_[np.repeat(2.,5),mu]
eta=np.arccosh(1+kappa/(2*r*r));width=np.sqrt(kappa*(r*r+kappa/4))
epc=np.arccosh(1+np.r_[np.repeat(2.,5),mu-2]/(2*r*r));Dvac=np.sum(eta-epc)
v=eta[0];assert min(eta[5:])>2*v and min(epc[5:])>2*v
print('Mehler steps',eta.tolist(),'widths',width.tolist(),'comparison vacuum log ratio',Dvac,flush=True)
T0=T.copy();G=np.eye(5);G[:2,:2]=[[-.5,-np.sqrt(3)/2],[np.sqrt(3)/2,-.5]];G[2:,2:]=[[0,1,0],[0,0,1],[1,0,0]]
for Q0 in (T0[:4],T0[4:]):
 A0=Q0.reshape(4,-1);A1=np.einsum('aij,ik,jl->akl',Q0,G,G).reshape(4,-1)
 assert np.linalg.norm(A0.T@A0-A1.T@A1)<1e-10
def state_basis(N,m,p):
 return [a+b for j in range(m+1) for a in configs(N+j) for b in configs(j) if par(a)^par(b)==p]
def herm(u,p,q):
 return sum((-1)**k*math.factorial(k)*math.comb(p,k)*math.comb(q,k)*u**(p-k)*u.conj()**(q-k) for k in range(min(p,q)+1))/np.sqrt(math.factorial(p)*math.factorial(q))
def hcoeff(p,q,i,j,m):
 return math.comb(p,i)*math.comb(q,j)*np.sqrt(math.factorial(i)*math.factorial(j)/(math.factorial(p)*math.factorial(q)))*m**(p-i)*m.conj()**(q-j)
def gram(states,z):
 ns=len(z);n=len(states);a=np.asarray(states);vertex=z/np.sqrt(width[:5]);h=np.einsum('aij,ni,nj->na',T0,vertex,vertex)
 shifts=h/(2*np.sqrt(width[5:]));W=np.exp(-np.sum((1-1/width[5:])*abs(h)**2,axis=1)/4)
 assert np.max(W)<=1+1e-14
 # hidden conditional Hermite displacement: sum outer products of
 # orthonormal hidden residual modes. The shared factor W analytically
 # integrates all hidden Gaussian coordinates, exact for given z.
 feat={};groups={}
 for j,b in enumerate(states):
  vi=tuple((b[i],b[13+i]) for i in range(5))
  if vi not in feat:
   x=np.ones(ns,complex)
   for i,(p,q) in enumerate(vi):
    if p or q:x*=herm(z[:,i],p,q)
   feat[vi]=x
  hstate=tuple((b[5+i],b[18+i]) for i in range(8))
  for hs in itertools.product(*[[(u,v) for u in range(p+1) for v in range(q+1)] for p,q in hstate]):
   x=feat[vi].copy()
   for i,((p,q),(u,w)) in enumerate(zip(hstate,hs)):
    if p or q:x*=hcoeff(p,q,u,w,shifts[:,i])
   groups.setdefault(hs,[]).append((j,x))
 out=np.zeros((n,n))
 for g0 in groups.values():
  ix=[i for i,_ in g0]
  X=np.column_stack([x for _,x in g0])*np.sqrt(W)[:,None]
  # conjugation symmetrization: exact real matrix in this basis.
  out[np.ix_(ix,ix)]+=(X.conj().T@X).real/ns
 return out
def block(states,pow,seed,phase_average=True):
 x=qmc.Sobol(10,scramble=True,seed=seed).random_base2(pow)
 x=ndtri(np.clip(x,1e-15,1-1e-15));z=(x[:,:5]+1j*x[:,5:])/np.sqrt(2)
 n=len(states);M=np.zeros((n,n));nrot=3 if phase_average else 1
 for kk in range(nrot):
  M+=gram(states,z)/nrot;z=z@G.T
 a=np.asarray(states);d=np.exp(-.5*(a@np.tile(eta,2)))
 K=d[:,None]*M*d[None,:];assert np.max(abs(K-K.T))<1e-12
 y,U=eigh(K);assert y.min()>-1e-11
 return y[::-1],U[:,::-1],K
# Comparator counting by charge and D2 labels; all charge weights 1 or2.
def count(maxQ,eps):
 dp=Counter({(0,0,0,0,0):1})
 for j,w0 in enumerate(weights):
  new=Counter()
  for (q,h,nv,n3,n5),c0 in dp.items():
   for k in range((maxQ-q)//w0+1):
    z=(q+w0*k,h^(int(chars[j]) if k%2 else 0),nv+(k if j<5 else 0),n3+(k if 5<=j<9 else 0),n5+(k if j>=9 else 0))
    new[z]+=c0
  dp=new
 return dp
def comp(N,p,l,rank,Mcut=8):
 dp=count(N+Mcut,epc);by={}
 for (q,h,nv,n3,n5),k in dp.items():by.setdefault((q,h),[]).append((nv,n3,n5,k))
 out=Counter()
 for m in range(Mcut+1):
  for h in range(4):
   for a,b,c,k in by.get((N+m,h),[]):
    for d,e,f,j in by.get((m,h^p),[]):out[a+d,b+e,c+f]+=k*j
 ls=sorted((a*epc[0]+b*epc[5]+c*epc[9],n) for (a,b,c),n in out.items())
 # Excluded m beyond Mcut has energy >= v*(N+2(Mcut+1)).
 left=rank;tail=0;last=0
 for E,n in ls:
  k=min(left,n);left-=k;n-=k
  if k:last=E
  tail+=n*np.exp(l*(Dvac-E))
 assert left==0 and last<v*(N+2*(Mcut+1))
 extra=np.exp(l*(Dvac-.5*v*(N+2*(Mcut+1))))*np.prod((1-np.exp(-.5*l*epc))**-2)
 return tail+extra
def ent(p):
 p=np.asarray(p);p=p[p>1e-15];return -p@np.log(p)
def measure(N,p,states,y,U):
 a=np.asarray(states);h3=a[:,5:9].sum(1)+a[:,18:22].sum(1);h5=a[:,9:13].sum(1)+a[:,22:26].sum(1)
 read=np.stack([(abs(U)**2).T@h3,(abs(U)**2).T@h5],axis=1)
 for l in (1,2,4,8):
  raw=y**l;z=raw.sum();pr=raw/z;tail=comp(N,p,l,len(y));h=ent(pr)
  # Same positive operator instrument with maximum-effect Kraus K/top.
  # Both outcomes are kept; no external rate or reset.
  success=(y/y[0])**2;suc=pr@success
  post1=pr*success/suc;post0=pr*(1-success)/max(1-suc,1e-300)
  average=suc*ent(post1)+(1-suc)*ent(post0)
  Iobs=h-average
  assert Iobs>=-1e-10 and abs(np.sum(post1)*suc+np.sum(post0)*(1-suc)-1)<1e-10
  # unconditional measurement leaves spectral distribution exactly invariant
  assert np.max(abs(suc*post1+(1-suc)*post0-pr))<1e-10
  print('measure N,p,l',N,p,l,'trace',z,'S',h,'hidden free basis averages',(pr@read).tolist(),'omitted comparator trace tail',tail,'relative tail/ritz',tail/z,'success per step',suc,'record H',ent([suc,1-suc]),'mean conditional S loss',Iobs,flush=True)
  if l==4 and N==2 and p==0:
   # BKM response of declared free-transfer basis occupation observables.
   # These are not native P3/P5 coordinate projectors or physical sources.
   A=[U.T@(z[:,None]*U) for z in (h3,h5)]
   logp=np.log(pr);dd=logp[:,None]-logp[None,:];num=pr[:,None]-pr[None,:]
   L=np.where(abs(dd)<1e-10,(pr[:,None]+pr[None,:])/2,np.divide(num,dd,out=np.zeros_like(num),where=abs(dd)>=1e-10))
   means=pr@read;B=np.array([[np.sum(L*x*z.T)-means[i]*means[j] for j,z in enumerate(A)] for i,x in enumerate(A)])
   assert np.linalg.eigvalsh(B).min()>-1e-10
   def response(t):
    d,W=eigh(np.diag(logp)+t*A[1]);q=np.exp(d-d.max());q/=q.sum()
    return np.array([q@np.diag(W.T@x@W) for x in A])
   fd=(response(1e-4)-response(-1e-4))/2e-4
   assert np.max(abs(fd-B[:,1]))<1e-7
   print('BKM N2 p0 l4',B.tolist(),'independent perturbation response to declared hidden5 source',fd.tolist(),flush=True)
 # Different initialized spectral distributions: outcome frequencies and
 # postselection are not autonomous thermalization.
 for tag,pr in [('uniform',np.ones(len(y))/len(y)),('one eigenvector',np.eye(1,len(y),min(1,len(y)-1)).ravel()),('one-step',y/y.sum())]:
  succ=(y/y[0])**2;rate=pr@succ
  q0=pr.copy();q1=pr.copy()
  for _ in range(8):
   q1*=succ;q1/=q1.sum()
  print('initial',N,p,tag,'success0',rate,'S before',ent(q0),'after 8 successful steps',ent(q1),'unconditional initial S invariant',ent(q0),flush=True)
 return y
results={};higher=len(sys.argv)>2 and sys.argv[2]=='higher'
cases=[(0,2,0),(1,2,0),(1,2,1)] if higher else [(0,1,0),(0,1,1),(1,1,0),(1,1,1),(2,1,0),(2,1,1)]
for N,m,p in cases:
 st=state_basis(N,m,p);assert len(st)>0
 z0,u0,_=block(st,12,314159);z1,u1,K=block(st,13 if higher else 14,271828);z2,u2,_=block(st,13 if higher else 14,161803)
 print('sector N,m,p,n',N,m,p,len(st),'top coarse/fineA/fineB',z0[:4].tolist(),z1[:4].tolist(),z2[:4].tolist(),'refinement spectral max',max(abs(z1-z0)),max(abs(z1-z2)),flush=True)
 results[N,p]=measure(N,p,st,z1,u1)
for l in (() if higher else (1,2,4,8)):
 Z=np.array([np.sum(results[N,0]**l)+3*np.sum(results[N,1]**l) for N in (0,1,2)])
 # diagnostic only, no full charge ensemble or chemical potential chosen
 p=Z*np.array([1,2,2]);p/=p.sum()
 print('charge restricted |N|<=2, transfer length',l,'sector traces',Z.tolist(),'absolute charge fractions',p.tolist(),'S charge only',ent(p),flush=True)
 # One joint spectrum, one global contraction normalization, all sectors.
 z=np.concatenate([np.tile(results[N,p],(1 if N==0 else 2)*(1 if p==0 else 3)) for N in (0,1,2) for p in (0,1)])
 n=np.concatenate([np.full(len(results[N,p])*(1 if N==0 else 2)*(1 if p==0 else 3),N) for N in (0,1,2) for p in (0,1)])
 pr=z**l;pr/=pr.sum();suc=(z/z.max())**2;rate=pr@suc
 yes=pr*suc/rate;no=pr*(1-suc)/(1-rate);assert np.max(abs(rate*yes+(1-rate)*no-pr))<1e-10
 nfrac=np.bincount(n,weights=pr,minlength=3);assert np.max(abs(nfrac-p))<1e-10
 assert abs(np.sum(pr*n*n)-np.dot(p,np.arange(3)**2))<1e-10
 print('joint clock l',l,'activity success',rate,'failure',1-rate,'S spectral',ent(pr),'record H',ent([rate,1-rate]),'mean conditional entropy loss',ent(pr)-rate*ent(yes)-(1-rate)*ent(no),'unconditional S change',0.,'charge BKM variance',np.dot(p,np.arange(3)**2),'charge fractions upon success',np.bincount(n,weights=yes,minlength=3).tolist(),flush=True)
 # Repeated QND record is a mixture of Bernoulli processes, not iid
 # with mean rate. The exact finite record entropy includes correlations.
 from scipy.stats import binom
 from scipy.special import gammaln
 asym=float(sum(pr[i]*ent([z,1-z]) for i,z in enumerate(suc)))
 for length in (1,8,64,256):
  k=np.arange(length+1);dist=binom.pmf(k[:,None],length,np.clip(suc,0,1)[None,:])@pr
  assert abs(dist.sum()-1)<1e-10
  logC=gammaln(length+1)-gammaln(k+1)-gammaln(length-k+1)
  H=ent(dist)+dist@logC;info=H-length*asym
  assert -1e-8<=info<=ent(pr)+1e-8
  assert abs(k@dist/length-rate)<1e-10
  print('joint record length',l,length,'H/length',H/length,'asymptotic entropy/step',asym,'record-spectrum information',info,'mean successes',k@dist,flush=True)
print('ALL REACHED ASSERTIONS PASSED; numerical quadrature and conditional readout.',flush=True)
```

### entropy_transfer_contact_bound.py
```python
"""Exact finite-step contact sufficient occupancy from prior K4 bound.
Uses independent V1 interval geometry cert unchanged.
"""
import entropy_v1_cert_1539 as c
from fractions import Fraction as F
from math import factorial
s=c.s;I=c.I;D=c.D
def arctan_inv(q,n):
 x=F(1,q);p=sum((-1)**k*x**(2*k+1)/F(2*k+1) for k in range(n));v=p+(-1)**n*x**(2*n+1)/F(2*n+1)
 return (min(p,v),max(p,v))
u,v=arctan_inv(5,32);x,y=arctan_inv(239,12);p0,p1=16*u-4*y,16*v-4*x
e0=sum(F(1,factorial(k)) for k in range(31));e1=e0+F(32,31*factorial(31))
def fi(q):return I.rat(q.numerator,q.denominator)
R=I(fi(p0/e1).l,fi(p1/e0).h);RR=R*R;one=I.rat(1);two=I.rat(2);four=I.rat(4)
assert R.l>D and 3*R.h<4*D
Lv=one+RR.inv();Sv=(Lv*Lv-one).sqrt();Cv2=two*Lv*Lv-one;Sv2=two*Lv*Sv
bv2=two*RR+one
Af=s.Matrix(20,20,lambda j,k:int(j!=k and len(set(c.f[j])&set(c.f[k]))==2))
Lf=3*s.eye(20)-Af;P3=c.Ph*(5*s.eye(20)-Lf)/2;P5=c.Ph*(Lf-3*s.eye(20))/2
weights=[];Ls=[];Ms=[]
for mu,P in ((18,P3),(16,P5)):
 m=I.rat(mu);Ch=one+m*(two*RR).inv();Sh=(Ch*Ch-one).sqrt()
 Cplus=Ch*Cv2+Sh*Sv2;Splus=Sh*Cv2+Ch*Sv2
 w_h=(Ch+one)*Sh.inv()*I.rat(1,2);w_plus=(Cplus+one)*Splus.inv()*I.rat(1,2)
 bh=(m*(RR+m*I.rat(1,4))).sqrt()
 cstep=(one-two*(m-I.rat(8)-four*RR.inv()).inv())*(four*bv2).inv()
 ccanonical=(one-two*(m-I.rat(8)).inv())*I.rat(1,8)
 ell=(one-(w_h+w_plus)*bh.inv())*bv2.inv()
 Q=c.mat(P);M=c.mm(c.mm(c.tr(c.R),[[a*b for a,b in zip(x,y)] for x,y in zip(Q,c.W)]),c.R)
 # Diagonal doublet/triplet by proven A4; their exact means.
 md=(M[0][0]+M[1][1])*I.rat(1,2);mt=sum((M[j][j] for j in range(2,5)),I(0))*I.rat(1,3)
 Ls.append(ell*(md-mt));Ms.append((md,mt));weights.append(cstep*ccanonical.inv())
 print('mu',mu,'cstep',cstep,'canonical',ccanonical,'ratio',weights[-1],'ell',ell,'M doublet/triplet',md,mt,flush=True)
ratio=I(min(z.l for z in weights),min(z.h for z in weights))
gap=sum(Ls,I(0));assert gap.l>0 and ratio.l>0
# Use the manager-certified K4 >= 147/10^6 n_t for canonical contact.
# Any N>=4: each pair occurs binom(N-2,2) times in 4-subsets and
# each single occurs binom(N-1,3) times; ratio (N-1)/3.
bound=I.rat(147,10**6)*ratio
n=4
while (bound*I.rat(n-1,3)).l<=gap.h:n+=1
print('finite-step min pair ratio',ratio,'one-body advantage',gap,'four-body transverse bound',bound,'sufficient N',n,flush=True)
assert (bound*I.rat(n-1,3)).l>gap.h
assert (bound*I.rat(n-2,3)).l<=gap.h
print('All exact assertions passed; one-body plus second-order contact only.')
```

### entropy_transfer_stress.py
```python
"""T2 finite-step Gaussian transfer stress, native cube phases.
Fixed step and fixed physical mass are declared alternative hypotheses.
No measured inputs. Uses prior archived cube reconstruction.
"""
from pathlib import Path
import numpy as np
from math import comb
exec(Path(__file__).with_name('entropy_expansion_budget.py').read_text().split('for n in (2,4,6):')[0])
r2=np.longdouble(alpha)**2
def e(k,t):
 return 2*np.arcsinh(t*np.sqrt(k)/(2*np.sqrt(r2)))/t
def derivative(k,t):
 return 1/np.sqrt(k*(t*t*k+4*r2))
def e4(mu,t):
 A=4*r2/t**2
 def rising(n):return np.prod(np.arange(n,dtype=np.longdouble)+.5)
 return -sum(comb(3,j)*rising(j)*rising(3-j)*mu**(-j-.5)*(mu+A)**(-(3-j)-.5) for j in range(4))/t
for n in (2,4,6):
 p=np.linalg.eigvalsh(lap(n,-theta)).astype(np.longdouble)
 q=np.linalg.eigvalsh(lap(n,pi-theta)).astype(np.longdouble)
 for j in range(4):assert abs(np.sum(p**j-q**j))<1e-7
 d4=np.sum(p**4-q**4);exact=16*3*n*(n-1)**2*np.cos(theta);assert abs(d4-exact)<1e-7
 for mass in (0,2,16,18):
  for t in (1.,.5):
   first=None
   for a in (1.,2.,4.,8.):
    b=r2/a**2;k=mass+b*p;j=mass+b*q
    U=e(k,t).mean();V=e(j,t).mean()
    pressure=(2*b*p*derivative(k,t)).mean()/3
    delta=np.mean(e(k,t)-e(j,t));dp=np.mean(2*b*(p*derivative(k,t)-q*derivative(j,t)))/3
    if first is None:first=U
    w=pressure/U
    assert 0<=w<=1/3+1e-12
    # independently check the derivative of energy (not density).
    ep=e(mass+r2/(a*np.exp(1e-5))**2*p,t).mean()
    em=e(mass+r2/(a*np.exp(-1e-5))**2*p,t).mean()
    assert abs(-(ep-em)/(6e-5)-pressure)<1e-8*U
    leading=float(e4(mass,t)*b**4*d4/(24*n**3)) if mass else float(np.mean(np.sqrt(p)-np.sqrt(q))/a)
    print('n,mass,step,a',n,mass,t,a,'w',float(w),'rho/rho_initial',float(U/(first*a**3)),'relative U',float(delta),'relative w',float(dp/delta),'leading ratio',float(delta/leading),flush=True)
    assert delta>0
print('ALL REACHED ASSERTIONS PASSED. Conditional finite-step Gaussian stress.')
```

### Transfer and record final exact local stdout
```text
parity adapted T nnz 44 M [0.13746779958527935, 0.13746779958527916, 0.12739440061214757, 0.12739440061214738, 0.12739440061214807]
Mehler steps [1.1578822873269692, 1.1578822873269692, 1.1578822873269692, 1.1578822873269692, 1.1578822873269692, 2.735090250017087, 2.735090250017087, 2.735090250017087, 2.735090250017087, 2.632376432256414, 2.632376432256414, 2.632376432256414, 2.632376432256414] widths [1.9160927467399629, 1.9160927467399629, 1.9160927467399629, 1.9160927467399629, 1.9160927467399629, 10.249034233867377, 10.249034233867377, 10.249034233867377, 10.249034233867377, 9.239658614520126, 9.239658614520126, 9.239658614520126, 9.239658614520126] comparison vacuum log ratio 0.869346020534703
sector N,m,p,n 0 1 0 8 top coarse/fineA/fineB [0.926449998321158, 0.08711206914749306, 0.08711206914749298, 0.08604249397068153] [0.9265436167997531, 0.08701110371824633, 0.08659881100439171, 0.08659881100439167] [0.9265911685668101, 0.08723594436788604, 0.08666439825612891, 0.08666439825612886] refinement spectral max 0.0005563170337101325 0.00022484064963970707
measure N,p,l 0 0 1 trace 1.525404770660348 S 1.4338002737039026 hidden free basis averages [0.0, 0.0] omitted comparator trace tail 55.7411438950337 relative tail/ritz 36.5418707002623 success per step 0.6107575329960949 record H 0.6684080267177698 mean conditional S loss 0.6491189530441417
measure N,p,l 0 0 2 trace 0.9097272932699239 S 0.3263335073149324 hidden free basis averages [0.0, 0.0] omitted comparator trace tail 0.06144788765540063 relative tail/ritz 0.0675453931194395 success per step 0.944151529646274 record H 0.21538822902535557 mean conditional S loss 0.21261967652207397
measure N,p,l 0 0 4 trace 0.737368638477328 S 0.0053599511820117485 hidden free basis averages [0.0, 0.0] omitted comparator trace tail 2.5348958174194127e-05 relative tail/ritz 3.437759195528023e-05 success per step 0.9994951731081327 record H 0.0043369892932227415 mean conditional S loss 0.004311946526713809
measure N,p,l 0 0 8 trace 0.5431589794458505 S 7.456677952618746e-07 hidden free basis averages [0.0, 0.0] omitted comparator trace tail 6.082399233533764e-12 relative tail/ritz 1.119819327987404e-11 success per step 0.9999999631211743 record H 6.68083096413811e-07 mean conditional S loss 6.66251194682386e-07
initial 0 0 uniform success0 0.1324614487168623 S before 2.0794415416798357 after 8 successful steps 2.2204460492503126e-16 unconditional initial S invariant 2.0794415416798357
initial 0 0 one eigenvector success0 0.008818964987241861 S before 0.0 after 8 successful steps 0.0 unconditional initial S invariant 0.0
initial 0 0 one-step success0 0.6107575329960949 S before 1.4338002737039026 after 8 successful steps 0.0 unconditional initial S invariant 1.4338002737039026
sector N,m,p,n 0 1 1 6 top coarse/fineA/fineB [0.08698563342290123, 0.08657701583477836, 0.08619372364254299, 0.08474281303051309] [0.08705667990402977, 0.08672533692764677, 0.08624290684666486, 0.08487245000014286] [0.0870803001195489, 0.08668035171918893, 0.08623432641392334, 0.0848095713856302] refinement spectral max 0.00043794591985589493 0.00011713907214244701
measure N,p,l 0 1 1 trace 0.513910641058781 S 1.791683273763669 hidden free basis averages [0.0, 0.0] omitted comparator trace tail 55.49314206026732 relative tail/ritz 107.9820840952776 success per step 0.9684276527604758 record H 0.14016602427810276 mean conditional S loss 0.011964892327721799
measure N,p,l 0 1 2 trace 0.04402406828785185 S 1.7914545036111305 hidden free basis averages [0.0, 0.0] omitted comparator trace tail 0.056539761633894035 relative tail/ritz 1.2842920664262145 success per step 0.9687232644217948 record H 0.13915259628587628 mean conditional S loss 0.01203623275559651
measure N,p,l 0 1 4 trace 0.000323216932217885 S 1.790538634549948 hidden free basis averages [0.0, 0.0] omitted comparator trace tail 2.2726538258462194e-05 relative tail/ritz 0.07031357578489088 success per step 0.9693150267317666 record H 0.1371151999919372 mean conditional S loss 0.01217191621576652
measure N,p,l 0 1 8 trace 1.7454102876158342e-08 S 1.7868763330423607 hidden free basis averages [0.0, 0.0] omitted comparator trace tail 5.3184235574592905e-12 relative tail/ritz 0.0003047090758657129 success per step 0.9704984523869779 record H 0.1330052064035579 mean conditional S loss 0.012414076524637663
initial 0 1 uniform success0 0.9681323278842164 S before 1.7917594692280547 after 8 successful steps 1.772354992962016 unconditional initial S invariant 1.7917594692280547
initial 0 1 one eigenvector success0 0.9924023654229054 S before 0.0 after 8 successful steps 0.0 unconditional initial S invariant 0.0
initial 0 1 one-step success0 0.9684276527604758 S before 1.791683273763669 after 8 successful steps 1.7698848049454186 unconditional initial S invariant 1.791683273763669
sector N,m,p,n 1 1 0 33 top coarse/fineA/fineB [0.2821632406836341, 0.2821632406836338, 0.02718870087680767, 0.027001383240091346] [0.2823110274052532, 0.28231102740525305, 0.026905158925189784, 0.026905158925189777] [0.28232188730975627, 0.28232188730975616, 0.027059436188182826, 0.027059436188182826] refinement spectral max 0.0008216823154427733 0.00036673735234302174
measure N,p,l 1 0 1 trace 1.3020453702375254 S 2.9243030257702496 hidden free basis averages [0.07035608447333408, 0.07825060345866111] omitted comparator trace tail 33.72785592379209 relative tail/ritz 25.903748590296274 success per step 0.43787925842841713 record H 0.6854092281701384 mean conditional S loss 0.6605721394281896
measure N,p,l 1 0 2 trace 0.17726554993186225 S 1.2926974038206436 hidden free basis averages [0.009469282366363591, 0.011979083883561762] omitted comparator trace tail 0.017172235691836363 relative tail/ritz 0.09687294400089057 success per step 0.899986206655369 record H 0.3251132794103386 mean conditional S loss 0.32058370674010683
measure N,p,l 1 0 4 trace 0.012714985838709433 S 0.7023583821794241 hidden free basis averages [4.54192444696507e-05, 0.0003714784213995147] omitted comparator trace tail 6.491719053167755e-07 relative tail/ritz 5.105565303426765e-05 success per step 0.9991449394814859 record H 0.006895131628035192 mean conditional S loss 0.0068549579129862925
measure N,p,l 1 0 8 trace 8.06961399070666e-05 S 0.6931483317533598 hidden free basis averages [1.100872388393829e-06, 0.0003030466734230267] omitted comparator trace tail 1.3701068204912169e-15 relative tail/ritz 1.6978591814541503e-11 success per step 0.9999999433555593 record H 1.0018403120294547e-06 mean conditional S loss 9.9907557371548e-07
initial 1 0 uniform success0 0.06739919622789203 S before 3.4965075614664802 after 8 successful steps 0.6931471805599453 unconditional initial S invariant 3.4965075614664802
initial 1 0 one eigenvector success0 0.9999999999999989 S before 0.0 after 8 successful steps 0.0 unconditional initial S invariant 0.0
initial 1 0 one-step success0 0.43787925842841713 S before 2.9243030257702496 after 8 successful steps 0.6931471805599453 unconditional initial S invariant 2.9243030257702496
sector N,m,p,n 1 1 1 29 top coarse/fineA/fineB [0.282905631868996, 0.02750671573280091, 0.027170810716967017, 0.02690943867772939] [0.2828600828094955, 0.02688410886372731, 0.026593951214107174, 0.02640780030037814] [0.2828759420343018, 0.026899758971673994, 0.02682067371628337, 0.02668204725035314] refinement spectral max 0.0006226068690736025 0.00027424694997500026
measure N,p,l 1 1 1 trace 0.9411451000836677 S 2.93503830217672 hidden free basis averages [0.09733564354651715, 0.10816979165388264] omitted comparator trace tail 33.63774665045489 relative tail/ritz 35.741297115040496 success per step 0.3056534546330206 record H 0.6155786329319982 mean conditional S loss 0.585537894422012
measure N,p,l 1 1 2 trace 0.09578588736584236 S 0.9901726790774535 hidden free basis averages [0.01752547162450479, 0.021899068164083064] omitted comparator trace tail 0.016680912092385883 relative tail/ritz 0.17414791000134708 success per step 0.8365377563335075 record H 0.445366731563378 mean conditional S loss 0.43810600394075383
measure N,p,l 1 1 4 trace 0.006411068283003968 S 0.01589060759569192 hidden free basis averages [9.175289333953398e-05, 0.0004136395791987765] omitted comparator trace tail 6.236270461096143e-07 relative tail/ritz 9.727349929541038e-05 success per step 0.9985304822866713 record H 0.011053838469994845 mean conditional S loss 0.010985919839369664
measure N,p,l 1 1 8 trace 4.098013215344631e-05 S 1.915009745817288e-06 hidden free basis averages [3.864955324180953e-06, 0.0002778077026274233] omitted comparator trace tail 1.2976324534928163e-15 relative tail/ritz 3.166491627293811e-11 success per step 0.9999999060576481 record H 1.613984512416829e-06 mean conditional S loss 1.6094582078797845e-06
initial 1 1 uniform success0 0.04128194973017562 S before 3.367295829986472 after 8 successful steps 4.440892098500625e-16 unconditional initial S invariant 3.367295829986472
initial 1 1 one eigenvector success0 0.009033331798008038 S before 0.0 after 8 successful steps 0.0 unconditional initial S invariant 0.0
initial 1 1 one-step success0 0.3056534546330206 S before 2.93503830217672 after 8 successful steps 0.0 unconditional initial S invariant 2.93503830217672
sector N,m,p,n 2 1 0 104 top coarse/fineA/fineB [0.08683683546518393, 0.086361252778154, 0.08636125277815397, 0.08562645261066078] [0.08635006740024662, 0.0863500674002466, 0.08623608490765831, 0.08605185591036331] [0.08637321224269723, 0.08637321224269719, 0.08627202688967338, 0.08614545420684237] refinement spectral max 0.0005876859071694725 0.000168741746319233
measure N,p,l 2 0 1 trace 1.2951612310484375 S 4.014505721446271 hidden free basis averages [0.15367165273746802, 0.17097741567998495] omitted comparator trace tail 20.510352840689592 relative tail/ritz 15.836138659035054 success per step 0.4514725864091025 record H 0.6884299386848598 mean conditional S loss 0.5868331861864453
measure N,p,l 2 0 2 trace 0.05694613099519576 S 2.5258247714310222 hidden free basis averages [0.07704092869605239, 0.09578205587847509] omitted comparator trace tail 0.004404090808867046 relative tail/ritz 0.07733784072597655 success per step 0.8506527670040083 record H 0.42157512447214535 mean conditional S loss 0.29348522962518553
measure N,p,l 2 0 4 trace 0.00036119514457294674 S 1.9995294558802696 hidden free basis averages [0.03626184895756332, 0.05679576014230111] omitted comparator trace tail 1.5074600978617483e-08 relative tail/ritz 4.173533671511752e-05 success per step 0.9524427469329334 record H 0.1912589199070091 mean conditional S loss 0.09708649295658534
BKM N2 p0 l4 [[0.034936416552975955, -0.0020595035249111214], [-0.0020595035249111214, 0.052608409767423446]] independent perturbation response to declared hidden5 source [-0.0020595035272671924, 0.052608409826480906]
measure N,p,l 2 0 8 trace 1.8561508663649126e-08 S 1.8880569500124973 hidden free basis averages [0.009234891505286606, 0.02486213924721509] omitted comparator trace tail 2.7941090378708453e-19 relative tail/ritz 1.5053243184606166e-11 success per step 0.9804806417777682 record H 0.09616260176447497 mean conditional S loss 0.04173025580724499
initial 2 0 uniform success0 0.07343540962541813 S before 4.6443908991413725 after 8 successful steps 1.8054978550639793 unconditional initial S invariant 4.6443908991413725
initial 2 0 one eigenvector success0 0.9999999999999998 S before 0.0 after 8 successful steps 0.0 unconditional initial S invariant 0.0
initial 2 0 one-step success0 0.4514725864091025 S before 4.014505721446271 after 8 successful steps 1.80177529617095 unconditional initial S invariant 4.014505721446271
sector N,m,p,n 2 1 1 98 top coarse/fineA/fineB [0.08637439825594859, 0.08614753544084386, 0.08528488465568533, 0.06610625925067332] [0.0863850243784184, 0.08620132020304566, 0.08547880279866817, 0.06611666467837221] [0.08636900171362392, 0.08615837504780967, 0.08539421205994109, 0.06611810112758404] refinement spectral max 0.0006197593842335331 0.0001029670358849849
measure N,p,l 2 1 1 trace 1.0110907990037283 S 4.074002196476609 hidden free basis averages [0.19684467379806986, 0.21885223726964015] omitted comparator trace tail 20.44321069367289 relative tail/ritz 20.21896620344728 success per step 0.32425807434395043 record H 0.630037509100621 mean conditional S loss 0.5093689847978107
measure N,p,l 2 1 2 trace 0.0345105061781678 S 2.3110126687666734 hidden free basis averages [0.12711857275346358, 0.15762229061663577] omitted comparator trace tail 0.0042853092706008015 relative tail/ritz 0.12417404857746751 success per step 0.7637198872925107 record H 0.5467540230237699 mean conditional S loss 0.3558275623061846
measure N,p,l 2 1 4 trace 0.00019668097357012574 S 1.4869690809414495 hidden free basis averages [0.06657612663547133, 0.10368816862426741] omitted comparator trace tail 1.453092132679913e-08 relative tail/ritz 7.388066605038537e-05 success per step 0.9175386135592936 record H 0.284740153408762 mean conditional S loss 0.13754912622073912
measure N,p,l 2 1 8 trace 9.535675038376164e-09 S 1.2877773237915722 hidden free basis averages [0.01794638945404532, 0.04760899027000221] omitted comparator trace tail 2.6545047933206634e-19 relative tail/ritz 2.7837618025338044e-11 success per step 0.9673136248770914 record H 0.14395971053793274 mean conditional S loss 0.0665030624996672
initial 2 1 uniform success0 0.047189821361205184 S before 4.584967478670571 after 8 successful steps 1.1288448024197408 unconditional initial S invariant 4.584967478670571
initial 2 1 one eigenvector success0 0.9957513736576147 S before 0.0 after 8 successful steps 0.0 unconditional initial S invariant 0.0
initial 2 1 one-step success0 0.32425807434395043 S before 4.074002196476609 after 8 successful steps 1.1217142037777892 unconditional initial S invariant 4.074002196476609
charge restricted |N|<=2, transfer length 1 sector traces [3.067136693836691, 4.125480670488528, 4.3284336280596225] absolute charge fractions [0.15354903746585838, 0.4130651152982139, 0.43338584723592777] S charge only 1.0152873291185958
joint clock l 1 activity success 0.06201817557812339 failure 0.9379818244218766 S spectral 6.176107779206666 record H 0.23248486815995603 mean conditional entropy loss 0.17381758122035063 unconditional S change 0.0 charge BKM variance 2.146608504241925 charge fractions upon success [0.7626938507176512, 0.2153039405476472, 0.02200220873470193]
joint record length 1 1 H/length 0.23248486815995686 asymptotic entropy/step 0.05866728693960441 record-spectrum information 0.17381758122035246 mean successes 0.0620181755781235
joint record length 1 8 H/length 0.09990704787297004 asymptotic entropy/step 0.05866728693960441 record-spectrum information 0.3299180874669251 mean successes 0.49614540462498735
joint record length 1 64 H/length 0.06898189612015038 asymptotic entropy/step 0.05866728693960441 record-spectrum information 0.660134987554942 mean successes 3.9691632369998984
joint record length 1 256 H/length 0.06222326485908953 asymptotic entropy/step 0.05866728693960441 record-spectrum information 0.9103303473881912 mean successes 15.876652947999597
charge restricted |N|<=2, transfer length 2 sector traces [1.0417994981334795, 0.4646232120293893, 0.16047764952969917] absolute charge fractions [0.45453706065852584, 0.40543016096270634, 0.1400327783787678] S charge only 0.999703993817784
joint clock l 2 activity success 0.4086801490103018 failure 0.5913198509896982 S spectral 3.364536769997248 record H 0.6763745648128281 mean conditional entropy loss 0.5585755601789995 unconditional S change 0.0 charge BKM variance 0.9655612744777775 charge fractions upon success [0.9181745828190031, 0.07945955690680771, 0.0023658602741892187]
joint record length 2 1 H/length 0.6763745648128278 asymptotic entropy/step 0.11779900463382993 record-spectrum information 0.5585755601789978 mean successes 0.40868014901030053
joint record length 2 8 H/length 0.21381726963743772 asymptotic entropy/step 0.11779900463382993 record-spectrum information 0.7681461200288623 mean successes 3.2694411920824145
joint record length 2 64 H/length 0.13437260774444687 asymptotic entropy/step 0.11779900463382993 record-spectrum information 1.060710599079484 mean successes 26.155529536659323
joint record length 2 256 H/length 0.12237864766364889 asymptotic entropy/step 0.11779900463382993 record-spectrum information 1.172388615633654 mean successes 104.62211814663729
charge restricted |N|<=2, transfer length 4 sector traces [0.7383382892739817, 0.03194819068772134, 0.000951238065283324] absolute charge fractions [0.9181745828190032, 0.07945955690680771, 0.002365860274189222] S charge only 0.29391981429523073
joint clock l 4 activity success 0.9239203636153637 failure 0.07607963638463633 S spectral 0.504338946812731 record H 0.2690884757778172 mean conditional entropy loss 0.24432828759446182 unconditional S change 0.0 charge BKM variance 0.0889229980035646 charge fractions upon success [0.9919861055469376, 0.00799318274793036, 2.0711705131926737e-05]
joint record length 4 1 H/length 0.2690884757778144 asymptotic entropy/step 0.02476018818335427 record-spectrum information 0.24432828759446015 mean successes 0.9239203636153658
joint record length 4 8 H/length 0.06093869748427046 asymptotic entropy/step 0.02476018818335427 record-spectrum information 0.2894280744073295 mean successes 7.3913629089229085
joint record length 4 64 H/length 0.02944902299407577 asymptotic entropy/step 0.02476018818335427 record-spectrum information 0.300085427886176 mean successes 59.130903271383275
joint record length 4 256 H/length 0.025947281404566154 asymptotic entropy/step 0.02476018818335427 record-spectrum information 0.3038958646302419 mean successes 236.5236130855331
charge restricted |N|<=2, transfer length 8 sector traces [0.543159031808159, 0.00020363653636740555, 4.716853377877762e-08] absolute charge fractions [0.9992505655051738, 0.0007492609427675479, 1.7355205857698277e-07] S charge only 0.00614385411329456
joint clock l 8 activity success 0.9993201577111009 failure 0.0006798422888990574 S spectral 0.007872363081074432 record H 0.005638142660269665 mean conditional entropy loss 0.005406192958897082 unconditional S change 0.0 charge BKM variance 0.0007499551510018558 charge fractions upon success [0.9999302280032502, 6.977052911374672e-05, 1.467635655065231e-09]
joint record length 8 1 H/length 0.005638142660270634 asymptotic entropy/step 0.00023194970261925307 record-spectrum information 0.005406192957651381 mean successes 0.9993201577110998
joint record length 8 8 H/length 0.0009998692786249925 asymptotic entropy/step 0.00023194970261925307 record-spectrum information 0.006143356608045915 mean successes 7.994561261688806
joint record length 8 64 H/length 0.0003279578938734976 asymptotic entropy/step 0.00023194970261925307 record-spectrum information 0.00614452424027165 mean successes 63.95649009351045
joint record length 8 256 H/length 0.00025595715446227155 asymptotic entropy/step 0.00023194970261925307 record-spectrum information 0.0061459076718127295 mean successes 255.8259603740418
ALL REACHED ASSERTIONS PASSED; numerical quadrature and conditional readout.
```

### Higher cutoff control exact local stdout
```text
parity adapted T nnz 44 M [0.13746779958527935, 0.13746779958527916, 0.12739440061214757, 0.12739440061214738, 0.12739440061214807]
Mehler steps [1.1578822873269692, 1.1578822873269692, 1.1578822873269692, 1.1578822873269692, 1.1578822873269692, 2.735090250017087, 2.735090250017087, 2.735090250017087, 2.735090250017087, 2.632376432256414, 2.632376432256414, 2.632376432256414, 2.632376432256414] widths [1.9160927467399629, 1.9160927467399629, 1.9160927467399629, 1.9160927467399629, 1.9160927467399629, 10.249034233867377, 10.249034233867377, 10.249034233867377, 10.249034233867377, 9.239658614520126, 9.239658614520126, 9.239658614520126, 9.239658614520126] comparison vacuum log ratio 0.869346020534703
sector N,m,p,n 0 2 0 147 top coarse/fineA/fineB [0.9265674737905345, 0.08723878934417306, 0.08723878934417299, 0.08629079801016579] [0.9266261388762675, 0.08690926428761413, 0.08673518842229465, 0.08673518842229457] [0.9270053776784413, 0.08736212047140547, 0.08692193200302892, 0.0869219320030289] refinement spectral max 0.0009609503705660834 0.00045285618379134474
measure N,p,l 0 0 1 trace 2.4396082152422895 S 3.3982598000871453 hidden free basis averages [0.09536275508266764, 0.10609725302832997] omitted comparator trace tail 52.97808260782405 relative tail/ritz 21.715815792398672 success per step 0.3819498261660057 record H 0.6650105974353087 mean conditional S loss 0.6526786291592637
measure N,p,l 0 0 2 trace 0.9162730014934286 S 0.39868105304579754 hidden free basis averages [0.0013111242326313468, 0.0017669569184802952] omitted comparator trace tail 0.004932799346881195 relative tail/ritz 0.005383547631373237 success per step 0.9375766571636326 record H 0.23358401709531842 mean conditional S loss 0.23081667160929004
measure N,p,l 0 0 4 trace 0.7376337340652253 S 0.005395331919352119 hidden free basis averages [1.1770817715877303e-06, 0.00011703570412195354] omitted comparator trace tail 1.7162082880567794e-08 relative tail/ritz 2.3266401857714165e-08 success per step 0.999492000349369 record H 0.00436106308442419 mean conditional S loss 0.004335830572444334
measure N,p,l 0 0 8 trace 0.5435461094664309 S 7.531067161894587e-07 hidden free basis averages [1.1292026376003126e-06, 0.0001166795638860737] omitted comparator trace tail 3.1938219320350907e-19 relative tail/ritz 5.875898799405056e-19 success per step 0.9999999627363779 record H 6.74667128284618e-07 mean conditional S loss 6.728124380618197e-07
initial 0 0 uniform success0 0.007259362128956005 S before 4.990432586778736 after 8 successful steps 2.2204460492503126e-16 unconditional initial S invariant 4.990432586778736
initial 0 0 one eigenvector success0 0.008796766275848541 S before 0.0 after 8 successful steps 0.0 unconditional initial S invariant 0.0
initial 0 0 one-step success0 0.3819498261660057 S before 3.3982598000871453 after 8 successful steps 0.0 unconditional initial S invariant 3.3982598000871453
sector N,m,p,n 1 2 0 471 top coarse/fineA/fineB [0.2822139881886757, 0.2822139881886755, 0.027284617724500068, 0.02712445832399472] [0.2823187513348391, 0.28231875133483847, 0.0273614906051373, 0.026862901809674072] [0.28246849108990074, 0.28246849108990046, 0.027881925890183946, 0.027881925890183942] refinement spectral max 0.0008115437892667852 0.00101902408050987
measure N,p,l 1 0 1 trace 2.1210725069105614 S 4.7985929865680435 hidden free basis averages [0.17760510451298228, 0.19769410719809313] omitted comparator trace tail 31.13089477067847 relative tail/ritz 14.676959259644564 success per step 0.26884178332591846 record H 0.5821034455951271 mean conditional S loss 0.5665541578972926
measure N,p,l 1 0 2 trace 0.1789622080398514 S 1.3880021873242887 hidden free basis averages [0.011839984408479914, 0.015121053771926749] omitted comparator trace tail 0.001267375650698315 relative tail/ritz 0.007081806067212218 success per step 0.8915100628365271 record H 0.34334649343838164 mean conditional S loss 0.3388174151330674
measure N,p,l 1 0 4 trace 0.012716483382882584 S 0.7024447518811986 hidden free basis averages [4.6850205277691086e-05, 0.0005081260851761915] omitted comparator trace tail 3.9916739211399626e-10 relative tail/ritz 3.138976241272079e-08 success per step 0.9991367081266522 record H 0.0069532341345093845 mean conditional S loss 0.006912540233564468
measure N,p,l 1 0 8 trace 8.071380422606062e-05 S 0.693148352000426 hidden free basis averages [2.281028480004908e-06, 0.00043863377512507433] omitted comparator trace tail 6.52212626479272e-23 relative tail/ritz 8.080558619843712e-19 success per step 0.9999999423084657 record H 1.0193029916931358e-06 mean conditional S loss 1.0164761304887193e-06
initial 1 0 uniform success0 0.004767173665141658 S before 6.1548580940164195 after 8 successful steps 0.6931471805599453 unconditional initial S invariant 6.1548580940164195
initial 1 0 one eigenvector success0 0.9999999999999958 S before 0.0 after 8 successful steps 0.0 unconditional initial S invariant 0.0
initial 1 0 one-step success0 0.26884178332591846 S before 4.7985929865680435 after 8 successful steps 0.6931471805599453 unconditional initial S invariant 4.7985929865680435
sector N,m,p,n 1 2 1 458 top coarse/fineA/fineB [0.28295611412029986, 0.027621516009933175, 0.0272846658645316, 0.02702887781155574] [0.28287282969107225, 0.027077753288562104, 0.026980444070681522, 0.026714713362465836] [0.2832488580708044, 0.0278943081878392, 0.02738284261366201, 0.02704904366466953] refinement spectral max 0.0005437627213710702 0.0008165548992770943
measure N,p,l 1 1 1 trace 1.7391968509279916 S 5.044685369028665 hidden free basis averages [0.21660170262446646, 0.24097579912663283] omitted comparator trace tail 31.10647337777685 relative tail/ritz 17.8855391562946 success per step 0.16545970370657276 record H 0.4486134224186938 mean conditional S loss 0.43196231487590975
measure N,p,l 1 1 2 trace 0.09745200940020005 S 1.1554755531154732 hidden free basis averages [0.02174346882449254, 0.027367827321650693] omitted comparator trace tail 0.0012554851219277348 relative tail/ritz 0.012883111694207484 success per step 0.8223283827423105 record H 0.46784442219081424 mean conditional S loss 0.4606042581811164
measure N,p,l 1 1 4 trace 0.006412369628601401 S 0.016118186612537024 hidden free basis averages [9.364451106951471e-05, 0.0005498134083667717] omitted comparator trace tail 3.9387143623897127e-10 relative tail/ritz 6.142369499134416e-08 success per step 0.998508085741012 record H 0.011199724131726888 mean conditional S loss 0.01113029060274525
measure N,p,l 1 1 8 trace 4.0994908533879166e-05 S 1.9769203282199746e-06 hidden free basis averages [5.266889340356574e-06, 0.0004120672281189196] omitted comparator trace tail 6.389691037194213e-23 relative tail/ritz 1.5586547856091986e-18 success per step 0.9999999028270903 record H 1.666201904606217e-06 mean conditional S loss 1.6614773708102154e-06
initial 1 1 uniform success0 0.002659150088668727 S before 6.1268691841141845 after 8 successful steps 4.440892098500625e-16 unconditional initial S invariant 6.1268691841141845
initial 1 1 one eigenvector success0 0.009163107552114448 S before 0.0 after 8 successful steps 0.0 unconditional initial S invariant 0.0
initial 1 1 one-step success0 0.16545970370657276 S before 5.044685369028665 after 8 successful steps 0.0 unconditional initial S invariant 5.044685369028665
ALL REACHED ASSERTIONS PASSED; numerical quadrature and conditional readout.
```

### Exact contact bound exact local stdout
```text
tetra edges 6 L characteristic lambda*(lambda - 4)**3
cube edges 12 L characteristic lambda*(lambda - 6)*(lambda - 4)**3*(lambda - 2)**3
octa edges 12 L characteristic lambda*(lambda - 6)**2*(lambda - 4)**3
dodeca edges 30 L characteristic lambda*(lambda - 5)**4*(lambda - 3)**4*(lambda - 2)**5*(lambda**2 - 6*lambda + 4)**3
ico edges 30 L characteristic lambda*(lambda - 6)**5*(lambda**2 - 10*lambda + 20)**3
dipole eigenvalues [4, 2, 4, 3 - sqrt(5), 5 - sqrt(5)] bridge determinant at 2 3248 - 1274*sqrt(5) graph multiplicities [0, 3, 0, 5, 0]
global G [[50/3, 0, 0, 0, 0, 0, 0, 4*sqrt(6)/9], [0, 50/3, 0, 0, 0, 0, 4*sqrt(6)/9, 0], [0, 0, 50/3, 0, 0, 4*sqrt(6)/9, 0, 0], [0, 0, 0, 94/15, 0, 0, 0, 0], [0, 0, 0, 0, 94/15, 0, 0, 0], [0, 0, 4*sqrt(6)/9, 0, 0, 104/15, 0, 0], [0, 4*sqrt(6)/9, 0, 0, 0, 0, 104/15, 0], [4*sqrt(6)/9, 0, 0, 0, 0, 0, 0, 104/15]] ico diagonal [4, 4, 4, 8/5, 8/5, 8/5, 8/5, 8/5] dodeca diagonal [20/3, 20/3, 20/3, 8/3, 8/3, 8/3, 8/3, 8/3]
M row 0 ['[137467799585279121992844/1000000000000000000000000,137467799585279121993088/1000000000000000000000000]', '[-108/1000000000000000000000000,108/1000000000000000000000000]', '[-136/1000000000000000000000000,136/1000000000000000000000000]', '[-114/1000000000000000000000000,114/1000000000000000000000000]', '[-140/1000000000000000000000000,140/1000000000000000000000000]']
M row 1 ['[-108/1000000000000000000000000,108/1000000000000000000000000]', '[137467799585279121992836/1000000000000000000000000,137467799585279121993100/1000000000000000000000000]', '[-132/1000000000000000000000000,132/1000000000000000000000000]', '[-144/1000000000000000000000000,144/1000000000000000000000000]', '[-122/1000000000000000000000000,122/1000000000000000000000000]']
M row 2 ['[-166/1000000000000000000000000,166/1000000000000000000000000]', '[-168/1000000000000000000000000,168/1000000000000000000000000]', '[127394400612147733561120/1000000000000000000000000,127394400612147733561672/1000000000000000000000000]', '[-250/1000000000000000000000000,250/1000000000000000000000000]', '[-250/1000000000000000000000000,250/1000000000000000000000000]']
M row 3 ['[-140/1000000000000000000000000,140/1000000000000000000000000]', '[-180/1000000000000000000000000,180/1000000000000000000000000]', '[-248/1000000000000000000000000,248/1000000000000000000000000]', '[127394400612147733561120/1000000000000000000000000,127394400612147733561672/1000000000000000000000000]', '[-250/1000000000000000000000000,250/1000000000000000000000000]']
M row 4 ['[-168/1000000000000000000000000,168/1000000000000000000000000]', '[-158/1000000000000000000000000,158/1000000000000000000000000]', '[-252/1000000000000000000000000,252/1000000000000000000000000]', '[-248/1000000000000000000000000,248/1000000000000000000000000]', '[127394400612147733561120/1000000000000000000000000,127394400612147733561672/1000000000000000000000000]']
Gershgorin integer bounds 127394400612147733560286 137467799585279121993606 denominator 1000000000000000000000000
Certified 0 < M < I/7, so normal stiffness > 7/4 (since 2/(7 sqrt(2)) < 1/4)
Both literal and normal forms H_shift >= (7/8) H0_shift - 41/8 (normal constant nonnegative).
complement lower bound N,m 0 2 89/40 2.225
complement lower bound N,m 0 4 57/8 7.125
complement lower bound N,m 0 8 677/40 16.925
complement lower bound N,m 0 16 1461/40 36.525
complement lower bound N,m 1 2 69/20 3.45
complement lower bound N,m 1 4 167/20 8.35
complement lower bound N,m 1 8 363/20 18.15
complement lower bound N,m 1 16 151/4 37.75
complement lower bound N,m 2 2 187/40 4.675
complement lower bound N,m 2 4 383/40 9.575
complement lower bound N,m 2 8 155/8 19.375
complement lower bound N,m 2 16 1559/40 38.975
All exact assertions passed.
Certified neutral-sector gap lower bounds (outward-rounded intervals): [660214223113064693150299/1000000000000000000000000,660214223113064693150858/1000000000000000000000000] [495338834506013890126471/1000000000000000000000000,495338834506013890127040/1000000000000000000000000]
All final assertions passed.
mu 18 cstep [48653157625496822302857/1000000000000000000000000,48653157625496822302859/1000000000000000000000000] canonical [100000000000000000000000/1000000000000000000000000,100000000000000000000000/1000000000000000000000000] ratio [486531576254968223028570/1000000000000000000000000,486531576254968223028590/1000000000000000000000000] ell [243783767772076433764675/1000000000000000000000000,243783767772076433764679/1000000000000000000000000] M doublet/triplet [594193847230619726428/1000000000000000000000000,594193847230619726612/1000000000000000000000000] [2111726363158404091307/1000000000000000000000000,2111726363158404091721/1000000000000000000000000]
mu 16 cstep [40885217380670354725695/1000000000000000000000000,40885217380670354725696/1000000000000000000000000] canonical [93750000000000000000000/1000000000000000000000000,93750000000000000000000/1000000000000000000000000] ratio [436108985393817117074079/1000000000000000000000000,436108985393817117074091/1000000000000000000000000] ell [240401251708811828397951/1000000000000000000000000,240401251708811828397955/1000000000000000000000000] M doublet/triplet [136873605738048502266336/1000000000000000000000000,136873605738048502266564/1000000000000000000000000] [125282674248989329469655/1000000000000000000000000,125282674248989329470101/1000000000000000000000000]
finite-step min pair ratio [436108985393817117074079/1000000000000000000000000,436108985393817117074091/1000000000000000000000000] one-body advantage [2416524643991393429280/1000000000000000000000000,2416524643991393429590/1000000000000000000000000] four-body transverse bound [64108020852891116209/1000000000000000000000000,64108020852891116210/1000000000000000000000000] sufficient N 115
All exact assertions passed; one-body plus second-order contact only.
```

### Finite-step stress exact local stdout
```text
n,mass,step,a 2 0 1.0 1.0 w 0.27632777305235245 rho/rho_initial 1.0 relative U 0.030405016346653654 relative w 0.3612034491376505 leading ratio 1.0450415510645403
n,mass,step,a 2 0 1.0 2.0 w 0.31270590040075213 rho/rho_initial 0.06746352328316979 relative U 0.014694491304889607 relative w 0.34065124921390366 leading ratio 1.0101197651259506
n,mass,step,a 2 0 1.0 4.0 w 0.3274546718195425 rho/rho_initial 0.004322111344686344 relative U 0.007290614426659223 relative w 0.33492853524062466 leading ratio 1.0023339467124488
n,mass,step,a 2 0 1.0 8.0 w 0.33180853969645197 rho/rho_initial 0.0002719576323519262 relative U 0.0036388993480615866 relative w 0.33371682931316066 leading ratio 1.0005720044375659
n,mass,step,a 2 0 0.5 1.0 w 0.31270590040075213 rho/rho_initial 1.0 relative U 0.029388982609779214 relative w 0.34065124921390366 leading ratio 1.0101197651259506
n,mass,step,a 2 0 0.5 2.0 w 0.3274546718195425 rho/rho_initial 0.06406590012420217 relative U 0.014581228853318445 relative w 0.33492853524062466 leading ratio 1.0023339467124488
n,mass,step,a 2 0 0.5 4.0 w 0.33180853969645197 rho/rho_initial 0.004031180393742818 relative U 0.007277798696123173 relative w 0.33371682931316066 leading ratio 1.0005720044375659
n,mass,step,a 2 0 0.5 8.0 w 0.33294849302130436 rho/rho_initial 0.0002523833968846166 relative U 0.0036373367654410848 relative w 0.33342835986451025 leading ratio 1.0001423480290896
n,mass,step,a 2 2 1.0 1.0 w 0.1634807244612436 rho/rho_initial 1.0 relative U 0.0029207782376533945 relative w 1.3370951133516102 leading ratio 0.03313495318602147
n,mass,step,a 2 2 1.0 2.0 w 0.09121900583199195 rho/rho_initial 0.09553486171546363 relative U 9.236073670422485e-05 relative w 1.9776961428894875 leading ratio 0.26823480596774213
n,mass,step,a 2 2 1.0 4.0 w 0.03237276682102485 rho/rho_initial 0.010573758001557463 relative U 9.034468801130343e-07 relative w 2.421558694195054 leading ratio 0.6716922390682741
n,mass,step,a 2 2 1.0 8.0 w 0.009039623185853796 rho/rho_initial 0.0012718392046064371 relative U 4.727060969164556e-09 relative w 2.5977130405966897 leading ratio 0.8997023959454503
n,mass,step,a 2 2 0.5 1.0 w 0.19367822041648317 rho/rho_initial 1.0 relative U 0.0027150215419326877 relative w 1.329451860165729 leading ratio 0.03194303498314275
n,mass,step,a 2 2 0.5 2.0 w 0.10187453765391266 rho/rho_initial 0.09174780391237525 relative U 8.76744615972716e-05 relative w 1.9692680218562992 leading ratio 0.2640681179773185
n,mass,step,a 2 2 0.5 4.0 w 0.035233962851987266 rho/rho_initial 0.010028857242879191 relative U 8.671829547972576e-07 relative w 2.418686057352864 leading ratio 0.6686418583099314
n,mass,step,a 2 2 0.5 8.0 w 0.009761825910660493 rho/rho_initial 0.0012023999473743925 relative U 4.5526186812387334e-09 relative w 2.5969338044865946 leading ratio 0.8986365310574925
n,mass,step,a 2 16 1.0 1.0 w 0.039934012910949494 rho/rho_initial 1.0 relative U 2.945261112566219e-05 relative w 2.213720432855058 leading ratio 0.45878578838788675
n,mass,step,a 2 16 1.0 2.0 w 0.012553538718631503 rho/rho_initial 0.11887145145757491 relative U 2.019314361541378e-07 relative w 2.5279409270453117 leading ratio 0.8052487374276226
n,mass,step,a 2 16 1.0 4.0 w 0.003353806462996943 rho/rho_initial 0.014643614612071537 relative U 9.263833549008268e-10 relative w 2.6298407871083955 leading ratio 0.9457074862907521
n,mass,step,a 2 16 1.0 8.0 w 0.0008530861984131661 rho/rho_initial 0.0018234987857293284 relative U 3.7729846644966175e-12 relative w 2.6573144037689147 leading ratio 0.9860321808930808
n,mass,step,a 2 16 0.5 1.0 w 0.05191566448288037 rho/rho_initial 1.0 relative U 3.033581813408976e-05 relative w 2.23877790646136 leading ratio 0.47768939834569524
n,mass,step,a 2 16 0.5 2.0 w 0.016066013036855866 rho/rho_initial 0.11714924188842035 relative U 2.018861097216433e-07 relative w 2.5349042353761426 leading ratio 0.8138348729682512
n,mass,step,a 2 16 0.5 4.0 w 0.004269585298101736 rho/rho_initial 0.014373338283831081 relative U 9.188641419467271e-10 relative w 2.6316217704255105 leading ratio 0.9482462310876285
n,mass,step,a 2 16 0.5 8.0 w 0.001084473392840764 rho/rho_initial 0.0017879897364187548 relative U 3.73484942517259e-12 relative w 2.657762187183084 leading ratio 0.9866949015995974
n,mass,step,a 2 18 1.0 1.0 w 0.03570129191041453 rho/rho_initial 1.0 relative U 2.066851296341179e-05 relative w 2.2503523307238438 leading ratio 0.4929405831649188
n,mass,step,a 2 18 1.0 2.0 w 0.01099334944034444 rho/rho_initial 0.11955992725544325 relative U 1.3480651475498723e-07 relative w 2.5414405400192415 leading ratio 0.823068894290535
n,mass,step,a 2 18 1.0 4.0 w 0.0029171226692813416 rho/rho_initial 0.014755803012687758 relative U 6.08570069175491e-10 relative w 2.6336297911536914 leading ratio 0.9512088067873592
n,mass,step,a 2 18 1.0 8.0 w 0.0007406506266740463 rho/rho_initial 0.0018383853784442346 relative U 2.467886924548482e-12 relative w 2.658291065115495 leading ratio 0.9874849738689538
n,mass,step,a 2 18 0.5 1.0 w 0.04664185088351077 rho/rho_initial 1.0 relative U 2.174979345143533e-05 relative w 2.2750267271932865 leading ratio 0.5131519739659649
n,mass,step,a 2 18 0.5 2.0 w 0.014169118936497914 rho/rho_initial 0.11798504687954749 relative U 1.3773195030710242e-07 relative w 2.548407812723633 leading ratio 0.8318892829045943
n,mass,step,a 2 18 0.5 4.0 w 0.003742982676560892 rho/rho_initial 0.014508471888644087 relative U 6.168497201474842e-10 relative w 2.6354237576498796 leading ratio 0.9537843004005857
n,mass,step,a 2 18 0.5 8.0 w 0.0009491846374467082 rho/rho_initial 0.0018058840587430874 relative U 2.496400953793873e-12 relative w 2.658742902652493 leading ratio 0.9881550686058115
n,mass,step,a 4 0 1.0 1.0 w 0.2619183527869442 rho/rho_initial 1.0 relative U 0.008914616258619106 relative w 0.37117826082752997 leading ratio 1.0877537565833204
n,mass,step,a 4 0 1.0 2.0 w 0.305392856220071 rho/rho_initial 0.06901259531472759 relative U 0.004190113575406242 relative w 0.3497189894178246 leading ratio 1.0225480603839079
n,mass,step,a 4 0 1.0 4.0 w 0.32502617557172325 rho/rho_initial 0.004463354320698216 relative U 0.0020590609540853803 relative w 0.3368035491534044 leading ratio 1.004979338588984
n,mass,step,a 4 0 1.0 8.0 w 0.3311478815323132 rho/rho_initial 0.0002816463127847217 relative U 0.0010256584865462421 relative w 0.3341413974135132 leading ratio 1.0011996831684657
n,mass,step,a 4 0 0.5 1.0 w 0.305392856220071 rho/rho_initial 1.0 relative U 0.008380227150812485 relative w 0.3497189894178246 leading ratio 1.0225480603839079
n,mass,step,a 4 0 0.5 2.0 w 0.32502617557172325 rho/rho_initial 0.06467448877039576 relative U 0.004118121908170761 relative w 0.3368035491534044 leading ratio 1.004979338588984
n,mass,step,a 4 0 0.5 4.0 w 0.3311478815323132 rho/rho_initial 0.004081085655455956 relative U 0.0020513169730924843 relative w 0.3341413974135132 leading ratio 1.0011996831684657
n,mass,step,a 4 0 0.5 8.0 w 0.3327796189667064 rho/rho_initial 0.0002556999495265949 relative U 0.0010247341725709487 relative w 0.3335320840572589 leading ratio 1.0002974112413565
n,mass,step,a 4 2 1.0 1.0 w 0.17958403264547199 rho/rho_initial 1.0 relative U 0.002159981848724702 relative w 1.073913997615832 leading ratio 0.010890689111931272
n,mass,step,a 4 2 1.0 2.0 w 0.1159475036831508 rho/rho_initial 0.09115235466272197 relative U 0.00011579163546545737 relative w 1.7482453916515195 leading ratio 0.14945911712933885
n,mass,step,a 4 2 1.0 4.0 w 0.04571077879290703 rho/rho_initial 0.009684561752130269 relative U 1.6362955798362935e-06 relative w 2.301881105651594 leading ratio 0.5406882689403729
n,mass,step,a 4 2 1.0 8.0 w 0.013327631681906683 rho/rho_initial 0.0011452362164078203 relative U 9.991198588645074e-09 relative w 2.558206771011715 leading ratio 0.8451674181867947
n,mass,step,a 4 2 0.5 1.0 w 0.216803769146814 rho/rho_initial 1.0 relative U 0.002000984585252434 relative w 1.0782113054552243 leading ratio 0.01046319025388714
n,mass,step,a 4 2 0.5 2.0 w 0.1308615535434867 rho/rho_initial 0.08645988733471424 relative U 0.00010911824344061446 relative w 1.7372231752311404 leading ratio 0.14606888385056815
n,mass,step,a 4 2 0.5 4.0 w 0.04993607783187124 rho/rho_initial 0.00902290950608218 relative U 1.5665577070961894e-06 relative w 2.297493670866408 leading ratio 0.5368422741080905
n,mass,step,a 4 2 0.5 8.0 w 0.014407372488328933 rho/rho_initial 0.001061874137633359 relative U 9.615658773078211e-09 relative w 2.5569692712230028 leading ratio 0.8435664881333718
n,mass,step,a 4 16 1.0 1.0 w 0.05349289729865534 rho/rho_initial 1.0 relative U 4.468201324353958e-05 relative w 2.0216087342322053 leading ratio 0.30934020432170983
n,mass,step,a 4 16 1.0 2.0 w 0.01815374956144579 rho/rho_initial 0.11656522973137498 relative U 4.010456384119526e-07 relative w 2.4525051827691526 leading ratio 0.7107835987031103
n,mass,step,a 4 16 1.0 4.0 w 0.004981153005798087 rho/rho_initial 0.014262320332681261 relative U 2.0155345098367145e-09 relative w 2.6080340694239093 leading ratio 0.9144791419214054
n,mass,step,a 4 16 1.0 8.0 w 0.0012763992444276995 rho/rho_initial 0.0017727045131614976 relative U 8.41684772416194e-12 relative w 2.651644229009247 leading ratio 0.9776265807451578
n,mass,step,a 4 16 0.5 1.0 w 0.06986697035367513 rho/rho_initial 1.0 relative U 4.707529409637068e-05 relative w 2.05933313772135 leading ratio 0.3294582707396538
n,mass,step,a 4 16 0.5 2.0 w 0.023284443892858556 rho/rho_initial 0.11418756138447712 relative U 4.0351452590683823e-07 relative w 2.463557117872629 leading ratio 0.722947085551292
n,mass,step,a 4 16 0.5 4.0 w 0.0063454715623960595 rho/rho_initial 0.013888478282869423 relative U 2.00243924707125e-09 relative w 2.6108941235045764 leading ratio 0.9184312492568502
n,mass,step,a 4 16 0.5 8.0 w 0.0016228840724425576 rho/rho_initial 0.0017235702356817304 relative U 8.335194818696271e-12 relative w 2.652364691094395 leading ratio 0.9786852064254837
n,mass,step,a 4 18 1.0 1.0 w 0.04825829519513764 rho/rho_initial 1.0 relative U 3.2331288985902814e-05 relative w 2.0685153521447406 leading ratio 0.3427092639879068
n,mass,step,a 4 18 1.0 2.0 w 0.01595520495849586 rho/rho_initial 0.11745684313355553 relative U 2.7094787112848297e-07 relative w 2.472546540684204 leading ratio 0.7352389957823566
n,mass,step,a 4 18 1.0 4.0 w 0.00433711893349452 rho/rho_initial 0.014409934999697834 relative U 1.3286272484695663e-09 relative w 2.614000599678881 leading ratio 0.9229664412032876
n,mass,step,a 4 18 1.0 8.0 w 0.0011084732360260275 rho/rho_initial 0.0017923777024281267 relative U 5.510328186174003e-12 relative w 2.653208207047825 leading ratio 0.9799415813868513
n,mass,step,a 4 18 0.5 1.0 w 0.0632994606419387 rho/rho_initial 1.0 relative U 3.478437870899412e-05 relative w 2.1053280444811553 leading ratio 0.3647477314630101
n,mass,step,a 4 18 0.5 2.0 w 0.02060269215129005 rho/rho_initial 0.11526934543850854 relative U 2.785903981039541e-07 relative w 2.483550785022764 leading ratio 0.7478499311680114
n,mass,step,a 4 18 0.5 4.0 w 0.005568064893850871 rho/rho_initial 0.014065668174870344 relative U 1.348916366416587e-09 relative w 2.6168768989336213 leading ratio 0.9269862736557936
n,mass,step,a 4 18 0.5 8.0 w 0.001420774545338283 rho/rho_initial 0.0017471171113025482 relative U 5.576303230069935e-12 relative w 2.653934974533312 leading ratio 0.9810126930491627
n,mass,step,a 6 0 1.0 1.0 w 0.25783638353822713 rho/rho_initial 1.0 relative U 0.007428914714852634 relative w 0.3698884329676701 leading ratio 1.0966889934816204
n,mass,step,a 6 0 1.0 2.0 w 0.3032342573070303 rho/rho_initial 0.06946671748513025 relative U 0.003475595406020697 relative w 0.3522352184412664 leading ratio 1.0261652943619215
n,mass,step,a 6 0 1.0 4.0 w 0.3242921780636641 rho/rho_initial 0.004505422892801525 relative U 0.001703193350705074 relative w 0.3373485354480211 leading ratio 1.0057315089402739
n,mass,step,a 6 0 1.0 8.0 w 0.33094647289249673 rho/rho_initial 0.00028454689830820424 relative U 0.0008479071793278784 relative w 0.3342602159857105 leading ratio 1.001374232178275
n,mass,step,a 6 0 0.5 1.0 w 0.3032342573070303 rho/rho_initial 1.0 relative U 0.006951190812041394 relative w 0.3522352184412664 leading ratio 1.0261652943619215
n,mass,step,a 6 0 0.5 2.0 w 0.3242921780636641 rho/rho_initial 0.06485728786257874 relative U 0.003406386701410148 relative w 0.3373485354480211 leading ratio 1.0057315089402739
n,mass,step,a 6 0 0.5 4.0 w 0.33094647289249673 rho/rho_initial 0.004096161566423707 relative U 0.0016958143586557567 relative w 0.3342602159857105 leading ratio 1.001374232178275
n,mass,step,a 6 0 0.5 8.0 w 0.3327280114592364 rho/rho_initial 0.000256703406563284 relative U 0.0008470317109444967 relative w 0.33356081943486576 leading ratio 1.0003403082988946
n,mass,step,a 6 2 1.0 1.0 w 0.18299851557902747 rho/rho_initial 1.0 relative U 0.002072007224075232 relative w 1.0171556327187352 leading ratio 0.008462166053851493
n,mass,step,a 6 2 1.0 2.0 w 0.12284808113690471 rho/rho_initial 0.09007877274242601 relative U 0.0001249101233286394 relative w 1.696192695151682 leading ratio 0.13059540017132829
n,mass,step,a 6 2 1.0 4.0 w 0.04989151287594969 rho/rho_initial 0.009455177506437436 relative U 1.920267451348512e-06 relative w 2.2741877677120783 leading ratio 0.5139630874414349
n,mass,step,a 6 2 1.0 8.0 w 0.01473230643029416 rho/rho_initial 0.0011120317203215085 relative U 1.2154524542560298e-08 relative w 2.548937283871057 leading ratio 0.832814252362528
n,mass,step,a 6 2 0.5 1.0 w 0.2220966106699789 rho/rho_initial 1.0 relative U 0.0019208279366934552 relative w 1.0262350714784043 leading ratio 0.008135680064070049
n,mass,step,a 6 2 0.5 2.0 w 0.13903470060247491 rho/rho_initial 0.0851431602030632 relative U 0.00011750276545518959 relative w 1.6846131349146616 leading ratio 0.12740704742993253
n,mass,step,a 6 2 0.5 4.0 w 0.05455507486793282 rho/rho_initial 0.008763638684318868 relative U 1.837270903612083e-06 relative w 2.26942404860758 leading ratio 0.5099863192525154
n,mass,step,a 6 2 0.5 8.0 w 0.015930045773560064 rho/rho_initial 0.0010252289020838258 relative U 1.1695689309614712e-08 relative w 2.5475895560494695 leading ratio 0.8310958562418047
n,mass,step,a 6 16 1.0 1.0 w 0.05754061023147946 rho/rho_initial 1.0 relative U 5.0310770031051405e-05 relative w 1.9770323322900116 leading ratio 0.2821302270980958
n,mass,step,a 6 16 1.0 2.0 w 0.019957252482095365 rho/rho_initial 0.11585869117078403 relative U 4.807994194152371e-07 relative w 2.434841136568965 leading ratio 0.6902279695174679
n,mass,step,a 6 16 1.0 4.0 w 0.005518597113126072 rho/rho_initial 0.01414450706001106 relative U 2.468672588042782e-09 relative w 2.602894932580707 leading ratio 0.9072606591323925
n,mass,step,a 6 16 1.0 8.0 w 0.001417170474560305 rho/rho_initial 0.0017569734813858793 relative U 1.0370170618892243e-11 relative w 2.6503053951603066 leading ratio 0.9756509050268662
n,mass,step,a 6 16 0.5 1.0 w 0.07522617704599284 rho/rho_initial 1.0 relative U 5.330742181938914e-05 relative w 2.0180489798264842 leading ratio 0.3021899871542727
n,mass,step,a 6 16 0.5 2.0 w 0.02561010543106783 rho/rho_initial 0.11328361397124322 relative U 4.845044946835093e-07 relative w 2.4469019720426797 leading ratio 0.7031211587251052
n,mass,step,a 6 16 0.5 4.0 w 0.007031163512078657 rho/rho_initial 0.013739440194624041 relative U 2.4535856217387443e-09 relative w 2.606013437597082 leading ratio 0.9115354016021514
n,mass,step,a 6 16 0.5 8.0 w 0.0018019388212654034 rho/rho_initial 0.001703730776465902 relative U 1.0270565248403235e-11 relative w 2.6510907280614435 leading ratio 0.9768022099053476
n,mass,step,a 6 18 1.0 1.0 w 0.05204372660829511 rho/rho_initial 1.0 relative U 3.666328294745985e-05 relative w 2.026286404488208 leading ratio 0.3147887435921247
n,mass,step,a 6 18 1.0 2.0 w 0.01755882722822249 rho/rho_initial 0.11680758101101049 relative U 3.2573869439781583e-07 relative w 2.4563999209977094 leading ratio 0.7159738496663601
n,mass,step,a 6 18 1.0 4.0 w 0.0048065597667507915 rho/rho_initial 0.014302335433161489 relative U 1.6286517988651362e-09 relative w 2.609373058369458 leading ratio 0.9164230785996458
n,mass,step,a 6 18 1.0 8.0 w 0.0012308234689973148 rho/rho_initial 0.0017780349205006214 relative U 6.790557801873324e-12 relative w 2.6520081081983973 leading ratio 0.9781674118296465
n,mass,step,a 6 18 0.5 1.0 w 0.06831916343470741 rho/rho_initial 1.0 relative U 3.966236209524327e-05 relative w 2.066208985963145 leading ratio 0.33687745131179786
n,mass,step,a 6 18 0.5 2.0 w 0.02268253177627477 rho/rho_initial 0.11443405331122114 relative U 3.354387098518629e-07 relative w 2.468391229287264 leading ratio 0.7293676752777161
n,mass,step,a 6 18 0.5 4.0 w 0.006171493679116679 rho/rho_initial 0.013928590049387362 relative U 1.6541676522535183e-09 relative w 2.612507770190197 leading ratio 0.9207735218979339
n,mass,step,a 6 18 0.5 8.0 w 0.001577646342465314 rho/rho_initial 0.0017288931875615219 relative U 6.872533694679794e-12 relative w 2.652800260927913 leading ratio 0.9793324417405124
ALL REACHED ASSERTIONS PASSED. Conditional finite-step Gaussian stress.
```
