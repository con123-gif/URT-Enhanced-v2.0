# PCE109 — reciprocal mobile Gauss flux response; energy softness does not select relaxation spectrum
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped equilibrium and linear-response identities and local numerical checks. P1/G1 OPEN. Manager audit requested. Read AGENTS, state (91e1c96f), log (4fccb595), protocol (ca67d897), continuity (61459cfd), BOARD M113 tail, CONE_ENERGY (66f5f61a) and PCE108 at branch head. Prior PCE106/107/108 established frozen dispersion, relaxation ordering and soft thermal gaps respectively; M113 concerns a different conservative bath. This run tests a reciprocal *thermal flux* port, not the frozen inertial wave dispersion or manager's full nonlinear continuum. Native orchestrator summary at 11:43:49Z PASS for 03d89d2, not this experiment. Full historical reconciliation incomplete. No old gates, protected workflows or schedules changed.

## Physical dynamics and measurable distinction
Retain PCE108 ring: N links, p hard-core charges, gcd(p,N)=1, rho=p/N in [a,1-a]. e_j-e_(j-1)=b_j-rho. Fixed fractional residue class, ground g_j in (-1/2,1/2), energy U=U0 sum e_j²/2. Define normalized flux F=sum e_j/sqrt(N). Introduce independently calibrated mechanical generalized coordinate q (dimensionless twist/displacement), mass M (energy*time²), stiffness K (energy), coupling g (energy). Energy H=p_q²/(2M)+K q²/2+U-g q F. Shift the force by its q=0 equilibrium expectation to set the equilibrium origin; this adds a constant linear counterforce and does not affect response. Charge moves are permitted single-link integer changes respecting Gauss law; a bath at tau=kBT/U0 sets reversible heat-bath jump rate k_ij(q)=nu_ij/(1+exp((H_j-H_i)/(U0 tau))) with symmetric positive nu_ij. The deterministic mechanical mean force is g <F> minus Kq, for an imposed q or an ensemble mean-field readout. For a single stochastic ring the instantaneous force is gF and jumps exchange heat with the bath; not closed Hamiltonian dynamics. At fixed q the stationary Gibbs measure does not depend on nu. The full infinite-state equilibrium susceptibility below is static; dynamic proof is for finite connected state spaces or the restricted product process.

For finite connected state space at q=0, reversible generator L in equilibrium weighted inner product, -L has nonnegative rates lambda_l with orthonormal eigenfunctions v_l. Center F, write w_l=|<F,v_l>|²/tau. The q=0 stationarity derivative gives L'(h)^* pi=-L^*(pi(F-<F>)/tau), where h=gq/U0 and derivative is in h. Solve the linearized driven master equation, convention q(t)=Re(Q exp(-i omega t)):
chi(omega)=sum_(lambda_l>0) w_l lambda_l/(lambda_l-i omega).
Here delta<F>= (g/U0) chi Q. chi(0)=Var(F)/tau, Im chi>=0 for omega>0, and sum w_l lambda_l= (1/(2tau)) sum_(i,j) pi_i k_ij (F_i-F_j)^2. Mechanical inverse response is K-M omega²-(g²/U0)chi. Average power delivered into the charge bath is omega*g²*|Q|² Im chi/(2U0), nonnegative; instantaneous reciprocal force has opposite sign in the mechanical work equation. For prescribed q, master equation gives d/dt[sum P_i H_i+U0*tau sum P_i log P_i]=sum P_i partial_t H_i - (U0*tau/2) sum_(i,j)(P_i k_ij-P_j k_ji) log(P_i k_ij/(P_j k_ji)), with H_i the charge+interaction energy. Mechanical mean-force work cancels the first term in absence of external drive. This is a free-energy balance with bath, not isolated-energy conservation. No simulated nonlinear oscillator trajectories or noise spectra claimed.

## Exact full static result and soft-sector dynamics
From PCE108 translation/lift factorization, c=mean e has discrete Gaussian weights proportional exp(-N c²/(2tau)) on c0+l/N. Hence chi(0)=N Var(c)/tau ->1 in joint limit tau->0, N*tau->infinity, independent of coprime density. At fixed N with unique ground, chi(0)->0 instead. The limits do not commute. Thus a dilute thermal defect population can cause an order-one *normalized static flux* stiffness reduction g²/U0, although excess thermal energy per link tends to zero. Stable mean linear spring requires K>(g²/U0)chi(0); frozen charges give zero incremental susceptibility. Neither claim concerns mass modulation in PCE106.

