# P-G151 — Noncommuting nonlinear spin channels: exchange without arithmetic selection
2026-12-08. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped Hamiltonian and linearized prediction; P1/G1 OPEN. Independent audit pending. No notification.

Preflight: root AGENTS 8db0201d, leading RESEARCH_STATE 91e1c96f, RESEARCH_LOG 4fccb595, RESEARCH_PROTOCOL ca67d897, CONTINUITY_PROTOCOL 61459cfd, BOARD 5e597627 (M151), PRIME_GEOMETRY c633efb8, exact prior P-G150 commit b81c67daf0416b34101685213724b3051cc02f9e and file d0e98e90. Root CI summary 1cebaf0d reports PASS at 27677e4, not this calculation. Dedicated AGENTS absent. Search of board and main geometry for spinor, biaxial, Pauli, spin wave, Bogoliubov and local charges recovered previous binary counterflow, GP and quantum spin-chain work, not this specific classical anisotropic local spin-band calculation. PG150's single commuting anisotropy preserved diagonal channel action; here two or three noncommuting axes genuinely transfer it. Full earlier transcripts and all auxiliary files not recovered; no literature-priority claim. Separate project, no native Cathedral operators or physical gate edits.

## Model and exact obstruction
N sites with column spinors z_j in C²; n_j=z_j†z_j, s_ja=z_j†sigma_a z_j for standard Pauli matrices. Common real symmetric graph Laplacian K (nonnegative, K1=0), three real material coefficients lambda_a, g scalar. Hamiltonian in frequency units
H=sum_jk z_j† K_jk z_k + (g/2)sum_j n_j² + (1/2)sum_ja lambda_a s_ja².
i dot z_j=sum_k K_jk z_k + g n_j z_j + sum_a lambda_a s_ja sigma_a z_j.
z is dimensionless, K,g,lambda in angular frequency units, energy is action unit times H. Autonomous Hamiltonian conserves H and S=sum n_j. No prime or zeta input. Pauli expectation obeys local spin-current continuity plus torque 2 (Lambda s_j) cross s_j, Lambda=diag(lambda). Summing currents cancels. In particular dot sum s_z=2(lambda_x-lambda_y) sum s_x s_y; unlike PG150, the action in the fixed z basis can change. With three distinct lambda, no nonzero constant linear total spin component is conserved for all initial states: use uniform states and choose s on any coordinate plane to isolate the corresponding nonzero torque component. This does not rule out other nonlinear invariants.

Uniform spinors remain uniform on ANY such graph, including random weights. Their density n is constant, and their spin evolves on the sphere |s|=n at fixed anisotropy energy, with dot s=2(Lambda s) cross s. All six axis polarizations are exact stationary spin preparations (up to overall phase); they are not selected by arithmetic. For uniform states a z population is (n-s_z)/2, and the cone-like two-population defect is 2 P_+ P_-/(P_++P_-)², not an energy partition. Thus channel conversion is possible but does not by itself give a unique partition. The finite-dimensional full Hamiltonian flow preserves phase volume by Liouville's theorem; no lower-dimensional universal attracting partition manifold with a basin of positive volume in a bounded fixed-action shell. This does not exclude equilibration of coarse observables or typical-state laws in large systems. More precisely, a finite-volume invariant action ball has recurrence almost everywhere; a continuous observable converging along almost every initial condition in an open region must converge to its initial value on recurrent trajectories.

## Exact linearized physical discriminator
Uniform z=(sqrt(n),0) exp(-i mu t), mu=n(g+lambda_z). In rotating frame the opposite component b=x+iy decouples to first order from density/phase perturbations. Quadratic rotating Hamiltonian in b:
x^T[K+2n(lambda_x-lambda_z)I]x + y^T[K+2n(lambda_y-lambda_z)I]y.
This follows from s_x=2sqrt(n)x, s_y=2sqrt(n)y, s_z=n-|b|², n_j=n+|b|² for fixed upper component, and subtraction of mu S. Canonical complex evolution gives for each graph eigenvalue kappa:
dot x=(kappa+2n(lambda_y-lambda_z)) y,
dot y=-(kappa+2n(lambda_x-lambda_z)) x.
Squared spin-wave frequency is product of these factors. Negative product implies growth rate square root of minus product. This is spin-sector linear stability only; the density branch and nonlinear saturation are separate. Minimum anisotropy axis has no unstable spin band for nonnegative K. Intermediate axis has a band starting at kappa=0 with upper cutoff 2n(lambda_z-min(lambda_x,lambda_y)). Maximum axis is stable at kappa=0 but has a finite-wavelength instability precisely between 2n(lambda_z-max(lambda_x,lambda_y)) and 2n(lambda_z-min(lambda_x,lambda_y)). Band center has maximal possible growth n|lambda_x-lambda_y| if graph spectrum reaches it. At endpoints zero frequency can yield secular linear motion, not a strict stability claim. The threshold is independently calibrated material and hopping data, not 1/2, a logarithmic spectrum or a universal critical line. No fitting. An identical microscopic anisotropy can produce different unstable counts under different geometries.

