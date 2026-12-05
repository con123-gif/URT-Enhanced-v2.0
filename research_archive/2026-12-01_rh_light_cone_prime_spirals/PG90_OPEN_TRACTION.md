# P-G90 — Open traction distinguishes a constrained mixed mode from a free nonradiating mode
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact finite-matrix identities and numerical receiver test. P1/G1 OPEN. Internal manager handoff; not a fundamental discovery.

Preflight: AGENTS read; state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, PRIME_GEOMETRY c633efb8 (PG48–50 reviewed), BOARD ba6aae03 (M90 explicitly assigns homogeneous mixed-mode open traction), PG89 864f8992cefd4c224062a066e5dea29ecbb60353. Prior CI 72aab114 at efe075f predates this session. Conversation retrieval recovered Nov30 exponent cone and phase definitions, Dec1 unsigned geometry and dark root-accessible modes, Dec4 mixed-mode balance; no full historical transcripts or independent laboratory ringdown evidence retrieved. Scope distinct from PG82–89 discrete chain and PG50 two-source forced null. General constrained-eigenvalue/receptance-zero theory is known, see https://doi.org/10.1016/j.ymssp.2025.113532 ; no literature priority claim.

## Exact traction test and positive antiresonance slope
Use PG50's stationary radial geometry and quadratic form, vacuum exterior approximation, one propagating tangent channel and one evanescent scalar channel for 0<w<1. Dimensionless w=omega ell/c, lambda=w^2 here (distinct from PG50's quartic material coefficient, called lam in script). Let p be open endpoint DOF, e_p its unit column, h scalar endpoint, D(lambda)=K-lambda M-Z_g(lambda)e_p e_p^T-Z_a(lambda)e_h e_h^T. Z_g=z H_N^(1)'(z)/H_N^(1)(z), z=Rw; Im Z_g=beta>0. Z_a=-q K_1(q)/K_0(q), q=R sqrt(1-lambda), real negative in this interval. M positive. For real lambda, imaginary part of u* D u is -beta |u_p|^2. Therefore every real homogeneous solution has u_p=0; its interior constrained equation C u_c=0 and open traction t=e_p^T D u must both hold. Conversely a constrained vector with t=0 solves full D u=0. This is necessary and sufficient for the finite matched system, not a theorem for all radial geometries or exact coupled infinite exterior.

For a simple constrained kernel and nonzero t, D is invertible: any null vector must be in that same kernel and must have zero t, contradiction. More generally if D is invertible and D u=t e_p, then
  D^-1 e_p=u/t,    r=e_p^T D^-1 e_p=0.
