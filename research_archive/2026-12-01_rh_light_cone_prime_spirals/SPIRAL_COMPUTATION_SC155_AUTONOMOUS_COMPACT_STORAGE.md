# SC155 — autonomous reciprocal detuning and exact compact-state rigidity
2026-12-08. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped theorem); numerical experiment executed locally, independent audit pending. P1/G1 OPEN.

Continuity: SC154 commit aa63a4e739758e25dd7aff5e4cd733baf21cc9ed read with source and receipt. AGENTS, root state 91e1c96f, log opening 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD a9683225 (M156), computation b5cf0ec0, obligations f005a604, interactions 63cdcb79 read. Root CI summary a87a58e9 PASS at 891403f, unrelated to this experiment. Prior SC154 static embedded mode iff both side offsets match a Dirichlet eigenvalue; I136 studied reciprocal boundary feedback and I142 modulated outgoing poles, not this autonomous onsite compact-support rigidity theorem. Search for nonlinear embedded/self-tuning terms in fetched computation, interactions, obligations and board; incomplete auxiliary archive and historical transcript retrieval, no claim of literature novelty. User supplied prior cone/spiral evidence retained without reinterpretation.

## Exact model
Use SC154 chain j in Z with real J>0, side couplings g_a,g_b nonzero at sites 0,L. Common side offset epsilon+c q. Let P_s be side projection, H0 the fixed hopping matrix with bare side offset epsilon, and H(q)=H0+c q P_s. Hamiltonian
  H_total = psi^* H(q) psi + p^2/(2M)+K q^2/2,
  i hbar psi_dot=H(q)psi, q_dot=p/M, p_dot=-K q-c||P_s psi||^2.
M,K>0, c nonzero. psi is normalized wave-action amplitude in chosen action units, mechanical variables canonical; hbar=1 in replay, time unit hbar/J. c has units energy/displacement per normalized action unit, K mechanical energy/displacement squared in the same energy units. Add a constant positive carrier energy times conserved action if needed; at fixed finite action the energy is bounded below by completing the spring square. The reciprocal force cancels optical work c q_dot ||P_s psi||^2 exactly. Total action A and total Hamiltonian are conserved. No external drive, damping, or arithmetic in dynamics.

## Exact theorem: no permanently compact mechanically oscillating mode
Assume nonzero solution with all exterior chain amplitudes zero on an open time interval. The exterior neighbor equations force chain endpoints 0,L zero; endpoint equations force a=-J psi_1/g_a and b=-J psi_(L-1)/g_b. Interior evolves autonomously under the fixed finite Dirichlet hopping operator; psi_1(t)=sum_{m=1}^{L-1} d_m sin(m pi/L) exp(-i E_m t/hbar), E_m=2J cos(m pi/L). Side equation i hbar a_dot=(epsilon+c q)a preserves |a|. A finite sum of distinct real-frequency exponentials with constant modulus on an interval has at most one nonzero coefficient: in its squared modulus the difference between largest and smallest occupied frequencies occurs in exactly one ordered pair, has nonzero coefficient, and cannot appear in a constant function by linear independence. All endpoint sine factors are nonzero. Thus exactly one Dirichlet eigenmode is occupied (zero interior would force all amplitudes zero). Its side equation fixes epsilon+c q=E_m on the interval. Consequently q constant, p=0, and mechanical equilibrium forces q=-c A w_m/K, where w_m is normalized side weight of SC154:
  w_m = [J^2 sin^2(k)(g_a^-2+g_b^-2)]/[L/2+J^2 sin^2(k)(g_a^-2+g_b^-2)], k=m pi/L.
Hence a nonzero permanently compact solution exists iff for some m,
  A = K(epsilon-E_m)/(c^2 w_m) > 0.
Conversely the normalized SC154 vector B_m times sqrt(A) with phase exp(-i E_m t/hbar), q=-c A w_m/K and p=0 solves all equations. For fixed available action A0, a potential compact remnant must have 0<A<=A0, so bare detuning must lie in (0,c^2 A0 w_m/K]. This criterion does NOT prove that a radiating initial state converges to a compact remnant; a localized noncompact or time-dependent tail is not covered. It also does not forbid approximate or transient localization. In particular exact nonradiation by oscillatory common frequency modulation in this compact support class is impossible, independently of golden ratio or prime L.

