# PS106 — 2026-12-06 — covariant gauge torque and hard-mode pulse leakage

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped action, perturbative prediction and executed compact controls. P1 remains OPEN. Manager audit requested. No notification-level discovery.

Preflight: AGENTS.md a45bff80; BOARD.md 7ab48088 (initial ledger and M117 tail; M116 scattering assignment metric eigenbranch torque); PS105 c46be908, commit f05d2ea8f9ed809ea11e8caeae0e29453abe0109; PS104 4adc1865, commit b48222bb99b5300cbac79530256f68857a19d732; RESEARCH_STATE 91e1c96f and RESEARCH_LOG 4fccb595 heads, protocol ca67d897, continuity 61459cfd; CI summary d8431330 pertains to other work, not this test. Recovered conversation excerpts 26 Nov and 30 Nov–1 Dec: modular scattering, logarithmic echo, golden tunnel dilation, no established autonomous gauge-wave mechanism. Full raw histories not recovered. This continues PS105's fixed-metric harmonic gauge coordinate, not a new metric deformation; manager's broader metric eigenbranch assignment remains unpaid. No edits to prior files, board, registry, protected workflows, gates or schedules. One specialist file.

## Covariant action and exact torque

On the PS104 fixed finite-area hyperbolic punctured torus (unit curvature radius), use the physical time unit ell/c_wave, dimensionless position and time, complex scalar u, and a real harmonic one-form a with specified handle periods and zero cusp period, drawn from the holomorphic differential on its compactification. The connection is x(t)a, with dimensionless Wilson coordinate x. In these units, choose energy units and an independent positive gauge inertia I. All numerical runs below set I=1, not a measured or derived physical constant. The reduced temporal-gauge action is

L= (I xdot^2 + ||udot||^2 - ||(D+x a)u||^2)/2, D=-i d.

Norms are the Riemannian L2 norms, with the complex scalar treated as two real components. Then H(x)=H0+x V1+x^2 V2, H0=D*D, V1=D*a+a*D, V2=|a|_g^2, and

uddot=-H(x)u, I xddot=-Re <u,(V1+2x V2)u>/2.

E_wave=(||udot||^2+<u,H(x)u>)/2; dE_wave/dt=xdot <u,H'(x)u>/2; E_total=E_wave+I xdot^2/2 conserved in autonomous dynamics. In an external pulse the same term is driver work, not conserved wave energy. This is a projected harmonic gauge-coordinate model, not full Maxwell-scalar dynamics: Gauss constraint, other connection modes, charge coupling and their feedback have not been integrated out. A Maxwell kinetic term restricted to a would give an inertia proportional to ||a||^2 with a coupling normalization still needed. No new fundamental constants inferred.

For finite Galerkin system let instantaneous eigenbasis U(x) be smooth locally, orthonormal in fixed mass metric, u=U c. Then C=U* Udot is skew-Hermitian and

cddot+2C cdot+(Cdot+C^2+diag(lambda))c=0.

For distinct eigenvalues C_mn=xdot <e_m,H'(x)e_n>/(lambda_n-lambda_m), m != n. Thus independent single-mode equations omit a derivative interaction even for diagonal instantaneous stiffness. On the full cusp use a spectral projection/resolvent, not a discrete basis for the continuum.

The normalized constant e0=1/sqrt(area) obeys H0 e0=0 and V1 e0=0 because a is co-closed. Let Q=1-|e0><e0|, F=Q V2 e0. Isolated simple zero and bounded a imply local stationary eigenvector e(x)=e0-x^2 (H0|Q)^(-1)F+O(x^3) in suitable norm (choose normalized phase), so e'(0)=0. Its leading derivative mixing is linear in x, not constant. The norm of a is bounded on the PS104 surface: in puncture coordinate z its holomorphic differential extends, while hyperbolic metric ~|dz|^2/(|z|^2 log^2|z|), hence norm tends to zero at the cusp. Moreover |a| cannot be constant nonzero on any open patch where a is nonzero: in conformal coordinates g=e^(2v)|dz|^2, log |a|_g^2=log |f|^2-2v with f holomorphic nonzero, and flat Laplacian of this logarithm equals -2e^(2v) for curvature -1. Therefore F != 0 on the actual hyperbolic geometry, irrespective of arithmeticity. Constant-norm flat control has F=0. This does not require the old zeta scattering coefficient or prime data. Background magnetic Laplacian convention and sensitivity of cusp spectrum to cusp holonomy: Morame and Truc, arXiv:1004.5291 (not a derivation of our pulse result); here zero cusp period and the unperturbed spectrum's continuum starts at 1/4 as in PS104.

## Concrete pulse spectroscopy prediction

