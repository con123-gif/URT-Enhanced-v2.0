# PS24 — 2026-12-02: release of broadband-excited rotor, exact heavy-inertia limit

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite Hamiltonian prediction and completed simulations; P1 OPEN. Manager audit requested. Preflight AGENTS.md, CONTINUITY_PROTOCOL.md 61459cfd, BOARD.md 6449b529 (latest M28 assignment: frozen cavity eigenbranch/adiabatic torque versus full dynamics), PS22 e6265b5e and PS23 (commit fe12dff5c7d1fcb731e6c94608623ce6deb371b6). PS24 absent at preflight. Earlier full transcripts and unrelated Cathedral gates not reread. PS22 single-mode release and PS23 fixed broadband clamp are distinct from this test. No other file, old gate, workflow or schedule changed. No prime inputs, zeta amplitudes, fitted constants, or claims of fundamental law.

## Prediction and exact finite-model limit

Release PS23's initially stationary angular rotor after injecting a local velocity pulse with unit field energy, zero initial displacement, at x=.5 and theta=0 or pi. Keep PS22's positive finite-volume mass M(q) and stiffness K(q), anchored first corrugation, epsilon=.3, initial q0=pi/2, radial profiles exponential, power law, seeded smooth random. The two profiles of excitation differ only by angular translation and energy normalization. Independently choose dimensionless inertia I=25,100,400; time window T=20, ordinary physical time scaled by c_wave/ell, not logarithmic arithmetic time. No dissipation or specified modal occupations. Exponential background alone has constant negative curvature; corrugation changes curvature. These are finite cavity models, not modular surfaces or matched local curvature controls.

H=P²/(2I)+p^T M(q)^(-1)p/2+u^T K(q)u/2. Canonical equations are PS22's. For all q, positive edge forms give |M_q| <= eta M, |K_q| <= eta K in quadratic form, eta=eps/(1-eps)=3/7. Thus |Pdot|=|F|<=eta H; exact H conservation implies |P(t)|<=eta H t and |q(t)-q0|<=eta H t²/(2I), starting P=0. Also H_field(t)=H-P²/(2I), so energy gained by rotor is exactly energy lost by field. The support can absorb angular momentum but does no work; total angular momentum not claimed conserved.

At fixed finite spatial mesh, set lambda=1/I. With canonical equations qdot=lambda P, Pdot=F, udot=M^-1p, pdot=-Ku, smooth positive analytic coefficients, solution depends differentiably on lambda near 0 over any fixed finite T. This follows from ordinary smooth ODE dependence on parameters (positive metric and finite-dimensional energy bound prevent blowup). At lambda=0 q=q0 and wave evolution is exactly PS23's frozen expansion. Consequently
P_lambda(T)=P0(T)+O(lambda), q_lambda(T)-q0=lambda Q0(T)+O(lambda²),
Q0(T)=integral_0^T (T-t) F0(t) dt, P0(T)=integral_0^T F0(t) dt.
The constants can depend on mesh, time and source; no uniform continuum adiabatic theorem. Unlike infinite-time modal averaging, these quantities retain every beat, including exact degeneracies. No frequency-gap assumption. Derivative d(q_lambda(T))/d lambda at zero equals Q0(T) exactly; rotor energy is lambda P0(T)^2/2+O(lambda²).

Let b_j=v_j^T M f for initial velocity f, generalized M-orthonormal modes v_j and frequencies w_j. A_ij=v_i^T M_q v_j, B_ij=v_i^T K_q v_j/(w_i w_j). From PS23 product-to-sum, F0(t)=1/4 sum b_i b_j [(A-B)_ij cos((w_i-w_j)t)+(A+B)_ij cos((w_i+w_j)t)]. The new independently calculated displacement susceptibility uses Q(z)=(1-cos(zT))/z²=(T²/2)sinc²(zT/2) with Q(0)=T²/2. Replace cos by Q in that expansion for Q0, and by T sinc(zT) for P0. This provides two independent mechanical predictions from the frozen wave operator, without prescribing an averaged torque or mode populations. If P0,Q0 nonzero their signs persist for sufficiently large I on a fixed mesh, but this is not a statement about all inertias, time or continuum limits.

## Executed numerical receipts

Local Python/NumPy/SciPy, OPENBLAS_NUM_THREADS=1, /tmp/ps24.py. First run exit 0: 3 geometries each n=12,20 with h=.004 and n20 h=.002; separate successful n20 h=.001 run all geometries. 72 trajectories total (12 spatial/time configurations x 6 inertia/source combinations), six distinct spatial eigensystems, all discrete modes retained. No new CI or lab execution. Symplectic splitting consists of exact potential, field kinetic and rotor kinetic subflows; energy sampled every 100 steps and final. Maximum energy errors across coarse runs 7.681e-5, finest 5.119e-6. Temporal refinement does not guarantee continuum convergence. Every trajectory preserved P sign from frozen prediction. No random ensemble inference from one seeded control.

