# P-G96 — Full nonradial Hessian and a negative quadrupolar direction

2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (analytic quadratic form and finite discretization); continuum stability and P1/G1 OPEN. Internal handoff, not a fundamental RH discovery.

Preflight: AGENTS a45bff80; continuity 61459cfd; research state 91e1c96f; research log 4fccb595; protocol ca67d897; BOARD 1cd99bc5 (M96 tail); PRIME_GEOMETRY c633efb8, PG45/46 full Lorentz-invariant action and PG48 radial equations; PG92_COMPACT_PULSE ba0deec9, PG95 commit f1c75c817d6f8d533a659d838bd1f6c0638af883. CI summary 81690ddb (47550536419) predates this calculation, no claim of new CI verification. PG95 asks for nonradial Hessian instead of repeated radial optimization. Earlier raw transcripts and exhaustive historical archive not retrieved. One guessed PG90 filename returned 404; not needed for the action. No protected files, previous evidence or schedules modified.

## Derivation and falsifiable prediction

PG46 native action, dimensionless coordinates x=log(r/ell), tau=ct/ell, polar angle phi, n=(sin f cos theta,sin f sin theta,cos f), scalar a. Static energy in E0 units is 1/2 int dx dphi [e^(-2a)(f_x²+f_phi²+sin²f(theta_x²+theta_phi²))+a_x²+a_phi²+r²a²+lambda/r² sin²f(f_x theta_phi-f_phi theta_x)²], r dimensionless. Quartic covariant kinetic contribution lambda/2 sum F_0i², F_mu_nu=n dot (partial_mu n cross partial_nu n), as PG46. Background f=f(x), theta=N phi, a=a(x) stationary. Write v=f_x,b=a_x,s=sin f,c_f=cos f,e=exp(-2a). Perturb f by eps g cos(m phi), theta by eps q sin(m phi), a by eps h cos(m phi), m>=1. Put j=s q, d=j_x-v c_f j/s, z=N s g_x+m v j. On annulus s != 0, angular integration of static second variation divided by pi gives int Q dx, with

Q=e [g_x²+m²g²+d²+m²j²+4N c_f m g j+N² cos(2f)g²-4h(v g_x+N²s c_f g+N s m j)+2h²(v²+N²s²)]
 +h_x²+(m²+r²)h²
 +lambda/r² [z²+2Nv m s(g_x j+g d)+4c_f g Nv z+cos(2f)g² N²v²].

Kinetic Hessian density M=(r²e+lambda N²s²)g²+(r²e+lambda v²)j²+r²h². To obtain quartic term expand determinant f_x theta_phi-f_phi theta_x=Nv+eps(Ng_x+mvq)cos(m phi)+eps² m(g_x q cos²+g q_x sin²); multiply by sin²(f+eps g cos) and use angular averages. Time terms F_tphi=eps N s g_tau cos and F_tx=-eps v j_tau sin. Both angular parity copies have identical spectra (rotation); m=0 is separate, not inferred by setting m=0. For stationary backgrounds the coordinate Hessian agrees with tangent Hessian on compact annular variations. Singular chart endpoints require separate regularity analysis. M positive on finite annulus. Translation invariance of native full-plane energy implies formal m=1 zero mode (g,j,h)=(v,-N s,b)/r: differentiate Euler-Lagrange equations along Cartesian translations. Weak Hessian pairing vanishes against compact supported tests, not necessarily at artificial fixed endpoints. Explicit pinning by eta/2 int d²x p(r)(a-a_bg(r))² preserves this particular background but adds eta r² p h² to Q and breaks translation invariance. It is an investigator-chosen completion of the extra scalar radial Hessian term in PG92, not a native constitutive law.

For a generalized negative eigenvalue L<0 of finite K,M, linear autonomous perturbation grows as cosh(sqrt(-L) tau) from a displacement-only kick. Thus measure quadrupolar (m=2) deformation after an independently calibrated compact kick, both in unpinned medium and positive scalar pin controls. Compare variation of lambda and boundary extent; physical rate sqrt(-L)c/ell. No fit to arithmetic. A negative compact trial Rayleigh quotient refutes positive semidefiniteness of that discrete Hessian, irrespective of whether the spectrum near zero was exhaustively obtained.

