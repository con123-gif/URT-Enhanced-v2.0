# PS22 — 2026-12-02: mode-resolved reciprocal geometry torque, opposite signs at identical metric and energy

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped finite positive-energy model, exact frozen-mode force identity, and completed local numerical trajectories. P1 OPEN; independent manager audit requested. Preflight root AGENTS.md 8db0201d, docs/CONTINUITY_PROTOCOL.md 61459cfd, BOARD.md 8872d454 (latest manager handoff explicitly asks for frozen metric eigenbranch and reciprocal rotor torque), SCATTERING.md 9a87e999, PS8 afee6e21, PS12, PS15, PS16, PS17, PS18, PS19, PS20, PS21 6ede3401; PS22 absent at preflight. Earlier complete conversations and unrelated Cathedral state/queues not freshly recovered; user superseded those assignments. No protected or old files, schedules, gates, or other specialist files changed. PS8 already tested lowest-mode trapping, so this run instead compares the sign and magnitude of mode-resolved mechanical torque at one fixed orientation and equal wave energy, not a new locking/barrier sweep. PS21 remains valid for the restricted coherent port comparison; no claim of completing its open multimode bounds. No primes, zeta values, fitted constants, or stipulated arithmetic spectrum.

## Model and falsifiable prediction

Closed scalar wave on the two-ended, angular-periodic surface ds²=ell²(dx²+a²dtheta²), x in [0,2], Dirichlet ends. a=a0(x)[1+eps(f0(x)cos(theta)+f1(x)cos(theta+q))], fj=sin^4(pi(x-j)) on [j,j+1] and zero elsewhere. The first deformation is anchored, second has one freely evolving mechanical angle q. eps=.3, I=100, initial q=pi/2, P=0, wave energy=1. Values chosen as slow-rotor design, not physical constants. Baseline a0=exp(-x), power-law control a0=(1+x/2)^(-2) as PS8, and seeded smooth randomized radial-radius perturbation of exp(-x) in the code. The corrugations change curvature: only the undeformed exponential background has constant curvature -1/ell². The control surfaces share coordinate extent and angular boundary conditions, not exactly matched surface areas/curvature. The anchored deformation is an external mechanical support and can take angular momentum; energy conservation rather than free total angular momentum is the relevant invariant. Dimensionless time tau=c_wave*t_phys/ell, energy H=H_phys/E0, I=I_phys*c_wave²/(E0 ell²), physical torque E0 times dimensionless torque.

Use the same metric quadratic form and positive finite-volume edge energies as PS8. Exact finite model Hamiltonian
H=P²/(2I)+p^T M(q)^(-1)p/2+u^T K(q)u/2.
M diagonal positive, K symmetric positive on Dirichlet degrees. Exact canonical dynamics conserve H and exchange energy reciprocally:
qdot=P/I, Pdot= (1/2)u_dot^T M_q u_dot -(1/2)u^T K_q u,
udot=M^-1 p, pdot=-Ku.
The field energy derivative is exactly -qdot Pdot. There is no phenomenological dissipative attractor. This is a phenomenological time-dependent metric wave action plus mechanical energy, not general relativity or full elasticity.

Independently solve frozen K v_j=omega_j² M v_j, v_j^T M v_j=1. Differentiate to obtain 2 omega_j omega_j'=v_j^T(K_q-omega_j² M_q)v_j. A fixed-q normal-mode preparation of energy E has u=sqrt(2E)/omega_j v_j cos(omega_j t+phase) and udot=-sqrt(2E)v_j sin(omega_j t+phase). Cycle-average exact generalized force at fixed q is -E omega_j'/omega_j. For moving q, single isolated branch and sufficiently slow evolution, leading adiabatic reduced Hamiltonian P²/(2I)+J_j omega_j(q), J_j=E/omega_j(q_initial), predicts Pdot=-J_j omega_j'(q). This adiabatic statement is approximate, not an exact invariant of the moving full system. For finite sums of distinct-frequency standing modes at fixed q, infinite-time averaging of cross terms gives sum_j -E_j omega_j'/omega_j; opposite signs therefore imply positive occupations can even yield zero mean torque at that q without a change in geometry. No mixed-mode dynamics claim. This distinguishes wave preparation from geometry selection: if two occupied branches have opposite slopes, identical energy, metric, and local wave speed are insufficient to predict the direction of induced twist. The exact statement is for fixed-q averages; full reciprocal dynamics below test persistence over a finite slow time.

