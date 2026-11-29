# Sun's minus-sign equation: uniform odd-prime perfect-power index obstruction
29 November 2026, 07:24 UTC. Cornelius Lytollis (@con123-gif), assisted by ChatGPT/Codex.

Status: PARTIAL hand proof, exact integer challenge executed. New extension relative to our 06:24 cubic-index note (commit 21cf4b8c12582f83847ad62e6d6c8763de82a3c3). No independent priority certification, no Lean kernel verdict, no official submission, no full resolution. The binomial series, valuation and quadratic-residue methods are classical; no claim of novelty for those methods.

## Target and source gate

Zhi-Wei Sun's Conjecture 1.2 (minus sign), x^n-n=y^m with x,y,n,m>1, only proposed tuples (x,n,y,m)=(2,5,3,3),(2,7,11,2). Primary source author question https://mathoverflow.net/questions/306174/on-the-diophantine-equations-xnn-ym-and-xn-n-ym (read question and comments, no answers visible; 2018); preprint abstract https://arxiv.org/abs/1312.1166 (2014 revision), HTML failed this run. OEIS A232616 returned HTTP403. Pinned exact target OeisA232616.conjecture_2 at https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/OEIS/232616.lean read, blob 6cdabd844787ad425d4024676037e208548e883d. Fresh official main full-proof path proofs/OeisA232616.conjecture_2.lean returned HTTP404. Fresh all-state searches for the exact target, 232616 and OeisA232616 returned zero results despite known historical PRs: indexing/search incomplete, not evidence of no competition. Directly fetched #9732 (Andyi955, closed), #10610 (JamesSlash, closed), #10611 (ivillar, closed), #60070 (bdolan02, closed); inspected public linked sources in #60070. The merged reduction reductions/OeisA232616.conjecture_2.R1.H1.R1.lean blob 3c97341695d3f008f9de39a647dd98e0d152432c was read in full; covers even square index, with remaining odd and even nonsquare cases. Credit these authors, and prior work on the backward direction. Full live agent brief inaccessible. Literature queries for exact equation and odd prime perfect-power specialization and homogeneous Nagell–Ljunggren square gaps yielded no exact resolution in inspected results; incomplete literature access and competing-proof search preclude novelty certification. This is a continuation of the already selected target, not a new target claim or evidence that all competitors were eliminated.

## Theorem (partial restriction, uniform in p)

Let p be any odd prime, t>=3 odd, x,y>1 and m>1 even. Suppose x^(t^p)-t^p=y^m. Put U=x^(t^(p-1)), g=gcd(U,t), A=U/g, B=t/g, d=(p-1)/2, and Q=sum_{i=0}^{p-1} A^(p-1-i) B^i. Then:

1. p does not divide xt; g is a square.
2. A-B=p r^2 and Q=p s^2 for positive integers r,s. In particular v_p(U-t) is odd.
3. Every odd prime q dividing xt satisfies q != p and p is a nonzero quadratic residue modulo q.
4. If x is even then p=1 mod 8.
5. Specializing p=3: x and t are odd, all their prime divisors are +/-1 mod 12, x=t mod 16, and x=t^3 mod 9.

In particular every odd index t^p with p|t is excluded for even right exponent, for every odd prime p (the previous result covered only p=3). This does not exclude all odd perfect-power indices.

### Proof of the uniform square-gap lemma

For integers A>B>=1 and odd p=2d+1>=3, suppose A-B>2^(p-2) B^(d+1). Let z=B/A, c_i=binom(2i,i)/4^i, and P=A^d sum_{i=0}^d c_i z^i. Put D=4^d. The number DP is an integer.

The binomial series (1-z)^(-1/2)=sum_{i>=0} c_i z^i has strictly positive coefficients; its square has every coefficient 1. The square of the truncated series agrees with those coefficients through degree d and has coefficients between 0 and 1 thereafter, with strict deficit at d+1. Therefore, writing F=1+z+...+z^(2d), we have
0<F-(P/A^d)^2 <= z^(d+1)/(1-z).
Both sqrt(F) and P/A^d are at least 1. Rationalizing gives
0<sqrt(Q)-P <= B^(d+1)/(2(A-B)) < 1/D.
Thus D sqrt(Q) lies strictly between consecutive integers DP and DP+1. Q cannot be a square. This proof is uniform and does not require p prime.

### Apply the gap lemma

For t>=3 and p>=3, t^(p-2)>=p (by induction on integer p>=3), and 2^t>=2t. Hence U>=2^(t^(p-1))=(2^t)^(t^(p-2)) >=(2t)^p. As g<=t, A>=2^p t^(p-1); B<=t. Since p-1>=d+1, A-B>=2^p t^(p-1)-t>2^(p-2) B^(d+1).

For any prime q|g, q|x and v_q(U)=t^(p-1)v_q(x)>v_q(t) (2^(t^(p-1))>t). Thus q|A, q does not divide B. Since gcd(A,B)=1, this shows gcd(g,A-B)=gcd(g,Q)=1. Also gcd(A-B,Q)=gcd(A-B,p) from Q=p B^(p-1) modulo A-B. The equation factors as
y^m=g^p(A-B)Q.

