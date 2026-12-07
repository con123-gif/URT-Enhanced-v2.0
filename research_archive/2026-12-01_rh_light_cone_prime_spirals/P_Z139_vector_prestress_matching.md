# P-Z139 — 2026-12-07 — prestressed vector-string junction: polarization-selective matching

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped linear continuum result. P1/G1 OPEN. Manager audit requested. Prior exact P-Z138 commit 58b26b499460231b6eaff8a66941f88d2f5709f4 and P-Z137 faaa0d8e1e9d2ca976a1e79169d8588a4b85e72c: scalar elastic allocation plus force-weighted path cost collapses freely movable shared branches. This result changes the physical premise to actual vector traction and transverse wave modes of tensile strings, rather than prescribing an additional surrogate cost. It does NOT overturn the scalar theorem. AGENTS, opening state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD through M147 eccfdf13, ZERO_EXCLUSION 9dcabf1b read. Latest old Cathedral CI 34d4cf1a PASS on 6e9fe1d, unrelated. Recovered earlier conversation summaries: Dec 5 scalar passive networks, Dec 6 string-tree counting and divergent compliance, Dec 1 SC6 graded string; Oct 30 requirement to derive velocity and impedance independently. No identical vector matching derivation recovered; incomplete full transcripts/auxiliary archive/old state sections, no literature priority claim. Separate project only, old gates/workflows/board/schedules unchanged.

## Physical model and exact derivation

Three semi-infinite extensible strings meet at a massless frictionless point junction, each in straight static tensile equilibrium. They share reference volumetric density rho and Young modulus E, but reference areas A_i and reference lengths may differ. In material coordinate X (length units), a string position R(X,t) has energy integral [rho A |R_t|²/2 + EA(|R_X|-1)²/2] dX. This is an ideal Hookean stretch law, not a claim about arbitrary rods. Let the common static stretch lambda>1, outward unit tangents u_i, and displacement eta from R_X=lambda u_i. Linear term EA(lambda-1)u_i·eta_X is balanced at the junction if sum A_i u_i=0. The quadratic incremental Hessian is
D_i=EA_i [u_i u_i^T + ((lambda-1)/lambda)(I-u_i u_i^T)].
The positive quadratic energy yields rho A_i eta_tt=D_i eta_XX. This gives material-coordinate velocities c_L=sqrt(E/rho), c_T=r c_L, r=sqrt((lambda-1)/lambda), 0<r<1. Physical-coordinate velocities are lambda times these. Force per velocity for an outward wave gives impedance tensor
Z_i=A_i sqrt(E rho) [u_i u_i^T + r(I-u_i u_i^T)].
Units: kg/s, not just a dimensionless speed. Positive Hessian also gives local static stability of a force-balanced junction with finite tensile spans and fixed far ends, in a neighborhood preserving tension. The scattering calculation uses semi-infinite leads (or times before end echoes), not a claim that these boundary conditions emerge dynamically.

Let Q_i orthogonal with columns longitudinal and two transverse polarizations, z_i=A_i sqrt(E rho)(1,r,r), and B=[Q_0 diag(sqrt(z_0)), Q_1 diag(sqrt(z_1)), Q_2 diag(sqrt(z_2))]. Energy-normalized velocity amplitudes a,b of incoming/outgoing waves satisfy a+b=B^T V with the appropriate block normalization; V is the common node velocity. Force balance B(a-b)=0. Thus S=b/a in matrix notation is 2 B^T(BB^T)^(-1)B-I_9, symmetric and orthogonal by projector identity. Energy flux is |a|² or |b|². For a finite nodal mass M the frequency-dependent equation instead includes the inertial impedance ±i omega M I (Fourier convention dependent); at a matched eigenpolarization its reflected power is (omega M)²/[(2z_0)²+(omega M)²]. That mass correction is analytic only, not numerically tested here.

