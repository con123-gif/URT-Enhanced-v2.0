# PS104 — 2026-12-06 — subthreshold cusp pole and delayed angular anisotropy

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the analytic order bound and executed numerical observations, independent audit requested. P1 remains open. Not a fundamental discovery notification.

Preflight: AGENTS.md, BOARD.md (initial ledger), RESEARCH_STATE 91e1c96f, RESEARCH_LOG 4fccb595 (head), protocol ca67d897, continuity 61459cfd, unrelated CI summary 9fd27ac2 (PASS, not this experiment). PS102 commit 04a282e74525f06aea32e4b190914905dc985734, PS103 d1efc6fc839f9a03098ba6544581edbc9fcb26da read in full. Earlier conversation in current run establishes their scope; exhaustive 23 Nov–1 Dec history/archives and latest full board not recovered. Resume the actual hyperbolic FEM instead of compact substitutes. No old gates, schedules, workflows, board or peer files changed. One new specialist file. Source for equianharmonic punctured modular commutator torus: https://doi.org/10.1093/imrn/rnab376 (rechecked article text). No primes, zeta amplitudes, zeros or fitted physical constants in any solver.

## Actual subthreshold wave eigenvalue
For the same six-sheet quotient and exact phases as PS102, retain the entire cusp through its real DtN at lambda in [0,1/4). Write r=sqrt(1/4-lambda), s=1/2+r. Cusp Fourier derivative d0=(1/2-r)/Y, dm=1/(2Y)+nu K'_r(nu Y)/K_r(nu Y), nu=2pi|m|/6. The decaying constant mode y^(1-s) is square integrable. Solve the bordered Hermitian system [A c;c* 0][u;l]=[0;1], A=K-lambda M-B*diag(d)B, c is the boundary nodal mean functional. A zero of l has a homogeneous wave solution with boundary mean one, so cannot be a cusp form in the discretization. This is a real bound mode and under PS103's residue argument a residual scattering pole, not a complex decay pole. The physical frequency is c_wave sqrt(lambda)/ell. Root search intervals use PS103 stiffness only as a bracket, not as a constraint or added term to A. No zeta input. At zero holonomy the exact constant solution has lambda=0.

Executed in local container (NumPy/SciPy), 24 nonzero roots, 4 zero controls, 18 further angular-comparison roots = 46 roots total. Each root uses multiple sparse solves; do not confuse root count with linear-solve count. Three N and two heights, exact paired seams, Fourier truncation and chordal boundary discretization as PS102. All programmed assertions passed for the initial 28 roots; additional 18 have the same per-root residual and multiplier assertions. Max initial nonzero residual 1.13475e-13. At N36,Y1.4 axis h=.05: lambda=.000459332633134075 (relative leading deviation -.00023531446); h=.2: .00732235634365319 (relative -.00390360394). The other two equal-norm directions agree within about 3e-14 absolute here. At Y1.7 the corresponding axis values are .000459359469097077 and .00732278270700990. This validates the leading stiffness of PS103 in the actual cusp to discretization precision, not a certified continuum error. Numerical frequency and real residual pole shift can now be predicted in an engineered charged scalar waveguide. Continuous threshold remains 1/4, not a decay bound.

## Analytic extension: angular anisotropy first allowed at tenth order, not sixth
Use the compactification in a flat unit coordinate-area torus and a harmonic flat connection with periods theta. Its Dirichlet operator in periodic gauge is K(theta)=(D+theta)^*G(D+theta), with D=-i grad, constant positive G, and mass multiplication w for hyperbolic conformal area, integral W=2pi. Let q=theta^T G theta. K preserves the constant and mean-zero flat Fourier subspaces, constant eigenvalue q. Decompose normalized eigenfunction 1+v (v mean-zero; permissible near lambda=0), and let P be flat mean-zero projection. Then exactly

q=lambda W + lambda^2 <Pw, [K_perp(theta)-lambda (PwP)]^(-1) Pw>.

Here w and Pw may be interpreted as forms / H^-1 functionals, and the middle PwP means compression of multiplication by w, not the function Pw times P. Derivation: projected equation gives [K_perp-lambda M_perp]v=lambda Pw; take constant projection to eliminate v. The inverse is analytic in theta and lambda near zero on the mean-zero H1 form space: K_perp(0) coercive by flat Poincare; w is a bounded form on H1 since on the cusp its norm is integral |u|^2 dx dy/y^2, controlled by the one-dimensional Hardy inequality on each vertical half-line after cutoff plus a bounded compact-region contribution. Conformal invariance of the Dirichlet integral identifies the gradient bound with the flat one. Thus Neumann-series inversion is legitimate despite the singular density at the puncture. Analytic implicit function theorem applies because W>0. Positive spectrum and conservation follow from the original covariant wave energy, not from this Schur elimination.