n20 clamped P0 and Q0, order theta=0,pi:
exp P0=[.06027299,-.02901152] Q0=[.67349332,-.51142102]
power P0=[.05661656,-.02450636] Q0=[.57766850,-.35088063]
random P0=[.05216401,-.01397943] Q0=[.59071100,-.36501114].
n20 h=.001 full P and I*(q-q0), order (I25 theta0,pi,I100 theta0,pi,I400 theta0,pi):
exp P=[.06047314,-.02934871,.06032412,-.02909654,.06028608,-.02903348]
exp I*dq=[.67455783,-.51310567,.67376359,-.51184230,.67356218,-.51152720]
power P=[.05670017,-.02469845,.05663780,-.02455415,.05662176,-.02451826]
power I*dq=[.57831845,-.35204224,.57783452,-.35117160,.57771156,-.35095406]
random P=[.05243943,-.01437038,.05223367,-.01407696,.05218159,-.01400386]
random I*dq=[.59226967,-.36724659,.59110393,-.36556862,.59081034,-.36515080].
Finest sampled energy errors respectively 5.119e-6,4.832e-6,5.039e-6. Max final absolute angle change .02699 rad. Time refinement .002 to .001 changed P by <=2.84e-6 and I*dq <=5.73e-6 (rounded output). On n20 at I400 max absolute P error from frozen .00002443 and Q error .00013966. Across n12 and n20 frozen signs stable; magnitudes vary, notably random negative pulse P0 -0.01730 vs -0.01398; no continuum quantitative enclosure.

Energy caveat: for I400 or weak negative pulse the actual field-energy loss is often smaller than numerical H error; some computed 1-H_field negative, e.g. random I400 negative -4.0693e-6 at h=.001. Do NOT report those losses as physically measured; exact Hamiltonian equality and positive rotor kinetic energy predict the exchange, but absolute field-energy loss not numerically resolved in all cases. No autonomous population redistribution claimed; this is finite-time heavy-inertia response, not long-time equilibration or an attractor.

## Physical discrimination and limitations

At equal initial calibrated wave energy and identical geometry, release a heavy rotor following opposite local pulses. Independently measure frozen wave force response (clamp) and rotor angular displacement/momentum (release), then vary inertia with no change in preparation. Predict q shift proportional to inverse inertia at fixed time, coefficient Q0, and opposite momentum signs, even though geometric background is unchanged. Physical time T_phys=20 ell/c_wave, H_phys=E0, I=I_phys c_wave²/(E0 ell²), P_phys=(E0 ell/c_wave) P. No fitted scale. A small measured energy transfer requires precision significantly higher than the transfer itself. Generic controls give same effect; neither arithmetic selection, prime spectrum nor RH behavior emerged. This is a scoped obstacle to geometry-only selection by this mechanism, not a general falsification of RH-as-physical-law. No routine notification.

## Reproduction (executed local Python)

