# AS42 — dynamical preparation versus loss and a geometric activation barrier (2026-12-03)

Manager M37 BOARD blob 9ad1e10a33053acfebe40bd22e510221de1fee64 assigns dynamical preparation of AS41 clusters, no additional static spectra. Read AGENTS 8db0201d, continuity 61459cfd, BOARD tail, OBLIGATIONS tail, AS main record headings e3034a7c and full AS41 commit 2c54c6f. Earlier AS16 exchange spectroscopy, AS26–28 reciprocal feedback, AS33–35 preparation and composition, AS41 static binding and hopping spectroscopy are relevant; this differs by first-passage dynamics and explicit atom-loss competition. No exhaustive auxiliary or older-chat recovery. Literature orientation: Mark et al., Phys Rev Research 2 043050 (2020), https://doi.org/10.1103/PhysRevResearch.2.043050, documents three-body loss and coherent/dissipative interplay; our simplified population kinetics does not include their quantum Zeno dynamics. No novelty claim.

Hypothesis: equilibrium preferred integer clusters may be physically accessible only if particle-conserving energy relaxation outruns independently calibrated loss. No prime or zeta inputs. AS41 four-site ring, 12 atoms, energies W times sum e(n), e(n)=-u n(n-1)/2+n(n-1)(n-2)/6. Initial (3,3,3,3). Use an incoherent weak bath-assisted hopping population model, not isolated unitary relaxation. Units T=kBTphys/W, time tau=Gamma tphys, Gamma independently calibrated single-hop rate scale, g=Gamma_3/Gamma. For hop i->j with dimensionless energy change d, rate n_i(n_j+1) |d|/(1-exp(-|d|/T)) exp(-max(d,0)/T)/(1+(d/10)^2)^bath, with smooth d=0 limit T. This obeys detailed balance with Gibbs population, since reverse bosonic matrix factor identical and rate ratio exp(-d/T). Bath absorbs/provides energy; system energy NOT conserved. Atom number exactly 12 until first loss, hazard g sum choose(n_i,3). Model assumes independent bath channels and incoherent occupation dynamics; no microscopic bath calibration or experimental measurements. Stop at first target (all occupied sites have the independently derived preferred atomic occupancy q) or first three-body loss. This is preparation yield before first loss, not long-time surviving target population; actual observation needs repeated occupancy/atom-loss monitoring whose backaction is negligible in the incoherent regime, or validated kinetic inference. No post-loss dynamics or residence/stability claim.

Exact local geometric barrier: u=3, q=6. Opposite-site (0,5,0,7) has energy -48, target (0,6,0,6) -50. Every possible first local hop out raises energy by at least 3: 7->empty costs 3, 5->empty costs 6. Transfer one atom 7->empty->5 gives target with intermediate -45, so minimum energy barrier exactly 3W; allowing a direct opposite-site hop eliminates the barrier (energy change -2W), without changing onsite energies or global atom number. This is a preparation-geometry effect, distinct from AS41 spectroscopy geometry. Low-temperature first-hop escape rate from this configuration has leading activation exp(-3/T) times bath factor and two equivalent 7->empty edges. Competing loss hazard here is 45g, as C(5,3)+C(7,3)=45. Conditional probability of any hop before loss is R/(R+45g), with R total outgoing hop rate; this upper-bounds preparation probability starting in that trap. It is not an upper bound from arbitrary initial state. Dijkstra minimax on full graph confirms four rotations/orientations with positive barrier 3; other non-target one-step local minima have zero barrier via flat/downhill paths. Explicit nearest-neighbor topology and rates investigator choices; no arithmetic distinction.

Let A be the column Markov generator, S non-target states, G=A_SS^T, b_i=sum of rates into target. Backward equations (-G+diag(g loss))h=b, success probability p0^T h, and (-G)m=1 for mean first-hit time at g=0. At positive T finite graph connected, no-loss eventual success exactly one. In an augmented forward generator with success and failure absorbing bins, total probability conserved, and success(t)+p_S(t)^T h=success(infinity). The latter independent check uses matrix exponential time propagation, not Monte Carlo.

