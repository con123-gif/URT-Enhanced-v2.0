# Exact Schur polar-shift height: weighted Smith spectrum
28 November 2026. Human algebraic theorem, exact finite model tests; not a compact Lean replay, not an evaluation of native CM jets, not RH closure. Native pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207. Continues e7b340a0db30637e75540e47a4ecc6f439dc8710 and 30687c8d4b702731e519be724813513170a770b9. Credit the native authors and classical Schur/Smith theory for the input identities; no novelty or priority claim.

## 1. Exact source and arithmetic setting
Compact Lib/GLn/SchurModule/SchurMatrix.lean blob 8c91b4b7888c99e604df5fa2dd38a130b4fea7bb: sum_schur_smul_nablaBasis, coord_mem_of_coeff_mem, schur_map, schur_mul_left/right, schur_apply_eq_prod. Lib/General/Algebra/ZerosCostDegree.lean defines FitsRanks (n<=n', kappa(h)=0 for n<h<n'), schurDetExp (=kappa(n) when n<n'), tableauPoly, nablaBasis, highest polynomial. Lib/Weil/CompactLift/BranchingPeriod.lean blob 9ed09fe6527b822004076503163d1a9cb8859d91: schurCoeffPoly, dotProduct_schurJet_mulVec, schurJet_jetSeries_eq_smul. Native endKernel/endWeightData in GridMove.lean c1cb8b1e2cf780d03ae869204320c3f25573cc02 satisfy IsLiftWeight (hence FitsRanks), and unscaled c=1. At each place tau let kappa_tau(k) be the number of columns of height k; W=sum_tau sum_(1<=k<n') k*kappa_tau(k), including height n when n<n'. By FitsRanks all contributing k<=n. Work over C_p, valuation v(p)=1, O its ring. All polynomials in this note have finitely many coefficients. Define Gauss valuation v_G(P)=min v(coeff(P)) and v_G(0)=+infty; product is additive (normalize by a coefficient of minimum valuation and reduce nonzero polynomials over residue field).