## Executed local results

Python SciPy sandbox, two scripts below. Final first script 5 BVP solves and 30 annular eigenproblems (N=2,3, m=1..N+1; N3 lambda=.7,1,1.4; two grids). Five independent nonlinear-energy second differences and weak translation checks, max normalized Ward residual 6.1e-12; all final assertions passed (raw first run at epsilon=1e-4 failed finite-difference tolerance for N3 lambda=1.4, reran at 2e-5; no failed result suppressed). Initial shift choice using trial ray changed to fixed -.03, because m>N trial diverges near origin; no inference from its large quotient. Final second script nine refinements and six pinning calculations. Maximum first sweep normalized eigenpair residual <2e-10, targeted residual <5e-13 in M-vector normalization. All are floating-point receipts, not interval certification.

N3 m2 unpinned low eigenvalues at R=24 dx=.035, R=48 dx=.018, R=96 dx=.009/.0045:
lambda=.7: -.00048641, -.00142466, -.00151481, -.00151899.
lambda=1: .00141544, .00006031465, -.00017593, -.00017821.
lambda=1.4: .00184272, .00045859, .00011735, .00011598.
At finest grid, lambda=.7 m2 eigenvector multiplied by smooth cutoff (1 below r30, 0 above r40) has Rayleigh quotient -.00122158 (coarse R96 -.00121684). Finite support avoids outer boundary artifact; inner fixed radius exp(-8) still imposed. Native lambda=1 negativity only in expanded domain; cut at r40 is positive .00065696, so no claim of compact-core instability for that case. The finite linear growth rates for uncut lambda=.7 and 1 are approximately .0390 and .01335 in c/ell units. Positive scalar pinning eta=.12 with generic power p=(1+(r/2)^2)^-2 and smooth seeded perturbation p multiplied by exp(A sin x+B cos2x), A,B sampled uniform[-.25,.25] seed 961205: at lambda=.7 m2 eigenvalues -.00147498 and -.00147334; at lambda=1 -.00015974 and -.00015903. At lambda=1.4 the sampled low eigenvalue remains positive (.0001231/.00012361), which is not exhaustive stability certification. Thus radial stability/retention is insufficient for stability of the full texture model. In particular PG95 N3 power control cannot simply be assumed stable to all angular sectors. The exact pin potential was chosen for this test; PG95 did not specify a nonradial completion. m1 small positive values decrease under resolution/radius (consistent with translation, not an exact numerical zero). No nonlinear evolution or open-boundary unstable-mode growth measured; finite annulus with fixed walls, background outer radius 128, no inner-radius refinement, no continuum spectral proof or laboratory validation. Model-selected material constants, angular mode and windows; no autonomous prime spectrum or RH identification. No novelty priority claim.

## Replay (two executed scripts consolidated; comments shortened)

~~~python
import numpy as np
from scipy.integrate import solve_bvp,simpson
from scipy.special import expit
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
def background(N,lam):
 x=np.linspace(-9,np.log(128),1000)
 def fun(x,y):
  f,v,a,b=y;r2=np.exp(2*x);e=np.exp(np.clip(-2*a,-100,100));s=np.sin(f);c=np.cos(f);k=lam*N*N/r2;A=e+k*s*s
  return np.array([v,(e*N*N*s*c+2*e*b*v+2*k*s*s*v-k*s*c*v*v)/A,b,r2*a-e*(v*v+N*N*s*s)])
 def bc(l,r):return np.array([l[1]-N*(l[0]-np.pi),l[3],r[1]+N*r[0],r[2]])
 scale=lam**.25*(N/2)**.5;f=2*np.arctan(np.exp(-N*(x-np.log(scale))));v=-N*np.sin(f);a=.7*expit(-2*(x-np.log(scale)));b=-1.4*expit(2*(x-np.log(scale)))*expit(-2*(x-np.log(scale)))
 sol=solve_bvp(fun,bc,x,np.array([f,v,a,b]),tol=1e-8,max_nodes=30000);assert sol.success;return sol