The deck rotation acts as order-six isometry on flat periods preserving G and w. The scalar bracket F(theta,lambda) is invariant under that rotation. In orthonormal period coordinates, its Taylor homogeneous terms of theta degrees 0 through 5 are radial (only z^j conjugate(z)^k with j-k multiple of six). Thus F can have first angle dependence only at order |theta|^6. Since lambda=O(|theta|^2) and multiplies F by lambda^2, the first permitted anisotropy of lambda itself is order |theta|^10. More explicitly along two directions of equal q, subtract their implicit equations and use nonzero derivative W+O(q): difference is O(q^5). Terms through order eight are isotropic; no claim that tenth-order coefficient must be nonzero. Time reversal independently enforces evenness. This mechanism applies to any conformal membrane with the same rotation symmetry and positive finite mass, so it does not select the modular metric, much less RH. For a generic density without sixfold symmetry, evenness alone allows bracket anisotropy at degree two and eigenvalue anisotropy at degree six. Square symmetry permits degree four in bracket and degree eight in eigenvalue. Uniform density is exactly radial. This is a discriminating physical response to symmetry breaking, not a prime spectrum. Physical observable: compare squared frequency in fixed units (ell/c_wave)^2 at Wilson-loop period directions of equal q; tenfold suppression power is an upper-order statement about anisotropy, not an assertion that the frequency difference itself scales as tenth power (frequency difference is O(h^9) near zero). The angle preparation and h values are investigator-selected.

Measured equal-q direction difference (power direction minus axis), N36 Y1.4:
h | lambda axis | delta lambda | delta/h^10
---|---|---|---
.4 | .0289333090722148 | 3.45537245e-11 | 3.29530e-7
.6 | .0636743621475631 | 2.07283976e-9 | 3.42810e-7
.8 | .109265764249391 | 3.81926524e-8 | 3.55697e-7

N12 and N24 at h=.8: differences 3.72448072e-8, 3.80530660e-8. Numerical cancellation is delicate especially at .4; no rigorous relative error certificate for differences or asymptotic nonzero coefficient. Contrast 24 compact Fourier Galerkin eigenvalue calculations (no cusp or threshold): uniform density zero difference, anisotropic power-profile at h=.2,.4,.6,.8 gives delta/h^6 = 6.1375e-5,6.2328e-5,6.3966e-5,6.6362e-5; seeded random density 1.3416e-5,1.3577e-5,1.3858e-5,1.4277e-5. These finite samples are consistent with the order bounds and generic sixth-order response, not evidence of universality of coefficients. Compact controls use fixed G and mass, change density and thus are not equal-curvature surfaces. A power-profile control is a periodic mass power law in a bounded modulation, not a power-law prime distribution. The C6 order argument itself is independent of arithmetic and works also for smooth nonarithmetic C6 densities. No autonomous gauge selection, full metric twist, new prime statistics, lab validation, independent audit or new fundamental law.

## Replay (local, not CI)
Run from this research directory. Extract the previous PS102 executed Python block, retaining mesh and glue unmodified; its solve/exact functions are unused. The local run used the same mesh/glue with unused Y argument removed; below uses original signature. Additional angular run and compact controls follow. Use OPENBLAS_NUM_THREADS=1.

~~~python
from pathlib import Path
src=Path('SCATTERING_PS102_TORUS_FLAT_HOLONOMY.md').read_text().split('~~~python\n')[1].split('~~~')[0]
exec(src.split("if __name__")[0])
from scipy.sparse import bmat,csc_matrix
from scipy.special import kve
from scipy.optimize import brentq
from scipy.linalg import eigh

