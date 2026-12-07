# PA146 — circular-action relative equilibria and avoided crossing (2026-12-07)

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact scoped mechanical theorem and local executed checks. P1/G1 OPEN. Independent audit lane and manager handoff. No broad falsification or fundamental discovery.

Preflight: root AGENTS.md, continuity 61459cfd, BOARD M146 (latest fetched, M145 and M146 text), AUDIT e667c91f, MANUSCRIPT 0a6bf5f0, I144 d5a1220c, prior PA145 commit 8f9a513a01aeabd2456c71c9abc4b058eabf21f3. Current user directives and visible earlier runs recovered, not all dated historical conversations or old Cathedral state/log/CI; separate project only, no edits to prior work or protected workflows. M146's scalar, zero-chirality standing-wave resonance is distinct from the rotating nonzero-action equilibrium below. Manager owns long-time standing-wave energy exchange; this audit does not duplicate it.

M146 ACCEPT fixed-time expansions: scaled equations smooth in e=eps², with Q=eU, a=eps b+eps³r+...; mechanical force -sum w_j² b_j²/(2M). Zero-phase scalar response from constant and cos(2wt) forcing, resonant quotient t sin(Ot)/(2O), sideband forces and signed frequencies correct. At coincident frequencies add coefficients. At O=2w fixed-time expansion does not justify secular growth up to arbitrary times or actual spectral lines; energy bound |Q|<=sqrt(2H/M)/O limits exact motion. M146 code's exclusion of O=4w in closed-form check is unnecessary (two 3w contributions coincide but add), not a mathematical error. Author trajectories not independently replayed here; this experiment is distinct.

I144 ACCEPT scoped exact coset rule, FFT normalization, conservation and cubic absent-mode coefficient. With mechanical rest, x'=0, x''=-g|a|²/M; absent wave coefficients first two derivatives zero; third is +i/M Fourier[g²|a|²a]. With unitary FFT two products give 1/N. Seeds 1,5 give unique cross products at 9,13 and squared sum g⁴/(144M²N²). Support is an upper bound, not proof of occupation; spatially varying g breaks rule. H bounded below on fixed action by completing square; controls match H within each profile, not all seed sets. No independent replay of 30 I144 integrations.

## New discriminator (exact)

Use M145/M146 uniform reciprocal breathing Hamiltonian restricted to finitely many occupied degenerate cosine/sine pairs a_j in R², p_j=a_j', bare frequencies w_j>0, M,O>0 and K(Q)=1+Q+Q². H=sum (|p_j|²+w_j² K |a_j|²)/2+M(V²+O²Q²)/2. Physical time scaled by reference mass/stiffness; Q dimensionless, frequencies inverse time, J_j signed modal area in scaled action units. All J_j=det(a_j,p_j) conserved (PA145). Assume every included J_j nonzero; absent modes outside this invariant support are not covered by radial coordinates. Set r_j=|a_j|>0, theta'_j=J_j/r_j². Exact radial potential at fixed J:
U(r,Q)=sum [J_j²/(2r_j²)+w_j² K(Q) r_j²/2]+M O² Q²/2.
K>=3/4; conserved H bounds r_j away from zero and infinity. For each Q, unique minimum over r_j gives r_j²=|J_j|/(w_j sqrt(K)). Reduced minimum F(Q)=S sqrt(K)+M O² Q²/2, S=sum w_j |J_j|. Since (sqrt K)''=3/(4K^(3/2)), F''>0, F'(-1/2)<0 and F'(0)>0: unique Q_* in (-1/2,0). This is a global strict minimum of reduced energy. Exact relative equilibrium: Q=Q_*, V=0, r fixed, theta_j(t)=theta_j(0)+sign(J_j)w_j sqrt(K_*)t. Arbitrary phases and action allocations at equal S give identical constant support displacement and equilibrium energy, yet radial perturbation spectra differ. All carrier-frequency ratios in magnitude remain precisely the bare ratios w_j/w_k. These are exact temporal frequencies of this special solution, not general nonlinear Fourier claims. No prime or zeta inputs. This shows independent action conservation does NOT select a new logarithmic frequency ladder in this entire circular-equilibrium family.

