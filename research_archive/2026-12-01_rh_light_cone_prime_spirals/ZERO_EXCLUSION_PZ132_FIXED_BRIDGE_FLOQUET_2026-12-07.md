# P-Z132 — 2026-12-07 — Fixed-bridge Floquet test of charge-transfer geometry

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped variational equations and finite numerical experiment; P1/G1 OPEN. Manager audit requested. Preflight root AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD through M139, ZERO_EXCLUSION main record, P-Z130 fcbc16a10cec65a54fd1cb188287065e09a04af2 and P-Z131 5078277b98aa9f2a78d3fc62fb924adfc8b8e8c5 checked. Full historical and auxiliary records not exhausted. No old files, gates, registry, workflows or schedules changed. No CI or lab validation or novelty priority asserted.

## Fixed positive bridge: exact variational system
P-Z131's weak-bridge drift does not decide stability at fixed g. Use exactly P-Z130's two four-node quaternionic clusters with canonical positions q=(x_A,x_B,theta_A,theta_B), momenta p=(v_A,v_B,pi_A,pi_B), mass inverse D=diag(I_32,I_6/J), J=.7, bridge g>0 and scalar B trap shift d. In rotating coordinates transform both oscillator positions and momenta by exp(-bar R t), with bar=(w1+w2)/2, w_i positive eigenfrequencies of M=[[lambda+g,-g],[-g,lambda+g+d]]. Rotor coordinates unchanged. Rotating Hamiltonian H-bar C, with C=v_A^T R x_A+v_B^T R x_B. Reference oscillator coordinates a_X(t)=Re z_X u+Im z_X Ru with z=S diag(exp(i(w_j-bar)t)) S^T e_A, S diagonalizing M, momenta rotated from lab velocities. Both are exactly periodic with T=4pi/(w2-w1); the initial data are the selected positive-frequency transfer orbit, not generic data.

Let G=diag(-bar R,-bar R,0_6), Ktot=diag(K,K+dI)+g[[I,-I],[-I,I]], B=diag([K'_i a_A]_i,[K'_i a_B]_i), L=diag(1/2 a_X^T K''_ii a_X), since each spring depends on only one angle. The exact linearization is
A(t)=[[G,D],[-V(t),G]], V=[[Ktot,B],[B^T,L]].
G is skew, V symmetric, D symmetric. Therefore A^T J_s+J_s A=0 for canonical J_s=[[0,I],[-I,0]], so the monodromy is symplectic and multipliers occur in reciprocal conjugate sets. Numerical multipliers outside unit circle indicate transverse exponential growth if robust; no interval enclosure supplied. Zero-frequency neutral/Jordan directions need not be bounded. Isolated occupied cluster is at a minimum of H-sqrt(lambda)C, empty cluster has free neutral rotors; no exponential instability follows in that isolated control. In contrast the transfer orbit is not a minimum of global excess energy. These facts do not establish all-g instability. The matched flat fastest mode changes common cluster angles (not internal relative angles); detuned controls exhibit relative-angle components. No gauge claim for the common mode: bridge couples the two cluster orientations.

## Executed receipt
Local container NumPy/SciPy, OPENBLAS_NUM_THREADS=1, DOP853. 15 monodromies, 6 tighter repeat monodromies, 24 nonlinear trajectories (+/- two amplitudes across six cases), 3 isolated constant linearization controls. Matrix Hamiltonian and periodic checks asserted, successful solver, nonlinear centered difference agreed with Fv to <.003. Max observed symplectic residual 2.19e-8 at base tolerance and 1.05e-10 at tighter tolerance; max nonlinear relative difference 3.01e-5; max sampled energy/charge range 1.67e-11. Not rigorous spectral error bounds. Base (g,d) order (.15,0),(.3,0),(.6,0),(.15,.15),(.15,.6). Maximum multiplier moduli:
flat 37.58449,42.79012,52.43716,7.07738,4.74680;
power 47.27399,53.97611,64.20052,7.38253,4.34958;
random 37.21290,42.24121,51.69083,7.02770,4.91328.
Counts >1.0001 respectively flat 1,5,5,3,2; power 3,5,5,3,2; random 3,5,5,3,2. Counts are numerical not certified. Isolated max real eigensolver parts 1.35e-8,3.63e-16,1.59e-15 (first consistent with neutral Jordan roundoff). Tighter repeated maximum multipliers agreed to displayed precision. For g=.15,d=0 growth rate per reference time .03306848,.03520853,.03253833; for g=.15,d=.6 rates .02937336,.02775813,.02967841. Largest detuned-mode relative angle norm (unit real initial vector) .990887,.987711,.991736; matched .0,.002520,.000654. Complex multiplier uses a real projection and gain ||Fv||, not necessarily modulus. No fit to primes.

