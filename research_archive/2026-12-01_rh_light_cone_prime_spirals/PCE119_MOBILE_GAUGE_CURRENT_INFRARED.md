# PCE119 — reciprocal gauge backreaction enforces an infrared current zero
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped finite Hamiltonian theorem and executed sandbox checks; P1/G1 OPEN. Manager audit requested. PCE118 (0ab5023c) established nonlinear transverse instability in the chord-only rotor model; CONE_ENERGY.md (66f5f61a) derived the minimum Hessian and cycle screening. Here the new premise is freely mobile phase rotors on every edge (or the subset whose current is measured), rather than frozen tree phases. The observable is signed transport, not frequency gaps or stationary stiffness. Root AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD M124 e2842edc inspected; prior Cathedral CI run 47710191232 PASS at 14cd528 predates this work. Historical/auxiliary retrieval incomplete. No claim of literature priority. Earlier FPUT/triad literature searched as alternate route but not pursued because board records overlapping work. No old files, gates, registry, workflows or schedules changed.

## Exact transport obstruction and physical prediction
Finite undirected graph with chosen orientation u->v on each edge, positive g_e,I_e; canonical wave a and edge rotor theta,P. H=-2 sum_e g_e Re(a_u* exp(i theta_e) a_v)+sum_e P_e²/(2I_e). Wave adot=i A(theta)a, theta_dot=P/I, Pdot=J_e=-2g_e Im(a_u* exp(i theta_e)a_v). Dimensionless units as PCE118; physical time unit action_ref/J_ref, inertia unit action_ref²/J_ref, wave norm in reference occupation units. J defined as torque/current in these conventions; with incidence B(src=-1,dst=+1), physical oriented wave transport is -J. Autonomous Hamiltonian conserves H and N=sum |a|². Direct continuity gives n_dot=-B J, hence local charges Q=n+B P are exactly conserved (also if some edges frozen, provided their currents are included separately in continuity; local Q conservation claimed only for all-mobile case).

Let dmax=max_v sum_{edges incident v} g_e. Because 2|a_u a_v|<=|a_u|²+|a_v|², wave energy >=-N dmax, so K=H+N dmax>=0 and sum P²/(2I)<=K. For any mobile edge, over ANY interval [s,s+T],
 integral J_e dt = P_e(s+T)-P_e(s),
 |average J_e| <= 2 sqrt(2 I_e K)/T.
More generally for a fixed real edge vector c,
 |integral c^T J dt|<=2 sqrt(2 K sum c_e² I_e).
This follows by weighted Cauchy-Schwarz at each endpoint. It applies to cycle circulation as well as cuts, independent of chaotic motion, nonlinear mode transfer, graph geometry and initial phases. All mobile currents have vanishing infinite-time signed DC, not necessarily vanishing RMS or energy transport. Finite-energy proof does not require ergodicity or thermalization. On a thermodynamic sequence K may grow; no uniform infinite-system conclusion without a suitable local moment bound.

For an invariant probability ensemble on a finite fixed N,H shell, P is bounded and its time derivative J bounded and continuous, so it is mean-square differentiable by dominated convergence. Let mu_P be the positive spectral measure of centered P_e, with covariance convention C_P(t)=int exp(i omega t) dmu_P(omega). The unitary time-shift group of the invariant measure gives mu_J(domega)=omega² mu_P(domega) by the generator or difference quotients in L². The stationary mean J is zero by invariance. Consequently mu_J([-Omega,Omega])<=Omega² Var(P_e)<=2I_e K Omega²; no atom at zero and no infrared divergent current density if a regular power-law density is postulated (density exponent must exceed 1 for a nonzero asymptotic pure power, because mu_P has finite mass off zero). No pointwise density bound, universal spectral exponent equality, or existence of such a stationary density asserted. Same argument for fixed linear combinations with bound 2K sum c_e²I_e. This is a physical signed-response zero induced by backreaction, not RH's critical line and not a proof about zeta. For finite nonstationary data use any differentiable taper w vanishing at endpoints: int w J exp(-i omega t) dt=int (i omega w-w') P exp(-i omega t) dt. Omitting the w' term can produce spurious low-frequency apparent current.

