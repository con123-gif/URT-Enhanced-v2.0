# PS135 — exact multiport topology blindness in conservative cutoff wave networks
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped graph theorem and executed local experiment. P1/G1 remain OPEN.

Continuity: root AGENTS a45bff80, continuity 61459cfd, opening native state 91e1c96f and protocol ca67d897, BOARD M147 eccfdf13, SCATTERING.md 9a87e999 (headings, PS1), PS134 2cb9a05f (commit ad2b9d8d0a32cafb4ce08983d765cd73609b580d) read. PS1 finite nonlattice line phase growth obstruction; PS134 topology-dependent near-threshold admittance for prism and K3,3. The present delta is exact indistinguishability even with multiple coherent ports for nonisomorphic cores, at ALL frequencies, not another low-order coefficient. No full historical transcripts, exhaustive auxiliary records, native log/CI receipt retrieved; directory listing parsing failed. Separate project, no edits to existing files, gates, board, registry, or protected workflows. No literature priority claimed.

## Model, exact prediction, physical limitations
Use PS134 conservative Klein–Gordon graph dynamics with common positive mass m=1/2, wave speed 1, curvature-normalized units; arbitrary common edge length ell (numerics ell=1). Every edge obeys u_tt=u_xx-m²u, continuity and Kirchhoff derivatives at vertices, identical semi-infinite leads at selected distinct vertices P. The energy (1/2) integral of u_t²+u_x²+m²u² across all edges is conserved, including the leads. No prime lengths, zeta amplitudes or fitted parameters. This is an effective wave network with cutoff, not a genuine hyperbolic surface. Real propagating wavenumber k=sqrt(omega²-m²); dimensional version k=sqrt(omega²-omega_c²)/c.

Take rook graph A on Z4², connecting unequal vertices sharing one coordinate, and Shrikhande graph B on Z4², connecting displacements (±1,0),(0,±1),(1,1),(-1,-1). Both are symmetric simple 6-regular graphs, 16 vertices and 48 edges. Direct integer enumeration certifies A²=B²=4I+2J (J all-ones). A has eight four-cliques (rows and columns); B has zero by exhaustive exact enumeration of four-subsets, so these graphs are nonisomorphic. Their adjacency spectra are 6(1),2(6),-2(9): uniform eigenvector eigenvalue 6, orthogonal subspace square 4I, trace zero fixes multiplicities.

Harmonic edge interpolation yields normalized outward derivative matrix Q=(M-6 cos(k ell)I)/sin(k ell), with M=A or B; physical derivative k Q. Let E be the vertex selection matrix for the leads and a,b their incident/reflected amplitudes. Junctions give (Q+iEE^T)u=2iEa, b=E^Tu-a. Thus S=2i E^T(Q+iEE^T)^(-1)E-I wherever nonsingular. For z=6 cos(k ell), away from isolated singularities of Q, the compressed inverse W=E^T Q^(-1) E equals

W=sin(k ell) [(M_PP+zI)/(4-z²) + (1/(6-z)-(6+z)/(4-z²)) J_P/16].

Proof: decompose uniform projector J/16 and orthogonal complement; there M²=4I, so inverse of M-zI is (M+zI)/(4-z²) on the complement. Substitution or Woodbury gives S=2i(I+iW)^(-1)W-I=(iW-I)(I+iW)^(-1). Real symmetric W makes S unitary; all leads have identical flux normalization k omega, so measured amplitudes compare directly. Real singularities are handled by meromorphic continuation of the port matrix, not by declaring every internal eigenmode a scattering pole.

