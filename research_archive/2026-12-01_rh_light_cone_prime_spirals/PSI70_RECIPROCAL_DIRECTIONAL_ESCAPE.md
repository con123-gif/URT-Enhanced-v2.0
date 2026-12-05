# PSI70 — frequency-dependent reciprocal escape: two detuning axes and a directional near-null

2026-12-05. Spiral Interactions / manager handoff. Preflight: root AGENTS, state, log, protocol, continuity read on newtons-cathedral; dedicated AGENTS absent (404). BOARD acc7b80d977c2112efd46e43a0869478be0d9b5e (M81 tail), SPIRAL_INTERACTIONS 63cdcb79adaff0e73b99febd50ea8b2024083f55; exact PSI69 commit 0feeff409a178f5185f3f205d13dfc3f1fe3e617 read. PSI69 held detuning fixed per realization; here the lead is a dynamic reciprocal Hamiltonian, its escape and phase frequency-dependent. Board PCT49 already has necessary nodal condition for on-band bound states; M81 has mass-defect reflection; PSI63 nonlinear directional source conversion. This is a linear two-axis escape expansion and directional pole comparison, not a new claim of BIC existence or directional interference generally. Existing BIC background: Friedrich & Wintgen, Interfering resonances and bound states in the continuum, https://portal.fis.tum.de/en/publications/interfering-resonances-and-bound-states-in-the-continuum/ ; Longhi, https://arxiv.org/abs/2107.01603 (abstract/search excerpts). Not a priority claim. Auxiliary peer records and full early transcripts not exhaustively recovered. User's separate-project directive supersedes native Cathedral queue and registry edits. No old files, workflows, physical gates or schedules changed.

## Autonomous wave model and exact escape calculation

A linear coupled-mode lattice (or tight-binding one-particle Hamiltonian) with infinite chain hopping -J, two independent side resonators at sites 0,L (L integer >=2), real coupling gJ to each, side frequencies omega_c + J(e0+d+e) and omega_c + J(e0+d-e). J is an angular frequency, time unit 1/J, all energies/frequencies below in J units relative to omega_c. Set omega_c=5J in the executed finite model. Complex amplitudes evolve i dot a=H a with H real symmetric; conserved action N=a*a and physical Hamiltonian energy proportional to a*H a for the coupled-mode model. This is an ideal first-order linear wave model, not exact broadband Maxwell or Newtonian elasticity. In quantum interpretation H in angular-frequency units, physical energy multiplied by hbar. Carrier shift makes H positive in tested cases; no zeta or primes enter. Time is physical evolution time, not log n. Fixed independently measured geometry and material frequencies are not universal constants.

Chain dispersion z=-2 cos k, 0<k<pi, outgoing resolvent G_j=e^(ik|j|)/(2 i sin k), checked by the recurrence (z-H_chain)G=delta. Pick k0=m pi/L, 1<=m<L, e0=-2cos k0 and eta=-(-1)^m. At d=e=0 there is an exact compact eigenstate: u_j=A sin(k0 j) for 1<=j<L, zero elsewhere including endpoints, side amplitudes b0=A sin(k0)/g, bL=eta b0. Endpoint chain forces cancel, side eigen-equations hold at the measured common frequency. This is a constructed baseline BIC, not spontaneous frequency selection.

For outgoing continuation at complex k near k0, eliminate chain to obtain parity inverse responses
 F_D=z-e0-d-g² G_0(1+eta exp(ikL)),
 F_B=z-e0-d-g² G_0(1-eta exp(ikL)).
The side parity vectors are (1,eta)/sqrt(2) and (1,-eta)/sqrt(2). Differential detuning e mixes these vectors; exact pole condition near the BIC is F_D-e²/F_B=0 because F_B(k0,0)=i g²/s !=0, s=sin k0>0. Let x=k-k0, a=2s+g² L/(2s)>0, b=g² L²/(4s). The expansion is
 F_D=a x-d+(c+i b)x²+O(x³), c real,
 -e²/F_B=+i e² s/g² + O(e²(|x|+|d|)).
By analytic implicit function theorem there is a unique nearby pole branch. Its first order x=d/a is real; second order Im x=-(b d²/a² + e² s/g²)/a. Thus the dimensionless action linewidth Gamma=-2 Im z has the strictly positive quadratic form
 Gamma = (g² L²/a³)d² + (4 s²/(a g²))e² + O((|d|+|e|)^3).
No signed combination of the two real detunings cancels total leakage to this order. Physical linewidth is J Gamma. This is an outgoing resonance pole, not a complex eigenvalue of the full self-adjoint Hamiltonian and not an exact all-time exponential decay theorem. Band edges, out-of-band states and transients can alter long-time survival.

## Independent outgoing directional prediction

For a pole vector normalize its dark component to 1; bright component B=e/F_B=-i e s/g²+O(e(|d|+|e|)). Amplitudes on the left and right leads referenced to sites 0,L respectively are proportional to
 l=1+p+(1-p)B, r=eta[1+p-(1-p)B], p=eta exp(ikL).
