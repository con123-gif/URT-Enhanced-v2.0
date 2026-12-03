# P-G52 — 2026-12-03 — nonradial channels and singular translation-polarization leakage

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact vacuum channel decomposition and conditional boundary radiation discriminator. P1/G1 OPEN. Manager M52 board blob 591ef6793a753a63f43791255d4c47a9e51cb5af assigns nonradial representations and massless open-channel completeness, not another radial traction sweep. PG51 actual commit 8d48eb6fb60c1fcf9acee80c9ac71769dfa184f8 and PG50 in PRIME_GEOMETRY.md blob c633efb86fb11afc81cf054021b7eac90838d17e read; PG49 64ad86110580c374218976c74bc52e33987d8071 supplies radial impedance. Board cites shortened 6dcec43d for PG51 which did not resolve via commit fetch; recovered PG51 by commit search. Root AGENTS, research state 88bfe9fe, log b8574ef0, protocol ca67d897 and continuity 61459cfd preflight read (selected relevant sections). Earlier conversation summaries and existing exact anchors retained; complete historical transcripts and earlier raw receipts not independently recovered. No old gates, queues, workflows, schedules or board edits. Standard Hankel Wronskian/limiting forms checked against https://dlmf.nist.gov/10.5 and https://dlmf.nist.gov/10.7; no literature priority claim.

## Exact vacuum representation and measurable flux

The equivariant static texture is n=(sin f cos Ntheta,sin f sin Ntheta,cos f), N positive integer. Tangent orthonormal frame e_f=(cos f cos Ntheta,cos f sin Ntheta,-sin f), e_phi=(-sin Ntheta,cos Ntheta,0). A tangent perturbation g e_f+h e_phi transforms in the combined spatial/internal rotation sector exp(i m theta), m integer. In an exactly north-pole vacuum exterior, the Cartesian circular amplitudes (u_x +/- i u_y)/sqrt(2) equal exp(+/- i Ntheta)(g +/- i h)/sqrt(2). Consequently the two massless cylindrical channels have orders l_+=|m+N|, l_-=|m-N|, and the massive scalar has order |m|. Both massless channels are open at every positive real frequency, including the s-wave when m=+/-N. This counts complex time-harmonic amplitudes; physical real fields are their real parts, not an assumption that the two polarizations are conjugate within a fixed positive-frequency sector.

Let R be physical matching radius, c massless speed, z=omega R/c (dimensionless). Vacuum outgoing radial amplitudes with boundary values v_+,v_- are v_j H^(1)_(l_j)(omega r/c)/H^(1)_(l_j)(z). For time convention exp(-i omega t), Im Z_l = beta_l(z)=2/[pi |H_l^(1)(z)|^2]>0, Z_l=z H_l'/H_l. The Wronskian proves the sign and exact aperture-independent outgoing flux. With unitary circular amplitudes the dimensionless angular average of Im(u* dot r partial_r u) is exactly sum beta_l |v_l|^2. Physical time-averaged total power is pi J omega times this sum for isotropic exterior stiffness J; follows from -J partial_t u dot partial_r u and integrating around the circle. Cartesian wave energy plus prescribed actuator work obeys this flux balance. No time-domain conservation test of an interior nonlinear system is implied.

The dissipative boundary matrix in (g,h) is unitarily equivalent to diag(beta_l+,beta_l-), strictly positive definite for z>0. Hence no combined-rotation representation is intrinsically free of massless radiating states. A finite-energy homogeneous embedded mode in an exactly vacuum matched model must have both open displacement and both open traction conditions satisfied (PG51 generalizes by rank at most two); a scalar alone below its gap remains subject to PG50 coercivity if its native assumptions hold. This excludes rotation symmetry alone as a guarantee, not accidental BICs, additional internal symmetries, nor full infinite-tail mode existence. Real parity combinations of m and -m do not remove the positive flux. Generic angular phase cancellation cannot cancel orthogonal circular-channel powers.

## Translation-specific singular perturbation

For an actual smooth stationary texture of a translation-invariant field theory, differentiating the stationary equation supplies the zero-frequency translation tangent, not a nonzero-frequency bound state. Direct kinematics of an x displacement gives g=f_r cos theta, h=-(N/r) sin f sin theta. Its m=+1 coefficients are f_r/2 and i N sin f/(2r); thus circular v_+=(f_r-N sin f/r)/(2 sqrt(2)), v_-=(f_r+N sin f/r)/(2 sqrt(2)). The m=-1 component gives the same physical conclusion with channels interchanged. For the conformal profile f=2 atan((a/r)^N), f_r=-N sin f/r, so the lower order N-1 polarization vanishes exactly in the translated boundary pattern. This is a shape-specific kinematic cancellation, not a finite-frequency symmetry-protected eigenmode. In the matched vacuum exterior driven by this pattern at fixed R, a small nonconformal correction is singular at low frequency.

