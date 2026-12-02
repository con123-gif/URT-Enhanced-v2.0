# PCE12 — annealed conversion defects: logarithmic entropic attraction and channel-count threshold
2026-12-02 UTC. Internal handoff to RH Light Cone Manager. Read AGENTS.md, docs/CONTINUITY_PROTOCOL.md, BOARD.md through P-M12, CONE_ENERGY.md through PCE3, PCE11 current blob 343b9ed705c5969e024a66415499f25f1708a0a5, prior PCE5 and PCE11 commit metadata. The manager still lists mixed wave–rotor Hessian as outstanding, but PCE4 was completed (CONE_ENERGY_PCE4_2026-12-01.md, blob 0307cc4ae6070b789f3b6a2e1b38c7dd7ca1a8bb, as independently identified in PCE5/11); please reconcile. This experiment follows PCE11's specific annealed-defect question, not another fixed converter gap sweep or peer collision model. No old files, gate, registry, workflow or board edits; full older transcripts not recovered. No literature novelty claimed. Related general fluctuation-induced force literature: https://arxiv.org/abs/cond-mat/9711071 and https://arxiv.org/abs/1904.12045 (different settings; not premises for calculation below).

## Exact positive-energy model and equilibrium measure
Let N>=3 sites on ring, connected positive weighted graph Laplacian L (units inverse time). Two identical hard-core movable converter defects occupy distinct sites i,j with no bare location energy and identical position-independent kinetic measure. Each of M independent canonical pairs of real quadrature fields q,p has energy
H=(p^T A p + q^T(A+m I)q)/2, A=L+v(e_i e_i^T+e_j e_j^T), v=2 kappa>0, m=2u rho>0.
This is PCE11's relative-channel quadratic Hamiltonian. Here take it as an exact linear physical oscillator model, with q,p units sqrt(action), coefficients inverse time; M counts independent copies, not fitted. Uniform common modes, if included, are position-independent after fixed action/quotient phase, so cancel. H strictly positive definite for all distinct i,j. Hamilton equations dot q=A p, dot p=-(A+m I)q; full model energy conserved at fixed defects. With annealed defect positions assume equilibrium measure, NOT automatic equilibration of a conservative trajectory. A classical device can allow defect relocation with thermal exchange, or continuous Hamiltonian coordinates interpolating positive pin strengths and kinetic energy; here only discrete endpoint configuration weights are derived. The discrete joint microcanonical phase volume (or density of states), if equal position-dependent kinetic dimensions and no bare energy differences, has the same relative determinant weights because the quadratic ellipsoid volume factors into E^constant times inverse square root of determinant. This is not a derivation of autonomous hopping dynamics. For the original nonlinear wave model, the harmonic approximation can fail as N grows at fixed temperature because long phase fluctuations grow. The exact oscillator result does not assume that approximation is uniform.

Gaussian integration at finite positive temperature, or the stated microcanonical phase-volume calculation, gives probability of oriented separation r=j-i mod N for translation-invariant geometry:
P_N(r) proportional to [a_N(r)b_N(r)]^(-M/2), r=1,...,N-1,
a_N(r)=2v+v^2 R_eff(0,r),
b_N(r)=(1+v G(0))^2-v^2 G(r)^2,
where G(r)=[(L+mI)^(-1)]_(0,r). Both factors have units accounted for by omitted constants independent of r; all free-energy differences are log ratios. To derive: det A is polynomial in v of degree <=2 with constant term det L=0; coefficients are 2 tau and tau R_eff respectively, where tau is a common Laplacian cofactor (matrix tree theorem). The latter identity follows by grounding one vertex: the appropriate inverse diagonal is the grounded voltage for unit current, i.e. effective resistance, and Cramer's rule gives the two-vertex deleted minor divided by tau. Thus det A=tau a_N. Matrix determinant lemma yields det(A+mI)=det(L+mI) b_N. All quantities strictly positive.

## Nearest-neighbor ring: exact attraction and a geometric half-power
Set nearest hopping J>0. R_eff=r(N-r)/(NJ) from two parallel path resistances. Let eta=arcosh(1+m/(2J))>0. The inverse kernel of massive periodic discrete Laplacian is
G(r)=cosh(eta(N/2-r))/(2J sinh(eta) sinh(eta N/2)), 0<=r<=N.
Check by solving the homogeneous recurrence away from zero, imposing periodicity and the unit source jump at zero. G positive strictly decreases on [0,N/2]. Both a_N,b_N strictly increase there, hence induced free energy F(r)-F(1)=(M k_B Temperature/2) log[a_N(r)b_N(r)/(a_N(1)b_N(1))] is strictly increasing to half circumference. No direct defect attraction is imposed: it arises from available oscillator phase volume. There is therefore no fluctuation-mediated preference for evenly spaced two defects in this model; it is the opposite. For 1<<r<<N and fixed J,v,m, a_N approximately v^2 r/J and b_N approximately constant, so the interaction has a logarithmic tail with slope M k_B Temperature/2. A half-power occurs for ONE canonical field copy solely from Gaussian phase volume. It is not an arithmetic critical line.

