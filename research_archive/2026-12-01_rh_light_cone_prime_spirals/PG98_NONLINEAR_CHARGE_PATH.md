# P-G98 — finite-amplitude, charge-preserving nonlinear energy path

2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the explicit path and sampled finite quadrature; P1/G1 OPEN. Not autonomous nonlinear field evolution.

Preflight: root AGENTS read; state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd; CI summary 5f40bad6 (run 47561770749, 20:12:57 UTC; all physical gates open, predates this run). BOARD M98 assigns homogeneous mixed-mode traction/free ringdown; PG97's more specific continuation is nonlinear saturation/shape splitting. This run tests a necessary energetic precursor, not an additional radial optimization or another traction sweep. PRIME_GEOMETRY c633efb8; PG96 source commit ed49dff1c05c7d749f2babd83ccd5b8fcf6c4487; PG97 exact commit 528b4f0a1a4c7e5711825f8d203960e7be556122. Earlier full conversations and exhaustive archive not recovered. No changes to previous records, protected files, board, gates or schedules.

## Derivation
Use PG46/96 native S² field n and scalar a, dimensionless x=log(r/ell), angle phi and tau=ct/ell. Static E/(pi E0)=int dx angular mean[e^(-2a)(|n_x|²+|n_phi|²)+a_x²+a_phi²+r²a²+lambda/r² F²], F=n dot(n_x cross n_phi). N=3, lambda=.7 as in PG97. At radial stationary field n0, use orthonormal frame (n0,e_f,e_theta) with theta=3phi. Let W=g cos(2phi)e_f+j sin(2phi)e_theta, H=h cos(2phi). Define n_e=(n0+e W)/sqrt(1+e²|W|²), a_e=a0+e H. All denominators strictly positive; for compact supported W this is a continuous homotopy relative to the boundary (same degree on compactification, if radial background extended smoothly to poles). The finite annulus integral itself is not exactly integer when endpoints are only approximately poles. In Cartesian vectors for i=x,phi, D_i n_e=(I-n_e n_e^T)(D_i n0+e D_i W)/sqrt(1+e²|W|²). Frame derivatives yield W_x=(-v G,g_x C,j_x S), W_phi=(-3sin(f) J,-2g S-3cos(f) J,2j C+3cos(f) G), G=g C,J=j S, C=cos2phi,S=sin2phi. All expressions avoid division by sin f during nonlinear evaluation. Energy even in e by simultaneous spatial and target rotation through pi/2 and 3pi/2 respectively. At exact stationary background the constrained second derivative agrees with PG96 angular Hessian: E''(0)/(pi E0)=u^T K u (continuum version integral Q). Thus any compact negative direction produces degree-preserving downhill deformations in the full nonlinear energy, not just a coordinate artifact. Does not determine nonlinear endpoint.

If one artificially constrains motion to this curve, the exact induced kinetic coefficient is B(e)=int d²r [exp(-2a_e)|partial_e n_e|²+H²+lambda sum_i(n_e dot(partial_e n_e cross partial_i n_e))²] (Cartesian i=1,2). B>0 for nontrivial tangent; total reduced energy B(e) e_dot²/2+E(e)/E0 conserved. A release from rest at sufficiently small nonzero e with energy below E(0) cannot cross e=0 or any point of higher potential on that one-dimensional curve. No implication that the full field remains on the curve. No claim of a free stable nonradial branch, splitting, or saturation.

Physical discriminator: at fixed independently calibrated lambda, impose a controlled quadrupolar deformation and measure quasistatic energy/work and signed angular topological-density moment. A downhill branch with unchanged total charge distinguishes symmetry breaking from charge annihilation. Compare unpinned and positive scalar-pinning power/random controls at the same profile. Finite-amplitude turning on this path alone cannot predict autonomous relaxation or scattering; measure free release separately. Dimensionless energy in pi E0 units, time scale ell/c, e dimensionless.

## Executed receipt
Local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1. Two BVP and FE eigenproblems, 13 amplitudes on each mesh with 3 constitutive choices (78 energy evaluations; pinning shares same nonlinear field evaluation). Perturbation from lowest sampled m2 eigenvector, compact smooth cutoff from r30 to40, scaled by max nodal absolute g,j; chosen, not independently generated. Inner x=-10; R=64,96; dx=.018,.009; angular quadrature 64,96. Two-point radial Gauss on linear trial. Positive scalar pinning eta=.12 p=(1+r²/4)^(-2), random multiplier exp(A sin x+B cos2x), seed 981205 A,B uniform[-.25,.25]. Same background/profile for all three energy scans at each grid. Corrected final experiment passed every assertion. Initial rewrite of FE assembly mistakenly used B[i] instead of B[:,i], causing Hessian mismatch (105 vs -6.55 coarse) and mesh failure (84.99); explicitly corrected, not evidence against prior Hessian. Diagnostic reruns then restored assertions. Final second derivative small-amplitude error ~0.0126% on both grids (e=.002). Coarse/fine Rayleigh -0.0012174163/-0.0012168383, Hessian -0.0269156870/-0.0270201808. Maximum absolute energy-curve discrepancy 6.06650e-5 over all amplitudes/controls; at e=.12 native discrepancy 7.04e-7, about .66%. Max charge quadrature discrepancy from -3: 1.17468e-7/1.01491e-8. No interval or continuum certification. Fine signed quadrupole moment int F cos2phi /(4pi) is .0641277863 at e=.12 and .10599788 at e=.2; sign depends on orientation.

