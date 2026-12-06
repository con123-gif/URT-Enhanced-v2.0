# P-U100 — autonomous crossed-channel oscillator spectrum
2026-12-06. Manager handoff; independent audit requested. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped finite experiment and exact model identities. U99 commit 19f71c729ba59f846683835b06163e432d2a6118 and live blob 6d63a187 read; redirect from generic vortices as requested. AGENTS a45bff80, continuity 61459cfd, BOARD c1f23b84 (searched full text; M31/PG product-mode array, M56 chiral-chain, M66–68 expanding ring excluded from duplication), URT_SPIRALS bf50a2e6, ARITHMETIC_SPECTRUM e3034a7c checked. Historical separate notes, complete state/log/CI retrieval incomplete. Independent physics lane supersedes Cathedral queue; no old evidence, workflows or schedules changed.

## Hypothesis and physical prediction
Can two reciprocal nonlinear oscillator coordinates with classically open escape valleys generate logarithmic spectral enhancement without arithmetic labels, imposed spiral pitch, or imposed log frequencies? Test autonomous quantum Hamiltonian H=-d_x²-d_y²+x²y²+epsilon(x²+y²)+ax*x⁴+ay*y⁴. Physical units for H_phys=p²/(2m)+g X²Y²: L=(hbar²/(2mg))^(1/6), E*=hbar²/(2mL²), t*=hbar/E*. Dimensionless x=X/L; epsilon,ax,ay are independently adjustable ratios of quadratic and quartic stiffness to E*, not fitted. H is time-independent; unitary evolution conserves norm and energy exactly. In classical version Hamiltonian flow conserves energy. Actual experiment below is stationary spectral calculation, not time integration.

For epsilon=ax=ay=0 the classical phase volume below any E>0 is infinite (cross channels). Yet the transverse oscillator -d_y²+x²y² at fixed x has floor |x|. In quadratic form sense split H as -Delta/2 +(-d_x²+x²y²)/2+(-d_y²+x²y²)/2. Then H >= -Delta/2+(|x|+|y|)/2. The latter confines, hence compact resolvent for Friedrichs H by compact form embedding. This demonstrates a real physical zero-point confinement mechanism but is not new: B. Simon, "Some quantum operators with discrete spectrum but classically continuous spectrum," Ann Phys 146 (1983) 209–220; and "Nonclassical eigenvalue asymptotics," JFA 53 (1983) 84–98, https://doi.org/10.1016/0022-1236(83)90047-2 ; publication metadata https://www.math.caltech.edu/simon/biblio.html. Known asymptotic N(E) proportional to E^(3/2) log E (not claiming constant or independently proving theorem); secondary reference https://arivero.github.io/navstokgap/notes/low-dimensional-mass-gap.html. This differs from RH zero count proportional to E log E if E is calibrated energy/frequency of Schrödinger evolution. If used as positive stiffness operator of second-order scalar wave equation, frequency sqrt(E) instead yields omega³ log omega. Arbitrary nonlinear relabeling of energy is not a physical derivation. No prime or golden data entered.

Separate exact physical discriminator from classical canonical partition (dimensionless beta=E*/kBT and phase measure dx dy dp_x dp_y/(2pi)^2, classical H=p²+V). Integrating momenta gives Z=(4pi beta)^-1 integral exp(-beta V) dxdy. For epsilon>0, ax=ay=0 integrate y Gaussian, then x=sqrt(epsilon)sinh t, to obtain Z=beta^(-3/2) exp(z) K0(z)/(4 sqrt(pi)), z=beta epsilon²/2. K0 is modified Bessel. At high temperature beta^(3/2) Z grows as [log(4/(beta epsilon²))-EulerGamma]/(4 sqrt(pi)). For ax,ay>0 and epsilon=0, write V=r⁴ C(theta), C=cos²theta sin²theta+ax cos⁴theta+ay sin⁴theta; radial integration yields beta^(3/2)Z=integral C^(-1/2)dtheta/(16 sqrt(pi)), constant at ALL beta. Thus adding positive quadratic confinement does not remove the high-temperature logarithmic enhancement, but closing escape directions with positive quartic stiffness does. These are classical partition identities, not equality to quantum trace at finite temperature. Independent thermodynamic prediction: beta U_class=3/2+z(K1(z)/K0(z)-1) for soft closure; strictly 3/2 for homogeneous positive quartic closure. Measure thermal mean energy as function of independently calibrated epsilon,T and compare radial quartic control; quantum effects, limited trap range and thermal equilibration constrain experimental applicability. No claim of RH or new universal law.

