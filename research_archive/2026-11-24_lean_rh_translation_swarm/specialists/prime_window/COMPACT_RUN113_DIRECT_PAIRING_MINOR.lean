import New.TwistedHecke.ElementaryDivisors

/-!
# RUN113 prime lane: direct output-Smith / saturated-minor pairing
28 November 2026. Complete human proof of a stronger local statement
under EXACT native of_pairing hypotheses; Lean helpers PREPARED, not
compiled; native replacement and terminal audit OPEN. Credit Alpöge,
Sernau, Claude and collaborators. Compact pin
72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0 / Mathlib
56a005855ea17e0b0958f73ec801ae140b0a1679.

Mission c894234c49cf82dac100631755fe71fc01127a7b, spine
9740bf583d9b0ea854700851f76b41035b6c0d4b, ledger
ff05be6e277abc5f9b955c52e1577d8712f0a86e and all five URT
checkpoints read. Latest peer branch commits inspected (head observed
b1a2770ebc4af31bdcc45b21af3db5100acba557); preserve their A2/C
replays. Latest prime checkpoint RUN112 44bfc1870791d8bc54a958d1dcf52a7d423fb2d7.
Actual baseline run 46167991747 retrieved completed/success, head
f61768e67e7bc19f2933eb41b292acc62b1e90cd. Immutable audit from
8cf590a71ded71a5ebd00fbdea29d6fa45c39427, blob
d37774def985d483a16867f2a034044b61da829c: 207825 nodes, 8747620
edges, no missing or nonstandard axioms, no sorryAx/unsafe. No new
native execution this run; local lean/lake absent. Do not transfer
baseline verification to this replacement.

## Native target, exact hypotheses

New/TwistedHecke/ElementaryDivisors.lean lines 33-55, blob
1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307, TwistingData.of_pairing.
O valuation domain, maximal ideal m, E finite, d=#E, ambient finite
J=X x (ZMod N -> Monomials (Fin k) n). Matrices Q,M: J x E;
R,beta: E x J. RQ=I, w nonunit, entrywise beta M-aI in aw O;
native collision premise hn: Qu-Mv=aw F implies all x-sections
of F lie in the exact translatesIn n G m B condition.
Let D0=finrank of the native residue-valued translate space.
Keep the actual card_le_finrank_translatesIn theorem and all its
premises. Target: exists l, d+l<=D0 and
IndexDvd(top, im(beta Q)+z O^E, a^d z^l).
We prove stronger a^(d-l) z^l, with 0<=l<=d and no new hypothesis.

## Dynamic local deductions (not merely a static ordering)

RUN112 used ambient square Smith of (QRM-M)R, selected obstruction
projector, then mixed determinant. Reopened output matrix beta Q,
since this is the actual index target. If a=0, take l=0: d<=D0
by applying hn to u=aw e_j,v=0,F=Q e_j and using RQ=I.
For d>0 the zero square witness has det 0 dividing a^d=0;
for d=0 the index is trivial. No Smith is needed.
Otherwise use one square Smith of beta Q on E (not ambient J).
Take invertible S,T over O with S beta Q T=diag(q).
Replace Q,R,beta,M by QT,T^-1 R,S beta,M S^-1, respectively.
Then RQ=I and beta M-aI is still in aw O entrywise. Collision
premise is unchanged: original coordinates are T u,S^-1 v.
The column span of original Q is unchanged, and multiplying the
index target by S is an integral automorphism. Suppress primes
on transformed matrices below. Bad set L={i:q_i does not divide a};
l=#L. Total divisibility and a!=0 imply q_i=a c_i with c_i in m
for bad i (including q_i=0). Good q_i divides a.
If L empty, determinant of beta Q divides a^d and d<=D0,
so stop without any further factorization. Recomputed live obligation
for nonempty L: construct exactly l collision columns with a common
integral left inverse together with Q. No ambient Smith needed.

## Saturate only the actual bad columns, by one minor

Let E_L be coordinate inclusion of L and E_L^* restriction.
C=(I-QR) M E_L (J x L), K=E_L^* beta (L x J).
Then
    K C = E_L^* beta M E_L - E_L^* diag(q) R M E_L = a H