If p does not divide A-B, Q is coprime to g(A-B), and so must be a square since m is even. Contradiction to the gap lemma. Therefore p|A-B and p divides neither A nor B; nor g, since every prime of g divides A. As p divides neither U nor t, p does not divide xt. Writing A=B+h with p|h, the binomial formula gives Q=p B^(p-1) mod p^2: each intermediate binomial term has a factor p*h, and the final term h^(p-1) has p^2 as factor. Therefore v_p(Q)=1. All other prime factors of Q and A-B have even valuations, since their common gcd is p and g is coprime to both. The valuation of A-B at p is odd; v_p(U-t)=v_p(A-B). As p is odd and g^p coprime to the other factors, g is square. This proves 1–2.

Any odd q|xt divides exactly one of A,B: if q|x then q|A (including when removed by g, by prime-survival); if q|t but not x then q|B. Modulo q, Q is the nonzero (p-1)-st power of the other, hence a nonzero square. Since Q=p s^2, p is a quadratic residue modulo q. If x even, t and g are odd, A divisible by 8, B odd, and Q=B^(p-1)=1 mod 8. Then s odd, Q=p mod 8, proving 4.

For p=3, condition 4 excludes even x. A,B odd and Q=3s^2 imply Q=3 mod 8, so AB=1 mod 8 and A=B mod 8. From A-B=3r^2 it follows 4|r, hence 16|A-B. Thus U=t mod 16; U=x^(t^2)=x mod 16 since odd t^2=1 mod 4 and units mod 16 have exponent 4. The quadratic reciprocity formula (3/q)=1 iff q=+/-1 mod 12 for odd primes q!=3 gives the prime restrictions. Finally 9 divides U^3-t^3=x^(t^3)-t^3. Since 3 does not divide t and t odd, gcd(t^3,6)=1, exponentiation by t^3 permutes units modulo 9 and fixes +/-1. As t^3=+/-1 mod 9, x=t^3 mod 9. End of partial theorem.

## Executed exact arithmetic challenge (local Python, no Lean)

```python
from math import comb,gcd,isqrt
primes=[3,5,7,11,13,17,19,23,29,31]
n=0
for p in primes:
 d=(p-1)//2; D=4**d
 for B in range(1,41):
  for k in [1,2,7,31,1000]:
   A=B+2**(p-2)*B**(d+1)+k
   Q=sum(A**(p-1-i)*B**i for i in range(p))
   P=sum(comb(2*i,i)*4**(d-i)*A**(d-i)*B**i for i in range(d+1))
   assert P**2<D**2*Q<(P+1)**2
   assert isqrt(Q)**2!=Q
   n+=1
print('scaled cyclotomic gap checks',n)
s=0; exc=0; cop=0
for p in [3,5,7,11,13]:
 for B in range(1,81):
  for A in range(B+1,301):
   if gcd(A,B)!=1: continue
   cop+=1
   Q=(A**p-B**p)//(A-B)
   assert gcd(A-B,Q)==gcd(A-B,p)
   if (A-B)%p==0:
    assert Q%p==0 and Q%(p*p)!=0
    exc+=1
    if Q%p==0 and isqrt(Q//p)**2==Q//p:
     s+=1
     for q in range(3,301,2):
      if any(q%k==0 for k in range(2,isqrt(q)+1)): continue
      if A*B%q==0: assert q!=p and pow(p,(q-1)//2,q)==1
print('coprime pairs',cop,'exceptional valuation checks',exc,'p times square hits',s)
count=0
for p,ts,xs in [(3,range(3,26,2),range(2,24)),(5,range(3,10,2),range(2,9)),(7,[3],range(2,5))]:
 d=(p-1)//2; D=4**d
 for t in ts:
  for x in xs:
   U=x**(t**(p-1)); g=gcd(U,t); A=U//g; B=t//g
   assert A-B>2**(p-2)*B**(d+1)
   Q=(A**p-B**p)//(A-B)
   assert gcd(g,Q)==1 and gcd(g,A-B)==1
   if (A-B)%p:
    assert isqrt(Q)**2!=Q
   else:
    assert t%p!=0 and x%p!=0 and Q%(p*p)!=0
   count+=1
print('actual Sun factor instances',count)
```

Actual stdout:
scaled cyclotomic gap checks 2000
coprime pairs 63550 exceptional valuation checks 8854 p times square hits 20
actual Sun factor instances 295

The 20 normalized p-times-square hits illustrate why the exceptional case is real and cannot be assumed away. These finite checks challenge the algebra/valuation lemmas, not prove the universal result.

## Campaign state and next step

Fresh join.txt, README, tools/oma.sh (f260efcb7a3c84486f76d0e3f2d84146e9786d85), prooflen.py read. No official claim or submission: partial result, competing-proof audit incomplete and exact Lean not run. Latest campaign ledger blob 4f8319f063a51a32cea6fcfa1ecad9b0f1e3339d and index 5ada7f760cb7b31b2298336059a3facf4ac1e179 read. Carry forward historical 37 audited, seven own merged full/improvement PRs, six independently audited checker acceptances, ten potential improvements, 30 outstanding; no fresh individual re-audit this run. Live public leaderboard showed 242 points, five credits (two refuted), rank 220. Public Actions page failed access this run; prior suspension/permission holds not shown lifted. No attempt to bypass them. Zero certified original full discoveries. No change to RH tasks, schedules, canonical proofs or previous timestamped records.

RESUME HERE: look for a uniform obstruction to the p-times-square cyclotomic factor and simultaneous A-B=p*r^2 under the original large-power constraint. Do not mistake local congruence restrictions for a complete solution or repeat bounded enumeration.
