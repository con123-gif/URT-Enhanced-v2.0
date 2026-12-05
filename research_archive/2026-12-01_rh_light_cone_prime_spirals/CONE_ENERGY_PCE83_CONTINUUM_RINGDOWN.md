# PCE83 — autonomous continuum ringdown, signed work and radiated spectrum
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (specified linear reciprocal bath); P1/G1 OPEN. Manager audit requested via this owned record. Recovered PCE82 exact commit fa7e51c2026d2641f5444e7c1d681e0282837193 and its complete changed-file derivation; AGENTS.md, relevant sections of state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, CONE_ENERGY 66f5f61a and BOARD M87 1b52819e read. M87 engineered logarithmic event clock is not a spectral tail. Prior CI summary d1a84917, run 47504333458 at 52e43ba, predates this result. No old gate, protected workflow, shared board or schedule edits. Full auxiliary and historical transcript reconciliation incomplete. Literature orientation only: Hsiang and Hu, Phys Rev D 106 125018 (2022), https://doi.org/10.1103/PhysRevD.106.125018, discusses non-Markovian oscillator bath radiation; no priority claim for threshold ringdown.

## Physical model and exact spectral measure
Use PCE82 reciprocal massless Maxwell dipole in d spatial dimensions (longitudinal stiffness already absorbed into K>0 here; M>0 bare inertia). For radial Gaussian mixture f with normalized positive weights w_i, Fourier transform F(k)=sum w_i exp(-a_i² k²/2)>0 at every finite k. In units c=epsilon=1, the transverse radial bath coupling satisfies g(k)^2=C_d k^(d-1) F(k)^2, C_2=1/(4pi), C_3=1/(3pi²). Also test a generic super-Ohmic power control g²=C k³ F², C>0, not assigned to physical 3D Maxwell. Units restored via PCE82 or use arbitrary reference length/time/energy units consistently. No prime or zeta inputs.

Equations M qddot+Kq=-int g Adot dk; Addot+k²A=g qdot. Positive conserved E= (M qdot²+Kq²+int(Adot²+k²A²)dk)/2. Initially q=q0, qdot=v0, A=Adot=0. These are free releases, not periodic drives or phase-matched eigenmodes. The transverse field is initially absent, longitudinal field follows q. Define B(s)=int g²/(s²+k²)dk, D(s)=K+s²(M+B(s)), for Re s>0. Exact transform Q(s)=[q0 s(M+B)+M v0]/D(s), and V(s)=sQ-q0=(-Kq0+M v0 s)/D(s). The q0 numerator is essential (the external-force resolvent alone does NOT describe a release).

Proof of spectral representation for unit displacement and zero velocity: scale mechanical coordinates to sqrt(K)q, sqrt(M)v, field coordinates kA, Adot. The generator is a real skew-adjoint operator: unbounded free multiplication blocks with natural L² domain plus bounded skew coupling because g in L². Energy inner product makes the displacement solution q_d(t) the autocorrelation of the normalized initial displacement vector, hence it is an even cosine transform of a positive probability measure on [0,infinity). Laplace transform divided by s gives its Stieltjes transform in s²: (M+B)/D = int dmu(omega)/(s²+omega²). For omega>0 the boundary value B(-i omega+0) has imaginary part pi g(omega)^2/(2omega), and Im D=-pi omega g²/2<0; continuous smooth boundary on each compact subinterval of positive frequencies. Stieltjes inversion gives a purely absolutely continuous measure there (uniform continuous boundary on each compact, thus no singular measure). At zero no atom, since lim_(s->0+) s²(M+B)/D=0 (B grows at most logarithmically for the tested powers); these exhaust the positive-frequency axis. Therefore
 w(omega)=dmu/domega=K g(omega)^2 / |D(-i omega+0)|²,
 q_d(t)=int_0^infty w(omega) cos(omega t)domega.
Exact sum rules int w=1, int omega² w=K/M (the latter follows by q_d''(0)=-K/M or the finite second moment). For arbitrary q0,v0, q(t)=q0 q_d(t)-(M v0/K) q_d'(t). This is an independent time-domain check of initial-condition sensitivity.

## Threshold asymptotics and signed power
For d=2 write alpha=1/(4pi) in reference units (physical alpha=1/(4pi epsilon c²)). Gaussian-mixture B on the retarded boundary has Re B=alpha log(1/omega)+O(1), Im B=pi alpha/2+O(omega²). The exact exponential integral formulas imply, with derivative-controlled remainders, w=alpha omega/K+O(omega³(1+|log omega|)). At infinity w and its derivatives decrease rapidly (finite Gaussian mixture and D~ -M omega²); no positive-frequency pole since F>0. Integration by parts and the Riemann–Lebesgue lemma give
 q_d(t)=-alpha/(K t²)+o(t^-2),
 q_d'(t)=2alpha/(K t³)+o(t^-3),
 q_d''(t)=-6alpha/(K t⁴)+o(t^-4).