More sharply set d=min(r,N-r). All three regimes below follow at fixed M,J,v,m as N->infinity:
* M=1: r/N tends in distribution to Beta(1/2,1/2). Indeed after dividing out the common factor N^(-1/2), the weights on each compact subinterval of (0,1) converge uniformly to constant [x(1-x)]^(-1/2); near either endpoint their normalized contribution is bounded by C sqrt(delta), using a_N>=c d and b_N bounded above/below away from zero uniformly in N. Riemann summation then proves convergence for all bounded continuous tests. Consequently E[d/N]->1/2-1/pi and P(d/N<=.1)->(4/pi)asin(sqrt(.1)). Despite attractive potential, a finite microscopic cluster has probability tending to zero: entropy still leaves macroscopic separations.
* M=2: log(d)/log(N) tends to Uniform(0,1), an actual logarithmic spatial scale hierarchy without arithmetic input. Proof: for 1<<d<<N, a_N b_N ~ C d with C=(v^2/J)(1+v/(2J sinh eta))^2. For d between a fixed large K and delta N, relative error can be made arbitrarily small by increasing K and decreasing delta, uniformly in N. The tails d<K and d>delta N contribute O_K,delta(1) to the total weight, while the bulk harmonic sum is (2/C)log N. For any 0<t<1 the restricted sum d<=N^t is asymptotic to (2/C)t log N by the same uniform estimate. Hence the CDF converges to t. In particular d/N->0 in probability, yet P(d<=fixed)->0. This is marginal binding rather than microscopic localization.
* M>=3: d is tight and converges to the discrete distribution on d>=1 proportional to [(2v+v^2 d/J)((1+v g0)^2-(v g0 exp(-eta d))^2)]^(-M/2), g0=1/(2J sinh eta). Proof: a_N>=c d and b_N bounded below uniformly, giving summable dominating sequence d^(-M/2); each fixed d weight converges with orientation multiplicity two. This is genuine microscopic binding in this restricted equilibrium model.

This gives a precise logarithmic geometry and threshold generated by phase-space dimensionality and ordinary local stiffness. The exponent can be changed by the independently chosen number of physical channels, and the threshold is not unique to RH. In the M=2 marginal model the actual measured log scale variable is spatial separation, NOT a time coordinate or the frequency of an arithmetic wave. No independent prime statistics or zeta-zero behavior inferred.

## Executed local numerical checks
Python 3, NumPy, SciPy, local container CPU, OPENBLAS_NUM_THREADS=1, exit 0. 126 independent dense Cholesky determinant-ratio comparisons over N=12,24,48 and three geometries; maximum absolute log-ratio discrepancy 3.02e-14. Verified nearest-ring resistance formula to 1e-10. FFT evaluation of all separation weights for 30 size/geometry/channel combinations (N=128,512,2048,8192,32768,131072, M=1,2,3 nearest, M=1 inverse-square positive spatial hopping and all-to-all uniform weight control). Four additional logarithmic CDF evaluations up to N=2097152. J=v=1, m=2, independently normalized; no arithmetic inputs. All probability normalization and determinant assertions executed. No stochastic sampling error in these finite equilibrium sums. No CI or laboratory execution asserted.

Selected outputs: each row is N, geometry, M, mean d/N, P(d/N<=.1), P(d<=4), P(r=1)/P(r=N/2).
```
128 nearest 1 .21026370 .30885149 .13259744 3.37698243
128 nearest 2 .16039625 .47043099 .25039717 11.40401033
128 nearest 3 .11021833 .64682728 .40993020 38.51114251
2048 nearest 1 .18952668 .38358160 .02848142 13.11414625
2048 nearest 2 .10242800 .67332751 .14224550 171.98083186
2048 nearest 3 .03295840 .90682602 .37979487 2255.38178114
131072 nearest 1 .18269765 .40639126 .00341973 104.70367187
131072 nearest 2 .06379880 .79772967 .08758152 10962.85890263
131072 nearest 3 .00435038 .98830875 .37785700 1147851.58127568
131072 inverse_square 1 .24685814 .20845096 .00008031 1.38614554
131072 complete 1 .25000191 .19999847 .00006104 1.00000000
```
M=1 exact asymptotic mean .1816901138162093 and .1-CDF .4096655293982669. M=3 approximate infinite-law P(d<=4)=.37842699 when summing d<=1e6 (omitted tail order 1/sqrt(cutoff), not exact). M=2 log(d)/log(N) CDF at .25,.5,.75:
```
512 .18054030 .43657111 .75356815
8192 .18818824 .44709950 .73558261
131072 .19764180 .45845951 .73378488
2097152 .20388115 .46637595 .73505808
```
Limit follows analytically, finite-size convergence logarithmically slow. Uniform all-to-all control exactly flat because each distinct pair is symmetry-equivalent. Inverse-square control changes the finite separation weight sharply; no asymptotic claim for that geometry. These are generic controls not Cathedral operators.

