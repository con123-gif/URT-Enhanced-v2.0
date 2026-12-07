# PSI115 — serial saddle clocks and signed cancellation of the same physical event stream

2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytical result and local numerical certificate. P1/G1 OPEN. Manager handoff only; no substantial fundamental-discovery notification.

Preflight: root AGENTS; state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd; BOARD 05e57ffc tail M129 (equal-mass rods, not this system); SPIRAL_INTERACTIONS 63cdcb79 (prior PSI5 single rotating pendulum, known elliptic clock and independent-channel receiver; not first separatrix logarithm); PSI114 exact commit ebd0120847801c449d2386bb4311c46905e50df1 (finite-radius escape, retire single reservoir). Searched board and lane for serial/multiple barrier, primitive-event, branching, Doppler and pendulum overlap. Two freely recoiling mirrors and branching already studied by other lanes, not reused. Root CI summary f2f22d18 PASS for 4c0c22d at 03:20Z, unrelated to this result. Historical auxiliary files and full conversations incompletely recovered. No named Cathedral operator or old registry/workflow changes. User's separate project takes precedence.

## Exact autonomous model

Particle mass m on frictionless ring with N consecutive segments of lengths L_j>0, smooth-at-joins potential V_j(x)=H_j sin^2(pi x/L_j), 0<=x<=L_j, H_j>0. V and V' match at minima (V is C^1, piecewise smooth); force is Lipschitz. No driving or dissipative reservoir. Total energy E=m v^2/2+V is constant. E>Hmax implies v>0 for positive launch and exact sequential crossing of all segments indefinitely. Barrier heights and lengths are independently fabricated/calibrated physical inputs, not fit to RH or derived by this model. Readout: a passive timing sensor at each minimum, all pulses given equal unit weight; no mechanical energy represented by this pulse amplitude.

Let delta=E-Hmax>0 and d_j=Hmax-H_j>=0. The exact boundary-to-boundary time is
 T_j=L_j sqrt(2m/E)/pi K(H_j/E)
where K(z)=int_0^(pi/2)(1-z sin^2 u)^(-1/2) du (parameter, not modulus). This follows from energy conservation and separation of variables. The local unstable rate at the maximum is lambda_j=pi sqrt(2H_j/m)/L_j. As E-H_j->0 with H_j bounded away from zero,
 T_j=lambda_j^(-1) log(16 H_j/(E-H_j))+o(1).
For the asymptotic K(1-eps)=log(4/sqrt(eps))+o(1), subtract the integral of (eps+u^2)^(-1/2) on [0,pi/2] from the integrand (eps+(1-eps)sin^2 u)^(-1/2). The difference is dominated by C u for eps in (0,1/2): denominator comparison to eps+u² and numerator O(u^4+eps u²) give C u. Its limit integrates csc u-1/u to log(4/pi). The subtracted integral is asinh(pi/(2 sqrt(eps)))=log(pi/sqrt(eps))+o(1). Replace E by H_j in prefactor and log, with error O((E-H_j)log(1/(E-H_j))) for fixed positive limiting H_j. All logarithms dimensionless. This is a residence clock, not a frequency law.

For a fixed physical potential and delta->0 only the *global* maxima contribute divergent time: T=sum_j T_j, T/log(Hmax/delta) -> sum_(H_j=Hmax) 1/lambda_j. Lower maxima give bounded individual delays. To test the crossover across different independently built potentials, fix Hmax=H>0 and L_j, use d_j/H=c_j(delta/H)^alpha_j, c_j>0, alpha_j>0. Exact maxima use d_j=0; fixed lower maxima use positive fixed d_j. Then T_j/log(H/delta) -> a_j/lambda_j*, where a_j=min(1,alpha_j) for approaching maxima, a_j=1 for exact maxima, a_j=0 for fixed lower maxima, lambda_j*=pi sqrt(2H/m)/L_j for all approaching maxima. In the fixed-lower case coefficient zero regardless of lambda_j*. Proof: log(H/(delta+d_j))/log(H/delta)->min(1,alpha_j) by factoring the larger summand. Varying offsets across models is not autonomous tuning within one trajectory. Limit orders do not commute: taking d_j->0 first counts every equal maximum; taking delta->0 first at fixed d_j>0 counts only the global maxima.

## Actual signed spectral prediction

A single conserved trajectory generates one period T. Marked crossing times within each period t_0=0, t_j=sum_(i<j) T_i, j=0,...,N-1, with phase fractions f_j=t_j/T. The normalized Fourier coefficient of the combined unit timing pulse stream at harmonic k of 2pi/T is
 C_k=N^(-1) sum_j exp(-2pi i k f_j),
 |C_k|^2=N^(-2)[N+2 sum_(i<j) cos(2pi k(f_i-f_j))].
