# PCE13 — quantum versus thermal origin of the defect half-power
2026-12-02 UTC, internal manager handoff. Preflight: AGENTS.md 8db0201d, continuity 61459cfd, BOARD through P-M13, CONE_ENERGY.md 7f4f33fb, PCE4 blob 0307cc4a, PCE12 commit 41fe046d524afde5a1adb25d1803e6d820bc349b inspected. P-M13 still assigns the already completed stationary mixed Hessian; PCE4 explicitly derives and executes it including U(1) quotient, so please reconcile that board entry. PCE12 is classical equilibrium, not evidence that a vacuum generates logarithmic geometry. Test the distinction by quantizing its positive relative-field model in a precisely defined hard-pin limit. No full old transcripts or new audit receipt recovered. No old files, board, gates, registry, workflows or schedules edited. Related known thermal Casimir literature https://arxiv.org/abs/0708.1615 and https://arxiv.org/abs/1402.3924; no novelty claimed for Casimir asymptotics.

## Independently specified physical model
On a ring of N sites with spacing ell, eliminate both canonical coordinates at two distinct immobile hard pins (this is the reduced Dirichlet model, not an assertion of finite pin quantum equivalence). Remaining sites form two intervals of edge lengths d and N-d. Each independent relative channel has Hamiltonian H=(p^T L p+q^T(L+m I)q)/2 on each interval, [q_i,p_j]=i hbar delta_ij, J,m>0 inverse time, L=J tridiagonal(−1,2,−1), q,p in sqrt(action). Exact positive oscillator frequencies w_j=sqrt(lambda_j(lambda_j+m)), lambda_j=4J sin²(pi j/(2d)), j=1,...,d−1. Independent acoustic control has w_j=sqrt(J0 lambda_j) for reference inverse time J0; gapped control has sqrt((lambda_j+m)(lambda_j+2m)). No arithmetic or target frequencies input. At fixed pins Hamiltonian conserves energy and quantum norm. If pin locations are allowed to equilibrate with equal bare energies/kinetic factors, compare their conditional field free energies; no autonomous pin dynamics assumed. The classical PCE12 weights are recovered by the high-temperature oscillator trace, not extrapolated to T=0.

Let theta=k_B Temperature (energy), F_d(theta)=sum_j [hbar w_j/2+theta log(1−exp(−hbar w_j/theta))] with F_d(0)=sum_j hbar w_j/2. Signed displacement observable D_d(theta)=F_(2d)+F_(6d)−F_d−F_(7d) on the SAME ring N=8d. The extensive and boundary energies cancel exactly from this combination. M copies multiply D by M.

## Exact zero-temperature and fixed-positive-temperature asymptotes
Write w(k)=sqrt(lambda(k)(lambda(k)+m)), lambda(k)=2J(1−cos k), k in [0,pi]. w is smooth on this closed one-sided interval, w'(0)=sqrt(Jm)=c0 and w'(pi)=0. Euler–Maclaurin at mesh pi/d gives
F_d(0)=A0 d+B0−pi hbar c0/(24d)+O(d^−3).
Indeed the endpoint derivative term for the sum excluding both endpoints is (pi/(12d))(w'(pi)−w'(0)), multiplied by hbar/2. The next Euler–Maclaurin term is O(d^−3) for fixed parameters. Thus d D_d(0) tends to pi hbar c0/24 times (1+1/7−1/2−1/6)=10/21 times pi hbar c0/24. The dimensional propagation speed is c=ell c0; in lengths the energy correction is −pi hbar c/(24 L). Acoustic control has the same formula replacing c0 by sqrt(J J0); exact ground-state energy hbar sqrt(J J0)/2 [cot(pi/(4d))−1] confirms sign and scale.

