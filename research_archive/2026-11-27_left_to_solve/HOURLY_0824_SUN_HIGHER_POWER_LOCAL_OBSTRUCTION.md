# Sun's minus-sign equation: higher-power cyclotomic and prime-power local obstructions

2026-11-29, 08 UTC research run. Cornelius Lytollis (@con123-gif), assisted by ChatGPT/Codex.

Status: PARTIAL HAND PROOF; exact arithmetic challenge executed locally; no fresh Lean kernel verdict, no independent novelty certification, no official submission. This extends the 07:24 result (8e27bfa75d00ae471f2f79ef9d6e1269b6698d94) beyond even right exponent and adds a new prime-power local restriction. The general binomial series and elementary valuation arguments are classical.

## Exact target and audit

Sun's minus-sign conjecture, x^n-n=y^m for x,y,n,m>1, only (x,n,y,m)=(2,5,3,3),(2,7,11,2). Read author's complete question and comments https://mathoverflow.net/questions/306174/on-the-diophantine-equations-xnn-ym-and-xn-n-ym; no answer visible. Read https://arxiv.org/abs/1312.1166 (2014 revision), HTML inaccessible. OEIS A232616 returns 403. Pinned exact Lean declaration OeisA232616.conjecture_2 in FormalConjectures/OEIS/232616.lean at 9097e2f90e66d2f6244209cb1c07f7120d17ec53, blob 6cdabd844787ad425d4024676037e208548e883d, fetched. Official main proofs/OeisA232616.conjecture_2.lean returned 404. All-state PR searches for exact declaration, 232616 and OeisA232616 each returned zero despite known historical PRs; search incomplete, not proof of no competition. Direct live metadata: #9732 Andyi955 merged, #10610 JamesSlash merged, #10611 ivillar closed unmerged, #60070 bdolan02 merged. #60070 links the arXiv and pinned statement and those parent/backward-direction PRs; its merged reduction reductions/OeisA232616.conjecture_2.R1.H1.R1.lean blob 3c97341695d3f008f9de39a647dd98e0d152432c read, covers even square index only and leaves odd and even nonsquare cases. Credit those authors for prior reductions. The live brief was inaccessible. Fresh literature search: Bugeaud and Mihailescu (2007) and Chen and Mihailescu (2026, DOI 10.1007/s11401-026-0018-7) study the related inhomogeneous Nagell-Ljunggren equation with second base 1; their accessible abstracts do not resolve this general homogeneous restriction in Sun's equation. A full literature and competing-proof clearance is NOT established; continue this existing research lane provisionally, not a new claim or certified original result.

## Partial theorem

Let p be an odd prime, t>=3 any integer, x,y,m>1, and let k>=2 divide both m and p-1. Suppose x^(t^p)-t^p=y^m. Define e=t^(p-1), U=x^e, g=gcd(U,t), A=U/g, B=t/g, h=A-B, d=(p-1)/k and Q=(A^p-B^p)/(A-B). Then:

1. p does not divide xt. There are positive integers c,r,s with g=c^k, h=p^(k-1)*r^k and Q=p*s^k. In particular v_p(U-t) is congruent to -1 modulo k.
2. For every prime l dividing xt, p is a nonzero k-th power modulo l.
3. More strongly, for every prime l and L>=1 such that l^L divides A or B, p is a unit k-th power modulo l^L.
4. If l is an odd prime dividing gcd(x,k), then v_l(p-1)>=v_l(k)+1. If x is even and k is even, v_2(p-1)>=v_2(k)+2.
5. Therefore no solution in this family is possible if p-1 divides m and gcd(x,p-1)>1. In particular this excludes EVERY even x when p-1 divides m. For example, p=7 and 3|m excludes 3|x (a new odd-right-exponent family), and p=13 and 4|m excludes even x. All t divisible by p are excluded when gcd(m,p-1)>1.

These are exclusions of infinite families, not the full conjecture. The hypothesis t>=3 is explicit; no claim for t=2 here.

## Proof

### General rational root-gap lemma

Let A>B>=1, k>=2, d>=1, P0=kd+1, D=k^d*d!, and Q=sum_{j=0}^{kd} A^(kd-j)B^j. If A-B>D*B^(d+1), then Q is not a k-th power.

