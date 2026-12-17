# Independent audit: finite reservoir shell mixing
Source: December 8 hidden exchange report, final_two/REPORT.md; repository STATE.md and docs/RESEARCH_STATE.md. No measured inputs. This is an extension of the declared exchange, not native action. The sole overlapping energy shell is E=21 with ranks 80 and 120; the swap connects 16 states on each side. Full mixing within each block before each collision gives p'=p+(1-p)/5-2p/15, fixed point 3/5, contraction 2/3. Without mixing the swap is an involution, not a thermalizer. Other shells cannot exchange populations. Thus finite bath mixing does not select the desired hidden population. Next: energy exchange owner to derive actual mixing from native action and test invariant sectors; manager checker; closure is a unique preparation-independent stationary population with a physical clock. No empirical identification. Public search 17 Dec: https://edoc.ub.uni-muenchen.de/36065/1/Illner_Hannah_Katharina.pdf describes triangular STM dimer hops, not twelve-port centre exits; no raw sequence tested. Latest manager handoff not located; only initial allocation read. Runtime target not met; elapsed active time not measured. RH untouched.
Replay with Python 3:
```python
from fractions import Fraction as F
from itertools import product
levels={0:2,10:12,16:30,18:20}
for E in sorted({h+b for h,b in product((3,5),levels)}):
 a,b=(4*levels.get(E-h,0) for h in (3,5))
 print(E,a,b,F(b,a+b))
for p in (F(0),F(1),F(3,5)):
 print(p,p+F(16,80)*(1-p)-F(16,120)*p)
```
Executed output:
3 8 0 0
5 0 8 1
13 48 0 0
15 0 48 1
19 120 0 0
21 80 120 3/5
23 0 80 1
0 1/5
1 13/15
3/5 3/5
