# PSI67 — 2026-12-05 — finite-amplitude continuation of signed saddle return

Preflight: root AGENTS read; state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, unrelated Cathedral CI summary ba75cdeb (run 47448427627 PASS, not this certificate), board f34bb1bd M78 tail, SPIRAL_INTERACTIONS 63cdcb79 tail, exact PSI66 commit dc014a8737cd89b0623a6133980a83e75a7c4c62 read. Board calls for multichannel joint saddle escape/return; this session resolves the explicit PSI66 nonlinear-return obstruction in its two-channel model before extending to ensembles. PSI65 preparation-dependent escape rates and PSI21 logarithmic dwell are not this boundary-value problem. No dedicated AGENTS (404). Other auxiliary notes/full transcripts not exhaustively retrieved. No priority claim: related bifurcation theory for coupled stationary NLS is established (Bartsch, Wang, Wei, DOI 10.1007/s11784-007-0033-6; Chang, Chien, Jeng, DOI 10.1137/050642861; search abstracts checked). No old gates, workflow, queue, registry, schedules or other owners' files changed.

## Exact local continuation

Keep PSI66 dimensionless conservative Hamiltonian H=(p²+q²-x²-r²y²)/2+(x⁴+y⁴)/4+g x²y²/2, p=x', q=y', r>0. The origin is a hyperbolic saddle in both coordinates. H'=0, and the individual x energy E_x=(p²-x²)/2+x⁴/4 satisfies E_x'=-g x p y². No drive or damping. Same independently calibrated rate and quartic units as PSI66. Axial homoclinic X=sqrt(2) sech(t), y=0. At first transverse cancellation g0=r(r+1)/2, Y=sech(t)^r solves L_y Y=0 with Y(0)=1, where L_y=d²/dt²-r²+g0 X².

Theorem: for each fixed r>0, there is a locally unique smooth even-in-time branch, up to the prescribed normalization and sign, of actual two-coordinate homoclinic trajectories with y(0)=A, for sufficiently small nonzero real A, at coupling
g(A)=g0+c(r) A²+O_r(A⁴),
x=X+A²u+O_r(A⁴), y=A Y+O_r(A³),
where
L_x u=-g0 X Y², L_x=d²/dt²-1+3X²,
c(r)=-[int_R Y⁴ dt + 2g0 int_R X u Y² dt]/[int_R X²Y² dt].
All functions decay at both ends; this is not only a finite-window tangent return. No claim that a fixed material dynamically changes g or that the branch attracts arbitrary trajectories.