For a symmetric planar fork, children have equal area A and angles ±theta from +x, with 0<theta<pi/2; root points along -x. Static vector force balance fixes A_0=2 A cos(theta). Write c=cos(theta). A root longitudinal incident wave sees child total x impedance 2A sqrt(E rho)[c²+r(1-c²)]. Reflection vanishes precisely when c=c²+r(1-c²); for noncollinear theta this is equivalent to r=c/(1+c). A nondegenerate root longitudinal reflectionless fork exists for every 0<r<1/2 (1<lambda<4/3), with angle determined by that independently measurable elastic ratio. It converts fraction r(1-c²)/c=1-c of incoming energy into the two child in-plane transverse modes. Because of mirror symmetry the root reflected transverse modes are zero for this incidence. This is a genuine escape from the earlier *scalar* matching limitation, by allowing polarization conversion and using actual vector tension balance rather than scalar descendant loads. It does not derive a universal geometry or frequency.

In particular, if the three reference areas are equal, static force balance enforces theta=60 degrees (120-degree angle between child branches). The longitudinal reflection amplitude is (1-3r)/(3+3r). It vanishes at independently predicted stretch lambda=9/8, with half the incident energy converted to transverse child waves. At this point the other root polarization reflected powers are 4/9 (in-plane transverse) and 1/9 (vertical). For any noncollinear planar force-balanced fork with common E,rho,lambda, the vertical direction is an impedance eigenvector on all three arms and A_0=|A_1 u_1+A_2 u_2|<A_1+A_2. Consequently vertical root reflection is strictly nonzero. Full polarization matching is impossible in this family. The 9/8 is a matching condition, not a universal selected stretch; neither geometry lengths nor logarithmic frequencies are fixed. No primes, RH, zeta amplitudes or fitted values used. Positive nonzero reflection in other channels is compatible with conservation. There is no arithmetic transfer-tail bound from this result.

## Executed local certificate

Container Python/NumPy: 72 force-balanced vector configurations (36 symmetric cases and 36 uniform, power-law and seeded random asymmetric controls); 216 Gaussian pulse flux evaluations via exact nondispersive boundary solution and numerical time integration. Independently solved 12x12 unnormalized continuity/traction system, checked all 9 columns against projector formula. All final assertions passed. Max static residual 6.996560142737795e-16, unitarity residual 6.921190693173434e-16, direct solve discrepancy 5.273559366969494e-16, matching root reflected amplitude norm 4.440905040783974e-16, pulse energy discrepancy 6.661338147750939e-16. Matched r=.1,.2,1/3,.45: theta=83.62062979,75.52248781,60,35.09680123 degrees; transmitted converted fractions .88888889,.75,.5,.18181818. At r=1/3 off-angle controls had reflected powers .000740509884 and .009910822185. Initial test failed because the upper-angle control exceeded pi/2 for r=.1, changing the root orientation; corrected control to stay strictly inside specified domain, not loosening tolerance. Also changed deprecated trapz to trapezoid. These are numerical checks of analytic continuum scattering, not independent PDE discretization or lab results. Dimensionless simulation E=rho=1 by units; strain, areas, endpoints, seed and pulse chosen as controls, not first-principles constants of nature. Independent CI and physical validation outstanding.

Executed replay:
~~~python
import numpy as np
rng=np.random.default_rng(139)
maxunit=maxdirect=maxforce=maxmatch=maxpulse=0.; count=0; matched=[]; contrast=[]
def calc(r,angles,areas):
 global maxunit,maxdirect,maxforce,maxpulse,count
 lam=1/(1-r*r)
 u=np.array([[np.cos(angles[0]),np.sin(angles[0]),0.],[np.cos(angles[1]),-np.sin(angles[1]),0.]])
 resultant=areas@u; A0=np.linalg.norm(resultant); u0=-resultant/A0; U=np.vstack([u0,u]); A=np.r_[A0,areas]
 force=(lam-1)*A@U;maxforce=max(maxforce,np.linalg.norm(force));assert np.linalg.norm(force)<1e-12
 Q=np.array([np.column_stack([v,[-v[1],v[0],0],[0,0,1]]) for v in U]); z=A[:,None]*np.array([1,r,r]); B=np.concatenate([Q[j]*np.sqrt(z[j]) for j in range(3)],axis=1); W=B@B.T
 S=2*B.T@np.linalg.solve(W,B)-np.eye(9); err=np.max(abs(S.T@S-np.eye(9)));maxunit=max(maxunit,err);assert err<2e-13
 M=np.zeros((12,12));M[:9,:9]=np.eye(9);M[:9,9:]=-np.concatenate([q.T for q in Q],axis=0)
 M[9:,:9]=np.concatenate([Q[j]*z[j] for j in range(3)],axis=1)
 D=np.diag(np.sqrt(z.ravel())); Di=np.diag(1/np.sqrt(z.ravel())); rhs=np.vstack([-Di,M[9:,:9]@Di]); S2=D@np.linalg.solve(M,rhs)[:9,:]
 err=np.max(abs(S-S2));maxdirect=max(maxdirect,err);assert err<2e-13
 t=np.linspace(-8,8,4097); a=np.exp(-t*t/2)*np.cos(4*t); Ein=np.trapezoid(a*a,t)
 for pol in range(3):
  b=S[:,pol,None]*a[None,:]; Eout=np.sum(np.trapezoid(b*b,t,axis=1));err=abs(Eout/Ein-1);maxpulse=max(maxpulse,err);assert err<2e-13
 count+=1
 return S,A,U
