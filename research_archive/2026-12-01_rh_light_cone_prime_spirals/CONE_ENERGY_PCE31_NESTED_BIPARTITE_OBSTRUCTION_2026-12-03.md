# PCE31 — nested bipartite composition cannot generate a protected frequency hierarchy (2026-12-03)

Preflight: AGENTS 8db0201d, continuity 61459cfd, latest BOARD P-M32 blob f300ec7b, CONE_ENERGY native Hessian 66f5f61a, previous PCE30 commit bffd502efa2084ac4f91d828b2cc093b2bf770a9 read. PCE30 proves an octave for K2,k with independent positive edge weights. PCE29 and earlier inertia-ratio obstruction are prior results, not repeated claims. PCE30's next question was nested bipartite composition; here prove a general invariant-ratio obstruction even on arbitrary fixed connected bipartite topology, then test observable creation/annihilation of the octave by locally joining modules. Board M32 asks protected rotor ratios or retirement; this completes that narrow lane. Prior full transcripts and every historical receipt not recovered; no exhaustive literature priority claim. No Cathedral gate, old project, workflow, other specialist file or schedule changed.

## General theorem: independent edge weights allow at most a single nontrivial protected ratio
Use the PCE-HESSIAN fixed-action Perron minimum of H=-a* A(theta) a+sum P_e²/(2I_e), positive connected weighted bipartite adjacency A at zero flux, positive rotor inertias, a fixed spanning tree, remaining edges rotor ports. In reference hopping J0 and time hbar/J0, clamped wave angular frequencies are g_j=rho-lambda_j, excluding the Perron eigenvalue rho; physical frequencies multiply by J0/hbar. Let B=sqrt(m)c, m reduced Perron gap, c projected phase derivatives, D bare rotor phase stiffness, M inertia matrix. Impedance in squared frequency x is Z(x)=D-x M+B^T(x Id-m²)^(-1)B. Visible lines are precisely nonzero positive semidefinite residues B^T P_a B. The theorem concerns these impedance lines, not free normal-mode poles. Positivity follows from the tree-fixed edge-square energy already derived in PCE-HESSIAN; no new dynamical assumption.

Bipartite spectrum is symmetric about zero. For connected graph, Perron and negative Perron are simple; both rho and -rho are analytic in all positive independent weights. Every interior eigenvalue lies strictly between them. For any fixed graph with at least one edge, let one edge weight tend to 1 and all others tend to zero through strictly positive weights. The limiting adjacency has exactly +1,-1 and N-2 zeros. Hence every interior clamped frequency divided by rho tends to 1; bottom frequency is always 2rho. For two distinct positive clamped frequencies with a constant ratio c>1 throughout the positive parameter space, this limit forces c=2 and the upper frequency must be 2rho. Its partner must be rho, i.e. a zero adjacency eigenvalue.

Stronger local statement, including arbitrary branch selection at crossings: let g_i range over interior gaps (exclude both endpoint eigenvalues). For fixed c>1 define F=product_{i,j}(g_i-c g_j), G=product_j(2rho-c g_j). Empty products equal 1. F,G are analytic on the connected positive edge-weight orthant: the monic polynomial of the interior eigenvalues is obtained by exact division of det(tI-A) by (t-rho)(t+rho); the products are symmetric polynomials in interior roots, with analytic coefficients. If a constant ratio c occurs for any distinct pair at every point of an open subset, then FG vanishes on that subset and thus identically by the real-analytic identity theorem. In the single-dominant-edge limit, F is nonzero, and G is nonzero unless c=2. For c=2, F is not identically zero, so G must vanish identically. This is equivalent to det A=0 throughout the independent-weight domain. Except for accidental interior ratios on a proper analytic zero set, the only possible robust pair is the endpoint 2rho and rho. Thus not even three distinct clamped lines with two constant nontrivial ratios can persist on an open independent-weight domain. Arbitrary port visibility cannot circumvent this necessary condition, since removing invisible lines only removes candidate ratios.