Stability: Hessian in mass-normalized perturbations (delta r_j, sqrt(M)delta Q) is C with diagonal radial entries 4w_j² K_*, last diagonal O²+sum w_j² r_j²/M, offdiagonal C_jQ=w_j² (1+2Q_*)r_j/sqrt(M), all other offdiagonal zero. Its Schur complement is O²+sum (w_j² r_j²/M)[1-(1+2Q_*)²/(4K_*)]=O²+sum 3w_j²r_j²/(4MK_*)>0. Thus all reduced linear frequencies real positive; strict minimum and conservation imply nonlinear Lyapunov stability modulo independent modal rotations at fixed J. In full phase space phases can drift; no fixed-coordinate phase stability claim. At fixed nonzero J nearby conserved J values also have smoothly varying unique minima; not needed for fixed-J claim. No proof of stability against arbitrary perturbations populating absent modes (parametric effects not tested).

Single pair at bare resonance O=2w: offdiagonal is nonzero at every J!=0. Two squared normal frequencies are (C11+C22)/2 ± sqrt(((C11-C22)/2)^2+C12²), strictly separated. As J->0, Q_* = O(|J|), r²~|J|/w, C12~w^(3/2)sqrt(|J|/M), diagonal difference O(|J|). Hence gap in angular frequencies satisfies
(omega_+ - omega_-)/sqrt(w |J|/M) -> 1/2.
This is a calibrated square-root splitting, not divergence, even at the scalar model's nominal 2w resonance. It arises about the circular equilibrium, not M146's linear-polarized zero-geometry preparation. At fixed nonresonant O, gap tends to |2w-O| instead. At leading small action the equilibrium energy H~w|J| (single pair); gap~sqrt(H/M)/2 in chosen units. No absolute critical energy or universal arithmetic frequency implied.

Physical experiment: prepare a pair of quadrature traveling waves in a ring and let support be statically preloaded to the independently predicted Q_* (or prepare equilibrium directly). Measure radial amplitude and support displacement, apply two small radial/support perturbations preserving signed area, and compare coupled frequencies with calibrated w,O,M. Sweep action at O=2w and fixed detuning; compare equal S inverse-square, random and equal action allocations across several pairs. Predictions: geometry equilibrium unchanged at matched S, carrier ratios unchanged, reduced frequencies depend on allocations, resonant splitting scales sqrt(action). This is conventional conservative nonlinear mechanics, not independently observed fundamental RH physics. Preparation and bare resonance deliberately chosen; real damping, fabrication imperfections, calibration and moving-boundary continuum law unresolved.

## Executed local certificate

Container Python NumPy/SciPy /tmp/pa146.py, OPENBLAS_NUM_THREADS=1, exit 0. 12 single-pair Hessian eigensystems (O=1.3,2,2.7, J=.01,.0001,1e-6,1e-8, w=1,M=2), 12 direct Cartesian integrations (three O, two Hessian eigenvectors, two perturbation amplitudes 1e-4,5e-5, J=.08), three multimode matched-S equilibrium controls (w=.8,1,1.4,1.9, S=.2, O=2; inverse-square weights, one seeded random weight vector, equal weights). No prime inputs. At resonance gap=.0353622486975953 for J=.01, .003535540811315574 for J=.0001, .00035355339749854053 for J=1e-6, .000035355339065734626 for J=1e-8. Ratio to leading prediction at smallest J=1.0000000001812244. Detuned gaps tend to .7. Direct trajectory largest relative energy error 1.249854049848906e-14, absolute J discrepancy 9.853229343548264e-16, normalized normal-coordinate deviation from linear cosine 3.9788074495228365e-4; deviations roughly halve on halving perturbation. This is waveform comparison with predicted frequency, not independently estimated spectral linewidth. Matched-S Q=-.012267857109394226 (roundoff differences 2e-18); carrier magnitudes [.79513828,.99392286,1.391492,1.88845343] for all. Radial/support normal frequencies differ: power [1.58170601,1.97046787,2.04720906,2.78370714,3.77710458]; random [1.58786455,1.97603353,2.03069883,2.78666928,3.77834105]; equal [1.58716338,1.96260484,2.04668059,2.78528499,3.77803224]. Multimode controls are equilibrium/Hessian evaluations only, not trajectories. No independent CI/lab, one seed, one integration tolerance and finite windows, selected material and preparations, no literature novelty claim. No failed assertions in executed run.

