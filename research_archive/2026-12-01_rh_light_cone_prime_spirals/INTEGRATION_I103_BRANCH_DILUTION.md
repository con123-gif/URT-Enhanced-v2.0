# P-I103 — local branching versus arithmetic threshold (2026-12-06)
WORK IN PROGRESS / NOT VERIFIED. P1/G1 OPEN.
Preflight: AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd; BOARD M103 audits I102 (blob b7ef87819532e116082f59f23d6b7fd0bc4d147c, checkpoint 87072551e8da1fa1321188ffc4b137123a82d142); MANUSCRIPT 913a85f2936d331c0646b194c3b6f0a22f07a0ec; OBLIGATIONS f1b44be5. Unrelated Cathedral CI 47592829156, 01:42:39Z, PASS, gates open, not this model's certificate. Manuscript search for tree/branch/hierarchy/radial found prior continuum radial conjugations and imposed geometry; M101 fixed stubs and M103 resource sphere distinct. Full historical conversations and auxiliary records not exhaustively recovered. Retire paired parity per manager.
Task: identical local masses/springs on a regular rooted branching tree, radial impulse and independently derived shell flux. Compare unbranched, polynomial cross-section, random positive expansion and golden effective-area controls. Derive what exponential multiplicity can and cannot select, no zeta or prime inputs. Investigate exact spectral gap and amplitude dilution rather than assuming correspondence to RH. Local topology chosen, not dynamically generated. Effective noninteger shell areas are waveguide controls, not literal trees.
RESUME HERE: derive mass-normalized shell operator and energy flux; execute finite impulse propagation and spectral controls, then integrate only audited I102 in canonical manuscript. No edits to board, gates, old workflows or schedules.

## Executed candidate result — multiplicity gives a half exponent but no critical spectral line
Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact scoped model and author-executed certificate; pending manager audit. No literature novelty claim.

Consider a regular rooted b-ary tree, each node unit mass and each edge unit spring (dimensional units m,K, displacement ell, time sqrt(m/K), energy K ell²). Identical local couplings, fixed topology, free ends. Radial initial root velocity one and all other positions and velocities zero preserve permutation symmetry by uniqueness. Shell j contains A_j=b^j nodes. The exact radial Hamiltonian H=sum_j A_j u_j'^2/2+sum_j A_(j+1)(u_(j+1)-u_j)^2/2. General positive area ratios b_j=A_(j+1)/A_j define an effective lumped waveguide (not a literal tree unless branching integers). Normalize A_0=1. Canonical mass normalization q_j=sqrt(A_j)u_j gives H=(sum q_j'^2+sum (q_(j+1)-sqrt(b_j)q_j)^2)/2. The stiffness is positive semidefinite, with diagonal b_0 at root, 1+b_j in interior and 1 at last shell, offdiagonal -sqrt(b_j). With S_j=q_(j+1)-sqrt(b_j)q_j, local shell energy e_j=q_j'^2/2+(S_(j-1)^2+S_j²)/4 (missing bonds omitted); outward power J_j=-S_j(q_(j+1)'+sqrt(b_j)q_j')/2. Direct differentiation gives e_j'=J_(j-1)-J_j, hence integrated flux equals increase of energy beyond cut. This is actual mechanical current and not a velocity periodogram.

For b constant >=1 on the half-line, the bulk operator is constant Jacobi with lambda(k)=b+1-2sqrt(b)cos k. The root diagonal differs by -1 from bulk. For z off the band, the decaying root solution r satisfies z=b+1-sqrt(b)(r+r^-1), root boundary z=b-sqrt(b)r, hence r=sqrt(b), impossible for |r|<1 when b>=1. At b=1 r=1 is threshold, not square summable. No root bound eigenstate. The constant-coefficient tail Weyl function m(z) for (z-L)^-1 solves m=1/(z-b-1-b m), with branch m~1/z. Root resolvent g=1/(z-b-b m) then has absolutely continuous spectral density dmu/dlambda=sqrt(4b-(lambda-b-1)^2)/(2pi lambda) on [(sqrt(b)-1)^2,(sqrt(b)+1)^2], zero elsewhere; at b=1 integrable lower endpoint singularity. No additional singular part because explicit resolvent is analytic off band and has only integrable endpoint singularities. Root impulse's energy fractions in spectral windows equal this measure, since initial q=0 and q'=e_0. Its moments m1=b, m2=b²+b, m3=b³+3b²+b (direct tridiagonal multiplication). Finite free-end zero mode q proportional sqrt(A_j) has root spectral mass 1/sum A_j, not an infinite-tree eigenmode.

Exact per-site amplitude normalization u_j=A_j^-1/2 q_j; |q_j'|<=sqrt(2H), so |u_j'|<=sqrt(2H) exp(-T_j/2), T_j=log A_j. Same bound for displacement on the infinite regular b>1 radial system using gap and H. Per-node local energy e_j/A_j<=H exp(-T_j); local shell energy need not be constant in time or j. Therefore a half exponent in logarithmic volume is a generic kinematic consequence of quadratic energy and multiplicity, with spectral band edge depending on b, not a selected arithmetic threshold. For polynomial A_j the same half exponent in log A_j produces algebraic spatial dilution. In the full tree, the bounds are on shell RMS for nonsymmetric initial data, not individual site maxima. The eigenfrequency formula is for radial sector only. The model supplies no prime logs, zeta amplitudes, or critical-line frequency prediction. Physical discrimination: prepare a root impulse on matched elastic branching networks, measure average velocity/energy per shell and net bond current, calibrate single mass and spring; change branch factor and compare frequency gap and shell RMS dilution. Noninteger effective areas compare variable-section elastic guides only in the lumped approximation. A fixed local branch rule generates multiplicity, not spontaneous topology selection.