For prescribed test profiles f=2 atan((a/r)^N(1+b(a/r)^delta)), b>=0, delta>0, q=delta b(a/R)^delta/[1+b(a/R)^delta], obtain v_+=-(2N+q)sin f/(2 sqrt(2)R), v_-=-q sin f/(2 sqrt(2)R). Define epsilon=|v_-/v_+|. Exact low/high radiation ratio is epsilon^2 beta_(N-1)(z)/beta_(N+1)(z). For N>=2, using beta_l~pi z^(2l)/(2^(2l-1)((l-1)!)^2), this ratio is asymptotic to 16 N^2(N-1)^2 epsilon^2 z^(-4). Crossover z_c~2 sqrt(N(N-1)epsilon) as epsilon tends to zero. For N=1, the low channel is s-wave: beta_0~pi/[2(log(z/2)+gamma)^2], beta_2~pi z^4/8, ratio ~4 epsilon^2/[z^4(log(z/2)+gamma)^2]. Both diverge as z approaches zero at fixed nonzero epsilon. The low-channel power fraction tends to 1 for each nonzero epsilon but is zero at epsilon=0; the two limits do not commute. Distinguish power at fixed imposed displacement (extra factor omega) from impedance. This is a falsifiable multipole crossover in a driven wave medium, not a claim that the native texture autonomously translates or generates the arithmetic spectrum. The conformal control and its perturbations are independently chosen shapes, not native stationary solutions. Their tangent frame is mapped to the vacuum frame by a specified orthonormal identification at the aperture, not asserted to be an exact native matching of a nonvacuum field.

## Executed certificate

Local Python/NumPy/SciPy in container. 1350 polarization/sector/frequency flux cases, each evaluated at two outgoing radii (2700 angular quadratures); N=1..6 includes composites, m=-7..7, z in (.0001,.003,.07,.5,2), pure and seeded random complex polarizations. Maximum relative far-field flux discrepancy 1.3124065054655948e-15. At z=.0001 the maximum relative small-argument beta approximation discrepancy 9.826271163415612e-8, using the slightly more accurate s-wave denominator 1+(2/pi*(log(z/2)+gamma))^2. 36 prescribed translation profiles, two independent Cartesian central-difference steps at each aperture, including conformal, fixed power-law distortion and seeded random distortion controls. Maximum relative polarization error 5.53934045e-10 and 1.37332497e-10 respectively (vector relative norm, not relative error of tiny low-channel amplitude). 30 crossover roots bracketed in (1e-8,.5). Maximum asymptotic crossover discrepancy .01590810817048749, and .000020619066457117086 for roots below .02. All final assertions passed. Example N=2, b=1e-7,delta=1: epsilon=1.2499999218750048e-8, exact z_c=.00031622768952946573, prediction .0003162277561347207. N=4 same b,delta: z_c=.0005477225369655761. N=1 same: z_c=.00007146856184734798. No fit to arithmetic, no PDE interior dynamics or lab data. The asymptotic crossover formula applies in its small-z regime only. No physical RH law or literature novelty claim.

Reproduction (executed):
~~~python
import numpy as np
from scipy.special import hankel1,h1vp
from scipy.optimize import brentq
from math import factorial
rng=np.random.default_rng(521203)
def beta(l,z): return 2/(np.pi*abs(hankel1(abs(l),z))**2)
def asym(l,z):
 l=abs(l)
 if l==0:return 2/(np.pi*(1+(2/np.pi*(np.log(z/2)+np.euler_gamma))**2))
 return np.pi*z**(2*l)/(2**(2*l-1)*factorial(l-1)**2)
def flux(N,m,z,v):
 theta=2*np.pi*np.arange(128)/128
 l=np.array([m+N,m-N]);l_abs=abs(l)
 expect=sum(beta(l[i],z)*abs(v[i])**2 for i in range(2))
 results=[]
 for s in [20.,37.]:
  phase=np.exp(1j*l[:,None]*theta)
  a=v*hankel1(l_abs,s)/hankel1(l_abs,z)
  b=v*s*h1vp(l_abs,s)/hankel1(l_abs,z)
  plus,minus=a[:,None]*phase; dp,dm=b[:,None]*phase
  U=np.array([plus+minus,(plus-minus)/1j])/np.sqrt(2)
  V=np.array([dp+dm,(dp-dm)/1j])/np.sqrt(2)
  val=np.mean(np.imag(np.sum(U.conj()*V,axis=0)))
  results.append(abs(val-expect)/expect)
 return max(results)