Countercontrol: a uniform Nsite ring with all phases clamped at zero, wave a_j=exp(i k j+i 2g cos(k)t), k=2pi/Nsite, has constant J=-2g sin(k) at unit occupation, nonzero for Nsite>=3. Wave H and norm conserved; clamps carry torque without doing work at fixed angle. Releasing identical rotors at theta=P=0 preserves uniform Bloch occupation and identical rotor coordinates; theta''=-(2g/I) sin(k+theta) exactly (pendulum), J=Pdot, no DC. Thus conservative wave geometry alone cannot select this current spectral zero: whether phase variables dynamically recoil is a measurable physical distinction. No external clock or zeta amplitude is imposed. This is standard canonical backreaction, not a discovery of a fundamental universal law.

Laboratory discriminator: phase-controlled wave ring/reciprocal rotor analogue; measure occupations, calibrated angular momentum, and signed edge torque; compare clamped phase and freely moving phase under identical initial wave. Check local Q, endpoint impulse, tapered spectral identity, and independently estimate low-frequency current mass in a stationary ensemble. No assumption that an arbitrary single trajectory samples such an ensemble. Dissipation, baths, driving, unbounded field energy and missing phase degrees may invalidate the bound; no lab or thermodynamic validation. Parameters, graph, controls and tolerances investigator-selected without fitting.

## Executed certificate
Local container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, /tmp/pce119.py, exit 0. Nine full nonlinear all-edge-mobile trajectories (7 vertices, 10 edges; three material profiles x three preparations), 36 window impulse tests (10 edges each), 180 tapered complex frequency tests (10 edges each). Uniform, generic power-law distance/inertia, and seed-119 randomized material controls; power/random are not matched total stiffness; no comparison claims controlled for this. Max absolute energy drift 1.834140705980758e-08, max local charge drift 1.6138563818657303e-09, impulse quadrature error 1.9952810514922703e-09, tapered spectral identity error 2.645581521638655e-10. Final T=64 signed mean-current vector norms respectively .0568481,.0319514,.0788305 (uniform), .0246651,.0610782,.0323955 (power), .0280290,.0432723,.0392300 (random). Instantaneous max |J| ranged 2.70755–6.68986. Clamped control exact DC -1.5636629649360596, independent reduced mobile ring pendulum numerical mean .017316707258178788 over T=64, pendulum energy discrepancy 1.40649e-10. The latter is a reduced exact invariant-ring equation, not an additional full graph simulation. All assertions passed. No stationary spectral mass empirically estimated; stationary statement is analytic. No claim of observed power-law density or prime spectrum. Independent audit and fresh CI not done.

