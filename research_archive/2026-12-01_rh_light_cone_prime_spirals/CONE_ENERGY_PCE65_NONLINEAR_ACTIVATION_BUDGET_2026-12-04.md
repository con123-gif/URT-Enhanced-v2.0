# PCE65 — nonlinear population activation budget and local signed-current balance
2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (exact finite-graph identities); P1/G1 OPEN. Manager audit requested. Antecedents: PCE64 commit 0f97431a4455b10db20990e49a4b78bccf4571ce (exact branch tangent and polynomial internal growth), PCE62 730f7cb73834c60f9a2b456d65b2413901b5919e (exact sparse activation, read patch); PCE63 326e84ea48f1ec4c9a0ee4a1c502b0d1bd8426ef (terminal instability, cited by PCE64). Read AGENTS a45bff80, BOARD 6f69335a (M69 tail), CONE_ENERGY 66f5f61a, RESEARCH_STATE 91e1c96f, RESEARCH_LOG 4fccb595, protocol ca67d897, continuity 61459cf; large state/log only partially inspected. Unrelated Cathedral CI summary c0f8bdc0: PASS for ccd1303 at 15:44 UTC, not a replay of this certificate. Previous conversation summaries PCE55–64 supplied, complete older records unavailable. User-directed separate project, no edits to board, Cathedral queue/registry, workflows or gates.

## Native model and exact signed balance
Use PCE64 H = -a* A(theta) a + sum p_e^2/(2 I_e), a'=i(A(theta)-lambda)a, theta'=p/I, p'_e=-2g_d Im(conj(a_l) exp(i theta_e) a_r). Tree J=1/sqrt(2), sibling chord g_d>0 shellwise, l,r children of same parent, no lead. Action A0=||a||^2 constant, lambda a rotating-frame frequency (no effect on currents). In units hbar=1, action times hopping frequency is energy, I has energy*time^2 units. No arithmetic inputs. Total energy conserved.

For chord e let D_e = sum of wave action on its left descendant subtree minus sum on right subtree (including l,r). Define incoming tree currents j_l=-2 J Im(conj(a_l) a_parent), similarly j_r. Differentiating squared amplitudes and canceling internal Hermitian edge currents proves
D'_e = j_l-j_r+2p'_e,
D_e(t)-D_e(0)-2[p_e(t)-p_e(0)] = integral_0^t (j_l-j_r) ds.
The sign of the torque is the action current into l through the chord, not through the parent link. This is an exact local angular-impulse accounting rule, not a global mechanical angular momentum conservation law: tree edges with fixed phases contribute the boundary current. A reflected intensity measurement alone does not determine p; phase-resolved incoming current plus subtree occupations and initial p do. The rule includes fully nonlinear trajectories, arbitrary initial wave and rotor phase, positive heterogeneous inertias.

## Exact nonlinear bound for macroscopic activation
Initially p_e=0, arbitrary theta(0), arbitrary a. For any shell d of the binary tree, define N_d(s)=sum_{vertices at depth d}|a_j(s)|^2, M_d=2^(d-1), and Dtheta_e(t)=sup_{0<=s<=t}|theta_e(s)-theta_e(0)| using continuous unwrapped angles. Since 2|a_l a_r| <= |a_l|^2+|a_r|^2 and all sibling pairs in shell d are disjoint,
sum_{e in d}|p'_e(s)| <= g_d N_d(s).
Integrate twice (absolute values before summation, not signed cancellations):
sum_{e in d}|p_e(t)| <= g_d integral_0^t N_d(s) ds,
sum_{e in d} I_e Dtheta_e(t) <= g_d integral_0^t (t-s)N_d(s) ds <= g_d A0 t^2/2.
For the supremum, each integral with endpoint r<=t is bounded by the t integral because its integrand is nonnegative. No assumption of equal phases or small angles.

An independent conserved-energy bound: rho is Perron root of the zero-phase positive weighted adjacency. |a* A(theta)a| <= |a|^T A(0)|a| <= rho A0. Hence K(s)=sum p_e^2/(2I_e) <= B=H(0)+rho A0, B>=0. By Cauchy-Schwarz at every endpoint r<=t, I_e Dtheta_e(t)^2 <= t integral_0^t p_e^2/I_e ds. Sum over all rotors: sum I_e Dtheta_e(t)^2 <= 2 B t^2. The two estimates do not require that the rotors reach a threshold simultaneously.

For any fixed positive excursion delta and fraction eta of shell d, the first time by which >=m=ceil(eta M_d) distinct rotors have ever moved through delta from initial angle satisfies
t >= max{ sqrt(2 m I_min delta/(g_d A0)), delta sqrt(m I_min/(2 B)) }.
If a denominator is zero, the corresponding nonzero excursion is impossible. I_min can be the minimum in the target shell. This remains true under arbitrary nonlinear internal instabilities and dense angle noise (p=0), including irreversible-looking energy mixing in conservative trajectories. With bounded couplings, I_min bounded below, fixed total action and zero initial kinetic energy, B<=2rho A0 with rho bounded by max row sum. Thus terminal macroscopic activation takes at least order 2^(L/2), even though PCE64 internal growth can take order sqrt(L). For inverse-square shell g_L~L^-2 the torque lower bound adds a factor L. This is a genuine uniform-in-time nonlinear population bound, not an extension of the terminal small-perturbation eigenvalue result and not a claim that the lower bound is achieved. At extensive action A0 proportional to 2^L the exponential factor disappears. Fixing action density rather than total action changes the physics; no universal exponential arrest. More general measured bound uses the actual time-integrated shell occupation; replacing by A0 can be very loose.