## Executed local Python/NumPy/SciPy measurements

Static eigenspectrum computed for n=16,24,36,48 on all three geometries (12 central frozen spectra, 24 independent offset spectra). Eight ordered eigenbranches each, analytic Hellmann-Feynman force compared to central difference h=1e-4. Maximum error over all 96 comparisons 3.021e-11. Dirichlet potential eigenvalue normalization asserted <1e-8. Selected modes are the second and fourth ascending eigenfrequencies (1-based); first six slopes tabulated below, showing opposite signs in those branches in every mesh/control. No claim of a universal sign ordering or a rigorous continuum interval bound.

n48, first six dimensionless torques per unit wave energy:
exp [-1.33243629e-5, .00679297676, -.000714682436, -.00924360753, .00145225264, .00139897032]
power [-2.68473603e-5,.00585883412,-.00183476859,-.0100480244,.00478028611,.00808045765]
random [-1.74859441e-5,.00631330508,-.000813150002,-.00879759519,.00190350169,.00167519164].
n36/n48 mode-2 torque exp .00679286550/.00679297676, power .00584879468/.00585883412, random .00631227836/.00631330508; mode-4 exp -.00923297350/-.00924360753, power -.0100245462/-.0100480244, random -.00878606690/-.00879759519. Two phases 0,pi/2 for each branch; full canonical split evolution and independent reduced evolution from cubic interpolation of frozen frequency at 13 angle points in q0+[-.15,.15]. Integration steps per period chosen independently of outcomes. All 16 completed trajectories have the predicted sign of the mean mechanical torque. No continuum convergence theorem; spatial and time refinements for exp only, static refinements for controls.

The following vectors are ordered (mode 2 phase 0, mode 2 phase pi/2, mode 4 phase 0, mode 4 phase pi/2):
exp n24, 800 steps/period, 12 periods:
P/T [.00679067,.00679040,-.00921710,-.00921637]; reduced [.00679140,.00679140,-.00921522,-.00921522]; final q-q0 [.02219651,.02219688,-.02530575,-.02530615]; reduced [.02219955,.02219955,-.02530207,-.02530207]; maximum sampled relative H error 1.5420541e-5.
exp n36, 1600 steps/period, 12 periods:
P/T [.00679141,.00679106,-.00924765,-.00924680]; reduced [.00679211,.00679211,-.00924577,-.00924577]; final q-q0 [.02214960,.02214971,-.02532447,-.02532458]; reduced [.02215257,.02215257,-.02532083,-.02532083]; maximum sampled relative H error 3.85526924e-6. Maximum relative discrepancy in mean torque ~1.6e-4; final-angle absolute discrepancy <=3.8e-6 rad. Observation times [25.53937729,25.53937729,23.41157707,23.41157707].
power n24, 800 steps/period, 12 periods:
P/T [.00582537,.00582511,-.00996086,-.00995878]; reduced [.00582598,.00582598,-.00995968,-.00995968]; final q-q0 [.02246819,.02246859,-.02795631,-.02795675]; reduced [.02247082,.02247082,-.02795641,-.02795641]; maximum sampled relative H error 1.54205412e-5.
random n24, 800 steps/period, 6 periods:
P/T [.00630903,.00630902,-.00875695,-.00875677]; reduced [.00630998,.00630998,-.00875551,-.00875551]; final q-q0 [.00524288,.00524297,-.00599858,-.00599867]; reduced [.00524344,.00524344,-.00599811,-.00599811]; maximum sampled relative H error 1.54205412e-5.
All initial energies checked to 1e-10, q excursions below .028 radians, action proxy E_wave/(J_initial omega_frozen(q)) final relative error <8e-8. The proxy is not a mode-projection measurement; cannot certify absence of all mixing. Energy sampled every 100 steps plus final, not continuous error enclosure. First sequential all-control run hit 200 s wall-clock timeout after completing exp24, exp36, power24. No power36, random36 or 12-period random receipt claimed. Shorter random24 run executed separately and exited 0. Static sweep completed separately. No CI/laboratory run. No statistical ensemble inference from one seeded control.