Write A=[0,W;W^T,0]. Generic rank W equals maximum bipartite matching size: any nonzero minor requires a matching, and for a matching of size r the corresponding minor polynomial contains its distinct monomial with coefficient +/-1; positive orthant is open so that polynomial is nonzero generically. In balanced graphs a perfect matching implies no structural zero and hence no robust ratio at all. In unbalanced or matching-deficient graphs structural zero is necessary for an octave, but port visibility remains a separate condition. The theorem applies to each finite graph regardless of nesting depth and locality; it does not establish infinite-volume rigidity, uniform sensitivity lower bounds, or exclude restricted correlated couplings, nonlinear processes, self-organized constraints, or other observables. This is a scoped obstruction, not a general physical no-go.

## Constructive local test: annihilate structural octaves by pairing opposite sublattice imbalance
Each five-site module is K2,3 with two left and three right sites in its local orientation. Within each use tree edges from small vertex 0 to all three large vertices and small vertex 1 to large vertex 0. Other two edges are torque ports. Join a chain of k modules by one fixed bridge between successive modules. All graphs connected with bounded degree (at most five); all links are local on this chain-of-modules graph, with no long-range links. Same orientation: connect small vertex 1 of preceding module to large vertex 0 of next. Opposite orientation: alternate sublattice labels, bridge between the large vertex 0 endpoints. Tree is union of module trees and bridges. Use independently varied local couplings, not hierarchical frequency calibration.

Same orientation has sublattice imbalance k and a matching saturating all 2k small sites (choose internal edges). Hence generic nullity k. Even without full row rank, the right-null subspace has dimension >=k. For v in that subspace, vanishing port overlaps C^T v forces both large chord endpoint entries in each module to vanish, since left entries of v are zero and r>0. The small vertex 0 row of W is untouched by bridges, and its remaining positive coefficient forces the last large entry to vanish. Thus C is injectively observable on the right-null subspace, and the rho² impedance residue has rank >=k (exactly k for generic rank). The 4rho² residue is also nonzero since the sign-flipped Perron vector has nonzero overlap on every chord. Composition increases multiplicity at one line rather than generating new robust ratios.

Opposite orientation for even k: pair modules (1,2),(3,4),...; use each internal pair bridge to match their two large vertex 0 endpoints, then match each remaining pair of large vertices with the two small ones within its module. This is a perfect matching. Thus generic independent positive weights remove the zero eigenvalue and the exact octave. For a two-module pair with rank-two local matrices W1,W2 (2 by 3), the global matrix is
W=[W1, 0; e E_00, W2^T],
where E_00 is the 3 by 3 bridge between large endpoints and e>0 its hopping energy. Laplace expansion gives |det W|=e |det W1[:,1:] det W2[:,1:]| exactly. If local unit right-null vectors u,v have nonzero first entries, the singular zero splits with
s_min(W)=e |u_0 v_0|+O(e²)
as e down to zero. Proof: degenerate first-order projection of symmetric adjacency onto the two isolated zero modes has off-diagonal e u_0 v_0 and zero diagonal, other eigenvalues separated from zero for fixed local full rank. Thus clamped frequencies near rho become rho±s_min(W), with relative octave ratios 2/(1±s_min/rho). rho is the actual coupled Perron eigenvalue, not a constant or fitted parameter. These are observable split impedance lines in the numerical instances below, not a universal lower bound on residue magnitude. Exceptional singular local minors are allowed; generic rank theorem handles the scope.

Physical prediction: calibrate hopping network, choose a spanning tree of fixed phases and measure reciprocal complex torque/angle response at chord ports. Compare matched local five-site modules with same/opposite orientation of bipartite embeddings, changing only the bridge connections; independently vary bridge energy and rotor inertias. Same orientation gives one common exact octave with multiplicity; opposite paired imbalance generically splits it with independently predicted first-order coefficient. Observe calibrated residues, not merely eigenvalue counts or free resonances. Bounded local graph degree and hopping imply bounded local dynamical rates at the finite chosen scales but not a strict relativistic light cone for continuous-time discrete hopping. No wavefront or continuum propagation claim. Preparing Perron equilibrium, maintaining coherent hopping, resolving weak residues, and finite experimental damping are practical limitations. No laboratory experiment performed.

