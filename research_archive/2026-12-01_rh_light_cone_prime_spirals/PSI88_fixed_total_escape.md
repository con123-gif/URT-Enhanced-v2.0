# PSI88 — fixed total junction stiffness separates slow escape from true confinement
2026-12-05. Manager handoff: scoped THEOREM / CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING. RH-as-physics open. Read root AGENTS.md, openings of state/log/protocol/continuity, original SPIRAL_INTERACTIONS and board opening/latest M100 handoff. Previous PSI87 exact source commit a696ffb541cb3088f796b71be17bb08fe5cad084. Latest Cathedral CI PASS 7f2bb94 unrelated to this certificate. Recovered prior discussion summaries: C16 fixed stiffness high-frequency excitation, P-Z3 band-edge transition, P-Z95/96 symmetry-protected states; related but different preparation/observable. Full transcripts, complete board middle and specialist archive not retrieved. Follow M100 many-channel return/escape lane, not new Cathedral gate.

## Model
Pure root mass m attached to M distinct semi-infinite uniform spring chains (each mass m, internal spring k0); first spring to channel i has stiffness k0*c_i, c_i>0. Fix K=sum c_i, assume max c_i<=1. All masses equal; prepare q=0,v=e_root in units of chosen initial root speed. Dimensionless time sqrt(m/k0), energy m v0^2, spectral lambda=omega^2 in dimensionless units. Conserved quadratic kinetic + positive spring energy, no damping or fitted quantities. Band [0,4] as in PSI87; escape F defined by distant lead energy long-time Cesaro then distance limit, normalized to initial energy. Same spectral proof as PSI87: no root-visible band eigenstates because every square-summable band solution vanishes on lead tails and positive coupling forces root zero; compact local energy of atomless spectrum vanishes in time mean. Hence F=root band spectral mass. No finite-time flux claim.

Set S2=sum c_i^2. Root spectral mean K and variance S2 follow directly from the first column of L; fixing K and max c_i->0 forces root spectral measure to concentrate at K, not automatically to a bound state. Lead surface resolvent g_i(z)=[z-1-c_i-g_bulk(z)]^(-1), g_bulk(z)=(z-2-sqrt((z-2)^2-4))/2 with branch chosen to give g_bulk~1/z. Root resolvent R(z)=[z-K-sum c_i^2 g_i(z)]^(-1). Lead alone (first diagonal 1+c_i<=2, bulk 2) is positive and bounded by 4 via its quadratic form; no isolated eigenvalues outside [0,4]. L positive. Above band, parameterize lambda=2+x+1/x, 0<x<1; g_i=1/(1-c_i+1/x). Schur denominator strictly increasing in lambda since g_i'<0. Therefore exactly one root-visible bound state iff
K+sum c_i^2/(2-c_i)>4.
Equality is nonnormalizable threshold, no root atom. If no state, F=1. Otherwise solve lambda=K+sum c_i^2 g_i(lambda); lead i profile u_(i,j)/u_root= -c_i*g_i*(-x)^(j-1); normalization gives F=A/(1+A), A=sum (c_i*g_i)^2/(1-x^2).
For 0<lambda<4, spectral density is -Im R(lambda+i0)/pi, using g_i=1/(lambda/2-c_i+i sqrt(lambda(4-lambda))/2). Smooth interior density, no singular continuous root component (Stieltjes inversion away from endpoints, endpoints atomless); exact total band mass as above.

## Three independently measurable regimes at fixed K and max c_i->0
* K<4: edge sum tends to zero, so eventually F=1 despite root spectral concentration. Increasing channel count at fixed total stiffness does NOT generically decrease total eventual escape. It can simply increase the time needed.
* K>4: lambda->K, x->x0=(K-2-sqrt((K-2)^2-4))/2. F/S2 -> 1/[(1+1/x0)^2(1-x0^2)]. This is true trapping from finite bandwidth, not merely delay.
* K=4: delta=lambda-4 ->0, x->1, g_i->1/2 uniformly, delta~S2/2. Since delta=(1-x)^2/x, 1-x^2~2 sqrt(delta), so F~sqrt(S2)/(4 sqrt(2)). Equal couplings c_i=4/M give F~1/sqrt(2M); for K>4 equal couplings give F~constant/M. This is a conventional band-edge effect, not the RH critical line. Unequal couplings enter through S2 at leading order, not their order or golden phase. In physical units critical total junction stiffness is 4*k0 for equal masses. The bath bandwidth is an independent calibration.

