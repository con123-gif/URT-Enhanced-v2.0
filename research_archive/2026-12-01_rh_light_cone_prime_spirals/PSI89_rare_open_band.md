# PSI89 — a vanishing fraction of high-band channels destroys permanent confinement
2026-12-05. Manager handoff M101. Scoped THEOREM / CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, independent audit requested. No RH-specific discovery. Sources read: root AGENTS.md, openings of RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL, SPIRAL_INTERACTIONS, BOARD opening and latest M101 tail; PSI88 exact file at branch and commit 28376fce5f13b6077c7d6660f05857ed3a855d59. Latest Cathedral CI PASS e0567c5 unrelated to this certificate. Conversation search recovered earlier general high-frequency radiation, two-clock, and arithmetic interference findings; no exact rare-open-band calculation recovered. Full transcripts, board middle and complete specialist archive not retrieved. Do not claim literature novelty. Independent RH lane, no Cathedral native operator substitution or gate changes.

## Physical model and exact obstruction
Continue PSI88: unit root and lead masses, root velocity initially 1, all displacements and other velocities zero; positive root-to-lead springs c_i, sum c_i=4, max c_i<=1; internal springs b_i=1 or 2 on each semi-infinite chain. Time unit sqrt(m/k0), frequency sqrt(k0/m), stiffness unit k0, initial kinetic energy m v0^2/2. Conservative Newtonian spring dynamics; no prescribed frequencies apart from dispersion set by the physical spring constants, no primes or zeta input. Two populations L (b=1) and H (b=2) have independently measured squared-frequency bands [0,4] and [0,8]. Write S=sum_L c_i², H=sum_H c_i² (here H is a coupling moment, not the earlier arithmetic echo transform).

For z in the upper half-plane let g_i be the surface resolvent of disconnected lead with first diagonal b_i+c_i and all others 2b_i. Its quadratic form is nonnegative and bounded above by 4b_i since c_i<=b_i. Standard scalar elimination gives
g_i(z)=[z/2-c_i+sqrt(z(z-4b_i))/2]^(-1),
R(z)=[z-4-sum_i c_i² g_i(z)]^(-1).
Square root analytic off [0,4b_i], asymptotic to z-2b_i at infinity, positive above band, positive imaginary on upper band lip. Formula follows from bulk continued fraction with off-diagonal -b_i. Spectral density rho=-Im R/pi, and partial positive densities
rho_i(lambda)=c_i²[-Im g_i(lambda+i0)] |R(lambda+i0)|²/pi.
Sum_i rho_i=rho a.e. This is a channel-resolved root spectral measure. It is also the outward energy fraction density in lambda for this impulse: the one-sided Fourier transform of q(t)=sin(sqrt(L)t)e_root/sqrt(L) is (L-(omega+i0)^2)^(-1)e_root; in the propagating lead the outgoing profile Q_j=c_i*g_i*R times an irrelevant sign and a unit modulus phase e^(ik(j-1)), lambda=2b_i(1-cos k). For real motion the integrated outward bond current -b_i(q_(j+1)-q_j)(v_j+v_(j+1))/2 equals (1/pi)int_0^infty b_i omega sin(k)|Q_j|² d omega on propagating frequencies by Parseval, evanescent part contributes zero. Normalize by initial energy 1/2 and use d lambda=2 omega d omega and -Im g_i=b_i sin(k)|g_i|² to obtain int rho_i. One can apply Parseval to velocity and bond strain, not necessarily q itself; for each fixed finite set of positive couplings the root resolvent is O(lambda^(-1/2)) as lambda->0 (expand g_i=-1/c_i-i sqrt(b_i lambda)/c_i²+O(lambda)), so velocity and strain transforms bounded near zero, decay at high frequencies, and are square integrable; the other band edges are bounded when a high-band channel is present and the root denominator at 8 is positive. Thus integrated current well defined by L2 product; no claim that a finite observation captures that integral.