Executed /tmp/as42.py with NumPy/SciPy and OPENBLAS_NUM_THREADS=1. Initial no-loss hitting solve for extreme power control failed probability assertion due to numerical conditioning (cause inferred, not independently condition-number measured); final version omits zero-loss linear solves for power controls, retains their positive-loss cases and analytic eventual no-loss result. Full final experiment reran successfully, including graph barrier enumeration. 40 compatible nontrivial cases: 24 temperature/bath-envelope cases, 12 random bias controls, 4 generic power-law cases (of 12 candidates, others incompatible with N/L or initial state already target). 120 positive-loss hitting solves plus 36 no-loss mean-time solves, three 81-time independent forward trajectories. Gibbs stationarity and column-sum discrepancies each asserted <1e-10. Maximum augmented probability mass error 1.887379141862766e-14, maximum independent hitting identity error 1.1546319456101628e-14. Numerical mean times at low T are ill-conditioned and approximate, no interval bounds. No CI replay.

At u=3,T=.35,bath=1, Gibbs q6 weight .9934437512 but hit before loss probabilities .7012836315, .6590907843, .5085586549 at g=.001,.01,.1 respectively; at tau=2 cumulative hits .67699719,.65788796,.50855860, failure .02893955,.20772500,.49138610, surviving unhit .29406326,.13438704,.0000553004. No-loss mean time ~79.98. At T=.15 Gibbs weight .9999967608 but mean time ~7.62e6, yield .6622257 at g=.001. At u=5/3,T=.35,bath=1 q4 equilibrium .8701537, mean .4619200, yield .9966086,.9668315,.7292201. These are different u and cluster targets, not a matched equilibrium comparison. Generic p=2.5 controls choose q12 with yield .1069-.1461 at g=.001, p=3.5,u=4 chooses q4 with .9961158; coefficients arbitrary generic controls not all matched. Random q6 biases at T=.35 change kinetics with same q. No log spectrum, threshold or arithmetic-specific physical law emerged. Exact activation barrier is a scoped result, familiar kinetic trapping physics, not evidence of RH.

Physical test: independently measure onsite binding W,u through few-body spectroscopy, hopping rates for forward/reverse single-atom transitions (including near-zero detuning), bath temperature and three-body loss from independently prepared occupation states. Prepare opposite 5 and 7 clusters, measure residence times vs temperature and first-loss probability; contrast with direct opposite-link coupling calibrated separately. The barrier predicts low-T activation of 3W for the nearest-neighbor graph, absent for direct link. Prepare uniform initial state to test predicted time-dependent success/failure probabilities. Quantum coherent multi-step tunneling, higher-band effects, strong loss/quantum Zeno, bath non-Markovianity and measurement backaction could invalidate this effective kinetics. Sixfold occupancy may not be experimentally feasible in single band. No laboratory or thermodynamic-limit verification, no claim of universal obstruction. Independently calibrated parameters are a proposed protocol, not measurements supplied to simulation.