## Numerical certificate
Executed SciPy/NumPy in container, exact finite normal-mode evolution with 18 eigendecompositions/propagation calculations: six profiles, N=161/T=90/time sampling .05, same N sampling .025, and N=241 sampling .05. Root impulse H=.5. Control b=1,2,3,phi, power A_j=(j+1)^2, random b_j=exp(log2+Uniform(-.45,.45)) seed 10301. No fitted constants; chosen geometry and random distribution are controls. Finite energy beyond cuts j=5,15,30,45 divided by H:
line [.99987395,.99758163,.98202437,.93752652]
binary [.99987396,.99749082,.98140577,.93962451]
ternary [.99987241,.99751596,.98159427,.93706822]
golden [.99987543,.99746406,.98132858,.93778579]
power [.52318523,.50143412,.45144879,.37422339]
random [.83334307,.73562424,.51247659,.31955258].
Max primary energy relative discrepancy 2.51e-14; max primary independent integrated flux vs exterior energy discrepancy 6.85e-6 relative to H. Max final exterior fraction difference under isolated size refinement 1.40e-14; changing sampling step leaves endpoint exact-modal values unchanged (not a time integrator convergence test). Constant b root spectral moments and total weight agree with analytic density quadrature within 1e-7. Max finite out-of-band root weight 7.11e-34 among expanding constant ratios at N=161. All assertions passed. No failed run. Golden ratio not distinguished in outward energy. Power and random have less finite-time escape, not a proven localization result. No experimentally measured frequency-resolved transport, physical realization, autonomous topology, long-time asymptotic, independently replayed CI, or complete historical recovery. This is ordinary conservative branching-wave physics, not substantial fundamental discovery or decisive falsification of broader hypothesis. No notification.

Replay (executed):
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import trapezoid,quad
phi=(1+np.sqrt(5))/2
rng=np.random.default_rng(10301)
random_ratios=np.exp(np.log(2)+rng.uniform(-.45,.45,320))
def ratios(kind,N):
 j=np.arange(N-1)
 return {'line':np.ones(N-1),'binary':np.full(N-1,2.),'ternary':np.full(N-1,3.),'golden':np.full(N-1,phi),'power':((j+2)/(j+1))**2,'random':random_ratios[:N-1]}[kind]
def run(kind,N=161,dt=.05,T=90):
 b=ratios(kind,N);a=np.r_[0,np.cumsum(np.log(b))];diag=np.r_[b,0.]+np.r_[0.,np.ones(N-1)];off=-np.sqrt(b)
 l,V=eigh_tridiagonal(diag,off,lapack_driver='stev');assert l[0]>-1e-12
 w=np.sqrt(np.maximum(l,0));weight=V[0]**2;assert abs(weight.sum()-1)<1e-12
 ts=np.linspace(0,T,round(T/dt)+1);phase=w[:,None]*ts; q=V@(V[0,:,None]*ts*np.sinc(phase/np.pi));v=V@(V[0,:,None]*np.cos(phase));strain=q[1:]-np.sqrt(b)[:,None]*q[:-1];bond=.5*strain**2;en=.5*v*v;en[:-1]+=.5*bond;en[1:]+=.5*bond
 flux=-.5*strain*(v[1:]+np.sqrt(b)[:,None]*v[:-1]);E=en.sum(0);error=max(abs(E/.5-1));js=np.array([5,15,30,45]);ex=en[js[0]+1:].sum(0);errs=[];values=[]
 for j in js:
  outside=en[j+1:].sum(0);f=trapezoid(flux[j],ts);errs.append(abs(f-outside[-1])/.5);values.append(outside[-1]/.5)
 assert error<2e-12 and max(errs)<.001
 moments=[np.sum(weight*l**k) for k in [1,2,3]]
 if kind in ('line','binary','ternary','golden'):
  B=b[0];lo=(np.sqrt(B)-1)**2;hi=(np.sqrt(B)+1)**2
  leak=weight[(l<lo-1e-9)|(l>hi+1e-9)].sum();assert leak<1e-10
  den=lambda z: np.sqrt(max(0,4*B-(B+1-z)**2))/(2*np.pi*z)
  exact=[quad(lambda z:den(z)*z**k,lo,hi,epsabs=1e-10)[0] for k in [0,1,2,3]]
  assert np.max(abs(np.r_[1,moments]-exact))<1e-7
 else:leak=np.nan
 return np.array(values),error,max(errs),moments,leak, np.array([np.max(en[j]) for j in js]),a[js]
for kind in ('line','binary','ternary','golden','power','random'):
 r=run(kind);r2=run(kind,161,.025);r3=run(kind,241,.05)
 print(kind,'flux',r[0],'energyerr',r[1],'fluxerr',r[2],'moments',r[3],'leak',r[4],'shellmax',r[5],'logA',r[6],'ref step',max(abs(r[0]-r2[0])),'ref size',max(abs(r[0]-r3[0])),flush=True)
 assert max(abs(r[0]-r2[0]))<1e-10 and max(abs(r[0]-r3[0]))<1e-8
~~~

RESUME HERE: request manager audit of root resolvent, no point spectrum, shell flux, per-site versus RMS bound. Retire fixed branching as a candidate arithmetic selector unless an independent topology evolution mechanism gives discriminating observable. Next distinct integration question: can independently mobile junction geometry create branch proliferation under finite conserved energy, with a measured energetic cost per new active branch? No duplication of manager's fixed-resource redistribution and local intermode exchange. P1/G1 OPEN.
