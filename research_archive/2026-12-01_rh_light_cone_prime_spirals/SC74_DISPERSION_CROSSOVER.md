# SC74 — Splitting the finite resonance manifold does not remove continuum transport
2026-12-04. Spiral Computation lane. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped perturbative result; P1/G1 OPEN. Root AGENTS (a45bff80), continuity (61459cfd), RESEARCH_STATE and RESEARCH_PROTOCOL opening sections, BOARD (ac611aa6, M71), SPIRAL_COMPUTATION (b5cf0ec0), exact SC72 and SC73 commits d74373b4cdecd851de4b9545eef6b3fc536c9f22 and c3b679b9160928296731d5ccfbda6083b550179f read. Dedicated AGENTS does not exist (404). Historical full transcripts and old gate-specific logs not recovered. Separate-project user correction supersedes old queue/registry. No old files, board, gates, workflows or schedules changed. Related literature: finite-size wave turbulence https://doi.org/10.1103/PhysRevE.82.056322 and discrete NLS four-wave kinetics https://doi.org/10.3390/e21090823; no claim of novelty relative to literature.

## Autonomous physical model and derivation
Extend SC73 by independently adjustable second-neighbour hopping J2=r J (J>0). Dimensionless t=J t_phys, g=nonlinear frequency/J. H=mean_j[|psi_(j+1)-psi_j|^2+r|psi_(j+2)-psi_j|^2+g|psi_j|^4/2], Q=mean |psi_j|^2=1. Both exactly conserved by i psi_dot=partial H/partial conjugate psi with the normalized symplectic form. Linear omega(k)=2(1-cos k)+2r(1-cos 2k). No arithmetic input; r is a controlled physical parameter, not fitted. Measure C=sum cos(2k) I_k (second-neighbour coherence), with k the physical lattice phase. Same finite-time weak-g expansion and independent uniform phases as SC73. Denote Var(L) the variance of the g-linear coefficient, not the full nonlinear kinetic-time variance.

For momentum-conserving ordered quartet (i,j;k,l), put S=pi(i+j)/N, u=pi(i-k)/N, v=pi(k-j)/N; l=i+j-k mod N. Direct trigonometry gives
Delta=8 sin u sin v [cos S+4r cos(2S)cos u cos v],
D= -4 cos(2S)sin(2u)sin(2v).
For odd N the triple map modulo N is bijective; squared quantities are invariant under representatives. For even N do not use this bijection.

**Finite ring split.** For even N, the SC71 complementary pair group i+j=N/2 mod N has Delta=-2r D exactly. SC73 unordered-channel multiplicity m=(2-delta_ij)(2-delta_kl), B=sqrt(A_i A_j A_k A_l). The group's exact contribution to Var(L) for independent phases is
V_pair(T;r)=sum_pair m^2 B^2 sin^2(r D T)/(2r^2), r!=0,
with r=0 limit T^2 sum_pair m^2 B^2 D^2/2. At fixed nonzero r this contribution is uniformly bounded by sum_pair m^2 B^2/(2r^2). This is a kinematic crossover at |r D|T~1, not a dissipative linewidth. All other channels remain included in the total variance. At fixed N, only finitely many r can produce a resonance with D!=0 since each mismatch is affine in r; thus outside this finite set Var(L) is bounded in T. Resonances persisting for all r have D=0 and cannot change C at this order. No claim about nonlinear infinite-time dynamics.

**Continuum survives.** Fix |r|<1/4. In the ordered large odd-N continuum, S,u,v independent uniform [0,pi]. Put a=4r cos u cos v. The sole root of cos S+a cos(2S)=0 in (0,pi) has c=cos S=2a/(1+sqrt(1+8a^2)), with c=0 at a=0. Indeed the other quadratic root lies outside [-1,1] for |a|<1, and the two endpoint signs differ. The absolute S derivative at the root is sqrt(1-c^2)*sqrt(1+8a^2). For fixed |r|<1/4 the root is uniformly interior and simple as u,v vary; compactness supplies a uniform small sublevel-width bound proportional to epsilon/(sin u sin v), extended by saturation for large ratio. D^2 includes sin^2(2u)sin^2(2v), making this bound integrable. Dominated convergence yields a finite nonzero linear weighted small-detuning density. Apply the SC73 sinc-square approximate-identity argument (dyadic tails O(1/R)) to get
K(r)=lim_(T->infty) lim_(odd N->infty) N Var(L)/T
= [256/(9 pi^2)] E[f(4rXY)],
f(a)=(1-2c^2)^2/[sqrt(1-c^2)*sqrt(1+8a^2)],
X,Y independent with density (3/2)x^2 on [-1,1].
The latter density follows from the weight sin^2(2u)/sin u=4 sin u cos^2 u, substituting x=cos u. Normalization agrees exactly with SC73 K(0). f=1-(15/2)a^2+O(a^4), E[X^2]=3/5, hence K(r)/K(0)=1-(216/5)r^2+O(r^4), even in r. This excludes material-independent SC73 coefficient under this deformation; linear variance growth itself persists. Not an arithmetic-specific universal coefficient. No inference at |r|>=1/4 (additional roots possible), nor simultaneous nonlinear kinetic limit.