def form(N,lam,x,bg,m,Y):
 f,v,a,b=bg;s=np.sin(f);c=np.cos(f);e=np.exp(-2*a);r2=np.exp(2*x);g,gx,j,jx,h,hx=Y;d=jx-v*c/s*j;z=N*s*gx+m*v*j
 Q=e*(gx*gx+m*m*g*g+d*d+m*m*j*j+4*N*c*m*g*j+N*N*np.cos(2*f)*g*g-4*h*(v*gx+N*N*s*c*g+N*s*m*j)+2*h*h*(v*v+N*N*s*s))
 Q+=hx*hx+(m*m+r2)*h*h+lam/r2*(z*z+2*N*v*m*s*(gx*j+g*d)+4*c*g*N*v*z+np.cos(2*f)*g*g*N*N*v*v)
 M=(r2*e+lam*N*N*s*s)*g*g+(r2*e+lam*v*v)*j*j+r2*h*h
 return Q,M
def assemble(sol,N,lam,m,R,dx):
 x=np.linspace(-8,np.log(R),int(np.ceil((8+np.log(R))/dx))+1);n=len(x);d=np.diff(x);K=np.zeros((n-1,6,6));M=K.copy()
 for t in [.5-.5/np.sqrt(3),.5+.5/np.sqrt(3)]:
  xx=x[:-1]+t*d;bg=sol.sol(xx);L=np.zeros((6,6,n-1))
  for k in range(3):
   L[2*k,k]=1-t;L[2*k,k+3]=t;L[2*k+1,k]=-1/d;L[2*k+1,k+3]=1/d
  q=[];mass=[]
  for k in range(6):
   a,b=form(N,lam,xx,bg,m,L[:,k]);q.append(a);mass.append(b);K[:,k,k]+=d*a/2;M[:,k,k]+=d*b/2
  for i in range(6):
   for j in range(i):
    a,b=form(N,lam,xx,bg,m,L[:,i]+L[:,j]);K[:,i,j]+=d*(a-q[i]-q[j])/4;M[:,i,j]+=d*(b-mass[i]-mass[j])/4;K[:,j,i]=K[:,i,j];M[:,j,i]=M[:,i,j]
 ids=3*np.arange(n-1)[:,None]+np.arange(6)[None,:]
 def mat(A):return coo_matrix((A.ravel(),(np.repeat(ids,6,axis=1).ravel(),np.tile(ids,(1,6)).ravel())),shape=(3*n,3*n)).tocsc()[3:-3,3:-3]
 return x,mat(K),mat(M)
def test(sol,N,lam):
 x=np.linspace(-6,3,10001);f,v,a,b=bg=sol.sol(x);r=np.exp(x);s=np.sin(f);c=np.cos(f);vp=sol.sol(x,1)[1];bp=sol.sol(x,1)[3]
 Y=np.array([v/r,(vp-v)/r,-N*s/r,-N*(c*v-s)/r,b/r,(bp-b)/r]);z=(x-.2)/1.6;P=np.where(abs(z)<1,(1-z*z)**4,0);Px=np.where(abs(z)<1,-8*z*(1-z*z)**3/1.6,0);Z=np.array([P,Px,.7*P,.7*Px,-.3*P,-.3*Px]);q,_=form(N,lam,x,bg,1,Y);q2,_=form(N,lam,x,bg,1,Z);q3,_=form(N,lam,x,bg,1,Y+Z);cross=simpson((q3-q-q2)/2,x=x);scale=np.sqrt(simpson(abs(q),x=x)*simpson(abs(q2),x=x));assert abs(cross)/scale<2e-6
 m=2;theta=np.arange(64)*2*np.pi/64;C=np.cos(m*theta)[:,None];S=np.sin(m*theta)[:,None];g,gx,j,jx,h,hx=Z;qq=j/s;qx=(jx-v*c/s*j)/s
 def energy(eps):
  F=f+eps*g*C;Fx=v+eps*gx*C;Fy=-eps*m*g*S;Tx=eps*qx*S;Ty=N+eps*m*qq*C;A=a+eps*h*C;Ax=b+eps*hx*C;Ay=-eps*m*h*S
  en=np.exp(-2*A)*(Fx*Fx+Fy*Fy+np.sin(F)**2*(Tx*Tx+Ty*Ty))+Ax*Ax+Ay*Ay+r*r*A*A+lam/r**2*np.sin(F)**2*(Fx*Ty-Fy*Tx)**2
  return simpson(en.mean(0),x=x)
 expected=simpson(form(N,lam,x,bg,m,Z)[0],x=x);eps=2e-5;observed=(energy(eps)+energy(-eps)-2*energy(0))/eps**2
 err=abs(observed/expected-1);assert err<2e-5;return cross/scale,err
