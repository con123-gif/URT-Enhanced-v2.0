# PSI136 — lossless wave networks do not force half-entropy orbit amplitudes
2026-12-08. Manager handoff; CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped pressure inequality and equality condition; P1/G1 OPEN. Independent audit requested. No claim of literature novelty. Previous PSI135 commit 1844aca2b888ae274d5afa668ff60a41b7f7d2fc read in full relevant patch: invariant full-ball crossing flux removes tuned half-rate; next direction larger wave networks. Preflight AGENTS.md; state 91e1c96f and log 4fccb595 opening; protocol ca67d897; continuity 61459cfd; CI summary 1cebaf0d (PASS for prior commit, not this study); board 5e597627 M151 tail and keyword scan; SPIRAL_INTERACTIONS 63cdcb79 opening/tail and keyword scan. Dedicated AGENTS absent. M1 hyperbolic map already has half-instability with lattice periods, SC6 branching spectral form factor assigned to computation lane historically, manager hyperbolic trace work distinct: do not repeat trace or topology-shuffle spectral matching. This study isolates an exact absolute path-weight pressure condition under reciprocal unitary scattering, not spectral form factors. Full older ledgers, all auxiliary files, and 23 Nov–1 Dec transcripts not exhaustively retrieved. User's current correction supersedes Cathedral queue, no gate/workflow/registry/peer edits.

## Model and exact discriminator
Use finite connected undirected simple graph of degree d=4 (general d>=2 below), positive reciprocal bond transit times l_e=l_reverse, identical wave speed c so physical length c*l_e, independently measured junction scattering S_v, real symmetric orthogonal for reciprocal lossless four-port junctions. No prime lengths, amplitudes, or zeta modes are inputs. Incoming directed arc i=(u,v) transitions to outgoing arc j=(v,w), backtracking permitted. S_ij is the relevant junction amplitude, globally orthogonal after a permutation of ports. Let A_ij=1 if S_ij !=0, otherwise 0; assume this directed support irreducible. P_ij=|S_ij|² is row stochastic (also column stochastic). In dimensionful time units s has inverse time units. Define B_q(s)_ij= A_ij |S_ij|^q exp(-s l_j), with B_0(s)=A_ij exp(-s l_j) by convention at zeros. All matrices have same support, Perron radius strictly decreases in s: if delta>0, B_q(s+delta)<=exp(-delta*l_min) B_q(s). Define h>0 by rho(B_0(h))=1 when branching, r by rho(B_1(r))=1. In the full support four-port models r>0 because every row sums more than one at zero (all four magnitudes positive and squares sum to one). Squared-amplitude pressure root is exactly zero from B_2(0)=P.

The roots measure positive sums, not the signed/coherent scattering spectrum. For a primitive directed closed walk c modulo cyclic rotation, let L(c) be total transit time and w(c)=product |S_ij|. For q=0,1,2, expansion sum_{n>=1} tr(B_q(s)^n)/n = sum_primitive sum_{m>=1} [w(c)^q exp(-s L(c))]^m/m; each primitive length-n0 class has n0 distinct rooted strings in its m-fold repeat. This nonnegative identity holds even with infinite values by Tonelli. Irreducible finite Perron theory yields convergence exactly at rho<1: if period k, tr(B^(kn))/rho^(kn) tends to k as n grows, so divergence at and above radius one. At s>0 all repeated weights <=exp(-s l_min)<1 and their sum over m lies between the primitive weight and that weight divided by 1-exp(-s l_min). Thus h and r are the respective abscissae of primitive absolute count and amplitude generating series. For q=2 at s=0, in full support models max P_ij<1 gives the same repetition comparison and divergence; convergence for s>0. No claim about detailed asymptotic counting law beyond abscissa, nor about signed trace.