If even one high-band channel is present, there is no root-visible eigenmode in [0,8]: any square-summable solution on that chain at an in-band or edge lambda is identically zero there, and its first equation forces root zero. Positivity excludes negative eigenvalues. Above 8 the root Schur denominator is strictly increasing, since each g_i' < 0. At 8 each g_i<=1/3, sum c_i²<=4, so denominator >=8-4-4/3>0. Hence no root-visible eigenvalue above 8 either. The finite sum of algebraic surface resolvents is analytic on interiors of the open intervals apart from the two edges and has a strictly nonzero imaginary denominator in (0,8), so no singular continuous root measure; possible atoms at the edges were excluded. Therefore total eventual outward energy fraction is exactly 1 for every such finite configuration. Without high-band channels PSI88 has a true above-band bound at K=4 (since sum c_i²/(2-c_i)>0), with escaping fraction asymptotic to sqrt(S)/(4 sqrt(2)). This is an exact discontinuity of the infinite-time observable, not a discontinuity in finite-time motion. A high-band port can be arbitrarily weak but still destroys the root-visible bound state.

## Two-scale asymptotic and independently testable prediction
Assume max c_i->0, H>0, H=o(S), S->0. Let lambda_* solve Re R(lambda+i0)^(-1)=0 near 4+S/2. Uniformly for lambda=4+aS with a in [1/4,3/4], g_L->1/2, g_H->1/4-i/4; hence Re denominator = S(a-1/2+o(1)), giving a root there and lambda_*=4+S/2+o(S). On this interval the derivatives of g_L are O(S^(-1/2)), and those of g_H are bounded, so derivative of real denominator is 1+O(sqrt(S)+H), guaranteeing uniqueness there. For fixed y, lambda=lambda_*+Hy still lies above 4, and Re denominator/H->y, Im denominator/H->1/4. No low-band propagating density there. Consequently
H sum_H rho_i(lambda_*+Hy) -> (1/4)/(pi*(y²+1/16)).
Extend scaled density by zero outside [0,8]. Since its integral is <=1 and limit is normalized Cauchy, Fatou gives integral->1, then Scheffe gives L1 convergence; low-band integrated fraction->0, and the full rescaled measure has the same limit. This does not require a rate for H/S beyond vanishing. It proves that a port family with vanishing squared coupling share carries asymptotically ALL eventual escape, not its naive coupling share, because the dominant ports close at the shifted collective frequency. No fitted coefficient. Half-width in lambda H/4, in dimensionless omega H/16 at leading order. For phase-sensitive return U(t)=int exp(-i sqrt(lambda)t)dmu, on t=tau/H the demodulated return exp(i sqrt(lambda_*)t) U(t) -> exp(-|tau|/16). Tightness of scaled measure and uniform Taylor expansion of sqrt on bounded y prove it from the Cauchy characteristic function. This is a scaling limit, not an exact exponential at arbitrarily late finite-M time.

Equal c_i=4/M and one high-band chain give H=16/M², S~16/M. The resonance frequency shift is order M^(-1) but decay time (amplitude e-fold) is M² in dimensionless units, rather than M for all high-band chains at fixed K and equal partition (PSI88 interior limit with different bath stiffness). Compare three matched controls: all low bands (true trapping), one high band (eventual full escape mostly through that one), all high bands (faster eventual full escape). Physical units for time multiply by sqrt(m/k0). Lab: calibrate both bands and individual attachment stiffnesses before pulse, count channels, hold total stiffness fixed at 4*k0, measure root phase/linewidth and integrated far-lead energy, resolve duration proportional to M² and suppress end reflections. A golden ordering cannot enter the leading limit except through measured H,S; no privileged irrational constant. The effect is conventional linear resonance/band selection, not evidence for RH, a prime spectrum or autonomous topology.

## Executed local certificate (Python NumPy/SciPy, seed 8901)
16 rare-high configurations (equal, golden quasiperiodic, power-law and random at M=32,128,512,2048); three all-high controls. All programmed assertions passed. Quadrature uses atan rescaling for narrow high-band peak; separately integrates low-band density. Maximum total spectral mass discrepancy 3.5995205038830136e-8. Equal M=32/128/512/2048 high-band fractions .8788047004/.9379869128/.9688111579/.9843826456, low-band .1211952996/.0620130872/.0311888288/.0156173541. At M2048 high fractions golden .9837434852, power .9810329043, random .9824077923. At M2048 ratios (lambda_*-4)/(S/2): equal .97040058, golden .96929111, power .96450439, random .96720129. Max absolute density error on y=-2..2 (81 samples) for equal M32/2048 .08138788/.01002029; M2048 golden .01043431, power .01219693, random .01129549. All-high controls M32/128/512 H=.5/.125/.03125 and centers 4.125/4.03125/4.0078125; total mass within 2e-12, low zero. Numerical errors are empirical quadrature diagnostics, not certified interval errors. No direct time-domain propagation or lab execution this run, no measured ringdown; scaling theorem above independent of quadrature. Numerical low-band fraction is consistent with PSI88 asymptote but no rate theorem for that fraction claimed. No separate no-high numerical rerun, prior PSI88 already has it. Random controls one seed/configuration, not a population estimate. Physical model and band populations selected by investigator; no autonomous spectrum generated.