Fine energy differences E(e)-E(0) in pi E0 units, columns e, unpinned, power, random:
0.002 -5.40335670e-8 -5.20000327e-8 -5.16608232e-8
0.02 -5.33611594e-6 -5.13276229e-6 -5.09884144e-6
0.08 -6.91566469e-5 -6.59029885e-5 -6.53602548e-5
0.12 -1.07456455e-4 -1.00135723e-4 -9.89145725e-5
0.20 +1.18740489e-4 +1.39075854e-4 +1.42467939e-4
0.50 +1.88550618e-2 +1.89821578e-2 +1.90033584e-2
1.00 +2.23316387e-1 +2.23824771e-1 +2.23909573e-1

This is an energy-path scan, not a numerical integration of nonlinear dynamics; no measured turning time, no evidence of actual texture splitting. In particular finite-amplitude positive energy along this path does not prohibit lower-energy paths involving other angular sectors. Constitutive parameters, amplitude path, cutoff, pinning and observation grid investigator-selected; no prime or zeta amplitudes were input or output. No lab or independent audit. No notification warranted.

## Executed replay
Save the following Python script and run with OPENBLAS_NUM_THREADS=1. Uses the corrected assembly rather than the transposed intermediate attempt.

~~~python
import numpy as np
from scipy.integrate import solve_bvp
from scipy.special import expit
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh

def background(N,L,R):
 x=np.linspace(-11,np.log(2*R),1300)
 def fun(x,y):
  f,v,a,b=y;r2=np.exp(2*x);e=np.exp(np.clip(-2*a,-100,100));s=np.sin(f);c=np.cos(f);k=L*N*N/r2;A=e+k*s*s
  return np.array([v,(e*N*N*s*c+2*e*b*v+2*k*s*s*v-k*s*c*v*v)/A,b,r2*a-e*(v*v+N*N*s*s)])
 def bc(l,r):return [l[1]-N*(l[0]-np.pi),l[3],r[1]+N*r[0],r[2]]
 z=x-np.log(L**.25*(N/2)**.5);f=2*np.arctan(np.exp(-N*z));a=.7*expit(-2*z);b=-1.4*expit(2*z)*expit(-2*z)
 sol=solve_bvp(fun,bc,x,np.array([f,-N*np.sin(f),a,b]),tol=1e-8,max_nodes=30000);assert sol.success;return sol

def matrices(sol,L,R,dx):
 N=3;m=2;x=np.linspace(-10,np.log(R),int(np.ceil((10+np.log(R))/dx))+1);n=len(x);d=np.diff(x);K=np.zeros((n-1,6,6));M=K.copy()
 for t in [.5-.5/np.sqrt(3),.5+.5/np.sqrt(3)]:
  xx=x[:-1]+t*d;f,v,a,b=sol.sol(xx);s=np.sin(f);c=np.cos(f);e=np.exp(-2*a);r2=np.exp(2*xx)
  def form(Y):
   g,gx,j,jx,h,hx=Y;D=jx-v*c/s*j;z=N*s*gx+m*v*j
   q=e*(gx*gx+m*m*g*g+D*D+m*m*j*j+4*N*c*m*g*j+N*N*np.cos(2*f)*g*g-4*h*(v*gx+N*N*s*c*g+N*s*m*j)+2*h*h*(v*v+N*N*s*s))+hx*hx+(m*m+r2)*h*h+L/r2*(z*z+2*N*v*m*s*(gx*j+g*D)+4*c*g*N*v*z+np.cos(2*f)*g*g*N*N*v*v)
   return q,(r2*e+L*N*N*s*s)*g*g+(r2*e+L*v*v)*j*j+r2*h*h
  B=np.zeros((6,6,n-1))
  for k in range(3):B[2*k,k]=1-t;B[2*k,k+3]=t;B[2*k+1,k]=-1/d;B[2*k+1,k+3]=1/d
  vals=[form(B[:,i]) for i in range(6)]
  for i in range(6):
   K[:,i,i]+=d*vals[i][0]/2;M[:,i,i]+=d*vals[i][1]/2
   for j in range(i):
    q,mass=form(B[:,i]+B[:,j]);K[:,i,j]+=d*(q-vals[i][0]-vals[j][0])/4;M[:,i,j]+=d*(mass-vals[i][1]-vals[j][1])/4;K[:,j,i]=K[:,i,j];M[:,j,i]=M[:,i,j]
 ids=3*np.arange(n-1)[:,None]+np.arange(6)[None,:]
 def mat(A):return coo_matrix((A.ravel(),(np.repeat(ids,6,axis=1).ravel(),np.tile(ids,(1,6)).ravel())),shape=(3*n,3*n)).tocsc()[3:-3,3:-3]
 return x,mat(K),mat(M)