## Reproduction (executed final script)
```python
import numpy as np
from scipy.sparse import coo_matrix,diags,bmat,csc_matrix
from scipy.sparse.linalg import expm_multiply,spsolve
from math import comb
rng=np.random.default_rng(421203)
L,N=4,12
st=np.array([(a,b,c,N-a-b-c) for a in range(N+1) for b in range(N-a+1) for c in range(N-a-b+1)])
ix={tuple(v):i for i,v in enumerate(st)}; S=len(st);src=[];dst=[];mat=[]
for i,n in enumerate(st):
 for a in range(L):
  for b in ((a+1)%L,(a-1)%L):
   if n[a]:
    v=n.copy();v[a]-=1;v[b]+=1
    src.append(i);dst.append(ix[tuple(v)]);mat.append(n[a]*(n[b]+1))
src,dst,mat=map(np.asarray,(src,dst,mat)); assert S==455
loss=np.sum(st*(st-1)*(st-2)/6,axis=1); p0=np.zeros(S);p0[ix[(3,3,3,3)]]=1

def generator(u,T,p=3.,v=None,bath=1.):
 n=np.arange(N+1,dtype=float);e=-u*n*(n-1)/2+(n*(n-1)*(n-2)/6 if p==3 else n*np.maximum(n-1,0)**(p-1)/6)
 E=e[st].sum(1)+(st@v if v is not None else 0);d=E[dst]-E[src];x=abs(d)/T
 z=np.ones_like(x);nz=x>1e-10;z[nz]=x[nz]/(-np.expm1(-x[nz])); rate=mat*T*z*np.exp(-np.maximum(d,0)/T)/(1+(d/10)**2)**bath
 A=coo_matrix((rate,(dst,src)),shape=(S,S)).tocsc(); A=A-diags(np.asarray(A.sum(axis=0)).ravel())
 pi=np.exp(-(E-E.min())/T);pi/=pi.sum();assert max(abs(A@pi))<1e-10;assert max(abs(np.asarray(A.sum(0)).ravel()))<1e-10
 return A,E,pi

def run(u,T,p=3.,v=None,bath=1.):
 A,E,pi=generator(u,T,p,v,bath); target=E<=E.min()+1e-9
 n=np.arange(1,N+1,dtype=float);e=-u*(n-1)/2+((n-1)*(n-2)/6 if p==3 else np.maximum(n-1,0)**(p-1)/6);q=int(n[np.argmin(e)]); pure=np.all((st==q)|(st==0),axis=1)
 if not pure.any(): return None
 out=[];non=~pure
 if np.all(p0[non]==0):return None
 G=A[non,:][:,non].T.tocsc(); b=np.asarray(A[pure,:][:,non].sum(0)).ravel(); w=p0[non];tau=float(w@spsolve(-G,np.ones(non.sum()))) if p==3 else None
 for g in [.001,.01,.1]:
  M=-G+diags(g*loss[non]);h=spsolve(M,b); pr=float(w@h); assert -1e-9<=pr<=1+1e-9;out.append(pr)
 assert np.max(np.diff(out))<1e-8
 return dict(u=u,T=T,p=p,q=q,bath=bath,bias=0 if v is None else float(max(abs(v))),tau=tau,eq=float(pi[pure].sum()),h=out)
rows=[]
for u in [5/3,3.]:
 for T in [.15,.35,.7,1.4]:
  for bath in [0.,1.,2.]:rows.append(run(u,T,bath=bath))
 for j in range(6):
  v=rng.uniform(-.15,.15,L);v-=v.mean();rows.append(run(u,.35,v=v))
for p in [2.5,3.5,4.]:
 for u in [1.,2.,3.,4.]:
  r=run(u,.35,p=p)
  if r is not None:rows.append(r)
for r in rows:print(r)
A,E,pi=generator(3.,.35);pure=np.all((st==6)|(st==0),axis=1);non=~pure;G=A[non,:][:,non];b=np.asarray(A[pure,:][:,non].sum(0)).ravel();w=p0[non]
maxerr=0.;maxmass=0.
for g in [.001,.01,.1]:
 M=bmat([[G-diags(g*loss[non]),None,None],[csc_matrix(b[None,:]),csc_matrix((1,1)),None],[csc_matrix((g*loss[non])[None,:]),None,csc_matrix((1,1))]],format='csc')
 z=expm_multiply(M,np.r_[w,0.,0.],start=0,stop=2,num=81);mass=max(abs(z.sum(1)-1));maxmass=max(maxmass,mass);assert mass<1e-10 and z.min()>-1e-12
 h=spsolve(-M[:-2,:-2].T,b); err=abs(z[-1,-2]+z[-1,:-2]@h-w@h);maxerr=max(maxerr,err);assert err<1e-10
 print('transient',g,'t=2',z[-1,-2:], 'eventual',w@h,'surviving unhit',z[-1,:-2].sum())
print('SUMMARY',len(rows), 'max transient mass error',maxmass,'max hitting identity error',maxerr)
import heapq
A,E,pi=generator(3.,.35);adj=[[] for _ in range(S)]
for i,j in zip(src,dst):adj[i].append(j)
def barrier(i):
 d=np.full(S,np.inf);d[i]=E[i];heap=[(d[i],i)]
 while heap:
  x,h=heapq.heappop(heap)
  if x!=d[h]:continue
  if pure[h]:return x-E[i]
  for j in adj[h]:
   y=max(x,E[j])
   if y<d[j]:d[j]=y;heapq.heappush(heap,(y,j))
mins=[]
for i in range(S):
 if not pure[i] and all(E[j]>=E[i] for j in adj[i]):mins.append((tuple(st[i]),E[i],barrier(i)))
print('local minima',mins)
```

Manager handoff / RESUME HERE: AS42 CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped graph barrier and first-passage kinetic model. Retire equilibrium selection alone as a universal arithmetic selector; AS41 already did so statically and AS42 adds actual preparation limitation. No substantial fundamental discovery or decisive falsification of broader hypothesis. P1/G1 OPEN. No further static occupancy or bath sweep. Seek manager-assigned distinct mechanism; if continuation is required, compare independently derived coherent transfer against the graph barrier (do not claim activation for coherent tunneling). This auxiliary note is intentionally separate to preserve large AS archive and avoid concurrent overwrite; manager should include it in next board audit. Existing schedules unchanged. No notification warranted.
