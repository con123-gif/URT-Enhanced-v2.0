# P-Z42 — singular robustness obstruction for the native nonlinear multiplicative front

2026-12-03. Manager audit requested. P1/G1 remain OPEN. No user-facing notification warranted: scoped falsification of robust front exponent, not a fundamental discovery or falsification of RH-as-physics. Preflight: root AGENTS.md, BOARD.md ca3a1292 through P-M42, ZERO_EXCLUSION.md 9dcabf1b, SCATTERING.md 9a87e999, SPIRAL_INTERACTIONS.md 63cdcb79, previous P-Z41 exact commit 22d330d6a8bd6b0ff319164156e1e9a1b699579f and full note retrieved. P-Z41 explicitly identified parasitic linear leg asymmetry as an untested limitation. This is one structural robustness calculation, not another perfect flat-band parameter sweep. No claim of literature priority (P-Z41 cites Perchikov/Gendelman, DOI 10.1103/PhysRevE.96.052208, as related flat-band physics). Full historical conversations and auxiliary archives not exhaustively recovered. Separate Cathedral queue/CI/protected files not consulted or altered.

## Physical mechanism and exact result

Open chain of D+1 paired equal masses, displacements x_i,y_i. Units M, L, sqrt(M/Kref); coefficients dimensionless, energy Kref L^2. For edge i, same-leg harmonic spring K+lambda_i/2, crossed spring K-lambda_i/2; both positive if 0<=lambda_i<2K. Same-leg nonlinear spring potential g_i (delta x)^(p+1)/(p+1), p odd >=3, g_i=2^((p-1)/2) k_i, k_i>0. Positive ground K0 at interior, K0+2K at ends. Choose K=.15,K0=.4 so omega0^2=1 in these units. Physical spring sum on every edge is unchanged. No zeta, prime, or golden amplitudes/frequencies inserted. Symmetric leg exchange with sign reversal fixes the antisymmetric sector q=(x-y)/sqrt(2), s=(x+y)/sqrt(2)=0; it remains exactly invariant even with these spring imbalances. This is not generic stability off that sector.

Reduced Hamiltonian H=sum (v_i^2+q_i^2)/2 - sum lambda_i q_i q_(i+1) + sum k_i (q_(i+1)-q_i)^(p+1)/(p+1). Equivalently, positive onsite coefficient 1-lambda_(i-1)-lambda_i and ordinary positive linear/nonlinear difference springs (missing edges zero); our controls have positive onsite coefficients. Hamiltonian is conserved, and force is -q_i+lambda_i q_(i+1)+lambda_(i-1) q_(i-1)+k_i(q_(i+1)-q_i)^p-k_(i-1)(q_i-q_(i-1))^p. For this positive reduced storage convention (half incident bond energies), J_i=-(lambda_i d_i+k_i d_i^p)(v_i+v_(i+1))/2, d_i=q_(i+1)-q_i, and e'_i=J_(i-1)-J_i, missing edge currents zero. This is not the raw physical pair-bond flux; P-Z41 storage correction must be retained for that observable.

Release q_0=A>0, all other q and all v zero. On the open chain the unique path gives q_d=c_d t^r_d+O(t^(r_d+2)), c_d>0. For the first edge r_1=2, c_1=(lambda_0 A+k_0 A^p)/2. For subsequent edges i=d-1 and d>=2,

* lambda_i>0: r_d=r_(d-1)+2, c_d=lambda_i c_(d-1)/[r_d(r_d-1)].
* lambda_i=0: r_d=p r_(d-1)+2, c_d=k_i c_(d-1)^p/[r_d(r_d-1)].