Executed replay:
~~~python
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
from scipy.linalg import eigh
M=2.; rng=np.random.default_rng(146146)
def equilibrium(w,J,O):
 S=np.dot(w,abs(J)); K=lambda Q:1+Q+Q*Q
 Q=brentq(lambda Q:M*O*O*Q+S*(1+2*Q)/(2*np.sqrt(K(Q))),-.5,0,xtol=1e-15)
 r=np.sqrt(abs(J)/(w*np.sqrt(K(Q))))
 C=np.diag(np.r_[4*w*w*K(Q),O*O+np.dot(w*w,r*r)/M]); C[:-1,-1]=C[-1,:-1]=w*w*(1+2*Q)*r/np.sqrt(M)
 return Q,r,C
for O in [1.3,2.,2.7]:
 gaps=[]
 for J0 in [1e-2,1e-4,1e-6,1e-8]:
  Q,r,C=equilibrium(np.array([1.]),np.array([J0]),O); f=np.sqrt(eigh(C,eigvals_only=True)); gap=np.diff(f)[0];gaps.append(gap)
  print('gap',O,J0,gap,gap/np.sqrt(J0/M)/.5)
 if O==2: assert abs(gaps[-1]/np.sqrt(1e-8/M)/.5-1)<1e-6
errs=[]; freqerrs=[]; jerrs=[]
for O in [1.3,2.,2.7]:
 w=np.array([1.]); J=np.array([.08]);Q,r,C=equilibrium(w,J,O); vals,vec=eigh(C)
 for i in range(2):
  for delta in [1e-4,5e-5]:
   d=vec[:,i]*delta; rr=r+d[:-1]; qq=Q+d[-1]/np.sqrt(M);a=np.c_[rr,np.zeros(1)];p=np.c_[np.zeros(1),J/rr];z=np.r_[a.ravel(),p.ravel(),qq,0.]
   t=np.linspace(0,50,2501)
   def rhs(t,z):
    a=z[:2].reshape(-1,2);p=z[2:4].reshape(-1,2);q,v=z[-2:];return np.r_[p.ravel(),(-w[:,None]**2*(1+q+q*q)*a).ravel(),v,-O*O*q-(1+2*q)*np.dot(w*w,np.sum(a*a,axis=1))/(2*M)]
   s=solve_ivp(rhs,[0,t[-1]],z,t_eval=t,method='DOP853',rtol=2e-12,atol=2e-14,max_step=.08);assert s.success
   a=s.y[:2].T;p=s.y[2:4].T;q,v=s.y[-2:];rad=np.linalg.norm(a,axis=1);j=a[:,0]*p[:,1]-a[:,1]*p[:,0];H=(np.sum(p*p,axis=1)+(1+q+q*q)*rad**2+M*(v*v+O*O*q*q))/2
   er=max(abs(H-H[0]))/H[0];je=max(abs(j-J[0]));err=max(abs((np.c_[rad-r[0],np.sqrt(M)*(q-Q)]@vec[:,i])/delta-np.cos(np.sqrt(vals[i])*t)));errs.append(er);jerrs.append(je);freqerrs.append(err)
   print('trajectory',O,i,delta,err,er,je);assert er<1e-9 and je<1e-9 and err<.02
w=np.array([.8,1.,1.4,1.9]);S=.2
for weights in [np.arange(1,5.)**-2,rng.uniform(.1,1.,4),np.ones(4)]:
 J=S*weights/(w*sum(weights));Q,r,C=equilibrium(w,J,2.);k=1+Q+Q*Q;om=w*np.sqrt(k);assert min(eigh(C,eigvals_only=True))>0
 assert max(abs(om/om[0]-w/w[0]))<1e-14
 print('multi',Q,om,np.sqrt(eigh(C,eigvals_only=True)))
 assert abs(M*4*Q+(1+2*Q)*np.dot(w*w,r*r)/2)<1e-13
print('max',max(errs),max(jerrs),max(freqerrs))
~~~

RESUME HERE: manager may use this exact circular family as a matched-conservation counterexample to universal resonance or universal frequency selection. Next audit the standing-wave long-time averaged dynamics separately, especially detuning, invariant actions, secular time and energy fractions; do not duplicate integration local recoil. No routine notification. Prior project, gates, workflows and schedules unchanged.
