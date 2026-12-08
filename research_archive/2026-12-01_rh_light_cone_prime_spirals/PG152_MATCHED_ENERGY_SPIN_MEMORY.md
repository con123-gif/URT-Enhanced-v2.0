# P-G152 — Matched energy and action do not select an internal partition
2026-12-08. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped finite Hamiltonian. P1/G1 open. No fundamental discovery or broad falsification; no notification.

Preflight: AGENTS 8db0201d; leading state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd; BOARD M152 b8b2dcc3 and PRIME_GEOMETRY c633efb8 (relevant keyword excerpts). Exact previous P-G151 a6d26b7375db1d3a800970b10236bf82f33077b6 supplies model and instability band; P-G150 commuting anisotropy restriction is prior. This run tests nonlinear matched-invariant preparation memory, not another linear band. Full auxiliary archive, old CI and historical transcripts not exhaustively recovered. No native Cathedral gate or workflow edits. Dedicated separate project. No literature priority claim.

## Exact nonlinear population barrier

Use P-G151 Hamiltonian H = sum_jk z_j† K_jk z_k + g/2 sum n_j² + 1/2 sum (a s_jx² + b s_jy²), with n_j=z_j†z_j, s_j=z_j†sigma z_j, real connected weighted graph Laplacian K, g>=0, b>=a>0, lambda_z=0. i dz/dt = Kz + g n z + a s_x sigma_x z + b s_y sigma_y z. S=sum n conserved; H conserved. Units as PG151; n dimensionless, K,g,a,b in angular frequency units, H multiplied by action unit is energy. Subtraction of g z in simulations is a common rotating frame, no change to observables. Let E=H-g S²/(2N), kappa>0 spectral gap. E is sum of three nonnegative terms: kinetic, g/2 sum(n_j-S/N)², and anisotropy. Let zbar=mean z and w_j=z_j-zbar, Q=sum ||w_j||² <= E/kappa by Poincare. Global spin M=sum s_j = N zbar†sigma zbar + sum w_j†sigma w_j, since cross terms sum to zero. Pure two-spinor identity |z†sigma z|=||z||² implies |M|>=S-2Q. Also M_x²+M_y²<=N sum(s_jx²+s_jy²)<=2NE/a. If S-2E/kappa>0 and (S-2E/kappa)²>2NE/a, then for ALL physical times
|M_z| >= sqrt((S-2E/kappa)²-2NE/a) > 0.
Thus signs cannot exchange under ANY nonlinear evolution in this energy region. Global sigma_x rotation is an exact Hamiltonian symmetry preserving S,H and exchanging signs, giving matched-invariant populations in disjoint intervals. For S=N and e=E/N, normalized lower bound B=sqrt((1-2e/kappa)²-2e/a). Channel-minus action fraction p=(1-M_z/S)/2. Opposite preparations remain p<=(1-B)/2 and p>=(1+B)/2. This is an open (on the action shell) low-excess-energy trapping region, not merely the uniform invariant manifold, and the population itself is not conserved in general. Finite N global bound degrades with kappa (nearest ring gap O(N^-2)); no thermodynamic-limit assertion.

The sign test alone does NOT distinguish permutation-invariant cone defect D=2p(1-p). A separate exact matched-energy test does: a scalar spinor state z_j=(u_j,0) stays scalar for every time, irrespective of spatial energy, so D=0. A spatially uniform spinor with n=1, m_z=sqrt(1-2e/a), m_x=sqrt(2e/a), m_y=0 exists for 0<2e<a. Uniformity is invariant since K1=0, and spin rotates under biaxial torque, conserving a m_x²+b m_y²=2e and |m|=1. Hence D=(1-m_z²)/2 lies in [e/b,e/a] for ALL time. The scalar state can realize the same e by preparing unit-amplitude scalar phases with suitable positive graph kinetic energy (explicit continuous family tested below). Both states have identical S,H; D intervals are strictly disjoint. This excludes universal preparation-independent D determined solely by H,S for all states of this Hamiltonian. This second comparison uses special invariant subspaces, not a claim about generic equilibration. It does not exclude other models, spontaneous arithmetic structure or RH generally. D is an action partition, not an actual energy partition, and does not identify arithmetic prime exponents.

