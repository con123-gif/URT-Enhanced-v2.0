# M2 phase-cycle correction and instrument identifiability
17 December 2026. Conditional model result, not a physical gate closure. No RH work.
Source: manager report at 577caf647ecdea5653b38cff5634710ed1ff1f21, 20261209T135223Z; excitation replay geometry/ANGULAR.md and angular_selection.py. STATE and RESEARCH_STATE fetched; PROGRAMME and registry inspected in part; all nine private inputs materialized, principal ZIP report openings inspected. Latest lane checkpoint not located in this run.
The manager's mixed P5 amplitude must not be conflated with the inversion-equivariant quadratic portal: for odd dipole d and even quadrupole q, P3 is odd and P5 even. The replay explicitly proves P3(dq), P5(q²), and zero hidden d². A P5 mixed signal needs a distinct inversion-breaking background or operator. Do not assume the two models are identical.
For any polynomial F(d,q) of total degree <=3, double sign cycling isolates exactly its dq coefficient; single dipole reversal also retains d, dq², d³. At higher order d³q and dq³ survive. For native quadratic P3=A dq, P5=B q², the dipole half difference is (A dq,0), and half sum (0,B q²). Halving q gives 1/2 and 1/4 respectively. This is a fixed null before empirical comparison.
Instrument: two independently prepared nonzero channel vectors (x,0),(0,y) give measured columns Y=G diag(x,y), so det Y=xy det G. Without independently calibrated G, an observed null is not a channel null. No fitted coefficients. Candidate phase-sensitive SFG instrument: https://doi.org/10.1021/acs.jpcc.9b00861 (2019), ODT/gold comparison of heterodyne and nonlinear interferometer; https://doi.org/10.1063/1.4954824 (2016), phase-reference distortion and quartz/BBO reference. Neither identifies the Cathedral quartets or paired angular preparations; no empirical comparison claimed.
Manager register request: M2 parity reconciliation, owner physical_observables, checker Independent Audit. Inputs: exact mixed operator in manager replay and inversion action on all backgrounds. Next: compute P5 B(d,q) and conjugated operator under inversion with background transformed and fixed; closure: exact identity or explicit nonzero symmetry-breaking term, then independent channel calibration and paired complex data with covariance. Unforced preparation remains separate. M1 blocked on charged map; no new mass prediction.
Executed native replay angular_selection.py: dipole squared [0,0]; dipole times quadrupole [24*sqrt(5)/5+12,0]; quadrupole squared [0,4]. Archived script prints target comparisons, not used here.
Reproduce independent calculation with Python/SymPy:
```python
import sympy as s
d,q=s.symbols('d q')
a=s.symbols('a:10')
F=sum(a[i]*d**j*q**k for i,(j,k) in enumerate(( (j,k) for j in range(4) for k in range(4-j))))
print(s.expand((F-F.subs(d,-d))/2))
D=s.expand((F-F.subs(d,-d)-F.subs(q,-q)+F.subs({d:-d,q:-q}))/4)
print(D,s.simplify(D.subs(q,q/2)/D))
P=s.diag(-1,-1,-1,-1,1,1,1,1)
print(list((P+s.eye(8))*s.Matrix(s.symbols('v:8'))))
g11,g12,g21,g22,x,y=s.symbols('g11 g12 g21 g22 x y', nonzero=True)
G=s.Matrix([[g11,g12],[g21,g22]])
print(s.factor((G*s.diag(x,y)).det()))
```
Exact outputs: a4*d+a5*d*q+a6*d*q**2+a9*d**3; a5*d*q, 1/2; [0,0,0,0,2*v4,2*v5,2*v6,2*v7]; x*y*(g11*g22-g12*g21).
Run shorter than ten-minute target; actual active duration not instrumented. No independent manager review yet.