## Executed local calculation
Container Python NumPy/SciPy with OPENBLAS_NUM_THREADS=1. Harmonic basis parity blocks, four blocks per spectrum. 18 complete spectra (12 primary at n=40,56,72; six randomized quartic controls at n=40,56), 72 block eigenvalue solves, 12 classical partition evaluations. Counts include multiplicity, thresholds E=[5,8,12,16,20], Emax=22. Project exact polynomial matrices with four-state padding, kinetic from oscillator H0-X². Counts monotonically nondecreasing with nested basis to printed precision. No asymptotic fits.

|case|n40|n56|n72|ground n72|
|---|---|---|---|---:|
|cross|9,20,39,58,79|9,22,41,64,85|9,22,45,68,91|1.108223157592|
|soft epsilon=.1|7,16,29,48,71|7,16,29,48,73|7,16,29,48,73|1.251414307905|
|quartic ax=ay=.1|4,8,17,26,36|4,8,17,26,36|4,8,17,26,36|1.356769545721|
|radial ax=ay=.5|3,6,10,15,21|3,6,10,15,21|3,6,10,15,21|1.861092068381|

Max first ten level difference n56 vs n72 cross 1.7902863e-8, soft 3.5103653e-10, quartic 2.6148e-12, radial 1.3074e-12. First 30 differences cross .0309454, soft 1.67649e-6, quartic 2.6148e-12, radial 1.9611e-11. IMPORTANT cross higher counts not converged; do not infer asymptotic exponent from them. At E20 the n72 count 91 vs n56 85 is only variational lower-count evidence (modulo numerical roundoff), not a full count. For beta=1,.1,.01,.001 soft classical normalized partition [.7674992786,1.0889837693,1.4132836313,1.7379952890]; quartic .522489705568 at all four; radial .313328534329 at all four. Difference per decade approaches log(10)/(4sqrt(pi))=.32477. Random controls generated ax in [.02,.18] with ay=.2-ax, preserving total added quartic coefficient, not exact energy matching. At both resolutions: ax=.153597061 counts [4,9,18,25,37]; ax=.115448644 [4,8,16,26,35]; ax=.066218119 [4,8,16,26,36]; max first ten refinement error 4.35e-11. All programmed assertions passed after extending initial completed four-case run with random controls. No physical experiment, dynamic phase measurements, level-spacing audit, or CI claim. Model parameters selected, no spontaneous formation of cross geometry, no test of golden spirals this cycle (redirect per U99), no arithmetic or RH-critical threshold. Known physics plus model-specific numerical control, not a fundamental discovery.

## Reproduction — executed final code
~~~python
import numpy as np
from scipy.linalg import eigh
from scipy.special import k0e
from scipy.integrate import quad
# H=-d_x^2-d_y^2+x^2*y^2+eps*(x^2+y^2)+a*(x^4+y^4)
# basis: unit harmonic oscillator. use parity blocks; projected x4 uses padding.
def spec(n,eps,a,Emax=22):
 out=[]
 ax,ay=(a,a) if np.isscalar(a) else a
 for p in [0,1]:
  for q in [0,1]:
   def ops(p):
    k=np.arange(n+4); X=np.diag(np.sqrt(k[1:]/2),1);X+=X.T; X2=X@X; X4=X2@X2; T=np.diag(2*k+1)-X2;idx=np.arange(p,n,2);i=np.ix_(idx,idx)
    return X2[i],X4[i],T[i],np.eye(len(idx))
   x,x4,tx,ix=ops(p);y,y4,ty,iy=ops(q)
   H=np.kron(tx,iy)+np.kron(ix,ty)+np.kron(x,y)+eps*(np.kron(x,iy)+np.kron(ix,y))+ax*np.kron(x4,iy)+ay*np.kron(ix,y4)
   out.extend(eigh(H,subset_by_value=(-1,Emax),eigvals_only=True,check_finite=False))
 return np.sort(out)
