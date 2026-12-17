# B1 high-degree escape test (conditional)
Source: claude_team/STATE.md blob 186b6f25aaa2dd7d52825ae9d4241f89e100fdab, P1.2 charged-class obstruction; 48 sites, four components, translation group Z6 x Z2^3. Programme blob 059ded09fb79d2ea4d32f2b5094df6ad449603b1.
At minimum nonzero uniform matter charge one per site, pure creation monomials form tensor product of 48 copies of C^4, with fermionic permutation sign. Translation of order l has 48/l cycles, trace (-1)^(48-48/l) 4^(48/l). Averaging yields exact invariant dimension below. This establishes that translations alone do not forbid the degree-48 escape, not that the native action contains it. A source of opposite local charge is required; a global scalar with fractional site character is not automatically a compact U(1)^48 representation. No coupling or gap derived. Alternative route: compact torus characters are integer vectors; a translation-invariant character must be uniform, so its diagonal charge is divisible by 48. A charge-two source cannot furnish such a character without a cover or extra fields. No target input.
Reproduce with Python 3:
```python
import math
from collections import Counter
from itertools import product
c=Counter()
for a,b,d,e in product(range(6),range(2),range(2),range(2)):
    l=math.lcm(6//math.gcd(6,a),2//math.gcd(2,b),2//math.gcd(2,d),2//math.gcd(2,e))
    c[l]+=1
print(4**48,c)
print(sum(n*(-1)**(48-48//l)*4**(48//l) for l,n in c.items())//48)
```
Executed output: 79228162514264337593543950336; Counter({6:30,2:15,3:2,1:1}); 1650586719047261660974718976.
Next: owner Source Interactions, checker Exact Certification: obtain actual source transformation and spin/tie actions; project this sector under full symmetry and test whether original action generates any coefficient. Closure requires native nonzero invariant vertex and fixed coefficient, not dimension alone. External context only: https://link.springer.com/article/10.1140/epjc/s10052-025-15050-8 (Gauss invariant state counting).
Run short of ten minutes; private archives and latest manager handoff not inspected; no independent review. RH untouched.