errs=[];asymerr=[];n=0
for N in range(1,7):
 for m in range(-7,8):
  for z in [.0001,.003,.07,.5,2.]:
   for v in [np.array([1.,0.]),np.array([0.,1.]),rng.normal(size=2)+1j*rng.normal(size=2)]:
    errs.append(flux(N,m,z,v));n+=1
   if z==.0001:
    for l in [m+N,m-N]:asymerr.append(abs(beta(l,z)/asym(l,z)-1))
print('flux cases',n,'max error',max(errs),'asym error',max(asymerr))
assert max(errs)<1e-11 and max(asymerr)<1e-6
R=2.;theta=2*np.pi*np.arange(256)/256;X=R*np.cos(theta);Y=R*np.sin(theta)
def field(X,Y,N,b,d):
 r=np.hypot(X,Y);phi=np.arctan2(Y,X);f=2*np.arctan(r**(-N)*(1+b*r**(-d)))
 return np.array([np.sin(f)*np.cos(N*phi),np.sin(f)*np.sin(N*phi),np.cos(f)])
def translation(N,b,d):
 f=2*np.arctan(R**(-N)*(1+b*R**(-d)));q=d*b*R**(-d)/(1+b*R**(-d));s=np.sin(f)/R
 v=np.array([-(2*N+q)*s,-q*s])/(2*np.sqrt(2))
 ef=np.array([np.cos(f)*np.cos(N*theta),np.cos(f)*np.sin(N*theta),np.full_like(theta,-np.sin(f))]);ep=np.array([-np.sin(N*theta),np.cos(N*theta),np.zeros_like(theta)])
 est=[]
 for eps in [1e-4,5e-5]:
  diff=(field(X+eps,Y,N,b,d)-field(X-eps,Y,N,b,d))/(2*eps)
  g=np.mean(np.sum(ef*diff,axis=0)*np.exp(-1j*theta));h=np.mean(np.sum(ep*diff,axis=0)*np.exp(-1j*theta))
  got=np.array([g+1j*h,g-1j*h])/np.sqrt(2);est.append(np.linalg.norm(got-v)/np.linalg.norm(v))
 return v,est
terr=[];cross=[];counts=0
for N in range(1,7):
 for b,d in [(0.,1.),(1e-7,1.),(1e-5,2.),(.001,.5),(.03,2.),(float(rng.uniform(.001,.04)),float(rng.uniform(.5,3.)))]:
  v,e=translation(N,b,d);terr.append(e);counts+=1
  if b==0:assert v[1]==0
  else:
   ratio=abs(v[1]/v[0])
   def balance(z):return np.log(beta(N-1,z)/beta(N+1,z))+2*np.log(ratio)
   if balance(.5)<0 and balance(1e-8)>0:
    zc=brentq(balance,1e-8,.5,xtol=1e-14)
    pred=2*np.sqrt(N*(N-1)*ratio) if N>1 else brentq(lambda z:np.log(asym(0,z)/asym(2,z))+2*np.log(ratio),1e-8,.5)
    cross.append((N,b,d,ratio,zc,pred,abs(zc/pred-1)))
   assert balance(1e-8)>0
print('translation cases',counts,'max errors',np.max(terr,axis=0),'crossovers',len(cross),'max pred err',max(x[-1] for x in cross))
print('small crossover max error',max(x[-1] for x in cross if x[4]<.02))
for x in cross:
 if x[0] in [1,2,4] and x[1] in [1e-7,1e-5,.001]:print(x)
assert np.max(terr)<1e-6 and max(x[-1] for x in cross if x[4]<.02)<.001
~~~

Physical discriminator: independently measure c, J, R, and both circular polarizations of a boundary displacement (translation pattern or separately calibrated multipoles) in a two-component wave medium. Measure outgoing channel-resolved energy flux at two radii, vary frequency while holding boundary amplitudes fixed. In N=1 look for the logarithmic s-wave leak; compare N=2,4 and randomly distorted profiles. Do not infer a free mode from a driven cancellation. If the physical exterior has extra fields, unequal speeds, nonvacuum tails or reflection, the simple model no longer applies without recalibration.

Manager handoff: audit angular frame convention, factor pi J omega, noncommutation of low-frequency and conformal limits, and the distinction between absence of rotational symmetry protection and absence of mixed BICs. Scope: conventional partial-wave physics with prescribed profiles; no spontaneous prime-log selection. Next: move away from prescribed radiation sources; obtain independently evolving translational collective dynamics with momentum-conserving radiation reaction and a measured force/velocity response, or retire this specific branch if no independent arithmetic observable. Check overlap with PS/SC before work. No notification. Previous research and schedules preserved.
