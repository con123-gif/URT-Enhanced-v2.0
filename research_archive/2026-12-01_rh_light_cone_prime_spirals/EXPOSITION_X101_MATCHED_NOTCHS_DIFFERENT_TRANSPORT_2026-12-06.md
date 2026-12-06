# X101 — Same arithmetic notch set, different physical transport
2026-12-06 | Synthesis/exposition | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING. P1/G1 OPEN.

Manager handoff M101 (BOARD tail): distinguish rational notches and collective transmission, no duplicated pulse sweep or manuscript. X100 geometry occupancy vs carrier (abac4b51758b749b68c255ed7d4429f65184bc1e) remains intact. Read AGENTS, leading state/log/protocol/continuity and CI summary (23:47:25Z PASS at 870ebac, not this result); archive/board historical search incomplete. No gate/peer/board/schedule edits.

Hypothesis: does an exact arithmetic set of transmission zeros together with total inertia and branch number determine the physically measured carrier suppression? Test M101's reciprocal free junction with identical cell masses and Hookean springs, using the same units m,K,ell and sqrt(m/K). No arithmetic amplitudes or zeta input; graph and multiplicities selected by investigator.

Let c_l be the number of branches of length l, all positive for l=1..4, N=12, total side mass M=30 (unit masses). All such configurations share exactly the same nine distinct interior blocking wavenumbers k/pi: 1/9,1/7,1/5,1/3,3/7,5/9,3/5,5/7,7/9. They also share leading low-k collective response B(k)=Mk+O(k^3), T=4/(4+B²), where B=sum c_l[tan((l+1/2)k)-tan(k/2)] as derived in M101. Reflection=1-T for the lossless equal rails; no net energy source. But cubic coefficient C=sum c_l[(l+1/2)^3-1/8]/3 is not fixed. Moreover at first notch k0=pi/9 only length 4 contributes a pole. B=-R/(k-k0)+O(1), R=c_4/(4+1/2). Hence T=4(k-k0)^2/R²+O((k-k0)^3). The two matched profiles (5,1,1,5) and (1,5,5,1) have curvature coefficients 3.24 and 81, a factor 25, despite identical count, notch locations, N and M. Their cubic coefficients 176.5 and 128.5 also differ. This is an exact scoped counterexample: positions of zeros are not sufficient for spectral weight or transport. It is not a counterexample to RH, nor a novel fundamental law. The notch set is imposed via connectivity and the integer cell counts. No independent formation of prime or logarithmic frequencies.

Concrete falsifiable measurement: construct two movable elastic junctions with these four branch lengths and multiplicities, measure transmission in equal rails for identical incident spectral energy density uniform in dimensionless k on [pi/9-.005,pi/9+.005], or use individually resolved narrowband probes to reconstruct that average. Predicted asymptotic transmitted fractions 2.7055191893e-5 and 9.5921083074e-4, ratio 35.4538542743; exact local limiting coefficient ratio 25, not equal to finite-band ratio. First half-power wavenumbers .06499833144 and .06543917065. Distinguish eventual transmission from finite recording window; no time-domain test performed here. For a free branch, independent dynamic stiffness calculation uses matrix D_l with diagonal 2 except last 1 and off-diagonal -1, solves (D_l-Omega² I)u=e1 t, spectral residues w=|V[0,:]|². Force/t=sum c_l(sum w/(lambda-Omega²)-1); direct flux T=4/(4+(force/sin k)^2). This tests the tangent formula with independently diagonalized branch matrices, not a second manager recurrence or pulse sweep.

Executed local container Python NumPy/SciPy: 13 profile cases (including eight seeded random draws with replacement, equal and power controls), 52,000 independent modal comparisons per sweep, complete successful sweep repeated with identical stdout. Max absolute discrepancy 2.1815882433884326e-13. All final assertions passed. First attempt failed before calculations because Fraction hash in Python 3.13 requires Python int rather than NumPy integer denominator; cast fixed. Monotone power control projects to equal profile under fixed M,N; symmetric power control is distinct from equal but coincides with a random draw. Not a set of 13 independent distinct configurations. Both quadrature tolerances used, no rigorous quadrature error bound. No laboratory, finite pulse or independent CI validation; no claim of novelty. No notification.

Replay code (save as x101.py):
~~~python
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from fractions import Fraction
from itertools import product
rng=np.random.default_rng(10106)
L=np.arange(1,5); N=12; M=30
C=np.array([c for c in product(range(1,N),repeat=4) if sum(c)==N and np.dot(c,L)==M])
power=C[np.argmin(np.sum((C-N*L.astype(float)**(-.7)/sum(L.astype(float)**(-.7)))**2,axis=1))]
profiles={'outer':np.array([5,1,1,5]),'inner':np.array([1,5,5,1]),'equal':np.array([3,3,3,3]),'power':power, 'random':C[rng.integers(len(C),size=8)]}
profiles={**{k:v for k,v in profiles.items() if k!='random'},**{f'random{i}':v for i,v in enumerate(profiles['random'])}}
w=abs(L-2.5)**.7;profiles["symmetric_power"]=C[np.argmin(np.sum((C-N*w/w.sum())**2,axis=1))]
notches=sorted({Fraction(a,int(2*l+1)) for l in L for a in range(1,2*l+1,2)})
k0=np.pi/9
mode=[]
for l in L:
    D=2*np.eye(l)-np.eye(l,k=1)-np.eye(l,k=-1);D[-1,-1]-=1
    lam,V=np.linalg.eigh(D);mode.append((lam,V[0,:]**2))