For interior K, slow ringdown is an independent discriminator. For y=(lambda-K)/S2, scaled spectral density S2*rho(K+S2*y) tends pointwise to the normalized Cauchy density with center 1/2 and half-width b=sqrt(K*(4-K))/(2*K). Proof: g_i(K+S2*y+i0) -> 1/2-i*b uniformly in i for fixed y, and the sum is weighted by c_i^2/S2. For sufficiently large M the band density integrates to one; convergence in L1 follows from pointwise convergence and equal normalized integrals (Scheffe). Thus the complex positive-frequency return amplitude U(t)=int exp(-i sqrt(lambda)t)dmu(lambda) after removing carrier exp(-i sqrt(K)t), at t=tau/S2, converges to
exp[-|tau|*sqrt(4-K)/(4*K) - i*tau/(4*sqrt(K))].
This follows by tightness of y and uniform Taylor expansion on bounded y, then the characteristic function of the Cauchy law. The actual root velocity is Re U(t), and the demodulated complex return is measurable by phase-sensitive response. No assertion that exact finite-M ringdown is exponential or that squared root amplitude equals full local energy. Noncommuting limit: for fixed t, return after carrier removal tends to one, while F=1 for each sufficiently large M. Fixed total stiffness distributed across many channels can create arbitrarily long apparent confinement with no bound mode. Characteristic time proportional to 1/S2, or M at equal coupling. Not an RH/logarithmic clock, not prime frequencies.

Experiment: independently measure root mass, each junction spring, bath dispersion, initial kinetic energy; keep K fixed below, at, and above independently measured band edge. Measure demodulated root impulse response and actual far-lead energy with long enough windows (scale 1/S2 below band, lead lengths sufficient to suppress echoes). Compare equal, golden quasiperiodic, generic power-law and seeded randomized partitions of same K. No lab validation. Changing channel masses, local coupling capacitances, bandwidth or loss changes this model; constant K alone cannot enforce criticality.

## Executed certificate (local Python NumPy/SciPy, seed 8801)
48 exact-resolvent numerical configurations (K=2,4,6; 4 partitions; M=32,128,512,2048); 9 finite free-end equal-channel symmetric-sector eigensolves and propagations. All programmed assertions passed. Max quadrature-vs-bound-complement error 1.1014522627306178e-11; max finite lead band weight discrepancy 3.1086244689504383e-15; max normalized energy discrepancy 5.88418203051333e-15. K=2 all F=1. K=4 equal M32/M2048 F=.12403473458920847/.015623093000542716; at M2048 golden .016262196436454424, power .018970180835998607, random .017667024373319132. Ratios to predicted leading asymptote .99987795,.99996680,1.00025306,1.00006201 respectively. K=6 equal M32/M2048 F=.049608806013915346/.0008444914884485593; at M2048 golden .0009148027787446157, power .001243783473163553, random .0010775631812155236; ratios to predicted .99853801,.99850354,.99823086,.99832753. Randomized controls one seed/configuration, not population estimates. K=2 equal at tau=2: return amplitude modulus .6978985510,.7012474650,.7019432602 (M32,128,512), predicted limit .7021885013; complex discrepancies .01569743,.00375585,.00092238. Finite lead band measure is a proxy not direct infinite-time energy flux. No direct heterogeneous time evolution or independent audit. Numerical tolerances below are engineering checks, not validated interval bounds.

Replay:
~~~python
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import quad
from scipy.linalg import eigh_tridiagonal
phi=(1+np.sqrt(5))/2
rng=np.random.default_rng(8801)
def couplings(K,M,kind):
 j=np.arange(1,M+1,dtype=float)
 w={'equal':lambda:np.ones(M),'golden':lambda:.5+np.mod(j/phi**2,1),'power':lambda:(j/M)**2+.1,'random':lambda:rng.uniform(.1,2,M)}[kind]()
 return K*w/w.sum()
