# D2 supplement — full-190 momentum-resolved exchange capacity
Same run 20261213T045049Z. In addition to the exact results in REPORT.md, impose C_N cyclic bath translation on Model B, with face, geometry and optional clock transforming trivially under this C_N (declared spectator representation). In a total-energy shell match only equal momentum j; with the optional opposite face inversion signs, also match opposite history Walsh parity. Each capacity is sum min of the two exact degeneracies in each common symmetry and energy sector; same proof as REPORT. This is an upper bound under those symmetries, attainable by a direct sum of partial swaps; no native generator selected.

Independent momentum multiplicities use traces, not the earlier necklace recursion: a rotation with cycle length l dividing N fixes choose(N/l,k/l) words of weight k if l|k, otherwise none. Fourier transform of trace gives m_j(k)=(1/N) sum_{l|gcd(N,k)} choose(N/l,k/l)c_l(j), with Ramanujan c_l(j)=sum_{d|gcd(l,j)} d mu(l/d). All integers exactly, nonnegative and sum choose(N,k). Convolve mod2 geometry class energy counts with these momentum degeneracies and optionally parity; compare to collapse over j. N6..40 exact outputs and executable source attached. Momentum reduces unrestricted capacity by 24 bath states at N6 (847/1520 vs 85/152), and at N20 parity-restricted by 5040 (14203957/49807360 vs 747643/2621440). All other tested combinations exactly equal the respective less constrained capacity. Neither changes conclusions of REPORT. No theorem beyond N40 for momentum equality. Native full-five symmetry action, actual canonical energy and clock, physical preparation/interaction remain open.

Final new calculation at 05:01:07 UTC, 618s elapsed from pickup 04:50:49 including retrieval, coding and proof; ten-minute elapsed target exceeded, active research seconds/80% proportion not metered. No idle padding. Main replay and report append-only commits verified exact content: c2b5ff5e3508f61f8d1bca0beb66bf79d94563da and a6dfce903eb492b7ddd89a855477a9de282fcd48.  RH untouched; no notification.

## Executed source: symmetry_capacity.py

```python
#!/usr/bin/env python3
"""Independent further constraint: cyclic bath translation plus optional total inversion.
Assume geometry has trivial C_N action, as a spectator, not a native claim.
"""
from collections import Counter
from fractions import Fraction as F
from math import comb
G=[{0:47,1:18,2:15,3:24},{-1:12,0:20,2:6},{0:3,1:3},{0:9,1:9}]+[{0:6}]*4
# Direct Burnside trace-to-multiplicity via integer Ramanujan sums (different from necklace orbit method).
def phi(n):return sum(__import__('math').gcd(i,n)==1 for i in range(1,n+1))
def mobius(n):
 p=2;v=1
 while p*p<=n:
  if n%p==0:
   n//=p;v=-v
   if n%p==0:return 0
  p+=1
 return -v if n>1 else v
def divs(n):return [d for d in range(1,n+1) if n%d==0]
def rama(n,j):return sum(d*mobius(n//d) for d in divs(__import__('math').gcd(n,j)))
def mult(n,k):
 # rotation by t has d cycles of length l=n/d; fixed words choose(d,k/l), else 0.
 a=[sum(comb(n//l,k//l)*rama(l,j) for l in divs(n) if k%l==0) for j in range(n)]
 assert all(x>=0 and x%n==0 for x in a)
 a=[x//n for x in a];assert sum(a)==comb(n,k);return a

def cap(h,pflip=False):return sum(min(v,h.get((e-1,p^int(pflip),j),0)) for (e,p,j),v in h.items())
for n in range(6,41):
 row=[]
 for mode in ['C_N','C_N+parity']:
  par=mode.endswith('parity');h=Counter()
  for k in range(n+1):
   e=k*(n-k);p=k%2 if par else 0
   for j,a in enumerate(mult(n,k)):
    if a:h[e,p,j]+=a
  full=0
  for g in G:
   b=Counter()
   for (e,p,j),v in h.items():
    for f,d in g.items():b[e+f,p,j]+=v*d
   full+=cap(b,par)
  # Collapse cyclic momentum and compare unrestricted capacity.
  c0=0
  for g in G:
   b=Counter()
   for (e,p,j),v in h.items():
    for f,d in g.items():b[e+f,p,0]+=v*d
   c0+=cap(b,par)
  assert full<=c0
  row.append((mode,str(F(full,190*2**n)),c0-full))
 print(n,row)
print('PASS')
```

