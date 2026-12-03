# PS29 — 2026-12-03: active local spring tomography of a one-port hyperbolic wave model

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite-matrix inverse identity; P1 OPEN. Manager audit requested. Read root AGENTS.md blob 8db0201d, CONTINUITY_PROTOCOL 61459cfd, BOARD 096a9973 (latest P-M33), PS27 19065962, PS28 555979b3. PS28 commit e15a4c22f229059a1307801474e42bb244899711 is the immediate predecessor. Board still lists earlier rotor experiment; PS23–24 already addressed that direction. I chose a spatially resolved active measurement under latest user instructions, rather than repeat torque or manager's wall experiment. Prior full transcripts and unrelated Cathedral state/log files not recovered in full. No change to prior files, gates, workflows, schedules, or manager board. No literature priority claim; related but different Green-function imaging literature includes Agaltsov, Hohage, Novikov (2018), doi:10.1137/18M1182218.

## Exact result and physical test

Same passive scalar wave finite triangle/cusp model as PS28: E=omega^2=k^2+1/4, c=a/Y, dimensionless time c_wave*t_phys/ell. Let the core mass M be positive definite, stiffness K nonnegative, port fixed to displacement 1 in the real Schur solution. The physical spring stiffness unit is the model stiffness unit; each calibrated knob adds a real nonnegative dimensionless stiffness x_i at independently accessible interior coordinate i (e.g. a discrete spring to a rigid support). These are separate static experiments, not energy-conserving switching of actuators. At regular E let A=(K-E M)_ii invertible, b=(K-E M)_ib, d=(K-E M)_bb-c/2. Set G=A^(-1), v=-G b. The constant-angular-mode lead reflection with exp(+i omega t) is R=(ikc-D)/(D+ikc), D=d-b^T G b. With independent local springs x, A(x)=A+diag(x); b,d unaffected. Positive stiffness preserves the energy form, and the external spectral threshold remains 1/4.

From differentiating the inverse, at x=0,

    D_i=v_i^2,
    D_ij=-2 v_i G_ij v_j.

Both diagonal and mixed derivatives are of the real dynamic stiffness recovered by D=ikc(1-R)/(1+R), with a calibrated common reference plane. The physical measurement requires phase, not merely intensity. D is not a raw reflection phase: the nonlinear Cayley transformation itself can generate mixed derivatives even if D is additive. Exclude R=-1 and interior poles, and assume all v_i nonzero. Let S=diag(sign v_i). Then

    W_ij=-D_ij/(2 sqrt(D_i D_j))=(S G S)_ij,
    W^(-1)=S A S.

Thus at a single regular frequency, independently labeled rank-one local perturbations and one-port measurements determine the entire finite interior dynamic stiffness matrix up to coordinate sign gauge, with no prime data. Absolute values of couplings and the zero/nonzero adjacency pattern are gauge invariant. The same data at another E may not have the same S: one must align signs before subtracting matrices to separate K and M. No claim that two arbitrary frequencies automatically give such alignment, or that K-E M sparsity alone identifies a unique continuum metric. If a coordinate is dark (v_i=0) the division fails; change frequency or illumination, no universal recovery guarantee.

Independent oscillator-bank control: the exact PS28 unperturbed matched bank, with stiffness knobs applied separately to individual internal oscillator coordinates and with fixed port mass and spring couplings, gives D=d-E*m-sum g_j^2/(lambda_j+x_j-E) (constant d convention immaterial). Distinct knobs have D_ij=0. Thus nonzero calibrated mixed D distinguishes a distributed interaction from this restricted independently tuned bank, even if unperturbed reflection matches. An oscillator bank with the original physical node actuators implemented as transformed rank-one modal couplings reproduces all the derivatives exactly; this experiment does not distinguish coordinate-equivalent realizations. No assertion that generic nonarithmetic geometries cannot give a large mixed response.

Noise limitation: for measured W+F, if ||A|| ||F||<1, inverse perturbation identity and Neumann series give ||(W+F)^(-1)-W^(-1)|| <= ||A||^2 ||F||/(1-||A|| ||F||). Normalization by small v_i further amplifies error. Full measurement uses quadratically many pairs; no efficient reconstruction claim. Springs must be calibrated at the same coordinate normalization. Pointwise continuum delta springs are not the model: 2D point interactions require a separate limit or finite-area probes, which need not be rank one. The exact result applies to a finite passive lattice.

