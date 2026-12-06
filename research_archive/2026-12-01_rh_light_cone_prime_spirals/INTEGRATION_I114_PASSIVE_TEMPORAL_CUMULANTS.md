# I114 — Passive acoustic temporal correlations versus independently prepared source statistics
2026-12-06. Author analytical result and executed local certificate, pending independent manager audit. P1/G1 OPEN. M114/M115 assignment: passive ensemble correlation at fixed causal front; distinct from manager's reciprocal loaded detector and planned nonlinear detector. Preflight AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD 7c1d12ad, MANUSCRIPT 74b77a22, OBLIGATIONS e8600f2c, I113 14dbdb6d read; board and manuscript searched for shot noise, Poisson and fourth cumulants. Related earlier M94 Poisson fracture, M114 nonlinear band work, M115 translation averaged quadratic detection and I113 causal front/phase difference are distinct. Historical transcripts, auxiliaries and independent current CI not exhaustively recovered. M114 scoped audit accepts I113, I107 still pending.

## Exact result, physical prediction and scope
A lossless uniform acoustic slab with matched identical exterior leads, normalized slab impedance Z>0, one-way travel time F*dt, and integer F>0. Pressure-normalized transmission impulse consists of pulses (1-r) r^j at delay (2j+1)F samples, j>=0, where r=((Z-1)/(Z+1))^2 is the amplitude product for the two internal reflections. This follows by multiplying entry and exit transmission amplitudes (1-r) and summing successive round trips. Front F*dt is independent of source statistics, and the impulse is absolutely summable. In frequency theta=omega F*dt, t=(1-r) exp(i theta)/(1-r exp(2i theta)) and reflected amplitude a*(1-exp(2i theta))/(1-r exp(2i theta)), a=(Z-1)/(Z+1). Their squared moduli sum to one (equal exterior impedances), by direct expansion. The pressure/velocity energy identity is as in I113; source is externally powered, not a closed stochastic Hamiltonian and receiver is passive/nonloading.

Independently choose iid symmetric scalar innovations e_i with mean 0, variance 1 and finite fourth moment, and a fixed causal pulse b of W<=2F samples with sum b_l^2=1. Set x_i=sum b_l e_(i-l), incident pressure in an arbitrary common pressure unit, and y_i=(1-r)sum_(j>=0) r^j x_(i-(2j+1)F). This model can be realized by piecewise-constant independently marked driving intervals and causal pulse shaping; the discrete calculation measures samples within intervals, not a strict bandlimited continuum model. Let g be the combined pulse response. All innovation laws with these first two moments have identical exact output autocovariance C(h)=sum_k g_k g_(k+h) at every lag, identical incident and output power spectra, identical mean acoustic flux (pressure squared divided by exterior impedance) and front/transfer function. But fourth cumulants differ. For k4=E[e^4]-3, expand products and use independence: cum(y_i,y_i,y_(i+h),y_(i+h))=k4 sum_k g_k^2 g_(k+h)^2, where cum=E[y_i^2 y_(i+h)^2]-C(0)^2-2C(h)^2. For h=2mF and integer m>=0, pulses do not overlap except at corresponding pulse positions, and geometric summation gives
C(0)=(1-r)/(1+r), C(2mF)/C(0)=r^m,
cum/C(0)^2 = k4 * (sum b_l^4) * (1-r^2)/(1+r^2) * r^(2m).
At m=0 this is excess kurtosis. Formulas remain valid r=0 with 0^0=1 in m=0 expression. Absolute flux units restored by pressure-unit squared/Z0; normalized cumulants dimensionless. No arithmetic labels, prime frequencies, zeta data, golden constants or fitted parameters. Same slab and pulse within each law comparison; front and physical inventory unchanged. Across impedances only front is held fixed, not inventory. Gaussian, symmetric +/-1 and sparse +/-sqrt(8) each with probability 1/16 (otherwise zero) give k4=0,-2,5 exactly, same PSD and mean energy flux, but opposite signs of connected fourth-order delayed correlation for Z!=1. Even though the causal front and second-order temporal correlation are identical, intermittent input leaves a measurable non-Gaussian temporal signature. This is standard cumulant propagation under a linear filter, not a new law, not spontaneous generation of a spectrum. It rules out identifying source-independent higher-order coherence solely from causal front and measured power spectrum for this class. It says nothing about a nonlinear field or detector, or the broader RH-as-physics hypothesis.

Physical falsifier: calibrate slab transit time and impedance separately, hold same apparatus and pulse shape, feed independently sampled matched-variance Gaussian, binary and sparse signed pressure sequences, measure transmitted pressure and reflected flux with weak probes. Compare mean flux, covariance and connected fourth-order correlation at one and multiple round-trip lags, subtract disconnected terms. Predict same covariance for all source laws and the above signed normalized fourth cumulants. Loss, source nonlinearity, finite bandwidth, detector backreaction and finite windows would require separately measured corrections; no laboratory validation. This is a distinct passive-source observable, not M115 detector backreaction or a new layer-order sweep.

