# AS45 — coherent fusion, binding-energy receiver and count selection (2026-12-03)

Manager handoff; P-M40 board latest assignment actual reaction/cluster population dynamics with independent count and binding-energy balance. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact finite-model selection rules and executed experiment; P1/G1 OPEN. Preflight AGENTS, continuity, research state/log/protocol excerpts, BOARD M40, AS main and AS44 a783845b, CI summary PASS dated 10:15:21 UTC (bce727c, unrelated Cathedral checks). AS41 static cluster spectroscopy, AS42 thermal formation/loss and AS43 flux-dependent preparation already examined; C46 board audit concerns nonlinear spatial trapping, not this reaction graph. AS44 central log angular trap retired. No duplicate of static cluster spectra. Older auxiliary records not exhaustively searched. No changes to Cathedral gates, workflows, prior records or schedules.

## Physical hypothesis and units
An isolated gas in a restricted set of bosonic cluster modes, with an initially empty quantized energy receiver, may select constituent counts dynamically through coherent binding-energy transfer rather than an imposed arithmetic spectrum. Standard atom-molecule conversion background: https://doi.org/10.1103/PhysRevA.70.033609 (Drummond and Kheruntsyan, 2004; not evidence for our multispecies model); https://arxiv.org/abs/0801.2580 (atom-molecule conversion with momentum). We introduce an effective one-mode receiver and hypothetical allowed cluster channels, not a derivation of those channels from a specific real material. No prime or zeta input, no fitted coefficients.

Let a_j annihilate a cluster containing j constituents; c annihilate a receiver excitation. Start in N free atoms, zero receiver excitations. In units of a positive independently calibrated energy E0 and time hbar/E0, define
H = omega c†c - sum_j b_j a_j†a_j + g sum_(j<=k,j+k<=N) w_jk [c† a_(j+k)† a_j a_k / sqrt(1+delta_jk) + h.c.].
Here omega is receiver quantum energy/E0; b_j is binding energy/E0; g is conversion energy/E0 in this normalized discrete mode convention. w_jk real positive, dimensionless. No driving or dissipation. Receiver can store released energy, unlike AS42 loss model. Total energy exactly conserved after the initial bare state is prepared; that state need not be an eigenstate of the coupled Hamiltonian. Actual reaction switch-on/preparation work is not modeled.

Exact conserved constituent count N=sum j n_j, and c†c+sum n_j=N in the initial sector because each fusion changes (receiver,cluster count) by (+1,-1). Thus B=N-sum n_j is both reaction-depth count and receiver occupation; one receiver quantum per fusion is a model premise, not an independently derived physical law. In basis of integer partitions of N (all sizes permitted), H=D+gV, D=omega B-sum b_j n_j, V symmetric with the bosonic ladder factors shown in code. No kinetic continuum or spatial locality; one single-mode approximation for each species and receiver.

## Exact predictions / controls
1. For linear bond cost b_j=j-1, D=delta B, delta=omega-1. Starting energy expectation zero, so delta <B> = -g<V>. Therefore <B> <= g ||V||/|delta| for delta !=0, all times, not a necessary threshold or prediction of actual saturation. This rules out large conversion at sufficiently large calibrated detuning in a finite model independently of reaction pathways; no inference of universal critical exponent.
2. Let Z=(-1)^B. Every edge changes B by one so ZVZ=-V and ZBZ=B. Hence H(-delta)=-Z H(delta) Z. In the real coupling convention, for an initial basis vector with B=0 the evolved state at -delta is Z times the complex conjugate of the +delta state, giving **exactly identical full constituent population probabilities at opposite detunings for all times**, but opposite interaction-energy expectation, as ZVZ=-V. Receiver quantum energies differ; count measurements alone cannot determine the sign of the energy mismatch. Joint independent receiver-energy/interaction-energy spectroscopy distinguishes the cases. This is a scoped bipartite Hamiltonian symmetry, not a newly identified fundamental law or an RH critical-line mechanism. Arbitrary real positive channel weights preserve it for linear binding; generic nonlinear binding breaks the simple one-parameter mirror condition.
3. Every integer partition is reachable by monomer-addition channels (reconstruct each cluster with successive fusions). Every fusion increments B by one; hence minimal graph distance from all monomers to a partition equals B. With positive amplitudes no shortest-path terms cancel, so the leading probability for a specific partition at short time is (g t)^(2B) |(V^B)_(partition,initial)|²/(B!)², nonzero. Diagonal binding/receiver terms cannot reduce the order or contribute at order B. This is a dynamical selection by number of joins, not by primality: every prime or composite size j has the same type of exponent 2(j-1) for a single j-mer plus monomers. The exponent is not a claim about peak probability or macroscopic scaling.

