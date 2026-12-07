# P-Z132 independent half-period review — 2026-12-07

OPEN (numerical instability, not certified spectral enclosure). Manager audit requested. Concurrent P-Z132 file already exists (blob 42718c8190b0da2068a5d26acf4139561a33bab6); original create refused 422, existing result preserved. This independent review uses a different co-rotating frame and half-period, more bridge strengths and different random stiffness bounds. Root AGENTS, leading state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, opening BOARD, ZERO_EXCLUSION 9dcabf1b and exact P-Z131 commit 5078277b98aa9f2a78d3fc62fb924adfc8b8e8c5 checked. Latest CI summary c22a999c is unrelated. Complete historical records and board tail not retrieved; no prior files, gates, schedules or workflows changed.

Matched clusters: w=sqrt(lambda), d=sqrt(lambda+2g)-w. Rotate at w rather than average frequency; exact periodic base a=[(1+cos(dt))u+sin(dt)Ru]/2, b=[(1-cos(dt))u-sin(dt)Ru]/2; period P=2pi/d, half the concurrent report's period. Torque vanishes since u^T K_i u=0 and R commutes with K_i. In canonical rotating coordinates A=[-wR0,D;-L,-wR0], D mass inverse, L symmetric full Hessian, R0 skew. Thus exact monodromy symplectic. Mixed Hessian columns K_i x; rotor diagonal x^T K_ii x/2. This is an exact variational criterion; the multipliers below are numerical. At matched g=.15 the concurrent flat and power multiplier radii over the double period are squares of the independent half-period radii below (up to rounding), as expected from the symmetries. No exact interval enclosure.

Executed local SciPy DOP853, two tolerance runs per case, 18 matrix integrations plus one base and three perturbed nonlinear trajectories; all assertions passed. Half-period leading radii for g=.15,.4,.8:
flat 6.130618865743,6.801509192120,7.461286590534;
power 6.875608507706,7.610642137805,8.001071600758;
random 6.100712752792,6.743585747188,7.448965274347.
Max symplectic infinity residual 4.684e-9, max relative radius tolerance change 1.64e-13, reciprocal residual <5e-15. Flat g=.4 base return error 8.44e-13; one-period nonlinear gains 6.801508717,6.801509134,6.801509255 for initial perturbations 1e-5,1e-6,1e-7. Max vector relative prediction error 6.81e-6. The strongest uniform mode has zero within-cluster relative angle components to <7e-16; nonuniform controls have nonzero components, largest norms .001993/.014757/.036408 (power), .000908/.011413/.047212 (random). Thus uniform common-angle instability must not be confused with internal frustrated-angle instability. No numerical energy-drift test in this independent replay. No laboratory or CI validation, all parameters chosen by investigator, no arithmetic inputs or independently generated arithmetic spectrum. Scoped confirmation, not fundamental discovery; no user notification recommended. Transfer-tail estimate unchanged.

## Replay of independent variant
Use build/prep from sibling ZERO_EXCLUSION_PZ132_FIXED_BRIDGE_FLOQUET_2026-12-07.md (exact same derivatives, read its code fence; definitions only, do not execute its loop). Then:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import block_diag
rng=np.random.default_rng(132); J=.7; N=38; E=np.eye(16); I=np.eye(N)
S=np.block([[np.zeros((N,N)),I],[-I,np.zeros((N,N))]])
Minv=np.diag(np.r_[np.ones(32),np.ones(6)/J])
RR=block_diag(R,R,np.zeros((6,6)))
profiles=[('flat',np.ones(3),np.ones(4)),('power',(1+np.arange(3))**(-.2),np.ones(4)),('random',rng.uniform(.8,1.2,3),rng.uniform(.85,1.15,4))]
for name,k,b in profiles:
 l,th,u,K,P,PP=prep(k,b); w=np.sqrt(l); Ru=R@u
 for g in [.15,.4,.8]:
  d=np.sqrt(l+2*g)-w; period=2*np.pi/d
  KK=np.block([[K+g*E,-g*E],[-g*E,K+g*E]])
  def base(t):
   c=np.cos(d*t); s=np.sin(d*t)
   return .5*((1+c)*u+s*Ru),.5*((1-c)*u-s*Ru)
  def mat(t):
   a,z=base(t); L=np.zeros((N,N)); L[:32,:32]=KK
   for i,x in enumerate([a,z]):
    sl=slice(16*i,16*i+16); sr=slice(32+3*i,35+3*i)
    G=np.einsum('kij,j->ik',P,x); L[sl,sr]=G; L[sr,sl]=G.T
    L[sr,sr]=np.diag(.5*np.einsum('i,kij,j->k',x,PP,x))
   return np.block([[-w*RR,Minv],[-L,-w*RR]])
  def calc(tol):
   sol=solve_ivp(lambda t,y:(mat(t)@y.reshape(76,76)).ravel(),(0,period),np.eye(76).ravel(),method='DOP853',rtol=tol,atol=tol*.03);assert sol.success
   M=sol.y[:,-1].reshape(76,76); ev,vec=np.linalg.eig(M); idx=np.argmax(abs(ev)); rad=abs(ev[idx]); sym=np.linalg.norm(M.T@S@M-S,ord=np.inf)
   return rad,sym,ev[idx],M,vec[:,idx]
  r1,s1,_,_,_=calc(2e-8); r2,s2,ev,M,vec=calc(2e-10)
  assert abs(r1-r2)/max(1,r2)<2e-4 and s2<1e-7 and r2>2
  print(name,g,r2,s2,np.min(abs(np.linalg.eigvals(M)-1/ev)),np.linalg.norm(vec[32:35]-np.mean(vec[32:35])),np.linalg.norm(vec[35:38]-np.mean(vec[35:38])))
  if name=='flat' and g==.4:
   a,z=base(0); q0=np.r_[a,z,th,th]; p0=np.r_[(w+d/2)*Ru,-d/2*Ru,np.zeros(6)]; y0=np.r_[q0,p0]
   def rhs(t,y):
    q,p=np.split(y,2); a,z,ta,tb=np.split(q,[16,32,35]); Ka,Pa,_=build(ta,k,b); Kb,Pb,_=build(tb,k,b)
    force=np.r_[-Ka@a-g*(a-z),-Kb@z-g*(z-a),-.5*np.einsum('i,kij,j->k',a,Pa,a),-.5*np.einsum('i,kij,j->k',z,Pb,z)]
    return np.r_[Minv@p-w*RR@q,force-w*RR@p]
   def end(y):
    sol=solve_ivp(rhs,(0,period),y,rtol=2e-12,atol=2e-14,method='DOP853');assert sol.success
    return sol.y[:,-1]
   assert np.linalg.norm(end(y0)-y0)<1e-9
   v=vec.real if np.linalg.norm(vec.real)>.1 else vec.imag;v/=np.linalg.norm(v)
   for h in [1e-5,1e-6,1e-7]:
    observed=(end(y0+h*v)-y0)/h; err=np.linalg.norm(observed-M@v)/np.linalg.norm(M@v)
    print(h,np.linalg.norm(observed),err);assert err<.02
~~~
Replay is a compact equivalent of executed standalone script, not independently re-executed in this compact form. Next: stop rotor sweeps and derive continuum open-wave spectral density from scale geometry without embedding zeta amplitudes. Manager may consolidate this independent check with P-Z132.