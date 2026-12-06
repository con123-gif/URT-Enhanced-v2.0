# P-U112 — self-consistent variational orbital and breathing modes
2026-12-06. Manager handoff. Scoped variational calculation and local numerical experiment; PHYSICAL IDENTIFICATION PENDING, P1/G1 OPEN. Preflight: root AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd and CI summary dd3d77d1 (prior orchestrator PASS, not this test); BOARD tail M125 retains screened nonlocal orbital rotation lane. U111 ce1f5fc used prepared Gaussians for less than one orbit; U110 fixed shape only; U108/109 particle-wave gap sweeps; U8 common-centroid virial. Targeted commit search "Gaussian variational orbital breathing" returned no hits. Older auxiliary records and full historical conversation retrieval incomplete. No priority claim. This follows U111's request for independently calibrated equilibrium preparation, but uses a Gaussian variational approximation, not a stationary solution of the full PDE.

Hypothesis: reciprocal attraction, diffraction and conserved angular momentum may select an orbit and internal oscillation ratios without a prescribed spiral or clock. Use U111's dimensionless two-envelope Hamiltonian with powers P_j, radial kernel multiplier K(k)=(1+k²)^(-q), g=1 cross interaction, no external trajectory. Units length L0, time m L0²/hbar, angular momentum in units hbar times norm. Use normalized circular Gaussian density P_j exp(-|r-c_j|²/w_j²)/(pi w_j²) and a phase consisting of centroid boost plus width chirp w'_j |r-c_j|²/(2w_j). Gaussian ansatz and fixed total centroid at rest restrict dynamics; no deformation modes or radiation. Integrate the Hamiltonian over the plane. Relative distance d, reduced mass mu=P1 P2/(P1+P2); conserved angular momentum L=mu d² theta'. Radial kinetic energy is (P1 w1'^2+P2 w2'^2+mu d'^2)/2. Effective potential
V=sum_j [P_j/(2w_j²) - P_j²/(4pi) integral_0^infty k K(k) exp(-w_j² k²/2) dk]
 -g P1 P2/(2pi) integral_0^infty k K(k) exp(-(w1²+w2²)k²/4) J0(kd) dk + L²/(2mu d²).
Conservation of reduced E=kinetic+V and L follows from time independence and cyclic theta. Stationary radial configuration solves grad V=0 and rotates at Omega=L/(mu d²), not a forced trajectory. Positive Hessian gives strict local radial minimum and small-amplitude stability within this reduced manifold at fixed L. The three squared radial frequencies are generalized eigenvalues of Hessian V with mass diag(P1,P2,mu). Negative eigenvalues identify unstable directions in this ansatz. No claim about stability to general PDE perturbations.

Executed local SciPy certificate: 13 distinct parameter profiles (five equal-power L=2,4,6,8,10 plus eight controls), repeated quadrature for four reference profiles and eight actual nonlinear reduced trajectories over eight lowest-mode periods. Gauss-Legendre quadrature k in [0,16], orders 160 and 240, multi-start root finder on log coordinates; accept finite positive roots with gradient norm <1e-8 and bounds 0.1 to 30. Hessian checked against finite differences at every accepted root. All assertions passed. Initial root search missed several compact unequal-power branches; added smaller starting widths and distance, repeated the entire batch. No root at L=10, no compact root at q=.5, no accepted root for random seed 113: these are solver outcomes, NOT nonexistence results. For equal powers P1=P2=8:
L | w1=w2 | d | Omega | lowest omega/Omega | middle | highest
2 | 1.65316154 | 1.17195707 | .364037900 | .94562878 | 1.47692226 | 1.99077257
4 | 2.04210797 | 2.06715864 | .234019684 | .84861732 | 1.32966341 | 1.95950612
6 | 2.66411080 | 3.37907569 | .131369764 | .73181930 | 1.10675378 | 1.88961702
8 | 3.92650514 | 6.08845900 | .053952954 | .58113134 | .59760721 | 1.70483970
At L=2,4,6,8 a separate large-distance unstable equilibrium also found, at d=15.705787,13.774735,12.789142,12.617858 respectively. The small branch lowest eigenvalue decreases from .11850443 to .00098306. Do not infer a fold or critical L without continuation. At L=4 varying P2/P1: golden gives ratios [1.02166206,1.46299681,1.98184813], sqrt2 [.97771188,1.43382568,1.97672263], 2 [1.08507313,1.49882427,1.98877163]. The ratios are not selected by golden power ratio. q=2 control [.89455368,1.36687176,1.96322208]. Random smooth positive multiplier controls seed112 [.9510391,1.40733391,1.96641631], seed114 [.73411376,1.25910516,1.95423503]. Random multiplier is even and positive in Fourier space, not necessarily everywhere attractive in real space. Changing norms changes energy; not matched-energy controls. No actual geometric golden spiral; golden input is population ratio only. Generic power controls change the kernel exponent, not an independently generated broadband spectrum.

