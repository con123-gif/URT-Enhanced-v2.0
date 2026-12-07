# PCE141 — saturation arrests scale collapse but does not select a universal scale
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped continuum identities and finite-grid local execution); P1/G1 OPEN. Manager audit requested via lane-owned note; no routine notification.

Preflight: root AGENTS a45bff80, state 91e1c96f, native log 4fccb595, protocol ca67d897, continuity 61459cfd, CI summary 01f0b96a (2026-12-07 21:44:39Z PASS for separate 14f5f2d), BOARD eccfdf13 (M147 tail and keyword search), CONE_ENERGY 66f5f61a, OBLIGATIONS 78d0dceb (keyword search and I145 tail), previous PCE140 blob 8b81f3e1, commit 1f83e73c55ecc06a72aa6c2fc7f25acbcc5f1c08. Board's cubic/quintic real scalar harmonic selection and I41/I42 effective logarithmic susceptibility are different models. Recovered Dec 1 conversation summaries (arithmetic cone, unsigned threshold, signed echo; unresolved), Dec 2 expanding wave with generic half amplitude and Dec 5 rotor clock tuning; no earlier cubic-quintic envelope scale-breaking derivation in retrieved records. Full histories, auxiliary records, native registry and independent replay not exhaustively read. Existing physical gates and workflows untouched. Related physical model (not a novelty claim): optical cubic-quintic stabilization and material response discussed at https://doi.org/10.1038/s42005-025-02355-z (Communications Physics 2025); no reliance on external theorem for identities below.

## Exact physical model and signed diagnostic
Consider i u_t=-Delta u-|u|^2u+h|u|^4u on R^2, h>0. Cubic focusing plus quintic defocusing is an assumed local effective saturation law, not a fundamental derivation or fit to primes. For smooth decaying finite-variance data write rho=|u|^2, M=int rho, K=int |grad u|^2, P=int rho^2, Q=int rho^3, I=int |x|^2 rho, J=Im int x·conj(u) grad u, E=K/2-P/4+hQ/6. M and E are conserved. With these conventions the exact positive completion is
E+3M/(32h)=K/2+(h/6) int rho (rho-3/(4h))^2.
Integration by parts gives M=-Re int x·conj(u) grad u in d=2, so M^2<=IK. Thus for nonzero mass and any regular solution
I >= M^2/[2(E+3M/(32h))].
This is a global second-moment lower bound while the solution is regular, not pointwise intensity bound or a proof against every type of singularity. The same energy identity bounds the H1 norm; invoking the standard 2D H1 local wellposedness/continuation theorem for polynomial energy-subcritical NLS would give global H1 existence, but no such theorem is needed for the present diagnostic. The denominator is positive for nonzero square-integrable wave.

Continuity gives I'=4J. The integrated momentum balance gives J'=2K-P+4hQ/3: equivalently twice the derivative of E[u_lambda] at lambda=1 for u_lambda(x)=lambda u(lambda x), since E[u_lambda]=lambda^2 A+lambda^4 B, A=K/2-P/4, B=hQ/6. Hence
I''=8K-4P+16hQ/3=16E+8hQ/3.
For real initial envelope (J=0) and P>2K, the initial contraction/expansion boundary is h_c=3(P-2K)/(4Q). This is an experimentally measurable material susceptibility, not universal. Opposite signs of initial acceleration occur even with negative conserved E on both sides (at h_c/2 and 3h_c/2, E=3A/4 and A/4 respectively, both negative). At h=h_c, instantaneous neutrality does not imply stationarity. For A<0 the variational dilation energy has a minimum at lambda^2=-A/(2B) and curvature -4A>0 there, along this single dilation direction only; it is not a proof of full soliton stability or attraction.