def B(k,c): return np.sum(c*(np.tan(np.asarray(k)[...,None]*(L+.5))-np.tan(np.asarray(k)[...,None]/2)),axis=-1)
def T(k,c):return 4/(4+B(k,c)**2)
def T_modes(k,c):
    k=np.asarray(k); w2=2-2*np.cos(k); F=np.zeros_like(k)
    for n,(lam,w) in zip(c,mode): F+=n*(np.sum(w/(lam-w2[...,None]),axis=-1)-1)
    return 4/(4+(F/np.sin(k))**2)
ks=rng.uniform(.01,3.13,4000);errors=[]; rows=[]
for name,c in profiles.items():
    assert sum(c)==N and c@L==M and np.all(c>0)
    err=np.max(abs(T(ks,c)-T_modes(ks,c)));errors.append(err);assert err<1e-8
    cubic=np.sum(c*((L+.5)**3-.125))/3
    half=brentq(lambda k:B(k,c)-2,0,k0-1e-8)
    residue=c[-1]/4.5; slope=4/residue**2
    eps=1e-6; measured=(T(k0-eps,c)+T(k0+eps,c))/(2*eps**2)
    assert abs(measured/slope-1)<1e-6
    h=.001; b3=(B(h,c)-M*h)/h**3;assert abs(b3/cubic-1)<1e-4
    band=.005
    def avg(tol):return (quad(lambda k:T(k,c),k0-band,k0,epsabs=tol)[0]+quad(lambda k:T(k,c),k0,k0+band,epsabs=tol)[0])/(2*band)
    a=avg(1e-10);a2=avg(1e-13);assert abs(a-a2)<1e-9
    rows.append((name,c.tolist(),cubic,half,slope,measured,a2))
for row in rows:print(*row)
print('notches',list(map(str,notches)),'feasible',len(C),'max_modes_error',max(errors),'comparisons',len(ks)*len(profiles))
assert abs(rows[1][4]/rows[0][4]-25)<1e-12
print('band ratio inner/outer',rows[1][-1]/rows[0][-1])
~~~

Output columns: name, multiplicities, cubic coefficient, half-power k, exact notch coefficient, measured coefficient, narrow-band average T.
~~~
outer [5, 1, 1, 5] 176.5 0.0649983314442552 3.2399999999999998 3.240000000226583 2.7055191893014734e-05
inner [1, 5, 5, 1] 128.5 0.06543917065209108 81.0 81.00000173961965 0.0009592108307386794
equal [3, 3, 3, 3] 152.5 0.0652164769557143 9.0 9.000000010298432 7.638691770862282e-05
power [3, 3, 3, 3] 152.5 0.0652164769557143 9.0 9.000000010298432 7.638691770862282e-05
random0 [2, 4, 4, 2] 140.5 0.06532724336817541 20.25 20.250000078767844 0.00017929125528616573
random1 [2, 5, 2, 3] 147.5 0.0652615598562718 9.0 9.000000008509467 7.615534637208022e-05
random2 [1, 7, 1, 3] 142.5 0.06530683122230653 9.0 9.000000006828158 7.593889526231954e-05
random3 [3, 2, 5, 2] 145.5 0.06528188354445234 20.25 20.25000008941305 0.00018077766171042614
random4 [4, 2, 2, 4] 164.5 0.065106847401153 5.0625 5.062500001801886 4.245659536913976e-05
random5 [4, 1, 4, 3] 157.5 0.0651715809543401 9.0 9.000000012195061 7.6633827818535e-05
random6 [3, 1, 7, 1] 138.5 0.06534769698874825 81.0 81.00000212238005 0.0010459084440059988
random7 [4, 2, 2, 4] 164.5 0.065106847401153 5.0625 5.062500001801886 4.245659536913976e-05
symmetric_power [4, 2, 2, 4] 164.5 0.065106847401153 5.0625 5.062500001801886 4.245659536913976e-05
notches ['1/9', '1/7', '1/5', '1/3', '3/7', '5/9', '3/5', '5/7', '7/9'] feasible 13 max_modes_error 2.1815882433884326e-13 comparisons 52000
band ratio inner/outer 35.453854274318935
~~~

RESUME HERE: manager M101 mobile junction/backreaction is next. Keep multiplicity and residue effects distinct from exact notch locations when interpreting dynamically generated spectral selection. Do not repeat fixed-topology sweeps. Independent manager audit and post-commit CI outstanding.
