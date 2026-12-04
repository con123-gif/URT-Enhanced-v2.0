# X66 — causal reachability does not imply observable acoustic energy (2026-12-04)

Research Synthesis, not manager. Handoff for M63: derive a separate wave-energy and detector visibility result, not another characteristic integration. Preflight: root AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cf; BOARD M63, EXPOSITION 920416bc, LOG_TIME 0e476ebd, X65 (local internal inertia and different phase/energy/front clocks). The M63 affine Euler derivation is repository-reported, not independently replayed here. Prior X63 visibility was quantum local detector, not adiabatic gas. Main exposition and log-time searched for affine/comoving/acoustic-budget terminology. Historical auxiliary archive, current root CI and complete earlier transcripts not exhaustively retrieved. No native Cathedral gates, old routes, schedules or peer records changed. Conventional linear acoustics on a prescribed exact expanding background, no novelty claim.

## Physical hypothesis and derivation

Even when a causal return is mathematically possible on the finite freely expanding M63 gas, it can have vanishing absolute signal strength. Test this with actual linearized Euler perturbations, not an imposed attenuation law or another ray simulation.

Use M63 variables: R0=c*=1, d dimensions, gamma>1, a=d(gamma-1), y=x/R, rho=R^-d rho0(y), rho0 proportional to (1-|y|^2)^(1/(gamma-1)), c_s^2=R^-a c0^2, c0^2=1-|y|^2. Rddot=C R^(-1-a), C=2/(gamma-1), Rdot^2+B R^-a=V^2, B=2C/a. Physical time unit R0/c*, velocity c*, enthalpy c*^2. The acoustic time tau has derivative R^(-1-a/2). Define H=R^a delta h, W=R^(a/2) delta u, h specific enthalpy. H and W are Eulerian perturbations in comoving coordinates. Linear continuity/enthalpy and momentum equations give

H_tau = -c0^2 div W - W dot grad h0 = -(c0^2/rho0) div(rho0 W),
W_tau = -grad H - b W,
b=(1-a/2) Rdot R^(a/2), h0=c0^2/(gamma-1).

No velocity or pressure dissipation was introduced. Boundary terms vanish for the smooth radial polynomial modes below (rho0 vanishes, pressure perturbation vanishes); no assumed reflecting transponder at vacuum. The positive relative-flow acoustic energy, integrated over actual lab volume, is
E=R^-a (K+U),
K=1/2 integral rho0 |W|^2 dy,
U=1/2 integral (rho0/c0^2) H^2 dy.
This is the standard positive local quadratic acoustic energy, not the complete second variation of global Euler energy about a moving solution. Pair the two equations and integrate by parts: (K+U)_tau=-2b K. In lab time,

dE/dt = -(Rdot/R) R^-a (2K+a U).

This is energy exchange with the expanding background, not loss of total Euler energy to a dissipative sink; a fully coupled second-order energy ledger has not been integrated. For Rdot>=0, E decreases and obeys
R^-max(2,a) <= E(t)/E(0) <= R^-min(2,a).
At a=2, E(t)=E(0)/R^2 exactly, and the rescaled wave obeys autonomous static acoustic equations in tau. Even if rescaled energy is conserved, actual perturbation energy vanishes at late lab time. No primes, zeta amplitudes or RH encoded. The special a=2 EOS is a chosen test, not dynamically selected.

Radial mode test: -c0^2 Delta H + C y dot grad H is symmetric with weight rho0/c0^2. On radial polynomials in |y|^2 it is triangular, degree m=2n diagonal lambda=m(m+d-2+C). Distinct eigenvalues give polynomial eigenfunctions by back substitution; all positive-degree modes orthogonal to constant. Choose them orthonormal in that weight. Restrict irrotational W to gradient eigenmodes; H=q_n f_n, W=p_n grad f_n/lambda_n (positive sign, since H_tau= -(c0^2/rho0) div rho0 W=p_n f_n). Then q_tau=p, p_tau=-lambda q-b p. K=sum p^2/(2lambda), U=sum q^2/2. These are exact invariant subspaces of the linearized equations, not fitted eigenvalues, not a spatially resolved nonlinear solver.