Put z=B/A and c_i=prod_{j=0}^{i-1}(1+j*k)/(k^i*i!), with c_0=1. The power series sum c_i z^i=(1-z)^(-1/k) has positive coefficients and its k-th power has coefficients all 1. The k-th power of the truncated polynomial T=sum_{i=0}^d c_i z^i has degree kd; its coefficients through degree d are 1, and all coefficients thereafter are <=1, strictly less at d+1. Thus, with F=sum_{i=0}^{kd}z^i,

0 < F-T^k <= z^(d+1)/(1-z).

Set R=A^d*T. Then D*R is an integer (each k^i*i! divides D). Since both F^(1/k) and T are >=1, factor their k-th power difference; the sum of k products in that factorization is >=k. Hence

0 < Q^(1/k)-R <= B^(d+1)/(k*(A-B)) < 1/D.

If Q were a k-th power, D*Q^(1/k) would be an integer strictly between consecutive integers D*R and D*R+1, impossible.

### Size inequality for the Sun specialization

For p=3, k=2, d=1, D=2. Since 2^t>=2t and t>=3, U>=2^(t^2)>=(2t)^3. As g<=t, A-B>=8t^2-t>2t^2>=D*B^(d+1).

For p>=5, t^(p-2)>=p^2: the base case 3^3>=5^2 and induction 3p^2>=(p+1)^2 prove this even for all integer p>=5. Therefore U>= (2^t)^(t^(p-2)) >= (2t)^(p^2). Now d<= (p-1)/2, D=k^d*d!<=p^(2d)<=p^(p-1)<=2^((p-1)^2), using p<=2^(p-1). Also d+1<=p^2-1. Thus A>=2^(p^2)*t^(p^2-1)>=2D*t^(d+1). Subtract B<=t<D*t^(d+1), to give h>D*B^(d+1). The root-gap lemma applies with P0=p.

### Coprime and valuation reduction

If l|g, then l|x and v_l(U)=e*v_l(x)>v_l(t) (since 2^e>t). Thus l|A, l does not divide B. By gcd(A,B)=1, neither h nor Q is divisible by l. Hence gcd(g,hQ)=1. Furthermore gcd(h,Q)=gcd(h,p), because Q congruent to p*B^(p-1) modulo h and gcd(h,B)=1.

The original equality factors as y^m=g^p*h*Q, a k-th power. If p does not divide h, Q is coprime to g*h, hence itself a k-th power; contradiction to root-gap. So p|h, p does not divide A,B,g, and consequently p does not divide xt. Expanding Q=((B+h)^p-B^p)/h gives Q congruent to p*B^(p-1) modulo p^2: the intermediate terms have a factor p*h, the last term h^(p-1) has a factor p^2. Hence v_p(Q)=1. Every other prime has valuation divisible by k in Q and h because their common gcd is p. Since gcd(p,k)=1, all valuations in g are multiples of k. Also v_p(h)=-1 mod k. This proves (1).

For any prime l|xt, exactly one of A,B is divisible by l, using the prime-survival argument. More generally, if l^L divides one, the other, say C, is a unit modulo l^L and Q congruent to C^(p-1) modulo l^L. Since Q=p*s^k and k divides p-1, s is a unit and p congruent to (C^d/s)^k in the unit group modulo l^L. This proves (2)-(3).

### Prime-power residue obstruction

Suppose l|x and l|k, set a=v_l(k)>=1. If l is odd take L=a+1; for l=2 take L=a+2. We have L<=p because k<=p-1. Also v_l(A)>=e-v_l(t)>=e-(t-1)>=p: indeed t^(p-2)>=p-1 for t>=3,p>=3, so e>=t*(p-1) and e-(t-1)>=t*(p-2)+1>=p. Thus l^L divides A, and (3) gives p congruent to u^k modulo l^L for a unit u.

If l is odd, write k=l^a*b. Since l|p-1, u^k=1 mod l. The map z -> z^(l^a) is the identity in F_l, hence u^b=1 mod l. Iterating the elementary binomial implication w=1 mod l^j => w^l=1 mod l^(j+1) for j>=1 gives u^k=1 mod l^(a+1). Thus v_l(p-1)>=a+1.

If l=2, u is odd and u^2=1 mod 8. Repeated squaring gives u^(2^a)=1 mod 2^(a+2), and raising to b preserves that congruence. Hence v_2(p-1)>=a+2. This proves (4). For k=p-1, (4) contradicts the identity v_l(k)=v_l(p-1) whenever l divides both x and p-1. This proves (5). End of hand proof.