Proof: analytic polynomial ODE with zero velocities gives even Taylor series. The recursively assigned weights are strictly increasing. At order n<r_d every inward force coefficient at n-2 vanishes by induction on Taylor order: either inward linear weight r_(d-1) or inward nonlinear p r_(d-1), as appropriate, is at least r_d-2. Outward terms and onsite terms have strictly larger weight than the first inward contribution, or are absent. At n=r_d the sole inward leading term gives the positive coefficient, with both terms contributing only for d=1 (weight zero). Even parity supplies the remainder. The proof does not require numerical detection of a tiny signal. Exact flat balance on every edge gives P-Z41 exponential Taylor-order growth, but any fixed positive imbalance on every edge changes it to 2d, independently of how small the imbalance is. With mixed edges the two affine maps act in spatial order and do not commute: e.g. for p=3, patterns (0,0,1) and (0,1,0) give r_3=10 and 14 respectively, with the same number of perfect bonds. Thus multiplicative delay is singular, not robust to generic arbitrarily weak *positive* dispersive leakage. No general claim about negative imbalance, interference loops, finite-time front speed, or other Hamiltonians.

## Uniform crossover prediction with a single defect

Take D=2, lambda_0=0, lambda_1=lambda>=0. Put c=k_0 A^p/2 and R=2p+2. Joint analyticity in t and lambda proves, uniformly as t->0 for lambda in a fixed sufficiently small interval,

q_2(t,lambda)=a+b+O(t^2(a+b)), a=lambda c t^4/12, b=k_1 c^p t^R/[R(R-1)].

Indeed q_2(t,0)=b+O(t^(R+2)) by the exact recurrence. The analytic difference q_2(t,lambda)-q_2(t,0) is divisible by lambda and has no t^0 or t^2 term for any lambda; its t^4 coefficient is lambda c/12, directly from the equation. Even analyticity bounds the remaining difference by O(lambda t^6), uniformly on a compact small parameter interval. The same analytic argument after differentiating gives t*qdot_2=4a+Rb+O(t^2(a+b)). Positivity makes the relative remainder controlled even in the joint limit. No RH or equivalent estimate assumed.

Define t_c=[lambda R(R-1)/(12 k_1 c^(p-1))]^(1/(2p-2)) (dimensional time requires multiplication by sqrt(M/Kref) in these units). At fixed x=t/t_c>0 and lambda->0, instantaneous displacement log-slope tends to [4+R x^(2p-2)]/[1+x^(2p-2)]; at x=1 it is p+3. For fixed lambda>0, t->0 gives slope 4; setting lambda=0 first gives R. The two orders of limits disagree. The predicted crossover depends on independently measured coefficients and launch amplitude, not on a fitted frequency. It is a local double-scaling law, not an asymptotic propagation speed or RH exponent.

## Executed numerical receipt

Local Python/NumPy with OPENBLAS_NUM_THREADS=1. 96 short-time pattern trajectories, 16 independent step refinements; 54 crossover trajectories, six independent step refinements; 200 randomized full paired-coordinate force and reduced local energy-balance checks. All final assertions passed. Max relative energy drift 7.105427357601002e-15. Pattern maximum relative leading-coefficient error .002710471615797183 at t=.01; maximum absolute two-time slope error .011742055907177473; refinement relative displacement error 1.7022941567468308e-7. Crossover maximum relative displacement error .008885766566597786, absolute instantaneous log-slope error .018071634254022584, refinement error 4.853450974451334e-12. Full physical force reduction max residual 1.1368683772161603e-12, reduced local balance residual 1.1368683772161603e-13 (absolute). No laboratory or CI execution claimed.

Uniform case p=3, t_c=.005, lambda=3.3482142857142864e-11: measured slopes at x=.5,1,2 were 4.2352869911,5.9999216681,7.7643801124 (limits 4.2352941176,6,7.7647058824). Uniform p=5, t_c=.005, lambda=2.2194602272727275e-21: measured 4.0311202852,7.9996511320,11.9678936799 (limits 4.0311284047,8,11.9688715953). The extremely small lambda cannot be represented by subtracting physical springs near K in ordinary double precision, much less assumed achievable in a real apparatus. The crossover calculation instead integrates the algebraically exact reduced force, representing lambda directly; full-coordinate force checks use independently resolvable random lambda up to .2, not these ultra-small defects. This limitation is material and numerical, not evidence of physical detectability. No fitted constants. Crossover tc grid selected in advance to sample the analytically predicted transition, not inferred from the data.

