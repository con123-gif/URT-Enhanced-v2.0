# RUN126 — direct good/bad pairing determinant; restrict the actual projector interface
29 November 2026. Human proof under exact source premises, executed exact finite regression, native replacement NOT compiled. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0. Credit Alpöge, Sernau, Claude and collaborators.

Preflight: read mission c894234c49cf82dac100631755fe71fc01127a7b, spine 7cf933971cff3eb7d48a6923e7741ccce16db415, ledger ff05be6e277abc5f9b955c52e1577d8712f0a86e, five mandatory URT checkpoints (99916ed1,52b7e4ba,e3ffa251,d1222a0c,da755b6c), relevant swarm protocols and AGENTS. RUN125 f443d9f4041de4dbcc4bbde3631881f2d5c69e9e read. Checked peer commits 815cde37 (B4 spread), a51fffc9 (canonical exponent hybrid), 7aa1d82d (paired C caller). Do not duplicate their native replays. Baseline 46167991747 actual status b79fa2f7645c9a43ba4568bea712d13dbb1a847c at state commit 8cf590a71ded71a5ebd00fbdea29d6fa45c39427: pass, exit 0; actual audit-5.json d37774def985d483a16867f2a034044b61da829c: 207825 nodes, 8747620 edges, zero missing, three standard axioms, no nonstandard axioms or sorryAx. No new native run this session.

## Exact local replacement of the pairing determinant construction
Source New/TwistedHecke/ElementaryDivisors.lean blob 1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307, TwistingData.of_pairing and hasType_twisted_hecke. IndexDvd.of_det_dvd in New/Core/ModuleIndex.lean blob 214cc116f97852925f444db42bfa36cf563af508.

Let O be the same valuation domain, F its residue field, Q,M: O^E -> V=O^(X × monomials), R,beta: V -> O^E, RQ=1. Write e=|E|, a,w,z in O, aw nonzero, w nonunit. The actual caller has a=T.w^q for a natural exponent q and w=T.w, hence aw nonzero. Assume beta M=a I+aw W for an integral W. Let S be the residue subspace of V in the original translatesIn condition (same n,G,B); assume precisely the original hn: if Qu-Mv=aw F0 then the residue of F0 lies in S. No assumption on full rank of M or beta Q. We prove that there is l with e+l<=dim_F S and
    IndexDvd (O^E) (im(beta Q)+z O^E) (a^(e-l) z^l).
This strengthens the original a^e z^l witness, without changing downstream statements.

Set C=RM and D=M-QC. Then RD=0. Use a rectangular Smith basis: v_j a basis of O^E and U_j a subset of a basis of V with Dv_j=t_j U_j when t_j nonzero; set t_j=0 for kernel directions. Such a diagonal form exists over any valuation domain: among the finitely many nonzero entries choose one dividing all, move it to the corner, clear its row and column by integral elementary operations, recurse on the smaller matrix. Empty or zero matrix stops. No discreteness or completeness needed.

Call j good if aw divides t_j (including zero), bad otherwise. Put l=#bad. For bad j, t_j is nonzero and divides aw. Since RD=0 and O a domain, RU_j=0. The original hn gives residue(Qe_i) in S by (u,v)=(aw e_i,0), and residue(-U_j) in S by taking v=(aw/t_j)v_j and u=Cv. Indeed Qu-Mv=-Dv=-aw U_j. The e+l vectors Qe_i and U_j (bad) have independent residues: apply residue(R) to a dependence to kill all Q coefficients, then the remaining U_j are a subset of an integral basis. Thus e+l<=dim S, exactly the dimension budget the original caller requires. This avoids the original extra square Smith matrix (QRM-M)R and its subsequent rectangular repair.

For a good j write Dv_j=aw L_j (L_j=0 if t_j=0). From beta M=aI+aw W obtain
    beta Q C v_j = a[v_j+w(Wv_j-beta L_j)].
