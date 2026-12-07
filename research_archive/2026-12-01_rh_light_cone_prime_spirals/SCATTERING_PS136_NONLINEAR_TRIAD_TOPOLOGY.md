# PS136 — local nonlinear triad spectroscopy resolves linear topology blindness
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped model theorem and local numerical test); P1/G1 OPEN. Manager audit requested. No priority or RH claim.

Continuity: read root AGENTS.md, docs/RESEARCH_STATE.md opening, research protocol, continuity protocol, BOARD.md opening and M148 tail (blob d120d99b), SCATTERING.md opening (9a87e999), entire PS135 (commit 9f89a952eda1a5c65309fc751422ae18929d560c). PS135 exact compressed linear scattering equivalence for matched ports on rook vs Shrikhande graphs. New delta: exact all-amplitude single-root nonlinear blindness under symmetric preparation, but a three-drive local nonlinear response detects a triple common-neighbor count hidden from the matched linear response. Different physical model: discrete oscillator core rather than PS135 continuous edges with leads. Historical full conversations, native log/CI and exhaustive archive search not recovered; no native gate/registry, board, or protected workflow edits. Separate RH physics lane per explicit user directive.

## Conservative model and scoped prediction
Let A,B be PS135 adjacency matrices on Z4²: rook (same row/column), Shrikhande (displacements ±(1,0),±(0,1),±(1,1)). Both satisfy M²=4I+2J, are 6-regular, spectrum 6,2,-2. In units with unit inertial mass, spring frequency 1, onsite cutoff m=1/2 and positive quartic coefficient beta=1, take
q''+Lq+q^{∘3}=f(t), L=(6+m²)I-M.
Undriven H=1/2||q'||²+1/2 q^T Lq+1/4 sum q_i⁴ is conserved, forced H'=q'·f. A dimensional realization has inertia M0, spring stiffness M0 omega_s², grounding stiffness M0 omega_c² and quartic force coefficient M0 omega_s²/Q0², time in omega_s^-1, displacement in Q0. Choosing omega_c/omega_s=1/2 is a model choice not a derived universal constant; beta=1 sets displacement units. No zeta or prime data, no fit. Stable coercive potential; driven periodic solution not necessarily the state reached from rest, no dissipation in model.

**Exact nonlinear single-root blindness**: split vertices into root r, its six neighbors N, nine nonneighbors U. Quotient adjacency counts by rows are (0,6,0), (1,2,3), (0,2,4) in both graphs (strong regularity). With drive supported at root and initial q,q' constant within each class, the class-constant subspace is invariant for any common locally Lipschitz on-site force function applied pointwise. Both graphs have identical reduced 3-variable equations, hence identical root trajectories throughout existence, even at arbitrary drive amplitude and with cubic or higher harmonics. This does not apply to symmetry-breaking initial conditions, edge nonlinearities, heterogeneous elements or multiple asymmetric drives. No single-root measurement of displacement or velocity with such preparation can recover the distinct K4 counts.

