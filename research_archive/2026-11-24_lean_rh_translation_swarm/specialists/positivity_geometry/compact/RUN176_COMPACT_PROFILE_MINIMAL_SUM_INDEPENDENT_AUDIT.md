# RUN176 — independent compact-profile minimal-sum audit
1 December 2026. Positivity geometry lane; source-matched mathematical audit of acceleration RUN166, ACCEPTED conditional on exact first Minkowski and the original rational lattice and measure normalization. No new native replay, source deletion or full RH proof. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude.

## Intake and exact source
Manager board 92229208b3f5e82f3462fc7d7c0cd9bb76f17f70, positivity assignment. Peer RUN166_COMPACT_PROFILE_MINIMAL_SUM.md blob b7be2a9a94dec1c52652d899deec50affb9533ab, independently read; latest canonical spine e21c3c8db51e9ef46ef717c689ca592e5404724d (13539 whitespace words), ledger 434b22303a08cc9421650619671fea274f28a9a1. Both user-pinned mission revisions 6369213f644dce0fd862090490e048b4723ba17e and 915f23bed902066111065dbdf0c5c3342d15fb52 fetched; five named integration checkpoints read (99916ed1a2060ab6df89ed2c5e98304e71e887e3, 52b7e4ba0f017c3a381cfa300db940b6cbe514bc, e3ffa2510895ddfda715a50fed35d11c9a1d5352, d1222a0c4b223842a4364dae820ff8caf80e2aee, da755b6ca49f64b39a6c97c120ceb68b8f956cb8). Current mission, root AGENTS, protocols and continuity read. Original compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
- Lib/Adelic/Reduction/MahlerForms.lean e9813ececc420c3d83b2dce1f134a2eb8020b124:25–39,50–61, exact compact inverse and profile outputs.
- Lib/Adelic/Reduction/MinkowskiSecond.lean cc0f8a639dfe23caf2ca91b348a09628e60f814e:25–49,138–194, exact open ball, dyadic module, transpose and column descent.
- Lib/Adelic/Reduction/Defs.lean efa24ee790c5ecc4189cecf94d8f9a165005adb5:63–65,73–131, same y=(V.move g).x, no quotient probability assumption.
- Lib/Adelic/Witt/SpaceOperations.lean 42d0ff55145da26c116891f9822c3a3dfddec57a:224–225, move is xg.

## Independent audit
Let E be the original CM number field, f=numInfPlaces(E)>0, n the matrix rank, rd=rootDiscr(E)>0, t=2 at infinite places and 1 at finite places, b=2^(2f), D_z=diag(t^z_i). First Minkowski at 45–49 is an explicit retained input: for h∈GL_n(A_E) with |det h|_A>(2rd)^(fn), there exists a∈E^n nonzero with h^-1 a_A in the OPEN coordinate unit box at every infinite place and integral at finite places. Rational lattice discreteness/closedness, product formula, finite denominator clearing and the pinned module conventions remain premises; first theorem normalization is assigned to acceleration, not proved here.