Reproduction (executed operations, output formatting shortened; NumPy only):
~~~python
import numpy as np
from itertools import product
rng=np.random.default_rng(42061203)
def force(q,p,k,l):
 d=np.diff(q); f=k*d**p+l*d
 return -(1-np.r_[0,l]-np.r_[l,0])*q+np.r_[f,0]-np.r_[0,f]
def energy(q,v,p,k,l):
 d=np.diff(q)
 return .5*np.sum(v*v+(1-np.r_[0,l]-np.r_[l,0])*q*q)+np.sum(.5*l*d*d+k*d**(p+1)/(p+1))
def run(p,k,l,t,n,A=1.):
 q=np.zeros(len(k)+1);q[0]=A;v=q*0;E=energy(q,v,p,k,l);h=t/n;err=0
 for i in range(n):
  a=force(q,p,k,l);b=force(q+h*v/2,p,k,l);c=force(q+h*(v+h*a/2)/2,p,k,l);d=force(q+h*(v+h*b/2),p,k,l)
  q=q+h*(v+2*(v+h*a/2)+2*(v+h*b/2)+(v+h*c))/6;v=v+h*(a+2*b+2*c+d)/6
  if i%64==0 or i==n-1:err=max(err,abs(energy(q,v,p,k,l)/E-1))
 return q,v,err
def coeff(p,k,l,A=1.):
 r=0;c=A;rs=[];cs=[]
 for j,(a,b) in enumerate(zip(k,l)):
  if j==0:r=2;c=(b*c+a*c**p)/2
  elif b>0:r+=2;c=b*c/(r*(r-1))
  else:r=p*r+2;c=a*c**p/(r*(r-1))
  rs.append(r);cs.append(c)
 return np.array(rs),np.array(cs)
maxerr=maxcoef=maxslope=maxref=0.;count=0
for p in (3,5):
 for typ in range(3):
  k=np.ones(3) if typ==0 else np.arange(1,4.)**(-.5) if typ==1 else rng.uniform(.5,1.5,3)
  k/=k.mean();base=np.ones(3)*.05 if typ==0 else .05/np.arange(1,4.) if typ==1 else rng.uniform(.02,.08,3)
  for mask in product((0,1),repeat=3):
   l=base*np.array(mask);r,c=coeff(p,k,l)
   q,_,e=run(p,k,l,.01,512);Q,_,ee=run(p,k,l,.02,512);count+=2
   maxerr=max(maxerr,e,ee);rat=q[1:]/(c*.01**r);slope=np.log2(Q[1:]/q[1:]);maxcoef=max(maxcoef,max(abs(rat-1)));maxslope=max(maxslope,max(abs(slope-r)))
   assert max(abs(rat-1))<.03 and max(abs(slope-r))<.08
   if typ==0:
    qq,_,ee=run(p,k,l,.01,1024);count+=1;maxerr=max(maxerr,ee);maxref=max(maxref,max(abs(qq[1:]/q[1:]-1)))
    print('pattern',p,mask,r.tolist(),np.round(slope,7).tolist())