## Executed exact challenge (local Python; no Lean)

The following exact arithmetic program was executed (Python with SymPy only for prime enumeration and factorization). It tests scaled inequalities without floating-point roots, checks normalized valuation/finite residue identities, then independently exhausts all unit residues for the incompatible full-valuation cases.

```python
from math import gcd, factorial, prod
from fractions import Fraction
from sympy import primerange, factorint
ps=list(primerange(3,44))
N=0
for p in ps:
 for k in range(2,p):
  if (p-1)%k: continue
  d=(p-1)//k; D=k**d*factorial(d)
  coeff=[Fraction(prod(1+j*k for j in range(i)),k**i*factorial(i)) for i in range(d+1)]
  for B in range(1,21):
   for j in [1,2,19]:
    A=B+D*B**(d+1)+j
    Q=(A**p-B**p)//(A-B)
    DP=sum(c*D*A**(d-i)*B**i for i,c in enumerate(coeff))
    assert DP.denominator==1; DP=int(DP)
    assert DP**k<D**k*Q<(DP+1)**k
    N+=1
print('exact rational k-th-root gaps:',N)
N=0; roots=0; restrictions=0
for p in list(primerange(3,20)):
 for k in range(2,p):
  if (p-1)%k: continue
  for A in range(2,100):
   for B in range(1,A):
    if gcd(A,B)!=1: continue
    Q=(A**p-B**p)//(A-B)
    assert gcd(A-B,Q)==gcd(A-B,p)
    if (A-B)%p==0:
     assert Q%p==0 and Q%(p*p)!=0
     n=Q//p; lo,hi=0,1<<((n.bit_length()+k-1)//k)
     while hi-lo>1:
      mid=(hi+lo)//2
      if mid**k<=n:lo=mid
      else:hi=mid
     if lo**k==n:
      roots+=1
      for r in factorint(A*B):
       assert r!=p and any(pow(z,k,r)==p%r for z in range(1,r))
       restrictions+=1
    N+=1
print('normalized pair checks:',N,'p-times-power hits:',roots,'residue checks:',restrictions)
N=0; units=0
for p in primerange(3,300):
 for k in range(2,p):
  if (p-1)%k:continue
  for r,a in factorint(k).items():
   if (p-1)%(r**(a+1))==0:continue
   L=a+1+(r==2); M=r**L
   for u in range(1,M):
    if gcd(u,r)==1:
     assert pow(u,k,M)!=p%M
     units+=1
   N+=1
print('prime-power modular obstruction instances:',N,'unit residues tested:',units)
```

Actual stdout:
- exact rational k-th-root gaps: 3600
- normalized pair checks: 69069 p-times-power hits: 9 residue checks: 24
- prime-power modular obstruction instances: 554 unit residues tested: 181602

These are finite checks of proof components, not a proof of the original conjecture. The nine p-times-power hits emphasize that the exceptional factorization cannot be dismissed. No second independent human reviewer or formal checker has run.

## Campaign and next step

Read live join.txt, README, current tools/oma.sh blob f8283d6177212cffbfc610092b5e7b1672855ec0, root AGENTS.md, campaign ledger blob 4f8319f063a51a32cea6fcfa1ecad9b0f1e3339d and index blob 5ada7f760cb7b31b2298336059a3facf4ac1e179. Current official event redirects desk claims to selected Erdos problems without opt-out; no attempt made to obtain or bypass a redirected claim. Actions page inaccessible this run; previous suspension and PR permission denial not shown lifted. No submission, no fresh exact imported-target Lean check, no new accepted proof. Historical ledger counts carried forward, not a fresh reconciliation: 37 archived/audited, 7 historical own merges/submissions, 6 independently audited checker acceptances, 5 aggregate public credits (4 individually established), 10 numerical improvement candidates, 30 outstanding, 0 certified original full discoveries. RH tasks/schedules and original proof files untouched.

RESUME HERE: the full exceptional p-times-k-th-power case survives if x,t are coprime to p and the relevant small primes. Look for a global restriction on h=p^(k-1)*r^k and Q=p*s^k using the original exponential form A=x^e/g; alternatively choose a different unresolved exact target after a reliable source/competition audit. Do not count this partial theorem as one of the twenty.