## 2. One shifted minor: exact coefficient spectrum
For fixed matrix Lambda (n' by n), write Z for independent matrix variables. For any k-submatrix, Laplace/multilinearity expansion of det((Z+Lambda)_(I,J)) has coefficients either zero or signed minors of Lambda: choose l rows/columns from which the entries of Lambda are taken, and a bijection for the remaining k-l variables. The coefficient of that specific monomial is the signed complementary l-minor; l=0 gives coefficient ±1. Consequently, taking the minimum over all k-minors and their coefficients,
    min v_G(det((Z+Lambda)_(I,J))) = min_(0<=l<=k) min_(|I0|=|J0|=l) v(det Lambda_(I0,J0)).
Every such l-minor occurs as a complementary coefficient of some k-minor (extend index sets separately), including the empty minor.
Finite pivot elimination over the valuation ring diagonalizes Lambda by left/right invertible O-matrices: choose least-valuation nonzero pivot, ratios to it integral, clear its row/column, continue; no discreteness of valuation required. Let e_1<=...<=e_n be valuations of the diagonal entries, +infty for zeros. Cauchy-Binet in both directions with integral inverse matrices shows minimum l-minor valuation is sum of l smallest e_i. Hence the above minimum is
    -sum_(i=1)^k d_i, d_i=max(0,-e_i), d_1>=...>=d_n>=0.
No full-rank assumption. This identity is for the maximum Gauss norm over minors, not all minors separately.

## 3. Exact Schur matrix shift cost (not only an upper bound)
Define
    C(Lambda)=sum_tau sum_(k=1)^n kappa_tau(k) sum_(i=1)^k d_(tau,i)
             =sum_tau sum_(i=1)^n lambda_(tau,i) d_(tau,i),
    lambda_(tau,i)=sum_(k>=i, k<n') kappa_tau(k).
For the whole native Schur matrix polynomial S_kappa(Z+Lambda), the smallest Gauss valuation among all entries is EXACTLY -C(Lambda).

Upper bound on norm: expand b'_I((Z+Lambda)Y) using the actual native sum_schur_smul_nablaBasis. Each target basis polynomial is a product of column minors. Cauchy-Binet (or rowSubst_minor) expands every minor of (Z+Lambda)Y as a sum of shifted k-minors times integral minors of Y. Thus all its polynomial coefficients in Z,Y have valuation >=-C. The native basis coordinate lemma coord_mem_of_coeff_mem applies coefficientwise in Z, with the additive subgroup {x:v(x)>=-C}, to the expansion in b_J(Y)detPow(Y). It gives the claimed bound for every Schur entry coefficient. FitsRanks and the determinant exponent are retained; no basis-dependent denominators introduced.

Sharpness: by schur_mul_left/right, integral invertible row/column changes induce integral invertible Schur basis matrices and unit determinant factors. They preserve the maximum Gauss norm over entries; substitution of Z by such invertible O-linear changes likewise preserves its Gauss norm. Reduce Lambda to rectangular diagonal. Choose the target highest minor product, i.e. product of the leading k-minors raised to kappa_tau(k). It belongs to the integral span of target nablaBasis by the native standard basis theorem (no need to assume the highest polynomial is one of the chosen basis elements). Expand it under row substitution by Z+Lambda, then evaluate auxiliary square matrices Y_tau at I_n. Each b_J(I_n) is integral and detPow(I_n)=1. The resulting polynomial is exactly product of leading shifted k-minors. Set off-diagonal Z entries to zero: the result is product_(tau,k) product_(i<=k) (Z_(tau,ii)+Lambda_(tau,ii))^kappa_tau(k). Its Gauss valuation is -C by multiplicativity, even if some diagonal entries are zero or integral. Specialization and integral linear combinations cannot decrease Gauss valuation. This proves sharpness for the whole matrix. Handle zero total weight with C=0 and nonzero constant representation. For square ranks equal, use the heights strictly below n' as the source does.

## 4. Consequence for the centered CM jets and the actual native obstruction
If Theta=exp(<Lambda,Z>) V, with integral multivariate derivatives of V, then jet_Q(Theta)=jet_(Q(X+Lambda))(V). Apply the preceding Gauss estimate to actual Schur matrix polynomials and integral coordinate vectors A,xi: v(jet_Q(Theta))>=-C(Lambda) (or add the valuations of input vector entries if not integral). This is before the native moving weylGauge factors; do not use it as a complete gauge theorem without reintroducing the changes of basis in mem_raises_of_jet_bound and the coefficient denominators. The polar phase formula from 30687c8d is a class modulo integral coordinates; adding any integral matrix does not change the Gauss norm of S(Z+Lambda), since shifting variables by that matrix is an O-polynomial automorphism with inverse. Equivalently the negative Smith valuation profile is unchanged (the truncated determinantal norms of [I,Lambda] are invariant under adding integral matrices). Thus C is intrinsic to the polar class.

If only r polar Smith values are negative and each is >=-h, then C_tau<=h sum_k kappa_tau(k) min(k,r). In particular rank-one polar class pays h times the number of columns, not h times the number of boxes. If all n polar values equal -h then C_tau=h W_tau: the full degree cost remains. This is an exact obstruction to uniform cancellation by Schur polynomial structure ALONE. It does NOT assert every actual theta jet achieves this bound; the centered V and its sum can cancel.

Actual native IntegralVacuum.lean c34fe7625b03009fbd5954ea00209b425ca603b1 isAdmissibleComb_name uses full primitive Fourier expansion over ALL residue frequency vectors; for a point indicator every coefficient is a nonzero root of unity divided by the cardinality. In the endpoint matrices these include frequencies of full rank modulo the chosen prime. Thus a rank-one or small-negative-rank hypothesis is not supplied by the individual point expansion. Under the previously derived local polar-unit and correlated frame formula (still requiring formalization), the deep nonintegral translation coordinates can have full negative rank. Need a bound on the spectrum of the **coupled Fourier support**, or cancellation of its shifted Schur moments, not rank constraints on the original spatial graph matrices. The native graph constraint is on point data; its Fourier transform need not preserve their rank. Do not equate these ranks. No proof that all frequencies survive the coupled sum, and no claim the current endpoint denominator is optimal. This is a precise route to test coupled rank selection, or to abandon this detour and return to original rank-filling if no saving emerges.

## 5. Exact finite numerical checks
Executed locally in this turn: 48 rectangular cases, p=2,3,5,11, h=1,2,4, dimensions 3x2,3x3,4x2,4x3. Random sorted diagonal valuations in [-h,h] with optional exact zero; random integral unimodular row/column changes. Compute each complementary minor directly using exact Fraction determinants, compare min of all coefficients against the predicted negative Smith sum. 120 exact minor-norm comparisons, 4,632 complementary-minor coefficient checks, zero failures. This checks §2, not the full native Schur basis extraction or CM polar theorem. No runtime or URT superiority claim. Reproduction code below (same executed code except comments):
```python
from itertools import combinations,permutations,product
from fractions import Fraction as F
import random,json
rng=random.Random(20261128)
def val(a,p):
 if not a:return float('inf')
 def v(n):
  n=abs(n);k=0
  while n%p==0:n//=p;k+=1
  return k
 return v(a.numerator)-v(a.denominator)
def det(A):
 n=len(A)
 return sum(((-1)**sum(t[i]>t[j] for i in range(n) for j in range(i+1,n))*prodval(A[i][t[i]] for i in range(n)) for t in permutations(range(n))),F(0))
def prodval(xs):
 a=F(1)
 for x in xs:a*=x
 return a
def minor(A,I,J):return det([[A[i][j] for j in J] for i in I])
def mm(A,B):return [[sum((a*b for a,b in zip(row,col)),F(0)) for col in zip(*B)] for row in A]
def unimod(n):
 A=[[F(i==j) for j in range(n)] for i in range(n)]
 for _ in range(5*n):
  i,j=rng.sample(range(n),2);c=rng.randrange(-3,4)
  A[i]=[x+c*y for x,y in zip(A[i],A[j])]
 return A
checks=0;coeff_checks=0;cases=[]
for p,h,m,n in product((2,3,5,11),(1,2,4),(3,4),(2,3)):
 e=sorted([rng.randint(-h,h) for _ in range(n)])
 if rng.randrange(3)==0:e[-1]=None
 D=[[F(p)**e[i] if i==j and e[i] is not None else F(0) for j in range(n)] for i in range(m)]
 A=mm(mm(unimod(m),D),unimod(n))
 for k in range(1,n+1):
  want=sum(min(0,v) for v in e[:k] if v is not None)
  got=float('inf')
  for I in combinations(range(m),k):
   for J in combinations(range(n),k):
    for l in range(k+1):
     for I0 in combinations(I,l):
      for J0 in combinations(J,l):
       v=val(minor(A,I0,J0),p);got=min(got,v);coeff_checks+=1
  assert got==want,(p,h,m,n,e,k,got,want)
  checks+=1
 cases.append(dict(p=p,h=h,m=m,n=n,exponents=e))
print(json.dumps(dict(cases=len(cases),minor_norm_checks=checks,complementary_minor_checks=coeff_checks,failures=0)))

```

## 6. Next target and scope
The actual coupled Fourier spectrum is the only place remaining in this line of attack where the negative ranks can be reduced or the phases canceled. The exact weighted Smith formula supplies a numerical certificate to assess any candidate support constraint before pursuing new symbolic algebra. Prioritize deriving the transform of the native graph kernel (including the free-line phase) rather than more pointwise estimates. The native full-chain mixed comparator with product Hecke scalar remains independently unproved. No compact Lean replay, no supplier removed, no RH closure.