Physical discrimination: measure frozen resonant frequencies and their calibrated slope as the movable corrugation angle changes while fixing first corrugation, then initialize a calibrated standing mode at same stored energy in second and fourth branches, release initially stationary heavy rotor, measure angular acceleration or momentum impulse over many periods but small mechanical angle change. Prediction signs reverse and mean torques agree with -E_phys omega'_phys/omega_phys under slow adiabatic conditions. Equal energy does not select a geometry torque sign; the three radius profiles produce the same reversal. Calibration requires resolved eigenbranches, negligible dissipation, finite support reaction and independently measured inertia. No claim of a new physical law, arithmetic geometry emergence, prime statistics or RH. This is a model-specific exclusion of occupation-independent selection by this wave-action mechanism, not a universal no-go. The dynamical selection hypothesis would need an independently derived occupation law and a geometry-specific prediction (not a fitted population or arbitrarily favored mode).

## Reproduction code (executed local operations)

Run static sweep and each completed dynamic case separately; use OPENBLAS_NUM_THREADS=1. No change to shared scripts. The following is the executed model, with replay calls restricted to completed runs.

~~~python
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh
from scipy.interpolate import CubicSpline

def setup(kind,n,eps=.3):
 x=np.linspace(0,2,n+1); dx=2/n; dth=2*np.pi/n; vol=dx*dth; th=np.arange(n)*dth
 a0=np.exp(-x) if kind!='power' else (1+x/2)**-2
 if kind=='random':
  rng=np.random.default_rng(20261202); phase=rng.uniform(0,2*np.pi,3)
  a0*=1+.12*np.sin(np.pi*x/2)**2*sum(np.cos(j*np.pi*x+phase[j-1]) for j in [1,2,3])/3
 f=[np.where((x>=j)&(x<=j+1),np.sin(np.pi*(x-j))**4,0.) for j in [0,1]]
 def geom(q):
  z=th[None,:]+q[:,None]; a=a0[None,:,None]*(1+eps*(f[0][None,:,None]*np.cos(th)[None,None,:]+f[1][None,:,None]*np.cos(z)[:,None,:]))
  da=-a0[None,:,None]*eps*f[1][None,:,None]*np.sin(z)[:,None,:];return a,da
 def pot(u,a,da):
  A=(a[:,1:]+a[:,:-1])/2; B=(a+np.roll(a,-1,axis=2))/2
  du=np.diff(u,axis=1); dv=np.roll(u,-1,axis=2)-u; kx=vol/dx**2; kt=vol/dth**2
  E=.5*(kx*np.sum(A*du**2,axis=(1,2))+kt*np.sum(dv**2/B,axis=(1,2)))
  gu=np.zeros_like(u); w=kx*A*du;gu[:,1:]+=w;gu[:,:-1]-=w
  w=kt*dv/B;gu+=np.roll(w,1,axis=2)-w;gu[:,[0,-1]]=0
  dE=.25*(kx*np.sum((da[:,1:]+da[:,:-1])*du**2,axis=(1,2))-kt*np.sum((da+np.roll(da,-1,axis=2))*(dv/B)**2,axis=(1,2)))
  return E,gu,dE
 def eig(q,k=8):
  a,da=geom(np.array([q]));a=a[0];ids=np.arange((n+1)*n).reshape(n+1,n)
  i=np.r_[ids[:-1].ravel(),ids.ravel()];j=np.r_[ids[1:].ravel(),np.roll(ids,-1,axis=1).ravel()]
  w=np.r_[(vol/dx**2*(a[1:]+a[:-1])/2).ravel(),(vol/dth**2/((a+np.roll(a,-1,axis=1))/2)).ravel()]
  mat=coo_matrix((np.r_[w,w,-w,-w],(np.r_[i,j,i,j],np.r_[i,j,j,i])),shape=(ids.size,ids.size)).tocsc()[n:-n,n:-n]
  m=vol*a[1:-1].ravel(); D=diags(1/np.sqrt(m)); mat=D@mat@D
  l,v=eigsh(mat,k=k,sigma=0,which='LM',v0=np.arange(1,len(m)+1,dtype=float)); idx=np.argsort(l); l=l[idx];v=v[:,idx]
  u=np.zeros((k,n+1,n));u[:,1:-1]=(v.T/np.sqrt(m)).reshape(k,n-1,n)
  aa=np.repeat(a[None],k,axis=0);dd=np.repeat(da,k,axis=0);E,gu,dE=pot(u,aa,dd)
  torque=-(dE-.5*l*np.sum(vol*dd*u*u,axis=(1,2)))/l
  assert np.max(np.abs(E-.5*l))<1e-8
  return np.sqrt(l),u,torque
 return geom,pot,eig,vol