## Executed local certificate
Local NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/pce31.py, exit 0. 120 graph eigensystems (2,4,6,8 modules, both orientations, 12 seeded independent random and 3 perturbed ordinary power-law profiles each); same orientation 60 visible octave cases, balanced orientation 60 generic no-zero cases. Matching computed independently from adjacency. Maximum absolute normalized octave error 3.552713678800501e-15; smallest sampled zero-sector B singular value 8.805815945649975e-08 (not uniform); balanced normalized central splitting range .00020134812296620372 to .10250906786233323. 90 pair determinant checks, max relative discrepancy 3.552713678800501e-15, max small-bridge linear coefficient relative discrepancy 3.036082609764179e-07 at e=1e-4. 30 dominant-edge controls, max normalized interior eigenvalue 3.4224183463231976e-06. 96 additional split residue checks using two inertias on 24 random balanced models; minimum sampled residue norm .18417650565947094, max scaled extraction discrepancy 5.3493913824050804e-08. These last checks use Schur impedance directly, not independent inversion of the full response; PCE30 previously checked that identity. Floating rank tolerances and near-singular equilibrium occupations mean no rigorous numerical enclosure; exact positivity is analytic, numerical stability assertion allows roundoff. Profile and graph choices are investigator-specified controls, no target data fitted. No CI or empirical validation. This is a rigorous extension of the PCE30 scoped mechanism and numerical falsification of the nested octave-hierarchy idea, not evidence against all physical arithmetic hypotheses.

Executed code:
~~~python
import numpy as np
from scipy.linalg import eigh, svd
from scipy.sparse.csgraph import maximum_bipartite_matching
from scipy.sparse import csr_matrix
rng=np.random.default_rng(20261203)
def graph(k,opposite):
    edges=[];chords=[];L=[];R=[]
    for b in range(k):
        x=5*b;small=[x,x+1];large=[x+2,x+3,x+4]
        l,r=(large,small) if opposite and b%2 else (small,large)
        L+=l;R+=r
        for u in small:
            for v in large:
                if u==x+1 and v!=x+2:chords.append(len(edges))
                edges.append((u,v))
        if b:
            if opposite:edges.append((x-3,x+2))
            else:edges.append((x-4,x+2))
    return np.array(edges),np.array(chords),np.array(L),np.array(R)
def model(k,opp,w):
    edges,ch,L,R=graph(k,opp);n=5*k;u,v=edges.T
    A=np.zeros((n,n));A[u,v]=A[v,u]=w
    lam,Q=eigh(A);rho=lam[-1];r=abs(Q[:,-1])*np.sqrt(n);g=rho-lam[:-1];V=Q[:,:-1]
    C=np.zeros((n,len(ch)));C[u[ch],np.arange(len(ch))]=-np.sqrt(2)*w[ch]*r[v[ch]];C[v[ch],np.arange(len(ch))]=np.sqrt(2)*w[ch]*r[u[ch]]
    B=np.sqrt(g)[:,None]*(V.T@C);D=np.diag(2*w[ch]*r[u[ch]]*r[v[ch]])
    H=np.block([[np.diag(g*g),B],[B.T,D]])
    assert np.min(eigh(H,eigvals_only=True))>-1e-10
    W=A[np.ix_(L,R)];s=svd(W,compute_uv=False);rank=np.sum(s>1e-9*rho);zero=abs(lam[:-1])<1e-9*rho
    assert np.sum(zero)==n-2*rank
    if np.any(zero):
        res=B[zero].T@B[zero]; rr=np.linalg.matrix_rank(B[zero],tol=1e-9)
    else:res=np.zeros((len(ch),len(ch)));rr=0
    return rho,lam,g,B,D,rr,W,s
