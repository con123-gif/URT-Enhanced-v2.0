# P-Z120 — 2026-12-07 — spectral-gap protection of phase coherence despite reciprocal intensity exchange

Status: scoped analytic result, locally executed diagnostics; physical identification pending. P1/G1 OPEN. Manager audit requested. Preflight: AGENTS.md, RESEARCH_STATE 91e1c96f, RESEARCH_LOG 4fccb595, protocol ca67d897, continuity 61459cf, BOARD through M126, ZERO_EXCLUSION 9dcabf1b, prior P-Z119 exact commit 4de62e699862403c35fcf87f79ec0d92166d153e. Recovered conversation search: Dec 4 conservative phase-slip barrier at zero rotor momentum and Dec 2 PSI8 ring winding cancellation already studied; this is distinct because complex amplitudes and particle transfer are dynamical, with a graph spectral-gap bound and no fixed rotor radii. Prior P-Z119 logarithmic separatrix clock is established and does not generate prime frequencies. M126 trimer has continuous bond frequencies; no duplicate spin sweep. Historical transcripts and every separate peer note not exhaustively recovered; no literature novelty claim. Standard Hamiltonian DNLS and coherence literature: Pando and Doedel, Phys Rev E 69 036603 (2004), https://doi.org/10.1103/PhysRevE.69.036603 (related model, not attribution of this exact bound). Dedicated lane, no modifications to old queues or protected files.

## Exact physical model and result

Connected undirected weighted graph with N>=2, positive reciprocal hopping J_ij on edges, dimensionless Laplacian L, lambda=lambda_2(L)>0. Complex canonical wave amplitudes z_j, norm 1, onsite restoring coefficients g_j>=0. Dimensionless Hamiltonian

 H=z*Lz + sum_j (g_j/2)(|z_j|^2-1/N)^2.

Time tau=E0 t/hbar for normalized mean-field modes with energy scale E0; physical energy per particle E0 H (or total N_particles E0 H with the corresponding mean-field Poisson normalization). The equation i z'_j=(Lz)_j+g_j(|z_j|^2-1/N)z_j follows from this Hamiltonian. Energy and norm conserved by autonomous flow and global U(1) symmetry. Actual reciprocal norm flux n'_j= -2 sum_k J_jk Im(conj(z_j) z_k), antisymmetric under exchanging j,k. The onsite subtraction is an independently specified local frequency compensation, not arithmetic input. No prescribed time-dependent drive. Global gauge convention can shift all frequencies together; relative phase is invariant under a common rotation.

Theorem: for any initial H=h<lambda/N, all amplitudes stay nonzero and every principal relative phase obeys
 |arg(z_i conj(z_j))| <= arccos(1-N h/lambda) < pi/2
 for all time, regardless of nonlinear redistribution of intensity. In particular, any continuously lifted phases have bounded relative difference (up to a fixed integer offset). Measured mean phase-rate difference over an interval of duration S is bounded by 2 arccos(1-N h/lambda)/S. No assumption of individual long-time frequency limits; if such limits exist, they are equal. This is an actual all-time bound, not a finite simulation claim.

Proof: write U=|sum z_j|^2. Spectral decomposition yields h>=z*Lz>=lambda(1-U/N), so U>=N(1-h/lambda)>N-1. If some z_i=0, Cauchy-Schwarz gives U<=N-1, contradiction. For nonzero pair z_i,z_j with angle theta, and q=|z_i|^2+|z_j|^2, |z_i+z_j|^2=q+2|z_i z_j|cos(theta)<=q(1+max(0,cos(theta))). By triangle and Cauchy-Schwarz,
 U <= (sqrt(q(1+max(0,cos(theta))))+sqrt((N-2)(1-q)))^2
 <= N-1+max(0,cos(theta)).
 Thus max(0,cos(theta))>=1-N h/lambda>0, proving the stated bound. Continuous flow on the norm sphere exists globally; nonzero amplitudes and principal differences in a strict interval prohibit phase winding relative to each other. For the complete equal-weight graph, g=0, the gap-only threshold is sharp as a static exclusion bound: z=(0,1,...,1)/sqrt(N-1) has H=lambda/N. No assertion that the boundary must be dynamically reached from any particular initial state. With positive onsite energy or particular graph geometry stronger bounds may hold; above threshold phase slips are possible, not required.

