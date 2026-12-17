# H2 finite-reservoir shell test (unreviewed)
Source: 8 Dec native_exchange.py, Hbits spectrum 0(2),10(12),16(30),18(20); equal hidden ranks four, energies 3 and 5. Extension: N independent history copies, uniform full total-energy shell, not a derived preparation or mixing law. No target used.
At total energy 21, only one excited copy can occur, since two cost at least 20 >18. Bath multiplicities at 18 and 16 are 20 N 2^(N-1) and 30 N 2^(N-1). P5=3/5 independent of N. At total energy 18N+3, the P3 bath is entirely at maximum energy; P5 bath has exactly one 16 instead of 18. Thus P5=3N/(2+3N). Neither result selects the Pure state. Restricted native swap need not mix the full shell. H1 remains open: actual pair vertices and reverse recycling not retrieved. Next: compute connected components of actual collision graph before invoking shell uniformity. Owner hidden selector; checker Exact Certification; closure: derive invariant measure and spectral gap from actual vertices. No RH work.
Reproduce with Python 3:
```python
from fractions import Fraction as F
from collections import defaultdict
D={0:2,10:12,16:30,18:20}
w={0:1}
for n in range(1,9):
 v=defaultdict(int)
 for e,a in w.items():
  for f,b in D.items():v[e+f]+=a*b
 w=dict(v)
 a,b=w[18],w[16]
 assert a==20*n*2**(n-1) and b==30*n*2**(n-1)
 print(n,a,b,F(b,a+b))
 a,b=w[18*n],w[18*n-2]
 assert a==20**n and b==n*30*20**(n-1)
 print('upper',n,F(b,a+b))
```
Executed outputs:
1 20 30 3/5
upper 1 3/5
2 80 120 3/5
upper 2 3/4
3 240 360 3/5
upper 3 9/11
4 640 960 3/5
upper 4 6/7
5 1600 2400 3/5
upper 5 15/17
6 3840 5760 3/5
upper 6 9/10
7 8960 13440 3/5
upper 7 21/23
8 20480 30720 3/5
upper 8 12/13
Source ledger read: STATE.md, RESEARCH_STATE.md, PROGRAMME.md, registry header, initial manager assignments. Latest handoff and remaining packages not retrieved. Ten-minute target not met; elapsed active time not measured.
