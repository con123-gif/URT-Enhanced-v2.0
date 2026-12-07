# P-U126 — bound vortex branches, dilation stiffness and scale softening
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (exact scoped identities and executed stationary-state numerics); P1/G1 OPEN. Manager handoff. Preflight: U125 commit b1999abd880385d5bd483cf3f429894069e6d837 retrieved (static-mediator dilation obstruction for g>=1); AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD a2939a99d, CI summary 1bb9e069 PASS unrelated 5facf75. Search commits P-U126 yielded no matches; history/search index incomplete. Independent RH physics lane, not Cathedral native operator. No protected files, schedules or gates changed.

Hypothesis: finite-range causal attraction could select a localized radius and a universal stiffness at the critical threshold, and thereby motivate a logarithmic spectrum. Instead of preparing spirals, solve stationary matter + mediator equations independently. U125 units (screening length a, time ma²/hbar, selected coupling units): i psi_t=-Delta psi/2+(g rho-u)psi; u_tt=c²(Delta u-u+rho). rho=|psi|². Only mediator has strictly finite speed, matter equation nonrelativistic. No prime, zeta, or golden-ratio inputs. Controls: g=0,.5,.75, winding m=0,1, independent inverse tail length k. These are investigator-selected physical parameters, not predictions. Static mediator is exact for stationary density, not an approximation in this subsection.

Exact result for any nonzero smooth localized stationary harmonic state with static mediator on R², admissible fixed-norm dilation: E(lambda)=lambda² K+lambda² g B/2-lambda²/2 integral C(p)/(1+lambda²|p|²) dp, where B=int rho², C=|rhohat|²/(2pi)², K=int |grad f|²/2. Stationarity gives 2K+gB=int C/(1+p²)²=int u²=U. Also A=int u rho=U+int |grad u|². Consequently E=(U-A)/2=-int |grad u|²/2<0. Differentiating again yields dilation stiffness S=E''(1)=4 int |p|² C/(1+|p|²)^3>0. Thus exactly 0<S/(-E)<8 (weighted mean of 8/(1+|p|²)); S is the curvature along this one relaxed-mediator dilation path, not the entire Hessian or a dynamical frequency. No neutral stationary scale mode along that path for a finite nonzero localized profile. Limit 8 approached if normalized gradient spectral weight concentrates at p=0; not universal equality. Contrast local cubic model: exact scale-neutral stationary Townes family. This is an actual physical discriminator: quasistatic compression curvature relative to binding energy can be measured, and changing interaction range or profile changes ratio.

Independent near-threshold prediction (formal regular branch expansion in k², not existence proof): choose mu=-k²/2 and x=kr, f=k Q_k(x)/sqrt(2(1-g)), u=k² V_k(x)/(2(1-g)), g<1. Then -Delta_m Q_k+Q_k+(g Q_k²-V_k)Q_k/(1-g)=0 and (1-k² Delta_0)V_k=Q_k². At k=0 local Q satisfies -Delta_m Q+Q-Q³=0. Let Q_k=Q+k² q1+o(k²). L q1=Q Delta(Q²)/(1-g), L=-Delta_m+1-3Q². L(Q+x·grad Q)=-2Q. Pairing gives 2 int Q q1=D/(1-g), D=int |grad(Q²)|², because int(x·grad F) Delta F=0 in 2D by integration by parts. Therefore M0=int Q²/[2(1-g)], (M/M0-1)/k² -> D/[(1-g)int Q²], S/k⁴ -> D/(1-g)², k*rms -> sqrt(int x²Q²/int Q²). Coefficients independently calculated from the local cubic control, not fitted to screened branch. Radius diverges algebraically, not as a sequence of discrete golden radii. No claim about all branches or nonradial states. A quasistatic single-coordinate breathing ansatz with matter-flow inertia int r² rho would suggest omega proportional to k³ for fixed g and finite c near threshold; this is only an untested variational prediction, not a normal-mode result (mediator inertia and other modes must be included).