Physical test: calibrate same oscillator networks and bridge, prepare exact initial circular transfer velocities, release a small independently measured angle/velocity perturbation, stroboscopically compare the co-rotating state each T. Compare isolated and detuned controls, record relative angles separately from common angle, and signed local charge plus total H,C. Prediction for these parameter sets is amplification per period, not generic instability or permanent loss of locking. The parameters, geometry, J and selected initial state are investigator-selected. No independent arithmetic spectrum or fundamental law. The arithmetic tail remains unresolved. In particular finite conservative systems cannot give genuine irreversible decay merely by finite-dimensional beating. Next: retire this family as an arithmetic selector unless an independent analytic mechanism for a logarithmic mode density is supplied; investigate continuum receiver spectral density from independent dynamics rather than repeat coupling sweeps. No user notification recommended: scoped numerical instability, not broad decisive falsification.

## Reproduction (same executed model and checks, combined script)
~~~python
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
from scipy.linalg import block_diag
rng=np.random.default_rng(132)
E=np.eye(16); R=np.kron(np.eye(4),np.array([[0,-1,0,0],[1,0,0,0],[0,0,0,1],[0,0,-1,0]]))
U=np.array([[0,-1,0,0],[1,0,0,0],[0,0,0,-1],[0,0,1,0]])
V=np.array([[0,0,-1,0],[0,0,0,1],[1,0,0,0],[0,-1,0,0]])
def build(th,k,b):
 K=np.diag(np.repeat(b,4)); P=[]; Q2=[]
 for i,t in enumerate(th):
  Q=np.cos(t)*U+np.sin(t)*V; Qp=-np.sin(t)*U+np.cos(t)*V; B=E[4*(i+1):4*(i+2)]
  D=E[:4]-Q@B; Dp=-Qp@B; Dpp=Q@B
  K+=k[i]*D.T@D; P.append(k[i]*(Dp.T@D+D.T@Dp)); Q2.append(k[i]*(Dpp.T@D+2*Dp.T@Dp+D.T@Dpp))
 for i in range(1,4):
  for j in range(i+1,4):
   D=E[4*i:4*i+4]+E[4*j:4*j+4];K+=.8*D.T@D
 return K,np.array(P),np.array(Q2)
def prep(k,b):
 m=b[1:]+k+.8;d0=b[0]+sum(k)
 l=brentq(lambda l:d0-l-sum(k*k/(m-l)),0,min(m)-1e-10)
 w=k/(m-l);assert 2*max(w)<sum(w)
 a=np.arccos((w[2]**2-w[0]**2-w[1]**2)/(2*w[0]*w[1]));th=np.array([0.,a,np.angle(-(w[0]+w[1]*np.exp(1j*a)))])
 K,P,Q=build(th,k,b);ev,W=np.linalg.eigh(K);assert abs(ev[0]-l)<1e-10
 return l,th,W[:,0],K,P,Q
J=.7
N=38; RR=block_diag(R,R); Z=np.zeros((N,N)); sym=np.block([[Z,np.eye(N)],[-np.eye(N),Z]])
def run(k,b,g,d,tol=2e-9):
 l,th,u,K,P,Q=prep(k,b);M=np.array([[l+g,-g],[-g,l+g+d]]);ev,S=np.linalg.eigh(M);w=np.sqrt(ev);bar=w.mean();diff=w[1]-w[0];T=4*np.pi/diff
 D=block_diag(K,K+d*np.eye(16))+g*np.kron(np.array([[1,-1],[-1,1]]),np.eye(16)); mass=np.diag(np.r_[np.ones(32),np.ones(6)/J]); cor=block_diag(-bar*RR,np.zeros((6,6)))
 def matrix(t):
  z=S@(S[0]*np.exp(1j*(w-bar)*t)); a=z.real[:,None]*u+z.imag[:,None]*(R@u)
  B=block_diag(np.einsum('kij,j->ik',P,a[0]),np.einsum('kij,j->ik',P,a[1])); C=np.diag(np.concatenate([.5*np.einsum('i,kij,j->k',v,Q,v) for v in a])); h=np.block([[D,B],[B.T,C]])
  return np.block([[cor,mass],[-h,cor]])
 assert np.max(abs(matrix(.37).T@sym+sym@matrix(.37)))<1e-12
 assert np.max(abs(matrix(.37)-matrix(.37+T)))<1e-11
 sol=solve_ivp(lambda t,y:(matrix(t)@y.reshape(2*N,2*N)).ravel(),(0,T),np.eye(2*N).ravel(),rtol=tol,atol=tol*.01,method='DOP853');assert sol.success
 F=sol.y[:,-1].reshape(2*N,2*N); e=np.linalg.eigvals(F); mod=abs(e); err=np.max(abs(F.T@sym@F-sym)); print('case',g,d,'T',T,'max',mod.max(),'count',sum(mod>1.0001),'rate',np.log(mod.max())/T,'symerr',err,'norm',np.linalg.norm(F,2),flush=True)
 return mod.max(),F,T,th,u,w,S