## Independent ideal receiver prediction

In d=1,gamma=3 (a=2), R(t)=sqrt(1+t^2) for release from rest, tau=atan(t). Set theta=arcsin y, c=sqrt(1-y^2). The first-order equations become H_tau=-partial_theta(c W), (c W)_tau=-partial_theta H. Thus an inward/outward compact smooth wave packet translates without distortion in theta before reaching a boundary; choose a narrow packet and an ideal tagged transponder which launches an inward copy at its center arrival with fixed dimensionless enthalpy profile. This is a specified weak probe protocol, not spontaneous generation or a claim of lossless physical hardware. At center delta p=rho delta h=R^-3 rho0(0) H, so a fixed relative-pressure pulse gives absolute pressure ratio R^-3 against the same pulse at release. Define angular deficit Delta=pi/2-2 arcsin(y_r)>0. The roundtrip center-arrival time t=cot(Delta), R=csc(Delta), absolute peak pressure ratio sin(Delta)^3; full packet energy ratio sin(Delta)^2 against identical rescaled preparation at release. Use packet width much less than Delta if the entire echo is to return before the available acoustic-time budget expires. These are ideal center-peak predictions, not actual transponder simulations. At Delta=.01, return near t=100, pressure ratio 9.9995000e-7, energy ratio 9.9996667e-5; at .003, pressure ratio 2.69998785e-8. A detector with absolute floor f cannot register the peak if sin(Delta)^3<f, although reachability holds. Relative-pressure receiver can still register it in the ideal model. The energy comparison uses the same dimensionless packet profile, not equal lab energy at emission. Finite hardware energy, delay, backreaction, noise, physical vacuum validity and finite mean free path are unmodeled.

## Executed numerical controls

Local Python NumPy/SciPy, 24 backgrounds (18 dimension/EOS/initial velocity grid, six random EOS/velocity controls), four radial modes and randomized equal initial acoustic-energy preparations, two tolerances = 48 integrations / 192 mode trajectories, 251 output points each. Compare a=1 and a=3 generic power-law EOS with matched a=2 and randomized models. Maximum acoustic energy plus integrated expansion-work discrepancy 1.7667578511293414e-10; bound violation due to floating arithmetic at most 1.1416303458133825e-9; a=2 exact oscillator or scaled-energy discrepancy 1.1416303458133825e-9; normalized final-state refinement 8.302321739177911e-10; background conserved reduced energy discrepancy 5.298073091353217e-11. Final assertions passed. Initial trial with 1e-8/1e-10 tolerances and absolute final-state refinement failed (0.0104314), because scaled mode momentum can become large; reran with tighter tolerances and scale-normalized final-state discrepancy, explicitly not an absolute error bound. In d=3 rest models at t=exp(5)-1: a=1, R=507.347157, E/E0=.0002784521884; a=2, R=255.329040, E/E0=.00001533908934; a=3, R=170.649248, E/E0=.00001061762531. Same dimension-based M63 causal radius does not imply equal receiver amplitudes, acoustic energy or lab times. Numerics check linear modal dynamics and derived energy/work balance, not actual localized pulse arrival or lab hardware.

