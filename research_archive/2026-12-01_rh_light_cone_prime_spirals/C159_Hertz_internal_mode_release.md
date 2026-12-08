# C159 — finite internal inertia breaks lumped Hertz release cancellation (2026-12-08)

Manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the numerical model only; P1/G1 OPEN. Prior C157/C158 (C158 commit 8f24db804596282aadd2d2b21e35104217c4dd2b) established first-order synchronized release for lumped Hertz contacts. C158 explicitly proposed testing internal transit effects. M156 BOARD blob a96832253499a6c284f7e571b51716d280e4f098 maintains this certification lane distinct from manager orbiting and threshold moving-port work. Read AGENTS, initial state/log/protocol/continuity sections, current board tail and C158; latest Cathedral CI at 891403f PASS, not CI for this result. Full historical archive and novelty search incomplete. No changes to schedules, other lanes, gates, or workflows.

## Physical hypothesis and measurement
Replace each unit mass by two half masses linked by an internal Hooke spring K, adjacent bodies coupled only by unilateral external contact F=[compression]_+^p. This introduces a finite internal oscillation time, not a continuum wave model. Displacements measured from initially just-touching equilibrium positions. All springs initially unstrained. For each body both halves initially have same velocity, body velocities (S+e A)/sqrt(1+3e^2), S=(1,0,-1), A=(1,-2,1). Zero total momentum, total energy 1. Units: reference body mass m, speed v*, external force coefficient k, length ell=(mv*^2/k)^(1/(p+1)), time ell/v*, K=K_phys ell^2/(mv*^2). Internal relative mode frequency is 2 sqrt(K) in inverse scaled time; no physical arithmetic input or universal normalization. H=sum m_i v_i^2/2 + K sum internal extension^2/2 + sum positive external compression^(p+1)/(p+1). Internal energy after contacts separate includes both spring potential and internal relative kinetic energy. Conservation follows pairwise forces.

Symmetric base (e=0) has simultaneous opening by reflection. For the tangent b=dq/de solve M b''=-Hessian(V(q)) b, b(0)=0, b'(0)=repeat(A,2). Let g_i=q_left-q_right, first transverse release time t_i, then t_i'=-g_i'(with respect to e)/g_i'(with respect to time) evaluated at the symmetric base. For p>1 the unilateral force is C1; p=1 tangent is piecewise and the transverse crossing produces no state jump because force is continuous. Thus a nonzero computed release tangent distinguishes internal inertia from the exact zero lumped Hertz tangent. Equal mass split and symmetric material are intentional; no stiffness asymmetry needed. The bench prediction is to vary independently calibrated internal stiffness at fixed external contact law and incident COM energy, measure antisymmetric release-time derivative and residual internal vibration separately. Compare linear and quadratic external force controls and randomized internal stiffness.

## Executed numerical certificate (local NumPy/SciPy container)
78 nonlinear DOP853 trajectories, 12 additional variational solves. All final assertions passed. Hertz p=1.5, K=4,16,64,256: release-time tangents 1.1525857608201313, .36361275779190805, .08865485162534747, .021887795125605. All nonzero and positive; finite differences at e=.005 agree within .000325. K times slope =4.61034,5.81780,5.67391,5.60328; suggests inverse stiffness scaling in this range, NOT a proven asymptotic. Internal energy at symmetric preparation .004693361074064785,.0005779276198574247,.00001937656788574115,.0000004195549758335567. Linear control tangents -1.4969917709,-2.4804501074,-2.5819860071,-2.5847603465; quadratic control 3.3928155966,3.0988071241,2.8014146189,2.7227155866. Random stiffness K=116.1339913,43.96894951,17.94826788 gives Hertz centered differences .04753292929,.12155641042,.30826859685. All sampled opening events unique in printed paired runs; code checks at least one per contact and no contact at terminal time, internal energy steady over final sampled steps. Max relative energy drift 5.64836621919e-10, momentum 1.7763568394e-15, refinement discrepancy 2.38289509652e-12 (positive e trajectories); max tangent discrepancy .000325. Reflection sign check and conservation checks passed. The lumped first-order synchronization is not robust in this selected internal-mode extension; it is not a decisive falsification of RH-as-physics. No spectrum of primes or zeta frequencies emerged or was tested. Selected two-mass discretization, stiffness, incident profile, one seed, finite horizon, a posteriori numerical assertion margins, no independent CI or lab. Not a rigorous interval enclosure nor continuum contact-wave simulation; common force formula in both solvers. Next use multiple internal masses at fixed independently calibrated longitudinal stiffness and mass, check whether release tangent converges; avoid interpreting internal spring frequencies as arithmetic.