**Exact inequality r <= h/2, with rigid equality criterion.** Let positive v be right Perron vector of B_0(h), eigenvalue one. Put Q_ij=B_0(h)_ij v_j/v_i, a stochastic matrix. On supported transitions B_1(h/2)_ij=sqrt(P_ij B_0(h)_ij). Let x_i=sqrt(v_i). By Cauchy-Schwarz,
(B_1(h/2)x)_i/x_i = sum_j sqrt(P_ij Q_ij) <= 1.
Hence rho<=1. If any row has P_i != Q_i, that row is strict (equality in CS for normalized vectors iff equal); multiplying the nonnegative defect x-B_1 x by its strictly positive left Perron vector gives rho<1, so r<h/2. Conversely P=Q gives exact equality. Therefore lossless scattering alone does not select the half-entropy amplitude law: equality requires an additional stochastic transition matching of geometry and splitting.

For equal splitting on all d ports, P=1/d on every supported transition. Equality demands exp(-h l_j) v_j/v_i=1/d. Multiplying along every closed walk c gives h L(c)=n(c) log d. Backtracking two-cycles along each undirected edge require 2h l_e=2 log d, hence all transit times equal. Conversely equal times l give h=log d/l, r=log d/(2l). With equal transit times but unequal splitting, the right Perron vector is constant and Q uniform; r<h/2. For arbitrary splitting P=Q may be possible for heterogeneous lengths, but not guaranteed by conservation, and no assertion of realization for all such P by reciprocal junctions. This also refutes a universal individual weight exp(-h L/2) under equal splitting on unequal bonds via the same two-cycles. In units normalized by entropy, the prime analogy would be count pressure at 1, amplitude pressure at 1/2; these values do not follow from unitary conservation and independently chosen bond geometry. RH itself concerns zeros, not these positive abscissae.

Signed phases are retained in the physical wave evolution U(k)=diag(exp(i k l_j)) S^T, unitary for real angular frequency k. In a coherent sum of paths amplitudes can cancel; our positive pressure theorem is not a bound on their lower magnitude and cannot identify their spectral zeros. Experiment: calibrate each port's amplitude and transit time separately in a reciprocal lossless microwave/acoustic network; compute h, r using measured junction magnitudes and times; validate via path-resolved or independently tagged pulse returns before coherent superposition (tagging changes observables and must not be confused with untagged power). Also check power conservation at fixed frequency. Changing lengths or splitting while preserving local conservation gives strict gap; equal length/equal splitting is positive control. Actual untagged coherent resonance spectrum, infinite-size limit and prime-log spacing not measured. No fitted parameters, but topology, lengths, unitary coin and controls are investigator-selected; no laboratory realization claimed.

## Executed numerical certificate
Local container OPENBLAS_NUM_THREADS=1 python /tmp/psi136.py exit 0. 48 network configurations (4x4,6x6,8x8 periodic grids and degree-4 random graphs, 4 length profiles, 2 coins). Each edge transit time normalized by mean; golden ratio and generic power law 2^.7 are two-level lengths assigned by edge index; random lengths uniform 1..2; equal lengths control. Coins S_v=I-2vv^T, v=(1,1,1,1)/2 or v=sqrt(.1,.2,.3,.4), neighbor order sorted by index. Three generic frequencies per case, 144 unitary propagations of 40 steps =5760 iterations. Max norm error 7.105427357601002e-15. Exact model unitary; numeric check not a laboratory power measurement. Perron solves using SciPy sparse eigs and Brent roots; no eigenvalue interval certification, analytic result supplies inequality. All assertions passed first run. Gaps h/2-r across six topologies/sizes:
equal coin, equal length -6.66e-16 (roundoff); golden .0185418815362–.0332312787009; power .0188743131676–.0338705871185; random .0123025254021–.0223013777167.
unequal coin, equal length .0565743071170–.0571131847093; golden .0801916405966–.100570948547; power .0805988842548–.101375861788; random .0717267434660–.0798251069705.
Example 8x8 torus golden equal coin h=1.507928503 r=.720732973, power h=1.510179142 r=.721218984. No distinguished arithmetic behaviour in these controls. Random topology/length seed limited; monotonic positive pressure not a signed-cancellation test. Not a fundamental physical discovery or broad decisive falsification. Scoped obstruction is exact; inequality is a conventional CS/Perron argument.

Replay:
~~~python
import numpy as np, networkx as nx
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import eigs
from scipy.optimize import brentq
rng=np.random.default_rng(136)
phi=(1+np.sqrt(5))/2

