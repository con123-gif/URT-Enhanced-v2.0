# P-G68 — 2026-12-04 — free release of constrained mixed modes: traction predicts emitted energy

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for frozen-coefficient transmission identity; finite numerical test of its short-time physical prediction in the PG49/51 matched model. P1/G1 OPEN. Manager handoff here. No user-facing notification warranted.

## Continuity and decision

Read root AGENTS a45bff80, continuity 61459cfd, research state 91e1c96f, log 4fccb595, protocol ca67d897, BOARD M68 fac2ab39, PRIME_GEOMETRY c633efb8, PG51 6dcec43d (commit 8d48eb6fb60c1fcf9acee80c9ac71769dfa184f8), PG52 fb1ed87d, PG66 d1f53f69 and PG67 549b2da5 (commit fb7a4f1913b96c8cdfb3fc26f3c9a22b82889ec2). Board main-file anchor misses these later auxiliary notes: the requested homogeneous traction screen already exists as PG51, and PG52 already shows all combined rotation sectors have open exterior channels. PG67 retired its prepared relative-winding sector. Do not repeat either screen or another driven null. Here perform genuine free time evolution after removing the cavity constraint, with no source or external force during evolution. Current conversation contains prior run summaries and corrected mission; full historical transcripts, all auxiliary peer records and independent replay of old certificates remain unrecovered. Separate owned note only; no changes to old queues, gates, workflows, board, previous files or schedules.

## Local traction-to-radiation prediction

Consider a linear reciprocal wave medium on either side of a physical interface x=0, initial displacement continuous and initial velocity zero. Principal energy density per length is (M_j u_t² + A_j u_x²)/2, j=L,R, A_j,M_j positive constants, speed c_j=sqrt(A_j/M_j), characteristic impedance Z_j=sqrt(A_j M_j). Assume time-independent coefficients, no source after release, and initially piecewise affine displacement with left and right traction P_L,P_R. For constant coefficients and zero lower-order terms, the Riemann solution near the interface is exact: changes travel away from the interface, hence left change in traction is +Z_L v and right change is -Z_R v, v common interface velocity. Traction continuity gives
    v=-(P_L-P_R)/(Z_L+Z_R).
If the right initial field is zero (including slope), its outgoing wave has positive energy per length M_R v² and occupies length c_R t. Thus
    E_R(t)=Z_R |tau|² t/(Z_L+Z_R)²,   tau=P_L-P_R.
The formula applies exactly while the local affine initial profiles and material constants cover the domain of dependence. It generalizes componentwise when principal matrices are diagonal; lower-order mixing can enter the initial traction. This is an interface characteristic calculation, not a resonance linewidth or a claim about long-time decay. At a smooth or piecewise smooth spatially variable interface with bounded lower-order terms and finite one-sided gradients it predicts the leading term of E_R(t) as t->0+: freezing coefficients on the O(t) characteristic neighborhood and the initial one-sided data yields the local Riemann problem. Only the constant-coefficient Riemann formula is asserted as exact here; full variable-coefficient asymptotic theorem not independently established.

For native PG49/PG51 radial g,h on x=log r, the g principal stiffness A_i=e^(-2a)+lambda N² sin²(f)/r² and inertia density in x is r² A_i. Converting to physical dimensionless radial r, principal stiffness and mass density are both r A_i. In exactly vacuum matched exterior A_e=1. Both speeds 1 (physical c after restoring ell, c and the common overall energy normalization). Scalar h has principal stiffness 1 in x, so both exterior scalar and tangent share speed. The mixed term in g traction comes from the native H matrix; at the constrained boundary g=0 the omitted weak row includes it. Initial scalar exterior is the decaying solution below its gap; in continuum its traction is matched. At the instant of free release the g displacement and velocity in the exterior are zero; initial g traction is not necessarily zero. Prediction in the dimensionless radial energy normalization:
    E_open(t)/t -> tau²/[R(1+A_i(R))²].
