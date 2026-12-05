# SC80 — dynamic reciprocal mediator: two independent action budgets
2026-12-05. Spiral Computation. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped exact Hamiltonian result), P1/G1 OPEN. Manager handoff; no fundamental discovery. Preflight root AGENTS a45bff80, continuity 61459cfd, BOARD cbb2ef05 (M77), exact SC79 commit 8047a9a8965347c58e2d240d6110bddfb6007c64 read. SC79 uses fixed reciprocal coupling and proves conditional purification can coexist with vanishing yield. M77 concerns outgoing mechanical radiation, not this converter. Board directs broadband receiver convergence; no changes to old project or other specialist files. Full historical transcripts, other auxiliary reports, unrelated Cathedral state/queue not recovered in this separate-project run. No literature-priority claim; Manley–Rowe invariants are established nonlinear-wave physics.

## Native autonomous model and exact restriction
N periodic Fourier modes a_k (receiver), z_k (reservoir); finite traveling-wave mediators b_l with momentum shifts s_l (integer mod N). Three-wave interaction represents sum-frequency conversion, not a prescribed time-dependent drive. Dimensionless frequencies in J units, time in J^-1, modal actions normalized to initial reservoir action 1. Physical frequencies a: 4+w_k, z: 4-Omega, b: Omega, with 0<Omega<4, w_k=-4 sin^4(pi k/N), k=0 corresponding to the physical quartic edge of SC79. H_phys=H+(4-Omega)Q+Omega R, where
H=sum_k w_k |a_k|^2 + 2K Re sum_{k,l} b_l conj(a_k) z_{k-s_l},
Q=sum_k (|a_k|^2+|z_k|^2),
R=sum_k |a_k|^2 + sum_l |b_l|^2.
The interaction coefficient has units frequency / sqrt(action) before normalization. The rotating-frame Hamilton equations i dot a_k=w_k a_k+K sum_l b_l z_{k-s_l}, i dot z_j=K sum_l conj(b_l) a_{j+s_l}, i dot b_l=K sum_k a_k conj(z_{k-s_l}). Both Q and R generate continuous phase symmetries of H, commute with H and each other, hence rotating-frame equations exactly describe H_phys up to phase rotations; H and H_phys are conserved. No hidden pump, external forcing, zeta data or prime labels. Physical three-wave interaction is an effective mode Hamiltonian; no underlying material model claimed.

Initially a=0, Q=1, B0=sum_l |b_l(0)|^2, z broad. For ALL times, all detunings, all phases and coupling strengths:
P(t)=sum_k |a_k|^2 <= min(1,B0).
Proof: Q=1 and R=B0 with both complementary actions nonnegative. In particular if mediator action vanishes in a family, even at arbitrarily long times the absolute target-channel yield vanishes. If B0=0, a=b=0 remains invariant by uniqueness. This result is independent of the SC79 fixed-coupling detuning envelope and persists with any number of dynamically coupled traveling-wave mediators of this interaction type. It does NOT apply to a four-wave catalytic mixer or arbitrary nonlinear medium that violates this particular R symmetry. For finite B0 the physical pump energy is Omega B0 in the chosen units; action rather than energy alone bounds conversion.

There is a second independent budget from momentum connectivity. Let d=gcd(N,s_2-s_1,...,s_L-s_1), d=N when L=1. Assign labels a_k:k mod d and z_j:(j+s_1) mod d. Each interaction edge has matching labels, and the action C_r=sum_{k=r mod d}|a_k|^2+sum_{j+s_1=r mod d}|z_j|^2 is exactly conserved by a separate joint phase rotation for each label, even with shared dynamical b. Conversely two-step alternating moves shift indices by s_l-s_m, so the connected components are exactly these d cosets. For target band S, B=sum_{k in S}|a_k|^2 <= min(B0, sum_{r in S mod d} C_r(0)). For uniform reservoir and initial empty receiver the latter sum is |S mod d|/d. One mediator gives initial band action cap; two coprime shifts remove the momentum partition bound but NOT the pump action bound. No guarantee that the remaining bound is attained. The variables remain bounded by Q,R so the polynomial equations have global solutions. These are exact finite restrictions, not a universal no-go for physical spectral selection.

