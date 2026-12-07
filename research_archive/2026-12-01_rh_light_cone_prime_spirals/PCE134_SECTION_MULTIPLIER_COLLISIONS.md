# PCE134 — resolve two distinct signed multiplier collisions in conservative clocks
2026-12-07. Exact conditional mechanics identity, numerical physical prediction; physical identification pending, P1/G1 open. Manager audit requested through this lane-owned note; no routine notification.

Preflight: root AGENTS.md, PCE133_FINITE_DETUNING_STABILITY.md full, BOARD.md opening and M140 tail (board a2939a99), CONE_ENERGY.md opening, docs/RESEARCH_STATE.md and research log openings, research protocol and continuity openings, native summary 2ca5a923 (PASS at 7306068 on 2026-12-07 14:42 UTC, not this certificate). PCE133 found instability but did not classify collisions. M140 manager is studying transport/primitive trajectory statistics, not these return multipliers. Full historical records not reconciled. Preserve all prior files, gates and workflows. No claim of novelty in standard Floquet theory.

## Exact return derivative
Use PCE133's autonomous dimensionless H=(p1²+p2²)/2+(1+d)(1-cos q1)+(1-d)(1-cos q2)+Y²+w²y²+eps*y*(2+cos q1+cos q2). Canonical mediator momentum is 2Y. Define section Q=(q1+q2)/2=-pi (mod 2pi) and coordinates (eta,a,y,Y), eta=(q1-q2)/2, a=(p1-p2)/2. Solve energy for positive mean momentum p=(p1+p2)/2. At the symmetric section preparation eta=Y=0, H=4+p²+a²+w²y²; derivatives of p w.r.t. (eta,a,y,Y) are (0,-a/p,-w²y/p,0). The pullback of the full symplectic form to this fixed-energy section is 2(deta wedge da+dy wedge dY) (mean-angle differential vanishes). At a regular forward crossing let n=dQ, F=Hamiltonian velocity at return, M=fixed-time variational flow. Implicit differentiation of crossing time gives P=I-F n/(n F). With B=chart embedding derivative and L=section-coordinate extraction, reduced return derivative R=L P M B. Hence R^T J R=J for J=diag(J2,J2); the two trivial continuous-flow directions are eliminated. The real characteristic polynomial is lambda^4-t lambda^3+c lambda²-t lambda+1, t=tr R, c=(t²-tr(R²))/2. Substitution u=lambda+1/lambda yields u²-t u+c-2=0. For real distinct roots strictly in (-2,2), multipliers are distinct unit-modulus pairs. A real u>2 gives positive reciprocal multipliers and u<-2 negative reciprocal multipliers. Complex u gives a nonreal off-circle quartet. At endpoints or repeated roots this test alone does not certify stability or Jordan structure. This exact distinction predicts same-sign versus alternating-sign perturbations from consecutive section crossings, rather than treating every exponential growth as the same phenomenon. Energy remains conserved in either case; no arithmetic input.

## Executed local results
Python NumPy/SciPy DOP853, eps=.001,D=8, H=4+eps²*2*A(w)*D, A(w)=2*pi²*w²/sinh²(pi*w/2), PCE133 preparations. 34 main full variational integrations (17 each geometric and seeded-random control), 2 tolerance refinements, 17 uniform midpoint control integrations plus scalar crossing searches and their full integrations. Main assertions passed. Maximum main symplectic relative defect 2.809e-10, closure 9.136e-12, determinant error 1.893e-9; refinement radius changes <1.86e-9. Uniform maximum defect 9.148e-10, determinant error 2.121e-9, closure <7.46e-12. These are floating point checks, not interval bounds. Numerical section roots were continued; full historical energy drift was checked in PCE133, not independently recomputed in this run.

