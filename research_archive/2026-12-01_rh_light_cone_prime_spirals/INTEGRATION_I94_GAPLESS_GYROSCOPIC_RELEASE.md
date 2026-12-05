# P-I94 — native zero-frequency threshold, gyroscopic release versus balanced-contact trapping
2026-12-05. WORK IN PROGRESS / NOT independently audited; proposed internally exact model results, physical identification pending. P1/G1 remain OPEN.

Preflight: AGENTS a45bff80c17a9ffcfe344ffd61366806e726226d, RESEARCH_STATE 91e1c96fdf5cc470174397d83fde377bc05685fd, RESEARCH_LOG 4fccb5959a7b8a8a482b6f90877883780556aa2b, RESEARCH_PROTOCOL ca67d897ba247a6bac1d0f7bc5ff37bb3bf2e461, CONTINUITY_PROTOCOL 61459cfddab270c187cf628ed60b84749d290a0c, OBLIGATIONS f1b44be5ee2c7b0fa229a4c16d5741637a84dc4b, BOARD 4f694501061a03864ba5fc0dfe5b6f0659567373 (M94 accepts I93 scoped local-defect result), I93 2de83ae2d30953300e04a7e615e34a42efe108bd and canonical manuscript fetched. Root CI summary 873ea0325306321478101fef4e856ae2fe3a9db5 reports PASS for unrelated 486434f, run 47542431897; not a replay of this work. Project-specific AGENTS.md absent (404); root rules and user redirection followed. Prior I91/I92 positive gap, I93 ground/bond defect and manager M93 phase-libration obstruction distinguish this zero-frequency problem. Board search for gapless, Goldstone, zero-sum contact checked summaries; earlier X11 gapless compensation and Z15 local displacement response are different questions. Full archive/history and all specialists' auxiliary notes not exhaustively retrieved; no literature novelty asserted. No changes to Cathedral gates, queues, registry or workflows.

## New physical hypothesis and model
A free inertial source and an ungrounded acoustic rail have a shared zero bare frequency without matched onsite springs or fitted material ratios. The rail has uniform positive mass m and bond stiffness k; the free source mass can be independent. Mass-normalize velocities and energy coordinates; dimensionless time t = sqrt(k/m) times physical time, lattice speed in physical units a_lattice sqrt(k/m). Dimensionless gyroscopic coefficient g is the mass-normalized physical velocity-coupling rate divided by sqrt(k/m). The source and rail displacements have no restoring force under independent uniform shifts. A fixed finite contact vector a, chosen independently of arithmetic, couples source and rail velocities antisymmetrically. This is an idealized static gyroscopic bias; conservation of energy does not entail conservation of ordinary mechanical momentum. No claim of isolated microscopic realization without bias.

Use source velocity v0, rail velocity v in l2(Z), and bond extension r in l2(Z). Bq at n is q_(n+1)-q_n. Dynamics:
  v0' = -g a^T v,
  v' = g a v0 - B^T r,
  r' = B v.
Energy H=(v0²+||v||²+||r||²)/2 is positive in physical energy variables and exactly conserved, since generator M is bounded real skew-adjoint. Initial v0=1, v=r=0. The physical displacement zero modes are not added to the energy space. The independently selected bare zero edge is symmetry protected; changing source mass or positive rail stiffness does not open a gap. Conversely, a finite positive bare frequency of a fixed-stiffness isolated source cannot be pinned to an independently variable rail edge against unrestricted source mass rescaling: all its bare squared frequencies scale as 1/m_source. That is a scoped obstruction, not a no-go for shared material or coupled symmetry mechanisms.

## Candidate exact theorem
Let A=sum a_n. The source spectral measure of self-adjoint iM is a symmetric probability with transform m(w)=<e0,(w-iM)^(-1)e0> for Im w>0. Eliminating rail velocities and strains gives
  m(w)=1/[w(1-g² Q(w²))],
  Q(z)=a^T(z-L)^(-1)a, L=B^T B.