In nonlinear reduced simulations, perturb the compact equilibrium along the lowest mass-weighted normal eigenvector normalized to Euclidean norm one, initially zero radial velocity. Compare projection onto that same vector against epsilon cos(omega_min t). Eight periods, two amplitudes .01,.005 at each L. Maximum normalized discrepancy .0112052 and .0052914 (L=2), .0084624 and .0040430 (L=4), .0061089 and .0029514 (L=6), .0038532 and .0018844 (L=8). Max sampled absolute energy drift 3.55e-12; quadrature-order comparison asserted position differences <1e-6, eigenvalue differences <1e-7. Finite-difference Hessian tolerance 1e-5. Finite cutoff and floating-point numerics not interval bounds. No CI or lab replay. Model predicts changing radial sideband-to-orbit ratios as angular momentum varies at fixed power and screening length; measure two centroids and widths, not solely the orbital angle. No universal logarithmic spectrum or RH inference. No new fundamental discovery for promotion.

## Executed replay
Run OPENBLAS_NUM_THREADS=1 python u112.py. Python NumPy/SciPy.
~~~python
import numpy as np
from scipy.special import j0,j1,jv
from scipy.optimize import root
from scipy.linalg import eigh
from scipy.integrate import solve_ivp
from numpy.polynomial.legendre import leggauss
phi=(1+np.sqrt(5))/2

def run(ratio,q,L,order=160,g=1.,shape='screen',seed=112):
 P=np.array([8.,8.*ratio]); mu=np.prod(P)/sum(P); M=np.r_[P,mu]
 k,W=leggauss(order);k=8*(k+1);W=8*W;K=(1+k*k)**(-q)
 if shape=='random':
  a=np.random.default_rng(seed).uniform(-.25,.25,4);K=K*np.exp(sum(a[i]*np.cos((i+1)*k) for i in range(4)))
 def calc(x):
  w=x[:2];d=x[2]; b=W*k*K; A=b[:,None]*np.exp(-k[:,None]**2*w**2/2); C=b*np.exp(-k*k*sum(w*w)/4); J=j0(k*d);Jd=-k*j1(k*d); Jdd=k*k*(jv(2,k*d)-J)/2
  pref=P**2/(4*np.pi); c=g*np.prod(P)/(2*np.pi)
  V=sum(P/(2*w*w)-pref*A.sum(axis=0))-c*np.dot(C,J)+L*L/(2*mu*d*d)
  grad=np.r_[-P/w**3+pref*np.sum(A*k[:,None]**2*w,axis=0)+c*np.dot(C*J,k[:,None]**2*w/2),-c*np.dot(C,Jd)-L*L/(mu*d**3)]
  H=np.zeros((3,3));H[:2,:2]=np.diag(3*P/w**4+pref*np.sum(A*(k[:,None]**2-k[:,None]**4*w*w),axis=0));B=k[:,None]**2*w/2
  H[:2,:2]+=c*(np.eye(2)*np.dot(C*J,k*k/2)-B.T@((C*J)[:,None]*B));H[:2,2]=H[2,:2]=c*np.dot(C*Jd,B);H[2,2]=-c*np.dot(C,Jdd)+3*L*L/(mu*d**4)
  return V,grad,H
 sols=[]
 for d in [0.5,1.,2.,4.,6.,10.]:
  z=root(lambda y:calc(np.exp(y))[1],np.log([1.5,1.5/ratio**.5,d]),jac=lambda y:calc(np.exp(y))[2]*np.exp(y)[None,:])
  x=np.exp(z.x)
  if np.all(np.isfinite(x)) and np.max(x)<30 and np.min(x)>.1 and np.linalg.norm(calc(x)[1])<1e-8 and not any(np.linalg.norm(x-u)<1e-5 for u in sols):sols.append(x)
 out=[]
 for x in sorted(sols,key=lambda x:x[2]):
  V,G,H=calc(x);lam,U=eigh(H,np.diag(M));om=L/(mu*x[2]**2); fd=np.column_stack([(calc(x+1e-5*np.eye(3)[i])[1]-calc(x-1e-5*np.eye(3)[i])[1])/2e-5 for i in range(3)]); assert np.max(abs(H-fd))<1e-5
  out.append((x,lam,om,V))
  print('eq',ratio,q,L,shape,seed,'x',x,'lambda',lam,'orb',om,'ratio',np.sqrt(np.maximum(lam,0))/om,'V',V,flush=True)
 return out,calc,M