Proof: work in real even H²(R), with equations valued in even L²(R). L_x and L_y are self-adjoint Schrödinger-type operators with essential spectrum bounded away from zero and exponentially decaying perturbations of constant coefficient operators. Kernel of L_x in full H² is span(X') (differentiate axial equation; at most one decaying solution by Wronskian), odd, hence L_x invertible on even subspace. Kernel of L_y is span(Y) by same Wronskian argument, so its range is Y-orthogonal and closed. Write y=A w with w(0)=1 and parameter a=A², and solve
x''-x+x³+g a x w²=0,
w''-r²w+a w³+g x²w=0,
w(0)=1.
These are smooth maps H²_even × H²_even × R → L²_even × L²_even × R (1D Sobolev algebra and bounded trace). At (x,w,g,a)=(X,Y,g0,0), derivative in (x,w,g) is triangular: first L_x dx, second L_y dw+2g0XY dx+X²Y dg, third dw(0). For arbitrary target first solve dx; projection of second onto Y uniquely fixes dg since int X²Y²>0. Solve remaining range equation for dw up to multiple of Y, then use Y(0)=1 to meet trace. Bounded inverse by Fredholm and trace. Banach implicit function theorem gives smooth local branch for a around zero, physical a>=0; x and y decay with derivatives by H² embedding. Energy constant and zero at infinity, hence exact zero-energy return to same equilibrium. Differentiation in a gives u above, and projection of w_a equation onto Y gives c. This also implies a fixed g=g0 fails to carry a nearby normalized even branch with A!=0 whenever c!=0. It does not rule out remote, non-even or multipulse homoclinics.

Two exact controls: r=1, g0=1, rotational symmetry gives x=sqrt(2-A²) sech(t), y=A sech(t), g(A)=1. Thus c=0 exactly (u=-X/4). r=2, g0=3, u=(sqrt(2)/2)(sech³(t)-2 sech(t)); substitution uses L_x sech^k=(k²-1)sech^k+(6-k(k+1))sech^(k+2). Then c=6-(7/2)(int sech^8/int sech^6)=3 using the integral recursion I_(k+2)=k I_k/(k+1). This is an exact local falsification of the notion that the tangent cancellation coupling suffices at finite amplitude, even without numerical tests. The distinction is nonlinear backreaction, not an arithmetic effect.

## Executed numerical certificate

Python/NumPy/SciPy solve_bvp and independent sampled quadratures in local sandbox. Six r choices: 1, 2, golden ratio, generic power-law 2^.8, two seeded random rates. Compute u independently by linear BVP at L=12 and 15, then full reciprocal nonlinear BVP with unknown coupling at A=.05,.025,.0125 and both L values (tighter tolerance for longer domain); w=y/A prevents convergence to trivial branch. Boundary conditions x'(0)=w'(0)=0,w(0)=1,x'(L)=-x(L),w'(L)=-r w(L), i.e. finite linear tail approximation, not a rigorous infinite-domain numerical enclosure. 12 linear and 36 nonlinear solves in final successful run. Max sampled |H| in tighter runs 1.670652277543233e-13; max x-energy work residual 1.1646655861952127e-12; max coupling discrepancy between domains/tolerances 7.189804307472514e-13. All final assertions passed.

Independent predicted c versus observed (g(A)-g0)/A² at A=.05,.025,.0125:
- r=1: c=0 exactly; 0,0,0.
- r=2: c=3 exactly; 3.01726301923,3.00429318071,3.00107189515.
- r=phi: c=1.44232252529; 1.44870460518,1.44391174195,1.44271943793.
- r=2^.8: c=1.87969798773; 1.88880053197,1.88196370118,1.88026380004.
- random r=2.13488141426: c=3.70119767982; 3.72431781317,3.70694482780,3.70263242849.
- random r=1.90358888741: c=2.54946013472; 2.56325182755,2.55289114575,2.55031683817.

Initial sweep A=.1,.05,.025 failed the prespecified .04 asymptotic coefficient discrepancy criterion at r=2,A=.1 (observed coefficient 3.07054038461, error .07054038461). Repeated with amplitudes halved to test the local theorem, not claiming original acceptance or validating larger amplitudes. No CI replay or laboratory experiment.

Physical discriminator: independently measure both unstable rates and quartic force coefficients. Prepare the time-symmetric zero-velocity turning configuration with small transverse A and vary cross stiffness around g0. Measure both outgoing and incoming saddle return, center displacement shift u(0) A², energy exchange and signed failure to return at fixed g0. Compare the predicted coupling displacement to A² without fitting r. Rotationally symmetric r=1 and exact r=2 are independent controls; golden ratio is not selected. In practice near-saddle instability makes long-time tracking sensitive to preparation and noise; no prediction of an attractor or probability measure. Numerical controls are mathematical parameters, not laboratory calibrations.

## Executed reproduction

~~~python
import numpy as np
from scipy.integrate import solve_bvp, simpson, solve_ivp
from math import sqrt

def s(t): return 1/np.cosh(t)
def coefficient(r,L=12,tol=1e-10):
 g=r*(r+1)/2; t=np.linspace(0,L,401)
 def f(t,z): return np.vstack((z[1],(1-6*s(t)**2)*z[0]-g*sqrt(2)*s(t)**(1+2*r)))
 def bc(a,b):return [a[1],b[1]+b[0]]
 sol=solve_bvp(f,bc,t,np.zeros((2,t.size)),tol=tol,max_nodes=25000);assert sol.success,sol.message
 t=np.linspace(0,L,12001);Y=s(t)**r;X=sqrt(2)*s(t);u=sol.sol(t)[0]
 c=-(simpson(Y**4,x=t)+2*g*simpson(X*u*Y**2,x=t))/simpson(X**2*Y**2,x=t)
 return c,sol

def branch(r,A,L=12,tol=1e-9):
 g0=r*(r+1)/2;t=np.linspace(0,L,401);S=s(t);X=sqrt(2)*S;Y=S**r
 def f(t,z,p):
  x,v,w,j=z;g=p[0];return np.vstack((v,x*(1-x*x-g*A*A*w*w),j,w*(r*r-A*A*w*w-g*x*x)))
 def bc(a,b,p):return [a[1],a[3],a[2]-1,b[1]+b[0],b[3]+r*b[2]]
 sol=solve_bvp(f,bc,t,np.array([X,-X*np.tanh(t),Y,-r*Y*np.tanh(t)]),p=[g0],tol=tol,max_nodes=25000);assert sol.success,sol.message
 t=np.linspace(0,L,3001);x,p,w,j=sol.sol(t);y=A*w;q=A*j;g=sol.p[0]
 H=(p*p+q*q-x*x-r*r*y*y)/2+(x**4+y**4)/4+g*x*x*y*y/2
 work=simpson(-g*x*p*y*y,x=t);Ex=(p*p-x*x)/2+x**4/4
 return g,max(abs(H)),abs(Ex[-1]-Ex[0]-work),x[0],x[-1],y[-1]

if __name__=='__main__':
 rng=np.random.default_rng(671205);rates=[1.,2.,(1+sqrt(5))/2,2**.8,*rng.uniform(1.2,2.2,2)]
 rows=[];cs=[]
 for r in rates:
  g0=r*(r+1)/2;c,_=coefficient(r);c2,_=coefficient(r,15);assert abs(c-c2)<1e-7;cs.append((r,c,c2))
  if r==1:assert abs(c)<1e-7
  if r==2:assert abs(c-3)<1e-7
  for A in [.05,.025,.0125]:
   a=branch(r,A);b=branch(r,A,15,2e-10);q=(b[0]-g0)/A**2;err=abs(q-c2)
   assert abs(a[0]-b[0])<1e-7 and b[1]<1e-8 and b[2]<1e-8 and err<.04
   rows.append((r,A,c2,q,err,*b,abs(a[0]-b[0])))
  if r!=1: assert rows[-1][4]<rows[-2][4]<rows[-3][4]
 for row in rows:print(row)
 print('coefs',cs)
 print('summary',len(rows)*2,len(cs)*2,max(z[6] for z in rows),max(z[7] for z in rows),max(z[-1] for z in rows))
~~~

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for local theorem; independent audit pending. No prime/zeta input or emergent arithmetic spectrum; no fundamental discovery notification. P1 OPEN. Manager handoff: PSI66 infinitesimal cancellation persists as a genuine nonlinear return only on an amplitude-dependent coupling branch locally (unless symmetric exception); r=2 shift is exactly 3 A² to leading order. This is known-type bifurcation mathematics, not a universal physical selection law. RESUME HERE: follow board multichannel joint-return assignment; extend the local map to independent transverse channels and determine whether simultaneous cancellation requires independent tunings, then test joint return under a fixed calibrated Hamiltonian and nondegenerate preparation ensemble. No new queue or gate.