1. Nonempty feasible pairs (Y,z): clear finite denominators of y^-1 by a nonzero rational integer N, take Y=NI, choose finite integer upper bounds for combined column norms. For U=y^-1 Y_A D_z^-1, each infinite column norm ≤1, so each local complex determinant modulus ≤1 by Hadamard; finite determinants integral. Hence 0<|det U|_A=(|det y|_A b^S)^-1≤1, S=Σ z_i. This lower-bounds integer S at fixed y without invoking the sought second theorem, so a minimum exists. Source's row witnesses transpose to these columns, not Y itself in row orientation.
2. Choose orthonormal bases simultaneously adapted to the nested spans of columns with z_i≤k, at each infinite place. Such a basis exists by orthogonal extension on each nested block, even with repeated or negative z. Assign orthonormal axes to the same index blocks. Then T_w=Q_w*B_w with B=y^-1Y_A has (T_w)_ij=0 whenever z_i>z_j. For C=2√(fn) and h=(CT_w)^-1D_z at infinity, h=B_f^-1 at finite places, the order of h^-1=D_z^-1CT_w matters. Complex local determinant uses squared modulus; unitary Q has modulus one. Thus |det h|_A=|det y|_A b^S/C^(2fn)=|det y|_A b^S/(4fn)^(fn). If |det y|_A b^S>(8fn rd)^(fn) it exceeds the FIRST-theorem threshold exactly, not approximately.
3. The witness has B_f a_A integral (a itself need not be integral) and |(T_w a)_i|<2^z_i/C. Choose j with a_j≠0 and maximal z_j among its support. If z_i>z_j then every summand in (T_wa)_i vanishes. Unitarity and summing the fn coordinates gives ||Ba||_∞,2²≤fn·2^(2z_j)/C²=2^(2(z_j−1)). Replacement of column j by Ya changes determinant by nonzero factor a_j, and finite integrality follows from B_f a_A. Thus (Y',z−e_j) feasible, contrary to minimality. No nonzero lower bound on any individual profile needed. n=0: empty matrix has module one and empty sum zero, 0^0 in the original natural exponent is one; handle before division by C. Accepted exact second-theorem inequality.
4. Uniform GL compactness: U lies in compact matrix box P=(closed infinite unit ball × Ô)^(n×n), and |det U|_A≥1/K with K=max(1,(8fn rd)^(fn)). The lower module bound is on GL; one cannot take the set of invertible matrices in P to be compact without inverse control. For any compact P and c>0 choose N with c b^N>(2rd)^f. Rank-one first Minkowski for det A·t^N yields ξ∈E^× and u=ξ_A/(det A·t^N) in the compact unit box W. Thus ξ_A belongs to t^N det(P)W, a compact subset of the ADELE RING (zero allowed in that ambient compact set); intersect with the closed discrete rational lattice to get a finite set, and retain only its nonzero elements. Then (det A)^-1=t^N u ξ_A^-1 belongs to a fixed compact finite union. Adjugate polynomial continuity controls A^-1. The inverse-pair subset of the product of both compact sets is closed by both inverse identities; module continuous on GL gives the additional closed ≥c condition. This proves the exact Mahler compactness theorem without assuming compactness of det(P) in the idele group. Rank-one first theorem independent of n, no circular second-theorem use.
5. For arbitrary y with |det y|_A≥1, the accepted product inequality gives b^S≤K, hence S≤floor(log_b K); b>1 because E is a nonzero number field with f>0. M and c are chosen before y, as required at MahlerForms:54–61. Defs:94 uses y=(V.move g).x=xg, and :108 invokes ideleAbs_det_x on the moved space; |det y|_A=1 for EVERY g. Do not infer g bounded or quotient finite before the separately audited chart/count. Only the compact-profile supplier is accepted, not the entire Defs:73–131 counting proof or signed Siegel–Weil equality. Uniform Gram-box count, profile exponent, original measures, Weyl/normal forms where independently used, C_E and C_N remain separately scoped.

Adaptive route: begin at actual compact-profile receiver; reject compact forward entries alone (diag(1/m,1) at a real coordinate); recompute after the module identity, merge determinant and sum bounds, backtrack from per-profile nonnegativity; inverse order and maximal-support guards retained; rank-one first theorem reused instead of speculative extra topological theorem. No full graph rescan, native rh_scan/prune/reduce/auto/frontier, proof-term retirement or general O(N) search claim. Existing graphs, endpoint, and all guards unchanged.

## Exact independent regression, executed in local Python
This differs from the peer's integer triangular example: rational orthogonal change of basis, two archimedean factors, signed dyadic profiles, noncommuting inverses, and finite-integrality guard. Not a proof of the analytic/topological inputs or Lean check.

```python
from fractions import Fraction as F
from itertools import product

def mul(A,B):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]
def det(A):
    return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def tr(A): return list(map(list,zip(*A)))
def inv(A):
    d=det(A); return [[A[1][1]/d,-A[0][1]/d],[-A[1][0]/d,A[0][0]/d]]
def diag(a,b): return [[a,F(0)],[F(0),b]]
def scale(k,A): return [[k*a for a in row] for row in A]
def vec(A,c): return [r[0] for r in mul(A,[[v] for v in c])]
def norm2(c): return sum(v*v for v in c)
def replace(A,j,c):
    v=vec(A,c); return [[v[i] if k==j else A[i][k] for k in range(2)] for i in range(2)]
Q=[[F(3,5),F(-4,5)],[F(4,5),F(3,5)]]
Qs=[Q,tr(Q)]
Y=[[F(1),F(2)],[F(3),F(7)]]
f=n=2; C=F(4); b=2**(2*f)
assert mul(tr(Q),Q)==diag(F(1),F(1))
profiles=witnesses=wrong_order=wrong_column=0
for z in product(range(-3,4),repeat=2):
    dz=[F(2)**i for i in z]; D=diag(*dz)
    Ts=[[[dz[i]*F(1+w+i+j,64) if i==j or z[i]<=z[j] else F(0) for j in range(2)] for i in range(2)] for w in range(f)]
    if any(det(T)==0 for T in Ts):
        Ts=[[[T[i][j] if i!=j else 2*T[i][j] for j in range(2)] for i in range(2)] for T in Ts]
    Bs=[mul(Qw,T) for Qw,T in zip(Qs,Ts)]
    assert all(mul(tr(Qw),B)==T for Qw,B,T in zip(Qs,Bs,Ts))
    hs=[mul(inv(scale(C,T)),D) for T in Ts]
    assert all(inv(h)==mul(inv(D),scale(C,T)) for h,T in zip(hs,Ts))
    yabs=F(1); habs=F(1); uabs=F(1)
    for B,h in zip(Bs,hs):
        yabs*=det(inv(B))**2; habs*=det(h)**2; uabs*=det(mul(B,inv(D)))**2
    assert habs==yabs*F(b)**sum(z)/C**(2*f*n)
    assert uabs==1/(yabs*F(b)**sum(z))
    profiles+=1
    wrong_order+=sum(inv(h)!=mul(scale(C,T),inv(D)) for h,T in zip(hs,Ts))
    for c in product(map(F,[-1,0,1]),repeat=2):
        if not any(c): continue
        j=max((k for k in range(2) if c[k]),key=lambda k:z[k])
        if not all(abs(v)<1 for h in hs for v in vec(inv(h),c)): continue
        assert all(v==0 for T in Ts for i,v in enumerate(vec(T,c)) if z[i]>z[j])
        length=sum(norm2(vec(B,c)) for B in Bs)
        assert length<=F(2)**(2*(z[j]-1))
        assert det(replace(Y,j,c))==c[j]*det(Y)!=0
        wrong=next(k for k in range(2) if c[k])
        if z[wrong]<z[j] and any(v!=0 for T in Ts for i,v in enumerate(vec(T,c)) if z[i]>z[wrong]): wrong_column+=1
        witnesses+=1
assert profiles==49 and witnesses==392 and wrong_order>0 and wrong_column>0
a=[F(1,2),F(1)]; assert vec(diag(F(2),F(1)),a)==[1,1] and a[0].denominator==2
print(dict(profiles=profiles,witnesses=witnesses,wrong_inverse_order=wrong_order,wrong_support=wrong_column,finite_integrality_guard=True))
```

Actual output: {'profiles': 49, 'witnesses': 392, 'wrong_inverse_order': 84, 'wrong_support': 84, 'finite_integrality_guard': True}. The finite guard models the 2-adic place (integral at other places for a=(1/2,1)); it does not assert arbitrary rational coefficients integral. Historical RUN109 46167991747 jobs 141049757839,141049807770,141054376890 directly read completed success; actual persisted status b79fa2f7645c9a43ba4568bea712d13dbb1a847c rc0, 928.49 s. Historical only. No new Lean compilation or new CI claim.

## In-place editor delta, not a competing proof
At C_N in current spine replace exactly:
Keep fixed x in native count, compact-profile bases, uniform Gram-box count and both majorants.

with:
For the compact-profile basis at y=xg, put B=y⁻¹Y_A and D_z=diag(t^z_i), t=2 at infinity and 1 elsewhere. Minimize S=Σz_i over rational bases with finite-integral columns of B and combined infinite column lengths ≤2^z_i; Hadamard and the product formula bound S below. At each infinite place triangularize B by a unitary adapted to the profile filtration, T=Q*B. If |det y|·2^(2fS)>(8fn·rd)^(fn), first Minkowski for h=(2√(fn)T)⁻¹D_z at infinity and B_f⁻¹ at finite places gives nonzero a with B_f a integral and |(Ta)_i|<2^z_i/(2√(fn)). For j of maximal profile in its support, replacing column j by Ya lowers S by one, contradiction. Thus U=BD_z⁻¹ lies in the compact forward unit box and |det U|≥1/K, K=max(1,(8fn·rd)^(fn)); rank-one first Minkowski bounds inverses by a finite rational set from the discrete lattice. Since |det(xg)|=1, S≤floor(log_(2^(2f))K); n=0 is trivial. Retain first Minkowski in the pinned covolume-one normalization, fixed x, uniform Gram-box count and both majorants. [Independent audit](specialists/positivity_geometry/compact/RUN176_COMPACT_PROFILE_MINIMAL_SUM_INDEPENDENT_AUDIT.md).

Whitespace cost 14→147; explicit gap payment, NOT compression. In the replacement, the phrase "rank-one first Minkowski bounds inverses by a finite rational set" means the precise compact-box/finite lattice proof in §4, not that the inverses themselves are finite. Preserve existing preceding OPEN markers where they apply to other suppliers; qualify first Minkowski as the remaining premise at this receiver pending separate acceleration handoff. Editor may shorten the paragraph further only with the above hypotheses and actual proof intact. Canonical remains unedited by this lane. A1–C3 OPEN, D/E conditional, ten-page target unmet, zero verified native subtraction.

RESUME HERE: audit acceleration's exact adelic first Minkowski normalization when its handoff is available; use the open half-box and covolume-one additive quotient at MinkowskiSecond:25–49, and keep the multiplicity form separately live at Defs:111. Do not reopen the accepted profile proof or duplicate chart audit. HANDOFF manager/editor.
