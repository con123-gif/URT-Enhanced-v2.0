# PSI41 — 2026-12-03 — finite-energy reciprocal deformation cannot move a pinned bulk wave edge

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped bounds and finite experiment; P1/G1 OPEN. Not a new arithmetic physical law, no discovery notification.

Preflight: root AGENTS 8db0201d, continuity 61459cfd, BOARD M47 blob 71263b0d07966051706eb082d9add2a59d9f823b, SPIRAL_INTERACTIONS.md blob 63cdcb79adaff0e73b99febd50ea8b2024083f55, PSI40 commit c56792fc781bfa64a56c1c8fcaf8e369de6cfa83, and supplied conversation. PSI40 derives static channel opening cusp, not reciprocal motion; M47 requests escape/return flux. This distinct study tests a dynamic threshold versus a local detuning and a deliberately nonextensive collective control. Other old Cathedral archives/full transcripts not exhausted; no old gate/workflow/queue changes. Standard background: Last and Simon, The essential spectrum of Schrödinger, Jacobi, and CMV operators (2005 preprint https://web.ma.utexas.edu/mp_arc/c/05/05-112.pdf); optomechanical number-displacement coupling is standard (https://clerkgroup.uchicago.edu/PDFfiles/AC_OptomechLesHouchesV2.pdf). Search excerpts inspected; no claim of literature priority.

## Native dynamics and obstruction

Two connected nearest-neighbor chains, old lead onsite 0, target lead onsite 2J, hopping -J across every bond. In normalized units J=1 in experiment. Target sites n have mechanically dynamical q_n, mass m_n>0, pinning k_n>=k_min>0, neighboring spring c>=0, optical frequency coefficient g_n with |g_n|<=gmax. Hamiltonian
H=H0(u)+M(q,v)+sum_target g_n q_n |u_n|²,
H0=sum eps_n |u_n|²-2J Re sum conj(u_n)u_(n+1),
M=sum (m_n v_n²+k_n q_n²)/2+c sum (q_(n+1)-q_n)²/2.
i udot=dH/dconj(u); qdot=v; m vdot=-k q+c discrete Laplacian(q)-g |u|². Open mechanical ends, no drive/damping. A=sum |u|² and H conserved. Units: u has square-root action units, J,eps,gq frequencies, g frequency/length, k energy/length², m mass. Relative optical carrier can be shifted by adding constant*A without modifying dynamics. Local action current at any optical cut j=2J Im(conj(u_n)u_(n+1)); target action derivative is interface j. Exact mechanical work Mdot=-sum_target g_n v_n |u_n|², equal and opposite to d(H0+interaction)/dt. No prime or logarithmic inputs.

Since H0>=-2JA and |interaction|<=gmax A ||q||_2, Young's inequality implies
H+2JA+gmax² A²/k_min >= k_min ||q||²/4 + sum m_n v_n²/2 + c sum (q_(n+1)-q_n)²/2.
For finite conserved H,A and fixed material lower pinning bound this gives a uniform-in-time bound B=4(H+2JA+gmax² A²/k_min)/k_min on ||q||², independent of chain size for fixed finite preparation. Consequently # {n: |g_n q_n|>=d} <= gmax² B/d² and rms frozen shift <= gmax sqrt(B/N); arithmetic mean absolute shift has same upper bound. For an infinite finite-energy trajectory (conditional on its existence in this phase space), q_n->0 at every time. Frozen optical perturbation is diagonal compact (truncate tail in operator norm), so Weyl's essential spectrum theorem preserves the far target-lead band [0,4J], as well as the old band [-2J,2J] when considered as asymptotic leads. For the combined system the union is [-2J,4J]; its union alone does not identify the internal target threshold. The isolated frozen target half-line or its limit operator does. Localized eigenvalues and scattering resonances can change, and nonstationary fields can exchange frequencies with mechanics: this is NOT an assertion about full time-dependent scattering or absence of below-central-frequency transmitted packets.

Finite target chain with open ends: ordered eigenvalues lambda_i(q) and lambda_i(0) satisfy sum_i (lambda_i(q)-lambda_i(0))² <= sum_n (g_n q_n)² <= gmax² B by Hermitian Hoffman-Wielandt. Thus a fixed positive fraction of spectral levels cannot undergo a fixed displacement at bounded total energy/action as N grows. In particular uniform target edge shift d requires mechanical cost at least k_min N d²/(2gmax²); finite action coupling cannot offset an extensive cost. This is a pinned finite-energy restriction, not a prohibition on unpinned strain, extensive preparations, topology changes or nonlocal interactions.

Distinct control: replace all q_n by one common q with mass Nm and spring Nk (uniform g). Equation Nm qddot+Nk q=-g A_target(t), zero initial q,v. omega=sqrt(k/m). Exact convolution implies |q(t)|<=|g| A t/(Nm omega) (also <=|g| A t²/(2Nm)). Hence uniform detuning is O(1/N) at any fixed finite time. The energy bound permits O(N^-1/2) over unrestricted time. Contrast a deliberately nonextensive actuator with fixed total mass m and spring k regardless of how many sites it shifts: a uniform shift can remain finite as N increases. This control is reciprocal and conservative but assumes nonlocal coupling and nonextensive mechanical cost; it is NOT a local continuum mechanism. No numerical tuning to a half exponent.

## Executed experiment and limitations

Local Python NumPy/SciPy DOP853, OPENBLAS_NUM_THREADS=1, /tmp/psi41.py. Wave packet in old lead, central relative frequency -.35 or +.35, Gaussian width 9 sites and centered 44 sites from junction, positive group velocity. 3 sizes (128,256,512 sites per lead) x 3 geometries x 2 frequencies =18; local random, generic power, golden ratio and decoupled material controls at N=256 x 2 =8; 3 tighter tolerance repeats =29 final integrations. All final assertions passed. Max of action, total energy, integrated mechanical work, interface current and target interior cut current errors 2.582906111214811e-10. Initial run T=68 failed end-boundary population tolerance for N=128; shortened all cases to T=56, retaining same spatial preparation. Final end-ten-site population per site <1e-8 at sampled times (not a rigorous infinite-domain error bound). Frozen spectral displacement inequality separately evaluated at three times per local trajectory. No CI or laboratory validation.

Above-edge +.35, local max detuning at N=128,256,512 = .0341652439 all three within displayed precision; rms .00679032644,.00480148588,.00339516323; absolute mean shift .00213715245,.00106857623,.000534288113; final target action .644317251 and interior action .639398386 all sizes. Mechanical energy .00435565735. Extensive uniform max detuning .00207959402,.00103916225,.000519422219 and final interior action .614765709,.614286094,.614045870. Fixed-total actuator max detuning .300224624 and final interior action .705012351 for all sizes; final mechanical energy .105357908. For N=256 +.35 local random, power, golden and decoupled max detunings .0620457739,.0341304213,.0341344524,0; final interior actions .641743812,.639058557,.639105319,.613805369. Negative central frequency packet still has a finite above-edge Fourier tail; its nonzero measured crossing is NOT evidence of subthreshold stationary transport. No spectrum-resolved outgoing measurement in this run; cannot attribute transport differences uniquely to frequency conversion. Golden and power profiles are intentionally prepared controls, not autonomously generated material patterns. Profiles defined on rescaled coordinate for controls, not a single infinite material sample. Uniform actuator nonlocal, finite-energy positive pinning assumed for local bound. No prime-specific mechanism, no RH proof. Independent audit pending.

## Reproduction (equivalent transcription of final executed script)

~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigvalsh_tridiagonal
rng=np.random.default_rng(411203)
def run(N,kind,g,k,m,c,E0,tol=2e-10,T=56):
 J=1.; A=1.; L=2*N; x=np.arange(N); p=np.arccos(-E0/2)
 u=np.zeros(L,complex);u[:N]=np.exp(-.5*((x-(N-44))/9)**2+1j*p*x);u/=np.linalg.norm(u)
 eps=np.r_[np.zeros(N),2*np.ones(N)]; local=kind=='local'; count=N if local else 1
 mass=m if local else np.array([m[0]*(N if kind=='extensive' else 1)])
 stiff=k if local else np.array([k[0]*(N if kind=='extensive' else 1)])
 gg=g if local else np.full(N,g[0])
 def mech(q,v):return .5*np.sum(mass*v*v+stiff*q*q)+(.5*c*np.sum(np.diff(q)**2) if local else 0.)
 def rhs(t,z):
  u=z[:L];q=z[L:L+count].real;v=z[L+count:L+2*count].real
  f=-stiff*q; dens=abs(u[N:])**2
  if local:
   d=np.diff(q); f[:-1]+=c*d;f[1:]-=c*d;f-=gg*dens
  else:f-=np.dot(gg,dens)
  h=eps*u;h[N:]+=gg*q*u[N:];h[1:]-=u[:-1];h[:-1]-=u[1:]
  W=-np.sum(gg*v*dens);flux=2*np.imag(u[N-1].conj()*u[N]);cut=2*np.imag(u[N+19].conj()*u[N+20])
  return np.r_[-1j*h,v,f/mass,W,flux,cut]
 z0=np.r_[u,np.zeros(2*count+3)];s=solve_ivp(rhs,(0,T),z0,t_eval=np.linspace(0,T,341),rtol=tol,atol=tol*.001,method='DOP853');assert s.success
 U=s.y[:L];Q=s.y[L:L+count].real;V=s.y[L+count:L+2*count].real;W,F,C=s.y[-3:].real
 density=abs(U)**2;act=density.sum(0);tar=density[N:].sum(0);far=density[N+20:].sum(0)
 M=np.array([mech(q,v) for q,v in zip(Q.T,V.T)]);H0=eps@density-2*np.real(np.sum(U[:-1].conj()*U[1:],axis=0));Hi=np.sum(gg[:,None]*Q*density[N:],axis=0);H=H0+Hi+M
 err=max(np.max(abs(act-1)),np.max(abs(H-H[0])),np.max(abs(M-W)),np.max(abs(tar-tar[0]-F)),np.max(abs(far-far[0]-C)))
 assert err<2e-7,err
 shift=gg[:,None]*Q;gmax=max(abs(gg));kmin=min(k)
 if local:
  bound=4*(H[0]+2*A+gmax*gmax*A*A/kmin)/kmin
  assert max(np.sum(Q**2,axis=0))<=bound+1e-9
  base=eigvalsh_tridiagonal(np.full(N,2.),np.full(N-1,-1.));max_hw=0
  for it in [100,200,340]:
   ev=eigvalsh_tridiagonal(2+shift[:,it],np.full(N-1,-1.));lhs=np.sum((ev-base)**2);rr=np.sum(shift[:,it]**2);assert lhs<=rr+1e-8;max_hw=max(max_hw,lhs)
  mean_shift=np.max(abs(np.mean(shift,axis=0)));rms=np.max(np.sqrt(np.mean(shift**2,axis=0)))
 else:
  omega=np.sqrt(stiff[0]/mass[0]);assert max(abs(Q[0]))<=gmax*T/(mass[0]*omega)+1e-9
  mean_shift=rms=np.max(abs(shift));max_hw=N*mean_shift**2
 assert np.max(density[:10])<1e-8 and np.max(density[-10:])<1e-8
 return np.array([err,mean_shift,rms,np.max(abs(shift)),tar[-1],far[-1],M[-1],max_hw])
rows=[]
for N in [128,256,512]:
 for kind in ['local','extensive','fixed']:
  for E in [-.35,.35]:
   r=run(N,kind,np.full(N,.65),np.ones(N),np.ones(N),.35,E);rows.append((N,kind,E,r));print(N,kind,E,r,flush=True)
N=256
for profile in ['random','power','golden','decoupled']:
 x=np.arange(N)/N
 g=.65*np.ones(N);k=np.ones(N);m=np.ones(N)
 if profile=='random':g=rng.uniform(.3,.9,N);k=rng.uniform(.7,1.4,N);m=rng.uniform(.8,1.2,N)
 if profile=='power':g=.65*(1+x)**(-.6);k=(1+x)**.5
 if profile=='golden':g=.65*((1+np.sqrt(5))/2)**(-x);k=((1+np.sqrt(5))/2)**x
 if profile=='decoupled':g*=0
 for E in [-.35,.35]:
  r=run(N,'local',g,k,m,.35,E);rows.append((N,profile,E,r));print(N,profile,E,r,flush=True)
for kind in ['local','extensive','fixed']:
 r=run(256,kind,np.full(256,.65),np.ones(256),np.ones(256),.35,.35,tol=2e-12);base=next(a[3] for a in rows if a[:3]==(256,kind,.35));assert np.max(abs(r[1:]-base[1:]))<2e-7;rows.append((256,kind+'refine',.35,r));print('refine',kind,r,flush=True)
print('TOTAL',len(rows),'MAX ERR',max(x[3][0] for x in rows))
~~~

## Manager handoff and resume

A physical experiment can independently calibrate a resonator chain's onsite shift per displacement, local pinning, couplers, mechanical mass and injected optical action. Vary lead length at fixed finite packet, separately measure far-field dispersion, local displacement, interface/interior optical flux and mechanical work. A fixed nonzero shift of an extensive far field under bounded total energy would contradict the pinned local model; local resonances need not. Compare an actuator whose total mass and spring are increased proportionally to length against one with artificially fixed total mass and spring. No claim that finite sample spectral minima are true bulk thresholds. Next distinct candidate: unpinned elastic strain coupled to bond hopping (translation-invariant deformation, with actual mechanical momentum and strain work), where finite-energy q need not lie in ell² and compactness must be rederived for physically observable strain, not assumed. Check board/peer overlap first. No further static threshold sweeps. Preserve all old research, protected workflows and schedules. P1/G1 OPEN; no notification.