Executed replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp, simpson
rng=np.random.default_rng(119)
nn=7; u=np.r_[np.arange(nn),[0,1,2]];v=np.r_[np.roll(np.arange(nn),-1),[3,4,5]];m=len(u)
n=nn
B=np.zeros((n,m));B[u,np.arange(m)]=-1;B[v,np.arange(m)]=1
profiles={'uniform':(np.ones(m),np.ones(m)), 'power':((1+np.minimum(abs(u-v),n-abs(u-v)))**(-.7), (1+np.arange(m))**.4),'random':(rng.uniform(.5,1.5,m),rng.uniform(.5,1.5,m))}
maxH=maxQ=maxJ=maxF=0.;rows=0
for name,(g,I) in profiles.items():
 for prep in range(3):
  a0=np.exp(2j*np.pi*np.arange(n)/n) if prep==0 else rng.normal(size=n)+1j*rng.normal(size=n)
  a0*=np.sqrt(n/np.vdot(a0,a0).real); th0=np.zeros(m) if prep==0 else rng.uniform(-np.pi,np.pi,m);P0=np.zeros(m) if prep==0 else rng.uniform(-.5,.5,m)
  def rhs(t,y):
   a=y[:n]+1j*y[n:2*n];th=y[2*n:2*n+m];P=y[2*n+m:];z=g*np.exp(1j*th);da=np.zeros(n,complex)
   np.add.at(da,u,1j*z*a[v]);np.add.at(da,v,1j*z.conj()*a[u]);J=-2*np.imag(a[u].conj()*z*a[v]);return np.r_[da.real,da.imag,P/I,J]
  t=np.linspace(0,64,16385);s=solve_ivp(rhs,[0,64],np.r_[a0.real,a0.imag,th0,P0],t_eval=t,rtol=2e-10,atol=2e-12,method='DOP853');assert s.success
  a=s.y[:n]+1j*s.y[n:2*n];th=s.y[2*n:2*n+m];P=s.y[2*n+m:];z=g[:,None]*np.exp(1j*th);J=-2*np.imag(a[u].conj()*z*a[v]);H=-2*np.real(a[u].conj()*z*a[v]).sum(0)+.5*(P**2/I[:,None]).sum(0);Q=abs(a)**2+B@P
  eH=np.max(abs(H-H[0]));eQ=np.max(abs(Q-Q[:,0,None]));maxH=max(maxH,eH);maxQ=max(maxQ,eQ);assert eH<1e-6 and eQ<1e-6
  deg=np.bincount(np.r_[u,v],weights=np.r_[g,g],minlength=n);Kmax=H[0]+n*max(deg);assert Kmax>=0
  assert np.max(.5*(P**2/I[:,None]).sum(0))<=Kmax+1e-7
  for T in [8,16,32,64]:
   k=int(T*256)+1;tt=t[:k];p=P[:,:k];j=J[:,:k];delta=p[:,-1]-p[:,0];integ=simpson(j,x=tt,axis=1);err=np.max(abs(integ-delta));maxJ=max(maxJ,err);assert err<2e-6
   assert np.all(abs(integ/T)<=2*np.sqrt(2*I*Kmax)/T+2e-6)
   w=np.sin(np.pi*tt/T)**2;wp=np.pi/T*np.sin(2*np.pi*tt/T)
   for f in [0,1/T,2/T,.25,1.]:
    phase=np.exp(-1j*f*tt);L=simpson(j*w*phase,x=tt,axis=1);R=simpson(p*(1j*f*w-wp)*phase,x=tt,axis=1);err=np.max(abs(L-R));maxF=max(maxF,err);assert err<3e-6
   rows+=1
  print(name,prep,'H drift',eH,'charge drift',eQ,'mean current T64',np.linalg.norm(integ/64),'max instantaneous',np.max(abs(J)))
N=7;k=2*np.pi/N;g=I=1.;t=np.linspace(0,64,16385)
def pend(t,y):return [y[1]/I,-2*g*np.sin(k+y[0])]
s=solve_ivp(pend,[0,64],[0.,0.],t_eval=t,rtol=2e-11,atol=2e-13,method='DOP853');assert s.success
j=-2*np.sin(k+s.y[0]);clamp=-2*np.sin(k);assert abs(simpson(j,x=t)/64-s.y[1,-1]/64)<1e-8
print('clamped DC',clamp,'mobile mean',simpson(j,x=t)/64,'pendulum max drift',np.max(abs(-2*np.cos(k+s.y[0])+.5*s.y[1]**2+2*np.cos(k))))
print('rows',rows,'maxH,Q,J,F',maxH,maxQ,maxJ,maxF)
~~~
(The replay above differs from executed file only in an equivalent nn alias and omitted comments.)

RESUME HERE: exact signed-current infrared suppression does not constrain the energy-current spectrum or generate prime frequencies. Next use local energy continuity to derive a genuinely distinct energy-transport observable and determine whether it inherits suppression or not, with clamped and mobile controls, rather than repeating torque spectra. No substantial RH-specific physical discovery or broad decisive falsification; no notification warranted. Manager audit requested via this note.