def run(kind,n,stepsper,cycles=12,I=100.):
 geom,pot,eig,vol=setup(kind,n);q0=np.pi/2; w,v,tau=eig(q0);modes=np.repeat([1,3],2);phase=np.tile([0.,np.pi/2],2);om=w[modes];T=2*np.pi*cycles/om;dt=T/(stepsper*cycles);dtv=dt[:,None,None];q=np.full(len(modes),q0);P=np.zeros_like(q)
 a,da=geom(q);u=np.sqrt(2)/om[:,None,None]*np.cos(phase)[:,None,None]*v[modes];p=-np.sqrt(2)*np.sin(phase)[:,None,None]*vol*a*v[modes]
 xs=np.linspace(q0-.15,q0+.15,13);ws=np.array([eig(x)[0][modes] for x in xs]);spl=CubicSpline(xs,ws,axis=0);J=1/om
 def force(z):return -J*np.diag(spl(z,1))
 qr=q.copy();Pr=P.copy();maxH=0.;maxq=0.
 def ener():
  a,da=geom(q);V,_,_=pot(u,a,da);E=.5*np.sum(p*p/(vol*a),axis=(1,2))+V;return E+P*P/(2*I),E
 E0,_=ener();assert max(abs(E0-1))<1e-10
 for i in range(stepsper*cycles):
  a,da=geom(q);_,gu,dV=pot(u,a,da);p-=.5*dtv*gu;P-=.5*dt*dV
  vel=p/(vol*a);u+=.5*dtv*vel;P+=.25*dt*np.sum(vol*da*vel*vel,axis=(1,2))
  q+=dt*P/I
  a,da=geom(q);vel=p/(vol*a);u+=.5*dtv*vel;P+=.25*dt*np.sum(vol*da*vel*vel,axis=(1,2))
  _,gu,dV=pot(u,a,da);p-=.5*dtv*gu;P-=.5*dt*dV
  Pr+=.5*dt*force(qr);qr+=dt*Pr/I;Pr+=.5*dt*force(qr)
  if i%100==0 or i==stepsper*cycles-1:
   E,_=ener();maxH=max(maxH,max(abs(E-E0)));maxq=max(maxq,max(abs(q-q0)),max(abs(qr-q0)))
 E,Ew=ener();action=Ew/np.diag(spl(q))/J
 print('DYN',kind,n,stepsper,'T',T,'P/T',P/T,'reduced',Pr/T,'q',q-q0,'reduced q',qr-q0,'H error',maxH,'J proxy',action-1,'maxq',maxq,flush=True)
 assert maxq<.15 and maxH<.0001
 assert np.all(np.sign(P)==np.sign(tau[modes]))
 return P/T,Pr/T

if __name__=='__main__':
 for kind in ['exp','power','random']:
  for n in [16,24,36,48]:
   g,p,e,v=setup(kind,n);w,u,f=e(np.pi/2);h=1e-4
   wp=e(np.pi/2+h)[0];wm=e(np.pi/2-h)[0];fd=-(wp-wm)/(2*h*w)
   print(kind,n,'w',w[:6],'torque',f[:6],'err',max(abs(fd-f)),flush=True)
 # Execute separately with adequate wall time:
 # run('exp',24,800); run('exp',36,1600)
 # run('power',24,800); run('random',24,800,cycles=6)
~~~

RESUME HERE: do not repeat generic lowest-mode trapping or torque sweeps. Occupation-dependent torque sign is established for the chosen finite model; P1 remains open. Next possible discriminating step only if independently motivated: derive a physically specified conserved-population or thermal wave ensemble (not assigned based on desired twist) and test its total generalized torque under a marked geometry perturbation; coordinate with manager to avoid duplicate full trace or earlier PS11 vacuum mechanism. Alternatively return to PS21's open native multimode calibration bound if manager assigns it. No routine user notification; manager to audit significance and choose direction. 
