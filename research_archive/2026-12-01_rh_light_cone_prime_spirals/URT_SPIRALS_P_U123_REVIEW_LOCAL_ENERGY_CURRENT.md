# P-U123 independent review — two-component finite-speed mediator and local energy transport
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact linear model boundary and finite experiments. P1/G1 OPEN. Manager handoff. U122 (0313f89e92e813c8bda8443cd3db99224122bac4, live blob fbd110bf) conservation repair/outward redistribution preserved; radial domain convergence open. Concurrent U123 (1412b153d69f6a33569af83c1c06fa12b63a36dc) was found after initial computations; classify overlapping results REVIEW, AGREE for single-component limit, not novel. Prior U123 uses 2D single component and free/kick splitting, unmatched initial modal weights. This review uses two unequal dispersions, 1D, an exact frozen-density reciprocal subflow, matched initial linear modal weights and local energy current. AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd read at least in part; CI summary 7947fbfd PASS unrelated 3485910, not validation of this script. Historical retrieval incomplete; separate RH wave lane; no protected files or gates edited. Shared manager handoff in this note; board not independently updated.

Hypothesis: finite propagation in the mediator could select a hierarchy of logarithmic wavelengths or a universal critical threshold independently of arithmetic. Model in dimensionless units length a (screening length), time m0 a²/hbar, reference density n0, coupling g>0, speed v>0 in a/time, dimensionless inverse masses c_j: i psi_j,t = -(c_j/2) psi_j,xx - g u psi_j; u_tt/v² = u_xx-u+rho; rho=sum |psi_j|². Uniform n=(.5,.5), u=1 and uniform rotating phases. No primes or zeta data. c=(1.01,.99), g and v investigator-selected. Mediator finite characteristic speed v, matter NOT relativistically causal. 

Exact energy density h=sum c_j |psi_j,x|²/2 + g (u_x²+u²+u_t²/v²)/2 - g u rho. Exact local conservation h_t+J_x=0 with J=-sum c_j Re(conj(psi_j,t) psi_j,x)-g u_t u_x. Derivation: differentiate h, integrate product rule locally; residual matter terms -sum Re[(c_j psi_j,xx+2g u psi_j)^* psi_j,t] vanish by Schr equation, mediator residual g u_t(u_tt/v²-u_xx+u-rho)=0. Individual norm currents c_j Im(conj(psi_j) psi_j,x). In arbitrary dimension replace x derivatives by gradients; integral over disk changes by negative boundary flux. Interaction energy assigned to local h as written; global energy current does not demonstrate causality. Constant background subtraction would change local h/current by a multiple of conserved matter density/current and a constant.

Linear density mode equations delta rho_j,tt=-(c_j k²/2)^2 delta rho_j + g c_j n_j k² delta u. Set a_j=k sqrt(c_j n_j), q_j=delta rho_j/a_j, q_3=sqrt(g) delta u/v. q_tt=-B q; B symmetric, diagonal ((c_1 k²/2)^2,(c_2 k²/2)^2,v²(1+k²)), offdiagonal B_j3=-sqrt(g) v a_j. Positive matter block for k>0; Schur complement yields exactly one negative eigenvalue iff k²(1+k²)<4g sum(n_j/c_j). At k=0 separately conserved density. This agrees with U123 for single component after mapping coupling conventions g_here=g_prior². Critical wave number independent of mediator speed but not of coupling, density or dispersion. For a physical medium satisfying these equations, measure marginal wavelength versus propagation speed and density; no universal 1/2 or golden interval. g=0 all k>0 oscillatory. Continuous unstable band, not arithmetic ladder.

Executed OPENBLAS_NUM_THREADS=1 python u123_review.py locally. 13 single-mode evolutions and 7 broadband evolutions (one intentional repeated random run). Solver exact kinetic halves plus exact frozen-density forced oscillator and integrated matter phase. Single-mode initial eigenvectors used to test propagation, not claim autonomous mode generation. For k=1.1, g=1, v=.2,1,4 predicted rates .1814544111,.3837633402,.4227546391; refined fits .1814542921,.3837630394,.4227542877. All modal errors <3.46e-5 (normalization max(eps,abs(target)), not relative near zero). Stable k=1.5 at all speeds and k=1.1 g=.3 oscillatory. Uncoupled control eigvals at k=.4 v=1 [.00627264,.00652864,1.16]. Thresholds g=.3,1,2: .8391717876,1.2496598875,1.5402664042. At g=1 v=.2,1,4 fastest k .7011411,.8220828,.8332693; rates .2831682,.4886509,.5338423. At g=.3 fastest k .5214234,.5754264,.5794500; at g=2 .8160431,.9871478,.9998440. Numerical scalar optimization, not proof of global uniqueness. Threshold residuals <1.9e-15.

