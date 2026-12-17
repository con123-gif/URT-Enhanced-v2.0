# D2: multiple independent native history reservoirs, 17 December 2026
Source: 8 December hidden exchange archive final_two/native_exchange.py, H64 pair flip and hidden energies 3,5, ranks four each. Read repository STATE, RESEARCH_STATE, PROGRAMME, registry and initial assignment. Latest manager handoff not recovered.
Walsh character of weight k changes sign on k(6-k) pair flips, giving energy 2k(6-k). For N independent copies, multiplicity d_N(E) is coefficient of x^E in (2+12x^10+30x^16+20x^18)^N. Uniform total shell gives p5=d_N(E-5)/(d_N(E-3)+d_N(E-5)); equal quartet ranks cancel. This is an explicit additive extension, not native interacting dynamics. Uniform preparation is an extra assumption. No target used.
Executed exact integer convolution N=1..12: N, shared shells, min, max, lowest shared shell:
1 1 3/5 3/5 (21,3/5)
2 5 5/14 3/4 (21,3/5)
3 14 5/23 9/11 (21,3/5)
4 25 2/27 6/7 (21,3/5)
5 34 5/41 15/17 (21,3/5)
6 43 1/10 9/10 (21,3/5)
7 52 5/59 21/23 (21,3/5)
8 61 5/68 12/13 (21,3/5)
9 70 5/77 27/29 (21,3/5)
10 79 5/86 15/16 (21,3/5)
11 88 1/19 33/35 (21,3/5)
12 97 5/104 18/19 (21,3/5)
For every N the lowest shared shell 21 has d_N(16)=30N2^(N-1), d_N(18)=20N2^(N-1), hence p5=3/5 exactly. No unique population follows from increasing bath count. Shell counting does not establish dynamical accessibility; native swap only accesses rank-four supports. Next test: connectivity of actual exchange graph with bath-bath interactions; owner hidden selector, checker independent audit, closure requires native selection of shell and unique attracting population without inserted temperature. Background: https://www.damtp.cam.ac.uk/user/tong/statphys/statmechhtml/S1.html. No physical identification or manager validation. Run shorter than ten minutes; exact elapsed unavailable. Other archives not inspected this run. RH untouched.
Reproduce with Python 3:
```python
from collections import Counter
from fractions import Fraction
from math import comb
g=Counter()
for k in range(7): g[2*k*(6-k)]+=comb(6,k)
d=Counter({0:1})
for n in range(1,13):
    nxt=Counter()
    for e,a in d.items():
        for f,b in g.items(): nxt[e+f]+=a*b
    d=nxt
    assert sum(d.values())==64**n
    shared=[(e,Fraction(d[e-5],d[e-3]+d[e-5])) for e in sorted({x+3 for x in d}&{x+5 for x in d})]
    print(n,len(shared),min(p for e,p in shared),max(p for e,p in shared),shared[0])
```
