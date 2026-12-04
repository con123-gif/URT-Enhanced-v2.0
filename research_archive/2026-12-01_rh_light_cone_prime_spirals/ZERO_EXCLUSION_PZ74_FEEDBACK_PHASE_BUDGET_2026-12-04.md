# P-Z74 — lossless resonant feedback, stored energy and phase-winding budget (2026-12-04)
Manager: please audit the exact energy/phase identities and finite-network obstruction below. Resume P-Z73 e991c9a48a89f510494cc472b5bbd858d4152045 (full patch retrieved). Root AGENTS a45bff80, BOARD fcf94893 (opening, middle and latest M76 tail, keyword scan), ZERO_EXCLUSION 9dcabf1b Z1/Z2, SCATTERING 9a87e999 S1, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd read. Full historical auxiliary records not retrieved. M76 manager suggests native degeneracy/free response; this run instead completes the owned P-Z73 feedback continuation, distinct from peer cusp PDE and passive scalar stack calculations. No modifications to old gates, schedules or other lanes. No novelty claim.

## Independently generated conservative model
One external channel and m internal nondispersive directed propagation links, positive independently calibrated delays tau_j=L_j/c_j (seconds), joined by a frequency-independent unitary junction U=[[a,b],[c,A]]. Internal input x=D(s)y, internal outgoing y=c u+A x, external output v=a u+b x, D(s)=diag(exp(-s tau_j)). All amplitudes power-normalized; for a harmonic input u=1, S=v=a+bD(I-AD)^(-1)c. No arithmetic frequencies, zeta amplitudes or golden ratio enter construction. Assume I-AD(iw) invertible for all real w in theorem; no undamped dark singularities. A finite cascade of ordinary two-port ring couplers with |r|<1 satisfies this globally; arbitrary mixed unitary examples tested only at sampled frequencies. For Re s>0 invertible by ||AD||<1. On real frequency axis unitary conservation and ||x||=||y|| imply |S|=1.

## Exact physically measured delay = stored energy / input power
Differentiate U[1;x]=[S;y] in real angular frequency w. Unitarity gives x* x'=conj(S) S'+y* y'. Since x=D y and D*D'=-i diag(tau_j), we have conj(S)S'=-i sum_j tau_j |y_j|^2. Thus q(w)=-d arg S(iw)/dw=sum_j tau_j |y_j|^2 >=0. In a lossless directed nondispersive line the steady stored energy is outgoing power times flight time, so this is an independent time-domain/energy calibration of the group delay (units seconds). No assertion for dispersive junctions or energy omitted at material couplers.

## Exact finite-network phase budget (not just finite rational approximation)
For real w let f=det(I-AD). Schur complement gives S f=det[[a,b],[-Dc,I-DA]]. Factoring diag(1,-D) on left and U from [[a,b],[c,A-D^(-1)]] gives S f=(-1)^m det(D) det(U) det(I-A* D^(-1)). On the boundary this last determinant is conjugate(f), so S=(-1)^m det U det D conjugate(f)/f. Eigenvalues lambda of AD lie in closed unit disk and are never 1 by assumption. Each 1-lambda has positive real part. Hence theta(w)=Im tr Log(I-AD) is continuous (principal matrix logarithm, sum of principal scalar args with multiplicities), |theta|<m*pi/2 even if eigenvalues permute. Set L=sum tau_j. For every W>=0 the unwrapped phase loss F(W)=int_0^W q(w)dw satisfies
F(W)=L W+2[theta(W)-theta(0)], |F(W)-L W|<2*pi*m.
It follows that F(W)/W tends to the physical total delay L, independent of topology, coupler phases or arbitrarily sharp resonances. Same slope on any growing frequency interval. This exact bound is stronger than a finite-mode rational argument: each link has infinitely many recurring resonances. It does not cover infinite networks, frequency-dispersive junctions, continuum cusps, open leakage or dark singularities without additional analysis.