## Local executed results
Python/NumPy. First run completed all nine 64/128 Gauss-Legendre coefficient comparisons (all differences <1e-10, small-r quadratic check passed), and 23 of 24 intended continuum-grid evaluations before 200-second wall timeout. No result for final N=511,r=.2,T=80 cell. No tolerance changed. Then ran separate reduced ensemble (M=96 instead of planned 256, disclosed reduction) and finite pair scan; all final assertions of that completed invocation passed. 24 ensembles x98 =2352 nonlinear trajectories (2304 random,48 deterministic; 1152 random instances before refinement, with seeds also reused across r); 24 pair evaluations. Exact finite covariance computed via SC73 distinct unordered characters, including repeated indices. Joint g/dt refinement, not isolated timestep order. Max sampled absolute H drift 6.676375e-7, Q drift 2.04e-13, nonlinear vs exact g-linear response normalized RMS .003945. Largest random second-moment deviation 2.34 sample SE (N=63,r=0,flat). Matched Q, not H; power-profile and chirp controls do not establish a general statistical ranking. No generic golden advantage.

K(r) quadrature: r=0,.001,.005,.01,.05,.1,.2,.24,-.1 respectively
2.882024779,2.881900283,2.878916790,2.869647600,2.610001551,2.077880482,1.227890110,1.007786048,2.077880482.
The K(.2)/K(0) ratio .4260512 is a physical dispersion sensitivity, not a fitted prediction.
Grid N=255,T=80 values for r=0,.05,.1,.2: 2.827112705,2.578516578,2.070124492,1.249389966. At N=511,T=80 first three: 2.833364971,2.578495657,2.070161743. These are finite perturbative sums, not nonlinear large-N simulations.
N=64, T=10,40,160,640: N*V_pair/T^2 for r=0: .0595703125 each; r=.01: .057834796,.037155435,.002798772,.000180822; r=.1: .006399487,.000460642,.0000286722,.0000017920. The exact uniform bound was checked for all nonzero-r rows. Total N Var(L)/T at N=64,T=640 is 38.17895, .298135, 1.764322 for r=0,.01,.1 respectively: finite-grid near-resonances cause nonmonotonic dependence, not universal decay.
Coarse ensembles N,r,profile, theory Var(L), random second moment/theory, SE/theory, nonlinear second moment/theory:
32 0 0 3.665866 1.047904 .211641 1.048145
32 0 2 .222066 1.051929 .177386 1.051154
32 .05 0 2.386747 .857174 .144762 .857236
32 .05 2 .170029 .985465 .145966 .984805
32 .2 0 1.172210 .917926 .121931 .918503
32 .2 2 .110772 .951788 .128922 .950773
63 0 0 1.188537 .762013 .102128 .761499
63 0 2 .127628 1.480380 .255332 1.478661
63 .05 0 1.182180 1.384469 .265569 1.385235
63 .05 2 .102338 1.652384 .283215 1.650584
63 .2 0 .597559 .805976 .104733 .805815
63 .2 2 .059131 1.335346 .222261 1.333457

## Reproduction (executed functions, consolidated driver for completed runs)
~~~python
import numpy as np
from itertools import combinations_with_replacement, combinations
from numpy.polynomial.legendre import leggauss
from math import pi

def coefficient(r,n):
 x,w=leggauss(n); a=4*r*x[:,None]*x[None,:]; d=np.sqrt(1+8*a*a); c=2*a/(1+d)
 f=(1-2*c*c)**2/(np.sqrt(1-c*c)*d)
 w=w*1.5*x*x
 return 256/(9*pi*pi)*np.sum(f*w[:,None]*w)

def channels(N,r,A):
 k=np.arange(N); q=np.cos(4*pi*k/N); w=2*(1-np.cos(2*pi*k/N))+2*r*(1-q); groups=[[] for _ in k]
 for i,j in combinations_with_replacement(k,2): groups[(i+j)%N].append((i,j))
 z=np.array([(i,j,k,l) for group in groups for (i,j),(k,l) in combinations(group,2)])
 i,j,k,l=z.T; S=pi*(i+j)/N; a=pi*(i-k)/N; b=pi*(k-j)/N
 d=w[i]+w[j]-w[k]-w[l]; D=q[i]+q[j]-q[k]-q[l]; m=(1+(i!=j).astype(int))*(1+(k!=l).astype(int)); B=np.sqrt(A[i]*A[j]*A[k]*A[l]); pair=((i+j)%N==N/2)
 assert np.max(abs(d-8*np.sin(a)*np.sin(b)*(np.cos(S)+4*r*np.cos(2*S)*np.cos(a)*np.cos(b))))<1e-12
 if pair.any(): assert np.max(abs(d[pair]+2*r*D[pair]))<1e-12
 return z,d,D,m,B,pair