Geometric w=sqrt(1.2): at d=.100 roots (-1.99980877,1.99964745), at .105 (-2.00172428,2.00162865), at .120 (-2.00107749,2.00904584), at .125 (-1.99822197,2.01210636). Numerical crossing locations: negative pair leaves at d≈.10041264, positive pair leaves at .10093057, negative pair returns at .12221114. Thus a narrow sampled/continued negative-only instability is followed by two real unstable pairs and then a positive-only pair. Distinct branch roots, not a simultaneous quartet collision. Random w=1.9652117754641192: at d=.125 roots (-1.99179296,1.13892902), .130 (-2.07248105,1.15939638), negative crossing d≈.12550750. Uniform w=1.3: at .16 roots (-.52263676,1.43099658), no off-circle pair detected through grid 0:.01:.16. No complex-u quartet observed in these samples. Crossing locations are numerical estimates, not certified exact thresholds, nor an exhaustive classification between samples.

Physical discriminator: calibrate stiffness, mediator frequency, coupling and preparation independently, then reconstruct four-dimensional return derivative from small fixed-energy perturbations at repeated mean-angle crossings. The random control at d=.13 predicts dominant negative multiplier ≈-1.30789; sign alternates on successive returns while magnitude grows. The geometric control at d=.16 predicts positive multiplier ≈+1.23904, no alternating sign along that eigenmode. Thus the apparent growth envelope alone cannot discriminate the two mechanisms, but a phase-sensitive signed readout can. These predictions are local linear response; no nonlinear perturbation or lab experiment newly executed. Frequency choices and grid are investigator-selected, inherited from PCE133, not fitted or universal. No arithmetic spectrum or physical identification of RH. Independent audit and fresh CI pending.

## Executed replay (combined formatting of two local scripts)
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import root,brentq
E=.001;D=8
def A(w):return 2*np.pi**2*w*w/np.sinh(np.pi*w/2)**2
def shoot(w,z,d,full=False,tol=2e-12):
 X,B=z;sc=E*np.sqrt(2*A(w));a=sc*B;mar=D-X*X-B*B
 if mar<=0:raise ValueError('energy')
 p=np.sqrt(mar)*sc;y=sc*X/w
 z0=np.array([-np.pi,p+a,-np.pi,p-a,y,0.])
 def f(t,z):
  q1,p1,q2,p2,y,Y=z[:6];s1,s2=np.sin([q1,q2]);c1,c2=np.cos([q1,q2]);k1=1+d-E*y;k2=1-d-E*y
  dz=np.array([p1,-k1*s1,p2,-k2*s2,Y,-w*w*y-E*(2+c1+c2)/2])
  if len(z)==6:return dz
  J=np.zeros((6,6));J[0,1]=J[2,3]=J[4,5]=1;J[1,0]=-k1*c1;J[3,2]=-k2*c2;J[1,4]=E*s1;J[3,4]=E*s2;J[5,0]=E*s1/2;J[5,2]=E*s2/2;J[5,4]=-w*w
  return np.r_[dz,(J@z[6:].reshape(6,6)).ravel()]
 def ev(t,z):return (z[0]+z[2])/2-(np.pi if full else 0)
 ev.terminal=True;ev.direction=1
 s=solve_ivp(f,(0,100),np.r_[z0,np.eye(6).ravel()] if full else z0,events=ev,method='DOP853',rtol=tol,atol=tol*.05)
 if not s.success or len(s.t_events[0])!=1:raise ValueError('no crossing')
 q=s.y[:6,-1]
 if not full:return np.array([(q[0]-q[2])/2/sc,q[-1]/sc])
 M=s.y[6:,-1].reshape(6,6);F=f(s.t[-1],q);n=np.array([.5,0,.5,0,0,0]);P=np.eye(6)-np.outer(F,n)/(n@F)
 Bmat=np.array([[1,0,0,0],[0,1-a/p,-w*w*y/p,0],[-1,0,0,0],[0,-1-a/p,-w*w*y/p,0],[0,0,1,0],[0,0,0,1.]])
 L=np.array([[.5,0,-.5,0,0,0],[0,.5,0,-.5,0,0],[0,0,0,0,1,0],[0,0,0,0,0,1.]])
 R=L@P@M@Bmat
 J=np.kron(np.eye(2),np.array([[0,1],[-1,0]]));err=np.linalg.norm(R.T@J@R-J)/max(1,np.linalg.norm(R)**2)
 tr=np.trace(R);c2=(tr*tr-np.trace(R@R))/2;disc=tr*tr-4*(c2-2);u=np.roots([1,-tr,c2-2]);lam=np.linalg.eigvals(R)
 closure=np.linalg.norm(q-z0-[2*np.pi,0,2*np.pi,0,0,0]);det=np.linalg.det(R)
 return tr,c2,disc,u,lam,err,closure,det
