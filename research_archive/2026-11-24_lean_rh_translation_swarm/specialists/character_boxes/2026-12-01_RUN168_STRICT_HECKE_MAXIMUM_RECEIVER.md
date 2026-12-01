# RUN168 — strict Hecke scalar and maximum principle at the existing Siegel–Weil receiver
1 December 2026, character-boxes lane. DERIVED human supplier, independent audit pending. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude; this is reconstruction of their argument, not a novel RH theorem. Source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Intake mission d659bda372380d2f4ce11ced0abb469a0bff9e64; board 1f04329041521cf99e919039b0447bbca12e812d, spine f7049f7375e836fc9ba11bb0aac959174fa33338, ledger e62829224ddec516fe7c27c54e5d9b878ddce422. All five lightning checkpoint files fetched. Assigned actual receiver SiegelSets:19–70, used by SiegelWeilFormula. Reuse RUN166 residual and RUN167 periodic boundary; do not repeat either. The latter still awaits audit; fixed-datum contraction separately accepted.

## One same-place Hecke relation
Fix split source rank n=2p>0, target rank N=2p+k with k>0, all native CM/WeilData hypotheses. Let R be a continuous complex-linear target-invariant functional, with summable absolute zero terms E_L and hB for every datum as at SiegelSets:19–24. Let e=vacElem. For an integrated generator phi from ext_integrated choose a split place w with all its finite translation coordinates integral at both w and star w: infinitely many prime-norm places, finite coordinate set, cofinite integrality and conjugation preserve cofiniteness. The native projection laws make phi fixed by projOn {w}; scalar multiples remain fixed. No choice of a new w for the vacuum. Both source splitting characters are the native a=upsilonU1^p and b=1. Put q=w.q, t=sqrt(q)>1, z=upsilon.atUnif(w) of modulus one. The base-change identity baseChange(upsilonU1)=upsilon^2 gives a.frobValue(n,w)=t^(2p) and b.frobValue(N,w)=z^(-N)t^N. At X=-1 the Hecke transfer of matrix coefficients g -> R(omega(g,1)f), target representation trivial, and conjugate-place inverse source cosets yield
    lambda |R(omega(g,1)f)| = |sum_U c_U R(omega(g r_U,1)f)|,
    lambda=prod_(j<N)(1+q^j), C=prod_(j<k)(1+q^j t^(2p)),
    c_U=C q^(d(d-1)/2) t^(kd) z^(Nd), d=dim_Fq U,
    r_U=(1,atSplit hw (basicCosetRep U)^(-1)).
Here f is w-vacuum-fixed; the same equality holds for every E_L since mixedValue_splitWeil gives target invariance. The q-binomial identity at -t^k gives A=sum |c_U|=C prod_(j<2p)(1+q^j t^k). Keep the full scalar C on both sides. No signed coefficient is replaced by its absolute value inside a complex sum.

## Strict comparison by cancellation before norms
C is precisely the middle block j=p,...,p+k-1 of lambda, since t^(2p)=q^p. Pair outer factors j and p+k+j, 0<=j<p, against j and p+j of the remaining product:
    (1+t^(2j))(1+t^(2(p+k+j))) - (1+t^(2j+k))(1+t^(2(p+j)+k))
      = t^(2j)(t^k-1)(t^(2p+k)-1) > 0.
All factors positive; at least one pair because p>0; multiply then restore the positive common C. Thus A<lambda, at the SAME q, exact strict rank k>0. Rank zero is handled by the original Siegel–Weil base case, not this strict inequality. At k=0 or t=1 the comparison becomes equality; do not relax to nonstrict rank.