## Executed physical-model experiments
Container NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/pg152.py and /tmp/pg152_extra.py, exit 0 each. N=12, g=.7, a=.4,b=1,e=.015, S=12. Graphs nearest .7, distance^-1.5 up to third neighbor, randomized positive weights up to third neighbor. Values and seed investigator-selected, no fit to arithmetic. Four genuinely distinct random nonuniform preparations per graph, each matched H by one-dimensional preparation root and paired with global spin flip. 24 initial states integrated with DOP853 and RK45 (48 trajectories, 401 time samples to t=40). All assertions passed. Gap and analytic normalized barrier: nearest .1875644347/.7941614098; power .7044819337/.9174118319; random .8355159508/.9243794260. Positive-Mz late sampled p means ranged .0030267244–.0046509935; flip partners .9953490065–.9969732756. Largest invariant residual 5.6298690154e-9; max solver population difference 7.8474027623e-11. Distinct random preparations, matched exact target to numerical root tolerance. This is evidence of nonlinear memory within the proved finite-system barrier, not an empirical equilibrium law.
Additional six trajectories, fresh RNG seed (random graph differs because random draws differ), scalar spatial phase vs uniform tilt, same H and S. Scalar D exactly zero in all samples; uniform D min .0150000394817 max .0375, late sampled mean .0263089124523 across all graphs. Largest invariant residual 2.1583446141e-10. Analytic infinite-time D intervals [0,0] and [.015,.0375]. No prime, zeta, RH amplitudes or golden ratio input. No lab, independent replay or interval-certified numerical roots; both ODE methods use same RHS/library. All-time statements analytic rather than inference from finite samples.

Replay 1 (executed):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
rng=np.random.default_rng(152); N=12; S=float(N); g=.7; lam=np.array([.4,1.,0.]); e=.015; E=e*N
B=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]],complex)
def moments(z):return np.sum(abs(z)**2,axis=1),np.einsum('ni,aij,nj->na',z.conj(),B,z).real
rows=[]; maxerr=0.; maxdiff=0.; count=0
for typ in ('nearest','power','random'):
 W=np.zeros((N,N))
 for j in range(N):
  for d in range(1,2 if typ=='nearest' else 4):
   k=(j+d)%N; w=.7 if typ=='nearest' else .7/d**1.5 if typ=='power' else rng.uniform(.35,1.05)/d
   W[j,k]=W[k,j]=w
 K=np.diag(W.sum(1))-W; gap=np.linalg.eigvalsh(K)[1]
 bound=np.sqrt((1-2*e/gap)**2-2*e/min(lam[:2]));assert 1-2*e/gap>0 and bound>0
 def energy(z):
  n,s=moments(z);return np.vdot(z,K@z).real+g/2*(n@n)+.5*np.sum(s*s*lam)
 def rhs(t,z):
  Z=z.reshape(N,2);n,s=moments(Z);return (-1j*(K@Z+g*(n[:,None]-1)*Z+np.einsum('na,aij,nj->ni',s*lam,B,Z))).ravel()
 Htarget=g*N/2+E; extrema=[1.,0.]; means=[]
 for j in range(4):
  base=np.tile([np.sqrt(1-.04**2),.04*np.exp(1j*rng.uniform(0,2*np.pi))],(N,1));noise=rng.normal(size=(N,2))+1j*rng.normal(size=(N,2));noise-=noise.mean(0);noise*=np.sqrt(N)/np.linalg.norm(noise)
  def state(a):
   z=base+a*noise;return np.sqrt(N)*z/np.linalg.norm(z)
  a=brentq(lambda a:energy(state(a))-Htarget,0,.5,xtol=1e-14);Z=state(a)
  for sign in (1,-1):
   Z0=Z if sign==1 else Z[:,::-1].copy(); assert abs(energy(Z0)-Htarget)<1e-11
   out=[]
   for method,tol in [('DOP853',2e-11),('RK45',2e-10)]:
    ts=np.linspace(0,40,401);sol=solve_ivp(rhs,[0,40],Z0.ravel(),t_eval=ts,method=method,rtol=tol,atol=tol*.03);assert sol.success
    pop=[]
    for z in sol.y.T:
     z=z.reshape(N,2);p=np.sum(abs(z[:,1])**2)/S; m=1-2*p;assert sign*m>=bound-1e-8
     maxerr=max(maxerr,abs(energy(z)-Htarget),abs(np.vdot(z,z).real-S));pop.append(p)
    pop=np.array(pop);out.append(pop);count+=1
   maxdiff=max(maxdiff,np.max(abs(out[0]-out[1])));p=out[0];extrema[0]=min(extrema[0],p.min());extrema[1]=max(extrema[1],p.max());means.append((sign,float(np.mean(p[200:]))))
 rows.append((typ,gap,bound,means,extrema));print(rows[-1],flush=True)
