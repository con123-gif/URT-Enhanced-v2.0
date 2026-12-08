# PSI138 — physical Kirchhoff junction classification and singular support-counting threshold
2026-12-08. Manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped obstruction and example); P1/G1 OPEN. Independent audit requested. Prior PSI136 (317d68b0b1b3eab0da273688e32be244baa49785) and PSI137 (e64f0f767888de0494f2c85d39f829347c5c3818) establish pressure inequality and full-support degree metric; PSI137 diff read this run. This extends to physically constrained rank-one acoustic junctions, including exact missing reflections, and discovers discontinuity of the unweighted path-count threshold under arbitrarily small physical detuning. Recovered Nov30 p-channel construction supplied log(p) delay, not emergent; Dec5 passive rank-one/reflectionless results concerned low-frequency response rather than support-pressure classification. Historical raw receipts/full transcripts not all recovered. Preflight AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, registry 6b2eba5c, CI summary 3a9c8fb5 (prior unrelated run, not PSI138), board b8b2dcc3 M152 tail and SPIRAL_INTERACTIONS 63cdcb79 tail read. User's separate-project directive supersedes old queue; no registry, board, workflow, old physical gate or schedule changes.

## Model and theorem
Take a finite connected simple undirected network of nondispersive ideal acoustic ducts (degree >=2, positive reciprocal transit times L_e, positive characteristic admittance Y_e, same at both ends); the vertex has zero storage and enforces pressure continuity and conservation of volume flow. If pressure amplitudes are multiplied by sqrt(Y_i) for energy normalization, the outgoing vector is S times the incoming vector with S=2qq^T-I, q_i=sqrt(w_i), w_i=Y_i/sum_j Y_j. Indeed pressure continuity gives outgoing pressure p-a_i, and zero total outward volume flow gives p=2 sum_i Y_i a_i/sum_i Y_i. Thus S is real symmetric orthogonal, without fitting or imposing arithmetic. Let P=|S|², A=indicator(P>0) on directed-arc transitions, and assume directed support irreducible and path pressure h>0. h and r are unique real roots of rho(A diag(exp(-h L)))=1 and rho(sqrt(P) diag(exp(-r L)))=1, respectively; sqrt entrywise. Positive absolute pressures, not coherent spectra.

At h define Q_ij=A_ij exp(-h L_j) v_j/v_i with v positive Perron vector. At h/2 the amplitude matrix is similar to entrywise sqrt(P Q), via diagonal sqrt(v). Cauchy-Schwarz gives row sum <=1, equality iff P-row=Q-row. Irreducibility yields r<=h/2 with equality iff P=Q. All physical statements below about exact half-pressure use this explicit support definition.

Local classification if equality holds:
- d>=3 full support: local rows of Q are identical, hence column stochasticity forces P_ij=1/d. Offdiagonal entries 4w_i w_j then require all w_i=1/d; diagonal (1-2/d)^2=1/d requires d=4 (since d^2-5d+4=0). Thus only four identical admittances.
- d>=3 with a missing reflection: positive w_i implies at most one w_a=1/2; every offdiagonal nonzero. At vertex write x_j=exp(-h L_j)v_out,j and X=sum x_j. Normal incoming rows of Q have denominator X; row a has denominator X-x_a. Column stochasticity forces x_a/X=1/(d-1), x_j/X=(d-2)/(d-1)^2 for j != a. Row a gives P_aj=1/(d-1) hence w_j=1/(2(d-1)). For two distinct normal ports, P_ij=1/(d-1)^2, requiring d=3. Conversely w=(1/2,1/4,1/4) gives the required local matrix P=[[0,1/2,1/2],[1/2,1/4,1/4],[1/2,1/4,1/4]].
- d=2 full support: same identical-row argument requires all probabilities 1/2; w_1=(1 +/- 1/sqrt(2))/2. If a reflection vanishes, both vanish and the vertex is transparent (w_1=w_2=1/2).

For the global metric let a_i be Perron coordinate of an incoming arc at local port i, b_j=exp(-h L_e)v_out,j. On support P_ij=b_j/a_i. Local symmetry gives a_i b_i=a_j b_j for connected port support (all these physical cases connected as undirected port graphs). Thus this constant c_v is positive. Across edge e joining ports i and j, c_v=exp(-h L_e)a_i a_j=c_w, so c is global. Set g_i=a_i/sqrt(c). Necessarily P_ij=1/(g_i g_j) on support and exp(-h L_e)=1/(g_i g_j) across edge endpoints. Conversely these conditions suffice: v_in,i=g_i gives exactly Q=P and a positive Perron vector at proposed h. For d=4 all g_i=2; d=3 special g_a=1, others 2; d=2 full g_i=sqrt(2); d=2 transparent g_1 g_2=1. In particular special-special edges cannot have positive time. These are compatibility constraints, not automatic consequences of the acoustic boundary conditions.