Falsifiable physical discriminator: calibrate bare side offsets, stiffness, reciprocal force coefficient, hopping and norm/action; prepare a compact stationary mode with calibrated action and test linear shift slope d(epsilon-E_m)/dA=c^2 w_m/K when scanning bare offset. Observe mechanical displacement and both exterior fields simultaneously. Any nonzero time-dependent q during *exactly* compact storage contradicts the model. Positive and negative bare detuning give different feasibility, not a universal exponent or log spectrum. All Dirichlet frequencies are cosine-spaced. No fundamental arithmetic selection established.

## Executed local experiment
NumPy/SciPy DOP853 in container, OPENBLAS_NUM_THREADS=1, J=M=K=1, c=.7, L=11, observation t=0..60, 301 sample times. Five coupling ratios: golden, sqrt2, 2^.75, equal, seeded random, fixed g_a^2+g_b^2=1. Three untuned side-only launches at epsilon=.5 or 1, q=p=0, A0=1, matched geometric parity or common scrambled phase 5.218732190522367. Bare offsets chosen independently of target eigenenergy (not fitted); parity uses m=4 chosen diagnostic, not a blind search over all modes. Fourth exact positive control explicitly prepares tuned A=1 compact state; not evidence of spontaneous tuning. 20 distinct preparations, two numerical tolerances/exterior sizes each (40 integrations); assertions passed. Norm/action, Hamiltonian, exact-state projection and exact-state detuning maximum errors over both resolutions: [1.01547324e-8,1.89560732e-8,9.13848441e-9,3.70360143e-9]. Maximum inter-resolution discrepancy 1.1931310384127869e-8. No independent integrator or rigorous numerical error bound.

Fine-resolution rows: ratio, case, w_m, predicted A_star for m=4, last local action, last B_m projection, mean and standard deviation of epsilon+c q-E_m over final 51 samples, final q:
golden blind-low .429291964 -1.57273691 .0224533083 .00198294444 -.365890126 .301042307 -.447334665
golden blind-high .429291964 .804219212 .125338798 .0704311364 .149554353 .308905865 -.586292549
golden blind-scrambled .429291964 .804219212 .0859873626 .0464988145 .149653271 .311975794 -.566815935
golden exact .429291964 1 1 1 7.00016515e-12 2.61358971e-11 -.300504375
non-golden blind-low .403692983 -1.67246731 .0234269475 .00307047292 -.364546589 .303891009 -.458895786
non-golden blind-high .403692983 .855216364 .142586518 .0833950035 .145598454 .302199499 -.596956081
non-golden blind-scrambled .403692983 .855216364 .102198864 .0540895542 .146446486 .308426462 -.57533065
non-golden exact .403692983 1 1 1 6.64389676e-12 2.68381117e-11 -.282585088
power blind-low .438071841 -1.54121597 .0224056181 .00171919273 -.366425963 .300069352 -.443233112
power blind-high .438071841 .788100975 .121132866 .0683386303 .149661406 .310327499 -.584767999
power blind-scrambled .438071841 .788100975 .0826028593 .0456946539 .149360645 .312936374 -.566280182
power exact .438071841 1 1 1 7.60165787e-12 2.6239342e-11 -.306650289
equal blind-low .375689683 -1.79713031 .0246272876 .00659639388 -.363791398 .306431466 -.468982156
equal blind-high .375689683 .918962804 .159068002 .11243984 .131941492 .279386436 -.593936286
equal blind-scrambled .375689683 .918962804 .119402299 .07571984 .126184934 .290546739 -.542013543
equal exact .375689683 1 1 1 7.12112504e-12 2.78378682e-11 -.262982778
random blind-low .376039042 -1.79546069 .0246306109 .00651863593 -.36379391 .306409366 -.468886491
random blind-high .376039042 .918109043 .159064376 .112038563 .132185206 .279945717 -.594610558
random blind-scrambled .376039042 .918109043 .12029203 .0756783152 .127587034 .292831871 -.552339109
random exact .376039042 1 1 1 7.2169831e-12 2.77929278e-11 -.263227329

At the observation endpoint, all untuned launches retained much less local action than their feasible exact m=4 action (where feasible); common detuning continued fluctuating. Equal and random controls exceed golden in final local action at epsilon=1. No convergence, stability or all-mode exclusion inferred from finite trajectory. B_m projection is a diagnostic overlap, not an invariant for nonlinear trajectories. No prime-log spectrum test because no independently emergent spectral ladder; no postselected correlation or zeta input.