where H=I+H0, all entries of H0 in m, by the original aw congruence
and bad q_i/a in m. Thus H invertible over O (residue determinant
one). K'=H^-1 K gives K'C=aI. Also RC=0.
Consequently C has full column rank l over fraction field F_O.
Select l rows I for which the nonzero determinant of C_I divides
every l-row minor determinant. Such a minor exists: finite nonempty
set of nonzero determinants, totally ordered by divisibility.
Put A=C_I and F=C A^-1 over F_O. Every entry of F is a ratio of
a row-replacement minor to det A (Cramer's rule); repeated rows give
zero, row permutation only a sign. By choice of A the ratio is in O.
So F is integral, F_I=I_l, and C=F A; no basis for the whole ambient
module, no second Smith, and no assumption of discrete valuation.
RC=0 gives RF=0. From K' F A=aI and invertibility of A over
the fraction field obtain A K' F=aI, hence C K' F=aF.
All resulting identities are in O by injectivity into its fraction
field. This is where the dynamic branch joins the exact native
collision context; it is not an independent rank assumption.

Use the SAME collision premise with the l columns of
    v=-w E_L K'F, u=RMv.
Then Q u-M v=-(I-QR)Mv=w C K' F=aw F, exactly, also if w=0.
Thus all F columns are allowed by hn. Q columns allowed as above.
Let L0 be row selection I. The block matrix [Q,F] has integral
left inverse with rows R and L0(I-QR): RQ=I, RF=0,
L0(I-QR)Q=0, L0(I-QR)F=I. Apply the actual native
card_le_finrank_translatesIn to these columns (all d+l indices).
It proves d+l<=D0, not just fraction-field linear independence.
The obstruction count is now exactly the count of large elementary
divisors of the output beta Q; no claim it is numerically smaller
than every preceding ambient count without a separate comparison.

## One diagonal witness for the actual index

In transformed coordinates take W=diag(q_i for good i, z for bad i).
Every good column lies in im(beta Q), every bad column in z O^E.
Hence W has image in the exact target; equivalently in original
coordinates use S^-1 W, with determinant differing by a unit.
    det W = (product over good i of q_i) z^l | a^(d-l) z^l.
Native IndexDvd.of_det_dvd (New/Core/ModuleIndex.lean lines 68ff,
blob 214cc116f97852925f444db42bfa36cf563af508) gives the stronger
index. Multiply by a^l to get the complete original of_pairing
statement. This proof works even when z=0 or w=0. No separate a|z
or z|a split needed for nonzero a; optional z|a cap of RUN112
remains available. A more precise diagonal witness may choose the
divisibility-minimum of q_i,z in each coordinate, but not needed.

The actual hasType_twisted_hecke caller supplies a=T.w^A and
z=T.p^m, same Q,M,R,beta and collision condition. It can consume
the original statement unchanged after the monotonicity step.
Its separate depth, projector and counting inputs remain live.
This route drops the ambient Smith of (QRM-M)R, the projector
construction and the two-index composition from the candidate
of_pairing BODY, replacing them by the smaller output Smith and
one saturated minor. It does NOT claim those declarations are
absent from full terminal reachability. Exhaustive minor search
can be expensive; valuation-ring pivoting or the existing Hermite
supplier may realize the minor construction efficiently. No
O(N) general discovery/verification claim. Keep RUN111/112 as
alternative branches until exact replay and root audit.

## Executed exact regression (Python 3 + SymPy 1.14.0)
576 contexts, 6048 minors, 2304 diagonal determinant witnesses,
108 empty-bad, 108 all-bad, 333 with zero q, 192 unit a, 117 zero w;
377 frames genuinely not integral over Z but integral over Z_(p).
All assertions passed. Constructed models, not actual native
Hecke operators. Reproduce by extracting the Python section below
into a script. This does not verify the uncompiled Lean helpers.

PYTHON START
from itertools import combinations, product
from random import Random
from sympy import Matrix, eye, zeros, diag, Rational
rng=Random(20261128)
def val(x,p):
    if not x: return float('inf')
    n,d=map(int,Rational(x).as_numer_denom()); n=abs(n); v=0
    while n%p==0:n//=p;v+=1
    while d%p==0:d//=p;v-=1
    return v
def integral(M,p):return all(val(x,p)>=0 for x in M)
def unitmat(n):
    A=eye(n)
    for _ in range(2*n):
        if n<2:break
        i,j=rng.sample(range(n),2);A[i,:]=A[i,:]+rng.choice([-2,-1,1,2])*A[j,:]
    return A
counts={'cases':0,'minor_checks':0,'empty_bad':0,'all_bad':0,'zero_q':0,'unit_a':0,'zero_w':0,'witnesses':0,'nonintegral_over_Z':0}
for p,A,es in product((2,3,5),range(3),product(range(4),repeat=3)):
    d=3;J=6;a=p**A;w=0 if sum(es)%5==0 else p
    q=[0 if e==3 else p**e for e in es];bad=[i for i,x in enumerate(q) if val(x,p)>A];l=len(bad)
    Q=eye(J)[:,:d];R=eye(J)[:d,:];B=zeros(d,J-d);M=zeros(J,d)
    for i in range(d):
        if i in bad:
            j=bad.index(i);t=p**rng.randrange(A+1)*rng.choice([k for k in (1,2,3,5,7) if k%p]);B[i,j]=Rational(a,t);M[d+j,i]=t
        else:M[i,i]=a//q[i]
    beta=Matrix.hstack(diag(*q),B)
    M+=w*a*Matrix(J,d,lambda i,j:rng.randrange(-1,2))
    G=unitmat(J);Q=G*Q;R=R*G.inv();M=G*M;beta=beta*G.inv()
    assert R*Q==eye(d) and beta*Q==diag(*q)
    assert all(val(x,p)>=val(a*w,p) for x in beta*M-a*eye(d))
    C=((eye(J)-Q*R)*M)[:,bad];K=beta[bad,:]
    H=(K*C)/a
    assert integral(H,p) and val(H.det(),p)==0
    minors=[(val(C[list(I),:].det(),p),I) for I in combinations(range(J),l)]
    counts['minor_checks']+=len(minors)
    v,I=min(minors);assert v!=float('inf')
    D=C[list(I),:];F=C*D.inv();Kp=H.inv()*K
    assert integral(F,p) and integral(Kp,p) and F[list(I),:]==eye(l)
    assert R*F==zeros(d,l) and C*Kp*F==a*F
    V=zeros(d,l)
    for j,i in enumerate(bad):V[i,:]=-w*(Kp*F)[j,:]
    U=R*M*V;assert Q*U-M*V==a*w*F
    L=eye(J)[list(I),:]*(eye(J)-Q*R)
    assert Matrix.vstack(R,L)*Matrix.hstack(Q,F)==eye(d+l)
    if any(Rational(x).q!=1 for x in F):counts['nonintegral_over_Z']+=1
    for z in (0,1,p,p**3):
        W=diag(*[z if i in bad else q[i] for i in range(d)])
        assert val(W.det(),p)<=val(a**(d-l)*z**l,p)
        counts['witnesses']+=1
    counts['cases']+=1;counts['empty_bad']+=l==0;counts['all_bad']+=l==d;counts['zero_q']+=0 in q;counts['unit_a']+=A==0;counts['zero_w']+=w==0
print(counts)
PYTHON END

RESUME HERE: formalize the saturated-minor frame step (C=F A with
integral F and left inverse) using the native Hermite supplier or
Cramer's rule, then connect the exact original of_pairing caller
using the output Smith. Reuse shared authenticated workspace;
rh_scan/rh_prune and terminal constructor-inclusive comparison
required before retiring any old body. Ask theta/kernel/integration
lanes for independent audit of the saturated frame and exact
native collision consumer. Original graph and all obligations retained.
-/

open Matrix Finset

theorem run113_reverse_scaled
    {K E : Type*} [CommRing K] [Fintype E] [DecidableEq E]
    (D J L : Matrix E E K) (a : K)
    (hDJ : D * J = 1) (h : L * D = a • 1) :
    D * L = a • 1 := by
  have hL : L = a • J := calc
    L = L * (D * J) := by rw [hDJ, Matrix.mul_one]
    _ = (L * D) * J := by rw [Matrix.mul_assoc]
    _ = a • J := by rw [h, Matrix.smul_mul, Matrix.one_mul]
  rw [hL, Matrix.mul_smul, hDJ]

theorem run113_scaled_frame
    {O I L : Type*} [CommRing O] [Fintype I] [Fintype L]
    [DecidableEq L]
    (C F : Matrix I L O) (A K : Matrix L L O) (a : O)
    (hC : C = F * A) (h : A * K = a • 1) :
    C * K = a • F := by
  rw [hC, Matrix.mul_assoc, h, Matrix.mul_smul, Matrix.mul_one]

theorem run113_collision_difference
    {O I E L : Type*} [CommRing O] [Fintype I] [Fintype E]
    [DecidableEq I]
    (Q M : Matrix I E O) (R : Matrix E I O) (V : Matrix E L O) :
    Q * (R * M * V) - M * V = - ((1 - Q * R) * M * V) := by
  simp [sub_mul, Matrix.mul_assoc]

theorem run113_diagonal_choice_dvd
    {O E : Type*} [CommRing O] [Fintype E] [DecidableEq E]
    (q : E → O) (a z : O) (s : Finset E)
    (hq : ∀ i ∉ s, q i ∣ a) :
    (Matrix.diagonal (fun i => if i ∈ s then z else q i)).det ∣
      (Matrix.diagonal (fun i => if i ∈ s then z else a)).det := by
  rw [Matrix.det_diagonal, Matrix.det_diagonal]
  exact Finset.prod_dvd_prod_of_dvd _ _ fun i _ => by
    by_cases hi : i ∈ s
    · simp [hi]
    · simpa [hi] using hq i hi

#print axioms run113_reverse_scaled
#print axioms run113_scaled_frame
#print axioms run113_collision_difference
#print axioms run113_diagonal_choice_dvd
