# J1/T1 — ground-state relational order remains stochastic despite the negative quantum transfer mode
Conditional on the full compact one-cell T and positive ground psi0 proved in prior J1. Define P(x,dy)=T(x,y) psi0(y) dy/(lambda0 psi0(x)). This is a normalized Markov kernel almost everywhere, with pi(dx)=psi0(x)^2 dx, by the eigenvector equation. Detailed balance pi(dx)P(x,dy)=psi0(x)T(x,y)psi0(y) dxdy/lambda0, hence pi stationary and reversible. On L²(pi), multiplication by psi0 is unitary to the original Hilbert space and conjugates P to T/lambda0. Negative eigenvalues therefore survive as alternating modes of a valid reversible Markov chain; a discrete probability law does not require PSD transfer. Two steps P² correspond to S. For any probability law nu absolutely continuous relative to pi with finite relative entropy, data processing gives D(nu P||pi)<=D(nu||pi). For L² densities, chi²(nu P^n||pi)<=r^(2n) chi²(nu||pi), where r is the same subleading modulus as in REPORT. Entropy contraction here is relational discrete order relative to this conditional equilibrium, not physical thermodynamic entropy, and stationary reversible entropy production is zero. It supplies neither physical inertia nor an identification of the step duration. This provides an exact bridge for T1/D2 review, not a new physical claim.

Independent restricted diagnostic using full-support fixed-toron angular harmonic estimates from angular_spectrum.py, truncated at m=6 and discretized on 128 equally spaced phases. The truncation is explicitly a diagnostic, not a new full joint action. Symmetric doubly stochastic matrix, minimum entry .007698895070955607; KL decreases while first harmonic alternates. Last computed KL -3.52e-17 is floating roundoff about zero, not negative entropy.

Reproduction (Python3 NumPy; exact executed code):
```python
import numpy as np
lam=np.array([1.,-0.007275363928949768,4.649270192422468e-06,-8.001393490845354e-10,5.552963149685153e-14,-1.9216836569724925e-18,3.782267552506516e-23])
N=128; t=2*np.pi*np.arange(N)/N
row=(1+2*np.cos(t[:,None]*np.arange(1,len(lam)))@lam[1:])/N
P=row[(np.arange(N)[:,None]-np.arange(N)[None,:])%N]
assert np.min(P)>0 and np.max(abs(P-P.T))<1e-15
assert np.max(abs(P.sum(0)-1))<1e-14
assert np.max(abs(P.sum(1)-1))<1e-14
print('P min',P.min(),'rows',np.max(abs(P.sum(1)-1)),'symmetry',np.max(abs(P-P.T)))
p=(1+.8*np.cos(t))/N
D=lambda p: np.sum(p*np.log(N*p))
prev=D(p)
print(0,'KL',prev,'harmonic',p@np.cos(t))
for n in range(1,5):
    p=P@p; d=D(p); m=p@np.cos(t)
    assert abs(m-.4*lam[1]**n)<1e-15
    assert d<=prev+1e-15
    print(n,'KL',d,'harmonic',m);prev=d
print('PASS: negative spectral mode compatible with reversible entropy contraction')
```
Captured stdout:
```
P min 0.007698895070955607 rows 0.0 symmetry 0.0
0 KL 0.17685644868579026 harmonic 0.39999999999999997
1 KL 8.468983109704844e-06 harmonic -0.0029101455715799416
2 KL 4.4826915193738343e-10 harmonic 2.1172368119441197e-05
3 KL 2.3703013672612642e-14 harmonic -1.5403668334976972e-07
4 KL -3.517328514968748e-17 harmonic 1.120672883091282e-09
PASS: negative spectral mode compatible with reversible entropy contraction
```
Register J1/T1-DOOB: J1/T1 owner D2/V1 checker; next derive operational clock/event and actual energy balance rather than equating this KL to thermodynamic entropy. Same full measure and sign operator; need B1 map, native clock and physical readout. Main proof commit de71be56d4f6662e2ac141c967d8610932600edb, replay e9d539fdd8dc4730ad626c2e70a08561eed615ad, both read back. Extra calculation completed 17:06:27 UTC, wall from pickup 580s; active duration and constructive fraction not independently metered. No physical gate promotion, no changes to schedules or RH.