def pin(x,eta,kind):
 d=np.diff(x);n=len(x);A=np.zeros((n-1,2,2));rng=np.random.default_rng(961205);aa,bb=rng.uniform(-.25,.25,2)
 for t in [.5-.5/np.sqrt(3),.5+.5/np.sqrt(3)]:
  xx=x[:-1]+t*d;rr=np.exp(xx);p=(1+(rr/2)**2)**-2
  if kind=='random':p*=np.exp(aa*np.sin(xx)+bb*np.cos(2*xx))
  v=np.array([1-t,t]);A+=d[:,None,None]/2*(eta*rr**2*p)[:,None,None]*np.outer(v,v)
 ids=3*np.arange(n-1)[:,None]+np.array([2,5]);return coo_matrix((A.ravel(),(np.repeat(ids,2,axis=1).ravel(),np.tile(ids,(1,2)).ravel())),shape=(3*n,3*n)).tocsc()[3:-3,3:-3]
def main():
 for N,lam in [(1,1.),(2,1.),(3,1.),(3,.7),(3,1.4)]:
  sol=background(N,lam);print('ward,fd',N,lam,test(sol,N,lam))
  if N==1:continue
  for m in range(1,N+2):
   for R,dx in [(24,.035),(48,.018)]:
    x,K,M=assemble(sol,N,lam,m,R,dx);f,v,a,b=sol.sol(x);g=np.sin(f)/np.exp(m*x);p=np.column_stack([g,g,np.zeros_like(g)])[1:-1].ravel();ray=p@(K@p)/(p@(M@p))
    ev,V=eigsh(K,k=5,M=M,sigma=-.03,which='LM',tol=1e-9,v0=np.ones(K.shape[0]));res=max(np.linalg.norm(K@V[:,i]-ev[i]*(M@V[:,i]))/(np.linalg.norm(K@V[:,i])+np.linalg.norm(M@V[:,i])+1e-30) for i in range(len(ev)));assert res<1e-6
    print('modes',N,lam,m,R,dx,ray,ev,res)
 for lam in [.7,1.,1.4]:
  sol=background(3,lam)
  for R,dx in [(48,.018),(96,.009),(96,.0045)]:
   x,K,M=assemble(sol,3,lam,2,R,dx);ev,V=eigsh(K,k=4,M=M,sigma=-.003,which='LM',tol=1e-10,v0=np.ones(K.shape[0]));p=V[:,0];r=np.exp(x[1:-1]);cut=np.clip((40-r)/10,0,1);cut=cut*cut*(3-2*cut);trial=(p.reshape(-1,3)*cut[:,None]).ravel();ray=trial@(K@trial)/(trial@(M@trial));res=np.linalg.norm(K@p-ev[0]*(M@p))/(np.linalg.norm(M@p)+1e-30);assert res<1e-6
   print(lam,R,dx,ev,ray,res)
   if lam==.7 and R==96:assert ray<-.001
   if R==96 and dx==.0045:
    for kind in ['power','random']:
     ee=eigsh(K+pin(x,.12,kind),k=4,M=M,sigma=-.003,which='LM',tol=1e-10,v0=np.ones(K.shape[0]),return_eigenvectors=False);print('pin',lam,kind,np.sort(ee))
if __name__=='__main__':main()
~~~

## Manager handoff / RESUME HERE

Audit native quartic angular Hessian, translation identity and negative compact Rayleigh direction. Distinguish angular symmetry breaking from radial leakage. Next execute fixed physical compact perturbation m2 growth and outer/inner radius convergence, including projection onto the actual negative mode, local energy and outgoing flux; compare m1 translation and nonnegative sampled m3 controls. Do not treat radial retention as general stability, and do not claim a fundamental law or RH connection. No notification at present because only a scoped model calculation, not decisive broad falsification. Previous research and schedules unchanged.