**Exact indistinguishability:** for any matched port sets with equal induced adjacency matrix M_PP, the full complex multiport S is identical as a meromorphic function of k. In particular ALL single-port positions, adjacent or nonadjacent two-port configurations, and every ordered three-port adjacency pattern (all eight occur in both graphs, checked below) are matched, despite different global four-clique topology. No incident pulse or phase measurement confined to a fixed such port set can distinguish them in this ideal linear model. This does NOT assert equality of simultaneous measurements across a fully labeled set of all vertices, or nonlinear response; four-port complete clique placement is unavailable in B. Distinguish port-dark modes: for each adjacency eigenspace of dimension d, at most |P| independent evaluation constraints E^Tu=0, so at least max(0,d-|P|) independent eigenvectors can be invisible at k ell satisfying 6 cos(k ell)=lambda (sin nonzero). They extend harmonically along edges and vanish on leads; Kirchhoff follows from Q u=0. For one port the ranks on the 2 and -2 eigenspaces are exactly 1 by uniform diagonal spectral projector weights 6/16,9/16; hence 5 and 8 independent such dark eigenfunctions respectively. Additional edge Dirichlet modes at sin=0 not counted. Port poles cannot be read off by counting all core eigenmodes.

Further exact restriction: equilateral S is periodic in k with period 2pi/ell, because Q is. Resonance pattern repeats in wavenumber; any genuine isolated pole in the complex k plane repeats by this translation, and finitely many poles per period in a fixed bounded imaginary strip follow from rationality in exp(i k ell). Consequently it cannot have the nonperiodic zeta pole sequence with superlinear positive-height counting as its entire physical wavenumber spectrum. At m>0 periodicity is in k, not exactly omega. No claim about unequal-edge, infinite, nonlinear or arithmetic hyperbolic geometries. This is a precise model-specific obstruction to extracting global topology or an arithmetic law from the common cutoff and few-port linear scattering alone.

## Physical discriminator and executed controls
Construct two conservative equal-length networks with the above topologies, attach identical leads to matching root/triple patterns, calibrate common cutoff and line lengths independently; measure full complex reflection/transmission over a propagating frequency band. Prediction: identical ideal S to all orders in frequency; perturb lengths while holding their total fixed to break the equivalence generically. Separately measure interior response or add more access points to resolve topology. No claim that a specific fabricated device exists or that this is a new physical law. Power-law, golden and seeded random length controls all use the same length multiset and total 48 in both networks; assignment is lexicographic per graph and hence changes placement as well as lengths. Not an invariant topology-only comparison once unequal. No fitting.

Executed container Python NumPy /tmp/ps135.py with OPENBLAS_NUM_THREADS=1. First run failed matching ordered triple patterns because enumeration incorrectly restricted h>j (a labeling-order artifact); fixed to enumerate both orders, not by relaxing tolerance. Final exit 0. Integer graph identity and clique checks passed, 8 ordered triple patterns matched. 33,792 harmonic scattering solves over 128 and 256 samples, four profiles, 11 port configurations, two graphs; plus 20 single-port periodicity checks (10 pairs). Max unitarity Frobenius discrepancy 2.33295557438889e-12; max analytic matrix discrepancy 3.448327291142621e-14. Matched S difference RMS / peak:
128 samples equilateral 1.11638428922e-15 / 1.21431198429e-14; sqrt power 1.17178742153 / 2.51693296759; golden .992021204936 / 2.80005810860; random 1.25477060014 / 3.12570993217.
256 samples equilateral 1.30674826717e-15 / 2.62282406143e-14; sqrt power 1.15549524226 / 2.69870894832; golden .998906919403 / 2.81808806598; random 1.26697587480 / 3.25804194065.
These are aggregate matrix norms across differing port counts, not physical powers. Grid and profiles investigator-selected, one seed, no pole-fitting or zeta comparisons; no independent solver, interval/continuum certification, actual lab measurement or CI. No claim of substantial arithmetic-specific discovery or decisive broad falsification.

Manager audit request: check derivative signs, projector identity and dark-mode scope; use this exact counterexample to avoid inferring unique cyclic topology from threshold or small-port scattering. RESUME HERE: test a topology-sensitive physical observable not reducible to the linear compressed resolvent, e.g. perturbative nonlinear interior response with identical small-port linear S and independently specified local interaction; compare physical conserved energy and higher harmonics, no zeta inputs. Do not duplicate manager radial scale action. No schedule changes.