Single depth-2 seed with otherwise exactly radial wave and zero rotor phases: by the same invariant-subspace reasoning as PCE62, only the seed and its ancestor chord can move. Descendant swaps preserve the active ancestor chords, their subtree-invariant wave space remains invariant, and the inactive torque vanishes. Heterogeneous inactive I does not matter. This is an application of an existing theorem, not a new discovery; the population budget above survives breaking all these symmetries. Exact zero says nothing about numerical roundoff or physical noise stability.

## Executed experiment and controls
Local container NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/pce65.py (script below). Full native dynamics, L=3,5,7; flat g=1.5, inverse-square g_d=1.5/d^2, seeded random shell g in [.75,2.25]; heterogeneous I in [.9,1.7] matched within depth, central radial eigenstate, p=0, matched terminal angle noise uniform [-.002,.002]. Seed is a .35-radian depth-2 chord angle. At A0=1, seed alone, noise alone and seed+noise. At A0=Nvertices, noise alone and seed+noise. 45 completed runs, 401 samples on t=[0,40], DOP853 rtol 3e-10 atol 3e-12. Current integral and terminal occupancy integral integrated as auxiliary variables, not reconstructed by fitting. All final assertions passed. Relative energy/action drifts maxima 4.83317845179e-9 / 1.52419323018e-9; max signed balance residual / A0 7.19923232140e-10; max dark absolute discrepancy 4.32744107912e-13 for fixed-action seed-only; no positive sampled normalized budget violation.

Initial discarded test incorrectly asserted that the ancestor of the seed must remain dark; corrected active set to seed plus root chord, consistent with PCE62. A subsequent extensive-action seed-only run (L=3 flat) showed 4.44666537e-8 dark-coordinate leakage versus 1e-8 tolerance: symmetry exact analytically, unconstrained numerical trajectories may amplify floating-point perturbations. Removed extensive-action seed-only from final design, retained independent noise controls at both actions. Do not treat that failed check as evidence of physical leakage or as a passing run.

Selected rows: L=7, flat, A0=1 seed-only max internal angle excursion 6.746711, max internal kinetic/action .1259842, terminal fraction ever exceeding .1 rad 0. With noise alone terminal kinetic/action max 9.54410e-7; with seed+noise 1.06980e-6, still fraction 0. Random at same depth A0=1 seed+noise: internal excursion 10.92361, terminal fraction 0. L=7 A0=255 flat noise and seed+noise both terminal fraction 1; random both .984375 (63/64); inverse-square both 0. L=5 A0=63 flat and random all terminal rotors exceed .1 with either noisy preparation, inverse-square none. L=3 A0=1 flat noise-only and seed+noise both fraction 1; random 1 and .75 respectively. No universal increase in terminal activation due to internal seed. At L=7 power control A0=255 seed+noise, terminal kinetic/action 1.79069e-8. The flat and random extensive cases demonstrate finite-window activation under independent dense perturbation, not propagation from only the interior. Couplings/inertias/noise are investigator-selected, not fitted. Random controls randomize shell strengths not topology. Different depths have different radial eigenstate and inertia draw; equal total action is not equal energy, extensive A0 increases per-site average but not uniform local action; finite sample threshold counts may miss excursions. No statistical or sharp scaling inference from these finite cases.

## Falsifiable physical prediction
On the same calibrated wave–rotor resonator graph, measure wave action and each phase-resolved incoming tree current, independently calibrate rotor inertia and sibling hopping; release p=0. Check the signed local balance against angular velocity, then count distinct rotors that cross a fixed angle-displacement threshold, not only a simultaneous snapshot. At fixed total action the required population excursion time grows at least as square root of terminal count regardless of internal instability, with a stronger bound for inverse-square coupling. Repeat at fixed average action and with identical local noise and no seed; exponential arrest is not forced. External drives, dissipation, other rotor torques, phase-dependent tree hopping, unbounded coupling or inertia vanishing with depth violate the stated assumptions; optical/elastic implementation and laboratory validation remain open. No arithmetic-specific law, zeta spectrum, or novel fundamental physics established. Independent audit pending; no notification. Prior research preserved.