## Executed local certificate
Python NumPy/SciPy, 3 pulse profiles (flat, inverse-power envelope, seeded random), 3 impedances (1,2,4), 3 innovation laws, 4 seeds each, 108 streams per run (524288 retained samples per stream, 1024 warmup). First run variance, covariance, kurtosis; second replay additionally measured fourth-order delayed cumulant. Both runs passed all programmed assertions. Across final 27 averaged cases max relative variance error 0.003581407538281046, max absolute normalized covariance error 0.0026690694840137974, max excess-kurtosis error 0.014462941989996925, max absolute connected normalized delayed cumulant error 0.008711543071141442. Max estimated replicate SE 0.01129871517434348 (descriptive, not a formal simultaneous interval). Matched exterior flux identity checked at 2049 frequencies per profile/impedance with tolerance 1e-14, passed. Example inverse-power Z=4: Gaussian/binary/sparse variance .470417/.470625/.471922; normalized lag covariance .358640/.361621/.360591 (prediction .36), excess kurtosis -.002276/-.680041/1.697666 (predictions 0/-.680922/1.702304); normalized connected delayed cumulants .003037/-.088482/.211907 (predictions 0/-.088247/.220619). Matched slab Z=1 gives predicted zero delayed cumulant because W<2F. All parameters and tolerances investigator-selected; reused seeds across profiles/impedances, no independence claim between cases, only four replicates, no convergence in sample size or dt, finite warmup, no independently implemented solver or CI/lab replay. No arithmetic spectrum observed or tested here.

Replay of final run:
~~~python
import numpy as np
from scipy.signal import lfilter
F=8; W=12; n=2**19; warm=1024; lag=2*F
rng=np.random.default_rng(114)
profiles={'flat':np.ones(W),'power':(1+np.arange(W))**-1.,'random':rng.uniform(.4,1.6,W)}
profiles={k:v/np.linalg.norm(v) for k,v in profiles.items()}
rows=[]; maxcov=maxk=maxvar=0.; maxrep=0.; maxcross=0.
for name,b in profiles.items():
 for Z in [1,2,4]:
  r=((Z-1)/(Z+1))**2
  den=np.zeros(lag+1);den[0]=1;den[-1]=-r
  targetvar=(1-r)/(1+r); targetcorr=r
  targetfactor=np.sum(b**4)*(1-r*r)/(1+r*r)
  for law,k4 in [('gaussian',0),('binary',-2),('sparse',5)]:
   reps=[]
   for seed in [11401,11402,11403,11404]:
    rng=np.random.default_rng(seed)
    if law=='gaussian': e=rng.normal(size=n+warm)
    elif law=='binary':e=rng.choice([-1.,1.],size=n+warm)
    else:e=rng.choice([-np.sqrt(8.),0.,np.sqrt(8.)],size=n+warm,p=[1/16,7/8,1/16])
    x=lfilter(b,[1.],e)
    y=lfilter([0.]*F+[1-r],den,x)[warm:]
    y=y-y.mean();v=np.mean(y*y);c=np.mean(y[lag:]*y[:-lag])/v;k=np.mean(y**4)/v**2-3
    cross=np.mean(y[lag:]**2*y[:-lag]**2)/v**2-1-2*c*c
    reps.append([v,c,k,cross])
   vals=np.array(reps);v,c,k,cross=vals.mean(axis=0);se=vals.std(axis=0,ddof=1)/2
   err=abs(np.array([v-targetvar,c-targetcorr,k-k4*targetfactor]));maxvar=max(maxvar,err[0]/targetvar);maxcov=max(maxcov,err[1]);maxk=max(maxk,err[2]);maxrep=max(maxrep,np.max(se))
   assert err[0]/targetvar<.015 and err[1]<.015 and err[2]<.065, (name,Z,law,err)
   maxcross=max(maxcross,abs(cross-k4*targetfactor*r*r));assert abs(cross-k4*targetfactor*r*r)<.035
   rows.append((name,Z,law,v,c,k,k4*targetfactor,cross,k4*targetfactor*r*r))
  theta=np.linspace(0,np.pi,2049);a=(Z-1)/(Z+1);t=(1-r)*np.exp(1j*theta)/(1-r*np.exp(2j*theta));refl=a*(1-np.exp(2j*theta))/(1-r*np.exp(2j*theta));assert np.max(abs(abs(t)**2+abs(refl)**2-1))<1e-14
for row in rows:print('%s Z=%d %s var=%.6f corr=%.6f kurt=%.6f expected=%.6f cross=%.6f expectedcross=%.6f'%row)
print('MAX relvar, corr, kurt, replicate SE, cross',maxvar,maxcov,maxk,maxrep,maxcross)
~~~

RESUME HERE: manager audit requested for cumulant derivation, slab echo and flux identities, and comparison scope. Retire passive linear correlation as independent arithmetic generator: source spectrum and higher cumulants are inherited, not selected. Next distinct observable (subject to manager allocation): source-independent higher-order correlation from closed wave interactions with no detector nonlinearity; avoid duplicating manager nonlinear detector or spiral computation broadband mixing. No substantial fundamental discovery or decisive broader falsification. No routine notification.