## Executed numerical experiment
Local container, OPENBLAS_NUM_THREADS=1 python /tmp/as45.py, twice completed (second run adds detuning comparisons and shortest-path coefficient tests); SciPy eigh exact finite spectral propagation, sample t=0..30 in units hbar/E0, dt=.025 and .0125. 23 distinct cases plus one sampling-grid refinement per execution. N=11,12,13,14 yields basis dimensions 56,77,101,135. g=.04, omega=1, b_j=j-1 for native reference. Each control same initial state (all monomers); four power binding controls .5,.75,1.25,1.5 with b_2 fixed at one; eight seeded simultaneous random binding/coupling perturbations (not isolated causal attribution); monomer-only channel comparison; six nonresonant receiver energies. No arithmetic used to construct dynamics.

Native resonant mean fraction of constituents in single full N-mer (finite time average), N=11/12/13/14 respectively .170813,.146364,.138209,.120573. Peak mean B respectively 9.48509005,10.46168938,11.41154597,12.38239823. Both prime and composite N convert. These four sizes are a finite comparison, not a statistically powered prime-null test; cannot exclude other mechanisms.

N=12 receiver energies 0,.5,1,1.5,2,4,8 give peak mean B .51005745,2.41058429,10.46168938,2.41058429,.51005745,.04806409,.00865869. Exact upper bound for |delta|=.5,1,3,7: 3.211683315,1.605841658,.535280553,.229405951 respectively; all satisfied. The full sampled atom-weighted population discrepancies for paired energies (0,2) and (.5,1.5) were 1.67e-15 and 1.55e-15. Exact ZVZ residual zero in floating calculation. Shortest-path V^B coefficient tests: every state in layer B=0..11 has positive coefficient; every state above layer B is exactly zero after B multiplications. Full fusion vs monomer-only peak B 10.46168938 vs 7.16776770, full N-mer time mean .146364 vs less than .0000005 (rounds to zero at six decimals). Thus reaction accessibility and energy resonance matter separately.

Power binding controls at omega=1 peak mean B 5.53270972,6.24392144,5.95858307,5.40755187. Their N-mer means each round to zero at six decimals. Eight random controls peak B 6.40379506..8.28254312, full N-mer mean .000145.. .025586. No stable universal count or logarithmic spectrum established. Maximum norm error 8.36e-14, absolute total-energy error 2.44e-14 in E0 units, binding/receiver/interaction balance error 2.77e-14. Constituent expectation error asserted below 1e-9 in every sample. Refinement discrepancy at common sample times exactly zero (same spectral propagation; this only checks sampling, NOT independent solver or Hamiltonian discretization). NumPy trapz deprecation warning only, not calculation failure.

Physical test: in a spectroscopically calibrated few-mode gas, independently measure constituent counts, bound cluster energies, receiver quantum energies and time-dependent conversion coherence; compare positive and negative detuning of equal magnitude and verify the count mirror with opposite interaction energy. Test receiver detuning versus changing reaction channels, initial state preparation and energy leakage. The one receiver quantum per fusion and all possible bound cluster species are hypothesized effective processes; a real system may have several emitted quanta, kinetic recoil, loss, continuum and selection rules. No laboratory, microscopic derivation, thermodynamic limit, logarithmic resonance spectrum, or independent CI. The simple count mirror is not evidence of RH. Retire this scoped model as autonomous arithmetic selector; no substantial discovery notification. Manager audit requested. Next question: independently generated receiver dispersion and binding-energy matching with spatial/momentum conservation, only if manager assigns and distinct from existing wave/mediator lanes.