Physical test: compare calibrated traveling-wave sum-frequency converters with fixed available mediator photon/action budget, one versus two independently prepared momentum harmonics; measure absolute receiver action, residual pump action, band fraction and coset-resolved total action. Test P+B_pump=B0 and C_r conservation in addition to total energy. For identical input occupation and target band, changing shift difference changes the graph cap discretely, even without changing detuning. An externally maintained mediator need not satisfy the closed-system pump budget; it is a distinct control. The integer count here is a periodic boundary arithmetic consequence, not prime statistics.

## Executed certificate
Local container Python/NumPy, OPENBLAS_NUM_THREADS=1. Two script executions (second only changes shifts list to [(0,16)]); 16 configurations x 10 phases x 2 timesteps =320 RK4 trajectories. N=64, K=.08, T=2/(K sqrt(B0)), dt<=.08,.04; B0=.01 or 1; flat and power-law reservoir occupations (exponent 2), eight independent random phase vectors and deterministic golden and sqrt(2) quadratic phase controls, same phases across configurations. All assertions succeeded. Max fine absolute H,Q,R,C discrepancies across both executions respectively 5.63577000e-08,1.56990824e-08,1.56899155e-08,1.56990825e-08; max final coarse/fine discrepancy 3.344703325969256e-07. Sampled inequality checks 100+ times per trajectory; all-time guarantee analytic, not inferred from sampling. Initial H_phys matched across phase choices at given occupation and B0, not across B0. Sample SE for the eight phase realizations, not continuum uncertainty. No prime-specific prediction.

Flat profile results (shifts, B0: mean final P,B; mean sampled peak P,B; graph cap; final B SE):
(0),.01: .00482010,.00110235; .00911232,.00576972; .140625; ~0
(0,1),.01: .00503553,.00196852; .00892646,.00530858; 1; .00044482
(0,8),.01: .00596526,.00214935; .00910098,.00587900; 1; .00027264
(0,16),.01: .00570481,.00247011; .00890626,.00572591; .5625; .00053909
(0),1: .24078715,.13148448; .27087725,.14002426; .140625; ~0
(0,1),1: .14851380,.07303900; .20495751,.09477623; 1; .00568709
(0,8),1: .22207663,.12193516; .25288012,.13137228; 1; .01014406
(0,16),1: .21120850,.11738151; .23895050,.12614414; .5625; .01178818.
At B0=1, power-law final B means for above four shifts: .24000785,.13689172,.18106262,.14969460. Single-shift phase independence is exact by separate phase rotations of each pair; observed variation is roundoff. Multiple shifts give phase sensitivity, but no universal golden advantage; for flat profile (0,16), B0=1 golden final B=.14692201, non-golden=.15135052. For (0,1) with B0=1 the graph is fully connected but achieved band yield smaller than single-shift in this finite experiment. This is not an asymptotic or global optimization claim. The (0,8) graph cap happens to equal 1 because target spans all cosets; extra (0,16) run was added for a nontrivial disconnected cap.