**Three-drive discrimination**: choose ordered triangles P_A=(0,1,2), P_B=(0,1,5) in lexicographic Z4² labels. Matched induced adjacency, but number of vertices adjacent to all three is 1 vs 0 (exact enumeration). Linear resolvent G_M(w)=(zI-M)^-1, z=6+m²-w², has form (zI+M)/(z²-4)+[1/(z-6)-(z+6)/(z²-4)]J/16, so all entries depend only on equality/adjacency and all matched port responses are identical at every non-pole frequency. Write g1(w),g0(w) for adjacent/nonadjacent entries. Drive f=eps cos(wt) sum_j a_j e_{p_j}; first-order displacement q=eps G(w) sum_j a_j e_{p_j} cos(wt). At third harmonic, leading cubic response at p1 is -eps³/4 times the p1 component of G(3w) applied to the elementwise cube of the first-order spatial amplitude. For w with no harmonic resonances, linear invertibility on periodic functions and local implicit function theorem justify expansion near zero forcing (inverse gains two derivatives asymptotically; cubic analytic in e.g. periodic H²). The three-input mixed coefficient, isolated by averaging eight sign choices with sign-product weighting and dividing by eps³ a1 a2 a3, is
C_M(w)=-(3/2) sum_i G_M(3w)_{p1,i} G_M(w)_{i,p1}G_M(w)_{i,p2}G_M(w)_{i,p3}.
Factor 6 from mixed cube, 1/4 from cos³. Terms i in the triangle are identical. Outside the triangle each factor depends only on the three binary adjacency indicators b_j. For each single indicator and pair, counts over outside vertices agree by degree/common-neighbor identities and matched triangle. Thus the only surviving term in the graph difference is the multilinear b1 b2 b3 coefficient times difference of triple common-neighbor counts (1). Exactly
C_A-C_B=-(3/2)[g1(3w)g1(w)-g0(3w)g0(w)] [g1(w)-g0(w)]².
This is strictly negative for 0<w<m/3 because z>6 for both frequencies, the resolvent entries are positive (Neumann series), and adjacent minus nonadjacent is 1/(z²-4)>0. The leading coefficient of the phase-cycled response is independent of drive weight profile after product normalization, not evidence of golden selection. Physical bench: match springs and masses, independently calibrate onsite quartic force, drive the three triangle vertices at a common subcutoff frequency with eight 0/pi phase combinations; measure cosine component of third harmonic at the first vertex, average with sign product. Compare root-only drive as exact negative control. The normalized contrast is small relative to total mixed response (order 10^-4), so precise matching/calibration is needed. Predict cubic scaling as drive amplitude tends to zero. Do not infer prime structure from triangle counts or identify this discrete cutoff with a hyperbolic resonance theorem.

## Executed numerical experiment
Local container Python NumPy /tmp/ps136.py, OPENBLAS_NUM_THREADS=1, exit 0 on first run. Exact adjacency and triangle common-neighbor assertions. Four analytic evaluations (including zero frequency static coefficient as algebraic continuation, not a physical third harmonic there) agree with difference formula within 1e-10 relative. Periodic nonlinear Fourier collocation fixed point using full q³, 1152 solves = 2 graph cores × 8 sign combinations × 2 resolutions × 3 frequencies × 4 amplitude profiles × 3 drive amplitudes. N=64,128 temporal samples, w=.06,.09,.12, eps=.002,.004,.008. Equal-norm uniform, square-root power, golden-ratio and one seeded irregular drive-weight profile controls; no variation of core geometry or onsite potential. All assertions passed. Max full collocation ODE residual 1.734723475976807e-16, sampled energy-work balance discrepancy 5.200782296141404e-19, max refinement discrepancy of normalized contrast 6.0423888115224145e-12, max relative finite-amplitude departure from cubic prediction 0.000470724887515 (0.0471%). Predicted contrasts at .06,.09,.12 respectively -1.845301334656099e-5, -2.1129859881714688e-5, -2.7566951260082752e-5. At .12, N=128, power weights, eps=.002 numerical -2.756613886764625e-5, eps=.008 -2.755397481005173e-5. Frequencies, amplitudes, profiles and model choices investigator-selected. Only periodic collocation, no initial-value stability analysis, no actual physical measurements, no continuum or interval certification, no independent replay/CI. Balance is sampled spectral differentiation, not independent time integration. No measured prime-log modes and no decisive falsification of broader RH-as-physics hypothesis. Not a substantial arithmetic-specific discovery.

Manager: audit quotient invariance, mixed coefficient and physical distinction between selected periodic solution and causal drive from rest. RESUME HERE: test whether a causal adiabatic drive can recover this weak nonlinear contrast without fine-tuned initial state, quantify symmetry-breaking disorder floor versus triangle contrast, preserve identical linear calibration. No schedule changes.

## Executed reproduction (same computation, compact formatting)
~~~python
import numpy as np
from itertools import product
V=list(product(range(4),repeat=2)); n=len(V)
D={(1,0),(3,0),(0,1),(0,3),(1,1),(3,3)}
A=np.array([[int(i!=j and (x==a or y==b)) for j,(a,b) in enumerate(V)] for i,(x,y) in enumerate(V)])
B=np.array([[int(((a-x)%4,(b-y)%4) in D) for a,b in V] for x,y in V])
P=[(0,1,2),(0,1,5)]; I=np.eye(n); J=np.ones((n,n)); m=.5
for M,p in zip([A,B],P):
 assert np.array_equal(M@M,4*I+2*J) and np.all(M[np.ix_(p,p)]==1-np.eye(3))