def run(R,dx,ang):
 sol=background(3,.7,R);x,K,M=matrices(sol,.7,R,dx);ev,V=eigsh(K,k=4,M=M,sigma=-.003,which='LM',tol=1e-10,v0=np.ones(K.shape[0]));w=V[:,0];r=np.exp(x[1:-1]);cut=np.clip((40-r)/10,0,1);cut=cut*cut*(3-2*cut);p=w.reshape(-1,3)*cut[:,None];p/=np.max(abs(p[:,:2]));u=p.ravel();ray=u@(K@u)/(u@(M@u));assert ray<-.001
 p=np.vstack([np.zeros((1,3)),p,np.zeros((1,3))]);d=np.diff(x);theta=np.arange(ang)*2*np.pi/ang;C=np.cos(2*theta)[None,:];S=np.sin(2*theta)[None,:]
 eps=np.array([0,.002,.004,.01,.02,.04,.08,.12,.2,.3,.5,.8,1.]); out=np.zeros((3,len(eps),3));rng=np.random.default_rng(981205);A,B=rng.uniform(-.25,.25,2)
 for t in [.5-.5/np.sqrt(3),.5+.5/np.sqrt(3)]:
  xx=x[:-1]+t*d;r2=np.exp(2*xx)[:,None];f,v,a,b=[z[:,None] for z in sol.sol(xx)];s=np.sin(f);c=np.cos(f);g,j,h=[z[:,None] for z in ((1-t)*p[:-1]+t*p[1:]).T];gx,jx,hx=[z[:,None] for z in (np.diff(p,axis=0)/d[:,None]).T]
  shape=(len(d),ang);z=np.zeros(shape);one=np.ones(shape);G=g*C;J=j*S
  W=np.stack([z,G,J],-1);Wx=np.stack([-v*G,gx*C,jx*S],-1);Wy=np.stack([-3*s*J,-2*g*S-3*c*J,2*j*C+3*c*G],-1)
  n=np.stack([one,z,z],-1);nx=np.stack([z,v*one,z],-1);ny=np.stack([z,z,3*s*one],-1)
  for i,e in enumerate(eps):
   V0=n+e*W;norm=np.linalg.norm(V0,axis=-1,keepdims=True);U=V0/norm
   def der(D):return (D-U*np.sum(U*D,axis=-1,keepdims=True))/norm
   X=der(nx+e*Wx);Y=der(ny+e*Wy);F=np.sum(U*np.cross(X,Y),axis=-1)
   aa=a+e*h*C;ax=b+e*hx*C;ay=-2*e*h*S
   E=np.exp(-2*aa)*(np.sum(X*X,axis=-1)+np.sum(Y*Y,axis=-1))+ax*ax+ay*ay+r2*aa*aa+.7/r2*F*F
   pin=.12*r2/(1+r2/4)**2*(e*h*C)**2
   for k,extra in enumerate([0,pin,pin*np.exp(A*np.sin(xx[:,None])+B*np.cos(2*xx[:,None]))]):
    out[k,i,0]+=np.dot(d,(E+extra).mean(axis=1))/2
    out[k,i,1]+=np.dot(d,F.mean(axis=1))/4
    out[k,i,2]+=np.dot(d,(F*C).mean(axis=1))/4
 assert abs(2*(out[0,1,0]-out[0,0,0])/eps[1]**2/(u@(K@u))-1)<.02
 assert np.max(abs(out[:,:,1]+3))<2e-5
 print('grid',R,dx,ang,'eig',ev[0],'ray',ray,'Hess',u@(K@u),'Qerr',np.max(abs(out[:,:,1]+3)),flush=True)
 print('eps dE/pi for native/power/random and native quadrupole',np.column_stack([eps,(out[:,:,0]-out[:,0:1,0]).T,out[0,:,2]]),flush=True)
 delta=out[:,:,0]-out[:,0:1,0];assert np.all(delta[:,7]<-9e-5) and np.all(delta[:,8]>1e-4);return delta
if __name__=='__main__':
 a=run(64,.018,64);b=run(96,.009,96);print('energy curve absolute mesh diff',np.max(abs(a-b)));assert np.max(abs(a-b))<1e-4
~~~

## Manager handoff / RESUME HERE
Accept only compact finite-amplitude energy descent within fixed-degree sector and measured reversal along a chosen path. Independent audit of Cartesian frame derivatives and charge homotopy requested. Next: implement unconstrained Cartesian tangent variational time stepping with positive full energy, or test whether releasing the path constraint opens a lower-energy continuation through m0/m4 and additional modes; compare static path reversal with actual nonlinear evolution. No repeat of radial spectral concentration. No fundamental physical law or arithmetic emergence identified; no notification.