def grid(N,r,T):
 a=pi*np.arange(N)/N; s=np.sin(a); c=np.cos(a); f=np.sin(2*a); ab=8*s[:,None]*s; cc=4*r*c[:,None]*c; q2=16*(f[:,None]*f)**2; out=0.
 for x in a:
  d=ab*(np.cos(x)+cc*np.cos(2*x)); out+=np.sum(q2*np.cos(2*x)**2*(T*np.sinc(d*T/(2*pi)))**2)
 return out/N**3/T

def ensemble(N,r,profile,g,dt,T=30,M=256):
 k=np.arange(N); q=np.cos(4*pi*k/N); w=2*(1-np.cos(2*pi*k/N))+2*r*(1-q); A=(1+np.minimum(k,N-k))**(-float(profile)); A/=A.sum(); rng=np.random.default_rng(7400+N+profile); theta=2*pi*rng.random((M,N)); theta=np.vstack([theta,2*pi*k*k/((1+np.sqrt(5))/2)**2,2*pi*k*k/np.sqrt(2)]); a0=np.sqrt(A)*np.exp(1j*theta); a=a0.copy(); C0=q@A
 z,d,D,m,B,pair=channels(N,r,A); F=T*np.sinc(d*T/(2*pi))*np.exp(-.5j*d*T); c=-m*B*D*F; v=np.sum(abs(c)**2)/2
 i,j,k,l=z.T; pred=[]
 for th in theta: pred.append(np.sum(np.imag(c*np.exp(1j*(th[i]+th[j]-th[k]-th[l])))))
 pred=np.array(pred)
 def energy(a):
  x=np.fft.ifft(a,axis=1)*N; return abs(a)**2@w+g/2*np.mean(abs(x)**4,axis=1)
 E0=energy(a); h=np.exp(-1j*w*dt/2); errH=errQ=0.
 for j in range(1,round(T/dt)+1):
  a*=h; x=np.fft.ifft(a,axis=1)*N; x*=np.exp(-1j*g*abs(x)**2*dt); a=np.fft.fft(x,axis=1)/N*h
  if j%10==0 or j==round(T/dt):
   errH=max(errH,np.max(abs(energy(a)-E0))); errQ=max(errQ,np.max(abs(np.sum(abs(a)**2,axis=1)-1)))
 change=(abs(a)**2@q-C0)/g; sample=pred[:M]; ratio=np.mean(sample**2)/v; se=np.std(sample**2,ddof=1)/np.sqrt(M)/v; err=np.sqrt(np.mean((change-pred)**2)/v)
 assert errH<2e-5 and errQ<1e-9 and abs(ratio-1)<5*se and err<.04
 return [N,r,profile,g,dt,v,ratio,se,np.mean(change[:M]**2)/v,err,*list(pred[-2:]/np.sqrt(v)),errH,errQ]

if __name__=='__main__':
 for r in [0,.001,.005,.01,.05,.1,.2,.24,-.1]:
  c=coefficient(r,64); c2=coefficient(r,128); assert abs(c-c2)<1e-10
  print('coefficient',r,c,c/coefficient(0,64),flush=True)
 assert abs((1-coefficient(.001,64)/coefficient(0,64))/.001**2-43.2)<.01
 for r in [0,.05,.1,.2]:
  for N in [127,255,511]:
   for T in [20,80]:
    if (r,N,T)!=(.2,511,80): print('grid',r,N,T,grid(N,r,T),flush=True)
 for N in [32,64]:
  A=np.ones(N)/N
  for r in [0,.01,.1]:
   z,d,D,m,B,pair=channels(N,r,A)
   for T in [10,40,160,640]:
    F=T*np.sinc(d*T/(2*pi)); v=(m*B*D*F)**2/2; p=v[pair].sum(); print('pair',N,r,T,N*v.sum()/T,N*p/T**2)
    if r: assert p<=np.sum((m*B)[pair]**2)/(2*r*r)+1e-10
 for N in [32,63]:
  for r in [0,.05,.2]:
   for profile in [0,2]:
    for g,dt in [(1e-4,.1),(5e-5,.05)]: print('ensemble',ensemble(N,r,profile,g,dt,M=96))
~~~

Physical discriminator: independently calibrate J and J2 using low-amplitude lattice dispersion, then measure ensemble C variance in small nonlinear shift regime. Dimensionless pair splitting time ~1/(|rD|) corresponds to physical time ~1/(|J2 D|). Compare finite even ring complementary-sector response (bounded at nonzero J2) with large-ring leading coefficient K(r). Actual device calibration, laboratory data, uniform nonlinear kinetic limits and independent audit absent. No substantial fundamental discovery or decisive broad falsification; no notification.

Manager handoff / RESUME HERE: SC73 constant is dispersion-dependent, although its ordered continuum temporal exponent survives small second-neighbour perturbation. Audit the unique-root coarea argument, multiplicities, even finite group and distinction between limits. Next examine the |r|=1/4 topology change and whether a second resonance sheet can create a singular physical susceptibility rather than an unsigned density singularity; compare exact observable weights and controls. Avoid treating geometry itself as arithmetic. No changes to other owners' files.