def section(X,w):
 c=np.sqrt(2*A(w))
 def f(q,z):
  x,Y=z;v=2*np.cos(q/2)**2;p2=2*(v+E*E*A(w)*(D-x*x-Y*Y)-E*E*c*x*v/w)
  if p2<=0:raise ValueError('turn')
  return np.array([w*Y,-w*x-v/c])/np.sqrt(p2)
 s=solve_ivp(f,(-np.pi,0),[X,0],method='DOP853',rtol=2e-10,atol=1e-11)
 return s.y[1,-1]
def run():
 allr=[]
 for name,w,z,ds in [('geometric',np.sqrt(1.2),[-.50144,-.64718],np.arange(.08,.161,.005)),('random',1.9652117754641192,[1.72810,-.60035],np.arange(.08,.161,.005))]:
  for d in ds:
   sol=root(lambda z:shoot(w,z,d),z,tol=1e-10);z=sol.x
   assert np.linalg.norm(shoot(w,z,d))<1e-7
   r=shoot(w,z,d,True,2e-13);t,c,disc,u,lam,err,cl,det=r
   print(name,d,u,disc,max(abs(lam)),err,cl,det)
   assert cl<1e-7 and err<1e-8 and abs(det-1)<1e-5
   allr.append((name,d,z.copy(),r))
 for name in ['geometric','random']:
  v=next(v for v in allr if v[0]==name and max(abs(v[3][4]))>1.001);n,d,z,r=v
  r2=shoot(np.sqrt(1.2) if name=='geometric' else 1.9652117754641192,z,d,True,5e-14)
  print('refine',name,d,abs(max(abs(r[4]))-max(abs(r2[4]))),abs(r[2]-r2[2]))
  assert abs(max(abs(r[4]))-max(abs(r2[4])))<1e-5
 for w,z,lo,hi,which in [(np.sqrt(1.2),[-.50144,-.64718],.1,.105,'minus'),(np.sqrt(1.2),[-.50144,-.64718],.1,.105,'plus'),(np.sqrt(1.2),[-.50144,-.64718],.12,.125,'minus'),(1.9652117754641192,[1.72810,-.60035],.125,.13,'minus')]:
  def g(d):
   sol=root(lambda v:shoot(w,v,d),z,tol=1e-10);assert np.linalg.norm(shoot(w,sol.x,d))<1e-7
   r=shoot(w,sol.x,d,True,2e-13);return min(r[3])+2 if which=='minus' else max(r[3])-2
  rr=brentq(g,lo,hi,xtol=1e-9);print('cross',w,which,rr,g(rr))
 w=1.3;xs=np.linspace(-.94*np.sqrt(D),.94*np.sqrt(D),31);ys=[section(x,w) for x in xs];roots=[brentq(lambda x:section(x,w),l,r) for l,r,u,v in zip(xs[:-1],xs[1:],ys[:-1],ys[1:]) if u*v<0];print('uniform roots',roots)
 for x in roots:
  z=np.array([x,0.])
  for d in np.arange(0,.161,.01):
   sol=root(lambda z:shoot(w,z,d),z,tol=1e-10);z=sol.x;assert np.linalg.norm(shoot(w,z,d))<1e-7
   r=shoot(w,z,d,True,2e-13);print('uniform',d,r[3],max(abs(r[4])),r[5],r[6],r[7])
if __name__=='__main__':run()
~~~
RESUME HERE: retire repeated conventional pendulum continuation as an RH discovery strategy. Next investigate a distinct conservative wave/geometry mechanism with measurable signed interference and independent scale selection, after checking manager assignments and prior scattering/threshold records to avoid duplication. No protected edits or schedule changes.