Thus constrained roots with nonzero traction are *exact driving-point antiresonances*, not free modes. A force at the port holds the prepared node; removing it leaves a nonzero residual force. One-channel flux under unit port drive is proportional to beta |r|^2 (physical harmonic average power includes omega/2 and energy normalization). At a simple antiresonance, derivative of r with respect to lambda is
  r' = -(u/t)^T D' (u/t) = (u^T M u + Z_a'(lambda) |u_h|^2)/t^2 > 0.
Here u,t are real at the root; the tangent impedance derivative drops out because u_p=0. Positivity of Z_a' follows from differentiating the minimum exterior energy form integral_R^infinity r (|h'|^2+(1-lambda)|h|^2) dr with h(R)=1 and decay: its minimum equals -Z_a and derivative is minus the exterior mass integral. Therefore slope measures TOTAL trapped scalar-tail plus interior mass divided by traction squared, not a zero width. Near root, outward flux grows quadratically with lambda detuning with coefficient beta (r')^2. This gives two independent observables (force/displacement slope and outward flux); neither implies physical spectral poles on an arithmetic line. No prime or zeta inputs.

## Executed numerical experiment
Local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/pg90.py, exit 0. Four independently selected backgrounds/controls N=1,2 (lam=1), N=3 (lam=1, positive power-law scalar perturbation eta=.12), seeded randomized N=2 lam=1.1127624134657865 eta=.18151113229951021 Gaussian. Background solves with R_background=128; perturbation has zero first variation about background, modifies only quadratic scalar stiffness. Matching radius R=24,36; dx=.035,.0175. 12 assemblies, 94 positive constrained roots in sampled 0<w<.95, obtained by iterating the shifted generalized eigenproblem with scalar DtN evaluated at the previous eigenvalue. Not a certified complete eigenvalue count: shift-invert window, skipped negative seeds and possible branch ordering must be audited; no continuum nonexistence claim. All measured tractions nonzero. Minimum absolute traction for unit interior mass .019893013014068414, max interior residual 1.50565367e-13, max absolute unit-drive port displacement 4.59783924e-12, max relative D^-1 e_p vs u/t mismatch 1.59628928e-11. Slope centered differences h=1e-7 in lambda, independently differentiated exterior impedance numerically; maximum relative complex slope error 6.65699888888648e-7. All programmed final assertions passed. Max R=24 mesh-frequency change .0007635774228701431, max relative traction change .002640087117341205. R=24 constrained root counts 7,7,6,7 at each mesh; R=36 counts 10 each. Aperture changes root positions appreciably, as expected for a constraint imposed at different radii.

31 exploratory complex determinant root attempts (15 at fine R=24, 16 at R=36); all printed solver success and negative imaginary parts, but no programmed pole assertions and guesses can converge to same pole. E.g. N1 at R24 roots .403969-.185855i, .656823-.180087i, .916563-.173480i; R36 .077792-.099466i, .350247-.130087i, .607737-.115471i, .868405-.105524i. They are NOT aperture-invariant resonances; artificial vacuum replacement of nonzero background tails and discretization reflections may generate these poles, and outgoing complex continuation magnifies matching errors. No time-domain ringdown performed. No certified exclusion of other roots or real embedded eigenvalues in exact field. This is a successful antiresonance discriminator but not a credible discovery of actual decay rates. A generic power-law and randomized material control both give the same scoped antiresonance mechanism; no prime or universal half threshold.

## Reproduction (final executed script)
~~~python
import numpy as np
from scipy.integrate import solve_bvp
from scipy.special import expit,hankel1,h1vp,kve
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh,splu
from scipy.optimize import root

def background(N,lam):
 x=np.linspace(-9,np.log(128),1000)
 def fun(x,y):
  f,v,a,b=y;r2=np.exp(2*x);e=np.exp(np.clip(-2*a,-100,100));s=np.sin(f);c=np.cos(f);k=lam*N*N/r2;A=e+k*s*s
  return np.array([v,(e*N*N*s*c+2*e*b*v+2*k*s*s*v-k*s*c*v*v)/A,b,r2*a-e*(v*v+N*N*s*s)])
 def bc(l,r):return np.array([l[1]-N*(l[0]-np.pi),l[3],r[1]+N*r[0],r[2]])
 scale=lam**.25*(N/2)**.5;f=2*np.arctan(np.exp(-N*(x-np.log(scale))));v=-N*np.sin(f);a=.7*expit(-2*(x-np.log(scale)));b=-1.4*expit(2*(x-np.log(scale)))*expit(-2*(x-np.log(scale)))
 sol=solve_bvp(fun,bc,x,np.array([f,v,a,b]),tol=1e-8,max_nodes=30000);assert sol.success;return sol

def assemble(sol,N,lam,R,dx,eta,kind):
 x=np.r_[np.linspace(-9,np.log(8),int(np.ceil((np.log(8)+9)/dx))+1),np.log(np.linspace(8,R,int(np.ceil((R-8)/(5*dx)))+1)[1:])];n=len(x);d=np.diff(x)
 ids=np.array([2*np.arange(n-1),2*np.arange(n-1)+1,2*np.arange(1,n),2*np.arange(1,n)+1]).T
 ke=np.zeros((n-1,4,4));me=np.zeros_like(ke)
 for t in [.5-.5/np.sqrt(3),.5+.5/np.sqrt(3)]:
  xx=x[:-1]+t*d;f,v,a,b=sol.sol(xx);r=np.exp(xx);e=np.exp(-2*a);s=np.sin(f);c=np.cos(f);k=lam*N*N/r**2
  H=np.zeros_like(ke);H[:,0,0]=N*N*e*np.cos(2*f)+k*np.cos(2*f)*v*v;H[:,1,1]=e+k*s*s;H[:,2,2]=r*r+2*e*(v*v+N*N*s*s)+eta*r*r*(np.exp(-(r/2)**2) if kind=='gaussian' else (1+(r/2)**2)**-2);H[:,3,3]=1
  H[:,0,1]=H[:,1,0]=2*k*s*c*v;H[:,1,2]=H[:,2,1]=-2*e*v;H[:,0,2]=H[:,2,0]=-2*e*N*N*s*c
  W=np.zeros_like(H);W[:,0,0]=r*r*e+lam*N*N*s*s;W[:,2,2]=r*r
  L=np.broadcast_to(np.array([[1-t,0,t,0],[-1,0,1,0],[0,1-t,0,t],[0,-1,0,1]]),(n-1,4,4)).copy();L[:,1,:]/=d[:,None];L[:,3,:]/=d[:,None]
  ke+=d[:,None,None]/2*(L.transpose(0,2,1)@H@L);me+=d[:,None,None]/2*(L.transpose(0,2,1)@W@L)
 ii=np.repeat(ids,4,axis=1).ravel();jj=np.tile(ids,(1,4)).ravel()
 K=coo_matrix((ke.ravel(),(ii,jj)),shape=(2*n,2*n)).tocsc()[1:,1:];M=coo_matrix((me.ravel(),(ii,jj)),shape=(2*n,2*n)).tocsc()[1:,1:]
 return K,M

def za(R,w):
 q=R*np.sqrt(1-w*w+0j);return -q*kve(1,q)/kve(0,q)
def zg(N,R,w):
 z=R*w;return z*h1vp(N,z)/hankel1(N,z)
def constrained(K,M,N,R):
 n=K.shape[0];p=n-2;ids=np.delete(np.arange(n),p);kc=K[ids,:][:,ids];mc=M[ids,:][:,ids];v=np.zeros(n-1);v[-1]=1;P=diags(v,format='csc');nn=int(R/np.pi)+8
 def eig(lam):
  vals,vecs=eigsh(kc-za(R,np.sqrt(max(lam,0))).real*P, k=nn,M=mc,sigma=-.05,which='LM',tol=1e-10,v0=np.ones(n-1));order=np.argsort(vals);return vals[order],vecs[:,order]
 # upper end boundary has less scalar stiffness than any subgap lambda, so eigenvalues lower bounds
 low,_=eig(.999999999); assert low[-1]>.95**2
 rows=[]
 for j,l in enumerate(low):
  if l<=0 or l>=.95**2:continue
  for it in range(20):
   vals,vs=eig(l);new=vals[j]
   if abs(new-l)<2e-12:break
   l=new
  else:raise RuntimeError(('fixedpoint',j,l,new))
  if new>.95**2:continue
  w=np.sqrt(new);u=np.zeros(n);u[ids]=vs[:,j];u/=np.sqrt(u@(M@u));D=(K-w*w*M).astype(complex).tolil();D[p,p]-=zg(N,R,w);D[-1,-1]-=za(R,w);D=D.tocsc();res=D@u;t=res[p];r=np.linalg.norm(res[ids]);e=np.zeros(n);e[p]=1
  y=splu(D).solve(e.astype(complex));err=np.linalg.norm(y-u/t)/np.linalg.norm(u/t)
  def point(l):
   ww=np.sqrt(l);dd=(K-l*M).astype(complex).tolil();dd[p,p]-=zg(N,R,ww);dd[-1,-1]-=za(R,ww);return splu(dd.tocsc()).solve(e.astype(complex))[p]
  h=1e-7;zaprime=(za(R,np.sqrt(new+h))-za(R,np.sqrt(new-h))).real/(2*h);pred=(1+zaprime*u[-1]**2)/abs(t)**2
  slope=(point(new+h)-point(new-h))/(2*h);se=abs(slope/pred-1)
  rows.append((w,abs(t),r,abs(y[p]),err,it,se))
 return np.array(rows)

def pole(K,M,N,R,guess):
 # eliminate interior, retain two vacuum boundary channels. Real outgoing positive frequency continued into lower half plane.
 def f(z,full=False):
  w=complex(*z);D=(K-w*w*M).tocsc();A=D[:-2,:-2];B=D[:-2,-2:].toarray();Q=D[-2:,-2:].toarray()-B.T@splu(A).solve(B);Q[0,0]-=zg(N,R,w);Q[1,1]-=za(R,w);val=np.linalg.det(Q)
  return (Q,val) if full else [val.real,val.imag]
 s=root(f,[guess,-.03],tol=1e-10);Q,val=f(s.x,True);rel=abs(val)/max(1,np.linalg.norm(Q)**2);return s.success,complex(*s.x),rel

def main():
 rng=np.random.default_rng(901205);cases=[(1,1.,0.,'gaussian'),(2,1.,0.,'gaussian'),(3,1.,.12,'power'),(2,float(rng.uniform(.8,1.2)),float(rng.uniform(.03,.2)),'gaussian')];count=0;allrows=[]
 for N,lam,eta,kind in cases:
  sol=background(N,lam);records=[]
  for R,dx in [(24,.035),(24,.0175),(36,.035)]:
   K,M=assemble(sol,N,lam,R,dx,eta,kind);rows=constrained(K,M,N,R);count+=len(rows);allrows.extend(rows);records.append(rows);print('case',N,lam,eta,kind,R,dx,'roots',len(rows),'min traction',rows[:,1].min(),'max residual/port/relative',rows[:,2:5].max(0),'frequencies',rows[:,0],flush=True)
   if (R==24 and dx==.0175) or R==36:
    for w in rows[::max(1,len(rows)//3),0]:print('pole attempt',w,pole(K,M,N,R,w),flush=True)
  a,b=records[:2];assert len(a)==len(b);print('refinement',max(abs(a[:,0]-b[:,0])),max(abs(a[:,1]-b[:,1])/np.maximum(b[:,1],1e-15)),flush=True)
 allrows=np.array(allrows);print('summary',count,'min traction',allrows[:,1].min(),'max',allrows[:,2:5].max(0),'slope',allrows[:,6].max(),flush=True);assert allrows[:,6].max()<1e-4;assert allrows[:,1].min()>1e-4 and allrows[:,2].max()<1e-6 and allrows[:,3].max()<1e-6 and allrows[:,4].max()<1e-5
if __name__=='__main__':main()
~~~

## Manager handoff and resume
Measure the independently calibrated boundary traction on a prepared standing mode; release the constraint and record actual outgoing energy, not solely a port node or suppressed drive. The predicted positive detuning slope includes evanescent mass, and is independent of the outgoing tangent impedance at the zero itself. Real experimental medium may have additional open channels, losses, nonvacuum tails and nonradial perturbations; no lab validation. Selected windings and constitutive laws are inputs, not emergent prime geometry. Reject a source-null/constrained-root argument for a free localized mode; do not repeat this family of radial source-null sweeps. Next: investigate distinct symmetry representations or use actual autonomous time-domain release with convergent nonreflecting layers before claiming a pole, coordinating with manager to avoid duplication. No fundamental RH physics or substantial discovery; no notification requested. No previous files, old physical gates, workflows, registry, schedules or peer files changed. Independent audit and CI replay pending.
