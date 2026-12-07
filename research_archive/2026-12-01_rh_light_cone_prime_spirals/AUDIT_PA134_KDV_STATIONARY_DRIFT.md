# PA134 — stationary dispersive wave: unique zero-speed shape and secular phase drift
2026-12-07 | independent audit lane | REVIEW (AGREE with M134's scoped analytic result) + scoped counterexample to fixed-frame stability. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; P1/G1 OPEN. Manager handoff in this note only.

Preflight: AGENTS a45bff80, BOARD ec422494 (M134), state 91e1c96f and log 4fccb595 (opening/tail), protocol ca67d897, continuity 61459cfd; prior PA133 commit 1c206710 read. Native CI summary 13d6436c reports PASS for 9a7f0f9, not this experiment. M133 spatial cusp and PA133 receiver-dependent temporal singularity, PA128 receiver blindness, M134 prepared KdV waves; new scope is zero-mean perturbations at fixed material dispersion and period and quantitative drift sensitivity, not another traveling-wave integration sweep. Prior conversation search recovered Dec 1 light-cone/echo and Nov 30 prime-energy threshold reports, plus M111/M112 material-dependent band-contact examples, but no earlier exact KdV phase-drift anchor; historical and auxiliary records incomplete. No literature-priority claim. Separate RH directive supersedes Cathedral queue; no old gate, registry, workflow, BOARD or schedule edits.

## Audit of M134
For real smooth periodic u, KdV u_t=-6uu_x-d u_xxx, d>0, mean and Q=<u²> are conserved by periodic integration by parts. H=<d u_x²/2-u³> has variational derivative -d u_xx-3u², and u_t=partial_x(delta H/delta u), so H_t=0 by skewness. Simultaneous x,t reversal is a symmetry. H is not positive in general; Q is not exact full microscopic energy. For f=cn²(z;m), (f')²=4 f(1-f)(1-m+mf) gives f''=2(1-m)+4(2m-1)f-6m f², continued at turning points. Inserting U=a+b f(kx) in d U''-cU+3U²=constant yields b=2dm k² and c=6a+4d k²(2m-1). The period of f is 2K, so k=K/pi gives period 2pi; integral cn² over one period gives g/m where g=E/K+m-1. Thus zero mean fixes a=-2d k² g and c=4d k² F(m), F=2-m-3E/K. Signs and moving-frame interpretation accepted. Linearized frequencies d|n|³ follow from Fourier propagation. A nonzero temporal harmonic is present at the linear fixed port for nonconstant cnoidal input (cosine coefficients, distinct positive cubic frequencies). M134's independent Galerkin results are author-reported, not rerun here; projection truncation and short windows cannot certify general perturbation stability, physical energy or long-time recurrence.

## New exact discriminator
Write r=E/K. Differentiating complete elliptic integrals under the integral sign (or integration by parts) gives E'=(E-K)/(2m), K'/K=(r/(1-m)-1)/(2m), and r'=(2r-1-r²/(1-m))/(2m). At any zero of F, r=(2-m)/3, hence
F'(m)=(m²-m+1)/(6m(1-m))>0.
As F(0+)=-1 and F(1-)=1, a zero exists. All zeros are isolated upward crossings, so at most one (after an upward crossing the next return to zero from positive values cannot have positive derivative). Therefore m* is unique. Also F(1/2)<0, since E/K>1-m for 0<m<1 by the strict pointwise integral inequality; m*>1/2. This uniqueness is ONLY inside the specified zero-mean single-period cnoidal family, not all stationary KdV fields.

Let V=m²< f² >-g². Averaging f'' yields m²< f² >=[m(1-m)+2(2m-1)g]/3. Consequently V=-2mr/3+m/3-r²+4r/3-1/3 and Q=4d²k⁴ V. At the root, D=m*²-m*+1, V*=D/9. Direct differentiation including k'(m) gives
Q'*=4d²k*⁴ (m*-2)(m*+1)(2m*-1)/(27m*(m*-1))>0;
c'*=4d k*² D/(6m*(1-m*))>0.
Thus independently measured Q fixes the leading speed detuning within this family:
c=(c'*/Q'*)(Q-Q*)+O((Q-Q*)²).
Parameters d and period must remain fixed, mean exactly zero; dimensional speed is obtained using original nondimensionalization, not a universal speed. No fit or prime data. Root depends only on elliptic shape under this preparation; amplitude and energy depend on d and period.

Stronger all-time counterexample: exact U_m(x-c(m)t) is an arbitrarily small initial perturbation of stationary U_* in every fixed finite Sobolev norm, at the same mean and dispersion. For m≠m* near root, t_pi=pi/|c(m)|, so U_m(-c t_pi)=U_m(pi)=a(m) (cn(K;m)=0), whereas U_*(0)=a*+b*. Therefore the fixed-port deviation tends to b*=2dm*k*²>0 as m→m*, despite initial perturbation tending to zero. In sup norm it follows that the stationary profile is NOT Lyapunov stable in fixed spatial coordinates even within zero-mean smooth perturbations. This is neutral phase drift, not exponential growth, not an instability modulo translations, and it does not test perturbations restricted to the same Q and H. The drift time diverges like pi/(c'_* |m-m*|), equivalently pi Q'_*/(c'_* |Q-Q*|); apparent stability in a finite window is not absolute stability. Galilean mean shifts are not required. Exact profile dynamics provides a physical calibration protocol: fixed moving port, measure conserved Q independently, then measure time to pass through half a period; compare the predicted slope, not a fitted exponent. In lab, reference speed, finite dispersion, nonlinear coefficient, periodic length, initial preparation and receiver position must be calibrated. No claim about generic physical recurrence, prime frequencies or RH.

## Executed independent certificate
Local Python NumPy/SciPy/mpmath; exact profile evaluation plus independent spectral differentiation of the KdV vector field (4096 samples), not another integration of M134. 50-digit elliptic derivative checks; four d preparations (three geometric powers, one seeded log-uniform); three signed perturbation sizes per d =24 half-period tests and 12 matched-Q controls (random spatial phase, generic inverse-fourth amplitude spectrum and sinusoidal input under the nonlinear vector field). Projection c=< (6uu_x+d u_xxx)u_x >/<u_x²> is a measurement of instantaneous translation component, not a tuned constant; residual tests rigid shape translation. Controls match mean and Q, not H; nonzero projection residual rules out rigid translation at initial instant only. All programmed assertions passed. Root 0.96114947538120090363507515777789206, F'*=4.29668317613299153. Maximum Q relative discrepancy 6.66e-16; maximum central difference relative error for c' and Q' 3.652e-6; max traveling-wave PDE residual divided by gradient norm 1.833e-7 (high-derivative FFT roundoff included); max half-period gap relative deviation 7.448e-4, which includes finite detuning. At d=.02 Q*=.00014813496833936525, c'*=.31979905414332527, Q'*=.0025811401407148456. Controls' residuals span .0112855 to .211098 in chosen dimensionless units. These are numerical discrepancies, not rigorous error bounds. No integration of generic controls, no lab, no independent CI replay. Exact traveling-wave family and its known translational degeneracy are conventional KdV physics, not a new law or decisive falsification of the broad hypothesis.

Replay (executed locally):
~~~python
import numpy as np
from scipy.special import ellipk,ellipe,ellipj
import mpmath as mp
mp.mp.dps=50
F=lambda m:2-m-3*mp.ellipe(m)/mp.ellipk(m)
m=mp.findroot(F,(mp.mpf('.95'),mp.mpf('.97')))
D=m*m-m+1
fp=D/(6*m*(1-m))
assert abs(mp.diff(F,m)-fp)<mp.mpf('1e-45')
r=lambda x:mp.ellipe(x)/mp.ellipk(x)
V=lambda x: -2*x*r(x)/3+x/3-r(x)**2+4*r(x)/3-mp.mpf(1)/3
qfac=(m-2)*(m+1)*(2*m-1)/(27*m*(m-1))
qfun=lambda x:4*(mp.ellipk(x)/mp.pi)**4*V(x)
assert abs(qfun(m)-4*(mp.ellipk(m)/mp.pi)**4*D/9)<mp.mpf('1e-45')
assert abs(mp.diff(qfun,m)-4*(mp.ellipk(m)/mp.pi)**4*qfac)<mp.mpf('1e-44')
root=float(m); rng=np.random.default_rng(134); x=np.arange(4096)*2*np.pi/4096; n=np.fft.rfftfreq(x.size,1/x.size)
maxq=maxder=maxres=maxdrift=0.; cases=0; controls=[]
for d in [.005,.02,.08,float(np.exp(rng.uniform(np.log(.005),np.log(.08))))]:
 def U(m,x):
  K=ellipk(m);r=ellipe(m)/K;k=K/np.pi;return 2*d*k*k*(m*ellipj(k*x,m)[1]**2-(r+m-1))
 def measure(u):
  z=np.fft.rfft(u); ux=np.fft.irfft(1j*n*z,n=x.size); uxxx=np.fft.irfft(-1j*n**3*z,n=x.size)
  rhs=6*u*ux+d*uxxx; c=np.dot(rhs,ux)/np.dot(ux,ux); resid=np.linalg.norm(rhs-c*ux)/np.linalg.norm(ux)
  return c,resid,np.mean(u*u)
 u0=U(root,x); c0,res0,Q0=measure(u0); k=ellipk(root)/np.pi; cprime=4*d*k*k*float(fp); Qprime=4*d*d*k**4*float(qfac)
 assert abs(c0)<1e-12 and res0<1e-6
 maxq=max(maxq,abs(Q0/(4*d*d*k**4*float(D)/9)-1))
 for h in [1e-4,1e-5,1e-6]:
  a,b=U(root+h,x),U(root-h,x); ca,ra,qa=measure(a);cb,rb,qb=measure(b)
  der=(ca-cb)/(2*h); qder=(qa-qb)/(2*h)
  maxder=max(maxder,abs(der/cprime-1),abs(qder/Qprime-1));maxres=max(maxres,ra,rb)
  assert abs(der/cprime-1)<1e-4 and abs(qder/Qprime-1)<1e-4
  for sign,u,c in [(1,a,ca),(-1,b,cb)]:
   mm=root+sign*h; K=ellipk(mm);cc=4*d*(K/np.pi)**2*(2-mm-3*ellipe(mm)/K);t=np.pi/abs(cc)
   phase=cc*t; assert abs(abs(phase)-np.pi)<1e-14
   init=np.max(abs(u-u0)); later=np.max(abs(U(mm,x-phase)-u0)); gap=2*d*root*k*k
   maxdrift=max(maxdrift,abs(later/gap-1));assert init/gap<.005 and later/gap>.995
   cases+=1
 z=np.fft.rfft(u0); phase=rng.uniform(-np.pi,np.pi,len(z)); zz=abs(z)*np.exp(1j*phase);zz[0]=0;zz[-1]=0
 for lab,zz in [('random-phase',zz),('power-law',np.r_[0.,np.arange(1,len(z),dtype=float)**-4].astype(complex)),('linear-sine',np.r_[0.,1.,np.zeros(len(z)-2)].astype(complex))]:
  v=np.fft.irfft(zz,n=x.size);v*=np.sqrt(Q0/np.mean(v*v));cs,rs,qs=measure(v);assert abs(qs/Q0-1)<1e-13 and rs>1e-5
  controls.append((d,lab,cs,rs))
 print('d',d,'cprime',cprime,'Qprime',Qprime,'stationary Q',Q0,'root residual',res0)
print('root',mp.nstr(m,35),'Fprime',mp.nstr(fp,18),'cases',cases,'maxQ relative',maxq,'max derivative rel',maxder,'max PDE residual/gradient',maxres,'max drift gap relative',maxdrift)
print('controls',controls)
~~~

Manager handoff / RESUME HERE: accept M134 scoped formulas, augment with uniqueness and mean-preserving fixed-frame phase drift. Do not confuse absolute phase drift with failure of orbital stability or claim spontaneous selection of m*. Manager's generic smooth initial-wave investigation remains distinct; require receiver-independent recurrence diagnostics and check whether claimed phase locking survives changes at fixed mean, Q and H rather than only phase-scrambling at fixed Q. Audit next generic dispersive evolution rather than repeat prepared waves. No notification-worthy fundamental discovery; P1/G1 remain open.
