# PS49 — 2026-12-04: native moving Dirichlet membrane doublet and traction

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped analytic continuum model; independent audit requested from manager. Numerical static Galerkin receipt executed locally, no dynamical simulation, CI or laboratory validation. P1/G1 OPEN.

Continuity: root AGENTS read; dedicated AGENTS returned 404. BOARD blob f81f1154b444f363da371117297fe83232039c13 through M55 (scattering retained moving geometry lane); SCATTERING blob 9a87e9996518b22effdd7c7beec0081ad5611d57; PS48 at d826537d7a1beb992e6baffa6ac5e912e0f37b25; docs/CONTINUITY_PROTOCOL.md blob 61459cfddab270c187cf628ed60b84749d290a0c. PS48 used a prescribed conical stiffness and proved a finite-dimensional angular momentum exclusion. Here derive the stiffness and exact work/torque independently from a moving continuum boundary. Older Cathedral state/log/CI and full historical/peer records not recovered this run; no assertion of exhaustive novelty. Board, previous gates, old queues, schedules, workflows untouched. This is a Euclidean transverse scalar membrane, not the modular hyperbolic surface or an arithmetic construction.

## Exact moving-boundary work and torque

Let Omega(q) be a smooth planar cavity with boundary normal outward n, normal speed v_n, and a real scalar displacement u obeying u_tt=c^2 Delta u in Omega(q(t)), u=0 on moving boundary. Take constant positive mass density (set to one; multiply wave energy and forces by density to restore units), smooth solutions, and |v_n|<c for subsonic boundary evolution. No wave forcing. Boundary compatibility is u_t=-v_n partial_n u, grad u=n partial_n u. By Reynolds transport and integration by parts,
E_w=1/2 int_Omega (u_t^2+c^2 |grad u|^2),
dE_w/dt= int_boundary [c^2 u_t partial_n u + v_n (u_t^2+c^2 |grad u|^2)/2] ds
= -1/2 int_boundary v_n (c^2-v_n^2) (partial_n u)^2 ds.
For a boundary parametrization x(q,alpha), define generalized shape force
F_i=1/2 int_boundary (c^2-v_n^2)(partial_n u)^2 (n dot partial_i x) ds.
Then dot E_w=-F dot qdot exactly, not just an adiabatic approximation. Coupling mechanical dynamics I qddot=-grad U+F (constant scalar I>0) gives exact total energy E_w+I|qdot|^2/2+U. This is a proposed conservative boundary mechanics, not an existence theorem for the coupled free boundary PDE. In particular the wall-speed correction cannot be neglected at arbitrary velocity.

Set X=(-x_2,x_1), J_w=-int_Omega u_t X dot grad u. Since X is divergence free and its gradient antisymmetric, integration by parts gives dot J_w=-1/2 int_boundary (c^2-v_n^2)(partial_n u)^2 X dot n ds. Details: -c^2 int Delta u Xu contributes -c^2 int_boundary partial_n u Xu + c^2/2 int_boundary |grad u|^2 X dot n; -int u_t X u_t contributes -1/2 int_boundary u_t^2 X dot n; Reynolds boundary term contributes -int_boundary v_n u_t Xu. Substitute boundary compatibility. Thus if rotation of physical angle theta is represented by q -> R(2m theta)q, then X dot n=2m(-q_2 partial_1 x+q_1 partial_2 x) dot n; with radial U the exact conserved total is J_w+2m I cross(q,qdot). For anisotropic U its derivative is -2m cross(q,grad U). No assertion that the wave can carry only the original doublet's angular action: higher modes can carry angular momentum too. Hence PS48's finite-mode barrier is NOT yet a continuum theorem.

## Independently derived conical stiffness and boundary force

At a radius R disk the Dirichlet doublet for angular m>=1 and radial index l has eigenvalue lambda=j_(m,l)^2/R^2. Orthonormal basis proportional to J_m(j_(m,l) r/R) times cos(m theta), sin(m theta), with radial normalization from int_0^1 r J_m(jr)^2 dr=J_(m+1)(j)^2/2. Normal derivative amplitude squared is 2 lambda/(pi R^2) for each angular factor. Assume the doublet is isolated from other eigenvalues. A small radial boundary perturbation r=R(1+epsilon g(theta)) has first eigenvalue derivative matrix
D_ab= -int_boundary partial_n phi_a partial_n phi_b R g(theta) ds
= -(2 lambda/pi) int_0^(2pi) g(theta) v(theta)v(theta)^T dtheta,
v=(cos m theta,sin m theta).
The first formula follows by differentiating the Dirichlet eigenproblem and boundary data phi'=-R g partial_n phi and projecting Green's identity against the two unperturbed eigenfunctions. Standard multiple-eigenvalue domain variation: Suzuki and Tsuchiya, J Math Soc Japan 76 (2024), https://doi.org/10.2969/jmsj/90989098. Smooth perturbations assumed; no novelty claim.