Prepare u(0)=e0, udot(0)=0, prescribe x(t)=eps f(t) with f(0)=f(T)=0. Use f(t)=sin(pi t/T) on the measurement interval. For fixed T and small eps, the order-eps term vanishes exactly, and Q u at leading order solves vddot+H0 v=-f(t)^2 F, v(0)=vdot(0)=0, with Q u=eps^2 v+O(eps^3). This follows by differentiating the finite-time wave equation twice at eps=0; Duhamel in the energy space also justifies the expansion for the bounded smooth cusp connection with first-order V1 relatively bounded by the energy norm. At T the field operator returns to H0, so the hard-mode energy has the leading coefficient

lim_(eps -> 0) E_Q(T)/eps^4 = (1/2) int_(lambda>0) |int_0^T f(t)^2 exp(i sqrt(lambda)t) dt|^2 d< F, P_H0(lambda) F >.

Proof: v(T)=-int sin(sqrt(H0)(T-t))/sqrt(H0) f(t)^2 F dt and vdot uses cosine. Sum squared energy norms via the spectral theorem. For a finite discrete spectrum the integral is the sum over positive modes. The coefficient is strictly positive for some pulse duration whenever F != 0: select a finite spectral band of positive measure and T small enough that the real part of the inner transform is positive throughout that band. For fixed sine pulse shape, for any fixed positive lambda the transform as a function of T is analytic and not identically zero, so Fubini implies a positive coefficient for almost every T. On finite Galerkin matrices the energy is even under eps -> -eps (complex conjugation of physical field), analytic, hence next possible correction O(eps^6). The leading relation alone is claimed for the continuum. It measures excitation of the orthogonal spectral sector, not all of it outgoing cusp radiation; bound excited modes may contribute. No claim of RH-scale decay or of an arithmetic-specific spectral weight.

This is a falsifiable departure from PS105 scalar reduction: a pulse that starts and ends at trivial holonomy still deposits finite hard-mode energy in a nonuniform membrane. In a uniform flat control no hard-mode energy can be generated from the constant mode at any amplitude because it is an invariant Fourier subspace. At fixed mass and G, nonuniform mass changes the spectral measure, even though the leading soft-mode stiffness q/(2pi) is the same. In physical units frequencies are (c_wave/ell)sqrt(lambda), durations multiply ell/c_wave. Calibrate pulse, wave speed and Wilson coordinate independently; measure total injected work and partition the final field into constant versus orthogonal modes; vary eps by two (predict factor 16 at leading order) and T (predict the independently computed spectral weight). Energy accounting includes initial classical nonzero constant field; not vacuum particle creation. Negative curvature forces nonzero F, but nonarithmetic variable densities and other hyperbolic surfaces do likewise. No selection of prime frequencies or arithmetic shape.

## Executed control experiment

Local container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1. Unit coordinate-area periodic torus with G=2/sqrt(3)[[1,-1/2],[-1/2,1]], handle direction d=(1,0), total conformal mass 2pi. Fourier cutoffs L=2,3 (25,49 complex modes), quadrature grid 96^2. Generalized eigensystem of actual compact conformal membrane K0,M, not the singular hyperbolic density; controls uniform, bounded power profile (1+.6cos)^2 and seeded positive random Fourier density. 36 driven wave integrations, six autonomous integrations; six generalized eigensystems. Pulse durations .8,1.3; eps .2,.1,.05. All programmed assertions passed first run. Uniform control E_Q exactly zero in the computation. For fine L=3 and eps=.05, E_Q/eps^4 and independent spectral prediction:
- power T=.8: .00185878911402 vs .00185878773074; T=1.3: .00271898301900 vs .00271875993546.
- random T=.8: .00106442906741 vs .00106446889717; T=1.3: .00193786617648 vs .00193797989476.
Maximum relative leading-coefficient discrepancy across both cutoffs at eps=.05: 9.209e-5. Maximum coefficient change under cutoff refinement 2.332%; thus agreement between perturbation and integration at a fixed cutoff is not continuum accuracy. Max driver-work error 2.103e-14; max sampled autonomous total-energy error 6.612e-12. Autonomous endpoint x(3),xdot(3) fine uniform (.677280578384,.096118727519), power (.678261387077,.097477298463), random (.678094083832,.097357073376). This measures reciprocal gauge force over a finite trajectory, not asymptotic selection. Same leading stiffness verified in all six models. No fitted values or zeta data used. Chosen geometry controls, finite mode cutoff, duration, eps, tolerances, density and seed are investigator-selected. No direct hyperbolic numerical wave evolution, no rigorous error enclosure, no full gauge theory, no lab validation or independent audit.