Broadband L=64, t=10, equal eigenmode amplitudes .0002 across 24 positive modes, with spectral phases varied (NOT physical spirals in 1D). Peak of final total density power k=.8835729338 for all preparations, near the continuous predicted fastest k=.82208 (initial density weights and finite-time evolution differ from pure growth maximization). No claim about peak count or absence of subleading peaks. Table: kind, final density RMS, max local energy flux balance discrepancy, max absolute local energy change on [0,L/4].
gold .0277925226 .0001035794 .0257892278
power .0278381232 .0001290813 .0035606337
flat .0278407500 .0000631264 .0258860815
random17 .0277874405 .0000516488 .0256206677
random18 .0277585103 .0003551719 .1067970322
random17 N512 dt.01 .0277875364 .0000129032 .0256590022
Baseline N256 dt.02. Gold and other phase laws do not select distinct leading wave number in this test; RMS spread ~0.3%. Local interval energy changes differ substantially despite matched linear modal weights, as expected for phase interference and spatial transport; boundary choice arbitrary. Random17 refinement reduces flux-balance discrepancy 4.0026-fold, error relative to max interval change .0503% refined. Power control local error ~3.63% coarse, not refined. Maximum absolute global energy density drift 6.806e-9, component norm drift 6.33e-15. Near-linear single-mode energy errors cancellation-dominated, not precision relative to perturbation energy. All programmed guards passed. This tests actual local flux, not radial escape or saturation. No full causality, no autonomous arithmetic spectrum or universal threshold, no novel literature claim. Selected parameters, 1D periodic domain, prepared modes, no domain enlargement or direct true spiral retest, finite time, two random seeds, no independent CI/lab validation. 

## Executed replay (u123_review.py)
~~~python
import numpy as np
from scipy.optimize import minimize_scalar
c=np.array([1.01,.99]); n=np.array([.5,.5])
def mat(k,v,g):
 a=np.sqrt(c*n)*k; B=np.diag(np.r_[(c*k*k/2)**2,v*v*(1+k*k)]);B[:2,2]=B[2,:2]=-np.sqrt(g)*v*a;return B