Replay (actual executed code):
~~~python
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import quad
phi=(1+np.sqrt(5))/2
rng=np.random.default_rng(8901)
def partition(M,kind):
 j=np.arange(1,M+1.)
 w={'equal':lambda:np.ones(M),'golden':lambda:.5+np.mod(j/phi**2,1),'power':lambda:.1+(j/M)**2,'random':lambda:rng.uniform(.1,2,M)}[kind]()
 return 4*w/w.sum()
def g(z,b,c):
 return 1/(z/2-c+np.sqrt(complex(z*(z-4*b)))/2)
def model(c,b):
 H=np.sum(c[b==2]**2);S=np.sum(c[b==1]**2)
 def components(z):
  gg=1/(z/2-c+np.sqrt((z*(z-4*b)).astype(complex))/2)
  h=c*c*gg;d=z-4-h.sum();f=-h.imag/(np.pi*abs(d)**2)
  return f[b==1].sum(),f[b==2].sum()
 def realD(z):
  return (z-4-np.sum(c*c/(z/2-c+np.sqrt((z*(z-4*b)).astype(complex))/2))).real
 center=brentq(realD,4,5,xtol=1e-14)
 def integrand(v,i):
  z=center+H*np.tan(v)
  if z<=0 or z>=8:return 0.
  return components(z)[i]*H/(np.cos(v)**2)
 lo,mid,hi=np.arctan((np.array([0,4,8])-center)/H)
 pts=sorted(set([lo,mid,0.,hi]+[np.arctan(j) for j in [-100,-10,-1,1,10,100] if lo<np.arctan(j)<hi]))
 low=quad(lambda z:components(z)[0],0,4,epsabs=2e-9,epsrel=2e-8,limit=300)[0]
 high=sum(quad(lambda v:integrand(v,1),a,b,epsabs=2e-9,epsrel=2e-8,limit=300)[0] for a,b in zip(pts,pts[1:]))
 ys=np.linspace(-2,2,81);target=.25/(np.pi*(ys*ys+.25**2))
 error=np.max(np.abs(np.array([H*sum(components(center+H*y)) for y in ys])-target))
 return S,H,center,low,high,error
maxnorm=0;rows=[]
for kind in ['equal','golden','power','random']:
 for M in [32,128,512,2048]:
  c=partition(M,kind);b=np.ones(M);b[M//2]=2
  S,H,z,low,high,err=model(c,b);norm=abs(low+high-1);maxnorm=max(maxnorm,norm)
  assert norm<2e-5 and z>4
  if M==2048:assert abs((z-4)/(S/2)-1)<.08 and err<.08 and high>.95
  rows.append((kind,M,S,H,z,low,high,err,norm));print(kind,M,'shift ratio',(z-4)/(S/2),'low',low,'high',high,'density error',err,'norm',norm)
for M in [32,128,512]:
 c=partition(M,'equal');b=np.full(M,2.);S,H,z,low,high,err=model(c,b);norm=abs(low+high-1);maxnorm=max(maxnorm,norm);assert norm<2e-5 and low==0
 print('all-high',M,H,z,high,err,norm)
print('maxnorm',maxnorm)
~~~

## Resume
One rare high-band radiation channel eliminates the homogeneous band-edge bound and selects a longer decay time, without any arithmetic. This is a model-specific falsification of extrapolating PSI88 confinement to heterogeneous baths, not decisive falsification of the RH-as-physics hypothesis or new fundamental discovery. No notification. Next test: physically independent distributions of upper band edges and their joint rate/weight spectra; distinguish true logarithmic frequency statistics from a distribution of conventional lifetimes. In particular, test a smooth edge distribution vs golden/power/random samples at matched dispersion moments, with multiple open windows, and ask if any arithmetic regularity survives without encoding it. Manager independent audit requested. Previous archives, protected workflows and gates, board ownership, schedules unchanged.