Executed 38 nonzero radial stationary-state BVP calculations (30 controls plus eight larger-domain/tighter-tolerance repeats), plus independent local cubic controls and auxiliary screened solves for stiffness. Radial ansatz f=e^(im theta) times real profile; write Q=x^m h to regularize origin. R=25 or 32 in scaled x, Dirichlet outer boundary, tolerance 1e-7 or 1e-8. Initial local vortex seed 1.1 exp(-x²/8) exceeded mesh budget; rejected; .65 exp(-x²/10) converged. Final all programmed assertions passed in local container. No dynamical trajectories/actual oscillation spectrum yet. Max relative virial residual 3.174e-9; S/(-E) range 5.850978–7.993527. Representative measured values below; columns m,g,k,M,rms,E,S, relative virial, mass slope, S/k⁴. Local controls list m,g,M0,predicted mass slope,predicted S/k⁴,predicted k*rms.

~~~
local 0 0 5.8504482623 5.4330171354 63.5711713174 1.0897265794
local 0 .5 11.7008965246 10.8660342708 254.2846852698 1.0897265794
local 0 .75 23.4017930492 21.7320685415 1017.1387410792 1.0897265794
local 1 0 24.1491749286 2.7362945216 132.1585101165 2.0580486429
local 1 .5 48.2983498571 5.4725890432 528.6340404662 2.0580486429
0 0 .0125 5.8554056244 87.20233330 -1.9352830e-7 1.5466028e-6 -8.52e-11 5.4230233 63.3488502
0 0 .025 5.8701700524 43.63716403 -3.0740871e-6 2.4491113e-5 -8.44e-11 5.3935806 62.6972501
0 0 .4 8.6283028520 3.07981482 -.09561308 .55943000 -4.94e-11 2.96756597 21.85273431
0 .5 .0125 11.7207207750 87.22652403 -7.7384309e-7 6.1842631e-6 -7.52e-11 10.84320356 253.30741592
0 .5 .4 24.0620289960 3.49532465 -.44922036 2.81573791 3.17e-9 6.60266312 109.98976201
0 .75 .0125 23.4810486340 87.27485707 -3.0932215e-6 2.4719945e-5 -5.49e-11 21.67508028 1012.52896063
0 .75 .4 77.3861256317 4.29402336 -2.03804326 13.87659972 -4.88e-11 14.41778747 542.05467676
1 0 .0125 24.1594851919 164.67185945 -4.0255465e-7 3.2178288e-6 -1.30e-10 2.73241986 131.80226774
1 0 .025 24.1902425415 82.37756461 -6.4048052e-6 5.1074134e-5 -1.29e-10 2.72092860 130.74978224
1 0 .4 29.8080111318 5.52056125 -.18904465 1.13056742 -9.41e-13 1.46455216 44.16278998
1 .5 .0125 48.3395826670 164.69981016 -1.6097897e-6 1.2867897e-5 -1.39e-10 5.46374739 527.06905840
1 .5 .4 71.5194334351 5.90617153 -.79364254 4.94294317 7.55e-11 3.00490126 193.08371754
~~~
Near threshold k=.0125, both independent local predictions agree within .46% across all five controls; domain+tolerance repeats at g=0 match radii and masses to better than 2e-8 absolute. Finite scale selection depends strongly on interaction and winding. U125's norm 20 lies below the limiting mass 24.149 of the computed m=1,g=0 branch; this motivates but does not establish a general nonexistence theorem at norm 20. No arithmetic frequencies, no golden/prime spiral interaction directly tested in this stationary radial lane (unlike earlier prepared comparisons). Power-law/null here is the scale-invariant cubic limit and algebraic broadening prediction, not an artificial random phase preparation, which would break radial stationarity. No stochastic controls this run. No physical identification or new fundamental law; known class of nonlinear wave equations, novelty beyond this program not checked. Finite-domain BVP residuals are numerical, not interval existence/stability certificates. No independent CI or lab replay.

## Exact executed script /tmp/u126.py
~~~python
import numpy as np
from scipy.integrate import solve_bvp,simpson

def local(m,R=25,tol=1e-8):
 x=np.linspace(0,R,501); S=np.diag([0.,-2*m-1.]); h=2.3*np.exp(-x*x/2) if m==0 else .65*np.exp(-x*x/10)
 def fun(x,y):return np.vstack((y[1],(1-x**(2*m)*y[0]**2)*y[0]))
 a=solve_bvp(fun,lambda a,b:np.array([a[1],b[0]]),x,np.vstack((h,np.gradient(h,x))),S=S,tol=tol,max_nodes=30000)
 assert a.success and np.max(a.y[0])>.05,(m,a.message,np.max(a.y[0]))
 return a