Define N_j=v_j+w(Wv_j-beta L_j) for good j and N_j=v_j for bad j. Let N be their square column matrix. Its reduction equals the basis matrix of v_j; hence det N is a unit (O local, w nonunit). Now form the single square matrix A whose good columns are beta Q C v_j=a N_j and whose bad columns are z v_j=z N_j. Its image lies in im(beta Q)+z O^E. EXACTLY
    det A = det N * a^(e-l) * z^l.
IndexDvd.of_det_dvd therefore proves the claimed result. Since this product divides a^e z^l after ignoring the unit, the original caller and arithmetic budget are preserved. There is also an immediate alternative z^e via A=z I. When z divides a, use this all-z branch; when a divides z, the good/bad branch is at least as strong. No assertion that either bound is sharp. The nonzero-aw restriction is checked for the actual caller, not silently imposed on every abstract of_pairing call. Empty E gives det=1.

## Dynamic decision and actual caller
Previously zero-index and additive obstructions were rejected in RUN123–125. At the actual positive-index path, compare (i) replace the whole approximate projector, (ii) shorten the pairing determinant under the existing projector, (iii) restrict projector requirements to the actual caller. Route (i) still lacks a new modular construction; (ii) closes under original premises by the exact basis above. Recompute the frontier: (iii) now needs only the same original two tests (congruence beta M=a mod aw and residue defect condition hn), plus the actual inclusion into the physical Hecke image. The native hasType_twisted_hecke defines M using blockDiagonal(u.2), Z, R'^T, and beta using Q'^T, blockDiagonal(u.1), diagonal b; see the exact of_pairing call in pinned ElementaryDivisors.lean. Its hZ' usage tests only Q' basis columns against R' rows and sums over y; its hZ usage tests the block slices of Mv via vec_bijective and the same excessCond as Q. Thus full quantified projector is stronger than the immediate caller tests; all F may be replaced at the first test by the actual finite column pairs, and at the second by the relevant block-slice linear submodules, **if** those restricted assertions are established and transported exactly. The final hρ equivariance remains needed for the equality using hj,j' and hY. Do not remove it or infer the restricted assertions from the determinant lemma. M, beta, Q, R must be kept from one common choice, not mixed across witnesses.

The finite-model regression below tested the abstract witness, not the actual RH matrices or the existence of a shorter projector. Source dependency remains: hasType_twisted_hecke -> exists_projector, of_pairing, two depth factorizations, two residue dimension estimates and physical inclusion. Proposed replacement affects only of_pairing. No graph cut, native execution, rh_scan/prune/reduce/auto/frontier, or general O(N) proof-discovery claim. The common-q replay remains with integration. This is a substantive local proof and sharpened bound, not a separate RH proof.

## Executed reproducible regression
Python 3, exact integer arithmetic over models of Z_(p). Executed script SHA256 d42ab2b49d9f7877c8c2d86d79563eb0ac3a217fd5d3ebdd01e348123927eb73. Output: {"cases":640,"goodCols":1021,"badCols":579,"minors":15680,"strict":341,"negative":2}. Here strict counts cases where the new witness exponent is smaller than the old witness exponent, not an improvement in the actual native index; all 15680 minors were used as an independent oracle for the finite-model minimal index. Two controls show w nonunit and congruence are essential. A first attempted JS harness had a syntax error, discarded; no result attributed to it. The executed Python is reproduced below.

