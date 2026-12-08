# SC154 — coherent frequency-selective escape and exactly embedded storage
2026-12-08. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped linear model, independent audit pending. P1/G1 OPEN.

Continuity: AGENTS, root state 91e1c96f, research log 4fccb595 (opening), protocol ca67d897, continuity 61459cfd, BOARD e0ca41f7 (M155), OBLIGATIONS f005a604, SPIRAL_COMPUTATION b5cf0ec0, SPIRAL_INTERACTIONS 63cdcb79. SC153 commit fca5b12d30787143d2d4334fbdbaf2e6958c0237 read, exact source and receipt. Root CI summary 4a2d0ce7 PASS at 46a1180, unrelated to this calculation. I135 already treated single receiver band-edge survival; I137–139 no-point-spectrum results for different receivers, PSI11/SSH radiative density and edge atoms, C45 compact dark mediator, SC150/151 passive delay networks are prior work, not rederived. Search of board/obligations/computation for two emitters, giant atom, subradiance, embedded storage found no exact two-spatially-separated-emitter construction. Not an exhaustive archive or literature search; full 23 Nov–1 Dec transcripts not newly recovered. Use current supplied definitions and continuity summaries. No claim of literature novelty.

## Model and exact prediction

Infinite uniform reciprocal nearest-neighbor chain j in Z, hopping J>0. Side oscillators a,b coupled to sites 0,L with nonzero real couplings g_a,g_b, common measured on-site frequency offset epsilon (or separate offsets epsilon_a,b). L integer >=2, no prime inputs. First-order conservative coupled-mode law i hbar dPsi/dt=H Psi, H Hermitian with chain onsite zero (carrier reference), hopping J, side coupling g_a,b and side onsite epsilon_a,b. Norm/action and expectation H conserved; physical energy is expectation of H+E_c Id for E_c>||H||, which is positive and differs by constant conserved norm. Units J energy, hbar/J time, physical separation L times lattice spacing. Classical complex coupled-mode amplitudes are an alternative realization with an independently calibrated common carrier and narrow-band approximation.

For E in (-2J,2J), any square-summable eigenvector must vanish on exterior half-lines: recurrence roots are unit-modulus and neither a nonzero oscillatory sum nor a nonzero single traveling wave is square summable. At edge double roots also give no nonzero square-summable tail. By recurrence at exterior-adjacent sites, chain amplitudes at 0,L vanish. Nonzero interior is necessary (else endpoint equations force both side amplitudes zero). Interior Dirichlet eigenmode is c_j=A sin(k j), k=m pi/L, m=1,...,L-1, E_m=2J cos k. Endpoint equations give a=-J A sin k/g_a, b=-J A sin(k(L-1))/g_b. Both are nonzero; side equations force epsilon_a=epsilon_b=E_m. Conversely these formulas extended by zeros solve all equations. Thus exact compact embedded storage exists iff both measured side offsets coincide with one common interior Dirichlet eigenenergy; any fixed common detuning away from this finite set removes all embedded eigenstates, as does unequal side offsets. No claim about outside-band eigenstates or ultimate total escape. Every L>=2, prime or composite, has this mechanism; matched frequency is explicit geometry, not an emergent arithmetic frequency. At fixed L the embedded energies follow cosine spacing, not a log spectrum.