if __name__=='__main__':
 import warnings;warnings.filterwarnings('ignore')
 for L in [2.,4.,6.,8.,10.]:run(1.,1.,L)
 controls=[(phi,1.,4.,'screen',112),(np.sqrt(2),1.,4.,'screen',112),(2.,1.,4.,'screen',112),(1.,.5,4.,'screen',112),(1.,2.,4.,'screen',112)]+[(1.,1.,4.,'random',s) for s in [112,113,114]]
 for ratio,q,L,shape,seed in controls:run(ratio,q,L,shape=shape,seed=seed)
 for L in [2.,4.,6.,8.]:
  a,calc,M=run(1.,1.,L,order=160);b,_,_=run(1.,1.,L,order=240);x,lam,om,V=a[0];assert np.all(lam>0);assert np.max(abs(x-b[0][0]))<1e-6 and np.max(abs(lam-b[0][1]))<1e-7
  _,U=eigh(calc(x)[2],np.diag(M));u=U[:,0];u=u/np.linalg.norm(u);T=8*2*np.pi/np.sqrt(lam[0]);t=np.linspace(0,T,2001)
  for eps in [.01,.005]:
   y0=np.r_[x+eps*u,np.zeros(3)];sol=solve_ivp(lambda t,y:np.r_[y[3:],-calc(y[:3])[1]/M],(0,T),y0,t_eval=t,rtol=1e-10,atol=1e-12,method='DOP853');assert sol.success
   y=sol.y; E=np.array([calc(v[:3])[0]+.5*np.dot(M,v[3:]**2) for v in y.T]);err=max(abs(E-E[0]));sig=u@(y[:3]-x[:,None]); pred=eps*np.cos(np.sqrt(lam[0])*t);de=max(abs(sig-pred))/eps;assert err<1e-8 and de<.1
   print('dynamics',L,eps,'energy err',err,'normalized signal error',de,flush=True)
~~~

Manager handoff / RESUME HERE: check width kinetic term, Hessian and fixed-L stability qualification. Next distinct step use compact variational configuration as seed for rotating-frame full PDE residual minimization; test whether shape deformation or radiation destroys the reduced stable orbit before interpreting frequency statistics. Alternatively track saddle/compact branches with pseudo-arclength if manager requests threshold lane; no inferred critical law. Preserve prior notes and schedules. No changes to Cathedral gates, registry, protocols, workflows, or peer files. One append-only RH note; no independent CI run of embedded Python.
