# H2 — spectral-dimension threshold for bound hidden modes (addendum)
Scope: explicit alternative product relative-coordinate lattice, not physical 4D gluing or a replacement for the 190/H64/24 system. No fitted inputs. Read D2 054312Z oriented 600-cell gluing report: local W has cancelling scalar global sum, positive stacked gluing not selected as actual dynamics. This result supplies a criterion for any candidate local pair spectral density and a comparison of dimensions 1–4, not a claim of actual dimension.

For a positive matrix pair Gram measure C(z)=∫ dM(E)/(z-E), let E*=sup bright support. Assume E*>max B and g≠0. For E>E*, the Feshbach reduction of REPORT gives F2(E)=4/g² [I+(E-B)^-1]^-1 - C(E). It is strictly increasing in Loewner order and tends to 4I/g², because C(E)→0. In particular if C(E*+) is finite, each negative eigenvalue of F2(E*+) crosses zero exactly once (counting multiplicity); nonnegative eigenvalues never cross above E*. Congruence by D=[I+(E*-B)^-1]^(1/2) yields exact above-edge bound-state count = number of eigenvalues of D C(E*+) D strictly above 4/g². Equality at threshold requires separate threshold-normalizability test, not an above-edge bound state. If a bright Gram direction diverges at the edge, some F2 direction becomes negative for every g≠0, so at least one above-edge bound state. In a general graph local spectral density near edge ~A ε^(s/2-1) on a direction with nonzero A gives divergent C for spectral edge exponent s<=2 and finite for s>2 (assuming no additional singular components). This is an edge-local spectral exponent, not necessarily global spectral dimension.

To execute a transparent alternate dimension test, hold B, all d_j and M_j fixed as in prior NOV7 cyclic extension, and replace w cos q by w Σ_{a=1}^n cos q_a with same per-axis hopping w/2, n=1,2,3,4. This is deliberately an explicit extension; it does not derive axes, spacing, dimension or a physical number of throats. For w>0 E*=dmax+n w. The scalar top transform for each band is exactly integral_0^∞ exp[-(dmax-d_j)t] [exp(-wt) I0(wt)]^n dt, by Laplace representation and independent uniform q integration. At highest band d_j=dmax, I0 asymptotic implies t^(-n/2); for n<=2 divergence, for n>=3 finite. Therefore d=1,2 have a bound for all g≠0; d=3,4 may lose above-band poles. At inherited bare g=1 and k=0, critical first g in n3 is 1.83226273 (singlet), 1.83347837 (triplet); n4 2.01387733 and 2.01435977, so no above-edge pole. At narrow k6, first thresholds n3 .72018847,.72589143, n4 .80696045,.81188067: one pole for each. k12,k18 n3,n4 none. These numbers are numerical quadrature diagnostics, not interval-certified; no other (lower/embedded) atoms ruled out. All 32 cases printed in DIMENSION.txt. No dimension selected by matching target. This demonstrates exactly why a bound state that persists in a bounded 1D chain need not persist at same coupling in a higher-dimensional local graph, even with unchanged vertex amplitudes. The earlier 3D unbounded neutral-pair escape concerns another dispersion, not this threshold.

H2-CYCLIC-BOUND follow-up (H1/G1/L1/E1, V1): evaluate the local matrix Green function of a physically derived inter-cell gluing (D2 positive stack is a candidate, not a selected action); use the above exact pole count, threshold normalizability, and finite-size response on shared physical clock. Cross-check local spectral exponent and residue independently. Closure requires an actual inter-cell geometry, preparation and observable, not arbitrary n or a chosen coupling. H1/H2 remain open.

Replay `OPENBLAS_NUM_THREADS=1 python dimension_test.py nov7.py` in same directory as main run's ensemble.py/continuum.py, NOV7 source hash as in REPORT. Code and exact executed stdout attached separately. Final constructive execution timestamp 06:47:15 UTC, ~517 s wall from 06:38:38 pickup incl retrieval/coding; actual active seconds and 80% share not metered, ten-minute target not independently met. No padding. Main replay commit 4d73e1f11f42a4209522ad75b211d609592d2ce8, blob 4ad3536066aac21cc71574c1f2a68055fe29757b; REPORT commit 817b38b2c885a58a60630d970c005b105b8cb082, blob 33f7043d9a9c17c8cad6019cfc5faa917a0ac21f, both byte-exact connector readback. No RH, source, or schedule changes; no qualifying breakthrough notification.

## dimension_test.py
```python
"""Band-edge selection diagnostic for product cyclic graphs of relative dimension 1..4.
This is an explicit alternative graph (NOT native gluing); use same nearest-neighbor
hopping w/2 and fixed on-site band centers/hidden energies. No physical dimension chosen.
Only dimensions >=3 require finite threshold; lower dimensions diverge.
"""
import numpy as np
from scipy.integrate import quad
from scipy.special import i0e
from scipy.linalg import eigh
from continuum import setup
for k in [0,6,12,18]:
 for ch in [0,1]:
  d,G,w,_,B=setup(2*np.pi*k/24,ch);dm=max(d)
  for n in [1,2,3,4]:
   top=dm+n*w
   if top<=max(B):
    print(k,ch,n,'top',top,'Bmax',max(B),'bound for every nonzero g (bare hidden above top)');continue
   if n<=2:
    print(k,ch,n,'top',top,'Bmax',max(B),'bound for every nonzero g (divergent edge)');continue
   # Scaled Laplace integral; x=w*t. i0e(x)^n ~ x^-n/2, converges n>2.
   vals=[];errs=[]
   for x in d:
    v,e=quad(lambda t:np.exp(-(dm-x)*t/w)*i0e(t)**n,0,np.inf,epsabs=1e-10,epsrel=1e-10,limit=300);vals.append(v/w);errs.append(e/w)
   C=np.einsum('i,iab->ab',vals,G);D=np.diag(np.sqrt(1+1/(top-B)));lam=eigh(D@C@D,eigvals_only=True)
   thresholds=2/np.sqrt(lam[::-1]);count=sum(thresholds<1)
   print(k,ch,n,'top',top,'Bmax',max(B),'critical g values',thresholds.tolist(),'above edge roots g=1',count,'quadrature max estimate',max(errs))
```