Discriminator: this broad protected phase-degeneracy mechanism, including true intensity exchange, cannot yield distinct mean carrier phase rates proportional to log p at separate sites. More generally, if continuous phase lifts have a bounded nontrivial integer combination m dot theta and their individual mean rates exist, m dot omega=0. A vector omega_j=c log p_j for distinct primes and c nonzero has no such integer relation, by unique factorization. This last obstruction applies to a claim of bounded *integer phase locking* of the prime carriers, not to unrelated sidebands, return-time spectra or modulo phase correlations, and does not exclude a nonlocked physical arithmetic system. Gauge must be fixed when testing integer combinations with nonzero sum of m; relative-phase combinations are gauge independent. Here only relative phase rates measured. No RH proof, no cancellation estimate on arithmetic echo H(s) (distinct notation from Hamiltonian H above).

Physical test: calibrate reciprocal wave coupling matrix and onsite frequency shifts in a finite coherent resonator array or mean-field condensate network. Measure initial norm and Hamiltonian, relative phase trajectories and populations, hold calibrated material coefficients fixed while changing the initial energy. Predict phase envelope from graph gap without fitting. Intensity redistribution can be large despite phase protection. Loss, detuning drift, detector phase unwrap, mean-field and graph truncation are limitations. No hardware validation. Do not infer actual emission or full Fourier spectra from phase rates.

## Executed local certificate

Python/NumPy/SciPy, OPENBLAS_NUM_THREADS=1, 18 integrations across three independently chosen uniform, inverse-power and seeded random edge profiles, three normalized energy fractions, two max steps. Two extra same-Hamiltonian low/high energy controls. Full script rerun after adding same-Hamiltonian control; exit 0. All assertions passed. Primary 18 max absolute energy error 7.634121113e-10, norm error 1.237876468e-10, cross-step state discrepancy 8.198702728e-10, maximum observed phase / analytic envelope .968538683, minimum over runs of maximal site intensity range .1640362479. Uniform graph energy .9: maximum phase 1.424360983 vs bound 1.470628906, maximal site intensity range .6116866539. Strong onsite g=100 with same uniform graph: high energy 14.639034518 yielded -736.0183 relative turns over tau=80 (sampled unwrap), energy error 8.99518e-8; low energy .900000000002 yielded pair envelope 1.360455576 and intensity range .2062502467, energy error 1.26857e-8. High-energy control finite observation only; unwrap is sampled, not a rigorous turn count. Gap-only boundary vector checked numerically. These diagnostics are not rigorous integrator error bounds. Investigator-selected graph weights, initial states, positive onsite form, energy scale, seed and mean-field approximation disclosed. No arbitrary fitted constants, no arithmetic inputs.

Replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
rng=np.random.default_rng(120)
N=4; edges=np.triu_indices(N,1); t=np.linspace(0,80,4001)
profiles={'uniform':np.ones(6),'power':np.arange(1.,7.)**(-1.2),'random':rng.uniform(.3,1.7,6)}
maxen=maxnorm=maxpair=maxref=0.;minexchange=1.;count=0
for name,w in profiles.items():
 A=np.zeros((N,N));A[edges]=w;A+=A.T;L=np.diag(A.sum(1))-A;gap=np.linalg.eigvalsh(L)[1];b=gap/N
 g=rng.uniform(.5,2.,N) if name=='random' else np.ones(N)*2
 def H(z):return np.real(np.einsum('...i,ij,...j->...',z.conj(),L,z))+np.sum(g/2*(abs(z)**2-1/N)**2,axis=-1)
 def rhs(t,z):return -1j*(L@z+g*(abs(z)**2-1/N)*z)
 for frac in [.15,.55,.9]:
  v=rng.normal(size=N)+1j*rng.normal(size=N);v-=v.mean();v/=np.linalg.norm(v);u=np.ones(N)/np.sqrt(N)
  def init(a):return np.cos(a)*u+np.sin(a)*v
  angle=brentq(lambda a:H(init(a))-frac*b,0,np.pi/2);z0=init(angle)
  trajectories=[]
  for step in [.12,.06]:
   s=solve_ivp(rhs,(t[0],t[-1]),z0,t_eval=t,method='DOP853',rtol=2e-11,atol=2e-13,max_step=step);assert s.success;count+=1;trajectories.append(s.y.T)
  z=trajectories[0];ref=np.max(abs(z-trajectories[1]));maxref=max(maxref,ref);assert ref<2e-7
  en=np.max(abs(H(z)-H(z0)));norm=np.max(abs(np.sum(abs(z)**2,axis=1)-1));maxen=max(maxen,en);maxnorm=max(maxnorm,norm)
  assert max(en,norm)<1e-8
  rel=np.unwrap(np.angle(z[:,edges[0]]*z[:,edges[1]].conj()),axis=0)
  bound=np.arccos(1-frac);pair=np.max(abs(rel));maxpair=max(maxpair,pair/bound);assert pair<bound+1e-8
  drift=np.max(abs(rel[-1]-rel[0]))/t[-1];assert drift<2*bound/t[-1]+1e-8
  exchange=np.max(np.ptp(abs(z)**2,axis=0));minexchange=min(minexchange,exchange);assert exchange>1e-3
  print(name,frac,'gap',gap,'energy',H(z0),'phase max/bound',pair,bound,'frequency drift',drift,'intensity exchange',exchange,'min n',np.min(abs(z)**2))
print('max',count,maxen,maxnorm,maxpair,maxref,'minexchange',minexchange)
A=np.ones((N,N))-np.eye(N);L=np.diag(A.sum(1))-A;g=np.ones(N)*100
z0=np.sqrt(np.array([.7,.15,.1,.05])).astype(complex)
s=solve_ivp(rhs,(0,80),z0,t_eval=t,method='DOP853',rtol=2e-11,atol=2e-13,max_step=.025);assert s.success
z=s.y.T;rel=np.unwrap(np.angle(z[:,0]*z[:,1].conj()));print('high energy',H(z0),'relative turns',(rel[-1]-rel[0])/(2*np.pi),'energy drift',np.max(abs(H(z)-H(z0))))
assert abs(rel[-1]-rel[0])>10*np.pi and np.max(abs(H(z)-H(z0)))<1e-7
L=N*np.eye(N)-np.ones((N,N));g=np.zeros(N);z=np.array([0,1,1,1])/np.sqrt(3);assert abs(H(z)-1)<1e-12
g=np.ones(N)*100
u=np.ones(N)/np.sqrt(N);v=np.array([1.,-1.,1j,-1j])/2
x=brentq(lambda a:H(np.cos(a)*u+np.sin(a)*v)-.9,0,np.pi/2);z0=np.cos(x)*u+np.sin(x)*v
s=solve_ivp(rhs,(0,80),z0,t_eval=t,method='DOP853',rtol=2e-11,atol=2e-13,max_step=.025);assert s.success
z=s.y.T;rel=np.unwrap(np.angle(z[:,edges[0]]*z[:,edges[1]].conj()),axis=0);en=np.max(abs(H(z)-H(z0)));print('same Hamiltonian low',H(z0),'pair phase max',np.max(abs(rel)),'exchange',np.max(np.ptp(abs(z)**2,axis=0)),'energy drift',en)
assert np.max(abs(rel))<np.arccos(.1) and en<1e-7
~~~

RESUME HERE: Manager audit proof and flux sign; analytic result is a scoped gap bound and integer-locking obstruction, not a substantial new fundamental discovery. No notification. Retire phase locking as a generator of distinct prime mean carrier frequencies. Next test whether intensity-transfer event statistics in the protected sublevel can carry a primitive spectrum independent of carrier phase (not merely Fourier lines of small normal modes); compare linear limit, nonlinear amplitude dependence and independent preparation. Avoid manager's trimer and Cone Energy rotor lane. P1/G1 unpaid; previous files, schedules and physical gates preserved.