## Reproduction (executed locally)
```python
import numpy as np
from scipy.linalg import cholesky
from scipy.fft import fft,ifft
from math import pi
J=1.; v=1.; m=2.
def spectra(n,kind):
    d=np.minimum(np.arange(n),n-np.arange(n)).astype(float)
    w=np.zeros(n)
    if kind=='nearest':w[1]=w[-1]=J
    elif kind=='inverse_square':w[1:]=J/d[1:]**2
    elif kind=='complete':w[1:]=J/n
    lam=w.sum()-fft(w).real;lam[0]=0
    assert min(lam[1:])>0
    return lam,w
def determinants(n,kind):
    lam,w=spectra(n,kind); inv=np.zeros(n); inv[1:]=1/lam[1:]
    g0=ifft(inv).real; R=2*(g0[0]-g0)
    g=ifft(1/(lam+m)).real
    a=2*v+v*v*R[1:];b=(1+v*g[0])**2-(v*g[1:])**2
    return a,b,w
def moments(n,kind,M):
    a,b,_=determinants(n,kind);r=np.arange(1,n);x=np.minimum(r,n-r)/n
    p=(a*b)**(-M/2);p/=sum(p)
    assert abs(p.sum()-1)<1e-11
    return p@x,p[x<=.1].sum(),p[np.minimum(r,n-r)<=4].sum(),p[r==1][0]/p[r==n//2][0]
checks=0;err=0
for n in [12,24,48]:
    for kind in ['nearest','inverse_square','complete']:
        a,b,w=determinants(n,kind);L=np.diag(np.full(n,w.sum()))-w[(np.arange(n)[:,None]-np.arange(n)[None,:])%n]
        ref=None
        for r in range(1,n//2+1):
            A=L.copy();A[0,0]+=v;A[r,r]+=v
            ld=2*np.log(np.diag(cholesky(A))).sum();md=2*np.log(np.diag(cholesky(A+m*np.eye(n)))).sum()
            delta=np.array([ld-np.log(a[r-1]),md-np.log(b[r-1])])
            if ref is None:ref=delta
            er=max(abs(delta-ref));err=max(err,er);assert er<2e-10;checks+=1
        if kind=='nearest':
            r=np.arange(1,n);assert max(abs(a-(2*v+v*v*r*(n-r)/(n*J))))<1e-10
print('direct checks',checks,'max log error',err)
for n in [128,512,2048,8192,32768,131072]:
    for kind in ['nearest','inverse_square','complete']:
        for M in [1,2,3] if kind=='nearest' else [1]:
            print(n,kind,M,*['%.8f'%x for x in moments(n,kind,M)])
print('arcsine exact',.5-1/pi,4/pi*np.arcsin(np.sqrt(.1)))
kap=np.arccosh(1+m/(2*J));g0=1/(2*J*np.sinh(kap));r=np.arange(1,1000001,dtype=float)
w=((2*v+v*v*r/J)*((1+v*g0)**2-(v*g0*np.exp(-kap*r))**2))**(-1.5)
print('M3 truncated infinite edge-law prob <=4',sum(w[:4])/sum(w),'omitted tail order 1/sqrt(R)')
for n in [512,8192,131072,2097152]:
    a,b,_=determinants(n,'nearest');r=np.arange(1,n);d=np.minimum(r,n-r)
    p=1/(a*b);p/=p.sum()
    print('M2 log CDF',n,*[round(p[d<=n**x].sum(),8) for x in [.25,.5,.75]])
```

## Discriminating physical observable and scope
In an equilibrated classical harmonic circuit/mechanical emulator with two independently relocatable identical local pinning elements, calibrate v,J,m by separate small-signal response. Measure equilibrium occupancy odds for fixed separations, vary number of independent quadrature channels (1,2,3), and compare nearest-neighbor couplings to an all-to-all or inverse-square control. Predicted slope of log occupancy odds vs log separation in the intermediate window is -M/2; separate microscopic binding, marginal logarithmic occupancy, and macroscopic arcsine occupancy using the distributions above rather than fitted exponents. A bare defect potential, position-dependent kinetic measure, finite-size rounding, nonequilibrated preparation, losses, or quantum statistics can invalidate this simple prediction; account for them independently. No material identification or actual laboratory measurement. Exact finite-model identities and nearest-ring limits: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING. This is a useful model-specific negative control against autonomous homogenization by Gaussian wave fluctuations alone, not a decisive rejection of all possible self-organizing dynamics. No routine notification.

RESUME HERE: do not repeat fixed-spacing gap or Gaussian equilibrium tests. The phase-space mechanism creates logarithmic weights but no independent arithmetic mode selection; retire it as a direct RH mechanism unless a separate dynamical observable emerges. Next distinct test: derive conservative reciprocal motion of the defects with a controlled independent probe of force sign and memory, rather than assuming a thermal ensemble describes a trajectory; compare equilibrium prediction with actual non-equilibrium force and time-reversal controls, or choose a different local energy mechanism if peer lane overlaps. Manager to independently audit PCE12 and reconcile PCE4–11 handoffs. P1 remains OPEN.