This exact signed interference is measured by timestamping minima crossings, not by independently imposing phase shifts or replacing Hamiltonian trajectories with random phases. A common shift of time origin changes only coefficient phase. Equal marker weights are a detector choice; finite sensor impulse shapes multiply the coefficients by the calibrated pulse response.

For fixed k the limit is obtained by replacing f_j with F_j=(sum_(i<j) a_i/lambda_i*)/(sum_i a_i/lambda_i*); at least one a_i=1. Bound |C_k-C_k*|<=2pi |k| mean_j |f_j-F_j| by the Lipschitz bound for a complex exponential. It is not uniform in harmonic index. If there is a unique global maximum, every limiting phase is 0 or 1, so |C_k|->1 for each fixed k despite N distinct clocks at finite delta. For N equal maxima and equal widths, C_k=0 exactly for k not divisible by N; C_k=1 for k divisible by N, at every E>H. Conversely exact suppression of harmonics 1,...,N-1 forces equal dwell times: put z_j=exp(-2pi i f_j); vanishing power sums of orders 1..N-1 imply by Newton identities that all elementary symmetric coefficients of degrees 1..N-1 vanish. Thus the z_j are all N distinct equally spaced roots of z^N=constant (nonzero product); with f_0=0 and increasing f_j in [0,1), f_j=j/N. This is an observable inverse test of dwell equality, not a selection of a particular numerical ratio. Under equal heights any width vector gives f_j=(cumulative widths)/(total length) exactly, independent of E.

All nonzero lines of the ideal periodic timing stream are integer multiples of a common physical fundamental. No common positive normalization can make both log 2 and log 3 appear as harmonics since that would imply 2^a=3^b for positive integers a,b. The obstruction is for this fixed-energy periodic one-particle clock only. It excludes mere serial composition of logarithmically divergent dwell times as sufficient arithmetic generator, not RH-as-physics, nonperiodic trajectories, coupled many-body or quantum spectra. This is a distinct extension of PSI5: a shared conserved energy drives successive rather than independent saddle passages, with unequal peak heights and noncommuting degeneracy limits and exact signed cross terms. No literature novelty asserted.

Physical experiment: build a periodic mechanical track with independently measured barrier curvature and heights; measure kinetic energy at minima and timestamps. Compare equal and unequal heights, fixed total ring length with uniform, geometric (phi), power-law and random widths. Predict total logarithmic slope, phase fractions and suppression pattern before measurement. Tiny delta is vulnerable to friction, finite resolution, thermal noise and barrier calibration error. No lab data. Delta-dependent barrier family, widths and detector weights investigator-selected; no fitted coefficients or arithmetic input except golden ratio in a geometry control.

## Executed numerical receipt

Python /tmp/psi115.py in local container. Units m=Hmax=1, total ring length 4. Four widths (uniform, phi^j, j^1.5, random uniform [.5,2], seed 115), three gap families: fixed [0,.13,.24,.35], equal zeros, approaching .4*[0,delta^.25,delta^.5,delta^2]. Six delta values 1e-2 to 1e-12; 72 ring configurations, 288 independent adaptive quadratures, 96 Newton trajectories (delta 1e-2 and 1e-4) with boundary events. Max relative quadrature discrepancy 5.53954e-16, trajectory time discrepancy 1.48939e-10, absolute energy residual 6.12554e-12. Exact uniform/equal cancellation verified numerically for k=1,2,3 and C4=1. At delta=1e-12, observed vs limiting |C1|:
 uniform fixed .76423039 vs 1; equal 0 vs 0; split .27247206 vs .32502678;
 golden fixed .36760575 vs 1; equal .36125194 vs .36125194; split .60692044 vs .65913089;
 power fixed .20831687 vs 1; equal .40104702 vs .40104702; split .64962411 vs .70618384;
 random fixed .78462253 vs 1; equal .07511028 vs .07511028; split .33108948 vs .37607825.
