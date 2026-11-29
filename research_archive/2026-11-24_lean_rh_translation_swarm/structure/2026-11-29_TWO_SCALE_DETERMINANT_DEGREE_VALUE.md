# One determinant, two scales: exact orbit support and inexpensive prefix

29 November 2026. Human proof of a conditional structural reduction, abstract tests executed; no new native Lean acceptance, no RH closure. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude for upstream proof; classical Gram/Sylvester identities, spectral theorem and trace duality used below. User structural hypothesis guides path selection, not mathematical assumptions. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Manager board 0cd1ccf604110801443deacf5cfdbf34d7039e90 and new exterior note eac6ac36bd9ade50f9c2df733e8a2aaaeda3c3ce consulted; retain current RUN131 and accepted RUN109/RUN119, no duplicate dispatch, no change to schedules. This is a bounded alternative supplier for B, not a new canonical draft.

## 1. The same actual matrix supplies support and the coarse determinant

Pinned New/Filling/FillingTheorem.lean 801448ae9b895babd0d69dc4f7967d86eb006e76 lines 13–43: D.poincare = D.filling_fits.poincareMap.1 composed with D.columnCoords; the actual B map factors through c * ramifyingOp with c nonzero. Use the normalized P from Fits.exists_translate_finrank_comap_le in New/Filling/Moments.lean ec2cb964ede0d5eeae41a077dc6dbfface9c0444 lines 301–348, with the same unitary group rho and central orthogonal R as before. Let V be the normalized column coordinate space, v=dim V>0, W=im R with d=dim W>0. Let U be the columnCoords image of the range of the actual ramifyingOp in V, with its inherited complex inner product, and j:U->V its isometric inclusion. Set B=RPj:U->W; do not change the globally chosen integral short family, q or twist. The nonzero scalars and native identifications preserve the images: im rho(s)B is the actual ramified filling-map image in row coordinates. D.projectedPoincare has the same ranges if ramifyingOp is onto ramifiedColumns; only containment is needed below. Retain exact source coordinates, no unproved isometry of integral norms.

Put
    T = E_s rho(s) B B* rho(s)*,
    M = E_s Q_s, Q_s=orthogonal projector onto im rho(s)B.
The matrix T, unlike M, needs no range projector or inverse Gram. Consider
    D(t)=det(I_d+t(d/v)T).
Since <w,Tw>=E_s ||B* rho(s)* w||², ker T equals the orthogonal complement of the span of all actual ramified images. The spectral theorem therefore gives
    deg D = rank T = dim span_s im rho(s)B.
No cancellation in coefficients, no lower bound on a nonzero eigenvalue is needed for this exact rank. Equivalently, concatenate all translated B into X; T=XX*/|G|. The polynomial is a sum of nonnegative Gram principal minors, the same exterior mechanism as the earlier family note (with different metric/coordinate purpose; no claim T is the arithmetic relative-height operator).

For the direct restricted amplitude bridge retain the original Gram defect ||P*P-I||_1<=e v and bad central trace tr(P*(I-R)P)<=4e v, e=b^-4. The first follows from the native sum of column norms by rank-one expansion (as in e652114c9ad404800caa51918edffb6bd5b0857f). Then
    ||B*B-I_U||_1 <= ||P*RP-I_V||_1 <= 5 e v.
Compression is trace-norm contractive (duality or rank-one expansion), and the middle difference is (P*P-I_V)-P*(I-R)P. If Q projects to im B, SVD gives ||Q-BB*||_1=sum_{lambda_i>0}|1-lambda_i|<=||B*B-I_U||_1; zero singular values contribute only to RHS. Average unitary conjugates:
    ||M-T||_1<=5e v.
No numerical ramification-codimension bound is needed for this particular bridge because T already includes the restriction. The ramifying range/coordinate identities and the two first moments remain necessary. Do not infer row positivity by applying the theorem being replaced: retain d>0 as explicit, or obtain it independently from tr(RPP*)>0 by the original first moments and v>0.

For a>0 and PSD M,T, |logdet(I+aM)-logdet(I+aT)|<=a||M-T||_1 by Jacobi differentiation along the segment and trace duality, as in eac6ac36. Thus log D(1) differs from logdet(I+(d/v)M) by at most 5ed.

## 2. Split exact full-orbit rank from coarse initial selection

