# P-Z51 — Relative-coordinate continuum edge: pole weight versus threshold resonance
2026-12-03. P1/G1 OPEN. Exact conditional linear model result CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING. Independent audit requested; no routine notification.

Continuity: root AGENTS, docs/RESEARCH_STATE (88bfe9fe), RESEARCH_LOG (b8574ef0), RESEARCH_PROTOCOL (ca67d897), CONTINUITY_PROTOCOL (61459cfd), BOARD (591ef679 through M52), ZERO_EXCLUSION (9dcabf1b), SCATTERING (9a87e999), PRIME_GEOMETRY (c633efb8) checked in relevant ranges, P-Z50 commit 7877585f4cf5c461703caeb0aa46989137d79d2c read in full. This follows its explicit continuum question, distinct from PG51's nonlinear-core/open traction BIC and externally forced source-null tests. Earlier transcripts and auxiliary notes not exhaustively retrieved. No old gates/workflows/schedules/board changed. Related waveguide threshold eigenvalues/resonances are known (S.A. Nazarov, Threshold resonances and virtual levels in the spectrum of cylindrical and periodic waveguides, https://www.mathnet.ru/eng/im8928); no literature novelty claim. CI not assessed this run; local execution only.

## Independent physical model
Use P-Z50 units length ell, time ell/c, mass E0/c². Linearize the relative mechanical coordinate q around fixed equilibrium with positive static stiffness K, mass mu, and a single reciprocal massive field (other channel suppressed as a control; equilibrium held by a tunable local spring). Infinite-line half-spectrum k>0 with A=k²+m², real coupling p(k). Hamiltonian
 E=mu*qdot²/2+∫udot²/2 + K*q²/2+∫ A (u-pq/A)²/2.
It is positive for K>0 and conserved by the reciprocal equations. In particular this is not an instability or dissipation mechanism for total energy. Two source configurations from P-Z50: equal charges (even field, relative derivative proportional to k sin(kd/2)); opposite charges (odd field, relative derivative proportional to k cos(kd/2)). With the P-Z50 ring normalization, p²=k² f(k)²/pi times sin² or cos². Assume d>0, m,mu>0, continuous smooth even form factor f(0)=1 with p in L²; Gaussian, exponential-real-space (power-law Fourier), and seeded Gaussian mixtures qualify. Charge magnitude set to one in these dimensionless controls. Single-channel spring is deliberately calibrated, not autonomous binding. Higher gapped channels add regular analytic terms only below their thresholds, not tested here.

B=K+∫p²/A. Mechanical retarded compliance to a small force is 1/D(z), D(z)=B-mu*z-∫p²/(A-z) with z=(omega+i0)² for positive frequency. This follows directly by eliminating u, not a fit. Above edge m², Im D(lambda+i0)=-pi p(sqrt(lambda-m²))²/(2 sqrt(lambda-m²)). Hence the imaginary self-energy switches on as k³ for equal charges and k for opposite charges, with leading coefficients d²/8 and 1/2 respectively in these units. This is radiative spectral weight, not a time-domain exponential decay rate. A homogeneous eigenmode above the threshold with q≠0 requires p(k0)=0 and the real dispersion equation; no claim of existence or exclusion of all embedded eigenvalues.

## Exact threshold classification
Let lambda=omega²<m². K(lambda)=mu*lambda+∫p²[(A-lambda)^(-1)-A^(-1)] strictly increases from 0 at lambda=0. Its finite edge value is Kc=mu*m²+∫p²*m²/(k²*A). Thus exactly one positive subgap relative eigenvalue for 0<K<Kc; none for K>Kc. At the edge K=Kc a formal eigenvector has u=pq/k². A genuine finite-energy normal mode exists exactly if p/k² is square integrable (also A*u is square integrable since p is), for nonzero q. The even/equal-charge case p~(d/(2sqrt(pi)))*k² admits it. The odd/opposite-charge case p~k/sqrt(pi) does not: formal threshold response is not a normalizable eigenvector. There is no field-only L² eigenvector supported at k=0 in this continuum. The distinction arises from the independently measurable first nonzero source moment, not from a special frequency or an arithmetic law.

For epsilon=m²-lambda>0, define G=Kc-K. Exact:
 G=epsilon[mu+∫p²/(k²(k²+epsilon))],
 Z=mu/[mu+∫p²/(k²+epsilon)²].
Z is the mechanical mass-norm fraction of the eigenmode, or the residue weight of the normalized mechanical resolvent in lambda. For equal charges dominated convergence gives R=mu+∫p²/k⁴ finite, G~R*epsilon and Z→mu/R>0. For opposite charges set k=sqrt(epsilon)*t; bounded f² cos² and integrable 1/(1+t²), t²/(1+t²)² give G~sqrt(epsilon)/2, Z~4mu*sqrt(epsilon) (integrals pi/2,pi/4). Thus the threshold frequency approaches the gap quadratically in stiffness detuning in the latter case, linearly in the former; the spectral pole weight disappears in only one of the two. The factor 1/2 is a continuum normalization coefficient, not RH. A symmetry-breaking small admixture of a lower-order orthogonal radiation channel would restore the latter asymptotics near enough to the edge; no nonlinear persistence claimed.

Finite-ring exact regulator: choose dk=2pi/L, p_j=sqrt(dk)*p(k_j), omit k=0 (derivative vanishes), set B_L=mu*m²+sum p_j²/k_j². Then normalized mass-weighted eigenvector is (sqrt(Z_L),sqrt(Z_L/mu)*p_j/k_j²). In the opposite-charge case sum p_j²/k_j⁴ divided by L tends to 1/12: bounded f² cos² gives dominated convergence of sum f² cos²/j² and sum j^-2=pi²/6. Hence Z_L~12mu/L. Equal-charge case converges by Riemann sums to nonzero Z (fixed high cutoff yields truncated R; full limit requires cutoff→infty). A finite box can counterfeit a localized threshold mode whose mechanical fraction vanishes in the open-domain limit. This is not a generic BIC claim.