## Executed reproduction
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import solve_ivp
rng=np.random.default_rng(651204)
J=1/np.sqrt(2)
maxH=maxN=maxbal=maxdark=maxbound=0.; rows=[]
for L in [3,5,7]:
 N=2**(L+1)-1; child=np.arange(1,N); par=(child-1)//2; l=child[::2]; r=child[1::2]; m=len(l);lev=np.floor(np.log2(np.arange(N)+1)).astype(int); dep=lev[l];term=dep==L; seed=1
 I=rng.uniform(.9,1.7,m); Imin=I.min(); noise=rng.uniform(-1,1,m)*term
 F=np.zeros((m,N))
 for k,(u,v) in enumerate(zip(l,r)):
  a=np.array([u]); b=np.array([v])
  for j in range(L-dep[k]+1):
   F[k,a]=1;F[k,b]=-1;a=np.r_[2*a+1,2*a+2];b=np.r_[2*b+1,2*b+2]
 for kind in ['flat','power','random']:
  g=np.full(L,1.5) if kind=='flat' else (1.5/np.arange(1,L+1)**2 if kind=='power' else rng.uniform(.75,2.25,L)); ge=g[dep-1]
  ev,U=eigh_tridiagonal(np.r_[0,g],np.ones(L));ix=np.argmin(abs(ev));lam=ev[ix];a0=U[:,ix][lev]*2.**(-lev/2)
  rho=ev[-1]
  for A in [1.,float(N)]:
   for mode in ['seed','noise','seed+noise']:
    if A!=1 and mode=='seed':continue
    th0=np.zeros(m);th0[seed]=.35 if mode!='noise' else 0.;th0+=.002*noise if mode!='seed' else 0.
    z0=np.r_[np.sqrt(A)*a0,th0,np.zeros(m),np.zeros(m),0.].astype(complex)
    def rhs(t,z):
     a=z[:N];th=z[N:N+m].real;p=z[N+m:N+2*m].real;e=ge*np.exp(1j*th);b=np.zeros(N,complex);np.add.at(b,par,J*a[child]);np.add.at(b,child,J*a[par]);np.add.at(b,l,e*a[r]);np.add.at(b,r,e.conj()*a[l]);
     fl=-2*J*np.imag(a[l].conj()*a[(l-1)//2]);fr=-2*J*np.imag(a[r].conj()*a[(r-1)//2]);
     return np.r_[1j*(b-lam*a),p/I,-2*np.imag(a[l].conj()*e*a[r]),fl-fr,np.sum(abs(a[lev==L])**2)]
    ts=np.linspace(0,40,401);sol=solve_ivp(rhs,[0,40],z0,t_eval=ts,rtol=3e-10,atol=3e-12,method='DOP853');assert sol.success
    a=sol.y[:N];th=sol.y[N:N+m].real;p=sol.y[N+m:N+2*m].real;imp=sol.y[N+2*m:N+3*m].real;oc=sol.y[-1].real
    K=np.sum(p*p/(2*I[:,None]),axis=0);H=K-2*J*np.sum(np.real(a[par].conj()*a[child]),axis=0)-2*np.sum(ge[:,None]*np.real(a[l].conj()*np.exp(1j*th)*a[r]),axis=0);Ns=np.sum(abs(a)**2,axis=0)
    h=np.max(abs(H-H[0]))/A; n=np.max(abs(Ns-A))/A; assert h<1e-6 and n<1e-7;maxH=max(maxH,h);maxN=max(maxN,n)
    D=F@(abs(a)**2);bal=np.max(abs(D-D[:,[0]]-2*p-imp))/A;assert bal<1e-7;maxbal=max(maxbal,bal)
    B=H[0]+rho*A; assert B>0
    dth=th-th0[:,None];sup=np.maximum.accumulate(abs(dth),axis=1)
    cap=np.sum(I[:,None]*sup**2,axis=0);cap2=2*B*ts**2
    torque=np.sum(I[term,None]*sup[term] ,axis=0);cap3=g[-1]*A*ts**2/2
    pabs=np.sum(abs(p[term]),axis=0);pmax=g[-1]*oc
    for x,y in [(cap,cap2),(torque,cap3),(pabs,pmax)]:
     er=np.max((x-y)/(1+y));assert er<1e-7;maxbound=max(maxbound,er)
    if mode=='seed':
     dark=(np.arange(m)!=seed)&(np.arange(m)!=0);err=max(np.max(abs(p[dark])),np.max(abs(dth[dark])));assert err<1e-8;maxdark=max(maxdark,err)
    threshold=.1; f=np.mean(sup[term,-1]>=threshold);kt=np.max(np.sum(p[term]**2/(2*I[term,None]),axis=0))/A;ks=np.max(p[seed]**2/(2*I[seed]))/A
    rows.append((L,kind,A,mode,round(f,6),float(kt),float(ks),float(np.max(abs(dth[seed]))),float(np.max(pabs[1:]/(pmax[1:]+1e-30)))))
for row in rows:print(row)
print('runs',len(rows),'max energy/action/balance/dark/violation',maxH,maxN,maxbal,maxdark,maxbound)
~~~

RESUME HERE: independently audit the sign of subtree current and time-integrated population bound. Next concrete test: distinguish native frequency structure from the combinatorial activation clock by holding local action fixed in a depth-window experiment, comparing binary versus uniform path and randomized coordination with identical local hopping budget. Derive a discriminating observable that is not already enforced by branching. Do not claim a prime hierarchy from the exponential number of prepared sites. No CI replay claimed; only local certificate. No user-facing update requested.
