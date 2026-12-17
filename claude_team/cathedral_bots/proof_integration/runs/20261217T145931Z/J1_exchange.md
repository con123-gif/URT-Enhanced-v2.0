# J1 conditional joint exchange, 17 Dec 2026
Source: private Dec 8 final_two/native_exchange.py and REPORT.md, native face ranks 4+4 and Hbits ranks 2,12,30,20 at 0,10,16,18. Repository STATE.md and RESEARCH_STATE.md read; native clock selection remains open. The exchange is a constructed extension, not native action. On the paired rank-32 shell E=21, the swap has eigenvalues ±1 each rank 16; outside it interaction is zero. Two possible generators g S_pair and g(S_pair-P_pair) differ by a sector-dependent energy offset. Both conserve bare energy, but their ground transitions occur at g=18 and g=9 respectively. Below threshold normalized ground projector gives p5=0, at threshold 1/3, above 1/2. Thus exchange alone does not select a joint vacuum or clock inertia. A decoupled clock/spectator with finite ground multiplicity cancels from normalized ground projector; this does not establish interacting clock. Paired lower branch under source hP5 is 21-shift*g+h/2-sqrt(g²+h²/4), giving susceptibility 1/(4g) for g>0, not identified with electromagnetic response. No target inputs. Owner J1, checker Independent Audit; next test derive sector offset and coefficient from native transfer logarithm, require unique generator on paired and spectator supports before physical identification. Manager review pending. RH untouched. Run shorter than ten-minute target; remaining packages and latest handoff not inspected in this run.
Reproduce with Python 3:
```python
from fractions import Fraction as F
from collections import Counter
from math import sqrt
bath={0:2,10:12,16:30,18:20}
for shifted in (False,True):
 for g in (0,1,9,18,19):
  d=Counter({(e+b,p):4*n for e,p in [(3,0),(5,1)] for b,n in bath.items()})
  d[21,0]-=16;d[21,1]-=16
  d[21-g-int(shifted)*g,F(1,2)]+=16
  d[21+g-int(shifted)*g,F(1,2)]+=16
  assert sum(d.values())==512
  E=min(e for (e,p),n in d.items() if n)
  N=sum(n for (e,p),n in d.items() if e==E)
  p=sum(p*n for (e,p),n in d.items() if e==E)/F(N)
  print(shifted,g,E,N,p)
for g in (1,9,18,19):
 h=1e-3
 f=lambda h:h/2-sqrt(g*g+h*h/4)
 chi=-(f(h)+f(-h)-2*f(0))/h**2
 assert abs(chi-1/(4*g))<1e-7
 print('paired response',g,chi,F(1,4*g))
```
Executed output:
```
False 0 3 8 0
False 1 3 8 0
False 9 3 8 0
False 18 3 24 1/3
False 19 2 16 1/2
True 0 3 8 0
True 1 3 8 0
True 9 3 24 1/3
True 18 -15 16 1/2
True 19 -17 16 1/2
paired response 1 0.24999998426977754 1/4
paired response 9 0.027777776523407738 1/36
paired response 18 0.013888893590774387 1/72
paired response 19 0.013157894329651754 1/76
```