num=0;maxoct=0;minres=1e99;maxrankerr=0;minsplit=1e99;maxsplit=0;clamped=0
for k in (2,4,6,8):
 for opp in (False,True):
    edges,ch,L,R=graph(k,opp);n=5*k
    adj=np.zeros((n,n));adj[edges[:,0],edges[:,1]]=1;adj+=adj.T
    match=np.sum(maximum_bipartite_matching(csr_matrix(adj[np.ix_(L,R)]),perm_type='column')>=0)
    assert match==(n//2 if opp else 2*k)
    sets=[rng.uniform(.5,1.5,len(edges)) for _ in range(12)]
    sets += [(1+np.arange(len(edges))/len(edges))**(-p)*rng.uniform(.9,1.1,len(edges)) for p in (.5,1,2)]
    for w in sets:
      rho,lam,g,B,D,rr,W,s=model(k,opp,w);assert np.sum(s>1e-9*rho)==match
      maxoct=max(maxoct,abs(g[0]/rho-2));assert np.linalg.norm(B[0])>0
      if not opp:
        z=abs(lam[:-1])<1e-9*rho;assert rr==k;maxoct=max(maxoct,np.max(abs(g[z]/rho-1)));minres=min(minres,np.linalg.svd(B[z],compute_uv=False)[-1]);clamped+=1
      else:
        assert rr==0; split=s[-1]/rho;minsplit=min(minsplit,split);maxsplit=max(maxsplit,split)
      num+=1
print('models',num,'visible octave same orientation',clamped,'max exact frequency relative error',maxoct,'min sampled zero-sector B singular',minres,'balanced normalized splitting range',minsplit,maxsplit)
errdet=0;errlinear=0;maxratio=0;cnt=0
for q in range(30):
  W1=rng.uniform(.5,1.5,(2,3));W2=rng.uniform(.5,1.5,(2,3));u=svd(W1)[2][-1];v=svd(W2)[2][-1];c=abs(u[0]*v[0]);assert c>1e-7
  for e in (1e-2,1e-3,1e-4):
    W=np.zeros((5,5));W[:2,:3]=W1;W[2:,3:]=W2.T;W[2,0]=e
    ss=svd(W,compute_uv=False);pred=e*abs(np.linalg.det(W1[:,1:]))*abs(np.linalg.det(W2[:,1:]));err=abs(abs(np.linalg.det(W))/pred-1);errdet=max(errdet,err);assert err<1e-9
    if e==1e-4:err=abs(ss[-1]/(e*c)-1);errlinear=max(errlinear,err);assert err<1e-4
    cnt+=1
print('bridge det checks',cnt,'max relative det error',errdet,'max small bridge linear relative error',errlinear)
maxlim=0;cnt=0
for k in (2,4,8):
 for opp in (False,True):
  edges,*_=graph(k,opp)
  for j in rng.choice(len(edges),5,replace=False):
   w=rng.uniform(.5,1.5,len(edges))*1e-6;w[j]=1
   A=np.zeros((5*k,5*k));i,l=edges.T;A[i,l]=A[l,i]=w
   ev=eigh(A,eigvals_only=True);rho=ev[-1];err=np.max(abs(ev[1:-1]/rho));maxlim=max(maxlim,err);assert err<1e-5;cnt+=1
print('dominant edge controls',cnt,'maximum normalized interior eigenvalue',maxlim)
minbright=1e99;maxreserr=0;count=0
for k in (2,4,6):
 edges,ch,*_=graph(k,True)
 for i in range(8):
  w=rng.uniform(.5,1.5,len(edges));rho,lam,g,B,D,rr,W,s=model(k,True,w)
  for j in (len(g)//2-1,len(g)//2):
   j0=5*k//2-1;j=j0 if j==len(g)//2-1 else j0+1
   a=g*g;x=a[j];R=np.outer(B[j],B[j]);norm=np.linalg.norm(R);assert norm>1e-16;minbright=min(minbright,norm)
   sep=np.min(abs(np.delete(a,j)-x));h=1e-5*min(1.,sep,x)
   for I in (np.ones(len(ch)),np.geomspace(.1,10,len(ch))):
    M=np.diag(I)
    def Z(t):return D-t*M+B.T@((1/(t-a))[:,None]*B)
    est=h*(Z(x+h)-Z(x-h))/2
    err=np.linalg.norm(est-R)/max(1.,norm);maxreserr=max(maxreserr,err);assert err<1e-5;count+=1
print('split residue checks',count,'min sampled residue norm',minbright,'max scaled residue error',maxreserr)
~~~

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the finite model theorem and control. RETIRED / SUPERSEDED for independently weighted finite bipartite nesting as a source of multiple protected clamped ratios. P1/G1 remain OPEN. RESUME HERE: manager audit analytic continuation of symmetric products and generic rank vs port visibility; retire this finite graph mechanism rather than another parameter sweep. A genuinely distinct next candidate must derive coupling constraints autonomously or leave clamped spectral lines, not impose arithmetic frequencies or repeat manager's fixed background propagation. No broad decisive falsification or new arithmetic-specific fundamental discovery; no notification warranted.