def run(v=1.,g=1.,N=256,dt=.02,T=10,kind='random',seed=17,k0=None):
 L=64. if k0 is None else 2*np.pi/k0; x=L*np.arange(N)/N; K=2*np.pi*np.fft.fftfreq(N,L/N);W=v*np.sqrt(1+K*K);F=np.fft.fft;I=np.fft.ifft;kh=np.exp(-.25j*dt*c[:,None]*K*K);co=np.cos(W*dt);si=np.sin(W*dt)
 ks=K[1:25] if k0 is None else np.array([k0]);rng=np.random.default_rng(seed);phi=(1+np.sqrt(5))/2
 ph={'gold':2*np.pi*np.log(ks/ks[0])/np.log(phi),'power':ks**1.5,'random':rng.uniform(0,2*np.pi,len(ks)),'flat':np.zeros(len(ks))}[kind]; dr=np.zeros((2,N));th=dr.copy();u=np.ones(N);p=np.zeros(N);eps=.0002 if k0 is None else 1e-6
 for k,b in zip(ks,ph):
  a=np.sqrt(c*n)*k;ev,Q=np.linalg.eigh(mat(k,v,g));z=Q[:,0];rate=np.sqrt(max(0,-ev[0]));w=eps*np.cos(k*x+b);dr+=a[:,None]*z[:2,None]*w;th+=rate*z[:2,None]/a[:,None]*w;u+=v*z[2]/np.sqrt(g)*w;p+=rate*v*z[2]/np.sqrt(g)*w
 psi=np.sqrt(n[:,None]+dr)*np.exp(1j*th)
 def obs():
  rho=np.sum(abs(psi)**2,axis=0);px=I(1j*K*F(psi));ux=I(1j*K*F(u)).real;pt=-1j*(I(.5*c[:,None]*K*K*F(psi))-g*u*psi)
  h=np.sum(.5*c[:,None]*abs(px)**2,axis=0)+g*(.5*(ux*ux+u*u+p*p/v**2)-u*rho);j=-np.sum(c[:,None]*(pt.conj()*px).real,axis=0)-g*p*ux
  # integrate h over [0,L/4] with trapezoidal endpoints; periodic Fourier quadrature approximation
  m=N//4; H=np.trapezoid(h[:m+1],dx=L/N);flux=j[0]-j[m]
  return h.mean(),np.mean(abs(psi)**2,axis=1),H,flux
 E0,N0,H0,oldj=obs();integral=0.;ee=nn=loc=0.;times=[];amps=[];maxH=0.
 for i in range(round(T/dt)+1):
  en,no,H,j=obs();ee=max(ee,abs(en-E0));nn=max(nn,np.max(abs(no-N0)))
  if i:integral+=dt*(oldj+j)/2
  oldj=j;loc=max(loc,abs(H-H0-integral));maxH=max(maxH,abs(H-H0))
  if k0 is not None:
   aa=z@np.r_[2*np.mean(abs(psi)**2*np.cos(k*x+ph[0]),axis=1)/a,np.sqrt(g)*2*np.mean(u*np.cos(k*x+ph[0]))/v];times.append(i*dt);amps.append(aa)
  if i==round(T/dt):break
  psi=I(F(psi)*kh);rho=np.sum(abs(psi)**2,axis=0);eq=F(rho)/(1+K*K);du=F(u)-eq;pp=F(p);integ=I(eq*dt+du*si/W+pp*(1-co)/W**2).real;u=I(eq+du*co+pp*si/W).real;p=I(-W*du*si+pp*co).real;psi*=np.exp(1j*g*integ);psi=I(F(psi)*kh)
 spec=abs(F(np.sum(abs(psi)**2,axis=0))/N)**2;j=np.argmax(spec[1:N//2])+1;q=np.sqrt(np.sum(2*spec[1:N//2]));out=dict(v=v,g=g,N=N,dt=dt,kind=kind,seed=seed,k0=k0,peak=float(K[j]),rms=float(q),maxE=float(ee),maxN=float(nn),local_error=float(loc),local_change=float(maxH))
 if k0 is not None:
  tar=eps*(np.exp(rate*np.array(times)) if ev[0]<0 else np.cos(np.sqrt(ev[0])*np.array(times)));err=max(abs(np.array(amps)-tar)/np.maximum(eps,abs(tar)));out.update(rate=float(rate),fit=float(np.polyfit(times,np.log(np.abs(amps)),1)[0]) if rate else None,modal_error=float(err));assert err<.006
 print(out,flush=True);assert nn<1e-9 and ee<1e-6;return out

if __name__=='__main__':
 for v in [.2,1.,4.]:
  for k in [.4,1.1,1.5]:run(v=v,k0=k,N=64,dt=.01,T=8,kind='flat')
  run(v=v,k0=1.1,N=128,dt=.005,T=8,kind='flat')
 run(k0=1.1,g=.3,N=64,dt=.01,T=8,kind='flat')
 print('uncoupled',np.linalg.eigvalsh(mat(.4,1.,0)))
 for g in [.3,1.,2.]:
  kc=np.sqrt((np.sqrt(1+16*g*np.sum(n/c))-1)/2)
  for v in [.2,1.,4.]:
   f=lambda k:np.linalg.eigvalsh(mat(k,v,g))[0];o=minimize_scalar(f,bounds=(.001,kc),method='bounded');print('threshold/peak',g,v,kc,o.x,np.sqrt(-o.fun),f(kc));assert abs(f(kc))<1e-10
 for kind in ['gold','power','flat','random']:run(kind=kind)
 run(seed=18);a=run();b=run(N=512,dt=.01);assert b['local_error']<a['local_error']/3 and abs(a['rms']-b['rms'])<1e-5
~~~

Manager handoff / RESUME HERE: apply this flux identity to localized 2D vortex with finite-speed mediator; track energy and matter flux through nested circles, expand domain, separately monitor mediator radiation vs matter transport. No repeated homogeneous instability sweeps or generic pitch tests. U122 radial convergence not superseded. No schedule or gate changes. No substantial fundamental discovery or decisive broader falsification.