Write g=g0+qc cos(2m theta)+qs sin(2m theta)+g_perp, with g_perp orthogonal to these three Fourier modes. Then D=-lambda(2g0 Id+qc Z+qs Xmat), Z=diag(1,-1), Xmat offdiagonal ones. For angular shape coordinates q=(qc,qs), the physical squared-frequency stiffness at first order is c^2 lambda [Id-qc Z-qs Xmat]+O(|q|^2). The sign can be reversed by q->-q, so PS48's b=c^2 lambda, w^2=c^2 lambda after that convention change; no fitted independent b. The splitting is 2 lambda sqrt(qc^2+qs^2) in eigenvalue units at leading order; fractional frequency separation is |q| to first order. Shape perturbation at harmonic other than 2m has zero first-order splitting, not necessarily zero to all orders for a general perturbation. At q=0 and wall at rest, u=a phi_cos+b phi_sin gives force F=c^2 lambda/2 (a^2-b^2,2ab). This agrees with -1/2 derivative of the projected squared-frequency stiffness. For harmonic displacement with peak amplitudes (a,b) in phase, cycle average divides this by two. This force formula concerns the physical wave with compatible boundary data and is not the derivative of stiffness alone at fixed material coordinates when the mass form changes. At the disk J_w=m(a p_b-b p_a) for unit density modal momentum p, so dividing total J by 2m gives exactly the PS48 coefficient 1/2. The full PDE work and torque identities hold without a two-mode truncation. A continuum adiabatic reduction with control of higher-mode leakage remains to be established.

Prediction: independently measure radius, wave speed, mode number, Fourier components of fractional boundary deformation, resonance frequencies and wall traction. Equal small 2m deformation amplitude gives the same leading fractional splitting for prime m=2,3 and composite m=4, irrespective of radial index (when isolated). Orthogonal deformation produces no linear split; a randomized mixture with the same 2m Fourier coefficient preserves the leading response. For a rotating cavity measure total angular momentum, not only the doublet spin. This is a generic rotational selection rule rather than an emergent prime spectrum. In dimensional units c^2 lambda is angular frequency squared, q dimensionless, I has the units making I qdot^2 an energy. A real membrane may have different constitutive and moving-boundary laws; the proposed scalar PDE requires separate laboratory identification.

## Executed static continuum Galerkin experiment

Local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1. Map the disk to r'=r(1+epsilon r^k g(theta)), theta'=theta. Orthogonal polar frame Jacobian J=[[a,b],[0,d]], a=1+epsilon(k+1)r^k g, b=epsilon r^k g', d=1+epsilon r^k g. Mass M=int det J phi_i phi_j; stiffness K=int det J (J^-T grad phi_i) dot (J^-T grad phi_j). This computes the native static variational forms, not a prescribed 2x2 matrix. Compare the derivative of K-lambda M projected onto the disk doublet and the two eigenvalues of the entire Galerkin system against the analytic boundary prediction. In-phase cycle-averaged force from -1/4 a^T D a is a first-order modal force diagnostic, not an independent dynamical traction measurement. Radius and c set to 1. Basis truncations (maximum angular index, radial count)=(9,3),(11,4); quadrature 30x80 and 40x96. Four modes m=1,2,3,4, first radial index, four controls: base r^(2m), steeper r^(2m+2) map with identical boundary (coordinate-invariance control, not new material), randomized odd harmonic additions plus phase .37 to 2m, and off-target pure 2m+1. One seed. The odd extra harmonics are at least C^2 at the origin for these maps. Each at eps=.001,.00025, both signs assembled, 64 full generalized eigensolves and 128 nonzero-deformation matrix assemblies (plus two disk checks). All assertions passed.

Maximum normalized fine projected derivative error 2.3880834103566824e-6; max normalized fine splitting error 5.492951187713313e-5; max normalized cycle-averaged force discrepancy over both eps 5.607862903546646e-6; disk mass error 7.66053886991358e-15. At fine eps all base/power splitting slopes within 5.26e-7 of 1; random within 5.50e-5 of 1; off-target below 5.60e-11 in this finite calculation. For peak modal amplitudes (.8,-.6) the normalized cycle-averaged force along tested direction is .07 (base/power), .152050618 (random phase), zero off-target. Matrix derivative error decreases by roughly 16 with eps/4 in nonzero cases, as expected for centered differences. The random mixture breaks pure harmonic symmetry, so its finite splitting error can be first order in eps after division. Two basis truncations tested, not a rigorous continuum numerical enclosure. Analytic first derivative is independent of numerical approximation. No time evolution, no measured far-field radiation, no proof of isolated two-mode validity over long times, no arithmetic-specific discovery. The original experiment also computed an unused stiffness-only derivative at fixed material coordinates; it is NOT used as the physical force check, because mass variation matters.

Reproduction (local executed calculation; removed unused stiffness-only diagnostic):
~~~python
import numpy as np
from scipy.special import jn_zeros,jv,jvp
from scipy.linalg import eigh
from numpy.polynomial.legendre import leggauss