## Exact stdout
```text
0 0 1 top 13.64122705141702 Bmax 10.218930667606907 bound for every nonzero g (divergent edge)
0 0 2 top 15.611042688724558 Bmax 10.218930667606907 bound for every nonzero g (divergent edge)
0 0 3 top 17.580858326032093 Bmax 10.218930667606907 critical g values [1.8322627306697663, 4.1706571365527605] above edge roots g=1 0 quadrature max estimate 4.343480931033986e-11
0 0 4 top 19.55067396333963 Bmax 10.218930667606907 critical g values [2.013877325647465, 4.617189286670154] above edge roots g=1 0 quadrature max estimate 4.794453034177504e-11
0 1 1 top 13.64122705141702 Bmax 10.218930667606907 bound for every nonzero g (divergent edge)
0 1 2 top 15.611042688724558 Bmax 10.218930667606907 bound for every nonzero g (divergent edge)
0 1 3 top 17.580858326032093 Bmax 10.218930667606907 critical g values [1.8334783693631713, 4.167011111557625] above edge roots g=1 0 quadrature max estimate 4.343480931033986e-11
0 1 4 top 19.55067396333963 Bmax 10.218930667606907 critical g values [2.0143597718963124, 4.615503044110633] above edge roots g=1 0 quadrature max estimate 4.794453034177504e-11
6 0 1 top 11.788298396030191 Bmax 11.666297051540566 bound for every nonzero g (divergent edge)
6 0 2 top 11.905185377950895 Bmax 11.666297051540566 bound for every nonzero g (divergent edge)
6 0 3 top 12.0220723598716 Bmax 11.666297051540566 critical g values [0.7201884696633175, 2.2523759340813982] above edge roots g=1 1 quadrature max estimate 6.666518740929656e-10
6 0 4 top 12.138959341792305 Bmax 11.666297051540566 critical g values [0.8069604504927861, 2.3397208701904004] above edge roots g=1 1 quadrature max estimate 3.7652263682494035e-10
6 1 1 top 11.788298396030191 Bmax 11.666297051540566 bound for every nonzero g (divergent edge)
6 1 2 top 11.905185377950895 Bmax 11.666297051540566 bound for every nonzero g (divergent edge)
6 1 3 top 12.0220723598716 Bmax 11.666297051540566 critical g values [0.725891429793083, 2.238781960663013] above edge roots g=1 1 quadrature max estimate 6.666518740929656e-10
6 1 4 top 12.138959341792305 Bmax 11.666297051540566 critical g values [0.811880666028058, 2.3251928212761346] above edge roots g=1 1 quadrature max estimate 3.7652263682494035e-10
12 0 1 top 13.475923896319902 Bmax 10.452480746502589 bound for every nonzero g (divergent edge)
12 0 2 top 15.280436378530318 Bmax 10.452480746502589 bound for every nonzero g (divergent edge)
12 0 3 top 17.084948860740734 Bmax 10.452480746502589 critical g values [1.7837714367355624, 4.057295682953355] above edge roots g=1 0 quadrature max estimate 4.434357915606881e-11
12 0 4 top 18.88946134295115 Bmax 10.452480746502589 critical g values [1.956747861342858, 4.480785691818993] above edge roots g=1 0 quadrature max estimate 5.496526193791713e-11
12 1 1 top 13.475923896319902 Bmax 10.452480746502589 bound for every nonzero g (divergent edge)
12 1 2 top 15.280436378530318 Bmax 10.452480746502589 bound for every nonzero g (divergent edge)
12 1 3 top 17.084948860740734 Bmax 10.452480746502589 critical g values [1.7851122427933006, 4.053291711284677] above edge roots g=1 0 quadrature max estimate 4.434357915606881e-11
12 1 4 top 18.88946134295115 Bmax 10.452480746502589 critical g values [1.9573369018918394, 4.478779459165188] above edge roots g=1 0 quadrature max estimate 5.496526193791713e-11
18 0 1 top 14.340264421843699 Bmax 9.005114362568928 bound for every nonzero g (divergent edge)
18 0 2 top 17.009117429577913 Bmax 9.005114362568928 bound for every nonzero g (divergent edge)
18 0 3 top 19.677970437312126 Bmax 9.005114362568928 critical g values [2.0155375528693145, 4.605131040974208] above edge roots g=1 0 quadrature max estimate 2.754072667972216e-11
18 0 4 top 22.34682344504634 Bmax 9.005114362568928 critical g values [2.2326403384919393, 5.143205784561709] above edge roots g=1 0 quadrature max estimate 3.692176524211063e-11
18 1 1 top 14.340264421843699 Bmax 9.005114362568928 bound for every nonzero g (divergent edge)
18 1 2 top 17.009117429577913 Bmax 9.005114362568928 bound for every nonzero g (divergent edge)
18 1 3 top 19.677970437312126 Bmax 9.005114362568928 critical g values [2.0163665448028683, 4.60257896484049] above edge roots g=1 0 quadrature max estimate 2.754072667972216e-11
18 1 4 top 22.34682344504634 Bmax 9.005114362568928 critical g values [2.232804343027738, 5.1424606532320665] above edge roots g=1 0 quadrature max estimate 3.692176524211063e-11
```
