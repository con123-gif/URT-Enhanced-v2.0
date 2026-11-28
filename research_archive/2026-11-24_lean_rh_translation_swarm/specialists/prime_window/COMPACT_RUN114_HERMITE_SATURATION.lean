import New.TwistedHecke.ElementaryDivisors

/-!
# RUN114: saturation by existing Hermite / integral row elimination
28 November 2026. Human local proof, exact rational model tests executed;
three native helper candidates PREPARED, NOT compiled. No global deletion.
Credit Alpöge, Sernau, Claude and collaborators.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0,
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Read mission c894234c49cf82dac100631755fe71fc01127a7b, spine
9740bf583d9b0ea854700851f76b41035b6c0d4b, ledger
ff05be6e277abc5f9b955c52e1577d8712f0a86e, all five URT checkpoints,
AGENTS, protocol, handoff and lane expansion. Latest peer list head
d5976154fc2fb4007e3bfa1e6fe3f9b87755210f: separate A2 jet repair,
reciprocal-height cast repair, weighted tail cancellation and B3 replays.
Do not duplicate these. Original native baseline run 46167991747
freshly retrieved completed/success, head f61768e67e7bc19f2933eb41b292acc62b1e90cd;
live spine now records joined terminal RUN111 46180107827 accepted,
not independently replayed here. Neither receipt validates RUN114.

## Exact caller and dynamic choice
Continue prime RUN113 35e826bd0a7d3fc12694e94350b60a9a2ef5cdff,
TwistingData.of_pairing, ElementaryDivisors.lean lines 33-55,
blob 1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307.
RUN113 has already proved the output-Smith human route and identified
the remaining saturated frame C=F A, LF=1. Do not repeat minor selection.
In the SAME context: O valuation domain, Q,M : J x E, R,beta : E x J,
RQ=1, w nonunit, beta M congruent aI mod aw and the original hn collision
condition. After output Smith and restriction to L={i:q_i does not
divide a}, a!=0, C=(I-QR) M E_L, RC=0, K'C=aI as in RUN113.
Here J denotes the actual product X x (ZMod N -> Monomials (Fin k) n).
The case a=0 and empty L remain handled in RUN113.

Explore: (i) Cramer's rule with all maximal minors (previous route);
(ii) native Hermite, already used by exists_depth_factorization in the
SAME file; (iii) a column-at-a-time row-only proof for the human text.
(ii) has lower verification cost: use the SAME Hermite interface rather
than formalize a new minor minimization. (iii) supplies a short independent
proof of the exact interface. After obtaining split frame, recompute
remaining obligation: no fraction-field inverse is needed for collision
identity or RF=0. Merge these routes only at exact C=FA, LF=1 in the same
context; retain RUN113 minor proof as a fallback if native wrapper fails.

## Human proof: row elimination, no enumeration of minors
Let C be J by l with K'C=aI, a nonzero. Over fraction field C has
independent columns, so l<=J. In fact the native caller already has
an embedding E into J by reducing RQ=1 to the residue field, using
finite-dimensional injectivity/cardinality, and L is a subtype of E.
Fix any column ordering. Start U=V=I and B=C, maintaining B=UC,
UV=VU=I with integral U,V. At step j earlier columns have zeros in
rows j,...,J-1 and an invertible leading triangular block over the
fraction field. Column j must have a nonzero entry in those remaining
rows: otherwise it lies in the fraction-field span of the preceding
j columns (their leading triangular block spans the first j
coordinates), contradicting independence. Choose a nonzero entry in
that column dividing all remaining entries, possible by finite total
divisibility in a valuation ring. Swap its row into position j,
and subtract the integral quotient times row j from each lower row.
These are invertible integral row operations; update U on the left
and V by inverse operations on the right. No column permutations,
uniformizer, discrete valuation or fraction-field denominator
integrality lemma is needed. Recompute the remaining column and
pivot after every successful elimination; no irrevocable static
ordering of pivots. At the end UC=[A;0], where A is upper triangular
with nonzero diagonal (empty l=0 has det 1). Take F=V[:,0:l] and
L0=U[0:l,:]. Then C=FA, L0F=I, det A !=0. This is precisely the
split-frame interface needed by RUN113. For native replay, the
existing isValuationPair_top.hermite in exists_depth_factorization
already gives the same interface using an embedding L into J; the
first candidate below mirrors its syntax, and remains uncompiled.