def bound(c):
 K=sum(c); edge=K+sum(c*c/(2-c))-4
 if edge<=0:return 1.,None
 def f(x):return 2+x+1/x-K-sum(c*c/(1-c+1/x))
 x=brentq(f,1e-10,1,xtol=1e-14)
 a=sum((c/(1-c+1/x))**2)/(1-x*x)
 return a/(1+a),2+x+1/x
def density(l,c):
 K=sum(c); z=l/2-c+1j*np.sqrt(l*(4-l))/2
 return -np.imag(1/(l-K-np.sum(c*c/z)))/np.pi
def integral(c,F):
 K=sum(c);s=c@c
 pts=sorted(set([0.,4.]+[float(x) for x in [K+s/2+j*s for j in [-100,-10,-1,0,1,10,100]] if 0<x<4]))
 return sum(quad(lambda l:density(l,c),a,b,epsabs=2e-10,epsrel=2e-9,limit=250)[0] for a,b in zip(pts,pts[1:]))
def finite(K,M,L,t):
 c=K/M;diag=np.r_[K,1+c,np.full(L-2,2.),1.];off=np.r_[-K/np.sqrt(M),np.full(L-1,-1.)]
 l,U=eigh_tridiagonal(diag,off);w=U[0]**2;assert min(l)>-1e-10
 assert abs(w@l-K)<1e-10 and abs(w@((l-K)**2)-K*K/M)<1e-10
 om=np.sqrt(np.maximum(l,0));q=U@(U[0]*t*np.sinc(om*t/np.pi));v=U@(U[0]*np.cos(om*t));en=v@v+np.dot(diag*q,q)+2*np.dot(off*q[:-1],q[1:]);amp=w@np.exp(-1j*(om-np.sqrt(K))*t)
 return w[l<=4+1e-10].sum(),abs(en-1),amp
max_norm=max_spec=max_e=0.; count=0
for K in [2.,4.,6.]:
 for kind in ['equal','golden','power','random']:
  for M in [32,128,512,2048]:
   c=couplings(K,M,kind);s=c@c;F,lam=bound(c);norm=integral(c,F);max_norm=max(max_norm,abs(norm-F));assert abs(norm-F)<2e-7
   if K==2:assert F==1
   if K==4:ratio=F/(np.sqrt(s)/(4*np.sqrt(2)))
   elif K>4:
    x=(K-2-np.sqrt((K-2)**2-4))/2;ratio=F/s*(1+1/x)**2*(1-x*x)
   else:ratio=1.
   if M==2048 and K>=4:assert abs(ratio-1)<.06
   if M in [32,2048]:print('continuum',K,kind,M,'F',F,'ratio',ratio,'normerr',abs(norm-F))
   count+=1
for K in [2.,4.,6.]:
 for M in [32,128,512]:
  F,_=bound(couplings(K,M,'equal'));t=2*M/K**2;L=max(512,int(2*t+100));b,e,amp=finite(K,M,L,t);max_spec=max(max_spec,abs(b-F));max_e=max(max_e,e);assert abs(b-F)<2e-7 and e<1e-8
  if K==2:
   target=np.exp(-2*(np.sqrt(4-K)/(4*K)+1j/(4*np.sqrt(K))))
   print('ringdown',M,'abs',abs(amp),'limit',abs(target),'complex err',abs(amp-target))
   if M==512:assert abs(amp-target)<.01
  count+=1
print('count',count,'max_norm',max_norm,'max_spec',max_spec,'max_energy',max_e)
~~~

## Resume
PSI87's channel-count suppression is not a universal fixed-total-coupling property. The current model gives a controlled crossover between long residence and permanent confinement. Conventional harmonic bath mechanism, no substantial fundamental physical discovery or RH-specific falsification. No notification. Next: extend below-band return to genuinely different physical lead dispersions (calibrated mass/spring or continuum impedances), with fixed K and S2; test whether the measured joint escape distribution is controlled by the aggregate bath spectrum rather than channel count or golden ordering. Do not equate lifetime statistics with prime log frequencies. Manager independent audit requested in this owned note. No old archive, protected workflow, queue, gate or schedule changes.