Take normalized embedded vector B. Its total side weight is
w = [J² sin² k (1/g_a²+1/g_b²)]/[L/2+J² sin² k (1/g_a²+1/g_b²)].
Here sum_{j=1}^{L-1} sin²(kj)=L/2. Launch on side oscillators only, normalized u=B_side/sqrt(w) versus a normalized orthogonal bright preparation v. Both have same initial action and expectation H=epsilon; stationary embedded projection probabilities are exactly w and zero. A phase shift theta on the second side of u gives w[1-4|u_a|²|u_b|² sin²(theta/2)]. Local probability within [0,L] plus side oscillators is always at least embedded projection probability, by Cauchy-Schwarz. This is a direct physically discriminating phase-sensitive storage prediction; no total local decay assertion for v because exterior point spectrum may contribute. At common detuning delta, H_delta=H+delta P_side. For B, Var(H_delta)=delta² w(1-w) exactly, and |<B,exp(-iH_delta t/hbar)B>|²=1-delta² w(1-w)t²/hbar²+O(t^4) (bounded Hermitian H; even survival probability). This is initial departure from the compact eigenstate, not an exponential lifetime estimate. Same detuning may leave external bound states. Calibrate J,g's, onsite offsets separately, excite matched or orthogonal phase preparations at equal action and energy, measure local modal projection interferometrically and emitted wave action at both ends. Distinguish frequency detuning from phase mismatch. This model does not require golden coupling. This is ordinary coherent interference / embedded eigenstate physics, not a new fundamental law.

## Executed local Python experiment

J=1, L=11, m=4 (investigator-selected positive control). g_a²+g_b²=1; ratios golden phi, sqrt2, 2^.75 (power-law), equal, random; phase scramble seed154. delta=0 and .13; finite chain exterior N=160/240 each end, 61 times to t=60, four launch columns (B, side-matched, bright, scrambled), 20 matrix-exponential trajectories in batches =80 propagated launch columns. All programmed assertions passed. Max norm error 3.8413716652030416e-14; energy error 9.092726571680032e-14; embedded projection error 2.914335439641036e-14; inter-size max discrepancy 3.939903958638524e-14. Additional final replay tested all 496 pairs L=2..32,m=1..L-1 with g_a=.6,g_b=.8 and exact eigenvector residual max 1.0631837569738764e-14. Prime/composite geometry test is residual check, not time dynamics. All checks executed with NumPy/SciPy in local container, no native CI or independent solver claim.

Fine-grid summary rows name, w, delta=.13 B survival at 60, delta=0 local probability at 60 for B/matched/bright/scrambled:
golden .4292919636 .47541614 [1,.45989188,.06056201,.19312072]
non-golden .4036929826 .527992803 [1,.44083773,.05037481,.30973074]
power .4380718408 .45857428 [1,.46685736,.06406998,.35137991]
equal .3756896833 .591434059 [1,.41589619,.04480972,.38527142]
random .3998768523 .536272489 [1,.43802984,.04900395,.41545452]
All matched launches have larger local storage than their orthogonal controls at the last sampled time. Power coupling exceeds golden embedded weight; no unique golden selector. Delta=.13 variance across profiles .003963843373.. .004160186862. Phase-scramble differs between ratios (one draw each), not an ensemble estimate. Exact formula supersedes finite numerical comparison. No arithmetic spectrum or prime correlation claimed.

