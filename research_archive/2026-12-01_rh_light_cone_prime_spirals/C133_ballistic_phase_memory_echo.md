# C133 — Two-pulse ballistic phase-memory discriminator
2026-12-07, Exact Certification lane. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped derivation and executed local comparison. P1/G1 OPEN. Preflight AGENTS, BOARD M129 (blob 05e57ffc), CERTIFICATION, OBLIGATIONS, directory listing and C131/C132 inspected. M129's listed outstanding M127 and M128 assignments are already fulfilled by C131/C132. No newer assignment present in inspected board. Independently chose a follow-up to C131 (smooth kinetic susceptibility) without repeating M129 hard rods or other active lanes. Board search for ballistic/plasma echo and two-kick terms did not reveal this specific calculation; older auxiliary echo files and transcripts not exhaustively recovered. Classical phase mixing and echoes are established physics, no novelty claim.

## Hypothesis, exact response, physical scope

A small observed density mode need not imply destruction of microscopic coherence; a physically calibrated second impulse can distinguish reversible mixing from genuine memory loss. Use a neutral, collisionless, noninteracting particle gas on a ring, with uniform initial position and independent even velocity distribution of variance one. No prime, zeta or golden input. Choose a length scale ell and velocity scale V, dimensionless x=X/ell, v=physical velocity/V, t=physical time V/ell. Ring circumference 2pi ell. Hamiltonian between kicks is mv_phys^2/2, so energy is conserved there. Kicks are external calibrated impulses of magnitude m V A and m V B, not autonomous recurrence or self-consistent plasma dynamics. First kick at t=0 adds A sin(k1 x), second at d adds B sin(k2 x1); k1=3,k2=5. Thus v1=v+A sin(k1 x), x1=x+d v1, v2=v1+B sin(k2 x1), x_t=x1+(t-d)v2. Both kick and drift maps preserve phase-space area exactly.

For observed mode k=k2-k1=2, let phi(q)=E exp(-iqv) (characteristic function). The exact Fourier density coefficient E exp(-ik x_t), from the Jacobi-Anger expansion and uniform x integral, is
R_k(t)=sum over integers l with k-l k2 divisible by k1 of J_l(-k(t-d)B) J_((k-l k2)/k1)(-A(k t-l k2 d)) phi(k t-l k2 d).
Here J is the Bessel function of the first kind. The l=1 contribution is J_1(-k(t-d)B) J_-1(-Aq) phi(q), q=k t-k2 d. Its bipolar feature is centered at t_e=k2 d/k (not a nonzero peak precisely at t_e); it vanishes at q=0 and has opposite signs near the center when J_1 retains sign. Other allowed l are separated by 3; for the tested smooth distributions and delays they are negligible in the echo window. Their contribution need not be exactly zero at t_e. The single first-kick density mode has amplitude |J_1(-A k1 d) phi(k1 d)| just before the second kick. Each single-kick control gives exactly zero k=2 coefficient, by translation invariance under 2pi/k1 or 2pi/k2. Reversing B reverses the dominant l=1 contribution, not necessarily all terms. Exact energy increments per particle in units mV²: A²/4 and B²/4. For the second kick, shift x by 2pi/k1; v1 unchanged, x1 shifted by that amount, so the average of v1 sin(k2 x1) and cos(2 k2 x1) vanishes because neither k2 nor 2k2 is a multiple of k1. Thus momentum remains zero and total supplied work is independent of the velocity law. No claim of energy conservation through externally driven kicks. This derives a tunable linear delay relation, not a logarithmic spectral law or an arithmetic selector. It is an independent controlled diagnostic rather than an autonomous RH generator.

Physical prediction: in a dilute ring gas or ballistic atom ensemble, apply two spatially calibrated sinusoidal velocity impulses; scan time about t_e and compare the k=2 density Fourier coefficient to single-kick controls and reversed second kick. At fixed kick work, different microscopic distributions can change the recovered density. No use of zeta in preparation, prediction or fitting. Collisions, finite pulse duration, interactions, detector noise and imperfect initial uniformity are untested. The expected bipolar echo time depends on external delay, not an intrinsic physical clock.

## Executed certificate
Python NumPy/SciPy local container, 45 direct phase-space grid calculations (3 distributions x 3 delays x two resolutions, plus three single/reversed-pulse controls at fine resolution), compared to independent truncated analytic Bessel sum. Seed 133, A=.04 B=.025, delays 6,12,24; sample q=-3,-2,-1,0,1,2,3. Gaussian, variance-one inverse-quartic density 2/[pi(1+v²)^2] and a random symmetric three-component paired Gaussian mixture. Random means .83136345,.48415399,.37063681; weights .34484716,.19165460,.46349824; common width .808119618708488. All final assertions passed. Maximum two-resolution discrepancy 1.18591169e-7, fine-grid versus analytic 1.59474186e-8, kick energy-ledger error 4.00016392e-16, momentum error 4.79940162e-17, computed difference between truncated sum and leading term 4.08131918e-40 (floating point, not a certified truncation bound). Gaussian and random first mode at d=24 underflowed in floating point; not exact zero. Power law retained a predicted first mode amplitude 1.5021281e-30. Fine-grid echo q=-1,+1:
Gaussian d6 .00251948684,-.00279996707; d12 .00481421698,-.00503036681; d24 .00704605579,-.00705631854.
Power d6 .00305629725,-.00339653756; d12 .00583995039,-.00610215384; d24 .00854731235,-.00855976173.
Random d6 .00249938881,-.00277763165; d12 .00477581382,-.00499023942; d24 .00698984918,-.00700003007.
Maximum measured center magnitude 3.274e-12. Power-law fine-grid mass before normalization .99999838146639; truncated variance differs from continuum, so the grid checks work increments, not exact continuum initial kinetic energy. Analytic initial distributions have exactly matched variance. Grid momentum/work errors are sampled floating-point residuals, not rigorous bounds. Direct map evaluation shares the underlying dynamics but uses no Bessel expansions. One seeded random mixture, selected modes/kick sizes/delays, finite velocity cutoff and discrete samples; no independent CI or lab validation. Not a nonlinear self-consistent plasma echo or evidence of a new fundamental law. No decisive broad falsification. Manager handoff: preserve distinction between reversible phase mixing, true dissipative coherence loss and detector absence; if pursuing autonomous echo dynamics, derive actual reciprocal interaction rather than treating these driven delays as endogenous modes.

