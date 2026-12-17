# M2 checkpoint 2026-12-17T17:52:28Z
Source: manager report at commit 577caf647ecdea5653b38cff5634710ed1ff1f21, section 3. Read STATE, RESEARCH_STATE, PROGRAMME, registry and allocation excerpts. Fixed shapes c=(2+sqrt(5))/3 and sqrt(5)-8/3; predicted P5 and P3 null respectively, before response comparison.
New measurement protocol: for complex field F(a,b) use M=[F(a,b)-F(-a,b)-F(a,-b)+F(-a,-b)]/4. Unlike dipole-only reversal, this removes all terms even in either launch. Taylor expansion through total degree four gives M=ab c11+a^3 b c31+ab^3 c13. Define R=(8M(a,b/2)-M(a,b))/3; then T=(8R(a/2,b)-R(a,b))/3. Exactly T=ab c11 through degree four. Higher odd terms survive; this is an extrapolation, not exact nonlinear cancellation. No fitted parameters. At each fixed shape the relevant component of c11 must vanish under the manager's model. Instrument mixing must be independently calibrated; intensity alone cannot establish complex sign. 
Executed SymPy reproduction:
```python
import sympy as s
a,b=s.symbols('a b')
c={(i,j):s.Symbol(f'c{i}{j}') for i in range(5) for j in range(5-i)}
F=sum(v*a**i*b**j for (i,j),v in c.items())
D=s.expand((F-F.subs(a,-a))/2)
M=s.expand(sum(i*j*F.subs({a:i*a,b:j*b}) for i in [-1,1] for j in [-1,1])/4)
R=s.expand((8*M.subs(b,b/2)-M)/3)
T=s.expand((8*R.subs(a,a/2)-R)/3)
print(D,M,R,T,sep='\n')
assert T==a*b*c[1,1]
```
Exact outputs: D=a^3*b*c31+a^3*c30+a*b^3*c13+a*b^2*c12+a*b*c11+a*c10; M=a^3*b*c31+a*b^3*c13+a*b*c11; R=a^3*b*c31+a*b*c11; T=a*b*c11. Shapes 1.412022659166597 and -0.4305986891668770.
Independent instrument precedent: https://pmc.ncbi.nlm.nih.gov/articles/PMC9262413/ phase-stable shot-to-shot phase cycling, and https://doi.org/10.1364/OE.514141 coherent phonon spectral phase correction. Neither identifies Cathedral channels. No paired material data or spontaneous preparation established. Alternative to two-shot protocol is four-shot plus amplitude extrapolation; not a new physical law.
Manager register candidate: M2-READOUT, owner Physical Observables, checker Independent Audit. Needed inputs independently calibrated complex two-channel transfer matrix and mode-resolved signed launches at both fixed shapes, plus zero-drive controls. Next test: apply above extraction, propagate full shot covariance, compare null and surviving channel with model after independently specified normalization; repeat at smaller amplitudes. Closure requires independent physical identification and uncertainty-bounded null/sign/scaling, not merely phase cycling. M1 remains open. Private source packages and latest sibling checkpoints not retrieved in this bounded run; no ten-minute duration verified. RH untouched.