For the restricted independently flippable soft links S={j:d_j=1/2-|g_j|<r}, r=a/3 (or min(rho,1-rho)/3), PCE108 proves links are nonadjacent and any subset of preferred lifts allowed. Restrict process to this physical subspace with reflecting forbidden transitions. Each bit flips with forward/back rates summing to nu_j, independent of d_j, so its covariance is p_j(1-p_j) exp(-nu_j |t|), p_j=1/(1+exp(d_j/tau)). Since each flip changes F by magnitude 1/sqrt N, exact response is
chi_S(omega)= (1/(N*tau)) sum_(j in S) p_j(1-p_j) nu_j/(nu_j-i omega).
Riemann sum (bounded variation error O(1/(N*tau))) gives chi_S(0)->2 integral_0^infinity e^u/(1+e^u)^2 du=1, along the same joint limit. For uniform attempt rate nu, chi_S(omega)->nu/(nu-i omega). Despite the minimum *energy* gap going to zero, the product process has a fixed positive relaxation gap nu (for nonempty S). This is an exact counterexample to an inference from the soft equilibrium spectrum to a logarithmic dynamical spectrum. Reversible rates may be changed without changing *any* equilibrium statistics. Random and power-law attempt rates lead to different dissipative response with identical static susceptibility. No theorem that the restricted process dynamically approximates the unrestricted infinite ring; full small-ring comparisons below measure that difference. No prime, golden-ratio or zeta inputs. Physical test: measure quasistatic twist stiffness and frequency-dependent loss after equilibrating a charged ring, independently calibrate U0,g and hop rates, compare frozen charge and mobile charge preparations at the same density/temperature. Distinguish static stiffness, local rate spectrum, and acoustic inertia correction. No fitted constants.

## Local executed certificate
OPENBLAS_NUM_THREADS=1 python /tmp/pce109.py, final exit 0 in local container. 24 finite reversible generator eigensystems: four coprime fillings, three temperatures, two cutoffs D=1.2,2.0 relative to ground. Enumerated hard-core words and integer lifts; reflected transitions outside cutoffs. Connected components asserted one in final replay (initial execution lacked explicit connectivity assertion, added and repeated). Detailed balance, equilibrium null vector, positive semidefinite generator, static and first-rate-moment sum rules, passive response and cutoff contrasts all asserted. 36 restricted-product response evaluations at four large fillings, three temperatures, flat, linear power-law and seeded shuffled-rate controls. Three frequencies .1,1,10 per response in units of uniform attempt frequency. Max cutoff difference across static susceptibility, three complex responses, first moment 0.00032251116237014266; max full finite static discrepancy against untruncated discrete Gaussian 1.970330142375687e-7. N=13,p=5,tau=.03: chi(0)=1.0069775705273, chi(1)=.503457507+.503488103i; at tau=.10 chi(1)=.436486690+.493176976i. For N=13,p=4 at tau=.10, chi(1)=.396944350+.486320297i despite identical untruncated static chi(0) to the p=5 case. N=1597,p=610,tau=.005 restricted chi(0)=.9999999999829108 for all three controls, chi(1): flat .5+.5i, power .446873515+.402629486i, shuffled .472380996+.429447821i. N=1597,p=667 same tau: flat .5+.5i, power .446295681+.402026231i, shuffled .415630759+.416260612i. Large-cell controls are restricted processes, not full annealed wave simulations. Numerical cutoff convergence is empirical, not rigorous error enclosure. Exact static factorization separately gives an untruncated result. Investigator chose the model, bath rule, flux sector, coupling form, rates, seed, sizes and temperatures without fitting. No laboratory validation, independent audit, fresh CI replay or novelty claim. This is conventional equilibrium/kinetic physics, not substantial new RH-specific physics or decisive broad falsification.

## Replay (final executed)
~~~python
import numpy as np
from scipy.special import expit
from scipy.linalg import eigh
from scipy.sparse.csgraph import connected_components
from scipy.sparse import csr_matrix
from itertools import combinations
from math import gcd

