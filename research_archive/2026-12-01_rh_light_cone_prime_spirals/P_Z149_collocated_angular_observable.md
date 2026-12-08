# P-Z149 — 2026-12-08 — analytic aperture smoothing does not necessarily remove trapped-wave memory

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped ideal continuum model, analytic obstruction and executed local frequency certificate); P1/G1 OPEN. Manager audit requested. Preflight: AGENTS.md; old RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL and CONTINUITY_PROTOCOL openings; BOARD tail M157 blob b9bce383; ZERO_EXCLUSION tail 9dcabf1b; SCATTERING tail 9a87e999; exact P-Z148 commit c19cb0104da6bb0fa2aba41375f70c8d41b4a901 (source file P_Z148_subsonic_shell_angular_trapping.md). P-Z148 ruled out uniform local energy exponential decay across all angular preparations but did not settle one fixed spatially smooth observable. This note addresses that missing distinction, not the manager's orbit or scattering lane's rotor. Historical retrieval and unrelated old archives incomplete; no novelty-priority claim. No old gates, board, workflows, registry, other lanes or schedules edited.

## Model and physical readout

Use P-Z148's ideal spherical tension-bearing membrane of radius r0, uniform exterior inviscid fluid, dimensionless T=c t_phys/r0, m=surface mass density/(fluid density*r0)>0, v=surface wave speed/c in (0,1), positive k0 (avoid constant displacement zero mode), K_l=k0+m v² l(l+1). Fluid p_T=-div V, V_T=-grad p, V_r=q_T, m q_TT=m v² Delta_S q-k0 q-p+f u(T). Normalized spherical harmonics. Choose one fixed real L²(S²) spatial force f, and collocated velocity sensor y=<f,q_T>. Energy is the positive sum of fluid acoustic and membrane kinetic/elastic energies; the external power is u*y. For unit impulse u, initial membrane velocity f/m, zero displacement and zero fluid state in the energy-space sense; no sustained external energy. Initial energy ||f||²/(2m), finite. Classical interface compatibility may fail at the instant of the impulse; the energy-space mild solution (or limit of narrow pulses) is intended, not smooth compatible initial data at T=0. The bounded control/readout in the energy norm gives |y(T)|<=||f||²/m. Each angular channel is independent by symmetry; collocation fixes modal weights w_l=sum_m |f_lm|², not signed cross terms.

For positive real frequency x and convention exp(-ixT), outgoing fluid impedance Z_l=i h_l^(1)(x)/h_l^(1)'(x) has positive real part. Dynamic stiffness D_l=K_l-mx²-ix Z_l; velocity mobility Y_l=-ix/D_l=1/[Z_l+i(K_l/x-mx)]. Therefore Re Y_l=Re Z_l |Y_l|² >=0. This is the modal acoustic power balance (input average power Re Y_l |force|²/2 equals radiated power), not an assumed resonance model. At any reactive center x_l with K_l-m x_l²+x_l Im Z_l=0, Re Y_l(x_l)=1/Re Z_l(x_l) exactly. P-Z148 proves such centers exist and x_l/l->v and (log Re Z_l(x_l))/l -> -I(v), where
I(v)=2[atanh(sqrt(1-v²))-sqrt(1-v²)]>0.
The analytic P-Z148 proof uses the positive polynomial B_l=|x h_l|² and Stirling, not a fit or a pole-width assumption.

## A single fixed observable: rigorous obstruction from passivity

Let F(s) be the Laplace transform of the impulse y, Re s>0. Decomposition gives F(s)=sum_l w_l Y_l(s), where the notation Y_l(s) now means causal Laplace mobility (real-frequency Y_l(x) above is its limit at s=-ix). Each individual Laplace mobility is positive real: for harmonic complex Laplace-domain fields with Re s>0, the real input power equals Re s times the sum of twice the stored quadratic energy terms (integrate over the exterior; exponentially decaying field has no boundary at infinity). Thus Re Y_l(s)>=0. Equivalently the conservative generator is dissipative in energy space and the force/velocity ports are adjoints. Convergence of sum for Re s>0 also follows from the energy bound per unit impulse |y_l(T)|<=1/m and sum w_l=||f||². Hence at each fixed x_l,
liminf_{a downarrow 0} Re F(a-i x_l) >= w_l/Re Z_l(x_l).
This inequality uses one nonnegative term in the sum and continuity of the single-channel outgoing impedance at x_l; no interchange of infinite boundary sums required.

If the tail of |y|² were O(exp(-gamma T)) for any gamma>0, then y would be L¹: split into unit intervals and apply Cauchy-Schwarz, sum O(exp(-gamma n/2)). Consequently F would be bounded by ||y||_1 on the entire right half-plane. Contradiction whenever w_l/Re Z_l(x_l) is unbounded along a subsequence. In particular if limsup_{l->infinity} log(w_l)/l > -I(v), there is no positive exponential squared-velocity-tail exponent for this single fixed observable. Zero weights use log 0=-infinity. In fact y not in L¹. No inference from finite numerics; does not assert y fails to be L², or determine actual poles or asymptotic time envelope.