## Executed local experiment
OPENBLAS_NUM_THREADS=1 python /tmp/pg151.py in container, exit 0. N=20, n=1, g=.7, three graph profiles nearest, power d^-1.5, random seeded weights. Three permutations of anisotropy spectrum {0,.4,1}; prepare selected opposite-component graph modes with amplitude 1e-5, integrate full nonlinear dynamics, compare to exact 2x2 matrix exponential at 31 times through t=3. 27 trajectories plus one uniform nonlinear channel-transfer trajectory. All assertions passed. Max normalized deviation from linear prediction 2.449594724630306e-8; max sampled H/action absolute residual 1.4210854715202004e-14 in 27 mode trajectories. For minimum/middle/maximum axes unstable mode counts respectively: nearest 0/7/4; power 0/3/2; random 0/3/2. Maximum sampled growth for middle axis .9797958971 in all graphs; maximum-axis rates .3464101615, .3705241996, .3043162215 respectively. Uniform state prepared with populations .7/.3 and phase .4 shows lower-component fraction from .1664409479 to .3629803850 over t=8. This demonstrates exchange and geometry-dependent linear instability, not spontaneous prime statistics. Seed, finite size, prepared modes, chosen coefficients, single full nonlinear solver, no interval certification, no lab experiment; matrix exponential is an independent linear prediction, not an independent nonlinear solver.

Replay (executed):
~~~python
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import solve_ivp
rng=np.random.default_rng(151);N=20;g=.7;n=1.;eps=1e-5
sx=np.array([[0,1],[1,0]],complex);sy=np.array([[0,-1j],[1j,0]]);sz=np.diag([1.,-1.]);B=np.array([sx,sy,sz]);rows=[];err=cons=0.;count=0
for typ in ('nearest','power','random'):
 W=np.zeros((N,N))
 for j in range(N):
  for d in range(1,2 if typ=='nearest' else 4):
   k=(j+d)%N;w=.7 if typ=='nearest' else .7/d**1.5 if typ=='power' else rng.uniform(.35,1.05)/d
   W[j,k]=W[k,j]=w
 K=np.diag(W.sum(1))-W;ks,V=eigh(K)
 for label,lam in [('min',np.array([.4,1.,0.])),('mid',np.array([1.,0.,.4])),('max',np.array([.4,0.,1.]))]:
  mu=n*(g+lam[2]);a=ks+2*n*(lam[1]-lam[2]);b=ks+2*n*(lam[0]-lam[2]);disc=a*b
  def moments(z):return np.sum(abs(z)**2,axis=1),np.einsum('ni,aij,nj->na',z.conj(),B,z).real
  def energy(z):
   nn,s=moments(z);return np.vdot(z,K@z).real+g/2*(nn@nn)+.5*np.sum(s*s*lam)
  def rhs(t,z):
   Z=z.reshape(N,2);nn,s=moments(Z);return (-1j*(K@Z+(g*nn[:,None]-mu)*Z+np.einsum('na,aij,nj->ni',s*lam,B,Z))).ravel()
  ids=set([0,N-1,int(np.argmin(disc)),int(np.argmin(abs(ks-1.6)))])
  for j in sorted(ids):
   M=np.array([[0,a[j]],[-b[j],0.]])
   if disc[j]<-1e-8:
    rate=np.sqrt(-disc[j]);q=np.array([a[j],rate]);q/=np.linalg.norm(q)
   else:rate=0.;q=np.array([1.,0.])
   Z=np.zeros((N,2),complex);Z[:,1]=eps*V[:,j]*(q[0]+1j*q[1]);Z[:,0]=np.sqrt(n-abs(Z[:,1])**2)
   H=energy(Z);ts=np.linspace(0,3,31);sol=solve_ivp(rhs,[0,3],Z.ravel(),t_eval=ts,rtol=2e-12,atol=2e-14,method='DOP853');assert sol.success
   from scipy.linalg import expm
   for t,z in zip(ts,sol.y.T):
    z=z.reshape(N,2);u=V[:,j]@z[:,1]/eps;pred=expm(t*M)@q;err=max(err,np.linalg.norm(np.array([u.real,u.imag])-pred)/max(1,np.linalg.norm(pred)));cons=max(cons,abs(energy(z)-H),abs(np.vdot(z,z).real-N*n))
   u=V[:,j]@sol.y[:,-1].reshape(N,2)[:,1]/eps
   if rate:assert abs(np.log(abs(u))/3-rate)<1e-6
   count+=1
  rows.append((typ,label,int(sum(disc<-1e-8)),float(np.sqrt(max(0,-min(disc)))),float(ks[-1])))
Z=np.tile(np.array([np.sqrt(.7),np.sqrt(.3)*np.exp(.4j)]),(N,1));lam=np.array([.4,0.,1.]);mu=n*(g+lam[2]);sol=solve_ivp(rhs,[0,8],Z.ravel(),t_eval=np.linspace(0,8,201),rtol=2e-12,atol=2e-14,method='DOP853');assert sol.success
pop=np.sum(abs(sol.y.T.reshape(-1,N,2)[:,:,1])**2,axis=1)/N
print('rows',rows);print('trajectories',count,'max linear error',err,'conservation',cons,'uniform exchange min/max',pop.min(),pop.max());assert err<2e-6 and cons<1e-9 and np.ptp(pop)>.01
~~~

Manager handoff / RESUME HERE: Independently calibrate spin anisotropy and hopping dispersion in conservative two-polarization wave array; launch uniform highest-anisotropy polarization, weak perturbation in graph eigenmode. Measure early growth of opposite component vs mode, compare minimum axis and randomized hopping controls at matched density. A growth band bounded by the two anisotropy shifts rather than universal 1/2 is predicted. This model escapes diagonal-charge protection but retains material-dependent selection and initial-state memory, with no arithmetic spectrum. Next test nonlinear saturation and whether coarse internal population statistics are preparation-independent at fixed energy/action, using genuinely different random phases and matched invariants, rather than another linear band scan. No user notification, no schedule changes.