print('common neighbors',[np.prod(M[:,p],axis=1).sum() for M,p in zip([A,B],P)])
assert [np.prod(M[:,p],axis=1).sum() for M,p in zip([A,B],P)]==[1,0]
def G(M,w):return np.linalg.inv((6+m*m-w*w)*I-M)
def coeff(M,p,w):
 g=G(M,w); h=G(M,3*w);return -1.5*np.dot(h[p[0],:],np.prod(g[:,p],axis=1))
def formula(w):
 g=G(A,w); h=G(A,3*w);return -1.5*(h[0,1]*g[0,1]-h[0,5]*g[0,5])*(g[0,1]-g[0,5])**2
for w in [0,.06,.09,.12]:
 a,b=[coeff(M,p,w) for M,p in zip([A,B],P)]; d=formula(w)
 print('analytic',w,a,b,a-b,d); assert abs((a-b)/d-1)<1e-10
def solve(M,p,w,eps,weights,N,sgn):
 theta=2*np.pi*np.arange(N)/N; freq=np.fft.rfftfreq(N,1/N)*w
 L=(6+m*m)*I-M; Gs=np.linalg.inv(L[None,:,:]-freq[:,None,None]**2*I[None,:,:]); f=np.zeros(n);f[list(p)]=eps*weights*np.array(sgn)
 F=np.fft.rfft(np.cos(theta)[:,None]*f[None,:],axis=0)
 q0=np.fft.irfft(np.einsum('kij,kj->ki',Gs,F),n=N,axis=0); q=q0.copy()
 for k in range(100):
  new=np.fft.irfft(np.einsum('kij,kj->ki',Gs,F-np.fft.rfft(q**3,axis=0)),n=N,axis=0)
  if np.max(abs(new-q))<2e-15:q=new;break
  q=new
 else:raise RuntimeError('no convergence')
 Q=np.fft.rfft(q,axis=0); dd=np.fft.irfft(-freq[:,None]**2*Q,n=N,axis=0); v=np.fft.irfft(1j*freq[:,None]*Q,n=N,axis=0)
 residual=np.max(abs(dd+q@L+q**3-np.cos(theta)[:,None]*f[None,:]));assert residual<2e-11
 E=.5*np.sum(v*v+q*(q@L),axis=1)+.25*np.sum(q**4,axis=1)
 workrate=np.sum(v*np.cos(theta)[:,None]*f[None,:],axis=1)
 dE=np.fft.irfft(1j*freq*np.fft.rfft(E),n=N)
 bal=np.max(abs(dE-workrate));assert bal<1e-11
 return 2*Q[3,p[0]].real/N,residual,bal
rng=np.random.default_rng(136);phi=(1+np.sqrt(5))/2
weights=[np.ones(3),np.sqrt(np.arange(1,4)),phi**(np.arange(3)/2),rng.uniform(.5,1.5,3)];weights=[a/np.linalg.norm(a)*np.sqrt(3) for a in weights]
mxres=mxbal=0; records={}
for N in [64,128]:
 for w in [.06,.09,.12]:
  pred=formula(w)
  for ix,wt in enumerate(weights):
   for eps in [.002,.004,.008]:
    cs=[]
    for M,p in zip([A,B],P):
     s=0
     for signs in product([-1,1],repeat=3):
      y,r,b=solve(M,p,w,eps,wt,N,signs);s+=np.prod(signs)*y/8;mxres=max(mxres,r);mxbal=max(mxbal,b)
     cs.append(s/(eps**3*np.prod(wt)))
    delta=cs[0]-cs[1];err=abs(delta/pred-1); records[N,w,ix,eps]=delta
    print('run',N,w,ix,eps,delta,pred,err)
    assert err<.03
maxref=max(abs(records[64,*k[1:]]-v) for k,v in records.items() if k[0]==128)
print('max residual, power balance, refinement',mxres,mxbal,maxref,'solves',len(records)*16)
assert maxref<1e-8
~~~