Physical example: drive and detect with the same hemispheric electrode, f=1 on northern hemisphere and 0 on southern. Only axisymmetric m=0; for odd l=2j+1, integration of Legendre polynomials gives
w_l=pi/(2l+1) * [C_j+C_{j+1}]², C_j=binom(2j,j)/4^j.
All even l>0 vanish; l=0 has finite weight. By Stirling w_l~4/l² along odd l. Thus finite spatial aperture and finite input energy still give unbounded ideal frequency peaks. This conclusion is not a divergence of the time-domain amplitude: a long weakly radiating impulse can have bounded amplitude yet unbounded Fourier response at increasingly narrow frequencies.

An analytic physical smoothing example: Poisson kernel f_r on the unit sphere, the harmonic extension weight for an interior point at fractional radius r in (0,1) on the axis:
f_r(theta)=(1-r²)/(4pi*(1-2r cos(theta)+r²)^(3/2)).
Its Legendre expansion follows by differentiating the generating function (1-2rt+r²)^(-1/2)=sum_l r^l P_l(t); f_r=sum_l (2l+1)r^l P_l/(4pi). Hence w_l=(2l+1)r^(2l)/(4pi). The exact exponential growth rate of the individual peak lower bound is I(v)+2 log r. It is positive when
r > r_c(v)=exp(-I(v)/2)= v exp(sqrt(1-v²))/(1+sqrt(1-v²)).
Thus even analytic, square-integrable, noncompact angular smoothing does NOT necessarily recover exponential memory. Interior point r is an independently prescribed drive/readout profile, not a dynamically selected material constant. For r<r_c the individual lower bound tends to zero, not a proof of bounded full transfer or exponential time decay. Equality not resolved by this argument. Uniform profile has only l=0 and is exempt, as are other finite band-limited preparations; no converse claimed. Generic power-law and bounded randomly perturbed power-law modal profiles also obey the obstruction; no arithmetic frequencies or amplitudes introduced.

## Executed local numerical certificate

Python NumPy/SciPy/mpmath on container. 39 material profiles (18 rectangular uniform, 9 paired power-law, 12 seeded random); 156 reactive centers at odd l=127,255,511,1023; 195 profile slope tests, including cap, L² modal power law, bounded randomized power law, and two analytic Poisson profiles at log-radius 0.5 and 1.5 times critical log-radius. All final assertions passed. Max deterministic slope absolute discrepancy .002713030711; max relative .02307615. Random-power max absolute .005677663512 (finite random multiplier contributes at most 2 log(3)/512 to slope), max relative .03547516. Cap log10 peak LOWER BOUND range at l=1023: [46.84349255,814.59124591]; weak-smoothed Poisson [28.30570111,413.53352619]; strong-smoothed [-403.84196010,-23.26957337]. These are logarithmic estimates at exact reactive centers using stable resistance evaluation, not directly measured giant gains or a sum over all channels. 12 independent 100-digit Hankel root evaluations and 60 near-center power checks: maximum normalized root residual 7.0612895e-102, peak product error 7.1436712e-102, power identity discrepancy 1.4287342e-101. High precision necessary to resolve extremely narrow peaks. No full impulse time-domain simulation or experimental measurement. Initial code used upper bracket sqrt(K) instead of sqrt(K/m), corrected; initial common slope tolerance .005 failed random controls, replaced by separate .003 empirical deterministic threshold plus the explicitly bounded random term 2 log(3)/512. The deterministic threshold is a finite numerical acceptance criterion, not a rigorous error bound; analytic obstruction independent of it.

Replay:
~~~python
import numpy as np
from scipy.special import gammaln,logsumexp
from scipy.optimize import brentq
import mpmath as mp
rng=np.random.default_rng(149)
def imp(l,x):
 j=np.arange(l+1,dtype=float)
 w=gammaln(2*j+1)-2*gammaln(j+1)-2*j*np.log(2)+gammaln(l+j+1)-gammaln(l-j+1)-2*j*np.log(x)
 L=logsumexp(w); a=-(1+j@np.exp(w-L))/x; b=np.exp(-L); d=a*a+b*b
 return -L-np.log(d),a/d
def center(l,m,v,k):
 K=k+m*v*v*l*(l+1)
 f=lambda x:K-m*x*x+x*imp(l,x)[1]
 x=brentq(f,np.sqrt(K/(m+1)),np.sqrt(K/m),xtol=1e-11)
 assert abs(f(x))/K<1e-11
 return x,imp(l,x)[0]
def rate(v):
 a=np.sqrt(1-v*v);return 2*(np.arctanh(a)-a)
def cap_logw(l):
 assert l%2==1
 j=(l-1)//2
 def logc(j):return gammaln(2*j+1)-2*gammaln(j+1)-2*j*np.log(2)
 return np.log(np.pi/(2*l+1))+2*np.logaddexp(logc(j),logc(j+1))