At vacuum A_i=1 this is tau²/(4R), not zero even though initial displacement at R is zero. The emitted energy is supplied by the initial stored field energy, not an applied drive. A zero tau eliminates this first-order leakage, but is not sufficient by itself for arbitrary initial data to remain dark: the full eigenmode and scalar conditions must also hold (PG51). This is a direct measurable distinction between an initial node and a free bound state. Physical units: multiply dimensionless energy by the independent stiffness/angle normalization used to define the radial energy, and dimensionless rate by c/ell; the square of the traction is in the same dimensionless normalization. No arithmetic labels enter the formula except through the geometry of the independently prepared mode.

## Executed matched-model experiment

Local Python NumPy/SciPy. PG51 stationary background and native radial Hessian, approximate vacuum matching at R. For each case solve one constrained scalar-Robin eigenvalue with g(R)=0 (nearest iteration to selected shift, not exhaustive; selected mode can differ across geometries); include exterior evanescent scalar tail and zero g, zero initial velocities. Join actual interior and exterior finite element matrices at R; no constraint at R during evolution. Exterior extends 12 dimensionless length units to a fixed wall; time horizon .64, much shorter than wall roundtrip in the continuum. The scalar initial tail is cut at the wall, small but nonzero truncation; no exact infinite-domain free eigenmode claim. Use implicit midpoint, which preserves the time-independent quadratic Hamiltonian exactly in exact arithmetic, with sparse linear solves. Measure positive exterior g energy only, not scalar redistribution. Core log mesh fixed; physical radial mesh .04,.02,.01 and dt=dr/5 (rounded to reach .64). Sample t=.16,.32,.64. There are six native configurations and a symmetry-separated scalar attractive well control, three refinements each = 21 actual free trajectories. Native N=1,2,4, power-law positive scalar stiffness at N=2, seeded random lambda and scalar stiffness at N=3, and R=24 aperture at N=2. All controls chosen independently, not fitted. Well changes native scalar coercivity deliberately; its open component stays decoupled.

Fine-resolution results (N, R, scalar perturbation; omega, abs(tau), predicted E_open/t; measured/predicted at .16,.32,.64):
- 1,12,0: .48925135, .70432661, .01036865150; 1.00267308, .99811304, .98085675.
- 2,12,0: .49667056, .72402122, .01095275405; 1.00258984, .99772876, .97924232.
- 4,12,0: .12972238, .25443557, .00137320936; 1.00495677, 1.00606214, 1.01004079.
- 2,12,power .15: .49764436, .72574949, .01100510572; 1.00258155, .99769585, .97911378.
- 3,12,lambda=.8749358121268287,power .13748411351255774: .56139214, .81852473, .01401091042; 1.00197556, .99519802, .96920888.
- 2,24,0: .37970301, .54721253, .00311928207; 1.00176169, .99790614, .98672774.
- Decoupled scalar well N=2,R=12,eta=-1.2: .79496201, abs(tau)=2.83095e-16; largest sampled E_open/t at fine resolution 1.02168e-30.

Maximum total energy discrepancy 1.2745360322696797e-13 (denominator max(1,abs E0), not necessarily relative); max constrained residual 2.719737463642572e-12. At .16 fine native slopes differ from predicted by at most .00495677 fraction; at .32 by at most .00606214; at .64 by at most .03079112. This is finite-time agreement not a numerical proof of the limit t->0; spatial and temporal refinement tied together, fixed core mesh, no independent infinite-domain convergence. All programmed assertions passed. The initial modes are prepared; no spontaneous selection, prime spectrum, zeta modes, or fundamental RH-related physical law established. Energy is quadratic small-amplitude model energy; no nonlinear field dynamics, microscopic realization, experimental measurement or CI replay.

## Reproduction (executed local code; print formatting retained)