In detail: w'' integrable; (omega w)''' integrable; (omega² w)'''' integrable; their boundary derivatives follow from the small-omega expansion, so two, three, four integrations respectively isolate the displayed terms. The Gaussian E1 expansion supplies the needed differentiated O estimates. Restoring units uses physical alpha and K; alpha/K has units time². For q0!=0 and finite v0 the initial displacement term dominates. For pure velocity q~ -2 M v0 alpha/(K² t³), a different leading power, despite unchanged spectrum of the same system. To derive the latter velocity derivative use q_d'' above.

For rest release q0!=0, E_mech~ alpha² q0²/(2K t⁴), signed work into transverse field P_field=-v(M qddot+Kq)~ 2alpha² q0²/(K t⁵)>0 (not necessarily positive at earlier times). This signed work is local exchange, NOT instantaneous far-field flux at arbitrary radius. Thus ordinary dimension-dependent massless waves generate exact algebraic late-time decay; not a logarithmic discrete spectrum or critical line. For the 3D Gaussian mixture w is smooth even near zero, indeed has a smooth even extension to the full line (Re B even analytic near zero via Dawson function, Im D odd, modulus squared even). Its derivatives decrease rapidly at infinity, so its cosine transform is superalgebraic. For generic g²=C omega³ F², B finite at zero with O(omega² log omega) correction, w=C omega³/K+O(omega^5); four integrations yield q_d~+6C/(K t⁴). Thus even the sign of the displacement tail differs in a generic power control. No universal exponent 1/2 from positivity. These asymptotics are for continuum, not a finite cavity, and restricted to the selected profiles without spectral zeros.

## Independent field-energy observable
For free initial field, each radial mode obeys A(k,t)=g(k) int_0^t sin(k(t-u))/k v(u)du, and hence its instantaneous energy density is g²/2 times |int_0^t v(u) exp(i k u)du|². The asymptotics (and same derivative argument in the power controls) give v in L¹; dominated convergence with integrable g² yields the final field-energy spectral density
 e_infty(omega) = (g²/2) |V(-i omega+0)|²
 = [K q0²/2 + M² v0² omega²/(2K)] w(omega).
No displacement/velocity interference term: the two numerator contributions are in quadrature at real omega. The integral is exactly K q0²/2+M v0²/2 by the two sum rules, matching full energy conservation and vanishing stored mechanical energy. This is the final total transverse-field spectral energy, not an angularly resolved far-field flux. The same positive density that determines free return autocorrelation gives the emitted spectrum, but signed work is a separate time-domain observable. The nontrivial t^-2 tail has no need for an encoded zeta spectrum; its sign and exponent can change with bath and initial data. No claim of new fundamental physical discovery or broad falsification.

## Executed tests
Local Python/NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/pce83.py, exit 0. Four independently chosen material profiles M,K in [.22,.42], one Gaussian and three seeded random Gaussian mixtures. Three bath powers per profile, 12 configurations. 36 independent positive-real Laplace quadrature comparisons plus 24 spectral normalization/moment integrals, 144 weighted Fourier integrals (q,v,acc at four times per profile/power). Normalization/moment displayed errors <=4e-16 in 2D and <=1e-9 asserted in all. At t=1600 all four 2D displacement ratios to predicted coefficient lie [.99999029,.99999298], velocity ratios [.99997408,.99999288], energy ratios [.99998193,.99998683], signed power ratios [.99996768,.99998715]. At t=800 generic cubic-density q ratios lie [.99985508,.99991063]; 3D |t² q| at t=1600 <=4.8e-9. At t=200 one profile still has a large transient acceleration (ratio -9.419), explicitly NOT an asymptotic confirmation at that time; acceleration at t=1600 varies approximately [.9926,1.0108] from numerical differentiation-free Fourier quadrature, not asserted accurate to tighter tolerance. All programmed assertions passed; no native time stepping this cycle (continuum Fourier integrals instead). The high-frequency numerical cutoff and asymptotic special-function guard are numerical approximations, not interval certificates. Positive-real comparisons independently check the spectral inversion; field energy spectrum follows exact analytic derivation and the moments, not a separate far-field experiment. Material values, bath dimensions, prepared displacement and profiles are investigator selected, not fitted.