profiles=[('flat',np.ones(3),np.ones(4)),('power',(1+np.arange(3))**(-.2),np.ones(4)),('random',rng.uniform(.85,1.15,3),rng.uniform(.9,1.1,4))]
for name,k,b in profiles:
 print(name)
 for g,d in [(.15,0),(.3,0),(.6,0),(.15,.15),(.15,.6)]:run(k,b,g,d)
for name,k,b in profiles:
 for g,d in [(.15,0),(.15,.6)]:
  m,F,T,th,u,w,S=run(k,b,g,d,2e-11);vals,vec=np.linalg.eig(F);idx=np.argmax(abs(vals));v=vec[:,idx];v=v*np.exp(-1j*np.angle(v[np.argmax(abs(v))]));v=v.real;v/=np.linalg.norm(v);bar=w.mean();omega=(S*w)@S.T
  z0=np.r_[u,np.zeros(16),th,th,omega[0,0]*R@u,omega[1,0]*R@u,np.zeros(6)]
  def rhs(t,z):
   a,bx,ta,tb,p,y,pa,pb=np.split(z,[16,32,35,38,54,70,73]);Ka,Pa,_=build(ta,k,b);Kb,Pb,_=build(tb,k,b+d)
   return np.r_[p-bar*R@a,y-bar*R@bx,pa/J,pb/J,-Ka@a-g*(a-bx)-bar*R@p,-Kb@bx-g*(bx-a)-bar*R@y,-.5*np.einsum('i,kij,j->k',a,Pa,a),-.5*np.einsum('i,kij,j->k',bx,Pb,bx)]
  def energy(z):
   a,bx,ta,tb,p,y,pa,pb=np.split(z,[16,32,35,38,54,70,73]);Ka,_,_=build(ta,k,b);Kb,_,_=build(tb,k,b+d)
   H=.5*(p@p+y@y+a@Ka@a+bx@Kb@bx+g*np.sum((a-bx)**2)+(pa@pa+pb@pb)/J);C=p@(R@a)+y@(R@bx);return H,C
  err=[];cons=[]
  for eps in [1e-5,1e-6]:
   ends=[]
   for s in [-1,1]:
    init=z0+s*eps*v;sol=solve_ivp(rhs,(0,T),init,rtol=2e-12,atol=2e-14,method='DOP853',t_eval=np.linspace(0,T,101));assert sol.success;ends.append(sol.y[:,-1]);en=np.array([energy(z) for z in sol.y.T]);cons.append(np.max(np.ptp(en,axis=0)))
   a=(ends[1]-ends[0])/(2*eps);target=F@v;err.append(np.linalg.norm(a-target)/np.linalg.norm(target));assert err[-1]<.003
  print('nonlinear',name,g,d,'eig',vals[idx],'angular component',np.linalg.norm(v[32:38]),'relative angle',np.linalg.norm(v[32:38].reshape(2,3)-v[32:38].reshape(2,3).mean(axis=1)[:,None]),'gain',np.linalg.norm(F@v),'errs',err,'cons',max(cons))
 l,th,u,K,P,Q=prep(k,b);bar=np.sqrt(l);D=block_diag(K,K);mass=np.diag(np.r_[np.ones(32),np.ones(6)/J]);cor=block_diag(-bar*RR,np.zeros((6,6)));B=block_diag(np.einsum('kij,j->ik',P,u),np.zeros((16,3)));C=np.diag(np.r_[.5*np.einsum('i,kij,j->k',u,Q,u),np.zeros(3)]);h=np.block([[D,B],[B.T,C]]);A=np.block([[cor,mass],[-h,cor]]);print('isolated',name,'max real eigenvalue',np.max(np.linalg.eigvals(A).real))
~~~