```python
import numpy as np
from scipy.integrate import solve_bvp
from scipy.special import expit,kve
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh,splu

def background(N,lam):
 x=np.linspace(-9,np.log(128),1000)
 def fun(x,y):
  f,v,a,b=y;r2=np.exp(2*x);e=np.exp(np.clip(-2*a,-100,100));s=np.sin(f);c=np.cos(f);k=lam*N*N/r2;A=e+k*s*s
  return np.array([v,(e*N*N*s*c+2*e*b*v+2*k*s*s*v-k*s*c*v*v)/A,b,r2*a-e*(v*v+N*N*s*s)])
 def bc(l,r):return np.array([l[1]-N*(l[0]-np.pi),l[3],r[1]+N*r[0],r[2]])
 z=x-np.log(lam**.25*(N/2)**.5);f=2*np.arctan(np.exp(-N*z));y=np.array([f,-N*np.sin(f),.7*expit(-2*z),-1.4*expit(2*z)*expit(-2*z)])
 s=solve_bvp(fun,bc,x,y,tol=1e-8,max_nodes=30000);assert s.success;return s

def assemble(x,sol,N,lam,kind,eta):
 n=len(x);d=np.diff(x);ids=np.array([2*np.arange(n-1),2*np.arange(n-1)+1,2*np.arange(1,n),2*np.arange(1,n)+1]).T
 ke=np.zeros((n-1,4,4));me=np.zeros_like(ke)
 for t in [.5-.5/np.sqrt(3),.5+.5/np.sqrt(3)]:
  xx=x[:-1]+t*d;r=np.exp(xx);f,v,a,b=sol.sol(xx) if sol is not None else np.zeros((4,len(xx)));e=np.exp(-2*a);s=np.sin(f);c=np.cos(f);k=lam*N*N/r**2
  H=np.zeros_like(ke);H[:,0,0]=N*N*e*np.cos(2*f)+k*np.cos(2*f)*v*v;H[:,1,1]=e+k*s*s;H[:,2,2]=r*r+2*e*(v*v+N*N*s*s);H[:,3,3]=1
  H[:,0,1]=H[:,1,0]=2*k*s*c*v;H[:,1,2]=H[:,2,1]=-2*e*v;H[:,0,2]=H[:,2,0]=-2*e*N*N*s*c
  H[:,2,2]+=eta*r*r*(np.exp(-(r/2)**2) if kind=='gaussian' else (1+(r/2)**2)**-2)
  W=np.zeros_like(H);W[:,0,0]=r*r*e+lam*N*N*s*s;W[:,2,2]=r*r
  L=np.broadcast_to(np.array([[1-t,0,t,0],[-1,0,1,0],[0,1-t,0,t],[0,-1,0,1]]),(n-1,4,4)).copy();L[:,1,:]/=d[:,None];L[:,3,:]/=d[:,None]
  ke+=d[:,None,None]/2*(L.transpose(0,2,1)@H@L);me+=d[:,None,None]/2*(L.transpose(0,2,1)@W@L)
 ii=np.repeat(ids,4,axis=1).ravel();jj=np.tile(ids,(1,4)).ravel()
 return tuple(coo_matrix((a.ravel(),(ii,jj)),shape=(2*n,2*n)).tocsc() for a in [ke,me])

def mode(K,M,R,target):
 K=K[1:,1:];M=M[1:,1:]; b=K.shape[0]-2;keep=np.delete(np.arange(K.shape[0]),b);Kc=K[keep,:][:,keep];Mc=M[keep,:][:,keep];m=Kc.shape[0];end=np.zeros(m);end[-1]=1
 l=target
 for i in range(40):
  q=R*np.sqrt(1-l);Z=-q*kve(1,q)/kve(0,q);A=Kc-diags(Z*end,format='csc');vals,V=eigsh(A,k=3,M=Mc,sigma=l,which='LM',tol=1e-10,v0=np.linspace(1,2,m));j=np.argmin(abs(vals-l));new=vals[j];u=V[:,j]
  if abs(new-l)<1e-11:break
  l=new
  assert 0<l<1
 else:raise RuntimeError('iteration')
 full=np.zeros(K.shape[0]);full[keep]=u; tau=float((K@full-l*M@full)[b]);res=np.linalg.norm(A@u-l*Mc@u);return l,np.r_[0,full],tau,res

def run(N,lam,kind,eta,R,dr,sol,target):
 x=np.r_[np.linspace(-9,np.log(3),350),np.log(np.linspace(3,R,int(np.ceil((R-3)/dr))+1)[1:])];xo=np.log(np.linspace(R,R+12,int(np.ceil(12/dr))+1)); ni=2*len(x);no=2*len(xo)
 Ki,Mi=assemble(x,sol,N,lam,kind,eta);Ke,Me=assemble(xo,None,N,0,'gaussian',0)
 l,U,tau,res=mode(Ki,Mi,R,target);assert res<2e-7
 def join(A,B):
  from scipy.sparse import block_diag
  B=B.tocoo();P=coo_matrix((B.data,(B.row+ni-2,B.col+ni-2)),shape=(ni+no-2,ni+no-2)).tocsc()
  return (block_diag((A,coo_matrix((no-2,no-2))),format='csc')+P)[1:-2,1:-2]
 K=join(Ki,Ke);M=join(Mi,Me)
 rr=np.exp(xo);kap=np.sqrt(1-l);h=U[-1]*np.exp(-kap*(rr-R))*kve(0,kap*rr)/kve(0,kap*R);h[-1]=0
 full=np.r_[U,np.column_stack((np.zeros(len(xo)-1),h[1:])).ravel()];u=full[1:-2].copy();v=np.zeros_like(u)
 dt=dr/5;times=np.array([.16,.32,.64]);nsteps=int(round(times[-1]/dt));dt=times[-1]/nsteps;B=splu(M+dt*dt/4*K)
 Kg=Ke[::2,::2];Mg=Me[::2,::2]
 def energy(u,v):return .5*(u@(K@u)+v@(M@v))
 def eg(u,v):
  uu=np.r_[0,u,0,0][ni-2::2];vv=np.r_[0,v,0,0][ni-2::2];return .5*(uu@(Kg@uu)+vv@(Mg@vv))
 e0=energy(u,v);err=0;out=[]
 for j in range(nsteps):
  w=B.solve(M@v-dt/2*(K@u));u+=dt*w;v=2*w-v
  err=max(err,abs(energy(u,v)-e0)/max(1,abs(e0)))
  if j+1 in [round(t/dt) for t in times]:out.append((j+1)*dt and eg(u,v)/((j+1)*dt))
 if sol is not None:
  f,_,a,_=sol.sol(np.log(R));Ai=np.exp(-2*a)+lam*N*N/R**2*np.sin(f)**2
 else:Ai=1.
 pred=tau*tau/(R*(1+Ai)**2);rat=np.array(out)/pred if pred>1e-15 else np.array(out)
 print(N,lam,kind,eta,R,dr,'freq',np.sqrt(l),'tau',tau,'pred',pred,'slopes',out,'ratios',rat,'energy',err,'res',res,flush=True)
 assert err<1e-7
 return np.array(out),pred,err,res,l,tau

if __name__=='__main__':
 rng=np.random.default_rng(681204)
 cases=[(1,1.,'gaussian',0.,12),(2,1.,'gaussian',0.,12),(4,1.,'gaussian',0.,12),(2,1.,'power',.15,12),(3,float(rng.uniform(.8,1.2)),'power',float(rng.uniform(.05,.2)),12),(2,1.,'gaussian',0.,24),(2,0.,'gaussian',-1.2,12)]
 for N,lam,kind,eta,R in cases:
  sol=background(N,lam) if lam else None
  vals=[run(N,lam,kind,eta,R,dr,sol,.632 if not lam else .2) for dr in [.04,.02,.01]]
  if lam:
   a,p,*_=vals[-1];assert abs(a[0]/p-1)<.3,(a,p);assert abs(vals[-2][0][0]-a[0])/p<.12
  else:assert max(abs(vals[-1][0]))<1e-12 and abs(vals[-1][-1])<1e-8
```

## Manager handoff and next decision

Audit frozen-interface characteristic signs, dimensionless radial normalization, omitted-row traction vs continuum trace, finite exterior initial conditions and energy budget. Physical test: measure both independently calibrated impedances and initial traction of a prepared constrained mode, then release without further drive and record outward early-time energy in a nonreflecting annulus. Compare decoupled scalar-only control; vary R, stiffness, winding magnitude, and observation time with no frequency fitting. No prime-specific physical consequence follows, nor does a node imply stability. PG49–52 and this free-release experiment collectively retire the simple cavity-node mechanism as a sufficient arithmetic generator, not all possible free mixed modes. Next distinct step: assess a genuinely autonomous intrinsic geometry using a physical multiplicative observable and a conservation law, avoiding already retired winding-relabeling, threshold calibration and cavity-node routes. Compare latest manager/peer auxiliary notes before selecting a mechanism. No claim of novelty of classical transmission identity. No fundamental discovery; do not notify. Previous research unchanged.