```python
import random,itertools,json
from fractions import Fraction
rng=random.Random(126)
def I(n): return [[int(i==j) for j in range(n)] for i in range(n)]
def mat(n,m,f): return [[f(i,j) for j in range(m)] for i in range(n)]
def mul(A,B): return mat(len(A),len(B[0]),lambda i,j:sum(x*B[k][j] for k,x in enumerate(A[i])))
def add(A,B): return mat(len(A),len(A[0]),lambda i,j:A[i][j]+B[i][j])
def scale(a,A): return [[a*x for x in r] for r in A]
def basis(n):
 V,W=I(n),I(n)
 if n>1:
  for _ in range(7):
   i,j=rng.sample(range(n),2); t=rng.randint(-3,3); U,Ui=I(n),I(n);U[i][j]=t;Ui[i][j]=-t;V,W=mul(V,U),mul(Ui,W)
 assert mul(V,W)==I(n)
 return V,W
def det(A):
 if not A:return 1
 return sum((-1)**j*x*det([r[:j]+r[j+1:] for r in A[1:]]) for j,x in enumerate(A[0]))
def val(x,p):
 if not x:return float('inf')
 a=0
 while x%p==0:x//=p;a+=1
 return a
cases=goodCols=badCols=minors=strict=negative=0
for p in [2,3,5,7]:
 for n in [1,2,3,4]:
  for it in range(40):
   aa,ww,zz=rng.randrange(5),rng.randint(1,4),rng.randrange(9);a,w,z=p**aa,p**ww,p**zz;aw=a*w
   V,Vi=basis(n);C,Ci=basis(n);U,Ui=basis(n)
   ts=[0 if rng.randrange(5)==0 else p**rng.randrange(10) for _ in range(n)]
   D=mul(mul(U,mat(n,n,lambda i,j:ts[i] if i==j else 0)),Vi)
   B=mat(n,n,lambda i,j:rng.randint(-4,4));W=mat(n,n,lambda i,j:rng.randint(-4,4))
   A=mul(add(add(scale(a,I(n)),scale(aw,W)),scale(-1,mul(B,D))),Ci)
   assert add(mul(A,C),mul(B,D))==add(scale(a,I(n)),scale(aw,W))
   DV,ACV=mul(D,V),mul(mul(A,C),V);good=[t%aw==0 for t in ts];l=good.count(False)
   T=mat(n,n,lambda i,j:ACV[i][j] if good[j] else z*V[i][j]);N=mat(n,n,lambda i,j:ACV[i][j]//a if good[j] else V[i][j])
   for j in range(n):
    if good[j]:
     goodCols+=1
     assert all(ACV[i][j]%a==0 and (N[i][j]-V[i][j])%w==0 for i in range(n))
    else:
     badCols+=1;assert aw%ts[j]==0
     assert all(DV[i][j]*(aw//ts[j])==aw*U[i][j] for i in range(n))
   assert val(det(N),p)==0 and val(det(T),p)==aa*(n-l)+zz*l
   full=[A[i]+scale(z,I(n))[i] for i in range(n)];actual=float('inf')
   for ix in itertools.combinations(range(2*n),n):
    actual=min(actual,val(det([[r[j] for j in ix] for r in full]),p));minors+=1
   assert actual<=min(aa*(n-l)+zz*l,zz*n)
   strict+=aa*l>0;cases+=1
# Q=M=R=1, beta=0, a=2, z=8: w unit, congruence holds, bound fails
assert (-2)%2==0 and val(8,2)>val(2,2);negative+=1
# same w=2, congruence absent, bound fails
assert (-2)%4!=0 and val(8,2)>val(2,2);negative+=1
print(json.dumps(dict(cases=cases,goodCols=goodCols,badCols=badCols,minors=minors,strict=strict,negative=negative)))
```

## Native handoff
Lean unavailable locally. The native proof can reuse the existing square Smith certificate for D*R if rectangular Smith API is missing, but must explicitly extract a domain basis; alternatively use a finite rectangular diagonalization certificate as above. Keep the original of_pairing type via the stronger determinant divisibility and IndexDvd.of_det_dvd, specializing aw nonzero at actual hasType_twisted_hecke. No sorry or invented native result. RESUME HERE: extract the exact finite pair tests from the actual hasType_twisted_hecke call, and construct the restricted congruence/defect witness using its existing depth factors, testing whether exists_projector can be bypassed without weakening the physical Hecke inclusion. HANDOFF integration, theta, kernel. Independent human RH remains OPEN.
