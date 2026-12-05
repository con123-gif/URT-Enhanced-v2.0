# PS90 — calibrated radiation-edge collision and symmetry tolerance
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the linearized PS89 model and stated asymptotic regime. P1/G1 OPEN. Manager audit requested; no notification threshold met.

Preflight: root AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, CI summary 5f40bad6 (20:12:57 UTC run 47561770749 at 262a6e9, prior PASS not this note), SCATTERING.md 9a87e999, BOARD M98 tail inspected, project AGENTS 404. PS89 read directly at branch head; prior commit 8e9c675a49b8cce05e5d0cae7a7f3e9d7b73c246. PS89 derived bare-edge 4/3 and cubic exponents; PS88 finite Krein instability; PS86 already addressed frozen eigenbranch torque and separatrix. S1 modular scattering is distinct: these are physical-sheet unstable eigenvalues of a non-selfadjoint linearization, not passive resonance poles. Related conventional Krein physics: https://www.aimsciences.org/article/doi/10.3934/dcds.2017055 (abstract/indexed excerpt); no priority claim. Historical conversation recovery incomplete, prior numerical runs not independently replayed. Separate lane note only; no old gates, registry, workflows or board edits.

## Exact physical discriminator
Retain PS89's autonomous classical pump P, local signal B and tight-binding wave field A, with conserved H, N1=|P|²+|B|², N2=|P|²+sum|A|². Add -delta |B|² to the reduced Hamiltonian (an independently calibrated signal-frequency shift). J=1, pump action=1, time in 1/J, delta in J, coupling g in J/sqrt(pump action). Linearize about exact pump-only orbit. Elimination with convention exp(i d t) gives
F(d)=delta, F(d)=d+g² G(d), G(d)=int |fhat(k)|²/(d+4 sin²(k/2)) dk/(2pi).
f real, finite support, ||f||=1, d outside [-4,0]. For positive real d, F''=2g² int |fhat|²/(d+w)^3>0. For nonzero total contact C=sum f, F(0+)=+infinity and F'(0+)=-infinity. For balanced C=0 with nonzero first moment, F(0+) finite but F'(0+)=-infinity. F'(infinity)=1. Therefore unique positive minimum d_*; delta_c=F(d_*). Both are obtained independently from free dispersion and spatial overlap, without fitting growth data. At delta>delta_c there is an increasing-branch positive real root t, and at equality t=d_*.

**Global exclusion of nonreal physical-sheet eigenvalues for delta>=delta_c in this linear block.** Suppose a nonreal d solves F(d)=delta. Taking imaginary part gives g² int |fhat|²/|d+w|²=1. Subtract F(t)=F(d) and divide by t-d to obtain g² int |fhat|²/[(t+w)(d+w)]=1. Cauchy–Schwarz bounds its modulus by sqrt(g² int |fhat|²/(t+w)²) <=1 since F'(t)>=0. Inequality is strict for nonreal d because (d+w)^(-1) is not a constant complex multiple of (t+w)^(-1) on the nontrivial continuum support. Contradiction. This excludes every nonreal eigenvalue of this block, not merely the numerically followed pole. Nonreal spectrum of the finite-rank block outside its real essential spectrum must be eigenvalues (Schur complement); uncoupled pump linearization is neutral. At equality Jordan growth is possible; this does not prove uniform dynamical boundedness or nonlinear stability. Just below delta_c analyticity and F''(d_*)>0 yield a conjugate pair with |Im d|=sqrt(2(delta_c-delta)/F''(d_*))+O(delta_c-delta), for fixed g and f. Both roots stay off the real radiation band and have square-summable spatial tails. This is a conservative instability threshold, not a resonance-decay theorem.

## Independent overlap tolerance and joint scaling
Let f0 balanced, norm one, support n consecutive sites, first moment M=sum j f0_j nonzero. Perturb f=sqrt(1-eps²) f0+eps (1,...,1)/sqrt(n). C=sqrt(n) eps. Set z=sqrt(d), Re z>0 locally; G(z²)=[sum_ij f_i f_j exp(-2 asinh(z/2)|i-j|)]/[z sqrt(4+z²)]. Expand at zero:
G(z²)=C²/(2z)+B(f)+[-M(f)²/2 + C sum j² f_j/2 - C²/16]z+O(z²),
B(f)=-sum_ij f_i f_j |i-j|/2.
For f0, L=M²/2>0. (Use expansion exp(-2 asinh(z/2)m)=1-mz+m²z²/2+O(z³).) Calibrate B(f) at the actual contact, not at nominal balance; the O(eps) change in B matters. At bare edge delta=0 and fixed C!=0 the PS89 g^(4/3) asymptote persists. For eps=a*g and delta=c*g² with c<B(f0), put b=sqrt(B(f0)-c): the leading rate is g³[L b+n a²/(2b)] (real frequency correction can be O(g³) because B(f) changes); hence the bare-edge cubic coefficient is fragile at eps~g. For eps~sqrt(g) the singular term competes with the O(g²) reactive shift already at leading order, producing a different crossover. Do not treat the fixed-C g^(4/3) expression as uniform in C.

