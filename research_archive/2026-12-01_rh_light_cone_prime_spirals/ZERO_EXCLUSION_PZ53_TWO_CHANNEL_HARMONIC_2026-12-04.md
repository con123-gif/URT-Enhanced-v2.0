# P-Z53 — Independent radiation channels obstruct nonlinear geometric darkness
2026-12-04. P1/G1 OPEN. Exact scoped obstruction / CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING. Manager audit requested. No routine notification.

Continuity: read root AGENTS (8db0201d), selected state/log/protocol/continuity (88bfe9fe/b8574ef0/ca67d897/61459cfd), manager BOARD f64aab6b through M54, ZERO_EXCLUSION 9dcabf1b, relevant SCATTERING and PRIME_GEOMETRY excerpts; P-Z50 commit 7877585f4cf5c461703caeb0aa46989137d79d2c and P-Z52 commit 43f7da06a7a7858cffc9c6afae08ff12d5231782 read in full. P-Z52 explicitly requests source geometry in actual moving-source model. Unlike PG's forced linear port null, the present result tests the second harmonic of the autonomous relative displacement of P-Z50 with two independently propagating mediators. Related literature on nonlinear optical source darkness: https://doi.org/10.1515/nanoph-2021-0379 ; no novelty claim for the general open-channel principle. Earlier full transcripts and auxiliary peer records not exhaustively retrieved. Separate Cathedral CI summary 9e3b6471 reports PASS at 00:10:45Z, run 47230117831, not a check of this result. No old records, gates, workflows, registry, board or schedules changed.