## Final executed reproduction
~~~python
import numpy as np
from itertools import combinations,product
from collections import Counter
V=list(product(range(4),repeat=2)); n=len(V); I=np.eye(n,dtype=int); J=np.ones((n,n),dtype=int)
D={(1,0),(3,0),(0,1),(0,3),(1,1),(3,3)}
A=np.array([[int(i!=j and (x==a or y==b)) for j,(a,b) in enumerate(V)] for i,(x,y) in enumerate(V)])
B=np.array([[int(((a-x)%4,(b-y)%4) in D) for a,b in V] for x,y in V])
def edges(M): return list(zip(*np.where(np.triu(M,1))))
def clique4(M): return sum(all(M[i,j] for i,j in combinations(s,2)) for s in combinations(range(n),4))
for M in [A,B]:
 assert np.array_equal(M@M,4*I+2*J) and np.all(M.sum(axis=1)==6) and np.array_equal(M,M.T)
 assert np.allclose(np.linalg.eigvalsh(M),[-2]*9+[2]*6+[6])
print('K4 counts',clique4(A),clique4(B)); assert (clique4(A),clique4(B))==(8,0)
sets={}
for M in [A,B]:
 d={}
 for j in range(1,n):
  for h in range(1,n):
   if h==j: continue
   P=[0,j,h]; pat=tuple(M[np.ix_(P,P)][np.triu_indices(3,1)])
   d.setdefault(pat,P)
 sets[id(M)]=d
assert sets[id(A)].keys()==sets[id(B)].keys()
print('matched triple patterns',len(sets[id(A)]))

def scatter(M,l,k,P):
 Q=np.zeros((n,n)); P=np.array(P); E=np.eye(n)[:,P]
 for (i,j),a in zip(edges(M),l):
  s=np.sin(k*a); v=-np.cos(k*a)/s; w=1/s
  Q[i,i]+=v;Q[j,j]+=v;Q[i,j]+=w;Q[j,i]+=w
 U=np.linalg.solve(Q+1j*(E@E.T),2j*E)
 return E.T@U-np.eye(len(P))

def exact(M,k,P):
 z=6*np.cos(k); P=np.array(P); m=len(P)
 G=(M[np.ix_(P,P)]+z*np.eye(m))/(4-z*z)+(1/(6-z)-(6+z)/(4-z*z))*np.ones((m,m))/16
 W=np.sin(k)*G; return 2j*np.linalg.solve(np.eye(m)+1j*W,W)-np.eye(m)

rng=np.random.default_rng(135); phi=(1+np.sqrt(5))/2
profiles=[np.ones(48),np.arange(1,49,dtype=float)**.5,phi**(np.arange(48)/47),rng.uniform(.5,1.5,48)]
profiles=[l*48/sum(l) for l in profiles]
maxe=0; maxu=0; results=[]
for N in [128,256]:
 kgrid=(np.arange(N)+.371)*2.8/N+.08
 for idx,l in enumerate(profiles):
  ds=[]
  for k in kgrid:
   for pa,pb in [([0],[0]),([0,1],[0,1]),([0,6],[0,6])]+[(p,sets[id(B)][pat]) for pat,p in sets[id(A)].items()]:
    assert np.array_equal(A[np.ix_(pa,pa)],B[np.ix_(pb,pb)])
    sa=scatter(A,l,k,pa); sb=scatter(B,l,k,pb)
    ds.append(np.linalg.norm(sa-sb,ord='fro'))
    for M,p,s in [(A,pa,sa),(B,pb,sb)]:
     maxu=max(maxu,np.linalg.norm(s.conj().T@s-np.eye(len(p)),ord='fro'))
     if idx==0: maxe=max(maxe,np.linalg.norm(s-exact(M,k,p),ord='fro'))
  rms=np.sqrt(np.mean(np.square(ds))); peak=max(ds); results.append((N,idx,rms,peak));print(N,idx,rms,peak)
  if idx==0: assert peak<1e-8
  else: assert rms>.1
assert maxu<1e-8 and maxe<1e-8
print('max unitary, analytic error',maxu,maxe,'solves',2*(128+256)*4*(3+len(sets[id(A)])))
for M in [A,B]:
 for k in [.13,.4,.91,1.6,2.7]:
  assert np.max(abs(scatter(M,profiles[0],k,[0])-scatter(M,profiles[0],k+2*np.pi,[0])))<1e-11
~~~