For each allowed closed walk, h L(c)=sum over its local transitions log(g_in g_out)=-sum log P_in,out. Every permitted probability in this classification is 1, 1/2 or 1/4. Thus every normalized closed-walk period belongs to (log 2) times the nonnegative integers, and every absolute orbit amplitude is 2^(-m/2). This excludes even log 3, irrespective of increasing degree/graph size, for this precise pressure-matched class. Arbitrary topology and admittance cannot recover the prime-log orbit spectrum while retaining exact half-pressure within rank-one nondispersive Kirchhoff physics. Does not exclude multi-mode, dispersive, storage-bearing, nonlinear or other junctions; approximate orbit times and coherent collective frequencies are not constrained by the same statement.

## Exact singular detuning discriminator
A realizable static matched example: wheel with four rim vertices connected cyclically and a central hub. Rim ducts Y=1 and spokes Y=2; units arbitrary positive. Every rim has special spoke (probability of reflection zero), hub has four equal ports. Choose transit times tau log 4 on rim and tau log 2 on spokes. This is deliberate calibration, not spontaneous physical geometry. Then h=1/tau, r=1/(2tau). Changing all spoke admittances by factor 1+epsilon with epsilon>0 leaves the hub flat but opens every rim spoke reflection. The new count support is full even for arbitrarily small epsilon; h jumps exactly to log(6)/(2 tau log 2). To see this, put x=exp(-h tau log2). The full-support Perron coordinate is H for incoming at hub and R for incoming at any rim (rows identical for a given destination, symmetry). Equations H=4xR, R=xH+2x²R yield 6x²=1. The amplitude matrix is continuous in epsilon so r tends to 1/(2tau). Therefore lim_(epsilon down to 0) (h/2-r)=log(3/2)/(4 tau log2)>0. This is not a discontinuity of physical waves: S and every finite-frequency finite-step coherent trace remain continuous. It is a discontinuity of the ideal unweighted allowed-path counting statistic, sensitive to whether an arbitrarily small amplitude is treated as a path. Physical finite detector sensitivity cannot distinguish exact zero from every nonzero amplitude. Consequently the half-pressure equality in this matched model is not structurally robust as a support-count criterion, even though energy is conserved throughout.

Bench prediction: use ducts of uniform fluid and independently selectable cross sections (Y proportional to area for fixed density and sound speed), rigid lengths chosen independently; measure transit times, calibrated incident/outgoing power ratios, reflection at the special port, and coherent return trace as cross section ratio is detuned. The local rank-one idealization predicts reflection amplitude epsilon/(2+epsilon), so reflected power vanishes quadratically; h is a derived ideal infinite path-count statistic, not direct finite measurement. Independently change duct length while leaving Y fixed: local scattering remains unchanged, half-pressure generally breaks. Uniform duct length is not constrained by pressure continuity or volume conservation, so no autonomous elastic length feedback has been derived. Real junction size, storage, dispersion and losses limit the ideal model. All times dimensional through tau; no measured or fitted constants, no primes or zeta amplitudes fed to dynamics.

## Executed certificate
Local container OPENBLAS_NUM_THREADS=1 python /tmp/psi138.py exit 0; first run all assertions passed. 13 profiles, 3120 unitary propagation steps, maximum orthogonality residual 4.440892098500626e-16, max norm discrepancy 1.84297022087776e-14. Matched h=0.9999999999999999, r=0.5000000000000003 in tau=1 units. Equal/golden/power/random time gaps: .00964722369, .000516631995, .000494993803, .01954402141. Equal/golden/power/random admittance gaps: .08505568744, .12276862415, .12317267106, .09970528669. Golden not distinguished. At spoke detuning 1e-2,1e-4,1e-6,1e-8, h=1.2924812503605623 in all cases; r=.50119196909,.500012021423,.500000120224,.500000001202; gaps .14504865609,.14622860376,.14624050496,.14624062398. Max coherent trace difference for first 20 powers at angular frequency 1.7 under detuning 1e-8 was 3.326314729464081e-7. Exact g-factorization tested across every edge and allowed transition. One selected topology, prescribed times, finite floating-point checks without interval arithmetic or independent CI/laboratory validation. Analytic classification is not inferred from numerics.