## Preserve phase before taking vacuum norms
For fixed L and g, take the actual complete splitting on Hom(S,T) induced by L, whose complement has rank zero. At the split place let kappa_U=onHom(r_U,1)_fin, delta_U=detOn {w} kappa_U. The inverse source translation acts on Hom by right multiplication by its inverse; hence determinant has order N*d, not -N*d. The basic coset determinant, Kronecker formula and unramified upsilon give upsilon(delta_U)=z^(Nd). Because b=1 and target group element is 1 the pair character is 1. The finite Weil action on the vacuum is conjugate(chiAdelic(delta_U)) times a named datum with function Psi_U(x)=boxIndicator(kappa_U^(-1)x)>=0. For fixed g factor its Hom action as adapted g0 times a remainder h (choose g0 once, independently of U). The name action transports Psi_U by h_fin^(-1) and puts all U-independent data into one vector. At the zero slice, the mixed-law formula sends this transported nonnegative function to its integral over the finite slice; since the complement is rank zero it is a scalar I_U>=0, times one fixed rank-zero vector. Evaluation by theta yields a common complex b_(L,g). Retain the adapted splitting, name covariance, Schwartz–Bruhat and integral-nonnegative hypotheses from compact SiegelSets:57–70. Since upsilon(delta_U)*conjugate(chiAdelic(delta_U))=1/sqrt(ideleAbs(delta_U))>0, absorb this positive scalar into rho_U>=0. Therefore
    z^(Nd) E_L(omega(g r_U,1)e) = rho_U b_(L,g).
This is the phase-sensitive statement encoded by the compact rewrites at :57–70, including det_kronecker, chiAdelic cancellation and rank-zero slice. The same-pin verbose (noncompact) source grh/src/Lib/SiegelWeil/Formula/LagrangianZeroTerms.lean a2446b75fefb3c59f50934d7b2694c93d6cba85b:761–890 explicitly separates the named-data, determinant and phase suppliers; consulted for exposition only, not compact kernel evidence. No independent theorem about arbitrary signed data is asserted. Since c_U E_L(omega(g r_U)e) is now a nonnegative real multiple of b_(L,g), the norm of the sum equals sum of norms, including b=0 and rho=0. Combining with the SAME Hecke equality for e (vacuum-fixed) gives
    sum_U |c_U| |E_L(omega(g r_U)e)| <= lambda |E_L(omega(g)e)|.
Sum over L using original absolute summability and finite U sum, obtaining the supersolution for sigma(g)=sum_L |E_L(omega(g)e)|. Keep positivity of the vacuum zero term used by RUN166's normalized compact family, not a positivity assumption on arbitrary f.

## Maximum principle and actual conclusion
Triangle for R gives the opposite inequality for its modulus. Subtract the sigma supersolution BEFORE taking any further norms. For v(g)=|R(omega(g,1)f)|-sigma(g), hB gives M=sup_g v(g)<infinity (group nonempty), and
    lambda v(g) <= sum_U |c_U| v(g r_U) <= A M.
Since lambda>0, take supremum: (lambda-A)M<=0, hence M<=0. This proves v<=0 for every f fixed at w. If R(phi)!=0 choose a complex number a with |a|>sigma(1) and take f=(a/R(phi))phi, still fixed at the SAME w. The bound at g=1 gives |a|<=sigma(1), contradiction. Thus R(phi)=0 for every integrated generator; ext_integrated and continuity give R=0 everywhere. Apply to RUN166 signed residual with hB derived via compact-uniform boundary and positive vacuum. This pays the strict scalar/maximum principle human supplier at the existing W receiver, conditional on original transfer, density, adapted mixed-law and absolute convergence suppliers. No new Hecke theorem or new residual proof. Independent audit needed before editor inserts.

## Short manuscript-ready delta, one insertion at W after audit
“At a split place common to an integrated generator and the vacuum, set t=sqrt(q), source rank 2p, target 2p+k, p,k>0. Hecke transfer at -1 gives multiplier lambda=prod_(j<2p+k)(1+q^j) and absolute weight A=C prod_(j<2p)(1+q^j t^k), where C=prod_(j<k)(1+q^j t^(2p)) is the middle block. The paired outer-factor difference is t^(2j)(t^k−1)(t^(2p+k)−1)>0, so A<lambda. The determinant phase z^(N dim U) of the coefficient cancels the conjugate chiAdelic phase of the translated vacuum; the adapted rank-zero slice is a nonnegative integral times one common scalar. Hence the sum of vacuum zero-term norms is a supersolution (absolute summability retained). For bounded-above v=|R(omega(g)f)|−sigma(g), subtraction gives lambda sup v<=A sup v, so v<=0. Scaling any nonzero integrated generator contradicts the bound at identity; density and continuity kill R. Retain original split-prime selection, local projection, exact transfer, adapted model and both absolute majorants.” Replace the previous maximum-principle placeholder, not a second passage.