def pole(N,Y,data,pred):
 K,M,top,m,B=data; non=m!=0; nu=2*np.pi*abs(m[non])/6; z=nu*Y
 c=csc_matrix((np.ones(len(top))/len(top),(top,np.zeros(len(top),int))),shape=(K.shape[0],1)); rhs=np.zeros(K.shape[0]+1,complex);rhs[-1]=1
 def f(lam):
  r=np.sqrt(.25-lam); D=np.full(len(m),(.5-r)/Y); D[non]=.5/Y-.5*nu*(kve(r-1,z)+kve(r+1,z))/kve(r,z)
  T=B.conj().T@(D[:,None]*B); A=(K-lam*M-coo_matrix((T.ravel(),(np.repeat(top,len(top)),np.tile(top,len(top)))),shape=K.shape)).tocsc()
  Q=bmat([[A,c],[c.conj().T,None]],format='csc'); u=spsolve(Q,rhs); err=np.linalg.norm(Q@u-rhs); assert err<1e-8 and abs(u[-1].imag)<1e-8
  return u[-1].real,err
 lam=brentq(lambda x:f(x)[0],-0.0001,max(.001,2*pred),xtol=2e-12); val,err=f(lam); assert abs(val)<1e-8
 return lam,err
rng=np.random.default_rng(104)
dirs={'axis':np.array([1.,0.]),'power':np.array([1.,.5]),'random':rng.uniform(-1,1,2)}
dirs={k:v/np.sqrt(v[0]**2-v[0]*v[1]+v[1]**2) for k,v in dirs.items()}
rows={}
for N,Y in [(12,1.4),(24,1.4),(36,1.4),(36,1.7)]:
 KM=mesh(N,Y)
 z,err=pole(N,Y,glue(N,Y,KM,0,0),0); assert abs(z)<1e-9
 for name,d in dirs.items():
  for h in [.05,.2]:
   a,b=h*d; pred=h*h/(np.pi*np.sqrt(3)); lam,err=pole(N,Y,glue(N,Y,KM,a,b),pred); rows[N,Y,name,h]=(lam,pred,err); print(N,Y,name,h,lam,lam/pred-1,err)
for name in dirs:
 for h in [.05,.2]:
  a=rows[36,1.4,name,h][0]; b=rows[36,1.7,name,h][0]; assert abs(a-b)<.005*a
assert max(abs(a/b-1) for a,b,e in rows.values())<.03
print('solves',len(rows),'max residual',max(e for a,b,e in rows.values()),'max rel fine',max(abs(a/b-1) for (N,Y,n,h),(a,b,e) in rows.items() if N==36),'all assertions passed')
for N in (12,24,36):
 Y=1.4;KM=mesh(N,Y)
 for h in (.4,.6,.8):
  vals=[];pred=h*h/(np.pi*np.sqrt(3))
  for a,b in [(h,0),(2*h/np.sqrt(3),h/np.sqrt(3))]:
   lam,err=pole(N,Y,glue(N,Y,KM,a,b),pred); vals.append(lam)
  print(N,h,vals,vals[1]-vals[0],(vals[1]-vals[0])/h**10)
rng=np.random.default_rng(104); G=2/np.sqrt(3)*np.array([[1,-.5],[-.5,1.]])
N=64;x,y=np.meshgrid(np.arange(N)/N,np.arange(N)/N,indexing='ij'); weights={'uniform':np.ones_like(x),'power':(1+.6*np.cos(2*np.pi*x))**2,'random':np.exp(sum(rng.uniform(-.6,.6)*np.cos(2*np.pi*(i*x+j*y)+rng.uniform(0,2*np.pi)) for i,j in [(1,0),(0,1),(1,1),(2,1)]))}
L=6;modes=np.array([(i,j) for i in range(-L,L+1) for j in range(-L,L+1)]); diff=modes[:,None,:]-modes[None,:,:]
for name,w in weights.items():
 F=np.fft.fft2(w*(2*np.pi/w.mean()))/N**2;M=F[diff[:,:,0]%N,diff[:,:,1]%N]
 for h in [.2,.4,.6,.8]:
  vals=[]
  for th in [np.array([h,0]),np.array([2*h/np.sqrt(3),h/np.sqrt(3)])]:
   k=2*np.pi*modes+th;K=np.diag(np.einsum('ni,ij,nj->n',k,G,k)); vals.append(eigh(K,M,subset_by_index=[0,0],eigvals_only=True)[0])
  print(name,h,vals[1]-vals[0],(vals[1]-vals[0])/h**6)
~~~

Manager audit: verify singular conformal mass form and rotation action, Schur order bound and distinction between squared frequency and frequency. Verify convergence for minute angular differences before interpreting coefficients. RESUME HERE: do not pursue more small-angle fitting; derive actual gauge-coordinate dynamical wave energy exchange beyond adiabaticity near the soft-mode zero, compare finite-action crossing in symmetric and nonarithmetic controls, ask whether a conservative model can select arithmetic geometry at all. No notification unless substantial physical discovery or decisive falsification.