def ground(n,p):
 return ((-3*np.arange(n,dtype=np.int64)*p+1+3*n//2)%(3*n)-3*n//2)/(3*n)

def full(n,p,t,cut):
 g=ground(n,p); b0=np.rint(g-np.roll(g,1)+p/n).astype(int)
 states=[]; energy=[]
 for occ in combinations(range(n),p):
  b=np.zeros(n,dtype=int);b[list(occ)]=1
  m=np.cumsum(b-b0);m-=int(np.rint(np.mean(g+m)))
  for s in [-1,0,1]:
   a=m+s; D=np.dot(a,a)/2+g@a
   if D<=cut+1e-12:states.append(tuple(a));energy.append(D)
 idx={a:i for i,a in enumerate(states)};D=np.array(energy);a=np.array(states); N=len(a)
 pi=np.exp(-D/t);pi/=pi.sum(); F=(a+g).sum(axis=1)/np.sqrt(n); F-=pi@F
 K=np.zeros((N,N)); dirich=0.
 for i,m in enumerate(a):
  for j in range(n):
   for s in [-1,1]:
    aa=m.copy();aa[j]+=s;k=idx.get(tuple(aa))
    if k is None:continue
    rate=expit((D[i]-D[k])/t);K[i,i]+=rate;K[i,k]-=np.sqrt(rate*expit((D[k]-D[i])/t));dirich+=.5*pi[i]*rate*(F[i]-F[k])**2
 assert np.max(abs(K-K.T))<1e-14 and np.linalg.norm(K@np.sqrt(pi))<1e-11
 assert connected_components(csr_matrix(K<0),directed=False,return_labels=False)==1
 lam,V=eigh(K);assert lam[0]>-1e-10
 v=V.T@(np.sqrt(pi)*F);w=v*v/t
 assert abs(w.sum()-np.dot(pi,F*F)/t)<1e-11
 assert abs(w@lam-dirich/t)<1e-10
 freqs=np.array([.1,1.,10.]);chi=np.sum(w[:,None]*lam[:,None]/(lam[:,None]-1j*freqs),axis=0)
 assert np.min(chi.imag)>=-1e-12 and np.max(abs(chi))<=w.sum()+1e-12
 c=np.mean(g)+np.arange(-100,101)/n; q=np.exp(-n*c*c/(2*t));q/=q.sum(); exact=n*(q@(c*c)-(q@c)**2)/t
 return N,w.sum(),chi,w@lam,exact

def soft(n,p,t,kind):
 g=ground(n,p); d=.5-abs(g); r=min(p/n,1-p/n)/3; mask=d<r
 b=np.rint(g-np.roll(g,1)+p/n).astype(int)
 assert not np.any(mask&np.roll(mask,1))
 assert np.all(b[mask]==(g[mask]>0)) and np.all(np.roll(b,-1)[mask]==(g[mask]<0))
 prob=expit(-d[mask]/t); w=prob*(1-prob)/(n*t)
 rate=np.ones(n)
 if kind!='flat':
  rate=2*(np.arange(n)+.5)/n
  if kind=='random':rate=np.random.default_rng(109+n+p).permutation(rate)
 rate=rate[mask]; freq=np.array([.1,1.,10.]); chi=np.sum(w[:,None]*rate[:,None]/(rate[:,None]-1j*freq),axis=0)
 assert np.min(chi.imag)>=0 and np.max(abs(chi))<=w.sum()+1e-12
 if kind=='flat':assert np.max(abs(chi-w.sum()/(1-1j*freq)))<1e-12
 return w.sum(),chi,w@rate

if __name__=='__main__':
 np.set_printoptions(precision=9)
 maxcut=0;maxstatic=0
 for n,p in [(8,3),(11,4),(13,5),(13,4)]:
  for t in [.03,.06,.10]:
   a=full(n,p,t,1.2);b=full(n,p,t,2.0)
   err=max(abs(a[1]-b[1]),np.max(abs(a[2]-b[2])),abs(a[3]-b[3]));maxcut=max(maxcut,err);maxstatic=max(maxstatic,abs(b[1]-b[4]))
   print('full',n,p,t,'states',a[0],b[0],'chi0',b[1],'chi',b[2],'moment',b[3],'gaussian',b[4],'cuterr',err,'soft',soft(n,p,t,'flat')[:2]);assert err<.012 and abs(b[1]-b[4])<1e-4
 for n,p in [(1597,610),(1597,667),(1597,593),(987,377)]:
  for t in [.005,.01,.02]:
   ans=[soft(n,p,t,k) for k in ['flat','power','random']]
   assert max(abs(a[0]-ans[0][0]) for a in ans)<1e-14
   print('soft',n,p,t,ans)
   if t==.005:assert abs(ans[0][0]-1)<.002 and abs(ans[0][1][1]-ans[1][1][1])>.04
 print('max cutoff',maxcut,'max static',maxstatic)
~~~

RESUME HERE: manager audit requested. Soft gap does not enforce a rate hierarchy; the chosen bath supplies the rates. Retire this thermal flux port as direct autonomous arithmetic generator. Next investigate an explicitly conservative local charge-motion Hamiltonian, not another heat-bath rate sweep, and compare energy exchange, emergent mode density and actual inertia dependence without prescribed hopping-rate hierarchy. Preserve prior work and schedules. No notification warranted.