The uniform infinite rail Green function is G_nm(z)=R(z)^|n-m|/S(z), S(z)=sqrt(z)sqrt(z-4), R=(2-z+S)/2, analytic off [0,4] with S~z at infinity and |R|<1. In the upper w half-plane, Q(w²)=-i A²/(2w)+O(1) as w tends to zero non-tangentially; this follows from S(w²)=2 i w+O(w³) and R=1+O(w). Square-root branches are the analytic off-cut convention above (principal product works on both sides of the cut). For A !=0 define Gamma=g² A²/2. Then
  Gamma m(Gamma u) -> 1/(u+i), Im u>0.
The limiting Stieltjes transform has unit mass, the standard Cauchy probability density 1/[pi(1+x²)]. Positive-measure continuity theorem therefore implies weak convergence of signed frequency w/Gamma. Fourier characteristic functions converge uniformly on compact scaled times s=Gamma t to exp(-|s|); initial physical source velocity equals that characteristic function (symmetry makes it real). Hence the normalized source energy at fixed scaled s tends to exp(-2|s|), independently of contact details at fixed A. No claim of exact exponential decay at finite g or all late times. Squared frequency E/Gamma² has limiting density 1/[pi sqrt(x)(1+x)], x>0, from folding. Thus a g^4 squared-frequency scale can arise from gapless radiation without any nonzero threshold tuning, but there is no 1/3 versus 2/3 split or arithmetic specificity. Units: physical Gamma is sqrt(k/m) times dimensionless Gamma; conversion from source velocity rate to squared frequency is not a new exponent of time decay.

For A=0, let c_n=sum_(j<=n) a_j, compact support. Then B^T c=-a, so (v0,v,r)=(1,0,-g c) is an exact stationary energy vector. Any zero energy-generator eigenvector has Bv=0 and hence v=0 in l2; B^T r=g a v0, whose l2 solution is unique. Thus the zero atom of the prepared source has weight W=1/(1+g²||c||²); if A!=0 no l2 solution and no zero atom. In the balanced case, spectral positivity gives |v0(t)-W|<=1-W for all t, and at least W of the total initial energy is in the stationary vector (static strain plus source velocity, not all in source). Exact signed contact sum controls the qualitative difference. No assertion of absence of remote finite-g bound states for unbalanced contact; no scattering theorem or total outgoing exterior energy is claimed in this gapless energy formulation. Finite simulation measures source energy and total energy, not asymptotic flux.

## Executed numerical certificate
Local OPENBLAS_NUM_THREADS=1 python /tmp/i94.py exit 0. Four profiles (uniform, inverse power, golden, seeded random) normalized to A=1, three g values, four complex points = 48 transform comparisons. Largest finest g=.075 error .00125198919405, coarse .3 error .0206306651088. Eight unbalanced and four balanced finite open-rail time trajectories, N=1601, 121 samples each; maximum total energy discrepancy across all trajectories 3.88578058619e-15. Unbalanced maximum source-amplitude discrepancy from exp(-s) .0487291778262 at g=.3; at g=.15 maximum .0132160942927. Maximum terminal source-energy fraction at s=6 was 5.40523529339e-6, compared with exp(-12)=6.14421235333e-6. Balanced stationary weights .971326443391–.977995110024; max exact stationary overlap drift 1.99840144433e-15, all bounded-amplitude assertions passed. No assertion failures. Longest time 533.33 lattice units vs distance 800 to ends; no exact finite-speed claim for discrete wave tails and no chain-length convergence or independent CI replay. No measured exterior flux. Golden geometry gave no exceptional behavior.

Exact replay:
~~~python
import numpy as np
from scipy.sparse import diags,bmat,csr_matrix
from scipy.sparse.linalg import expm_multiply
rng=np.random.default_rng(941205)
phi=(1+np.sqrt(5))/2
profiles=[np.ones(4),1/np.arange(1,5),phi**-np.arange(4),rng.uniform(.2,2,4)]
profiles=[a/a.sum() for a in profiles]
def Q(w,a):
 z=w*w;s=np.sqrt(z)*np.sqrt(z-4);r=(2-z+s)/2
 return a@(r**abs(np.arange(len(a))[:,None]-np.arange(len(a))[None,:]))@a/s