for r in [.1,.2,1/3,.45]:
 theta=np.arccos(r/(1-r))
 for fac in [.65,1.,1.15]:
  th=theta*fac if fac<=1 else theta+.35*(np.pi/2-theta)
  for scale in [.5,1.,2.]:
   S,A,U=calc(r,[th,th],np.array([scale,scale])); c=np.cos(th);pred=(c-c*c-r*(1-c*c))/(c+c*c+r*(1-c*c));assert abs(S[0,0]-pred)<1e-13
   if fac==1.:
    maxmatch=max(maxmatch,np.linalg.norm(S[:3,0]));assert np.linalg.norm(S[:3,0])<1e-13
    if scale==1.:matched.append((r, np.degrees(th), S[1,1]**2,S[2,2]**2,np.sum(S[[4,5,7,8],0]**2)))
   elif scale==1.:contrast.append((r,fac,S[0,0]**2))
for profile in ['uniform','power','random']:
 for j in range(12):
  areas=np.ones(2) if profile=='uniform' else np.array([1.,(j+2)**-.7]) if profile=='power' else rng.uniform(.2,2.,2)
  angles=rng.uniform(.15,1.3,2);r=rng.uniform(.1,.9); S,A,U=calc(r,angles,areas)
  pred=(A[0]-sum(A[1:]))/sum(A);assert abs(S[2,2]-pred)<1e-13; assert pred<0
print('configurations',count,'pulse checks',3*count,'max force',maxforce,'unitarity',maxunit,'direct solve',maxdirect,'matched reflection amplitude norm',maxmatch,'pulse energy error',maxpulse)
print('matched r, half angle deg, in-plane transverse R, vertical R, converted transmitted power',matched)
print('off-angle longitudinal R',contrast)
~~~

Falsifiable prediction: choose three identical Hookean elastic cords under equal independently measured stretch, with a light knot free to equilibrate under endpoint tension. Measure longitudinal and transverse wave speeds independently, and send a low-amplitude longitudinal pulse into one cord. Scan stretch and measure reflected root power and transmitted polarization energy before end echoes. At c_T/c_L=1/3, prediction is zero root longitudinal reflected power and 50% transverse child energy, but nonzero vertical and in-plane transverse reflected powers as above. For real cords use independently measured tangent modulus, tension and line density instead of assuming Hooke law at 12.5% strain; bending rigidity, knot inertia, damping, finite amplitudes and static nonuniformity may spoil the ideal zero. Control by detuning stretch, incoming polarization, asymmetry, and mass. The prediction is specific to this model and not yet a substantial fundamental discovery. No routine notification.

RESUME HERE: exact scalar matching/geometry incompatibility is avoidable for one vector polarization, but not all polarizations; strain/endpoint lengths remain free. Next distinct attempt: propagate the derived polarization channels through a symmetric branching hierarchy with no imposed arithmetic phases, assess how conversion prevents or preserves one-way matched subspaces, compare independently measured branch strain and ordinary controls; avoid previously explored scalar tree counting. P1/G1 remain open. Manager audit requested.