Set eta=b^-2 and zeta=1/(4x), with native x>=1, b>=1000, eta<=zeta (i.e. b²>=4x). Instead of asking the one quantitative bound to control both ranks, require only:

    (SUPPORT) deg D >= (1-4eta)d.
    (VALUE)   log D(1) >= d(log 2-zeta/24)
                        = d(log 2-1/(96x)).

Here 5e<=zeta/24 because b²>=4x and b²>=120. Thus VALUE gives logdet(I+(d/v)M)>=d(log 2-zeta/12). Apply the prior proven lower-tail calculus argument 3906578916f587cccba9bd933d24b0e4de60b5d6 with zeta rather than eta. It is valid because M is PSD, tr M<=v, and yields tr[(v/(2d) I-M)_+]<=zeta v/2.

For current span F of deficit r=d-dim F, project P_Fperp. As in earlier note,
    max_s rank(P_Fperp rho(s)B) >= tr(P_Fperp M) >= v(r/d-zeta)/2.
While r>4zeta d, gain g>=3vr/(8d)>0. The potential 5d log(1+r/(zeta d)) decreases by at least 5d*g/(r+zeta d)>v, since r>4zeta d. Thus there exists a prefix set of actual translates with rank >=(1-1/x)d and cost |t_set|v<=5d log(1+4x). The original short maps q*projectedPoincare, using the same spanning S, have range containing those ramified images. Choose a basis from actual prefix generators spanning their full raw span; its rank n meets the prefix guard.

SUPPORT supplies the independent total-rank bound on all ramified images, hence also on all raw projectedPoincare images. Extend the prefix basis by independent images of actual full-orbit generators, using quotient basis selection, to rank N>=(1-4eta)d. The added tail count is k=N-n<=d-n<=d/x. Keep the exact existing local index prefix cost and weighted tail cost (<=kx budget) at their native caller; no claim SUPPORT or VALUE prove those arithmetic suppliers. Same D,q,S, no independent witness substitution. Native sources New/Endgame/ShortAndEnough.lean b99eea0689be372d84362c58272b705e104b6a3a lines 118–178 and New/Endgame/LongForms.lean 9eff36cf003ac398fbd24361e80e95a03d0b0e05. This recovers the current nested prefix/total-rank output, conditional on SUPPORT and VALUE, not the full original IsSpread statement.

Precision comparison: previous unramified RAW bound in eac6ac36 had per-dimension logdet deficit allowance eta/24=1/(24b²). VALUE allows 1/(96x), a factor b²/(4x) larger. This compares requested numerical thresholds, not a theorem that different restricted/unrestricted operators are interchangeable. It is a potentially massive relaxation because native scales include b>=x^(10^12). In the case U=V the matrices coincide. SUPPORT is a separate near-full-rank obligation; quantitative precision has not been eliminated from the entire proof unless a direct algebraic support certificate can be found.

## 3. Exact sector reduction; distinguish algebraic support from metric bound

Use the column Fourier identity already proved in 4cc35babae8b96e3c322db07b44d2ee0d248d2a2, now applied to restricted B. For K(s)=B* rho(s)B and Fourier blocks F_pi=J_pi*J_pi in irreducible sector dimension n_pi, Schur orthogonality and Sylvester give
    D(t)=prod_pi det(I+t(d/(v n_pi)) F_pi)^(n_pi).
Therefore
    deg D=sum_pi n_pi rank(F_pi),
    log D(1)=sum_pi n_pi logdet(I+(d/(v n_pi))F_pi).
This is the same determinant polynomial for both targets. For SUPPORT seek exact nonzero minors or a genuine arithmetic module spanning argument for the sector ranks, without requiring every small positive eigenvalue to be bounded below. Rank of a matrix over an arithmetic field may be bounded below by residue rank at a place if the exact entries have an integral model; no such model for these actual Fourier blocks established here. No irreducibility or multiplicity-free assumption. For VALUE seek a coarse lower estimate from the actual normalized restricted amplitudes; avoid requiring fine b^-2 control. Source identities do not themselves prove either target.

Strict controls: a positive spectrum can have full support and very poor VALUE; conversely a high determinant can miss directions, so neither condition may be dropped. Nor does merely naming a degree prove its lower bound. A direct algebraic support proof may still be as hard as the existing moment; if so retain the original route.