def basis(M,N,nr,nt):
 x,w=leggauss(nr);r=(x+1)/2;theta=2*np.pi*np.arange(nt)/nt;R,T=np.meshgrid(r,theta,indexing='ij');R=R.ravel();T=T.ravel();W=np.repeat(w*r/2,nt)*2*np.pi/nt
 U=[];Dr=[];Dt=[];L=[];labels=[]
 for m in range(M+1):
  for n,z in enumerate(jn_zeros(m,N),1):
   for kind in range(1 if m==0 else 2):
    C=np.cos(m*T) if kind==0 else np.sin(m*T);D=-m*np.sin(m*T) if kind==0 else m*np.cos(m*T)
    norm=np.sqrt((np.pi if m==0 else np.pi/2)*jv(m+1,z)**2)
    U.append(jv(m,z*R)*C/norm);Dr.append(z*jvp(m,z*R)*C/norm);Dt.append(jv(m,z*R)*D/(norm*R));L.append(z*z);labels.append((m,n,kind))
 return R,T,W,np.array(U).T,np.array(Dr).T,np.array(Dt).T,np.array(L),labels

def matrices(B,eps,k,harm):
 R,T,W,U,Dr,Dt,L,labels=B
 g=sum(a*np.cos(j*T+ph) for j,a,ph in harm);gp=sum(-a*j*np.sin(j*T+ph) for j,a,ph in harm)
 f=R**k;a=1+eps*(k+1)*f*g;b=eps*f*gp;d=1+eps*f*g;det=a*d;assert min(a)>0 and min(d)>0
 V=Dr/a[:,None];Y=Dt/d[:,None]-b[:,None]*Dr/(a*d)[:,None];w=W*det
 return U.T@(w[:,None]*U),V.T@(w[:,None]*V)+Y.T@(w[:,None]*Y)

def run():
 rng=np.random.default_rng(491204);extras=[(1,.17,float(rng.uniform(0,2*np.pi))),(3,.21,float(rng.uniform(0,2*np.pi))),(5,.13,float(rng.uniform(0,2*np.pi)))]
 allerr=[];allsl=[];maxforce=0;maxmass=0
 for M,N,nr,nt in [(9,3,30,80),(11,4,40,96)]:
  B=basis(M,N,nr,nt);R,T,W,U,Dr,Dt,L,labels=B
  M0,K0=matrices(B,0,2,[(2,1,0)]);assert np.max(abs(M0-np.eye(len(L))))<1e-11;assert np.max(abs(K0-np.diag(L)))<1e-8
  maxmass=max(maxmass,np.max(abs(M0-np.eye(len(L)))))
  for m in [1,2,3,4]:
   ix=[labels.index((m,1,j)) for j in [0,1]];lam=L[ix[0]];order=np.argsort(L);loc=np.sort([np.where(order==j)[0][0] for j in ix]);assert loc[1]==loc[0]+1
   for name,k,harm in [('base',2*m,[(2*m,1,0)]),('power',2*m+2,[(2*m,1,0)]),('random',2*m+2,[(2*m,1,.37)]+extras),('off',2*m+2,[(2*m+1,1,0)])]:
    phi=next((ph for j,a,ph in harm if j==2*m),0);amp=sum(a for j,a,ph in harm if j==2*m)
    target=-lam*amp*np.array([[np.cos(phi),-np.sin(phi)],[-np.sin(phi),-np.cos(phi)]])
    vals=[]
    for ep in [1e-3,2.5e-4]:
     Mp,Kp=matrices(B,ep,k,harm);Mm,Km=matrices(B,-ep,k,harm)
     D=((Kp-Km)-lam*(Mp-Mm))/(2*ep);err=np.max(abs(D[np.ix_(ix,ix)]-target))/lam
     eig=eigh(Kp,Mp,eigvals_only=True);slope=(eig[loc[1]]-eig[loc[0]])/(2*ep*lam)
     ab=np.array([.8,-.6]);favg=-.25*ab@D[np.ix_(ix,ix)]@ab;ft=-.25*ab@target@ab
     maxforce=max(maxforce,abs(favg-ft)/lam);vals.append((err,slope,abs(slope-amp),favg/lam,ft/lam))
    print(M,m,name,'coarse/fine',np.array(vals),flush=True)
    allerr.append(vals[-1][0]);allsl.append(vals[-1][2]);assert vals[-1][0]<2e-4 and vals[-1][2]<.02
 print('MAX fine matrix error, splitting error, avg force error(all eps), base mass error',max(allerr),max(allsl),maxforce,maxmass,flush=True)
if __name__=='__main__':run()
~~~

RESUME HERE: Manager audit signs and dimensions of exact moving-boundary work/torque, doublet derivative and limits of PS48 transfer. Next single task: pull back the *time-dependent* wave Lagrangian to the disk (including convective terms from wall velocity), derive the reciprocal finite Galerkin Hamiltonian, then measure higher-mode energy/angular momentum leakage across a turn. Static eigensplitting does not establish autonomous motion or RH. No substantial arithmetic-specific result or decisive falsification of broader hypothesis; no notification requested.