def build(G,length,coin):
 edges=sorted(tuple(sorted(e)) for e in G.edges); le=dict(zip(edges,length))
 arcs=sorted([(u,v) for u,v in edges]+[(v,u) for u,v in edges]); idx={e:i for i,e in enumerate(arcs)}
 N=len(arcs); L=np.array([le[tuple(sorted(e))] for e in arcs]);i=[];j=[];a=[]
 for r,(u,v) in enumerate(arcs):
  ns=sorted(G[v]);m=ns.index(u)
  for n,w in enumerate(ns):i.append(r);j.append(idx[v,w]);a.append(coin[m,n])
 S=csr_matrix((a,(i,j)),shape=(N,N));assert np.min(abs(S.data))>1e-6
 assert np.max(abs((S@S.T).toarray()-np.eye(N)))<1e-13
 return S,L

def solve(S,L):
 coo=S.tocoo(); n=S.shape[0]; A=abs(coo.data);rho=[]
 def radius(s,q):
  M=csr_matrix((A**q*np.exp(-s*L[coo.col]),(coo.row,coo.col)),shape=(n,n))
  ev=eigs(M,k=1,which='LR',v0=np.ones(n),tol=1e-10,return_eigenvectors=False)[0];assert abs(ev.imag)<1e-9
  return ev.real
 h=brentq(lambda s:radius(s,0)-1,0,np.log(4)/min(L)+.1,xtol=1e-12)
 r=brentq(lambda s:radius(s,1)-1,0,h+.1,xtol=1e-12)
 assert abs(radius(0,2)-1)<1e-10 and r<=h/2+1e-10
 if max(L)-min(L)>1e-8:assert r<h/2-1e-5
 if max(L)-min(L)<1e-8 and max(A)-min(A)<1e-8:assert abs(r-h/2)<1e-10
 return h,r,radius(h/2,1)

maxnorm=0.; rows=[];runs=0
for side in [4,6,8]:
 for kind in ['torus','random']:
  G=nx.convert_node_labels_to_integers(nx.grid_2d_graph(side,side,periodic=True)) if kind=='torus' else nx.random_regular_graph(4,side**2,seed=136+side)
  assert nx.is_connected(G) and all(d==4 for _,d in G.degree)
  m=G.number_of_edges();mask=np.arange(m)%2==0
  profiles={'equal':np.ones(m),'golden':np.where(mask,1.,phi),'power':np.where(mask,1.,2**.7),'random':rng.uniform(1,2,m)}
  for label,l in profiles.items():
   l=l/l.mean()
   for name,v in [('equalcoin',np.ones(4)/2),('unequalcoin',np.sqrt([.1,.2,.3,.4]))]:
    coin=np.eye(4)-2*np.outer(v,v);S,L=build(G,l,coin);h,r,mid=solve(S,L);rows.append((side,kind,label,name,h,r,mid))
    for k in [.37,2.1,7.3]:
     x=rng.normal(size=len(L))+1j*rng.normal(size=len(L));x/=np.linalg.norm(x)
     for t in range(40):
      x=np.exp(1j*k*L)*(S.T@x);maxnorm=max(maxnorm,abs(np.vdot(x,x).real-1))
     runs+=1
    print(side,kind,label,name,'h',format(h,'.9f'),'r',format(r,'.9f'),'gap',format(h/2-r,'.9f'),'mid',format(mid,'.9f'))
assert maxnorm<1e-12
print('CASES',len(rows),'PROPAGATIONS',runs,'STEPS',runs*40,'MAXNORM',maxnorm)
for name in ['equalcoin','unequalcoin']:
 for label in profiles:
  gaps=[h/2-r for _,_,p,c,h,r,_ in rows if p==label and c==name]; print('GAPS',name,label,min(gaps),max(gaps))
~~~

RESUME HERE: P1/G1 OPEN. Investigate physical feasibility of equality P=Q under reciprocity and unitary local constraints on a heterogeneous metric graph: derive exact compatibility using two-way edge and vertex constraints, not more sweeps or spectral form-factor work. If equal-pressure geometry can be realized, determine whether it requires explicitly programmed junction calibration rather than emergent law. No prior project or schedule changes. No independent audit/CI/lab validation of this note.