## Arithmetic target measured only after model construction
B(s)=(s+1)H(s)=xi(s)/xi(s+1) from Z1. Unconditionally B(iw)=conj(xi(1+iw))/xi(1+iw), hence F_B(W)=2 continuous arg xi(1+iW), starting at zero since xi(1)=1/2. Standard gamma Stirling phase yields
F_B(W)=W log(W/(2*pi))-W+O(log W).
For completeness the zeta argument on this line is O(log W) on the branch reached from 2+iW, by the same Backlund/Jensen estimate used for Riemann-von Mangoldt (HTML source https://openmaths.org/courses/NT-ZETA/NT-ZETA-10.html section 3). In detail: g(z)=(zeta(z+iW)+zeta(z-iW))/2, real on the horizontal real segment; g(2)>=1/4 by the absolute series, analytic on |z-2|<=7/4 for W>=3, and uniformly O(W^C) there by Euler summation for Re z>=1/4. Jensen bounds its zeros in |z-2|<=3/2 by O(log W). Each interval between real zeros on [1,2] bounds the continuous zeta argument change by pi, because its real part has fixed sign and zeta is nonzero on Re>=1 at W>0. The branch at 2+iW is bounded by absolutely convergent Euler logarithm. The factor (s-1) at the starting point s=1 is canceled by zeta's pole; use continuous log xi on Re>=1 including the removable point, with gamma and algebraic factors at W>=3; any branch offset is constant. Algebraic phases bounded; gamma at (1+iW)/2 has imaginary logarithm (W/2)log(W/2)-W/2+O(1). No RH assumption. Thus target mean delay diverges logarithmically, whereas every stated finite network has finite asymptotic mean. No fixed nonzero frequency calibration or finite added direct flight time can eliminate that difference. If physical frequency is omega and dimensionless w=t0 omega for a fixed independently calibrated t0>0, target average delay is t0[log(t0 Omega/(2*pi))-1]+o(1), in seconds. This is a discriminating integrated observable rather than a fit to individual zero positions. Does not constrain the horizontal location of zeros and is not evidence for RH.

## Executed numerical certificate
Local Python NumPy/SciPy/mpmath, OPENBLAS_NUM_THREADS=1, deterministic seed 741. Three independent cascades (equal, power-law and randomized delays), total normalized delay 8, m=8, independently chosen r=.2.. .8. 98,307 frequency evaluations, plus 387 full unitary-network cross-checks (129 per model). Mixed QR-generated 6-port unitary, five random links: 2,049 full solves and derivative evaluations. Target evaluated separately at 4,097 frequencies. All assertions passed. Maximum cascade flux error 5.329070518200751e-15, unwrapped phase error 6.184563972055912e-11, trapezoid integration discrepancy .001961913289505901, state-space delay/response discrepancy 3.197442310920451e-14. Maximum mixed flux/determinant/energy derivative residuals 1.687539e-14,1.268281e-14,2.16004992e-12; maximum sampled stored delay 443.53124965 (narrow resonance), while determinant phase offset max 5.06994956. Cascade mean delays at W=64,128,256,512:
 equal 8.12870336,8.03158597,7.97229041,8.00079969;
 power 7.97599995,7.97428231,8.01304423,8.00459942;
 random 7.99704717,7.98387237,7.99792351,7.99929578.
Target mean phase delay 1.39801958,2.05995091,2.73041307,3.41239371 versus asymptotic 1.32100602,2.01415320,2.70730038,3.40044756. Max target flux residual 4.44e-16, phase step .93495816, half-resolution phase discrepancy 2.84e-14 (not an interval-certified unwrap). No calibration fit: comparing slopes, not matching finite values. Model parameters/normalization and grid chosen by investigator; no experimental data. Mixed network invertibility not globally certified, theorem explicitly conditional on that. Numerical target values are validation of an analytic asymptotic, not a zero-location experiment. Related unitary scattering/phase-count identities are established mathematics, not claimed new physics.

Replay (executed):
```python
import numpy as np
import mpmath as mp
from scipy.integrate import cumulative_trapezoid
rng=np.random.default_rng(741)
m=8; w=np.linspace(0,512,32769); r=np.linspace(.2,.8,m)
profiles={'equal':np.ones(m),'power':np.arange(1,m+1,dtype=float)**-1.5,'random':rng.uniform(.25,1.75,m)}
U=np.eye(m+1)
for j,rj in enumerate(r,1):
    G=np.eye(m+1); t=np.sqrt(1-rj*rj)
    G[np.ix_([0,j],[0,j])]=[[rj,t],[-t,rj]]; U=G@U
assert np.max(abs(U.T@U-np.eye(m+1)))<1e-14
for name,tau in profiles.items():
    tau=tau*m/tau.sum(); z=np.exp(-1j*w[:,None]*tau)
    S=np.prod((r-z)/(1-r*z),axis=1)
    q=np.sum(tau*(1-r*r)/abs(1-r*z)**2,axis=1)
    theta=np.sum(np.angle(1-r*z),axis=1)
    F=w*tau.sum()+2*(theta-theta[0]); I=cumulative_trapezoid(q,w,initial=0)
    e=max(abs(abs(S)**2-1)); eq=max(abs(np.unwrap(np.angle(S/S[0]))+F)); ei=max(abs(I-F)); residual=0.
    for k in range(0,len(w),256):
        D=np.diag(z[k]); A=U[1:,1:]; y=np.linalg.solve(np.eye(m)-A@D,U[1:,0]); v=U[0,0]+U[0,1:]@D@y
        residual=max(residual,abs(v-S[k]),abs(np.dot(tau,abs(y)**2)-q[k]))
    print(name,'flux,phase,quad,state',e,eq,ei,residual,'mean',[(int(w[k]),F[k]/w[k]) for k in (4096,8192,16384,32768)],'phase offset max',max(abs(F-w*tau.sum())))
    assert e<1e-12 and eq<1e-8 and residual<1e-10 and ei<.03
m2=5; M=rng.normal(size=(m2+1,m2+1))+1j*rng.normal(size=(m2+1,m2+1)); V,_=np.linalg.qr(M); tau=rng.uniform(.5,1.5,m2); A=V[1:,1:]; a=V[0,0]; b=V[0,1:]; c=V[1:,0]; err=np.zeros(3); phi=[]; Q=[]; S=[]
for f in np.linspace(0,128,2049):
    D=np.diag(np.exp(-1j*f*tau)); L=np.eye(m2)-A@D; y=np.linalg.solve(L,c); v=a+b@D@y; Dp=-1j*np.diag(tau)@D; yp=np.linalg.solve(L,A@Dp@y); vp=b@(Dp@y+D@yp); q=np.dot(tau,abs(y)**2); det=np.linalg.det(L); eig=np.linalg.eigvals(A@D); theta=np.angle(1-eig).sum(); val=(-1)**m2*np.linalg.det(V)*np.linalg.det(D)*det.conjugate()/det
    err=np.maximum(err,[abs(abs(v)**2-1),abs(val-v),abs(-np.imag(v.conjugate()*vp)-q)]); phi.append(f*tau.sum()+2*theta); Q.append(q); S.append(v)
print('mixed flux,det,energy',err,'max stored delay',max(Q),'phase offset bound',max(abs(np.array(phi)-np.linspace(0,128,2049)*tau.sum())))
assert max(err)<1e-8
mp.mp.dps=22
fs=np.linspace(0,512,4097); bs=[]
for f in fs:
    if f==0: bs.append(1+0j); continue
    s=mp.mpc(1,float(f)); xi=s*(s-1)/2*mp.power(mp.pi,-s/2)*mp.gamma(s/2)*mp.zeta(s); bs.append(complex(mp.conj(xi)/xi))
bs=np.array(bs); ph=-np.unwrap(np.angle(bs)); print('target flux',max(abs(abs(bs)**2-1)),'phase step max',max(abs(np.diff(ph))),'mean',[(int(fs[k]),ph[k]/fs[k],np.log(fs[k]/(2*np.pi))-1) for k in (512,1024,2048,4096)])
assert max(abs(abs(bs)**2-1))<1e-12
print('target half resolution discrepancy',max(abs(ph[::2]+np.unwrap(np.angle(bs[::2])))))
assert max(abs(ph[::2]+np.unwrap(np.angle(bs[::2]))))<1e-9
```

## Resume here
Physical test: calibrated nondispersive loop network, one input/reflection port, measure phase by coherent sweep and stored power*flight time separately; compare equal total delay and random/power-law loop lengths. Finite network asymptotic excludes full arithmetic all-pass even with recirculation; loss, dispersion or unobserved modes can invalidate comparison. Next examine noncompact or dispersive continuum with independently generated energy-dependent dwell volume, test whether logarithmic mean delay emerges with independent measurements of density and escape widths; avoid repeating established modular cusp scattering or encoding zeros. M76 native degeneracy direction can be tested in a reciprocal dispersive side-reservoir; coordinate with manager before overlapping peer modes. P1/G1 remain OPEN, restricted theorem CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, no broad falsification or notification-worthy discovery.