Physical falsifiable prediction: in a weakly excited 2D electromagnetic continuum above the finite-size infrared cutoff, calibrate K and the low-frequency reactive log slope alpha from independent forced measurement (PCE82). Release dipole at rest from q0; independently measure late mechanical coordinate and signed work via force times velocity. Predict t² q/q0 -> -alpha/K and t^5 P_field/q0² -> 2alpha²/K. Pure initial velocity changes the coordinate tail to t^-3. Measure total outgoing spectral energy (after accounting for propagation and collecting all modes) and compare its normalized density with the cosine spectral measure of the release; repeat in 3D and change the reservoir density/profile. Finite-size returns, dissipation, source deformation, preparation, material dispersion, and experimental dynamic range limit this test. No laboratory validation or nonlinear generation claimed.

## Reproduction (executed)
~~~python
import numpy as np
from scipy.integrate import quad
from scipy.special import expi,dawsn,gamma
rng=np.random.default_rng(831205)
def check(nu,C,M,K,aa,ww):
 a=np.sqrt((aa[:,None]**2+aa[None,:]**2)/2).ravel(); w=(ww[:,None]*ww[None,:]).ravel()
 def density(x):
  if x==0:return 0.
  z=(a*x)**2; f=w@np.exp(-z)
  if nu%2: base=-.5*np.exp(-z)*expi(z) if max(z)<650 else np.array([-.5*np.exp(-zz)*expi(zz) if zz<650 else -.5/zz*(1+1/zz+2/zz**2) for zz in z]); start=1
  else: base=-np.sqrt(np.pi)*dawsn(a*x)/x;start=0
  for j in range(start+2,nu+1,2):base=.5*gamma((j-1)/2)/a**(j-1)+x*x*base
  re=C*(w@base); im=np.pi*C/2*x**(nu-1)*f
  return K*C*x**nu*f/((K-x*x*(M+re))**2+(x*x*im)**2)
 def integ(t,p=0,kind='cos',tol=2e-13):
  def f(x):return x**p*density(x)
  if t==0:return quad(f,0,12/min(a),epsabs=tol,epsrel=tol,limit=400)[0]
  grid=np.r_[0,.1,.3,.5,.7,.9,1.2,1.6,2.2,3.5,6,12/min(a)];grid=np.unique(np.sort(grid))
  return sum(quad(f,l,r,weight=kind,wvar=t,epsabs=tol/len(grid),epsrel=tol,limit=300)[0] for l,r in zip(grid[:-1],grid[1:]))
 norm=integ(0); m2=integ(0,2); assert abs(norm-1)<1e-9 and abs(m2*M/K-1)<1e-9,(norm,m2)
 for s in [.2,.7,1.4]:
  B=C*quad(lambda x:x**nu*(w@np.exp(-(a*x)**2))/(s*s+x*x),0,np.inf,epsabs=1e-13)[0]
  lhs=quad(lambda x:density(x)/(s*s+x*x),0,12/min(a),epsabs=1e-12,limit=400)[0]
  rhs=(M+B)/(K+s*s*(M+B));assert abs(lhs-rhs)<1e-9
 T= np.array([200.,400.,800.,1600.]); rows=[]
 for t in T:
  q=integ(t); v=-integ(t,1,'sin'); acc=-integ(t,2); E=(K*q*q+M*v*v)/2; P=-v*(K*q+M*acc);rows.append((q,v,acc,E,P))
 arr=np.array(rows)
 if nu==1:
  ratios=arr/np.column_stack([-C/K/T**2,2*C/K/T**3,-6*C/K/T**4,C*C/(2*K*T**4),2*C*C/K/T**5]);print('2d',M,K,aa, 'norm/m2',norm,m2*M/K,'ratios',ratios);assert np.max(abs(ratios[-1,:2]-1))<.015 and np.max(abs(ratios[-1,3:]-1))<.03
 elif nu==3:
  ratios=arr[:,0]/(6*C/K/T**4);print('power3',M,K,'q ratios',ratios);assert abs(ratios[-2]-1)<.04
 else:
  print('3d',M,K,'t^2q',arr[:,0]*T**2);assert abs(arr[-1,0]*T[-1]**2)<.0001
 return abs(norm-1),abs(m2*M/K-1)
for j in range(4):
 aa=np.array([.8]) if j==0 else rng.uniform(.5,1.,3);ww=np.ones(1) if j==0 else rng.dirichlet(np.ones(3));M,K=rng.uniform(.22,.42,2)
 for nu,C in [(1,1/(4*np.pi)),(2,1/(3*np.pi**2)),(3,.15)]:check(nu,C,M,K,aa,ww)
~~~

RESUME HERE: continuum free-release spectral weight and asymptotic field work are both controlled by ordinary dimension-dependent threshold density. Next test reciprocal multi-dipole geometry: derive multipole cancellation of the infrared bath density from independently chosen local/collective excitation; check whether any protected exponent or frequency ratio is dynamically selected rather than prepared. Coordinate with manager's protected-ratio handoff. P1/G1 OPEN. No notification warranted; no substantial arithmetic-specific physical discovery.