Falsifiable prediction: build a spring or electrical network wave cavity with known individually shuntable nodes, one scalar external lead, and a matched passive oscillator bank. At fixed frequency measure complex R for each unperturbed, single and double shunt setting. Convert to D before taking differences. Use full Hessian data to recover couplings up to signs and compare with independently measured stiffness/mass and spatial adjacency; the independently shunted matched bank predicts vanishing off-diagonal D derivatives. Independently characterize reference plane, shunt strength, loss and measurement noise. Vary density profile and nonarithmetic geometry as controls. This is a diagnostic to avoid mistaking a fitted transfer function for a physical geometric law.

## Executed numerical model

Local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python /tmp/ps29.py, exit 0. 30 settings = q=3,5,7 unmodified, q=3 positive collar power profile, q=3 seeded smooth random profile; N=8 and 16, 144 and 544 interior degrees of freedom; k=.65,1.37,2.15. Same triangulation/constant top trace approximation as PS28, no full angular DtN. Power and random profiles modify positive mass density, not arithmeticity alone. Random seed 20261203. Three positive spring increments h=1e-3,5e-4,2.5e-4. Six preselected pairs (including diagonal and distant) for each setting, four-setting forward mixed difference using actual complex reflection from sparse direct solves, 1650 solves in total (30*(1+3*6*3)); each checked unit modulus within 1e-10. No zeta inputs. Analytic derivatives and complete Green matrices calculated separately using dense symmetric solves; inverse reconstruction from those exact-formula derivatives, NOT from a complete set of noisy or finite-difference measurements.

Max relative Frobenius reconstruction error 1.13120176e-12. Off-diagonal Hessian Frobenius fraction 0.916380574 to 0.998931422 across all controls (not mesh-invariant diagnostic). Max normalized error |FD-H|/(1+|H|) at finest step 0.0169915122, minimum across settings 0.000173371671; worst coarse-step 0.0653654839, half-step 0.0335392103, consistent with first-order one-sided error. This is not high-precision numerical derivative certification. q3 power N8 k=2.15 has min |v| .00072658: near-dark measurement ill-conditioning is real. q7 N16 k=.65 gives D=2.2721377 vs N8 2.2046713; continuum uncertainty remains. Representative q3 base N16 k=1.37: reconstruction 3.88e-14, off fraction .997507656, FD errors .0207034,.0104355,.00523897. q5 base N16 k=.65: .9977768 off fraction, finest FD .0169915. q7 base N16 k=2.15: .9825379 off fraction, finest FD .0059517. Power q3 N16 k=2.15: .9989314 off fraction, finest FD .00100217. Random q3 N16 k=2.15: .9987916 off fraction, finest FD .00162626. The independent-modal-knob control is analytic, not a second physical simulation. No laboratory test, CI run, full finite-difference inversion, noise experiment, or continuum convergence established.

Result is a usable model-discrimination observable, but not a substantial arithmetic-specific physical discovery or decisive falsification of the broad RH physical-law hypothesis. Generic controls exhibit the same mechanism. No routine user notification warranted.

## Executed reproduction

~~~python
import numpy as np
from scipy.sparse import coo_matrix,csc_matrix
from scipy.sparse.linalg import splu
from scipy.linalg import solve
rng=np.random.default_rng(20261203);abc=rng.uniform(-.5,.5,3)