def branch(m,g,klist,R=25,tol=1e-7):
 a=local(m,R,tol/10); x=np.linspace(0,R,701); h,hp=a.sol(x); q=x**m*h; qp=x**m*hp+(m*x**(m-1)*h if m else 0); v=q*q; vp=2*q*qp
 Q=lambda x: x**m*a.sol(x)[0]
 X=np.linspace(0,R,10001); M0=np.pi/(1-g)*simpson(X*Q(X)**2,x=X)
 h0,hp0=a.sol(X); q0=X**m*h0; qp0=X**m*hp0+(m*X**(m-1)*h0 if m else 0)
 D=2*np.pi*simpson(X*(2*q0*qp0)**2,x=X); Qmass=2*(1-g)*M0
 C=D/((1-g)*Qmass); S0=D/(1-g)**2; R0=np.sqrt(2*np.pi*simpson(X**3*q0*q0,x=X)/Qmass)
 print('local',m,g,M0,C,S0,R0,flush=True)
 y=np.vstack([h,hp,v,vp]); S=np.diag([0.,-2*m-1.,0.,-1.]); prev=None
 for k in klist:
  def fun(x,y):
   q2=x**(2*m)*y[0]**2
   return np.vstack([y[1],(1+(g*q2-y[2])/(1-g))*y[0],y[3],(y[2]-q2)/k**2])
  b=solve_bvp(fun,lambda a,b:np.array([a[1],a[3],b[0],b[2]]),x,y,S=S,tol=tol,max_nodes=30000)
  assert b.success and np.max(b.y[0])>.05,(m,g,k,b.message,np.max(b.y[0]))
  x=b.x;y=b.y
  X=np.linspace(0,R,10001); h,hp,v,vp=b.sol(X); q=X**m*h;qp=X**m*hp+(m*X**(m-1)*h if m else 0)
  def I(z):return 2*np.pi*simpson(X*z,x=X)
  M=I(q*q)/(2*(1-g)); r2=I(X*X*q*q)/I(q*q)/k**2
  # physical f=k q/sqrt(2(1-g)), u=k² v/(2(1-g)); physical r=X/k.
  K=k*k/(4*(1-g))*I(qp*qp+(m*m*X**(2*m-2)*h*h if m else 0))
  B=k*k/(4*(1-g)**2)*I(q**4); U=k*k/(4*(1-g)**2)*I(v*v); A=k*k/(4*(1-g)**2)*I(v*q*q)
  E=K+g*B/2-A/2; vir=2*K+g*B-U
  # w=(1-k²Delta)^-1 v; stiffness =4∫u(u-w) physically.
  def wfun(x,y):return np.vstack([y[1],(y[0]-b.sol(x)[2])/k**2])
  w=solve_bvp(wfun,lambda a,b:np.array([a[1],b[0]]),x,y[2:4],S=np.diag([0.,-1.]),tol=tol,max_nodes=30000)
  assert w.success,w.message
  stiff=k*k/(1-g)**2*I(v*(v-w.sol(X)[0]));
  assert abs(vir)<1e-5*max(K,1e-8),(m,g,k,vir,K)
  assert stiff>0 and M>M0 and E<0,(m,g,k,stiff,M,M0,E)
  print('row',m,g,k,M,np.sqrt(r2),E,stiff,vir/K,(M/M0-1)/k**2,stiff/k**4,flush=True)
  assert stiff/(-E)<8.001 and stiff/(-E)>0
  if k<=.025:assert abs((M/M0-1)/k**2/C-1)<.04 and abs(stiff/k**4/S0-1)<.04
  prev=b
 return prev
if __name__=='__main__':
 for m,g in [(0,0),(0,.5),(0,.75),(1,0),(1,.5)]:branch(m,g,[.0125,.025,.05,.1,.2,.4])
 for m,g in [(0,0),(1,0)]:branch(m,g,[.0125,.025,.1,.4],R=32,tol=1e-8)
~~~
Replay: OPENBLAS_NUM_THREADS=1 python u126.py. Extract code fence into standalone .py. Manager / RESUME HERE: solve actual linearized radial matter-mediator oscillation eigenproblem around these equilibria (include finite c and independent discretization; project phase/translation neutral modes). Compare predicted k³ soft breathing mode and angular instability with measured eigenfrequencies, then test logarithmic spectral spacing against ordinary scale selection and random perturbation ensembles. Do not identify positive dilation curvature with total stability. No notification threshold met.