Replay (executed):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(155)
J=M=K=1.; c=.7; L=11; tmax=60.
profiles=[('golden',(1+np.sqrt(5))/2),('non-golden',np.sqrt(2)),('power',2**.75),('equal',1.),('random',rng.uniform(.65,1.9))]
# Blind bare offsets: no reference to target eigenenergies.
params=[('blind-low',.5,0.),('blind-high',1.,0.),('blind-scrambled',1.,rng.uniform(0,2*np.pi))]
# positive control separately prepared using exact geometric mode.
m=4;k=np.pi*m/L;E=2*np.cos(k)
maxerr=np.zeros(4); rows=[]; count=0
for name,r in profiles:
 g1,g2=1/np.sqrt(1+r*r),r/np.sqrt(1+r*r)
 def run(N,tol,kind,eps,phase):
  n=2*N+L+1;i=N;j=N+L
  B=np.zeros(n+2);B[i+1:j]=np.sin(k*np.arange(1,L));B[-2]=-np.sin(k)/g1;B[-1]=-np.sin(k*(L-1))/g2;B/=np.linalg.norm(B);w=np.sum(B[-2:]**2)
  z=np.zeros(n+2,dtype=complex)
  if kind=='exact':
   z[:]=B;q=-c*w/K;p=0.;eps=E+c*c*w/K
  else:
   # Side-only equal-amplitude launch, parity from geometry m; same phase for all ratios.
   z[-2:]=np.array([1,(-1)**(m+1)*np.exp(1j*phase)])/np.sqrt(2);q=0.;p=0.
  def apply(z,q):
   a=np.zeros_like(z);a[:n-1]+=J*z[1:n];a[1:n]+=J*z[:n-1];a[i]+=g1*z[-2];a[j]+=g2*z[-1];a[-2]=g1*z[i]+(eps+c*q)*z[-2];a[-1]=g2*z[j]+(eps+c*q)*z[-1];return a
  def rhs(t,y):
   z=y[:-2];q=y[-2].real;p=y[-1].real
   return np.r_[-1j*apply(z,q),p/M,-K*q-c*np.sum(abs(z[-2:])**2)]
  ts=np.linspace(0,tmax,301);sol=solve_ivp(rhs,[0,tmax],np.r_[z,q,p],t_eval=ts,rtol=tol,atol=tol/20,method='DOP853');assert sol.success
  Z=sol.y[:-2].T;Q=sol.y[-2].real;P=sol.y[-1].real
  norm=np.sum(abs(Z)**2,axis=1);en=np.array([np.vdot(zz,apply(zz,qq)).real for zz,qq in zip(Z,Q)])+P*P/(2*M)+K*Q*Q/2
  local=np.sum(abs(Z[:,i:j+1])**2,axis=1)+np.sum(abs(Z[:,-2:])**2,axis=1)
  proj=abs(Z@B)**2;shift=eps+c*Q-E;err=np.array([np.max(abs(norm-1)),np.max(abs(en-en[0])),np.max(abs(proj-1)) if kind=='exact' else 0,np.max(abs(shift)) if kind=='exact' else 0]);assert max(err)<2e-7
  # For given bare detuning, compact stationary branch at this mode has action A*.
  astar=(eps-E)*K/(c*c*w)
  return np.array([w,astar,local[-1],proj[-1],np.mean(shift[-51:]),np.std(shift[-51:]),Q[-1]]),err,np.stack([local,proj,shift,Q])
 for kind,eps,phase in params+[('exact',0.,0.)]:
  a,ea,ya=run(100,2e-9,kind,eps,phase);b,eb,yb=run(160,2e-11,kind,eps,phase);err=np.max(abs(ya-yb));assert err<2e-6
  maxerr=np.maximum(maxerr,np.maximum(ea,eb));count+=2;rows.append((name,kind,*b,err));print(name,kind,' '.join(f'{x:.9g}' for x in b),f'ref {err:.3g}')
print('runs',count,'max errors norm energy exactprojection exactshift',maxerr,'max ref',max(r[-1] for r in rows),'phase',params[-1][-1])
~~~

Limitations: prescribed chain and material coefficients, one mechanical coordinate, ideal conservative first-order coupled-mode equations, one random ratio/phase, finite time and spatial domain, no lab data, no independent audit. Exact compact theorem is not an asymptotic escape theorem. No all-mode stability calculation; no prime/composite diagnostic in this run beyond exact arbitrary L theorem. Prior evidence and protected files unchanged. Manager handoff: audit the extreme-frequency coefficient argument and reciprocal energy; do not infer universal decay or prime specificity. Next distinct step: spatially resolved nonlinear mode conversion with separately moving side offsets or an independently derived multi-branch interaction (check other lanes first); use a physical flux measurement rather than further repetitions of tuned compact launches. No substantial fundamental discovery or decisive broad falsification; no notification.
