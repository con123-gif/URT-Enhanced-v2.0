# P-G125 — Two polarization cones and directional packet walk-off

2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the static-background principal symbol and frozen-coefficient numerical experiment. P1/G1 OPEN. Manager handoff only.

Preflight: AGENTS a45bff80, RESEARCH_STATE/RESEARCH_LOG/RESEARCH_PROTOCOL/CONTINUITY_PROTOCOL leading ranges, manager BOARD M125 tail, PRIME_GEOMETRY c633efb8 (PG46 action), exact PG124 14cd5286f240ae44ffbdcaa40a3bf775425dd17a. Corrected PG97 source anchor: 528b4f0a1a4c7e5711825f8d203960e7be556122 (PG124's 68481d... gave 422); PG96 ed49dff1c05c7d749f2babd83ccd5b8fcf6c4487. PG96 already derived angular kinetic/static form; PG97 found negative m2 and autonomous growth, not directional characteristics. Latest existing Cathedral CI 47711468776 at 2495d92, 23:08:12 UTC; not this computation. Full historical transcripts and intermediate auxiliary files not exhaustively recovered. No novelty priority claim, no old queue/gate/registry/workflow or schedule edits.

## Exact discriminator

For PG46 static sigma field n and screened scalar a, take local orthonormal physical spatial axes (radial, tangential) and tangent frame on S². Dimensionless position = physical position/ell and tau=ct_phys/ell. At a fixed regular point of winding texture the derivative matrix is diag(A,B), A=f_r, B=N sin(f)/r (signed). J=exp(-2a)>0, lambda>=0. Tangent perturbation q=(u,v). The scalar perturbation has a separate luminal principal symbol; gradient mixing via varying J is at most first derivative in the linear equations. The frozen tangent kinetic matrix is M=diag(J+lambda B²,J+lambda A²). For a plane covector k=(kx,ky), the principal spatial matrix is K=J |k|² I+lambda w w^T, w=(B kx,A ky). Derive this directly by expanding determinant of diag(A,B)+epsilon q k^T: the determinant is affine in epsilon (rank-one perturbation), so its squared second derivative contributes exactly lambda(w dot q)². For general gradients the extra quadratic determinant is a null Lagrangian at constant coefficient and contributes zero to the principal symbol. Terms from frame curvature and spatially varying coefficients are lower order. This recovers PG96's kinetic weight after polar Jacobian conversion; no new constitutive parameter.

Crucial factorization: |k|² M-K=lambda z z^T where z=(B ky,-A kx). Thus mass-whitened principal matrix is a scalar matrix minus a positive rank-one matrix. Its two squared frequencies are exactly

  omega_fast²=|k|²,
  omega_slow²=Dx kx²+Dy ky²,
  Dx=J/(J+lambda A²), Dy=J/(J+lambda B²).

For lambda>0 and nonzero z, slow polarization is proportional to M^(-1) z and fast is M-orthogonal to it. At degeneracy any orthonormal polarization basis can be used; no birefringence assertion there. Both cones are hyperbolic and lie inside/equal the ordinary physical light cone for this static principal symbol; group velocity of slow branch is (Dx kx,Dy ky)/omega_slow, generally not parallel to k, with magnitude <=1 since 0<Dx,Dy<=1. The fast cone and scalar cone are luminal. This is not a global stability result (PG96's lower-order negative modes coexist with principal hyperbolicity), not a nonlinear time-dependent characteristic theorem, and not a proof of exact transport over a varying medium. PG124's two radial ansatz modes f and a remain luminal; the omitted azimuthal tangent polarization can be subluminal even for radial wavevector. Hence the PG124 radial result cannot be generalized to every field polarization.

Directional experimental prediction: calibrate local tangent gradients, J, lambda, ell and c independently in a reciprocal field analog. Launch polarization-resolved high-frequency packets at wavevector angle 45 degrees; track displacement centroid along both local axes and compare wavefront direction. Predict tan(group angle)/tan(wavevector angle)=Dy/Dx, independently of frequency in the leading frozen approximation. For the native r=3 sample below this is 0.8569 (not unity). Uniform vacuum or lambda=0 gives no walk-off; equal |A|=|B| gives slower but directionally isotropic second cone. The same winding and different scalar mass profiles produce different directional speeds; winding alone cannot fix the metric. A real local measurement requires wavelength and packet extent small compared with material variation lengths, observation time before exit from patch, and independently calibrated lower-order effects; the periodic homogeneous analog below is not a simulation of travel through the actual texture. Physical velocities are c times these dimensionless values. No prime data, logarithmic temporal hierarchy or zeta input. This is ordinary local birefringence in the chosen sigma model, no fundamental RH discovery or broad falsification.

## Executed certificate

Local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, /tmp/pg125.py. Two complete runs, each with three independently solved finite-annulus BVPs (PG124 core, N=3, lambda=.7, R=64 with background outer boundary 128, mass profiles native, power and seeded random seed 122). Both evaluated nine local coefficient sets and two vacuum controls; each set 37 angular generalized eigenproblems and 111 independent centered gradient-energy second differences. Across both runs: six BVPs, 814 generalized 2x2 eigenproblems, 2442 energy second differences; 72 unforced frozen-coefficient packet/grid evolutions (36 per run at r=1.5 then r=3, three profiles, three directions, two branches, two resolutions). Fourier matrices diagonalized numerically rather than inserted from the predicted eigenvalues; positive-frequency Gaussian packet prepared in one branch, unforced exact modal evolution. Complex packet represents two real solutions in quadrature; observable is sum of their mass-weighted displacement intensities, not physical energy density. Circular centroid difference over tau=6 on square side 64; k0=5, spectral spread .4, grids 192² and 256². Packet centroid prediction is weighted average group velocity, not just central k velocity. Energy diagnostic is spectral conserved quadratic energy. All assertions passed. Maximum squared-frequency discrepancy 4.441e-16, relative gradient-energy second-difference discrepancy 2.771e-10, packet velocity discrepancy 1.918e-5, relative spectral energy drift 4.441e-16, grid centroid velocity difference 4.459e-16 (band-limited convergence only). Exact Fourier propagation is not an independent PDE solver or a certified continuum error bound.

At r=3, analytic slow radial/tangential speeds:
native .75540989/.69927953; power .75200735/.68954710; random .94881403/.95156717. Vacuum 1/1. Measured narrowband centroid velocities at angle pi/4, slow branch:
native (.55231950,.47375348), predicted weighted (.55233105,.47376331);
power (.55221017,.46479989), predicted (.55222173,.46480953);
random (.66778521,.67164139), predicted (.66779825,.67165458).
Fast branch approximately (.704819,.704819) for each, with central phase/group prediction (1/sqrt2,1/sqrt2), finite bandwidth accounts for difference. At r=1.5 slow axis speeds native .95272040/.95335821; power .93856056/.93780412; random .99734273/.99739683. At r=.8 native .99652428/.99659344. Material profile affects both magnitude and sign of anisotropy. All parameters, backgrounds, observation windows, frequencies, polarization preparations and controls are investigator-selected, not fitted. No laboratory, independent replay, full nonuniform scattering, or CI validation. Do not interpret prepared packet frequencies as emergent spectrum.

Replay below consolidates two locally executed runs (changed packet radius from 1.5 to 3 between runs); consolidated script not separately executed.

~~~python
import numpy as np
from scipy.integrate import solve_bvp
from scipy.special import expit
from scipy.linalg import eigh
N=3; lam=.7; lo=-9.; R=64.
c,d=np.random.default_rng(122).uniform(-.3,.3,2)
def mass(x,k):
 z=np.logaddexp(0,2*x)
 return {'native':np.ones_like(x),'power':np.exp(.125*z),'random':np.exp(c*np.sin(z)+d*np.sin(2*z))}[k]
def core(k):
 hi=np.log(2*R)
 def fun(x,y):
  f,v,a,b=y;r2=np.exp(2*x);e=np.exp(-2*a);s=np.sin(f);co=np.cos(f);K=lam*N*N/r2;A=e+K*s*s
  return np.array([v,(e*N*N*s*co+2*e*b*v+2*K*s*s*v-K*s*co*v*v)/A,b,r2*mass(x,k)*a-e*(v*v+N*N*s*s)])
 def bc(l,r):
  A=np.exp(-2*r[2])+lam*N*N*np.exp(-2*hi)*np.sin(r[0])**2
  return [l[0]-np.pi,l[3],A*r[1]+N*r[0],r[2]]
 x=np.linspace(lo,hi,700);u=x-np.log(lam**.25*(N/2)**.5);f=2*np.arctan(np.exp(-N*u));a=.7*expit(-2*u);b=-1.4*expit(2*u)*expit(-2*u)
 z=solve_bvp(fun,bc,x,np.array([f,-N*np.sin(f),a,b]),tol=1e-9,max_nodes=25000);assert z.success,z.message;return z
def calc(A,B,J,L):
 M=np.diag([J+L*B*B,J+L*A*A]);m=np.diag(M);D=np.array([J/m[1],J/m[0]])
 maxev=maxfd=0.
 for th in np.linspace(0,2*np.pi,37):
  k=np.array([np.cos(th),np.sin(th)]);v=np.array([B*k[0],A*k[1]]);K=J*np.eye(2)+L*np.outer(v,v)
  w=eigh(K,M,eigvals_only=True);maxev=max(maxev,np.max(abs(w-[D@(k*k),1])))
  for q in [np.array([1.,0]),np.array([0.,1.]),np.array([.6,-.8])]:
   G=np.diag([A,B]);P=np.outer(q,k)
   def E(t):
    H=G+t*P;return .5*(J*np.sum(H*H)+L*np.linalg.det(H)**2)
   h=1e-3;fd=(E(h)+E(-h)-2*E(0))/h**2;pred=q@K@q
   maxfd=max(maxfd,abs(fd-pred)/max(1,abs(pred)))
 assert maxev<1e-12 and maxfd<1e-6
 return D,maxev,maxfd
def packet(A,B,J,L,theta,branch,n):
 length=64.; dt=6.; k0=5.; spread=.40
 m=np.array([J+L*B*B,J+L*A*A]);D=np.array([J/m[1],J/m[0]])
 k=2*np.pi*np.fft.fftfreq(n,d=length/n);X,Y=np.meshgrid(k,k,indexing='ij');ks=X*X+Y*Y
 V=np.stack([B*X,A*Y],axis=-1);K=J*ks[...,None,None]*np.eye(2)+L*V[...,None]*V[...,None,:];S=K/np.sqrt(m[:,None]*m[None,:]);w,U=np.linalg.eigh(S);w=np.maximum(w,0);omega=np.sqrt(w[...,branch]);pol=U[..., :,branch]
 kc=k0*np.array([np.cos(theta),np.sin(theta)])
 vr=np.array([B*kc[0],A*kc[1]]);_,ur=np.linalg.eigh((J*k0*k0*np.eye(2)+L*np.outer(vr,vr))/np.sqrt(m[:,None]*m[None,:]));ref=ur[:,branch]
 pol=pol*np.where(pol@ref<0,-1.,1.)[...,None]
 F=np.exp(-((X-kc[0])**2+(Y-kc[1])**2)/(4*spread**2));F[0,0]=0
 q=F[...,None]*pol
 coord=np.arange(n)*length/n;phase=np.exp(2j*np.pi*coord/length)
 def obs(t):
  z=q*np.exp(-1j*omega*t)[...,None];u=np.fft.ifft2(z,axes=(0,1));density=np.sum(abs(u)**2,axis=-1);C=np.array([np.sum(density*phase[:,None]),np.sum(density*phase[None,:])]);E=np.sum((abs(z)**2)*omega[...,None]**2);return C,E
 C0,E0=obs(0);C1,E1=obs(dt);vel=np.angle(C1/C0)*length/(2*np.pi*dt)
 coeff=D if branch==0 else np.ones(2);den=np.sqrt(coeff[0]*X*X+coeff[1]*Y*Y);den[0,0]=1
 weight=F*F;avg=np.array([np.sum(weight*coeff[0]*X/den),np.sum(weight*coeff[1]*Y/den)])/np.sum(weight)
 pred=coeff*kc/np.sqrt(coeff@(kc*kc));err=np.linalg.norm(vel-avg);assert err<.002 and abs(E1/E0-1)<1e-12
 return vel,pred,avg,err,abs(E1/E0-1)
if __name__=='__main__':
 for radius in [1.5,3.]:
  emax=fmax=pmax=enmax=refmax=0.;count=0
  for name in ['native','power','random']:
   sol=core(name)
   for r in [.8,1.5,3.]:
    f,v,a,b=sol.sol(np.log(r));A=v/r;B=N*np.sin(f)/r;J=np.exp(-2*a);D,e,fd=calc(A,B,J,lam);emax=max(emax,e);fmax=max(fmax,fd)
    print('LOCAL',name,r,'A B J',A,B,J,'slow radial/angular',np.sqrt(D),flush=True)
    if r!=radius:continue
    for th in [0.,np.pi/4,np.pi/2]:
     for branch in [0,1]:
      p=packet(A,B,J,lam,th,branch,192);p2=packet(A,B,J,lam,th,branch,256);count+=2
      refmax=max(refmax,np.linalg.norm(p[0]-p2[0]));pmax=max(pmax,p[3],p2[3]);enmax=max(enmax,p[4],p2[4]);print('PACK',name,th,branch,'meas',p2[0],'central',p2[1],'avg',p2[2],flush=True)
  for L in [0.,.7]:
   D,e,fd=calc(0.,0.,1.,L);assert np.all(D==1);emax=max(emax,e);fmax=max(fmax,fd)
  print('summary',count,emax,fmax,pmax,enmax,refmax);assert refmax<.002
~~~

RESUME HERE: audit rank-one principal factorization and physical polarization distinction. No constant log-radius speed or protected winding-only cone in this native model. Next manager-lane obligation: apply actual nonradial angular Hessian to homogeneous mixed-mode open traction, with outgoing boundary conditions and independent flux; do not repeat frozen packet checks, static stiffness, or claim any local mode is a trapped resonance. No notification.