Replay (exact executed code):
~~~python
import numpy as np, networkx as nx
from scipy.linalg import eigvals
from scipy.optimize import brentq
rng=np.random.default_rng(138)
phi=(1+np.sqrt(5))/2
G=nx.wheel_graph(5); es=sorted(tuple(sorted(e)) for e in G.edges()); arcs=sorted(es+[(v,u) for u,v in es]); ix={e:i for i,e in enumerate(arcs)}; ei={e:i for i,e in enumerate(es)}
E=np.array([ei[tuple(sorted(e))] for e in arcs]); N=len(arcs)
Y0=np.array([2. if 0 in e else 1. for e in es]); L0=np.array([np.log(2.) if 0 in e else np.log(4.) for e in es])
def junction(Y):
 S=np.zeros((N,N)); A=np.zeros((N,N))
 for v in G:
  ns=sorted(G[v]); ys=np.array([Y[ei[tuple(sorted((v,u)))]] for u in ns]); b=ys.sum(); q=np.sqrt(ys/b); K=2*np.outer(q,q)-np.eye(len(ns))
  # exact zero condition in input arithmetic; for this test 2*ys==b only at representable exact values
  for i,u in enumerate(ns):
   for j,w in enumerate(ns):
    x,y=ix[u,v],ix[v,w]; S[x,y]=K[i,j] if i!=j or 2*ys[i]!=b else 0.; A[x,y]=float(i!=j or 2*ys[i]!=b)
 return S,A

def roots(S,A,L):
 def rho(M):return max(abs(eigvals(M)))
 def root(M):return brentq(lambda s:rho(M*np.exp(-s*L)[None,:])-1,0.,20.,xtol=1e-13)
 return root(A),root(abs(S))
profiles=[('matched',Y0,L0),('equal_time',Y0,np.ones(len(es))),('golden_time',Y0,np.where(Y0==2,1.,phi)),('power_time',Y0,np.where(Y0==2,1.,2**.7)),('random_time',Y0,rng.uniform(.6,1.5,len(es))),('equal_admittance',np.ones(len(es)),L0),('golden_admittance',np.where(Y0==2,phi,1.),L0),('power_admittance',np.where(Y0==2,2**.7,1.),L0),('random_admittance',rng.uniform(.5,2.,len(es)),L0)]
for eps in [1e-2,1e-4,1e-6,1e-8]: profiles.append((f'detune_{eps}',Y0*np.where(Y0==2,1+eps,1.),L0))
maxnorm=maxunit=0.; steps=0; results={}
for name,Y,Le in profiles:
 S,A=junction(Y); L=Le[E]; h,r=roots(S,A,L); gap=h/2-r; results[name]=(h,r,gap)
 unit=np.max(abs(S@S.T-np.eye(N))); maxunit=max(maxunit,unit); assert unit<1e-13
 for k in [.41,1.7,4.2]:
  U=np.exp(1j*k*L)[:,None]*S.T; x=rng.normal(size=N)+1j*rng.normal(size=N);x/=np.linalg.norm(x)
  for j in range(80):
   x=U@x; maxnorm=max(maxnorm,abs(np.vdot(x,x).real-1)); steps+=1
 print(name,'h,r,gap',h,r,gap,'zeros',int(np.sum(A==0)),'unit',unit)
 if name=='matched': assert abs(h-1)<1e-12 and abs(r-.5)<1e-12
 else: assert gap>1e-6
assert maxnorm<1e-12 and abs(results['detune_1e-08'][1]-.5)<1e-7
assert abs(results['detune_1e-08'][0]-results['detune_0.01'][0])<1e-12
S,A=junction(Y0); g=np.array([1. if v!=0 and u==0 else 2. for u,v in arcs]); rev=np.array([ix[v,u] for u,v in arcs]); L=L0[E]
assert np.max(abs(np.exp(-L)-1/(g*g[rev])))<1e-14
for i,j in zip(*np.nonzero(A)):
 assert abs(S[i,j]**2-1/(g[i]*g[rev[j]]))<1e-14
S1,_=junction(Y0*np.where(Y0==2,1+1e-8,1.)); U=np.exp(1.7j*L)[:,None]*S.T; V=np.exp(1.7j*L)[:,None]*S1.T
traceerr=max(abs(np.trace(np.linalg.matrix_power(U,k))-np.trace(np.linalg.matrix_power(V,k))) for k in range(1,21))
assert traceerr<1e-5
print('COUNTS',len(profiles),steps,'MAXUNIT',maxunit,'MAXNORM',maxnorm,'MAXTRACEERR',traceerr)
~~~

RESUME HERE: exact pressure matching in scalar Kirchhoff networks permits only binary logarithmic orbit periods. Next distinct test: replace the singular unweighted support count by independently measurable finite-sensitivity detection of path weights, derive joint long-time/threshold limits (not an RH equivalent); test whether any robust arithmetic signature survives and do not identify positive pressures with coherent zero modes. No broad decisive falsification of the RH-as-physical-law hypothesis, no fundamental discovery. Private checkpoint only; manager audit pending. Prior evidence preserved.