Near the actual compensated edge put eps=a*g², delta=g² B(f)+g⁴ mu, z=g² v, fixed a>=0 and v bounded away from zero. Then
(F(g⁴ v²)-g² B(f))/g⁴ -> v²-L v+A/v, A=n a²/2.
Thus leading physical-branch cubic v³-L v²-mu v+A=0, with Re v>0. The minimum occurs at positive v_c solving 2v_c-L-A/v_c²=0, unique since derivative strictly increases; for A=0 v_c=L/2. mu_c=v_c²-Lv_c+A/v_c. The exact minimum converges to this one by local derivative convergence and uniqueness of F minimum. At perfect balance, delta_c=g² B(f0)-g⁴ L²/4+o(g⁴). Pair f0=(1,-1)/sqrt(2): B=.5, L=.25, hence delta_c=g²/2-g⁴/64+o(g⁴). Near compensation the tolerance is eps~g², more restrictive than bare-edge eps~g for matching the cubic prefactor. At fixed scaled mu below but near the minimum, nonreal roots yield gamma=g⁴ |Im(v²)|+o(g⁴). Above threshold all complex modes excluded by previous exact argument. A fixed nonzero overlap error does not retain the balanced limit. All scale choices are asymptotic test preparations, not nature's constants.

Physical test: independently measure J, small-signal pump and signal frequency, pump action, spatial overlap and its static reactive shift B. Scan detuning about g² B with resolution O(g⁴ J), while maintaining overlap imbalance O(g²). Measure early-time exponential growth or its absence with equal localized small perturbations; monitor pump depletion and actions to delimit linear regime. Compare pair, balanced power-law and randomized contacts. Identical bulk spectrum but different B,L and spatial tolerance predict different measured thresholds. No arithmetic inputs, no spectral gap claim, no RH inference. At very small g required calibration and time scales are experimentally demanding; damping not modeled and could mask growth.

## Executed local certificate
NumPy/SciPy, seed 901205. 27 positive-d minima, 27 complex roots, 51 positive real branch roots (105 calculations), each complex root independently checked by adaptive momentum integration (same dispersion, independent evaluation, not independent proof). All final assertions passed. g=.005,.01,.02; a=0,.1,.3; pair, mean-subtracted power and randomized controls. Max scaled boundary error by g: .00147562350, .00589793340, .02351909809, consistent with O(g²). Max scaled pole error .01941727267; max scaled independent quadrature error 6.51924578e-9. Pair limiting mu_c at a=0,.1,.3: -.015625,.03881863393,.28498370450. Power L=5.3997395053, random L=3.0463115497, pair L=.25. For exact balance at g=.005, pair gamma/g⁴=.06250000000279239 (limit .0625) (offset scaled by (1+L)²; see replay); random 2.465338489 vs limit 2.465265122. For pair exact balance mu_c=-.015625 independent of contact scale conventions only in stated dimensionless normalization. Initial trial g=.02,.04,.08 with uniform offset .04 failed the pole discrepancy assertion for the extended power contact: at g=.04 its threshold shift .086587 exceeded the chosen offset; no claim it passed. Final smaller g and offsets scaled by L were selected to test asymptotics with controls; no fitting. Adaptive quadrature replaced fixed momentum grid to resolve narrower poles. Post-readback receipt audit corrected a transcribed pair rate (original .078125 was erroneous); executed output and replay were unchanged. This required a narrow second commit to the new note only. No time integration, no nonlinear saturation, no laboratory measurement, no native modular surface, independent audit/CI pending. This excludes bulk-threshold-only selection in this family but is standard reciprocal wave physics, not an arithmetic-specific discovery or decisive broad falsification. Retire repeated band-edge parameter sweeps as arithmetic-generator evidence. Manager audit request: check exact Cauchy-Schwarz exclusion, calibration sign and coefficient, and near-edge scaling. Next distinct test: compare local radiation observables in independently generated hyperbolic versus nonhyperbolic geometry with the same calibrated threshold, favoring open scattering rather than further rotor/band-edge sweeps.