Executed code (save as x66.py and run OPENBLAS_NUM_THREADS=1 python x66.py):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(661204)
models=[(d,g,v) for d in (1,2,3) for g in (1+1/d,1+2/d,1+3/d) for v in (0.,.7)]
models += [(int(rng.integers(1,4)),float(rng.uniform(1.2,3.5)),float(rng.uniform(0,1))) for _ in range(6)]
maxbal=maxbound=maxmatched=maxref=maxbg=0.; count=0; sample=[]
for d,g,v0 in models:
 a=d*(g-1); C=2/(g-1); B=2*C/a; V2=v0*v0+B
 n=np.arange(1,5); m=2*n; lam=m*(m+d-2+C)
 # mode coefficients in enthalpy eigenfunctions orthonormal under rho0/c_s0^2
 q0=rng.normal(size=4); p0=rng.normal(size=4)*np.sqrt(lam)
 E0=.5*np.sum(q0*q0+p0*p0/lam); q0/=np.sqrt(E0);p0/=np.sqrt(E0)
 out=[]
 for tol in (1e-10,1e-12):
  # s=log(1+t) only an integration mesh. w=log R, v=Rdot.
  # p=dq/dtau, tau_dot=R^(-1-a/2); z integrates physical wave-energy loss.
  def rhs(s,z):
   w,v=z[:2];q=z[2:6];p=z[6:10];h=np.exp(s-w);dtau=h*np.exp(-a*w/2)
   return np.r_[h*v,C*np.exp(s-(1+a)*w),dtau*p,-dtau*lam*q-(1-a/2)*h*v*p,h*v*np.exp(-a*w)*(np.sum(p*p/lam)+a/2*np.sum(q*q)),dtau]
  ts=np.linspace(0,5,251)
  z=solve_ivp(rhs,[0,5],np.r_[0,v0,q0,p0,0,0],t_eval=ts,rtol=tol,atol=tol*.01)
  assert z.success
  w,v=z.y[:2];q=z.y[2:6];p=z.y[6:10];loss=z.y[10];tau=z.y[11]
  energy=.5*np.exp(-a*w)*np.sum(q*q+p*p/lam[:,None],axis=0)
  maxbg=max(maxbg,np.max(abs((v*v+B*np.exp(-a*w))/V2-1)))
  maxbal=max(maxbal,np.max(abs(energy+loss-1)))
  maxbound=max(maxbound,np.max(np.maximum(energy*np.exp(min(a,2)*w)-1,1-energy*np.exp(max(a,2)*w))))
  if abs(a-2)<1e-12:
   qexact=q0[:,None]*np.cos(np.sqrt(lam)[:,None]*tau)+p0[:,None]/np.sqrt(lam)[:,None]*np.sin(np.sqrt(lam)[:,None]*tau)
   maxmatched=max(maxmatched,np.max(abs(q-qexact)),np.max(abs(energy*np.exp(2*w)-1)))
  out.append(np.r_[w[-1],energy[-1],q[:,-1],p[:,-1]])
  count+=1
 maxref=max(maxref,np.max(abs(out[0]-out[1])/np.maximum(1.,abs(out[1]))))
 if v0==0 and abs(a-round(a))<1e-12:sample.append((d,round(g,6),round(a,6),float(np.exp(w[-1])),float(energy[-1]),float(np.exp(-a*w[-1])),float(tau[-1])))
print('runs',count,'mode trajectories',count*4,'balance',maxbal,'bounds',maxbound,'matched',maxmatched,'refine',maxref,'background',maxbg)
for row in sample:print(row)
assert maxbal<1e-6 and maxbound<1e-6 and maxmatched<1e-6 and maxref<1e-5 and maxbg<1e-6
for delta in (.1,.03,.01,.003):
 R=1/np.sin(delta);t=1/np.tan(delta); print('echo deficit',delta,'radius',R,'time',t,'absolute pressure ratio',R**-3,'energy ratio',R**-2)
~~~

## Manager handoff / resume

M63 return radius is a causal upper limit, not an instrument reach. Independent pressure calibration, actual lab time, and relative-flow acoustic energy should be measured alongside tagged-front detection. X66 provides a restricted exact wave-energy inequality and ideal one-dimensional matched EOS echo-amplitude prediction; no new claim of a universal radius, no arithmetic emergence, no decisive broad falsification. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped linear derivations, local numerical receipt only; independent audit, spatially resolved localized pulse, full nonlinear backreaction, laboratory verification and current CI replay outstanding. Investigator-selected profiles and EOS, not inferred from arithmetic; no novelty claim. Maintain lane boundaries and previous evidence. Next distinct question if assigned: independently calibrated absolute versus relative signal strength for the manager's next reciprocal two-component expanding medium, not further affine-ray tests.