## Ring-only collision junction
Put B=K'F. From K'C=aI and C=FA obtain BA=aI. Determinants give
det(B)det(A)=a^l, so det(A)!=0 (including l=0). Since
(AB)A=(aI)A, right multiplication by adj(A) and cancellation of the
nonzero scalar det(A) gives AB=aI. Now CK'F=F A B=aF.
Also (RF)A=RC=0, hence right multiplication by B yields a RF=0,
so RF=0. This proves both identities over O itself; avoids field
inverse and Cramer ratios at the collision junction. Retain actual
hn and card_le_finrank_translatesIn, using [Q,F] with block left
inverse [R;L0(I-QR)] exactly as RUN113. The original determinant
witness and index budget are unchanged; all other A1/A2 suppliers
remain live. No claim of a shorter terminal graph before native audit.

## Executed exact regression
Local Python 3 / SymPy 1.14.0, script SHA256
ba650b84740f6f3e6848ebf8cdf6c7d44bc938116079cf1dc8bb9d47a9dec67d.
Actual stdout:
{'cases': 324, 'pivot_checks': 2352, 'row_updates': 893, 'minor_checks': 1512, 'noninteger_frames': 212, 'dependent_rejected': 63}
All assertions completed. These are constructed matrices over Z_(p),
NOT actual Hecke operators. Compare full minor ideal only as independent
small-case oracle; not part of row algorithm. Counts are distinct
operation types, not speedup measurements. No general O(N) discovery
claim. Local lean/lake absent; no new native PASS, rh_scan or rh_prune.
No new CI requested to avoid duplicate cold build; share this module
with theta/kernel/integration for authenticated workspace replay.

PYTHON START
from random import Random
from itertools import combinations
from sympy import Matrix, eye, zeros, Rational, diag
rng=Random(114)
def val(x,p):
    if not x:return float('inf')
    n,d=map(int,Rational(x).as_numer_denom()); n=abs(n);v=0
    while n%p==0:n//=p;v+=1
    while d%p==0:d//=p;v-=1
    return v
def integral(M,p):return all(val(x,p)>=0 for x in M)
def frame(C,p):
    J,l=C.shape; B=C.copy(); U=eye(J); V=eye(J); checks=0; ops=0
    for j in range(l):
        i=min(range(j,J),key=lambda i:val(B[i,j],p));checks+=J-j
        if B[i,j]==0:raise ValueError('dependent columns')
        B.row_swap(j,i);U.row_swap(j,i);V.col_swap(j,i)
        for k in range(j+1,J):
            c=B[k,j]/B[j,j];assert val(c,p)>=0
            if c:
                B[k,:]=B[k,:]-c*B[j,:]; U[k,:]=U[k,:]-c*U[j,:];V[:,j]=V[:,j]+c*V[:,k];ops+=1
    A=B[:l,:]; F=V[:,:l]; L=U[:l,:]
    assert B[l:,:]==zeros(J-l,l) and U*V==eye(J)
    assert integral(F,p) and integral(L,p) and integral(A,p)
    assert C==F*A and L*F==eye(l) and A.det()!=0
    return F,A,L,checks,ops
counts=dict(cases=0,pivot_checks=0,row_updates=0,minor_checks=0,noninteger_frames=0,dependent_rejected=0)
for p in (2,3,5):
    for J in range(1,7):
        for l in range(J+1):
            for _ in range(4):
                U0=eye(J);V0=eye(J)
                for s in range(2*J):
                    if J<2:break
                    i,j=rng.sample(range(J),2);c=Rational(rng.randint(-5,5),next(k for k in (3,5,7) if k%p))
                    U0[i,:]=U0[i,:]+c*U0[j,:];V0[:,j]=V0[:,j]-c*V0[:,i]
                A0=Matrix(l,l,lambda i,j:0 if i>j else p**rng.randrange(4) if i==j else rng.randint(-3,3))
                C=V0[:,:l]*A0; a=A0.det(); K=A0.adjugate()*U0[:l,:] if l else zeros(0,J)
                assert K*C==a*eye(l)
                F,A,L,ck,op=frame(C,p)
                assert C*K*F==a*F and A*K*F==a*eye(l)
                # determinant ideal of C equals det A (minimum over full minors)
                m=[val(C[list(I),:].det(),p) for I in combinations(range(J),l)]
                assert min(m)==val(A.det(),p)
                counts['cases']+=1;counts['pivot_checks']+=ck;counts['row_updates']+=op;counts['minor_checks']+=len(m)
                counts['noninteger_frames']+=any(Rational(x).q!=1 for x in F)
    for J in range(1,7):
        for l in range(1,J+1):
            C=eye(J)[:,:l]; C[:,l-1]=zeros(J,1)
            try:frame(C,p)
            except ValueError:counts['dependent_rejected']+=1
            else:raise AssertionError('dependent accepted')