## Actual stdout

```text
6 [('C_N', '847/1520', 24), ('C_N+parity', '533/1216', 0)]
7 [('C_N', '2871/6080', 0), ('C_N+parity', '2871/6080', 0)]
8 [('C_N', '2623/4864', 0), ('C_N+parity', '2429/6080', 0)]
9 [('C_N', '9/19', 0), ('C_N+parity', '9/19', 0)]
10 [('C_N', '25533/48640', 0), ('C_N+parity', '18009/48640', 0)]
11 [('C_N', '46071/97280', 0), ('C_N+parity', '46071/97280', 0)]
12 [('C_N', '24999/48640', 0), ('C_N+parity', '135003/389120', 0)]
13 [('C_N', '183921/389120', 0), ('C_N+parity', '183921/389120', 0)]
14 [('C_N', '393153/778240', 0), ('C_N+parity', '510081/1556480', 0)]
15 [('C_N', '733539/1556480', 0), ('C_N+parity', '733539/1556480', 0)]
16 [('C_N', '3100179/6225920', 0), ('C_N+parity', '48477/155648', 0)]
17 [('C_N', '731043/1556480', 0), ('C_N+parity', '731043/1556480', 0)]
18 [('C_N', '6124373/12451840', 0), ('C_N+parity', '3703739/12451840', 0)]
19 [('C_N', '728391/1556480', 0), ('C_N+parity', '728391/1556480', 0)]
20 [('C_N', '24236491/49807360', 0), ('C_N+parity', '14203957/49807360', 5040)]
21 [('C_N', '23222271/49807360', 0), ('C_N+parity', '23222271/49807360', 0)]
22 [('C_N', '24009099/49807360', 0), ('C_N+parity', '2869209/10485760', 0)]
23 [('C_N', '92547027/199229440', 0), ('C_N+parity', '92547027/199229440', 0)]
24 [('C_N', '380937871/796917760', 0), ('C_N+parity', '2761633/10485760', 0)]
25 [('C_N', '46106361/99614720', 0), ('C_N+parity', '46106361/99614720', 0)]
26 [('C_N', '756162841/1593835520', 0), ('C_N+parity', '4264637/16777216', 0)]
27 [('C_N', '2940443649/6375342080', 0), ('C_N+parity', '2940443649/6375342080', 0)]
28 [('C_N', '6008257503/12750684160', 0), ('C_N+parity', '66012921/268435456', 0)]
29 [('C_N', '11721834981/25501368320', 0), ('C_N+parity', '11721834981/25501368320', 0)]
30 [('C_N', '23884500267/51002736640', 0), ('C_N+parity', '255985929/1073741824', 0)]
31 [('C_N', '46733933259/102005473280', 0), ('C_N+parity', '46733933259/102005473280', 0)]
32 [('C_N', '189994171491/408021893120', 0), ('C_N+parity', '31077531/134217728', 0)]
33 [('C_N', '46586919789/102005473280', 0), ('C_N+parity', '46586919789/102005473280', 0)]
34 [('C_N', '378007382997/816043786240', 0), ('C_N+parity', '36762486057/163208757248', 0)]
35 [('C_N', '185784747831/408021893120', 0), ('C_N+parity', '185784747831/408021893120', 0)]
36 [('C_N', '1504738718403/3264175144960', 0), ('C_N+parity', '143258175291/652835028992', 0)]
37 [('C_N', '1481968999233/3264175144960', 0), ('C_N+parity', '1481968999233/3264175144960', 0)]
38 [('C_N', '374500150257/816043786240', 0), ('C_N+parity', '558985346997/2611340115968', 0)]
39 [('C_N', '5911385365737/13056700579840', 0), ('C_N+parity', '5911385365737/13056700579840', 0)]
40 [('C_N', '23867975634453/52226802319360', 0), ('C_N+parity', '28732945293/137438953472', 0)]
PASS
```