## Scale covariance (exact, no arithmetic input)
Given a solution u_h, for r>0 let v(x,t)=r^(-1/2)u_h(x/sqrt(r),t/r). Direct substitution gives the same equation with coefficient h'=rh: kinetic and cubic terms acquire r^(-3/2), the quintic term r^(-5/2) times rh. Consequently M'=M, E'=E/r, I'(here meaning new solution's second moment)=r I(t/r), and the RMS radius scales sqrt(r), characteristic time r, and any genuine frequency (if present) as 1/r. This maps stationary solutions as well as general dynamics; conditional on existence of a stationary branch, it transports its radius and propagation frequency continuously. Therefore saturation can fix a scale relative to material data but cannot select an absolute universal length/frequency from its constitutive form and mass alone. At fixed h the covariance does NOT claim a freely scalable family. In log radius, changing h by r adds (log r)/2, not a discrete logarithmic hierarchy. No evidence for prime modes or critical-line law. No general no-go for other nonlinearities or physical mechanisms.

Dimensions: physical envelope i U_t=-D Delta U-g|U|^2U+h_phys|U|^4U, D>0,g>0,h_phys>0. Choose length L and t_unit=L^2/D, amplitude sqrt(D/(g L^2)); the dimensionless h=h_phys D/(g^2 L^2). Thus natural saturation scale sqrt(h_phys D)/g and time h_phys/g^2, conditional on continuum material model. In paraxial optics propagation coordinate replaces time. Physical experiment: independently calibrate D,g,h_phys and prepare three matched-power real envelopes, Gaussian, power-law and randomized smooth modulation. Measure K,P,Q,I(t), predict sign and magnitude of I''(0) without fitting; then alter material h and scale input width and amplitude as above, compare I(t/r)/r convention correctly: I_new(r t)/r=I_old(t). Measure mass, Hamiltonian and beam-width changes. No inference of a long-term equilibrium from a finite-time virial crossing. Loss, finite aperture, nonlocality and higher orders must be separately controlled. In simulations coefficients and h/h_c bracket chosen for test, not fitted to measured outcomes or arithmetic. No independent log-frequency observable measured.

## Executed numerical certificate
Local Python NumPy/SciPy Strang split-step, /tmp/pce141.py, OPENBLAS_NUM_THREADS=1, 30 completed final-grid trajectories (3 profiles x 2 h_c brackets + 3 similarity preparations each, at 2 resolutions). M=12pi, periodic square [-16,16)^2, N=128/192, dt=.0005/.00025; real initial envelopes, fixed physical grid across h scaling, T=.08 for bracket runs and .12r for scaling r=1,.5,2 with h=.5r. The first attempted coarse run with dt=.001 stopped on power r=.5 energy-error assertion (2.66633e-5 > 2e-5); 8 prior trajectories completed and that ninth did not satisfy the certificate. Reran all groups with smaller dt and kept original energy tolerance. Final pass all programmed assertions. Fine h_c: Gaussian .25, power .14950869231483027, random .20962828366889188. Fine initial I and final bracket I (h_c/2,3h_c/2): Gaussian 150.79644737 -> 150.55533494,151.03696884; power 100.53095219 -> 100.12818031,100.92961712; random 131.60075058 -> 131.31644986,131.88388718. Both bracket energies negative in all profiles. Fine initial acceleration magnitudes 75.39822369,126.08258552,88.92587770, predicted signs verified. Max normalized integrated virial error 2.79732794e-6, energy error normalized by max(1,|E|) 6.66572717e-6, relative mass error 4.02964498e-13, outer mass fraction 6.609038e-6. Maximum similarity moment error 5.23669303e-6, scaled energy error 2.95999611e-7 (both power tails). Fine Gaussian h=.25,.5,1 RMS ratio sqrt(.5):1:sqrt(2) at corresponding time; measured I .5r and r scaling in replay, not a separately measured stationary branch. Distinct profiles have different initial width and energy; bracket h changes energy by design, equal mass and same input profile only. Grids and timesteps co-varied; no independent boundary refinement, one random seed, short times, no stationary minimizer solve, no lab or fresh CI. Periodic boundary errors matter for power tails; continuum identities are analytic, finite-grid results are diagnostic. Conventional result, no substantial fundamental discovery.

## Replay (actual final successful script)
~~~python
import numpy as np
from numpy.fft import fft2,ifft2,fftfreq
from scipy.integrate import cumulative_trapezoid
rng=np.random.default_rng(141); phases=rng.uniform(0,2*np.pi,4)
Mtarget=12*np.pi
records=[]
for N,dt in [(128,.0005),(192,.00025)]:
 L=16.;dx=2*L/N;x=np.arange(N)*dx-L;X,Y=np.meshgrid(x,x,indexing='ij');r2=X*X+Y*Y
 k=2*np.pi*fftfreq(N,dx);k2=k[:,None]**2+k[None,:]**2
 integ=lambda a: dx*dx*np.sum(a)
 def profile(name,X,Y):
  z=(X*X+Y*Y)/4
  if name=='gauss':return np.exp(-z/2)
  if name=='power':return (1+z/4)**-4
  return np.exp(-z/2)*(1+.13*sum(np.cos(a*X/2+b*Y/2+p) for (a,b),p in zip([(1,0),(0,1),(1,1),(2,-1)],phases)))
 def moments(u,h):
  rho=abs(u)**2;K=dx*dx*np.sum(k2*abs(fft2(u))**2)/N**2;P=integ(rho**2);Q=integ(rho**3);M=integ(rho);I=integ(r2*rho);E=.5*K-.25*P+h*Q/6
  return M,I,E,K,P,Q,integ(rho*(r2>(.75*L)**2))/M
 def evolve(u,h,T):
  steps=round(T/dt);d=T/steps;lin=np.exp(-1j*k2*d);m0=moments(u,h);M,I,E,K,P,Q,_=m0
  times=[];Is=[];acc=[];eerr=merr=edge=0.
  for j in range(steps+1):
   if j%4==0 or j==steps:
    m,i,e,kk,p,q,ed=moments(u,h);times.append(j*d);Is.append(i);acc.append(16*E+8*h*q/3);eerr=max(eerr,abs(e-E)/max(1,abs(E)));merr=max(merr,abs(m-M)/M);edge=max(edge,ed)
   if j==steps:break
   rho=abs(u)**2;u=u*np.exp(1j*(rho-h*rho*rho)*d/2);u=ifft2(lin*fft2(u));rho=abs(u)**2;u*=np.exp(1j*(rho-h*rho*rho)*d/2)
  t=np.array(times);iv=np.array(Is);a=np.array(acc);pred=I+cumulative_trapezoid(cumulative_trapezoid(a,t,initial=0),t,initial=0)
  verr=max(abs(iv-pred))/I
  assert verr<2e-5 and eerr<2e-5 and merr<1e-10 and edge<.0003,(verr,eerr,merr,edge)
  return dict(I=I,end=iv[-1],E=E,M=M,acc=a[0],curv=2*(iv[1]-I)/t[1]**2,verr=verr,eerr=eerr,merr=merr,edge=edge)
 for name in ['gauss','power','random']:
  shape=profile(name,X,Y);shape*=np.sqrt(Mtarget/integ(shape**2));M,I,E,K,P,Q,ed=moments(shape,0);hc=(4*P-8*K)/(16*Q/3);assert hc>0
  print('threshold',N,name,'hc',hc,flush=True)
  for ratio in [.5,1.5]:
   h=ratio*hc;out=evolve(shape.astype(complex),h,.08);assert np.sign(out['end']-I)==np.sign(ratio-1);assert abs(out['curv']-out['acc'])/abs(out['acc'])<.003
   records.append(out);print('fixed',N,name,ratio,h,out,flush=True)
  base=None
  for r in [1.,.5,2.]:
   h=.5*r;u=profile(name,X/np.sqrt(r),Y/np.sqrt(r))/np.sqrt(r);u*=np.sqrt(Mtarget/integ(u**2));out=evolve(u.astype(complex),h,.12*r);records.append(out)
   if base is None:base=out
   else:
    werr=abs(out['end']/r-base['end'])/base['end']; Eerr=abs(out['E']*r-base['E'])/max(1,abs(base['E']));assert werr<.001 and Eerr<.001,(werr,Eerr)
    print('similarity error',N,name,r,werr,Eerr,flush=True)
   print('scale',N,name,r,h,out,flush=True)
print('total',len(records),'max errors', {key:max(r[key] for r in records) for key in ['verr','eerr','merr','edge']})
print('ALL ASSERTIONS PASSED')
~~~

RESUME HERE: conventional material saturation cannot supply an arithmetic hierarchy; retire it as a primary selector absent a distinct mechanism. Next test a geometrically generated scale hierarchy from nonlinear phase defects with integer winding and independently evolving domain sizes, using finite-energy and topology controls; check manager/log-time/radial and vortex records first. Do not preassign prime winding numbers or tune to zeta. No arithmetic emergence; no notification.