## Executed replay
```python
import numpy as np
from scipy.special import jv
rng=np.random.default_rng(133)
u=rng.uniform(.1,.85,3); w=rng.dirichlet(np.ones(3)); sig=np.sqrt(1-w@u**2)
profiles={'Gaussian':(np.array([0.]),np.array([1.]),1.),'power':None,'random':(u,w,sig)}
def phi(p,q):
 if p is None:return (1+abs(q))*np.exp(-abs(q))
 a,w,s=p;return np.exp(-s*s*q*q/2)*np.sum(w*np.cos(a*q))
def density(p,v):
 if p is None:return 2/(np.pi*(1+v*v)**2)
 a,w,s=p;return np.sum(w[:,None]*(np.exp(-(v[None,:]-a[:,None])**2/(2*s*s))+np.exp(-(v[None,:]+a[:,None])**2/(2*s*s)))/(2*s*np.sqrt(2*np.pi)),axis=0)
k1,k2,k=3,5,2; A,B=.04,.025; offsets=np.arange(-3.,4.)
def formula(p,t,d,A,B):
 return sum(jv(l,-k*(t-d)*B)*jv((k-l*k2)//k1,-A*(k*t-l*k2*d))*phi(p,k*t-l*k2*d) for l in range(-40,41) if (k-l*k2)%k1==0)
def direct(p,d,A,B,N,V,dv,qs):
 x=np.arange(N)[:,None]*2*np.pi/N;v=np.linspace(-V,V,round(2*V/dv)+1);wt=density(p,v)*(v[1]-v[0]);wt[[0,-1]]*=.5;mass=wt.sum();wt/=mass
 def avg(z):return np.mean(z@wt)
 v1=v[None,:]+A*np.sin(k1*x);x1=x+d*v1;v2=v1+B*np.sin(k2*x1)
 E0=avg(np.broadcast_to(v[None,:]**2/2,v1.shape));E1=avg(v1*v1/2);E2=avg(v2*v2/2)
 e=max(abs(E1-E0-A*A/4),abs(E2-E1-B*B/4));p_err=abs(avg(v2))
 ans=[]
 for q in qs:
  t=(q+k2*d)/k; xx=x1+(t-d)*v2;ans.append(avg(np.exp(-1j*k*xx)))
 return np.array(ans),e,p_err,mass
mx=np.zeros(5);count=0
print('random',u,w,sig)
for name,p in profiles.items():
 if p is not None:assert abs(p[1]@p[0]**2+p[2]**2-1)<1e-14
 for d in (6.,12.,24.):
  ts=(offsets+k2*d)/k; ex=np.array([formula(p,t,d,A,B) for t in ts]); leading=np.array([jv(1,-k*(t-d)*B)*jv(-1,-A*q)*phi(p,q) for t,q in zip(ts,offsets)])
  c,e0,m0,z0=direct(p,d,A,B,96,32,.04,offsets);f,e1,m1,z1=direct(p,d,A,B,192,64,.02,offsets); count+=2
  ref=max(abs(c-f));err=max(abs(f-ex));energy=max(e0,e1);mom=max(m0,m1);lead=max(abs(ex-leading));mx=np.maximum(mx,[ref,err,energy,mom,lead]);assert err<2e-6 and ref<1e-5 and energy<1e-10 and mom<1e-10 and lead<1e-10
  assert abs(f[3])<2e-6 and f[2].real*f[4].real<0
  for a,b in ((0.,B),(A,0.),(A,-B)):
   g,ee,mm,_=direct(p,d,a,b,192,64,.02,[1.]);count+=1;expected=formula(p,(1+k2*d)/k,d,a,b);assert abs(g[0]-expected)<2e-6 and ee<1e-10 and mm<1e-10
   if a==0 or b==0:assert abs(g[0])<2e-6
   else:assert abs(g[0]+f[4])<3e-6
  print(name,d,'first mode before second',abs(jv(1,-A*k1*d)*phi(p,k1*d)),'echo q +/-1',f[2].real,f[4].real,'center',abs(f[3]),'err',err,'ref',ref,'energy',energy,'mom',mom,'mass',z1,'leadingerr',lead)
print('runs',count,'maxima',mx)
```
Replay: OPENBLAS_NUM_THREADS=1 python c133.py, with code extracted above. The executed script had two extra explanatory comments only. No edits to prior results, board, native gates, schedules or protected workflows. Next: await distinct manager assignment; no substantial discovery notification warranted.