def model(q,N,profile):
 w=2*np.cos(np.pi/q);a=w/2;Y=2*w;c=a/Y;nx=N;ny=2*N
 x=np.linspace(0,a,nx+1);y0=np.sqrt(1-x*x);y=y0[None,:]+np.linspace(0,1,ny+1)[:,None]*(Y-y0)[None,:]
 pts=np.c_[np.tile(x,ny+1),y.ravel()];ix=(np.arange(ny)[:,None]*(nx+1)+np.arange(nx)).ravel()
 tri=np.r_[np.c_[ix,ix+1,ix+nx+2],np.c_[ix,ix+nx+2,ix+nx+1]]
 P=pts[tri];jac=np.stack((P[:,1]-P[:,0],P[:,2]-P[:,0]),axis=-1);area=np.linalg.det(jac)/2
 grad=np.einsum('ij,tjk->tik',np.array([[-1,-1],[1,0],[0,1]]),np.linalg.inv(jac));K=area[:,None,None]*np.einsum('tik,tjk->tij',grad,grad)
 b=np.array([[2/3,1/6,1/6],[1/6,2/3,1/6],[1/6,1/6,2/3]])
 xx=P[:,:,0]@b.T;yy=P[:,:,1]@b.T;z=xx/a;env=np.maximum(0,1-((yy/w-.82)/.28)**2)**2
 density={'base':np.ones_like(yy),'power':1+env*(yy/w)**1.5,'random':np.exp(env*(abc[0]*np.cos(2*np.pi*z)+abc[1]*np.sin(2*np.pi*z)+abc[2]*np.cos(4*np.pi*z)))}[profile]
 M=area[:,None,None]/3*np.einsum('ai,ta,aj->tij',b,density/yy**2,b)
 ni=len(pts)-nx-1;ids=np.minimum(np.arange(len(pts)),ni);rows=ids[np.repeat(tri,3,axis=1).ravel()];cols=ids[np.tile(tri,(1,3)).ravel()]
 def mat(v):return coo_matrix((v.ravel(),(rows,cols)),shape=(ni+1,ni+1)).tocsc()
 return mat(K),mat(M),c

def run(q,N,profile,k):
 K,M,c=model(q,N,profile);E=.25+k*k;n=K.shape[0]-1
 L=K-E*M;A=L[:-1,:-1].toarray();b=L[:-1,-1].toarray().ravel();d0=L[-1,-1]-c/2
 G=solve(A,np.eye(n),assume_a='sym');v=-G@b;D=d0+b@v
 p=v*v;H=-2*v[:,None]*G*v[None,:];sg=np.sign(v);W=-H/(2*np.sqrt(p[:,None]*p[None,:]));rec=solve(W,np.eye(n),assume_a='sym');target=sg[:,None]*A*sg[None,:]
 err=np.linalg.norm(rec-target)/np.linalg.norm(target);assert err<1e-8
 source=np.zeros(n+1,complex);source[-1]=2j*k*c;port=np.zeros(n+1,complex);port[-1]=1j*k*c-c/2
 def meas(i,j,h):
  z=port.copy()
  if i is not None:z[i]+=h
  if j is not None:z[j]+=h
  C=L+csc_matrix((z,(np.arange(n+1),np.arange(n+1))),shape=L.shape)
  u=splu(C).solve(source);R=u[-1]-1
  assert abs(abs(R)-1)<1e-10
  return (1j*k*c*(1-R)/(1+R)).real
 m0=meas(None,None,0);assert abs(m0-D)/(1+abs(D))<1e-9
 pairs=[(0,1),(0,N),(0,n-1),(n//3,n//3+1),(n//3,2*n//3),(n//2,n//2)]
 es=[];rat=[]
 for h in [1e-3,5e-4,2.5e-4]:
  e=[]
  for i,j in pairs:
   fd=(meas(i,j,h)-meas(i,None,h)-meas(j,None,h)+m0)/h**2
   e.append(abs(fd-H[i,j])/(1+abs(H[i,j])))
  es.append(max(e))
 assert es[-1]<.02
 off=H-np.diag(np.diag(H));mix=np.linalg.norm(off)/np.linalg.norm(H)
 print(q,N,profile,k,'n',n,'rec',err,'off',mix,'FD',es,'minv',min(abs(v)),'D',D,flush=True)
 return err,mix,es[-1]
if __name__=='__main__':
 out=[]
 for q,profile in [(3,'base'),(5,'base'),(7,'base'),(3,'power'),(3,'random')]:
  for N in [8,16]:
   for k in [.65,1.37,2.15]:out.append(run(q,N,profile,k))
 print('SUMMARY',np.max(out,axis=0),np.min(out,axis=0))
~~~

RESUME HERE: do not repeat finite one-port identifiability calculations. Manager audit the inverse-Hessian identity, reference-plane dependence, and restricted bank control. Next consider an independently calibrated joint propagation observable under a dynamically changing boundary topology, only if distinct from manager moving-boundary and prior rotor tasks; otherwise choose a concrete arithmetic-sensitive geometry test. P1 OPEN; no user notification.
