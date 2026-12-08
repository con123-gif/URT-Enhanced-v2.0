# C156 — Cartesian audit of M152 clustered escape; physical tidal phase cancellation (2026-12-08)

Manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for prescribed-orbit quadrupole calculation; finite evidence for autonomous dynamics, P1/G1 OPEN. Preflight AGENTS, continuity, research state/log/protocol, BOARD blob b8b2dcc35e1cbaef1baa0db6e8fd3b3cdfd0bb9b (M152), C155. Board checked for cluster/binary/tidal headings and phase cancellation; no exhaustive auxiliary archive or external novelty check. Cathedral CI summary reports PASS at 4346ea1, not a check of this work. M152 already establishes prepared binary survival and increasing global log-clock rate; here independently implement Cartesian forces and test a sharper phase-sensitive angular momentum response, not a second integration of the same Jacobi force.

## Physical hypothesis and prediction

A conservative binary can suppress a slow tidal perturbation by phase interference without an arithmetic frequency. Three unit masses, central pair potential v(r)=-r^-p/p+r^-k/k, k>p>0; use dimensionless units with relaxed distance 1. The isolated circular relative orbit x=r(cos(theta),sin(theta)), theta=theta0+omega*t, has omega²=2(r^(-p-2)-r^(-k-2)), r>1. Relative angular momentum j=x cross xdot/2; y is outer particle position relative to binary COM. Exact jdot=-x cross [grad v(y+x/2)-grad v(y-x/2)]/2, from Newton's third law. At y=(D,0), Hessian diagonal entries -(p+1)D^-p-2+(k+1)D^-k-2 and D^-p-2-D^-k-2. Leading torque on the prescribed circular orbit is
jdot_Q=-(r²/4)[(p+2)D^-p-2-(k+2)D^-k-2] sin(2 theta).
Taylor remainder for D>=2r bounded by O(r^4 D^-p-4+r^4 D^-k-4) in fixed units. For straight D=R+Vt, each f=D^-a is positive decreasing; integrating f sin(2theta) by parts gives absolute integral <= (f(0)+f(T)+integral |f'|)/(2omega)=R^-a/omega. Consequently prescribed-orbit quadrupole endpoint transfer is O(R^-p-2) uniformly in T, an extra inverse distance relative to the unsigned envelope O(R^-p-1) for T=R/V. This is a phase cancellation prediction, not a bound on arbitrary nonlinear autonomous trajectories (backreaction and orbit phase error must be controlled separately). At fixed p,k,r,V, vary R, phase; compare signed angular momentum exchange against full Cartesian dynamics and disconnected-binary control. Units restored via independent mass, distance and force scales; j has units mass*length²/time. Coefficient is ordinary material/preparation dependent, not RH threshold. No zeta or prime inputs.

## Executed local certificate

NumPy/SciPy in local container: 27 primary Cartesian trajectories (3 generic power-law pairs, 3 distances, 3 phases including a seeded random phase), 3 disconnected controls and 6 repeated/refined runs, total 36. DOP853 with explicit pair force, center-of-mass initial conditions, observation T=R/V. Compare independent quadrupole quadrature and exact measured-trajectory Jacobi torque integral. Max absolute H drift 1.01602060e-11, total angular momentum drift 1.35581546e-11, independent torque integral residual 1.61935810e-12. Min final/initial internal frequency per unit global log-radius rate 2.0003276700. Max endpoint prediction error divided by R^(-p-2) 0.01086666551; max actual transfer/unsigned quadrupole envelope 0.08031230291. By R=40/80/160, max envelope fraction 0.0803123/0.0409942/0.0194393; RMS scaled prediction errors 0.00371886/0.00353221/0.00232134 (different random phase at each distance, not matched sample). For p=1,k=4, phase zero, signed endpoint transfers -1.19840677e-5,-1.57984636e-6,-1.75477703e-7, quadrupole predictions -1.19726188e-5,-1.57867744e-6,-1.75492461e-7. Disconnected control j drift below 8e-13; refinement differences <=6.1e-13. All programmed assertions and separate 27-row endpoint acceptance checks passed. Post-hoc descriptive thresholds are not preregistered. Same integration library, prepared circular orbits, selected exponents/distances, finite windows, one random seed, no laboratory or independent CI; finite-sample phase cancellation not a nonlinear asymptotic theorem. M152 infinite-time bootstrap not independently proved here, only finite dynamics audited. No arithmetic spectrum or substantial fundamental discovery.

Replay (executed local script, plus endpoint acceptance checks at end):
~~~python
import numpy as np
from scipy.integrate import solve_ivp, quad, simpson
rng=np.random.default_rng(156)
def run(p,k,R,phase,V=1.5,external=True,tol=2e-12):
 r=1.15; w=np.sqrt(2*(r**(-p-2)-r**(-k-2)))
 x=r*np.array([np.cos(phase),np.sin(phase)]); u=w*np.array([-x[1],x[0]])
 y=np.array([R,0.]); v=np.array([V,0.]); q=np.array([-y/3-x/2,-y/3+x/2,2*y/3]); vel=np.array([-v/3-u/2,-v/3+u/2,2*v/3])
 edges=[(0,1),(0,2),(1,2)] if external else [(0,1)]
 def rhs(t,z):
  q,v=z.reshape(2,3,2); a=np.zeros((3,2))
  for i,j in edges:
   d=q[j]-q[i]; s=np.dot(d,d); f=d*(s**(-1-p/2)-s**(-1-k/2)); a[i]+=f;a[j]-=f
  return np.r_[v.ravel(),a.ravel()]
 T=R/V; ts=np.linspace(0,T,2001); sol=solve_ivp(rhs,[0,T],np.r_[q.ravel(),vel.ravel()],method='DOP853',rtol=tol,atol=tol*.03,t_eval=ts,max_step=.25); assert sol.success
 Q,U=sol.y.T.reshape(-1,2,3,2).transpose(1,0,2,3)
 X=Q[:,1]-Q[:,0]; W=U[:,1]-U[:,0]; Y=Q[:,2]-(Q[:,1]+Q[:,0])/2; Z=U[:,2]-(U[:,1]+U[:,0])/2
 cross=lambda a,b:a[...,0]*b[...,1]-a[...,1]*b[...,0]
 potential=lambda r:-r**(-p)/p+r**(-k)/k
 j=cross(X,W)/2;e=np.sum(W*W,axis=1)/4+potential(np.linalg.norm(X,axis=1))
 H=np.sum(U*U,axis=(1,2))/2
 for i,l in edges:H+=potential(np.linalg.norm(Q[:,i]-Q[:,l],axis=1))
 L=np.sum(cross(Q,U),axis=1); err=max(abs(H-H[0])); le=max(abs(L-L[0])); assert err<2e-9 and le<2e-8
 assert np.max(np.linalg.norm(np.sum(U,axis=1),axis=1))<1e-9
 def torque(t):
  D=R+V*t;return -r*r/4*((p+2)*D**(-p-2)-(k+2)*D**(-k-2))*np.sin(2*(phase+w*t))
 pred=quad(torque,0,T,epsabs=1e-15,epsrel=1e-10,limit=1000)[0] if external else 0.
 def grad(z):
  rr=np.linalg.norm(z,axis=1);return z*(rr**(-p-2)-rr**(-k-2))[:,None]
 measured=-cross(X,grad(Y+X/2)-grad(Y-X/2))/2 if external else np.zeros_like(ts)
 ledger=abs(j[-1]-j[0]-simpson(measured,x=ts)); scale=R**(-p-2); assert ledger<max(2e-10,scale*5e-4)
 theta=np.unwrap(np.arctan2(X[:,1],X[:,0])); rho=np.sqrt(np.sum(Q*Q,axis=(1,2))); rd=np.sum(Q*U,axis=(1,2))/rho; lograte=(2*j/np.sum(X*X,axis=1))*rho/rd
 envelope=r*r/4*((p+2)*R**(-p-1)/((p+1)*V)*(1-2**(-p-1))+(k+2)*R**(-k-1)/((k+1)*V)*(1-2**(-k-1)))
 return np.array([j[-1]-j[0],pred,err,le,ledger,scale,lograte[-1]/lograte[0],max(abs(e-e[0])),envelope,theta[-1]-theta[0],np.max(np.linalg.norm(X,axis=1))])
rows=[]
for p,k in [(.5,3),(1.,4),(1.5,6)]:
 for R in [40.,80.,160.]:
  for phase in [0.,np.pi/4,rng.uniform(0,2*np.pi)]:
   a=run(p,k,R,phase); rows.append((p,k,R,phase,a)); print('CASE',p,k,R,phase,*a,flush=True)
for p,k in [(.5,3),(1.,4),(1.5,6)]:
 a=run(p,k,80.,.31,external=False); assert abs(a[0])<2e-9; print('NULL',p,k,*a,flush=True)
 a=run(p,k,80.,.31); b=run(p,k,80.,.31,tol=2e-13); assert abs(a[0]-b[0])<2e-9; print('REFINE',p,k,*a,'delta',abs(a[0]-b[0]),flush=True)
A=np.array([row[-1] for row in rows]); print('MAX H,L,ledger',np.max(A[:,2:5],axis=0));print('MIN LOG RATE RATIO',min(A[:,6]));print('MAX SCALED PRED ERROR',max(abs(A[:,0]-A[:,1])/A[:,5]));print('MAX ENVELOPE FRACTION',max(abs(A[:,0])/A[:,8]))
for R in [40.,80.,160.]:
 a=np.array([row[-1] for row in rows if row[2]==R]); print('R',R,'RMS scaled pred error',np.sqrt(np.mean(((a[:,0]-a[:,1])/a[:,5])**2)),'MAX envelope fraction',max(abs(a[:,0])/a[:,8]))
# equivalent checks executed separately on the full-precision printed CASE receipts
assert len(A)==27 and np.max(abs(A[:,0]-A[:,1])/A[:,5])<.012 and min(A[:,6])>1.99 and max(abs(A[:,0])/A[:,8])<.09
~~~

RESUME HERE: manager independently check quadrupole sign and integration-by-parts cancellation. Do not promote prescribed-orbit bound to full nonlinear escape without controlling secular phase error. The finding is ordinary tidal filtering, not prime selection. Preserve all peer files, schedules, prior evidence and protected gates/workflows. No notification.