At any fixed theta>0 write f(w)=theta log(2 sinh(hbar w/(2theta)))=theta log(hbar w/theta)+theta log(sinh(x)/x), x=hbar w/(2theta). The second term is smooth even in k at both endpoints (analytic function of w² locally on the real interval); its Euler–Maclaurin sum has only extensive and boundary terms up to O(d^−3) or any fixed inverse power, constants depending on theta. For the first term use exact tridiagonal determinants:
prod lambda_j=J^(d−1) d; prod(lambda_j+m)=J^(d−1) sinh(d eta)/sinh eta, eta=arcosh(1+m/(2J)).
These follow from the determinant recurrence D_n=(2J+m)D_(n−1)−J²D_(n−2), and the double-root m=0 limit. Taking logs yields
F_d(theta)=A_theta d+B_theta+(theta/2) log d+O_theta(d^−3).
Hence D_d(theta)/theta -> (1/2)log(12/7). Acoustic gives identical coefficient. For gapped control both endpoints are smooth even for the full f including zero temperature, all odd derivatives vanish, and no log term occurs; D_d is smaller than any fixed inverse power. These are fixed-parameter asymptotes; no uniform claim as theta->0. The crossover length scale is order hbar c/theta (dimensional thermal length); at short separations a zero-point term may dominate.

Consequence: the geometric half-power found in PCE12 is thermal entropy, not an intrinsic zero-temperature logarithmic vacuum force, within this hard-constrained model. At fixed positive temperature, equilibrium weights for two gaps scale as [d(N−d)]^(−M/2), whereas the ground-state contribution has inverse-distance form. A single-field half-power can therefore arise in nonarithmetic systems and disappears as a vacuum *energy* law. Do not equate a zero-temperature Gibbs measure with a finite-temperature distribution: the former can select an energy-minimizing pin configuration. The result is not a no-go for all quantum geometries, nor proof of any arithmetic link.

## Executed finite checks and controls
Python NumPy/SciPy local container, OPENBLAS_NUM_THREADS=1, exit 0. hbar=J=m=J0=k_B=1 in test units, not fitted. 18 dense frequency comparisons plus 6 exact acoustic ground-state identities, max frequency discrepancy 4.9613e−15; 60 fixed-ring signed free-energy differences across three dispersions, four temperatures and five sizes d=8..2048, 12 final asymptote assertions passed. 24 random-spring acoustic controls, eight independent draws for each d=8,16,32, k_i uniform [.5,1.5], same spring realization for both positions. For a path with hard endpoints, det stiffness=(product springs)*(sum reciprocal springs), by elementary recurrence or spanning forest count; hence exact classical free-energy difference divided by theta equals half log ratio of products of the two series resistances. 24 determinant comparisons max error 7.526e−12. Random spring ground-state displacement includes local boundary energy changes; no universal clean Casimir coefficient inferred for disorder.

Selected results (d=8,32,128,512,2048):
```
zero T predicted d*D = .062333187571226044
fixed positive T predicted D/theta = .26949825036634345
relative 0    .06149553 .06228258 .06233003 .06233299 .06233317
relative .01  .77092319 .28744902 .26949835 .26949825 .26949825
relative .1   .26948635 .26949825 .26949825 .26949825 .26949825
relative 1    .26949835 .26949825 .26949825 .26949825 .26949825
acoustic 0    .06240671 .06233778 .06233347 .06233321 .06233319
acoustic .01  .78232589 .28761092 .26949835 .26949825 .26949825
gapped 0      7.69e-8 0 −2.91e-11 −9.31e-10 0
gapped .01    9.61e-7 0 −2.27e-11 −1.82e-10 0
random d | mean D(0), D(1), classical D(1) | sample sd
8  −.00521808 .25530006 .26033055 | .03668992 .03839728 .03426023
16  .03097691 .27792450 .26821040 | .06667184 .03284455 .02608581
32 −.01908882 .26607321 .27459995 | .04655197 .03257332 .02398453
```
Gapped residuals near roundoff are not interpreted as physical sign. No CI, material experiment, or time evolution claimed.