## 4. Executed independent abstract regressions

Local /mnt/data/rh_two_scale_determinant.py SHA256 a7b7c334714044f2b0f2ecb25c1b45a83c399d9deab27d6db8af4dda534f07a9, NumPy 2.3.5 / SymPy 1.14.0, deterministic seed 29112027. Actual output: 96 exact polynomial degree/orbit-rank checks, 96 trace-norm bridge checks and 96 logdet Lipschitz checks (numeric tolerance 1e-9); max bridge excess 1.0658e-14 from floating rounding, max Lipschitz excess 0; two negative controls passed. Real rational frames, not actual admissible D. Strict example t=(1.1,.9,1,1) normalized spectrum for rank-one cyclic distinct-character orbit with squared weights t_i/4, U=V, d=4, v=1, b=1000, x=10 (abstract scales, not a native D): log2-mean log(1+t)=0.0006257825545296081 passes coarse threshold 0.0010416666666666667 but fails old threshold 4.166666666666667e-8, degree full. Negative control 1: t=(1e-12,2-1e-12) has full rank but fails VALUE. Negative control 2: dimension 10000, spectrum zero once and 10000/9999 elsewhere, passes VALUE at same b,x but fails SUPPORT. Reproduction (the exact determinant test uses only classical identities; tests do not prove uniform bounds):

```python
import math, itertools
import numpy as np
import sympy as S
rng=np.random.default_rng(29112027)
z=S.symbols('z'); checks=0; max_gap=0.; max_lip=0.
for d in range(2,6):
 for trial in range(24):
  v=int(rng.integers(1,d+2)); u=int(rng.integers(1,v+1))
  B=S.Matrix(rng.integers(-2,3,(d,u)).tolist())
  if trial%4==0:B[d-1,:]=S.zeros(1,u)
  if trial%2==0:
   G=[S.diag(*e) for e in itertools.product([1,-1],repeat=d)]
  else:
   G=[S.eye(d)[:,[(i+k)%d for i in range(d)]] for k in range(d)]
  C=B*B.T
  independent=B.columnspace()
  E=S.Matrix.hstack(*independent) if independent else S.zeros(d,0)
  Q=E*(E.T*E).inv()*E.T if independent else S.zeros(d)
  T=sum((g*C*g.T for g in G),S.zeros(d))/len(G)
  M=sum((g*Q*g.T for g in G),S.zeros(d))/len(G)
  X=S.Matrix.hstack(*(g*B for g in G))
  pol=(S.eye(d)+z*S.Rational(d,v)*T).det(method='domain-ge')
  assert S.Poly(pol,z).degree()==X.rank()==T.rank()==M.rank()
  def norm1(A):return sum(abs(np.linalg.eigvalsh(np.array(A,dtype=float))))
  bridge=norm1(M-T); gram=norm1(B.T*B-S.eye(u)); assert bridge<=gram+1e-9
  J=lambda A: np.linalg.slogdet(np.eye(d)+d/v*np.array(A,dtype=float))[1]
  assert abs(J(M)-J(T))<=d/v*bridge+1e-9
  max_gap=max(max_gap,bridge-gram);max_lip=max(max_lip,abs(J(M)-J(T))-d/v*bridge)
  checks+=1
b=1000.;x=10.;t=np.array([1.1,.9,1.,1.]);gap=math.log(2)-np.log1p(t).mean()
assert gap<1/(96*x) and gap>1/(24*b*b) and min(t)>0
assert math.log(2)-np.log1p([1e-12,2-1e-12]).mean()>1/(96*x)
d=10000;t=np.r_[0.,np.full(d-1,d/(d-1))]
assert math.log(2)-np.log1p(t).mean()<1/(96*x) and np.count_nonzero(t)<(1-4/b**2)*d
print(checks,max_gap,max_lip,gap)
```

RESUME HERE: seek exact support rank of the actual restricted Fourier blocks, or an integral module argument proving the same weighted sum of sector ranks, independently of singular-value size. Compare against prior rejected full-span inference fadbb9cb and orbit-lattice routes (not assume full span). Work only if an actual native supplier can be avoided; no repeated abstract inequalities. Then test a coarse VALUE proof against existing B3 constraints. No local lean executable, no fresh native replay, no accepted dependency deletion or global proof-completion claim.