Therefore to first order l=-i(L d/a+2s e/g²), r=-i eta(L d/a-2s e/g²), common factors omitted. The signed interference transfers escape from one direction into the other without eliminating total escape. With d=h and e=q g²L h/(2s a), the right fraction of squared pole outgoing coefficients tends to (1-q)²/[2(1+q²)] as h->0. At q=1 it is O(h²); reversing e swaps the directions exactly by reflection. This ratio is at equal reference points, not a normalized flux of an exponentially growing outgoing complex-k pole; for narrow linewidth it predicts the leading directional radiation near the carrier in the common leads. Finite-time measured escaped action is a separate test. Exact unilateral vanishing at a nonreal pole is impossible: if one coefficient is zero then the associated chain contact amplitude is zero, so its side equation forces its side amplitude to vanish (nonreal z and real side frequency); the other side amplitude must then also vanish by the outgoing cancellation equation. The leading directional cancellation cannot be promoted to a second exact BIC.

## Local execution, controls and physical scope

Local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1. Eight independent geometry/coupling cases: golden g=1/phi, generic g=2^(-.8), two deterministic references, four seeded random controls. 160 pole roots for five detuning directions at four amplitudes; 160 additional direction roots at five independently chosen q per geometry and four amplitudes. Max relative quadratic linewidth discrepancy at h=.0005: .0003630501816820342. Max directional fraction error at h=.0005: 2.648786708833728e-5. Max residual fraction in suppressed direction for q=1 at h=.004,.002,.001,.0005: 2.212446847391871e-5,5.52808086533355e-6,1.3816847030898538e-6,3.4538198472516326e-7 (quadratic suppression). All programmed checks passed.

Five independent full unitary finite-chain propagations, L=7,m=3,g=.5, 560 sites of lead on each side, 201 samples through t=200. Initial compact BIC vector prepared at baseline then released at fixed detuned Hamiltonian (preparation quench external work is not counted as spontaneous dynamics; energy conserved after preparation). Outgoing action sums over both leads, internal action includes side resonators and 0..L. At zero detuning escaped action <1e-28. At (d,e)=(.12,0), left/right .390585101548/.390585101548, internal .218829796904. At (0,.04), left/right .406416162241/.406405535160, internal .187178302599. At (.12,.04), left/right .938460115276/.0154224367882 (ratio ~60.85), internal .0461174479353; e sign reversed swaps exactly within precision. The exact near pole linewidths for the four nonzero cases were .00766662206321,.00860213558410,.0156410106856,.0156410106856. Measured slopes of log internal action on [40,120] .00766617354759,.00860211779920,.01563967562709,.01563967562709; maximum relative discrepancy 8.54e-5. Slope is a measurement diagnostic, not a fitted parameter of the theoretical prediction. Max norm residual 1.18e-14, max Hamiltonian energy residual 5.33e-14, outer five lead sites below 1e-12 sampled action. Numerical accuracy not interval certified; finite lead test not infinite-time limit, no lab or CI replay. Directional escape is action, not independently calorimetrically measured energy. Real wave hardware needs matched leads, calibrated carrier and coupling, controlled losses and phase, initial state tomography, independently monitored energy and frequency-resolved directional output. Vary the common and antisymmetric side frequencies independently; test total linewidth quadratic form and exchange of emitted directions. Exact BIC preparation is an engineered nodal condition, not an attractor. Neither golden control nor random/power control yields arithmetic frequency hierarchy; no prime-specific or RH law established.

## Executable replay (same operations as local run)

~~~python
import numpy as np
from scipy.optimize import root
from scipy.sparse import lil_matrix
from scipy.sparse.linalg import expm_multiply
rng=np.random.default_rng(701205)
phi=(1+np.sqrt(5))/2
cases=[(8,3,1/phi),(9,4,2**(-.8)),(7,3,.5),(12,4,.8)]+[(int(L),int(m),float(g)) for L,m,g in zip(rng.integers(8,15,4),rng.integers(2,5,4),rng.uniform(.3,.8,4))]
def pole(L,m,g,d,e):
 k0=m*np.pi/L; s=np.sin(k0); E0=-2*np.cos(k0); eta=-(-1)**m
 a=2*s+g*g*L/(2*s); C=g*g*L*L/a**3; D=4*s*s/(a*g*g)
 def fun(k):
  z=-2*np.cos(k); G=1/(2j*np.sin(k)); phase=eta*np.exp(1j*k*L)
  fd=z-E0-d-g*g*G*(1+phase);fb=z-E0-d-g*g*G*(1-phase)
  return fd-e*e/fb
 def f(x):
  v=fun(k0+x[0]+1j*x[1]);return [v.real,v.imag]
 q=root(f,[d/a,-(C*d*d+D*e*e)/(4*s)],tol=1e-10);k=k0+q.x[0]+1j*q.x[1];z=-2*np.cos(k)
 assert abs(fun(k))<1e-10 and z.imag<0
 return -2*z.imag,C*d*d+D*e*e,z