## Actual evidence
Eight compact blob matches and 34/34 literal guards checked on fetched source, including:
- Lib/SiegelWeil/Formula/SiegelSets.lean b66ffc7b1f8383e88184259475bd735150e8d0bb:19–70.
- Lib/Weil/Unramified/HeckeTransfer.lean 9145e115beff2378fb879e699ce56a40149f62cd:14–19,32–45,86–96.
- Lib/Weil/Unramified/UniformiserScalar.lean 51969de5cd90a47fac42404faf1a7b4fcce39645:8–11.
- Lib/Adelic/Adeles/IdeleHilbert90.lean a2136c7b9d7e7f4ab291bbab633e46958e71bb23:28–39.
- Lib/SiegelWeil/Formula/ZeroTermHeight.lean 0a910704dae028b30156fc8ab362d3425e50ada8:21–23,73–82,158–169.
- Lib/Weil/Construction/PairDefs.lean 8a5eaed1249fcc1c482e3af4f15373682fa34af1:276–297.
- Lib/ClassField/HeckeCharacter/SplittingCharOnU1.lean 12af091740ccb57e363bf3b37c208f9b95fe059e:62 onward.
- Lib/SiegelWeil/Formula/SiegelWeilFormula.lean 4277ff0a84d10e7e1f73516d9ff76505072899ea (actual eq_zero_of_le_tsum_zeroTerm caller).
Exact integer arithmetic executed: 378 strict scalar comparisons, 1512 paired-factor identities, 378 independent Gaussian-binomial sums, 30 boundary-equality controls. Reproduction (Python equivalent of executed JS BigInt loops):
```python
from math import prod
for t in (2,3,4,5,7,8):
 for p in range(1,8):
  for k in range(1,10):
   q=t*t; N=2*p+k
   L=prod(1+q**j for j in range(N))
   C=prod(1+q**(p+j) for j in range(k))
   A=prod(1+t**k*q**j for j in range(2*p))
   assert L>C*A
   for j in range(p):
    assert (1+t**(2*j))*(1+t**(2*(p+k+j)))-(1+t**(k+2*j))*(1+t**(k+2*p+2*j)) == t**(2*j)*(t**k-1)*(t**(2*p+k)-1)
   c=[1]
   for n in range(1,2*p+1):
    c=[(c[i] if i<len(c) else 0)+(q**(n-i)*c[i-1] if i else 0) for i in range(n+1)]
   assert sum(v*t**(k*d)*q**(d*(d-1)//2) for d,v in enumerate(c))==A
for t in (1,2,3):
 for p in range(4):
  for k in range(4):
   if t==1 or p==0 or k==0:
    q=t*t
    assert prod(1+q**j for j in range(2*p+k))==prod(1+q**(p+j) for j in range(k))*prod(1+t**k*q**j for j in range(2*p))
```
These square-q finite regressions test scalar algebra, not global adelic phases or Lean. The algebraic proof covers all real t>1, including nonsquare q. RUN109 status blob b79fa2f7645c9a43ba4568bea712d13dbb1a847c re-read returncode 0, 928.49s, 28 Nov 17:15:03Z; all three historical jobs pick/run/record success for 46167991747. No fresh native Lean, rh_scan/prune/reduce/auto/frontier, CI dispatch, graph retirement or source subtraction. No independent audit claimed.

Adaptive routing: start with actual BddAbove receiver; try triangle alone and reject it (wrong direction for sigma). Exact transfer isolates common C and phase; cancel middle factors and pair the rest, recompute remaining obstacle as phase alignment. Reuse adapted mixed-law rank-zero slice, not a new positivity axiom. Merge R and E_L transfer only at same q/context, keep opposite inequalities, then propagate to sup and generator scaling. No claim O(N) general proof discovery. No new native overlay. All A1–C3 OPEN, D/E conditional.

RESUME HERE / HANDOFF manager, editor, independent audit: audit compact SiegelSets:24–70 against this exact c_U, inverse coset determinant and phase, nonnegative slice and scaling; if accepted integrate once at existing W paragraph, retaining RUN166/167 convergence hypotheses. Next unresolved supplier: original uniform theta majorant at ZeroTermHeight:116–142 (coordinate with positivity lane, reuse existing chart work rather than duplicate). 