assert maxerr<1e-7 and maxdiff<1e-6
print('trajectories',count,'max invariant residual',maxerr,'max solver pop diff',maxdiff)
~~~
Replay 2 (executed independently as separate script):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
rng=np.random.default_rng(152);N=12;g=.7;lam=np.array([.4,1.,0.]);e=.015;Htarget=N*(g/2+e)
B=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]],complex)
maxerr=0.;count=0
for typ in ('nearest','power','random'):
 W=np.zeros((N,N))
 for j in range(N):
  for d in range(1,2 if typ=='nearest' else 4):
   k=(j+d)%N;w=.7 if typ=='nearest' else .7/d**1.5 if typ=='power' else rng.uniform(.35,1.05)/d;W[j,k]=W[k,j]=w
 K=np.diag(W.sum(1))-W
 def moments(z):return np.sum(abs(z)**2,axis=1),np.einsum('ni,aij,nj->na',z.conj(),B,z).real
 def energy(z):
  n,s=moments(z);return np.vdot(z,K@z).real+g/2*(n@n)+.5*np.sum(s*s*lam)
 def rhs(t,z):
  Z=z.reshape(N,2);n,s=moments(Z);return (-1j*(K@Z+g*(n[:,None]-1)*Z+np.einsum('na,aij,nj->ni',s*lam,B,Z))).ravel()
 def scalar(a):return np.c_[np.exp(1j*a*np.cos(2*np.pi*np.arange(N)/N)),np.zeros(N)]
 a=brentq(lambda a:energy(scalar(a))-Htarget,0,2,xtol=1e-14)
 m=np.sqrt(1-2*e/lam[0]);tilt=np.tile([np.sqrt((1+m)/2),np.sqrt((1-m)/2)],(N,1)).astype(complex)
 for label,Z in [('scalar',scalar(a)),('tilt',tilt)]:
  assert abs(energy(Z)-Htarget)<1e-11
  sol=solve_ivp(rhs,[0,40],Z.ravel(),t_eval=np.linspace(0,40,401),method='DOP853',rtol=2e-11,atol=6e-13);assert sol.success
  DD=[]
  for z in sol.y.T:
   z=z.reshape(N,2);p=np.sum(abs(z[:,1])**2)/N;D=2*p*(1-p);DD.append(D);maxerr=max(maxerr,abs(energy(z)-Htarget),abs(np.vdot(z,z).real-N))
   if label=='scalar':assert abs(D)<1e-14
   else:assert e/lam[1]-1e-8<=D<=e/lam[0]+1e-8
  count+=1;print(typ,label,a,min(DD),max(DD),np.mean(DD[200:]))
assert maxerr<1e-7
print('trajectories',count,'max invariant residual',maxerr)
~~~

Manager handoff / RESUME HERE: calibrate hopping gap and anisotropy in conservative two-polarization array; matched total action and energy, compare spatial scalar excitation with uniform polarization excitation and opposite easy-axis random perturbations. The global polarization barrier predicts absence of switching below explicit graph-dependent energy condition; same H,S alone do not fix normalized internal cone-like defect. The selected material and finite gap are not universal. No spontaneous prime spectrum, and this is not a general falsification of RH-as-physics. Recommend end incremental spin-model refinements unless a new arithmetic discriminator exists; next investigate dynamically generated independent channels through an autonomous instability with mode multiplicity growing under scale, or return to manager-assigned mixed-mode open traction if it remains unfilled. Preserve prior evidence and schedules. Independent audit pending.