## Reproducible executed code
```python
import numpy as np
from scipy.linalg import eigh
from collections import deque
rng=np.random.default_rng(451203)
def states(N,j=1):
 if N==0: yield ()
 elif j<=N:
  for n in range(N//j+1):
   for tail in states(N-j*n,j+1):yield (n,)+tail
def build(N,all_pairs=True,weights=None):
 S=np.array([s+(0,)*(N-len(s)) for s in states(N)],dtype=int)
 idx={tuple(s):i for i,s in enumerate(S)};init=idx[(N,)+(0,)*(N-1)]
 B=N-S.sum(1);V=np.zeros((len(S),len(S)))
 for z,s in enumerate(S):
  for j in range(1,N):
   for k in range(j,N-j+1):
    if not all_pairs and j!=1:continue
    if s[j-1]<1 or s[k-1]<1+int(j==k):continue
    t=s.copy();t[j-1]-=1;t[k-1]-=1;t[j+k-1]+=1
    q=idx[tuple(t)];assert B[q]==B[z]+1
    amp=np.sqrt(s[j-1]*(s[k-1]-int(j==k))*t[j+k-1]*(B[z]+1))
    amp/=np.sqrt(1+int(j==k));amp*=1 if weights is None else weights[j,k]
    V[z,q]+=amp;V[q,z]+=amp
 assert np.all(S@np.arange(1,N+1)==N)
 assert np.all(abs(B[:,None]-B[None,:])[V!=0]==1)
 dist=np.full(len(S),-1);dist[init]=0;Q=deque([init])
 while Q:
  z=Q.popleft()
  for q in np.flatnonzero(V[z]):
   if dist[q]<0:dist[q]=dist[z]+1;Q.append(q)
 assert np.array_equal(dist,B)
 return S,init,B,V
def run(N,p,omega,all_pairs=True,weights=None,noise=None,dt=.025,tmax=30,g=.04):
 S,i,B,V=build(N,all_pairs,weights)
 j=np.arange(1,N+1);binding=(j-1.)**p
 if noise is not None:binding=binding*noise
 D=omega*B-S@binding;H=np.diag(D)+g*V
 e,Q=eigh(H);t=np.linspace(0,tmax,round(tmax/dt)+1)
 psi=Q@(Q[i,:,None]*np.exp(-1j*e[:,None]*t));P=abs(psi)**2
 norm=max(abs(P.sum(0)-1));energy=max(abs(np.sum(psi.conj()*(H@psi),axis=0).real))
 assert norm<1e-10 and energy<1e-10
 n=S.T@P;ph=B@P;bind=binding@n
 inter=np.sum(psi.conj()*(g*V@psi),axis=0).real
 balance=max(abs(omega*ph-bind+inter));assert balance<1e-10
 assert max(abs(j@n-N))<1e-9
 f=j[:,None]*n/N;avg=np.trapz(f,t,axis=1)/tmax;peakB=ph.max();bound=None
 if p==1 and noise is None and omega!=1:
  bound=g*np.linalg.norm(V,2)/abs(omega-1);assert peakB<=bound+1e-9
 print('case',N,p,omega,all_pairs,'random',weights is not None,noise is not None,'states',len(S),'peakB',round(peakB,8),'bound',bound,'avg',np.round(avg,6).tolist(),'norm',norm,'E',energy,'bal',balance,flush=True)
 return f,peakB,norm,energy,balance,avg
rows=[]
for N in (11,12,13,14):rows.append(run(N,1,1))
for omega in (0,.5,1.5,2,4,8):rows.append(run(12,1,omega))
for p in (.5,.75,1.25,1.5):rows.append(run(12,p,1))
rows.append(run(12,1,1,False))
for k in range(8):
 w=rng.uniform(.6,1.4,(13,13));noise=rng.uniform(.85,1.15,12)
 rows.append(run(12,1,1,weights=w,noise=noise))
f,*_=run(12,1,1,dt=.0125)
coarse=rows[1][0];print('refine',np.max(abs(f[:,::2]-coarse)))
assert np.max(abs(f[:,::2]-coarse))<1e-11
print('max errors',np.max([r[2:5] for r in rows],axis=0),'cases',len(rows))
for i,j in ((4,7),(5,6)):
 print('mirror detuning population discrepancy',i,j,np.max(abs(rows[i][0]-rows[j][0])))
S,i,B,V=build(12);Z=(-1.)**B
print('chiral residual',np.max(abs(Z[:,None]*V*Z[None,:]+V)))
u=np.zeros(len(S));u[i]=1;coeff=[]
for k in range(12):
 assert np.all(u[B>k]==0) and np.all(u[B==k]>0)
 coeff.append(float(np.min(u[B==k])));u=V@u
print('short time min positive V power coefficient per layer',coeff)
```