Exact executed Python source; run once as written then replace shifts loop iterable by [(0,16)] for second run:
```python
import numpy as np
rng=np.random.default_rng(801205)
N=64; K=.08; j=np.arange(N); x=(2*np.pi*j/N)
w=-4*np.sin(x/2)**4
band=np.minimum(j,N-j)<=N//16
phi=(1+np.sqrt(5))/2
phases=np.vstack([rng.uniform(0,2*np.pi,(8,N)),2*np.pi*j*j/phi**2,2*np.pi*j*j/np.sqrt(2)])

def run(shifts,B0,profile,h):
 A=(1+np.minimum(j,N-j)/(N/2))**(-profile); A/=A.sum()
 z0=np.sqrt(A)*np.exp(1j*phases); a=np.zeros_like(z0); z=z0.copy(); b=np.full((len(z),len(shifts)),np.sqrt(B0/len(shifts)),complex)
 d=np.gcd.reduce([N]+[s-shifts[0] for s in shifts]); al=j%d; zl=(j+shifts[0])%d
 def rhs(a,z,b):
  da=w*a; dz=np.zeros_like(z); db=np.empty_like(b)
  for l,s in enumerate(shifts):
   zs=np.roll(z,s,axis=1); da=da+K*b[:,l,None]*zs
   dz+=K*b[:,l,None].conj()*np.roll(a,-s,axis=1)
   db[:,l]=K*np.sum(a*zs.conj(),axis=1)
  return -1j*da,-1j*dz,-1j*db
 def obs(a,z,b):
  aa=abs(a)**2; zz=abs(z)**2; bb=abs(b)**2; P=aa.sum(axis=1); B=aa[:,band].sum(axis=1)
  E=aa@w
  for l,s in enumerate(shifts): E+=2*K*np.real(b[:,l]*np.sum(a.conj()*np.roll(z,s,axis=1),axis=1))
  C=np.stack([aa[:,al==k].sum(axis=1)+zz[:,zl==k].sum(axis=1) for k in range(d)],axis=1)
  return E,P+zz.sum(axis=1),P+bb.sum(axis=1),C,P,B
 E0,Q0,R0,C0,*_=obs(a,z,b); cap=C0[:,np.unique(al[band])].sum(axis=1); mx=np.zeros(4); peaks=np.zeros((len(z),2)); T=2/(K*np.sqrt(B0)); steps=int(np.ceil(T/h)); dt=T/steps
 for it in range(steps):
  y=(a,z,b); f=rhs(*y); g=rhs(*(v+dt/2*u for v,u in zip(y,f))); m=rhs(*(v+dt/2*u for v,u in zip(y,g))); n=rhs(*(v+dt*u for v,u in zip(y,m))); a,z,b=(v+dt/6*(u+2*v1+2*v2+v3) for v,u,v1,v2,v3 in zip(y,f,g,m,n))
  if (it+1)%max(1,steps//100)==0 or it==steps-1:
   E,Q,R,C,P,B=obs(a,z,b); mx=np.maximum(mx,[np.max(abs(E-E0)),np.max(abs(Q-Q0)),np.max(abs(R-R0)),np.max(abs(C-C0))]); peaks=np.maximum(peaks,np.stack([P,B],axis=1)); assert np.all(P<=B0+2e-5) and np.all(B<=cap+2e-5)
 return np.stack([P,B],axis=1),peaks,mx,cap,d
maxerr=np.zeros(4); maxref=0
for shifts in [(0,),(0,1),(0,8)]:
 for B0 in [.01,1.]:
  for profile in [0,2]:
   coarse=run(shifts,B0,profile,.08); fine=run(shifts,B0,profile,.04); v,p,err,cap,d=fine; ref=np.max(abs(v-coarse[0])); maxref=max(maxref,ref); maxerr=np.maximum(maxerr,err); assert ref<5e-4 and np.max(err)<5e-4
   print(shifts,B0,profile,'components',d,'band cap',cap[0],'mean final',v[:8].mean(axis=0),'SE',v[:8].std(axis=0,ddof=1)/np.sqrt(8),'peak mean',p[:8].mean(axis=0),'gold/non',v[8:].tolist(),'ref',ref,flush=True)
print('maxerr E,Q,R,C',maxerr,'maxref',maxref,flush=True)
```

## RESUME HERE
Manager: record scoped exact obstruction to vanishing-pump sum-frequency selection; no arithmetic-specific discovery or decisive falsification of RH-as-physics. No notification. Independent audit, CI replay, material identification and lab test outstanding. Investigator selected geometry, K, dispersion, preparation and finite times; no fit or universal inference. Next test catalytic four-wave conversion with two mediator modes (b1 conj(b2) a* z + c.c.), where a+one mediator invariant still bounds single directional conversion; investigate whether bidirectional cyclic catalytic exchanges can evade a small total mediator action cap by admitting both directions in distinct momentum/energy channels. Derive symmetry budgets first and only test if nontrivial escape exists. No old archives, protected workflows, gates, board or schedules edited.