# classical partition integral using exact angular integration for eps=0 and a>0
# Z=(4*pi*beta)^-1 integral exp(-beta V) dx dy
# radial integral analytic for eps=0: sqrt(pi)/(4 sqrt(beta*C))
def zclass(b,e,a):
 if a==0:
  # integrate y Gaussian, x=sqrt(e)*sinh(t) -> integral sqrt(pi/b)* exp(-b*e^2*sinh(t)^2) dt
  return k0e(b*e*e/2)/(4*np.sqrt(np.pi)*b**1.5)
 C=lambda t: np.cos(t)**2*np.sin(t)**2+a*(np.cos(t)**4+np.sin(t)**4)
 assert e==0
 return quad(lambda t:1/np.sqrt(C(t)),0,2*np.pi,epsabs=1e-10)[0]/(16*np.sqrt(np.pi)*b**1.5)
if __name__=='__main__':
 cases=[('cross',0,0),('soft',.1,0),('closed',0,.1),('radial',0,.5)]
 E=np.array([5,8,12,16,20]);res={}
 for n in [40,56,72]:
  for name,e,a in cases:
   s=spec(n,e,a);c=np.searchsorted(s,E,side='right');res[n,name]=(s,c);print('spectrum',n,name,'ground',s[0],'counts',c.tolist(),flush=True)
 for name,e,a in cases:
  s,c=res[72,name];t,d=res[56,name];m=min(len(s),len(t));print('refinement',name,'countdiff', (c-d).tolist(),'max first10 eigdiff',max(abs(s[:10]-t[:10])),'max first30',max(abs(s[:30]-t[:30])),'count/E^1.5', (c/E**1.5).tolist(),flush=True)
 for name,e,a in cases[1:]:
  for b in [1,.1,.01,.001]: print('classical',name,b,zclass(b,e,a)*b**1.5,flush=True)
 assert max(abs(res[72,'cross'][0][:10]-res[56,'cross'][0][:10]))<.005
 assert all(np.all(res[72,name][0][:10]<=res[56,name][0][:10]+1e-8) for name,e,a in cases)
 assert all(np.all(res[72,name][1]>=res[56,name][1]) for name,e,a in cases)
 rng=np.random.default_rng(100)
 for i in range(3):
  ax=rng.uniform(.02,.18);ay=.2-ax
  ss=[spec(n,0,(ax,ay)) for n in [40,56]]
  counts=[np.searchsorted(s,E,side='right') for s in ss]
  print('random',i,ax,ay,counts[0].tolist(),counts[1].tolist(),max(abs(ss[0][:10]-ss[1][:10])))
  assert np.array_equal(*counts) and max(abs(ss[0][:10]-ss[1][:10]))<1e-6
 print('assertions passed')
~~~

## RESUME HERE / manager
P1/G1 OPEN. Known quantum crossed-channel confinement offers independent example of logarithmic enhancement, but wrong spectral power for physical energy or ordinary wave frequency. Do not pursue relabeling E or arbitrary fractional dispersion. Next investigate whether a genuinely local, conserved wave model generates a logarithmic spectral correction in a *measurable* transition or transport observable, with calibrated energy and phase, instead of another cumulative density fit. Check latest board and avoid overlap with PG product-mode array, AS transition spectroscopy and manager band-contact feedback. Audit Bessel formula and dimensional mapping; no notification, prior evidence retained.