Replay executed:
~~~python
import numpy as np
from scipy.sparse import diags, lil_matrix
from scipy.sparse.linalg import expm_multiply
rng=np.random.default_rng(154)
phi=(1+np.sqrt(5))/2
profiles=[('golden',phi),('non-golden',np.sqrt(2)),('power',2**.75),('equal',1.),('random',rng.uniform(.65,1.9))]
L=11; m=4; k=np.pi*m/L; E=2*np.cos(k)
maxnorm=maxenergy=maxeig=maxproj=maxref=0.
for name,r in profiles:
 g1,g2=1/np.sqrt(1+r*r),r/np.sqrt(1+r*r)
 def run(N,delta):
  n=2*N+L+1; i=N; j=N+L
  H=lil_matrix((n+2,n+2),dtype=float); H[:n,:n]=diags([np.ones(n-1)]*2,[-1,1]); H[i,n]=H[n,i]=g1; H[j,n+1]=H[n+1,j]=g2; H[n,n]=H[n+1,n+1]=E+delta
  H=H.tocsr(); b=np.zeros(n+2); b[i+1:j]=np.sin(k*np.arange(1,L)); b[n]=-np.sin(k)/g1; b[n+1]=-np.sin(k*(L-1))/g2; b/=np.linalg.norm(b)
  u=b[-2:]/np.linalg.norm(b[-2:]); w=np.dot(b[-2:],b[-2:]); bright=np.array([-u[1],u[0]])
  phase=rng_phase
  X=np.zeros((n+2,4),complex); X[:,0]=b; X[-2:,1]=u; X[-2:,2]=bright; X[-2:,3]=u*np.exp(1j*np.array([0,phase]))
  if delta==0: assert np.linalg.norm(H@b-E*b)<1e-12
  var=np.linalg.norm(H@b)**2-abs(b@(H@b))**2
  assert abs(var-delta**2*w*(1-w))<1e-12
  Y=expm_multiply(-1j*H,X,start=0,stop=60,num=61,traceA=-1j*2*(E+delta)); norms=np.sum(abs(Y)**2,axis=1); en=np.array([np.sum(z.conj()*(H@z),axis=0).real for z in Y]); proj=np.abs(np.einsum('i,tij->tj',b,Y))**2
  target=np.array([1,w,0,abs(np.dot(b[-2:],X[-2:,3]))**2]); pe=np.max(abs(proj-target)) if delta==0 else 0
  ne=np.max(abs(norms-1)); ee=np.max(abs(en-en[0])); assert ne<1e-10 and ee<1e-10 and pe<1e-10
  local=np.sum(abs(Y[:,i:j+1,:])**2,axis=1)+np.sum(abs(Y[:,-2:,:])**2,axis=1)
  assert np.all(local>=proj-1e-12)
  return (w,ne,ee,pe,var,local,proj)
 rng_phase=rng.uniform(0,2*np.pi)
 for delta in [0.,.13]:
  A=run(160,delta); B=run(240,delta); ref=max(np.max(abs(A[5]-B[5])),np.max(abs(A[6]-B[6]))); assert ref<1e-9
  maxnorm=max(maxnorm,B[1]);maxenergy=max(maxenergy,B[2]);maxproj=max(maxproj,B[3]);maxref=max(maxref,ref)
  print(name,delta,'phase',rng_phase,'w',B[0],'variance',B[4],'last local',B[5][-1],'last projection',B[6][-1], 'ref',ref)
print('max',maxnorm,maxenergy,maxproj,maxref)
count=0; residual=0.
for L0 in range(2,33):
 for m0 in range(1,L0):
  k0=np.pi*m0/L0; e0=2*np.cos(k0); g1=.6; g2=.8
  H=np.diag(np.ones(L0),1)+np.diag(np.ones(L0),-1); H=np.pad(H,((0,2),(0,2))); H[0,-2]=H[-2,0]=g1; H[L0,-1]=H[-1,L0]=g2; H[-2,-2]=H[-1,-1]=e0
  v=np.r_[np.sin(k0*np.arange(L0+1)), -np.sin(k0)/g1,-np.sin(k0*(L0-1))/g2]; v[0]=v[L0]=0; v/=np.linalg.norm(v)
  residual=max(residual,np.linalg.norm(H@v-e0*v)); count+=1
assert residual<1e-12
print('geometry',count,residual)
~~~

Limitations: ideal linear first-order coupled-mode model, chosen geometry and deliberately matched side offsets for positive control, not a parameter-free material derivation; finite time and size, same exponential algorithm at two sizes, no rigorous numerical error bound, one phase seed, no lab or independent replay. No actual far-field flux sampled; escaped-from-local norm only, not monotonic escaping energy. Exterior bound states not ruled out. Full history incomplete. Manager handoff: audit necessity (including edges), normalization, phase projection and variance; do not infer RH or a universal critical exponent. Next distinct experiment: allow side oscillator frequencies to evolve reciprocally through an independently specified mechanical coordinate, test whether embedded matching is dynamically selected rather than prepared; distinguish true self-tuning from initial resonance. No modifications to prior research, manager board, workflows, gates or schedules. No substantial new fundamental discovery; no notification.