errs=[]
for a in profiles:
 for g in [.3,.15,.075]:
  G=g*g/2
  err=max(abs(G/(G*w*(1-g*g*Q(G*w,a)))-1/(w+1j)) for w in [1j,.5+.4j,2+.3j,-1+.7j])
  errs.append(err);print('resolvent',g,err)
  if g==.075: assert err<.015
def run(a,g,T,N=1601):
 n=len(a);j=N//2;av=np.zeros(N);av[j:j+n]=a
 B=diags([-np.ones(N-1),np.ones(N-1)],[0,1],shape=(N-1,N),format='csr')
 C=csr_matrix(g*av.reshape(1,-1));Z=csr_matrix((1,N-1))
 M=bmat([[csr_matrix((1,1)),-C,Z],[C.T,None,-B.T],[Z.T,B,None]],format='csr')
 assert (M+M.T).nnz==0
 y=np.zeros(2*N);y[0]=1
 Y=expm_multiply(M,y,start=0,stop=T,num=121,traceA=0)
 err=max(abs(np.sum(Y*Y,axis=1)-1));assert err<1e-10
 return Y,err
rows=[]
for i,a in enumerate(profiles):
 for g in [.3,.15]:
  G=g*g/2;T=6/G;Y,e=run(a,g,T)
  d=max(abs(Y[:,0]-np.exp(-np.linspace(0,6,121))))
  tail=Y[-1,0]**2;rows.append((d,e,tail));print('time',i,g,d,e,tail)
  assert d<.15 and tail<.001
for i,a in enumerate(profiles):
 b=np.diff(np.r_[0,a,0]);g=.3;Y,e=run(b,g,200)
 norm=1+g*g*np.sum(np.cumsum(b)[:-1]**2);W=1/norm
 j=1601//2;z=np.zeros(3202);z[0]=1;z[1602+j:1602+j+len(b)-1]=-g*np.cumsum(b)[:-1]
 drift=max(abs(Y@z-1));assert drift<1e-10
 assert max(abs(Y[:,0]-W)) <=1-W+1e-10
 print('balanced',i,W,Y[-1,0],drift,e)
print('max time error, energy residual, tail',np.max(rows,axis=0))
~~~

## Falsifiable physical discriminator
Use an ungrounded moving mass and an acoustic rail with independently calibrated m,k and velocity coupler. Change source mass without introducing a restoring spring, mass-normalize the coupling; independently measure A. Under unbalanced contact the scaled source velocity should approach exp(-Gamma t) for decreasing coupling on fixed scaled times. For a signed balanced contact, measure static rail strain and persistent source velocity, including its stationary energy projection W. Controls: different contact geometries as above, equal/opposite signed contacts, positive grounding as a distinct symmetry-breaking control (not executed here). Measure both velocities and strains, not just phase. Practical blockers: finite travel range of free source, parasitic grounding/loss, gyro bias and momentum transfer, reflections and imperfect signed cancellation. No lab demonstration. This generic hydrodynamic threshold does not generate prime-log spacings, zeta modes or RH critical-line behavior.

RESUME HERE: manager audit requested of gapless energy Hilbert space, resolvent branch, Stieltjes weak limit and balanced stationary vector. Next obligation: determine whether this genuinely gapless release can transfer energy through independently generated multiple acoustic channels or scale-dependent local geometry without externally assigning frequencies; test joint channel flux, compare ordinary impedance and random controls. Do not repeat stationary detuning sweep. Only audited I93 promoted to manuscript. No physical gate closed, no schedule or previous evidence changed. No substantial fundamental physical discovery or decisive broad falsification; no user-facing notification.