Replay (executed; Python, NumPy, SciPy):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(159)
S=np.array([1.,0.,-1.]); A=np.array([1.,-2.,1.])
def run(p,K,e,split=.5,tol=2e-11):
 m=np.tile([split,1-split],3); v=np.repeat((S+e*A)/np.sqrt(1+3*e*e),2)
 def rhs(t,z):
  q=z[:6]; f=K*(q[1::2]-q[::2]); g=np.maximum(q[[1,3]]-q[[2,4]],0)**p
  F=np.zeros(6);F[::2]=f;F[1::2]=-f;F[[1,3]]-=g;F[[2,4]]+=g
  return np.r_[z[6:],F/m]
 def event(i):
  def evt(t,z):return z[2*i+2]-z[2*i+1]
  evt.direction=1;return evt
 sol=solve_ivp(rhs,(0,8),np.r_[np.zeros(6),v],events=[event(0),event(1)],method='DOP853',rtol=tol,atol=tol*.01,max_step=min(.03,.12/np.sqrt(K)),dense_output=True)
 assert sol.success and all(len(t)>=1 for t in sol.t_events)
 q,v=sol.y[:6],sol.y[6:]; internal=.5*K*np.sum((q[1::2]-q[::2])**2,axis=0)+.5*split*(1-split)*np.sum((v[1::2]-v[::2])**2,axis=0)
 E=.5*np.sum(m[:,None]*v*v,axis=0)+.5*K*np.sum((q[1::2]-q[::2])**2,axis=0)+np.sum(np.maximum(q[[1,3]]-q[[2,4]],0)**(p+1),axis=0)/(p+1)
 P=m@v; er=max(abs(E-1)); pr=max(abs(P)); assert er<2e-8 and pr<1e-10
 assert np.all(q[[2,4],-1]>q[[1,3],-1]);assert max(abs(internal[-30:]-internal[-1]))<1e-7
 return np.array([sol.t_events[0][0]-sol.t_events[1][0],internal[-1],er,pr]),tuple(map(len,sol.t_events))
rows=[];n=0;E=P=R=0.
for p in [1.,1.5,2.]:
 for K in [4.,16.,64.,256.]:
  z0,c=run(p,K,0);n+=1;E=max(E,z0[2]);P=max(P,z0[3]);a=[]
  for h in [.01,.005]:
   z,c=run(p,K,h);w,d=run(p,K,-h);n+=2;E=max(E,z[2],w[2]);P=max(P,z[3],w[3]);a.append((z[0]-w[0])/(2*h));assert abs(z[0]+w[0])<1e-8
  zf,cf=run(p,K,.005,tol=2e-12);n+=1;R=max(R,max(abs(z[:2]-zf[:2])));E=max(E,zf[2]);P=max(P,zf[3]);print(p,K,'slope',a,'internal0',z0[1],'events',c,d,flush=True);rows.append((p,K,*a,z0[1]))
for K in [float(np.exp(rng.uniform(np.log(4),np.log(256)))) for _ in range(3)]:
 z,c=run(1.5,K,.005);w,d=run(1.5,K,-.005);n+=2;E=max(E,z[2],w[2]);P=max(P,z[3],w[3]);print('random K',K,'slope',(z[0]-w[0])/.01,'internal',z[1],flush=True)
print('runs',n,'E P refinement',E,P,R);assert R<1e-7
def tangent(p,K):
 def fun(t,z):
  q,v,b,w=z.reshape(4,6); g=q[[1,3]]-q[[2,4]]; dg=b[[1,3]]-b[[2,4]]
  def force(x,y):
   f=K*(x[1::2]-x[::2]);F=np.zeros(6);F[::2]=f;F[1::2]=-f;F[[1,3]]-=y;F[[2,4]]+=y;return 2*F
  return np.r_[v,force(q,np.maximum(g,0)**p),w,force(b,p*np.where(g>0,np.maximum(g,1e-300)**(p-1),0)*dg)]
 def evt(t,z):return z[2]-z[1]
 evt.direction=1;evt.terminal=True
 sol=solve_ivp(fun,(0,8),np.r_[np.zeros(6),np.repeat(S,2),np.zeros(6),np.repeat(A,2)],events=evt,method='DOP853',rtol=2e-11,atol=2e-13,max_step=min(.03,.12/np.sqrt(K)))
 assert sol.success and len(sol.t_events[0])==1
 q,v,b,w=sol.y[:,-1].reshape(4,6);assert abs(q[3]-q[4])<1e-8 and v[1]-v[2]<-.1 and v[3]-v[4]<-.1
 return -(b[1]-b[2])/(v[1]-v[2])+(b[3]-b[4])/(v[3]-v[4])
for p,K,a,b,i in rows:
 t=tangent(p,K);print('tangent',p,K,t,'error',abs(t-b),flush=True);assert abs(t-b)<.002
 if p==1.5:assert t>0.015 and abs(t*K-5.5)<1.4
~~~