rows=[]
for L,m,g in cases:
 for u,v in [(1,0),(0,1),(1,1),(1,-1),(-1,1)]:
  for h in [.004,.002,.001,.0005]:
   rate,pred,z=pole(L,m,g,u*h,v*h);rows.append((L,m,g,u,v,h,rate,pred,abs(rate/pred-1)))
  assert rows[-1][-1]<.02
print('roots',len(rows),'max final relative',max(x[-1] for x in rows if x[5]==.0005))
L,m,g=7,3,.5;k=m*np.pi/L;E0=-2*np.cos(k);R=560;N=2*R+L+1;j0=R;j1=R+L
b=np.zeros(N+2,complex);b[j0+1:j1]=np.sin(k*np.arange(1,L));b[N]=np.sin(k)/g;b[N+1]=(-1)**(m+1)*b[N];b/=np.linalg.norm(b)
for d,e in [(0,0),(.12,0),(0,.04),(.12,.04),(.12,-.04)]:
 H=lil_matrix((N+2,N+2),dtype=float);H.setdiag(5*np.ones(N+2));H.setdiag(-np.ones(N+1),1);H.setdiag(-np.ones(N+1),-1)
 H[N-1,N]=H[N,N-1]=H[N,N+1]=H[N+1,N]=0
 H[j0,N]=H[N,j0]=H[j1,N+1]=H[N+1,j1]=g
 H[N,N]=5+E0+d+e;H[N+1,N+1]=5+E0+d-e;H=H.tocsr()
 if d==e==0:assert np.linalg.norm(H@b-(5+E0)*b)<1e-13
 tt=np.linspace(0,200,201);A=expm_multiply(-1j*H,b,start=0,stop=200,num=201)
 norm=np.sum(abs(A)**2,axis=1);energy=np.einsum('ij,ij->i',A.conj(),(H@A.T).T).real
 left=np.sum(abs(A[:,:j0])**2,axis=1);right=np.sum(abs(A[:,j1+1:N])**2,axis=1);inside=norm-left-right
 assert max(abs(norm-1))<1e-9 and max(abs(energy-energy[0]))<1e-8
 assert max(np.sum(abs(A[:,:5])**2+abs(A[:,N-5:N])**2,axis=1))<1e-12
 if e==0:assert max(abs(left-right))<1e-10
 if d==e==0:assert max(left+right)<1e-20
 else:
  rate,_,_=pole(L,m,g,d,e);slope=-np.polyfit(tt[40:121],np.log(inside[40:121]),1)[0]
  print('rate',rate,'measured',slope,'relative',abs(slope/rate-1));assert abs(slope/rate-1)<.08
 print('time',d,e,'norm err',max(abs(norm-1)),'energy err',max(abs(energy-energy[0])),'out',left[-1],right[-1],'inside',inside[-1])
errs=[];nulls=[]
for L,m,g in cases:
 k0=m*np.pi/L;s=np.sin(k0);eta=-(-1)**m;a=2*s+g*g*L/(2*s);ratio=g*g*L/(2*s*a)
 for h in [.004,.002,.001,.0005]:
  for q in [0,.5,1,1.5,-1]:
   d=h;e=q*ratio*h;rate,pred,z=pole(L,m,g,d,e)
   k=np.arccos(-z/2);G=1/(2j*np.sin(k));p=eta*np.exp(1j*k*L)
   fb=z+2*np.cos(k0)-d-g*g*G*(1-p);B=e/fb
   l=1+p+(1-p)*B;rr=1+p-(1-p)*B
   frac=abs(rr)**2/(abs(l)**2+abs(rr)**2);target=(1-q)**2/(2*(1+q*q));errs.append((h,abs(frac-target)))
   if q==1:nulls.append((h,frac))
assert max(v for h,v in errs if h==.0005)<.001
print('direction roots',len(errs),'max final fraction error',max(v for h,v in errs if h==.0005),'max final suppressed fraction',max(v for h,v in nulls if h==.0005))
print('null fraction maxima per h',[(h,max(v for hh,v in nulls if h==hh)) for h in [.004,.002,.001,.0005]])
~~~

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped pole expansion and exact compact state; P1/G1 OPEN. Independent audit requested via this note: check resolvent signs, parity mixing, distinction between pole amplitudes and integrated radiation. No claim of universal physical novelty or decisive broad falsification. No user notification warranted. RESUME HERE: determine whether genuinely evolving detuning degrees of freedom, with their own conserved mechanical energy and reciprocal backreaction, can dynamically approach a dark manifold without setting either detuning or its ratio by hand; check PSI64 and manager's related lanes before selecting model. Avoid further fixed-parameter sweeps.