print('pattern',count,maxcoef,maxslope,maxref,maxerr)
assert maxref<1e-4 and maxerr<1e-10
cross=0;maxrel=maxder=0.;crossref=0.
for p in (3,5):
 for k in [np.ones(2),np.array([1.,2.])**(-.5),rng.uniform(.5,1.5,2)]:
  c1=k[0]/2;R=2*p+2
  for tc in [.005,.01,.02]:
   lam=12*k[1]*c1**(p-1)*tc**(2*p-2)/(R*(R-1));l=np.array([0.,lam]);rat=[];sl=[]
   for f in [.5,1.,2.]:
    t=f*tc;q,v,e=run(p,k,l,t,1024);cross+=1;maxerr=max(maxerr,e)
    a=lam*c1*t**4/12;b=k[1]*c1**p*t**R/(R*(R-1));rel=q[2]/(a+b)-1;der=t*v[2]/q[2];target=(4*a+R*b)/(a+b);maxrel=max(maxrel,abs(rel));maxder=max(maxder,abs(der-target));rat.append(rel);sl.append(der)
    assert abs(rel)<.02 and abs(der-target)<.04
    if f==1. and tc==.01:
     qq,vv,ee=run(p,k,l,t,2048);cross+=1;maxerr=max(maxerr,ee);crossref=max(crossref,abs(qq[2]/q[2]-1))
   print('crossover',p,k.tolist(),tc,lam,sl,rat)
print('cross',cross,maxrel,maxder,crossref,maxerr)
assert crossref<1e-5 and maxerr<1e-10
K=.15;K0=.4;mx=mb=0.
for p in (3,5):
 for _ in range(100):
  q,v=rng.normal(size=(2,4));k=rng.uniform(.5,1.5,3);l=rng.uniform(0,.2,3)*rng.integers(0,2,3)
  x=np.stack([q,-q],1)/np.sqrt(2);u=np.stack([v,-v],1)/np.sqrt(2);g=2**((p-1)/2)*k
  F=-np.array([K0+2*K,K0,K0,K0+2*K])[:,None]*x
  for j in range(3):
   B=np.array([[K+l[j]/2,K-l[j]/2],[K-l[j]/2,K+l[j]/2]])
   D=x[j+1][None,:]-x[j][:,None];F[j]+=np.sum(B*D,axis=1);F[j+1]-=np.sum(B*D,axis=0)
   G=g[j]*(x[j+1]-x[j])**p;F[j]+=G;F[j+1]-=G
  f=force(q,p,k,l);mx=max(mx,max(abs(F[:,0]*np.sqrt(2)-f)),max(abs(F.sum(1))))
  d=np.diff(q);dv=np.diff(v);s=l*d+k*d**p
  j=-s*(v[1:]+v[:-1])/2
  ed=v*(f+(1-np.r_[0,l]-np.r_[l,0])*q)+.5*(np.r_[s*dv,0]+np.r_[0,s*dv])
  mb=max(mb,max(abs(ed-(np.r_[0,j]-np.r_[j,0]))))
print('force and balance',mx,mb);assert max(mx,mb)<1e-10
~~~

## Discriminating experiment and next step

Independently calibrate the difference between same-leg and crossed stiffness (lambda), nonlinear exponent and coefficient, and grounding. Measure differential displacement and velocity in the second receiver after releasing one cell; repeat with controlled linear leakage, matched material coefficients, and changed order of imperfect bonds. Test predicted slope crossover and its dependence on A, rather than trying to extrapolate a signal below sensor floor. In actual hardware there are parasitic lower-order nonlinearities, finite precision in stiffness tuning, sensor bandwidth, dissipation and possible off-sector excitation. Need assess feasibility at much larger tc where higher-order corrections matter; no claim of experimental validation or generic off-sector stability. The positive-defect theorem removes the perfect flat-band hierarchy as a robust universal arithmetic generator in this class. It does not test all possible systems, and there is no independent prime spectrum, zeta mode, critical-line mechanism, or RH proof. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic recurrence/crossover and local certificate, manager audit outstanding. RESUME HERE: close this specific robustness question; no further flat-band sweeps. Next distinct local composition mechanism only after overlap check and latest board; seek conserved labels and actual dynamical selection rather than prescribed launch hierarchy. No old project, physical gates, protected workflows, shared board edits or schedules changed.