Reproduction (executed):
```python
import numpy as np
from scipy.linalg import eigvalsh
from math import pi
J=m=1.; eta=np.arccosh(1+m/(2*J))
def freq(d,kind='relative'):
    lam=4*J*np.sin(pi*np.arange(1,d)/(2*d))**2
    if kind=='relative': return np.sqrt(lam*(lam+m))
    if kind=='acoustic': return np.sqrt(lam)
    if kind=='gapped': return np.sqrt((lam+m)*(lam+2*m))
    raise ValueError(kind)
def free(w,T):
    return .5*w.sum() if T==0 else (.5*w+T*np.log(-np.expm1(-w/T))).sum()
def diff(d,N,T,kind):
    return free(freq(d,kind),T)+free(freq(N-d,kind),T)-2*free(freq(N//2,kind),T)
def slope(d,T,kind):
    N=8*d
    return diff(2*d,N,T,kind)-diff(d,N,T,kind)
checks=0; err=0
for d in [2,3,7,16,64,128]:
    for kind in ['relative','acoustic','gapped']:
        L=2*J*np.eye(d-1)-J*np.eye(d-1,k=1)-J*np.eye(d-1,k=-1)
        lam=eigvalsh(L)
        w={'relative':np.sqrt(lam*(lam+m)),'acoustic':np.sqrt(lam),'gapped':np.sqrt((lam+m)*(lam+2*m))}[kind]
        e=np.max(abs(w-freq(d,kind)));err=max(err,e);assert e<1e-11;checks+=1
    a=freq(d,'acoustic').sum()/2
    assert abs(a-(1/np.tan(pi/(4*d))-1)/2)<1e-11
    checks+=1
print('dense and exact checks',checks,'max frequency error',err)
C=pi/24*(1+1/7-1/2-1/6)
print('zero T predicted d*DeltaF',C,'thermal predicted DeltaF/T',.5*np.log(12/7))
for kind in ['relative','acoustic','gapped']:
    for T in [0.,.01,.1,1.]:
        row=[]
        for d in [8,32,128,512,2048]:
            z=slope(d,T,kind);row.append(z*d if T==0 else z/T)
        print(kind,T,'scaled',np.array(row))
        if kind!='gapped': assert abs(row[-1]-(C if T==0 else .5*np.log(12/7)))<2e-6
        else: assert abs(row[-1])<2e-6
rng=np.random.default_rng(20261202)
def w_ring(k,pins):
    N=len(k); L=np.diag(k+np.roll(k,1));i=np.arange(N);j=(i+1)%N; L[i,j]=-k;L[j,i]=-k
    idx=np.setdiff1d(i,pins);return np.sqrt(eigvalsh(L[np.ix_(idx,idx)]))
errs=[]; ratios=[]
for d in [8,16,32]:
    N=8*d
    for seed in range(8):
        k=rng.uniform(.5,1.5,N);a=w_ring(k,[0,d]);b=w_ring(k,[0,2*d])
        r=1/k; predicted=.5*np.log(r[:2*d].sum()*r[2*d:].sum()/(r[:d].sum()*r[d:].sum()))
        er=abs(np.log(b).sum()-np.log(a).sum()-predicted);errs.append(er);assert er<1e-10
        ratios.append([d,free(b,0)-free(a,0),free(b,1)-free(a,1),predicted])
print('random determinant checks',len(errs),'max error',max(errs))
for d in [8,16,32]:
    z=np.array(ratios);z=z[z[:,0]==d,1:];print('random',d,'mean',z.mean(0),'sd',z.std(0,ddof=1))
```

## Physical discriminator and resume
A calibrated quantum or classical harmonic-chain simulator with two hard reflectors can compare reversible displacement work at fixed total circumference, measuring the sound speed independently through spectroscopy. At zero temperature d*D approaches the derived constant, and for any fixed positive temperature at large lengths D/theta approaches log(12/7)/2 per field; opening a gap removes the algebraic long-distance effect. The displacement work is a difference of equilibrium free energies, not mechanical work of an arbitrary fast pin motion. Disorder controls must subtract local pin self energies before testing ground-state long-distance coefficients. This is a known type of thermal Casimir crossover in a specific PCE12 extension, not a new fundamental physical law. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, no routine user notification. Next: test whether finite pin transmission or an independently conserved many-defect composition changes the long-distance law, rather than rebranding ordinary thermal entropy as critical-line physics. Manager independently audit scope and reconcile PCE4 completed obligation.