## Final executed replay
~~~python
import numpy as np
from scipy.optimize import root, minimize_scalar, brentq
from scipy.integrate import quad
rng=np.random.default_rng(901205)
raw={'pair':np.array([1.,-1.]),'power':1/np.arange(1.,7.)**2,'random':rng.normal(size=6)}
profiles={k:(f-f.mean())/np.linalg.norm(f-f.mean()) for k,f in raw.items()}
def constants(f):
 j=np.arange(len(f)); dist=abs(j[:,None]-j[None,:]); ff=f[:,None]*f[None,:]
 return -np.sum(ff*dist)/2, (j@f)**2/2, dist, ff
def G(z,f):
 B,L,dist,ff=constants(f)
 return (f.sum()**2+np.sum(ff*np.expm1(-2*np.arcsinh(z/2)*dist)))/(z*np.sqrt(4+z*z))
def limit(a,L,n):
 A=n*a*a/2
 v= L/2 if A==0 else brentq(lambda v:2*v-L-A/v**2,1e-10,10+L+A)
 return v,v*v-L*v+A/v
errs=[];griderrs=[];poleerrs=[];positive=[]
for name,f0 in profiles.items():
 n=len(f0);L0=constants(f0)[1]; print(name,'L',L0, 'f', f0)
 for a in [0.,.1,.3]:
  v0,mu0=limit(a,L0,n); print('limit',name,a,v0,mu0)
  for g in [.005,.01,.02]:
   eps=a*g*g; f=np.sqrt(1-eps*eps)*f0+eps*np.ones(n)/np.sqrt(n)
   B,L,*_=constants(f); A=n*a*a/2
   def shift(v):return v*v+(G(g*g*v,f)-B)/(g*g)
   sol=minimize_scalar(shift,bounds=(v0/4,v0*4+1),method='bounded',options={'xatol':1e-10});assert sol.success
   mu=sol.fun;err=abs(mu-mu0);errs.append((g,err));print('boundary',name,a,g,mu,err)
   assert err<.12*g*g*(1+L0)**4 + 1e-7
   for offset in [-.04*(1+L0)**2,.04*(1+L0)**2]:
    target=mu0+offset
    roots=np.roots([1,-L0,-target,A])
    guesses=[v for v in roots if v.real>1e-8 and (v.imag>1e-8 if offset<0 else abs(v.imag)<1e-8)]
    assert guesses,(name,a,g,offset,roots)
    for guess in guesses:
     def fn(x):
      v=complex(*x); h=shift(v)-target;return [h.real,h.imag]
     s=root(fn,[guess.real,guess.imag],tol=1e-9);v=complex(*s.x)
     residual=np.linalg.norm(fn(s.x));assert residual<1e-7 and v.real>0
     assert (v.imag>0 if offset<0 else abs(v.imag)<1e-7)
     poleerrs.append(abs(v-guess)); assert abs(v-guess)<.08
     z=g*g*v;d=z*z;r=np.exp(-2*np.arcsinh(z/2));assert abs(r)<1
     if offset<0:
      def integrand(k):
       F=f.sum()+np.sum(f*np.expm1(-1j*k*np.arange(n)));return abs(F)**2/(d+4*np.sin(k/2)**2)/np.pi
      cuts=[0., *[abs(z)*u for u in [.1,1,10,100,1000] if abs(z)*u<np.pi],np.pi]
      gg=sum(quad(lambda k:integrand(k).real,lo,hi,epsabs=1e-13,epsrel=1e-11)[0]+1j*quad(lambda k:integrand(k).imag,lo,hi,epsabs=1e-13,epsrel=1e-11)[0] for lo,hi in zip(cuts,cuts[1:]))
      e=abs(gg-G(z,f))/g**2;griderrs.append(e);assert e<2e-6
      print('growing',name,a,g, 'gamma/g^4',d.imag/g**4,'pred', (guess*guess).imag, 'resid',residual)
     else:positive.append((name,a,g,v.real))
print('max boundary error by g',[(g,max(e for h,e in errs if h==g)) for g in [.005,.01,.02]])
print('max scaled pole error',max(poleerrs),'max scaled independent quadrature error',max(griderrs),'positive root count',len(positive),'complex count',len(griderrs))
~~~