## Executed checks
Local Python/NumPy/SciPy, 24 continuum detuning/weight calculations and 24 tuned finite-box eigenpair residual and normalization checks (3 matched profiles ×2 parities ×4 sizes or detunings), all assertions passed. No time evolution or CI run asserted. m=.5,mu=4,d=1.5, profile widths selected independently of arithmetic, no fit. At epsilon=1e-9, opposite-charge G/sqrt(epsilon)=.50012649–.50012650, Z/sqrt(epsilon)=15.99190863–15.99190864. Equal-charge G/epsilon=4.30013629–4.32284382, Z=.92531775–.93020404. At L=5120 opposite-charge Z=.00929714–.00929764 versus asymptotic .009375; equal-charge Z=.92533841–.93022492. Maximum eigenpair residual 2.09e-16. The finite systems are deliberately tuned separately to their edge and cutoff k<=60, not evidence of spontaneous tuning. The continuum quadratures are numerical, not certified enclosures. No arithmetic inputs or observed prime statistics, no experimental laboratory validation. No substantial fundamental discovery or decisive general falsification.

Operational test: calibrate field speed/gap and source moment independently, scan relative stiffness through the measured edge while recording mechanical susceptibility pole frequency and integrated pole weight; compare equal and opposite source charges with matched form factors, open boundaries and multiple lengths. Distinct predicted exponents (linear vs quadratic detuning, nonzero vs vanishing residue) can falsify this linear passive model. Do not infer total decay from the residue. Generic powers/random smooth profiles preserve both laws; not arithmetic selection. P-Z50's two-range source formation remains unverified.

Exact executed algorithm (local OPENBLAS_NUM_THREADS=1 python script.py):
~~~python
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
rng=np.random.default_rng(511203)
w=rng.uniform(.1,1,4);w/=w.sum(); widths=rng.uniform(.12,.28,4)
def f(k,kind):
 if kind=='gauss':return np.exp(-.5*(.2*k)**2)
 if kind=='power':return 1/(1+(.2*k)**2)
 return np.sum(w*np.exp(-.5*(widths*k)**2))
m=.5; mu=4.; d=1.5
def ps(k,kind,par):
 return k*k*f(k,kind)**2/np.pi*(np.sin(k*d/2)**2 if par==2 else np.cos(k*d/2)**2)
def Q(fun):return quad(fun,0,np.inf,epsabs=1e-10,epsrel=1e-9,limit=400)[0]
for kind in ['gauss','power','random']:
 for par in [1,2]:
  kc=mu*m*m+Q(lambda k:ps(k,kind,par)*m*m/(k*k*(k*k+m*m)))
  print(kind,par,'Kc',kc)
  for e in [1e-3,1e-5,1e-7,1e-9]:
   a=np.sqrt(e)
   if par==1:
    I=quad(lambda th: f(a*np.tan(th),kind)**2*np.cos(a*np.tan(th)*d/2)**2/(np.pi*a),0,np.pi/2,epsabs=1e-8,epsrel=1e-8,limit=500)[0]
    N=quad(lambda th: f(a*np.tan(th),kind)**2*np.cos(a*np.tan(th)*d/2)**2*np.sin(th)**2/(np.pi*a),0,np.pi/2,epsabs=1e-8,epsrel=1e-8,limit=500)[0]
   else:
    I=Q(lambda k:ps(k,kind,par)/(k*k*(k*k+e)))
    N=Q(lambda k:ps(k,kind,par)/(k*k+e)**2)
   gap=e*(mu+I);Z=mu/(mu+N)
   print(e,gap,Z,'scaled',gap/(a if par==1 else e),Z/(a if par==1 else 1))
  e=1e-9; a=np.sqrt(e)
  if par==1:
   assert abs(gap/a-.5)<.001 and abs(Z/a-16)<.02
  else:
   R=mu+Q(lambda k:ps(k,kind,par)/k**4)
   assert abs(gap/e-R)<.0001 and abs(Z-mu/R)<.0001
  zs=[]
  for L in [80.,320.,1280.,5120.]:
   dk=2*np.pi/L;k=dk*np.arange(1,int(60/dk)+1);p=np.sqrt(dk)*k*np.array([f(x,kind) for x in k])/np.sqrt(np.pi)*(np.sin(k*d/2) if par==2 else np.cos(k*d/2));A=k*k+m*m
   B=mu*m*m+np.sum(p*p/k**2); K=B-np.sum(p*p/A)
   v=p/k**2; ZL=mu/(mu+v@v); zs.append(ZL)
   x=np.sqrt(ZL);u=v*x/np.sqrt(mu)
   residual=np.linalg.norm(np.r_[B*x/mu-p@u/np.sqrt(mu)-m*m*x,A*u-p*x/np.sqrt(mu)-m*m*u]);assert residual<1e-10 and abs(x*x+u@u-1)<1e-12 and K>0
   print('ring',kind,par,L,ZL,residual)
  if par==1: assert abs(zs[-1]*5120/(12*mu)-1)<.02
  else: assert abs(zs[-1]-mu/R)<.001
~~~

RESUME HERE: manager audit requested for continuum normalization, threshold normalizability and finite-length scaling, and distinction from PG's BIC. Retire linear threshold scans as arithmetic selector; a distinct next question is whether reciprocal nonlinear relative motion emits its second harmonic into a continuum even when its fundamental has a finite-weight bound pole, derive independent radiation/energy-budget criterion before time evolution. If already studied in a peer lane, choose a distinct nonlinear mechanism. No user notification.