Replay (executed locally):
~~~python
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import solve_ivp
from numpy.polynomial.legendre import leggauss
G=2/np.sqrt(3)*np.array([[1,-.5],[-.5,1.]])
d=np.array([1.,0.]); q=d@G@d
def model(kind,L):
 N=96;x,y=np.meshgrid(np.arange(N)/N,np.arange(N)/N,indexing='ij')
 rng=np.random.default_rng(106)
 w={'uniform':np.ones_like(x),'power':(1+.6*np.cos(2*np.pi*x))**2,'random':np.exp(sum(rng.uniform(-.6,.6)*np.cos(2*np.pi*(i*x+j*y)+rng.uniform(0,2*np.pi)) for i,j in [(1,0),(0,1),(1,1),(2,1)]))}[kind]
 F=np.fft.fft2(w*(2*np.pi/w.mean()))/N**2
 k=np.array([(i,j) for i in range(-L,L+1) for j in range(-L,L+1)])
 diff=k[:,None,:]-k[None,:,:];M=F[diff[:,:,0]%N,diff[:,:,1]%N];k=2*np.pi*k
 lam,U=eigh(np.diag(np.einsum('ni,ij,nj->n',k,G,k)),M); assert abs(lam[0])<1e-10 and lam[1]>0;lam[0]=0
 V1=U.conj().T@((2*k@G@d)[:,None]*U);V2=q*U.conj().T@U
 assert np.linalg.norm(V1[:,0])<1e-10
 assert abs(V2[0,0]-q/(2*np.pi))<1e-10
 return lam,V1,V2
def pulse(data,T,eps):
 lam,A,B=data;n=len(lam);e=np.zeros(n,complex);e[0]=1
 zz,ww=leggauss(160);t=T*(zz+1)/2
 J=np.exp(1j*np.sqrt(lam[1:,None])*t)@(ww*np.sin(np.pi*t/T)**2*T/2)
 pred=.5*np.sum(abs(B[1:,0]*J)**2)
 def fun(t,y):
  u,p=y[:n],y[n:2*n];x=eps*np.sin(np.pi*t/T);v=eps*np.pi/T*np.cos(np.pi*t/T)
  return np.r_[p,-lam*u-x*(A@u)-x*x*(B@u),.5*v*np.vdot(u,A@u+2*x*(B@u)).real]
 sol=solve_ivp(fun,(0,T),np.r_[e,0*e,0j],rtol=3e-11,atol=2e-13,method='DOP853');assert sol.success
 u,p=sol.y[:n,-1],sol.y[n:2*n,-1];hard=.5*np.sum(abs(p[1:])**2+lam[1:]*abs(u[1:])**2);total=hard+.5*abs(p[0])**2
 work=sol.y[-1,-1].real;assert abs(total-work)<1e-10
 return hard,pred,abs(total-work)
def auto(data):
 lam,A,B=data;n=len(lam);e=np.zeros(n,complex);e[0]=1
 def fun(t,y):
  u,p=y[:n],y[n:2*n];x,v=y[-2:].real
  return np.r_[p,-lam*u-x*(A@u)-x*x*(B@u),v,-.5*np.vdot(u,A@u+2*x*(B@u)).real]
 def H(y):
  u,p=y[:n],y[n:2*n];x,v=y[-2:].real
  return .5*(v*v+np.vdot(p,p).real+np.vdot(u,lam*u+x*(A@u)+x*x*(B@u)).real)
 y0=np.r_[e,0*e,0.,.3];sol=solve_ivp(fun,(0,3),y0,rtol=3e-11,atol=2e-13,method='DOP853',t_eval=np.linspace(0,3,101));assert sol.success
 err=max(abs(H(y)-H(y0)) for y in sol.y.T);assert err<1e-9
 return sol.y[-2,-1].real,sol.y[-1,-1].real,err
rows={}
for kind in ['uniform','power','random']:
 for L in [2,3]:
  data=model(kind,L)
  for T in [.8,1.3]:
   for eps in [.2,.1,.05]:
    h,p,e=pulse(data,T,eps);rows[kind,L,T,eps]=(h,p)
    print(kind,L,T,eps,'E/eps4',h/eps**4,'prediction',p,'rel',abs(h/eps**4-p)/p if p>1e-15 else 0,'workerr',e)
    if kind=='uniform':assert h<1e-20
    elif eps==.05:assert abs(h/eps**4/p-1)<.015
  print('auto',kind,L,auto(data))
for kind in ['power','random']:
 for T in [.8,1.3]:
  a=rows[kind,2,T,.05][1];b=rows[kind,3,T,.05][1];print('ref',kind,T,abs(a/b-1));assert abs(a/b-1)<.06
~~~

Manager audit: verify factors of two in projected action, Duhamel differentiability, curvature argument and distinction of Q energy from actual escape. Do not promote compact controls to hyperbolic validation. RESUME HERE: derive the cusp outgoing fraction of this pulse spectrum using the actual harmonic-form source and Eisenstein overlap on the six-sheet modular torus, with source-free controls and energy balance; separate discrete from continuous measure. Alternatively if metric eigenbranch torque takes precedence, derive shape variation at fixed normalized wave action from the same covariant stress tensor, including mass-form variation, not a prescribed force. No schedules changed. No substantial new fundamental discovery or decisive broader falsification established.