rows=[('uniform',m,v,k) for m in [.5,1,2] for v in [.35,.65,.85] for k in [.5,2]]
rows += [('power',m,v,k) for m,v,k in zip(np.geomspace(.25,4,9),np.linspace(.3,.85,9),np.geomspace(.125,8,9))]
rows += [('random',m,v,k) for m,v,k in zip(np.exp(rng.uniform(np.log(.25),np.log(4),12)),rng.uniform(.3,.85,12),np.exp(rng.uniform(np.log(.125),np.log(8),12)))]
ells=[127,255,511,1023]; errs=[]; runs=0; counts=0; peak_ranges=[]
for label,m,v,k in rows:
 I=rate(v); rc=np.exp(-I/2)
 vals=np.array([center(l,m,v,k) for l in ells]); runs+=len(ells)
 random=np.log(rng.uniform(.5,1.5,len(ells))**2)
 l=np.array(ells,dtype=float); base=-vals[:,1]
 profiles=[('cap',np.array([cap_logw(n) for n in ells]),I),('power',-2*np.log(l+1),I),('random power',-2*np.log(l+1)+random,I)]
 for ratio in [.5,1.5]:
  r=np.exp(-ratio*I/2);profiles.append(('poisson '+str(ratio),np.log((2*l+1)/(4*np.pi))+2*l*np.log(r),I*(1-ratio)))
 for name,w,pred in profiles:
  bound=base+w; slope=(bound[-1]-bound[-2])/(l[-1]-l[-2]); err=abs(slope-pred); errs.append((name,err,err/abs(pred)));counts+=1
  assert np.sign(slope)==np.sign(pred),(name,v,pred,slope)
  peak_ranges.append((name,bound[-1]/np.log(10)))
print('material profiles',len(rows),'centers',runs,'profile slope tests',counts)
for n in sorted(set(x[0] for x in errs)):
 e=[x for x in errs if x[0]==n];p=[x[1] for x in peak_ranges if x[0]==n];print(n,'max abs slope error',max(x[1] for x in e),'max relative',max(x[2] for x in e),'log10 peak lower bound range',min(p),max(p))
assert max(x[1] for x in errs if x[0]!='random power')<.003
assert max(x[1] for x in errs if x[0]=='random power')<.003+2*np.log(3)/512
mp.mp.dps=100
max_balance=mp.mpf(0); maxpeak=mp.mpf(0); maxroot=mp.mpf(0); tests=0
for v in [mp.mpf('.35'),mp.mpf('.65'),mp.mpf('.85')]:
 for l in [3,9,17,31]:
  m=mp.mpf(1); K=mp.mpf(1)+m*v*v*l*(l+1)
  def z(x):
   def h(n):return mp.sqrt(mp.pi/(2*x))*mp.hankel1(n+mp.mpf('.5'),x)
   h0=h(l);hp=h(l-1)-(l+1)*h0/x
   return 1j*h0/hp
  def f(x):return K-m*x*x+x*z(x).imag
  x0,_=center(l,1,float(v),1);x=mp.findroot(f,(mp.mpf(x0)*mp.mpf('.999'),mp.mpf(x0)*mp.mpf('1.001')))
  Z=z(x); Y=1/(Z+1j*(K/x-m*x))
  maxpeak=max(maxpeak,abs(Y.real*Z.real-1));maxroot=max(maxroot,abs(f(x))/K)
  for off in [-2,-1,0,1,2]:
   xx=x+off*Z.real/(2*m);zz=z(xx);yy=1/(zz+1j*(K/xx-m*xx))
   err=abs(yy.real/(zz.real*abs(yy)**2)-1);max_balance=max(max_balance,err);tests+=1
print('high precision cases',tests,'max balance error',mp.nstr(max_balance,8),'max peak error',mp.nstr(maxpeak,8),'max root residual',mp.nstr(maxroot,8))
assert max_balance<mp.mpf('1e-90') and maxpeak<mp.mpf('1e-70') and maxroot<mp.mpf('1e-90')
~~~

Physical discriminator: independently measure r0,c,surface tension and mass to establish v. Use a spatially patterned collocated pressure actuator and velocity receiver, first a hemisphere, then approximate the harmonic Poisson drive pattern at two calibrated fractional radii. Sweep angular reactive centers and measure force, velocity and outgoing acoustic power; use the predicted material-dependent growth of the individual peak and compare spatially band-limited uniform control. Real viscosity, finite membrane thickness, actuator bandwidth, limited acquisition time, spatial discretization, angular mixing and nonlinearity cap the ideal peaks. High angular order needs exponentially long excitation to resolve the narrow feature; no claim those enormous gains are experimentally achievable. An interior Poisson-weight source is a mathematical actuator pattern, not a demonstrated physical realization through a particular transducer. Material/control values and profiles are investigator-selected; no fitted constants used to infer exponent. No lab or independent CI. No arithmetic transfer-tail estimate paid and no physical-law identification.

RESUME HERE: determine whether adding an independently calibrated dissipative constitutive term destroys the peak obstruction and whether its low-loss limit commutes with angular resolution. Distinguish actual poles from real-axis reactive-center peaks, and avoid treating a fixed damping constant as a universal exponent. P1/G1 remain OPEN. Manager audit requested of fixed-observable positivity and L¹ implication. Restricted result, no user notification requested.