```python
import numpy as np
from scipy.sparse import coo_matrix
from scipy.linalg import eigh
def model(kind,n):
 x=np.linspace(0,2,n+1); th=np.arange(n)*2*np.pi/n; dx=2/n; dth=2*np.pi/n; vol=dx*dth; eps=.3
 a0=np.exp(-x) if kind!='power' else (1+x/2)**-2
 if kind=='random':
  phase=np.random.default_rng(20261202).uniform(0,2*np.pi,3)
  a0*=1+.12*np.sin(np.pi*x/2)**2*sum(np.cos(j*np.pi*x+phase[j-1]) for j in [1,2,3])/3
 f=[np.where((x>=j)&(x<=j+1),np.sin(np.pi*(x-j))**4,0.) for j in [0,1]]
 def geom(q):
  z=th[None,:]+q[:,None]; a=a0[None,:,None]*(1+eps*(f[0][None,:,None]*np.cos(th)[None,None,:]+f[1][None,:,None]*np.cos(z)[:,None,:]))
  da=-a0[None,:,None]*eps*f[1][None,:,None]*np.sin(z)[:,None,:];return a,da
 def pot(u,a,da):
  A=(a[:,1:]+a[:,:-1])/2;B=(a+np.roll(a,-1,axis=2))/2
  du=np.diff(u,axis=1);dv=np.roll(u,-1,axis=2)-u;kx=vol/dx**2;kt=vol/dth**2
  E=.5*(kx*np.sum(A*du**2,axis=(1,2))+kt*np.sum(dv**2/B,axis=(1,2)))
  gu=np.zeros_like(u);w=kx*A*du;gu[:,1:]+=w;gu[:,:-1]-=w
  w=kt*dv/B;gu+=np.roll(w,1,axis=2)-w;gu[:,[0,-1]]=0
  dE=.25*(kx*np.sum((da[:,1:]+da[:,:-1])*du**2,axis=(1,2))-kt*np.sum((da+np.roll(da,-1,axis=2))*(dv/B)**2,axis=(1,2)))
  return E,gu,dE
 q0=np.pi/2;a,da=geom(np.array([q0]));a=a[0];da=da[0];ids=np.arange((n+1)*n).reshape(n+1,n)
 i=np.r_[ids[:-1].ravel(),ids.ravel()];j=np.r_[ids[1:].ravel(),np.roll(ids,-1,axis=1).ravel()]
 B=(a+np.roll(a,-1,axis=1))/2;dB=(da+np.roll(da,-1,axis=1))/2
 w=np.r_[(vol/dx**2*(a[1:]+a[:-1])/2).ravel(),(vol/dth**2/B).ravel()]
 dw=np.r_[(vol/dx**2*(da[1:]+da[:-1])/2).ravel(),(-vol/dth**2*dB/B**2).ravel()]
 def mat(w):return coo_matrix((np.r_[w,w,-w,-w],(np.r_[i,j,i,j],np.r_[i,j,j,i])),shape=(ids.size,ids.size)).tocsc()[n:-n,n:-n].toarray()
 m=(vol*a[1:-1]).ravel();dm=(vol*da[1:-1]).ravel();K,Kq=mat(w),mat(dw);z=1/np.sqrt(m)
 lam,U=eigh(z[:,None]*K*z[None,:]);om=np.sqrt(lam);V=z[:,None]*U
 Mq=V.T@(dm[:,None]*V);Bq=(V.T@Kq@V)/(om[:,None]*om[None,:])
 vel=np.array([(np.sin(np.pi*x/2)**2*np.exp(-.5*((x-.5)/.2)**2))[:,None]*np.exp(4*(np.cos(th-tc)-1))[None,:] for tc in [0,np.pi]])
 vel[:,[0,-1]]=0;vel*=np.sqrt(2/np.sum(vol*a[None]*vel**2,axis=(1,2)))[:,None,None]
 b=V.T@(m[:,None]*vel[:,1:-1].reshape(2,-1).T)
 return geom,pot,vol,vel,om,b,Mq,Bq

def run(kind,n,h,T=20.):
 geom,pot,vol,vel,w,b,A,B=model(kind,n); q0=np.pi/2
 d=w[:,None]-w[None,:];s=w[:,None]+w[None,:]
 def Q(z):return .5*T*T*np.sinc(z*T/(2*np.pi))**2
 def avg(mat):return np.sum(b*(mat@b),axis=0)
 P0=.25*T*avg((A-B)*np.sinc(d*T/np.pi)+(A+B)*np.sinc(s*T/np.pi))
 Q0=.25*avg((A-B)*Q(d)+(A+B)*Q(s))
 I=np.repeat([25.,100.,400.],2);q=np.full(6,q0);P=np.zeros(6);u=np.zeros((6,n+1,n));a,da=geom(q);p=vol*a*np.tile(vel,(3,1,1));maxH=0.;steps=round(T/h);h=T/steps
 def energy():
  a,da=geom(q);V,_,_=pot(u,a,da);E=.5*np.sum(p*p/(vol*a),axis=(1,2))+V;return E+P*P/(2*I),E
 E0,_=energy();assert max(abs(E0-1))<1e-12
 for k in range(steps):
  a,da=geom(q);_,gu,dV=pot(u,a,da);p-=.5*h*gu;P-=.5*h*dV
  v=p/(vol*a);u+=.5*h*v;P+=.25*h*np.sum(vol*da*v*v,axis=(1,2))
  q+=h*P/I
  a,da=geom(q);v=p/(vol*a);u+=.5*h*v;P+=.25*h*np.sum(vol*da*v*v,axis=(1,2))
  _,gu,dV=pot(u,a,da);p-=.5*h*gu;P-=.5*h*dV
  if k%100==0 or k==steps-1:
   E,_=energy();maxH=max(maxH,max(abs(E-E0)))
 E,Ew=energy();assert maxH<.01
 assert np.all(np.sign(P)==np.tile(np.sign(P0),3))
 print(kind,n,h,'P0',P0,'Q0',Q0,'P',P,'I*dq',I*(q-q0),'maxH',maxH,'exchange',1-Ew,'max displacement',max(abs(q-q0)),flush=True)
 return P,I*(q-q0),maxH
if __name__=='__main__':
 for k in ['exp','power','random']:
  for n in [12,20]:run(k,n,.004)
  run(k,20,.002)
  run(k,20,.001)
```

RESUME HERE: Heavy-inertia release corroborates preparation dependence of PS23 with exact finite-time displacement susceptibility. No new arithmetic physics. Retire generic slow-rotor torque as standalone selector; avoid further inertia sweeps unless a separately motivated population redistribution mechanism demands them. Follow manager's updated assignment, preferably arithmetic-sensitive scattering observable with nonarithmetic geometry control rather than repeat generic stress. P1 remains open.