print(counts)
PYTHON END

RESUME HERE: compile the three exact helpers below in the existing
authenticated workspace, starting with run114_hermite_split and its
embedding argument (compare exists_depth_factorization); then use
run114_integral_collision in RUN113 output-Smith caller. Independent
theta/kernel/integration audit requested. Preserve old ambient Smith
and all graphs until exact original-statement comparison and terminal
constructor-inclusive dependency audit pass. No missing deep supplier
is closed by a prepared helper.
-/

open Matrix

theorem run114_hermite_split
    {O J L : Type*} [CommRing O] [IsDomain O] [ValuationRing O]
    [Fintype J] [Fintype L] [DecidableEq J] [DecidableEq L]
    (i : L ↪ J) (C : Matrix J L O) :
    ∃ (F : Matrix J L O) (A : Matrix L L O) (S : Matrix L J O),
      C = F * A ∧ S * F = 1 := by
  classical
  obtain ⟨U, _, D, _, e, _⟩ := isValuationPair_top.hermite i C
  refine ⟨_, D, U.2.submatrix i id, e, ?_⟩
  simpa [← submatrix_mul] using submatrix_one_embedding i

theorem run114_reverse_scaled_domain
    {O L : Type*} [CommRing O] [IsDomain O] [Fintype L] [DecidableEq L]
    (A B : Matrix L L O) (a : O) (ha : a ≠ 0)
    (hBA : B * A = a • 1) : A * B = a • 1 := by
  have hdet : A.det ≠ 0 := by
    intro h0
    have h := congrArg Matrix.det hBA
    rw [Matrix.det_mul, h0, mul_zero, Matrix.det_smul, Matrix.det_one, mul_one] at h
    exact (pow_ne_zero _ ha) h.symm
  have hh : (A * B) * A = (a • (1 : Matrix L L O)) * A := by
    rw [Matrix.mul_assoc, hBA, Matrix.mul_smul, Matrix.smul_mul, Matrix.mul_one, Matrix.one_mul]
  have hs := congrArg (fun X : Matrix L L O => X * A.adjugate) hh
  rw [Matrix.mul_assoc (A * B) A _, Matrix.mul_assoc (a • (1 : Matrix L L O)) A _,
    Matrix.mul_adjugate, Matrix.mul_smul, Matrix.mul_smul, Matrix.mul_one, Matrix.mul_one] at hs
  ext i j
  exact mul_left_cancel₀ hdet (by simpa only [Matrix.smul_apply, smul_eq_mul] using congrFun₂ hs i j)

theorem run114_integral_collision
    {O J L E : Type*} [CommRing O] [IsDomain O]
    [Fintype J] [Fintype L] [DecidableEq L]
    (C F : Matrix J L O) (A : Matrix L L O) (K : Matrix L J O)
    (R : Matrix E J O) (a : O) (ha : a ≠ 0)
    (hC : C = F * A) (hKC : K * C = a • 1) (hRC : R * C = 0) :
    C * K * F = a • F ∧ R * F = 0 := by
  have hBA : (K * F) * A = a • 1 := by
    rw [Matrix.mul_assoc, ← hC, hKC]
  have hAB := run114_reverse_scaled_domain A (K * F) a ha hBA
  constructor
  · rw [Matrix.mul_assoc, hC, Matrix.mul_assoc, hAB, Matrix.mul_smul, Matrix.mul_one]
  · have h : (R * F) * A = 0 := by rw [Matrix.mul_assoc, ← hC, hRC]
    have hs := congrArg (fun X : Matrix E L O => X * (K * F)) h
    rw [Matrix.mul_assoc, hAB, Matrix.mul_smul, Matrix.mul_one, Matrix.zero_mul] at hs
    ext i j
    exact (mul_eq_zero.mp (by simpa only [Matrix.smul_apply, smul_eq_mul, Matrix.zero_apply] using congrFun₂ hs i j)).resolve_left ha

#print axioms run114_hermite_split
#print axioms run114_reverse_scaled_domain
#print axioms run114_integral_collision