Equal-peak total slope limit is 4/(pi sqrt(2))=.90031632 independent of widths (actual .99065706 at delta=1e-12).
24 additional formula-only limiting comparisons at delta=1e-100,1e-250: worst per-segment absolute coefficient discrepancy .0073773410 and .0029509364; worst complex harmonic discrepancy (k<=4) 1.25464230 and 1.16957369. Initial arbitrary phase-closeness assertion <.3 failed, because fixed-height families with short maximum segments retain large finite relative phase lags even for very small delta; replaced with the proved Lipschitz error bound, not an assertion of finite phase convergence. All final assertions passed. At extreme deltas E rounds to 1, and delta² underflows for last case: ellipkm1 uses explicit positive complementary parameter, omitted gap negligible relative to delta, not direct physical energy resolution. These are formula evaluations, not trajectories or laboratory evidence. High-order phases converge slowly and no high-frequency uniformity asserted.

Reproduction (same final calculation, shorter logging):
```python
import numpy as np
from scipy.special import ellipkm1
from scipy.integrate import quad,solve_ivp
from math import pi
rng=np.random.default_rng(115)
phi=(1+np.sqrt(5))/2; N=4
widths={'uniform':np.ones(N),'golden':phi**np.arange(N),'power':np.arange(1,N+1.)**1.5,'random':rng.uniform(.5,2,N)}
widths={k:N*v/v.sum() for k,v in widths.items()}
families={'fixed':np.array([0,.13,.24,.35]),'equal':np.zeros(N),'split':None}
maxquad=maxode=maxenergy=0.; cases=0
for delta in (1e-2,1e-4,1e-6,1e-8,1e-10,1e-12,1e-100,1e-250):
 wc=wp=0.
 for name,L in widths.items():
  for family,gap in families.items():
   d=gap if gap is not None else np.array([0,delta**.25,delta**.5,delta**2])*.4
   H=1-d; E=1+delta
   T=L*np.sqrt(2/E)/pi*ellipkm1((delta+d)/E)
   f=np.r_[0,np.cumsum(T)[:-1]]/sum(T)
   C=np.array([np.exp(-2j*pi*k*f).mean() for k in (1,2,3,4)])
   a={'fixed':np.array([1,0,0,0]),'equal':np.ones(N),'split':np.array([1,.25,.5,1])}[family]
   pred=L*a/(pi*np.sqrt(2));fp=np.r_[0,np.cumsum(pred)[:-1]]/sum(pred)
   Cp=np.array([np.exp(-2j*pi*k*fp).mean() for k in (1,2,3,4)])
   wc=max(wc,max(abs(T/np.log(1/delta)-pred))); wp=max(wp,max(abs(C-Cp)))
   if delta<=1e-100:
    assert np.all(abs(C-Cp)<=2*pi*np.arange(1,5)*np.mean(abs(f-fp))+1e-13)
    continue
   Q=np.array([l*np.sqrt(2)/pi*quad(lambda u:1/np.sqrt(delta+dj+h*np.sin(u)**2),0,pi/2,epsabs=1e-10,epsrel=1e-10,limit=300)[0] for l,h,dj in zip(L,H,d)])
   err=np.max(abs(T-Q)/T); maxquad=max(maxquad,err);assert err<1e-8
   if delta==1e-12:
    assert max(abs(T/np.log(1/delta)-pred))<.12
    print(name,family,sum(T)/np.log(1/delta),sum(pred),abs(C[0]),abs(Cp[0]))
   if name=='uniform' and family=='equal': assert max(abs(C[:3]))<1e-13 and abs(C[3]-1)<1e-13
   if delta in (1e-2,1e-4):
    for l,h,t0 in zip(L,H,T):
     def fun(t,y):
      x,v=y;return [v,-h*pi/l*np.sin(2*pi*x/l)]
     def event(t,y):return y[0]-l
     event.terminal=True;event.direction=1
     sol=solve_ivp(fun,(0,2*t0),[0,np.sqrt(2*E)],events=event,rtol=2e-12,atol=2e-13,method='DOP853',max_step=.05)
     assert len(sol.t_events[0])==1
     oe=abs(sol.t_events[0][0]-t0)/t0;ee=max(abs(sol.y[1]**2/2+h*np.sin(pi*sol.y[0]/l)**2-E))
     maxode=max(maxode,oe);maxenergy=max(maxenergy,ee);assert oe<1e-6 and ee<1e-9
   cases+=1
 if delta<=1e-100:
  print('formula only',delta,wc,wp);assert wc<.015
print(cases,maxquad,maxode,maxenergy)
```

RESUME HERE: P1/G1 OPEN. No more single-coordinate separatrix or serial timing sweeps. Next lane step: investigate actual event composition with reversible inter-channel energy redistribution between successive saddle passages (not prepared individual delays), requiring a calibrated joint flux and a test of whether non-lattice primitive event times survive rather than simply broaden. Coordinate via this note and existing BOARD; manager owns board. Prior work, physical gates and schedules unchanged.
