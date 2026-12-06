# SC115 — pair resonance with finite interaction range: exact all-time scattering obstruction
2026-12-06. Spiral Computation lane; manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped theorem, P1/G1 OPEN. Preflight AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD 73f331ab (M113 handoff), SC114 d4a0a635456a5d82109ecea0260fc2107700a3f6. M44 compact classical modes and earlier SC110 classical nonlinear phase-closure are related but distinct: here exact interacting quantum two-body dispersion and rank restriction on scattering. The manager asks broadband nonlinear branch mixing; this is the microscopic two-body scattering precursor, not a many-body nonlinear field simulation. Full historical transcripts, other specialist archives and CI not recovered. No prior research or protected files changed.

## Model and exact result
Two distinguishable particles on an even N-site periodic tight-binding lattice, equal nearest-neighbor hopping J>0, optional next-nearest J2, translation-invariant real interaction V(x1-x2) supported on r relative separations. Units hbar=1, lattice spacing=1; J,J2,V have inverse-time units, K,p dimensionless crystal momentum. Hopping is Hermitian, translation symmetry conserves total crystal momentum modulo 2pi, autonomous evolution conserves energy and norm. In sector K use pair momenta (p,K-p). The relative-coordinate Fourier transform F has entries exp(i x p)/sqrt(N). Hamiltonian H_K=diag(D)+F* diag(V) F, where D(p)=-2J(cos p+cos(K-p))-2J2(cos 2p+cos(2(K-p)). At K=pi and J2=0 the two dispersions cancel identically. The entire free pair band is degenerate, but interaction does not automatically mix it: H_K is rank at most r, acting only on relative separations in its support. A pair plane wave has relative-coordinate probability 1/N at each separation. Its exact survival amplitude is (N-r+sum_{x in support} exp(-it V(x)))/N. For r<=N/2, reverse triangle inequality implies probability of leaving the initial pair momentum <=4(r/N)(1-r/N) for all real t, with equality at t=pi/|U| when V=U on support. Thus at fixed microscopic interaction range, scattering probability vanishes uniformly in time in the thermodynamic limit despite exact energy degeneracy. This is not the independent collision rate at fixed many-body density, where pairs proliferate. For any initial normalized packet and a constant U on support, let q=sum_{x in support}|(F psi)(x)|². Then loss is exactly 4q(1-q)sin²(Ut/2), irrespective of any phase geometry except its support overlap q. In particular coherent packets entirely on or off support change only by global phase (or not at all). Uniform independent momentum phases with weights |psi_p|² fixed give E q=r/N by cancellation of cross terms, so expected loss <=4r/N; no golden preference follows. Golden quadratic phases and non-golden chirps have no special status in the equation.

Near K=pi or with J2 not zero, the perturbation diagonal D has operator norm <=4|J cos(K/2)|+4|J2 cos K|. By Duhamel and unitarity, ||exp(-it H_K)-exp(-it V_operator)|| <= |t| ||D||. For plane input the escape amplitude (norm of orthogonal projection) is therefore bounded by 2 sqrt[(r/N)(1-r/N)] + |t| ||D||, capped at 1. This bound is useful only on sufficiently short times and does not extend the all-time flat-sector claim to fixed nonzero curvature. Fixed finite time and fixed detuning step in units of momentum spacing are different limits.

Physical discriminator: prepare counterpropagating lattice momenta whose sum is pi (e.g. distinguishable atomic species in an optical lattice or equivalent two-photon simulator), calibrate J,J2 and interaction range independently, measure probability of leaving the initial joint momentum mode rather than counting degeneracy or local detector phase. At fixed r, predict maximal loss ~4r/N for flat pair dispersion; deliberately change J2 or K to lift flatness. Compare independently measured relative contact probability for broadband preparations. No arithmetic amplitudes/frequencies input; no RH inference. This is an elementary exact rank/contact obstruction to the sufficiency of resonance alone, not a novelty claim or fundamental discovery.

## Executed certificate
Local container Python NumPy/SciPy; 36 Hermitian eigensolves, 432 exact modal trajectories (12 initial states per Hamiltonian, 801 samples t=0..40). Three sizes N=32,64,128, r=1,3,5, U=J=1. Controls K=pi,J2=0 or .125; K=0,J2=0; K=pi-2pi/N,J2=0. Initial states plane, quadratic phase golden/non-golden chirps, eight independent pseudorandom phase packets per size, inverse-index amplitude packet. First two chirps and random have identical momentum weights, not matched total energy (contact overlap differs). Model parameters, seed and window investigator-selected, no fit. For nonflat packets report interaction-picture final fidelity loss (compare evolved state to independently free-evolved input); raw survival is used only for plane inputs and flat exact check. All programmed assertions succeeded: max flat analytic discrepancy 2.5146551507759796e-14, max absolute final energy discrepancy 3.420876377850409e-14, max final norm discrepancy 3.3084646133829665e-14. Exact eigensolve not independent integrator; no time discretization error in propagation, sampled maxima may underestimate all-time maxima. No sampling confidence claim, no laboratory or CI validation.

Selected receipts (N,r,K/pi,J2, sampled peak plane loss, final interaction-picture loss for plane/golden/nongolden/power/random mean/random sample SD):
32 1 1 0 .121092038 .10092789 .024567 .032758 .0238113 .0940322 .093227
64 1 1 0 .061522568 .05127788 .0936845 .0439692 .0098698 .0418096 .0277288
128 1 1 0 .031005421 .025842424 .0263782 .004223 .0048682 .0278223 .0155102
128 1 1 .125 .064579826 .063581991 .0787037 .1851103 .0356926 .1796919 .0501361
128 1 0 0 .108405722 .108405722 .1517099 .1869314 .1125168 .1623941 .0320402
128 1 .984375 0 .071707792 .071707792 .0604804 .0641323 .0312239 .0291849 .0148957
128 5 1 0 .150144362 .125142445 .1307171 .136188 .0462292 .1204807 .0555278
128 5 1 .125 .209749754 .208139739 .3843391 .4791206 .1330919 .4738171 .0868297
The exact flat prediction was checked for every time and all preparations, not merely selected receipts. Random sample SD is across eight preparations, not an uncertainty interval. Nonflat contrast descriptive, not an all-time bound.

Replay (exact executed code, OPENBLAS_NUM_THREADS=1 python):
```python
import numpy as np
from scipy.linalg import eigh
rng=np.random.default_rng(115)
phi=(1+np.sqrt(5))/2
maxerr=maxenergy=maxnorm=0.; rows=[]
for N in (32,64,128):
 p=2*np.pi*np.arange(N)/N
 j=np.arange(N); F=np.exp(1j*np.outer(j,p))/np.sqrt(N)
 states={'plane':np.eye(N,dtype=complex)[:,0], 'golden':np.exp(2j*np.pi*j*j/phi)/np.sqrt(N),'nongolden':np.exp(2j*np.pi*j*j/np.sqrt(2))/np.sqrt(N),'power':np.exp(2j*np.pi*j*j/np.sqrt(2))/(1+j)}
 states.update({f'random{k}':np.exp(2j*np.pi*rng.random(N))/np.sqrt(N) for k in range(8)})
 states={k:v/np.linalg.norm(v) for k,v in states.items()}; S=np.column_stack(list(states.values()))
 t=np.linspace(0,40,801)
 for r in (1,3,5):
  mask=(np.minimum(j,N-j)<=r//2).astype(float); V=F.conj().T@(mask[:,None]*F)
  q=np.sum(abs((F@S)[mask>0])**2,axis=0)
  for K,J2 in ((np.pi,0),(np.pi,0.125),(0,0),(np.pi-2*np.pi/N,0)):
   D=-2*(np.cos(p)+np.cos(K-p))-2*J2*(np.cos(2*p)+np.cos(2*(K-p)))
   H=np.diag(D)+V; e,W=eigh(H); A=W.conj().T@S
   exp=np.exp(-1j*np.outer(t,e)); surv=exp@abs(A)**2; loss=1-abs(surv)**2
   free=np.exp(1j*t[:,None]*D[None,:]); final=W@(np.exp(-1j*t[-1]*e)[:,None]*A)
   errE=np.max(abs(np.sum(final.conj()*(H@final),axis=0)-np.sum(S.conj()*(H@S),axis=0))); errN=np.max(abs(np.sum(abs(final)**2,axis=0)-1));maxenergy=max(maxenergy,errE);maxnorm=max(maxnorm,errN)
   if K==np.pi and J2==0:
    pred=4*np.sin(t[:,None]/2)**2*q*(1-q);err=np.max(abs(loss-pred));maxerr=max(maxerr,err);assert err<1e-11
   intloss=1-abs(np.sum(S.conj()*free[-1,:,None]*final,axis=0))**2
   rows.append((N,r,round(K/np.pi,6),J2,round(loss[:,0].max(),9),round(intloss[0],9),*[round(x,7) for x in intloss[1:4]],round(np.mean(intloss[4:]),7),round(np.std(intloss[4:],ddof=1),7)))
assert maxenergy<1e-11 and maxnorm<1e-11
print('max errors',maxerr,maxenergy,maxnorm)
print('N r K/pi J2 max plane loss final plane loss final golden nongolden power random mean sd')
for row in rows:print(*row)
```

RESUME HERE: Independently audit rank bound and distinguish isolated pair scattering from collective finite-density interactions; next attempt actual many-body broadband transfer at matched energy/density with conserved total momentum, checking if resonant pair channels collectively evade suppression. Do not re-run flat-band sweeps or claim isolated pair result is a many-body no-go. No substantial arithmetic-specific discovery; no notification requested. Schedules unchanged.