## Model and theorem
Use P-Z50 dimensionless length ell, time ell/c, mass E0/c². Infinite-line reflection sector, reduced particle mass mu>0, two independent massive scalar fields with gaps m1<m2 and A_i(k)=k²+m_i², k>0. Fourier normalization C=2 f(k)/sqrt(pi); J1(d,k)=C cos(kd/2), J2(d,k)=g C sin(kd/2), g>0. Form factor f is positive, smooth and sufficiently decaying (three profiles below); two rigid reciprocal sources, not spontaneously formed matter. With integration over k and summation over species denoted by <,>, E=mu d_dot²/2+<u_dot,u_dot>/2+<u,Au>/2-<J(d),u>. Equations mu d_ddot=<J',u>, u_ddot=J-Au conserve this energy for regular solutions by direct differentiation. The positive masses, independent channels and source symmetry are premises, not RH inputs. At a static equilibrium d0>0 let u0=J/A, p=J', r=J'', v=J''', K=-<r,u0>-<p,p/A>>0, all evaluated at d0. For subgap eigenfrequency w<m1, K=w²(mu+<p,p/[A(A-w²)]>) and the linear field component is R=p/(A-w²).

Suppose m2<2w, and consider a finite-energy periodic small-amplitude branch d=d0+a cos(theta)+O(a²) uniformly in theta, theta=nu(a)t, nu(a)->w. Let B_a=2 mean[(d-d0) exp(2i theta)]/a², bounded by the hypothesis. For k_i(a)=sqrt(4nu(a)²-m_i²)>0, the real-amplitude second Fourier source coefficient divided by a² is p_i(k_i(a)) B_a + r_i(k_i(a))/4 + O(a), uniformly on compact k intervals by Taylor expansion. The field harmonic equation (A_i-4nu²)U_i=J_{i,2} and square integrability force J_{i,2}(k_i(a))=0: a nonzero continuous numerator at its simple root would give a non-L² pole. Homogeneous on-shell distributions cannot cancel it in L². Since m_i>0 finite energy implies u_i in L² (complete the potential square). Thus a necessary condition as a->0 is that the two ratios b_i=-r_i(k_i)/(4p_i(k_i)) coincide, provided p_i(k_i)≠0. Explicitly with z_i=k_i d0/2,
b1=-(k1/8) cot(z1), b2=(k2/8) tan(z2).
If 0<z1,z2<pi/2, their signs are opposite. There is then NO such periodic finite-energy branch in this symmetry sector, even allowing an arbitrary complex second harmonic displacement and all reciprocal reaction. This result uses the actual source geometry rather than P-Z52's prescribed quadratic form factor. It does not exclude finite-amplitude branches, quasiperiodic states, other sectors or channels, or parameter regimes outside this sign condition.

## Quantitative outgoing prediction
Use exp(-i Omega t) with Omega=2w. At second order d=d0+a cos(wt)+a² Re(B exp(-i Omega t))+static O(a²). The outgoing field second harmonic divided by a² is (p B+r/4)/(A-(Omega+i0)²). Projection of particle equation gives
 D B = F,
 D=-mu Omega²-<r,u0>-<p,p/[A-(Omega+i0)²]>,
 F=<p,r/[4(A-(Omega+i0)²)]>+<r,R>/2+<v,u0>/4.
All integrals in this display are bilinear (no conjugation of retarded factors). The exact driven outgoing power coefficient, for this second-order source, is P2/a^4 = sum_open W_i |p_i B+r_i/4|², W_i=pi Omega/(4 k_i); obtained from half the real force amplitude squared times Omega times Im resolvent, Im (A-(Omega+i0)²)^-1=pi delta(k-k_i)/(2k_i). Set L_i=W_i p_i², positive for the two open modes above. Completing the square gives
 P2/a^4 = (L1+L2)|B-(L1 b1+L2 b2)/(L1+L2)|² + L1 L2/(L1+L2) (b1-b2)².
The strictly positive floor is independent of the mechanical second harmonic. A one-open-channel control has floor zero, but the required B may not be realized by autonomous mechanics; opening another independent channel with incompatible ratio creates unavoidable radiation at this order. This is not a uniform-in-time autonomous decay theorem: outgoing calculation is perturbative and excludes incoming radiation. It is an experimentally falsifiable prediction for weak oscillation, not a claimed observed far-field measurement. No prime frequencies or zeta amplitudes inserted.

## Executed physical-model spectral experiment
Local Python/NumPy/SciPy. Compute equilibrium independently from static force, then choose positive reduced mass from linear dispersion to set w=.34 (one open), .4 or .42 (two open); gaps .5,.75, g=1.10, form factors Gaussian, generic power-law and seeded positive Gaussian mixture. These are controlled material preparations, not parameter-free selection or fit to an arithmetic target. Two integration cutoffs 60,120, exact outgoing imaginary part and Cauchy principal-value quadrature; independent discrete Fourier projection of original geometric source for small amplitude 1e-4. No time trajectories in this run. Initial choice g=1.3 yielded negative inferred mass at .34 and was rejected. At g=1.10 a trial w=.45 yielded negative mass for the power control; final frequencies restricted to .34,.4,.42, not a relaxed assertion. No claim that arbitrary frequency can be selected at positive mass.

Final 18 continuum calculations and independent Fourier projections (9 cases times 2 cutoffs), all explicit assertions passed. Equilibrium d0=.807025910/.785693007/.793468197 for Gaussian/power/random at cutoff 120. Across all final cases maximum source-harmonic projection error 1.35e-8 absolute; largest cutoff change in any reported component .000267395 (real B in power control). Fine-cutoff rows in order (floor, outgoing coefficient) at .34,.4,.42:
Gaussian (3.49e-36,1.69003717e-4), (6.46531369e-4,6.52877692e-4), (8.70065912e-4,8.90882418e-4).
Power (0,2.34330294e-4), (6.42163708e-4,6.75669821e-4), (8.61193071e-4,8.89598213e-4).
Random (0,1.36304890e-4), (6.52972227e-4,7.15909988e-4), (8.79112586e-4,1.00023322e-3).
Both-open floor ranges 6.42e-4–8.79e-4 (per unit dimensionless displacement amplitude^4). Single-channel floor is analytically zero, roundoff residual is not physical. Source projection is a finite-amplitude numerical Taylor check, not a full nonlinear PDE or direct energy-conservation measurement. Cutoff agreement not a rigorous interval error bound. Related open-channel orthogonality is established physics; no fundamental discovery or general RH falsification. 

Exact final executed code (OPENBLAS_NUM_THREADS=1 python script.py):
~~~python
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
rng=np.random.default_rng(531204)
weights=rng.uniform(.1,1,4);weights/=weights.sum();widths=rng.uniform(.12,.28,4)
m=np.array([.5,.75]);g=1.10

def f(k,kind):
 if kind=='gauss':return np.exp(-.5*(.2*k)**2)
 if kind=='power':return 1/(1+(.2*k)**2)
 return weights@np.exp(-.5*(widths*k)**2)

def run(kind,w,cut):
 def src(k,d,i):
  z=k*d/2; c=2/np.sqrt(np.pi)*f(k,kind);t=k/2
  J=c*np.cos(z) if i==0 else g*c*np.sin(z)
  p=-c*t*np.sin(z) if i==0 else g*c*t*np.cos(z)
  return J,p,-t*t*J,-t*t*p
 def inte(fn):return sum(quad(lambda k:fn(k,i),0,cut,epsabs=2e-9,epsrel=2e-9,limit=600)[0] for i in range(2))
 def stat(d):
  def q(k,i):
   j,p,pp,_=src(k,d,i);return -p*j/(k*k+m[i]**2)
  return inte(q)
 d=brentq(stat,.01,7,xtol=1e-11)
 def at(k,i):return src(k,d,i)
 def a(k,i):return k*k+m[i]**2
 c0=inte(lambda k,i:at(k,i)[2]*at(k,i)[0]/a(k,i))
 K=-c0-inte(lambda k,i:at(k,i)[1]**2/a(k,i))
 mu=K/w**2-inte(lambda k,i:at(k,i)[1]**2/(a(k,i)*(a(k,i)-w*w)))
 assert K>0 and mu>0,(kind,w,d,K,mu)
 O=2*w
 def ret(fn):
  z=0j
  for i in range(2):
   if O<=m[i]:z+=quad(lambda k:fn(k,i)/(a(k,i)-O**2),0,cut,epsabs=2e-9,limit=600)[0];continue
   k0=np.sqrt(O**2-m[i]**2)
   pv=(quad(lambda k:fn(k,i),0,cut,weight='cauchy',wvar=k0,epsabs=2e-9,limit=600)[0]-quad(lambda k:fn(k,i)/(k+k0),0,cut,epsabs=2e-9,limit=600)[0])/(2*k0)
   z+=pv+1j*np.pi*fn(k0,i)/(2*k0)
  return z
 D=-mu*O**2-c0-ret(lambda k,i:at(k,i)[1]**2)
 F=ret(lambda k,i:at(k,i)[1]*at(k,i)[2]/4)+inte(lambda k,i:at(k,i)[2]*at(k,i)[1]/(a(k,i)-w*w)/2+at(k,i)[3]*at(k,i)[0]/a(k,i)/4)
 B=F/D
 ks=np.sqrt(O**2-m[O>m]**2);ps=np.array([at(k,i)[1] for i,k in enumerate(ks)]);bs=np.array([at(k,i)[2]/4 for i,k in enumerate(ks)])
 weights_rad=np.pi*O/(4*ks);rat=-bs/ps
 best=np.sum(weights_rad*ps*ps*rat)/np.sum(weights_rad*ps*ps)
 floor=np.sum(weights_rad*(ps*best+bs)**2)
 power=np.sum(weights_rad*abs(ps*B+bs)**2)
 fixed=np.sum(weights_rad*bs**2)
 th=2*np.pi*np.arange(4096)/4096; amp=.0001
 delta=amp*np.cos(th)+amp**2*np.real(B*np.exp(-2j*th))
 harmonic=np.array([2*np.mean(np.array([src(k,d+x,i)[0] for x in delta])*np.exp(2j*th))/amp**2 for i,k in enumerate(ks)])
 err=max(abs(harmonic-(ps*B+bs)))
 assert err<2e-7 and power>=floor-1e-14
 if len(ks)==2:assert max(ks*d/2)<np.pi/2 and rat[0]<0<rat[1] and floor>0,(d,ks,rat,floor)
 else:assert floor<1e-25
 return np.array([d,K,mu,B.real,B.imag,floor,power,fixed,err,*rat])
if __name__=='__main__':
 for kind in ['gauss','power','random']:
  for w in [.34,.4,.42]:
   a=run(kind,w,60);b=run(kind,w,120)
   print(kind,w,'coarse',a,'fine',b,'delta',max(abs(a-b)),flush=True)
   assert max(abs(a-b))<.002
~~~

Operational discriminator: calibrate both propagation gaps, static separation, linear relative frequency, independent source form factors and second harmonic displacement. Measure channel-resolved far-field flux vs amplitude with no ongoing drive and no incoming waves. In sign-opposed two-open regime, flux coefficient cannot fall below weighted mismatch floor in weak-amplitude outgoing approximation, even if second harmonic trajectory is adjusted. Compare one-open case, generic source envelopes, and fixed sinusoidal trajectory control. A measured vanishing total flux under independently verified hypotheses would falsify this model. Finite-range interactions, asymmetry, extra dynamical coordinates, other parity sectors and nonlinear amplitude corrections limit identification.

RESUME HERE: manager audit requested for small-amplitude finite-energy branch obstruction, retarded normalization and exact two-channel weighted mismatch. Retire rigid reciprocal two-range geometry as standalone universal arithmetic selector in this regime. Next distinct attempt: move from rigid prescribed sources to dynamical local field solitons with independent deformation degrees of freedom; test whether each added internal coordinate can actually remove an open-channel constraint while preserving energy and autonomous equilibrium, or derive a native obstruction. P1/G1 OPEN. No routine notification.
