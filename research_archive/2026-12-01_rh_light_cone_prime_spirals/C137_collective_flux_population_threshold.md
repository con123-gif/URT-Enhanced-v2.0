# C137 — reciprocal collective flux, exact mixed-population threshold (2026-12-07)

Exact Certification lane, manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for this finite Hamiltonian. P1/G1 OPEN. Preflight: root AGENTS, state, log, protocol, continuity, BOARD through M133, C136 and PCE35/36. Cathedral CI summary 07:53:33 UTC PASS for bdb986f is unrelated. Manager repeats M128 and M127 tasks already completed in C132/C131; no duplicate of M133. The board search and PCE35/36 show autonomous excited-state flux bifurcation already established with elastic hopping and transverse instabilities. This is an independent simpler fixed-hopping specialization with arbitrary symmetric modal populations, not a new mechanism or a literature novelty claim. Full auxiliary and historical retrieval incomplete. No arithmetic inputs or fitted constants.

## Hypothesis and exact discrimination

Can an initially unbiased collective phase field develop a nonzero loop phase via reciprocal wave work, and does a conserved wave inventory fix the stability threshold? N=16 in tests, arbitrary even N in formula. Ring of identical resonators with normalized complex amplitudes b_j; collective real phase per link x, conjugate p. Let H_w(x)b=4b-J(exp(-ix)b_(j+1)+exp(ix)b_(j-1)), J=1 in tests. Total dimensionless energy H=p²/(2I)+kappa*x²/2+b†H_w(x)b. Equations i bdot=H_w b, xdot=p/I, pdot=-kappa*x-b†H_w' b. This is a lossless effective semiclassical resonator/inductive field model with specified uniform Peierls coupling, not a microscopic gauge theory. In physical units choose frequency Omega and action S, energy S*Omega*H, time tau=Omega*t; I,kappa dimensionless inertial and stiffness coefficients, physical effective inertia S*I/Omega, stiffness S*Omega*kappa for phase x. Total loop phase N*x, so calibrating inductive energy in total flux requires kappa/N². No external drive after preparation.

The same Fourier basis diagonalizes H_w(x) for all x, hence n_k=|a_k|² independently conserved, total action A=sum n_k. Frequency eigenvalues 4-2J cos(k-x) (k=2pi*j/N). For symmetric populations n_k=n_-k, C=sum n_k cos k, Sine=sum n_k sin k=0. Exact reduced potential U=kappa*x²/2-2J*C*cos x plus constant. x=0 stationary. Curvature K=kappa+2J*C. If C>=0, K>0; if C<0, define beta=-2J*C. For kappa>=beta, no nonzero stationary solution because |sin x|<|x| for x!=0. For 0<kappa<beta, one positive solution xe in (0,pi) of sin(xe)/xe=kappa/beta, unique by monotonicity there; corresponding negative solution, both local minima, K_e=kappa-beta*cos(xe)>0. Additional remote stationary points not excluded at small kappa. Near onset xe~sqrt(6*(1-kappa/beta)), squared small-signal frequency K_e/I~2*(beta-kappa)/I. At x=0 below threshold growth rate sqrt((beta-kappa)/I). The exact zero initial condition remains zero; tiny symmetric perturbations grow with either sign; conservative evolution does not settle at minima without dissipation. H and A conserved, individual mode populations frozen because all H_w commute, so no redistribution or autonomous selection of C. In the fixed-hopping model C=+A for lowest mode and -A for highest; threshold is prepared wave inventory and material dependent, not a universal critical value. Even same A and bare geometry yield different curvature. Complete spectroscopy at x=0 may infer C from wave energy, so this is NOT a matched total energy counterexample. Loop phase and reciprocal power dE_w/dtau=xdot*b†H_w' b are independent observables; measure phase and mode occupations, independently calibrate I,kappa,J, test softening and instability against prepared symmetric populations. Local mechanical reservoir work is the negative of wave work. No finite-speed Maxwell claim, no loss, no arithmetic spectrum, no RH proof.

## Executed local certificate

OPENBLAS_NUM_THREADS=1 python /tmp/c137.py, NumPy/SciPy DOP853, exit 0 on two executions (second adds seed growth check). Ten parameter/profile configurations, each one reduced integration plus two full site-space integrations at rtol 1e-8,1e-10. Plus four small-seed reduced integrations. N=16,J=I=A=1, baseline frequency 4, time 0..60, 601 samples, random phase seed 137. At kappa=1 top mode C=-1, xe=1.895494267034061, small-signal freq=1.2798613394760348; bottom C=1 freq=1.7320508075688772; uniform C approximately zero freq=1; power-law C=.6137522714898551 freq=1.4924826776146216; symmetrized random C=.011053442444084238 freq=1.0109930192084258. Top kappa=1.9,1.99,1.999 gives xe=.5519109786223101,.1733352333962865,.05477636445479578 and frequencies .44379246972881375,.1413150832349931,.044718004795006365. Top kappa=2.01,3 gives zero equilibrium and frequencies .1,1. Max fine energy discrepancy 6.894941506629948e-9, action 1.1491860796297715e-9, full/reduced trajectory absolute discrepancy 4.78720586852277e-8, equilibrium residual 1.312283615106935e-13, near-threshold leading-scale discrepancy .0007514366139258488. Coarse max trajectory difference 7.844857262517824e-6 (near onset); fine comparison improved. Both seed signs +/-1e-5 at kappa=1 give x(5)/x(0)=74.2099468164638, linear prediction cosh(5), relative discrepancy 2.3020148593041354e-8; kappa=3 gives .2836621854777377, predicted cos(5), discrepancy 1.7965602692581598e-10. Small-signal frequencies reported analytically, not independently extracted from long time spectra. All assertions passed. Reduced solution exact model but numerical integration; independent site-space equation solver uses same DOP853 family, not a separate algorithm. Investigator-selected parameters, prepared high-mode occupation, symmetric populations, uniform fixed hopping, one random control, no independent CI replay or lab. PCE35/36 already established related adaptive-hopping bifurcations; this is a simpler independent check with exact conserved populations rather than those adaptive spring modes. No substantial discovery or decisive broad falsification, no user notification.

Executed replay:
~~~python
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
N=16; J=1.; I=1.; k=2*np.pi*np.arange(N)/N
rng=np.random.default_rng(137)
w=rng.random(N); w=(w+w[(-np.arange(N))%N])/2
profiles={'top':np.eye(N)[N//2], 'bottom':np.eye(N)[0], 'uniform':np.ones(N)/N,'power':(1+np.minimum(np.arange(N),N-np.arange(N)))**-1.5,'random':w}
maxE=maxA=maxM=maxeq=maxscale=0.
for name,weight in profiles.items():
 n=weight/weight.sum(); C=n@np.cos(k); S=n@np.sin(k); assert abs(S)<1e-14
 for kap in ([1.,1.9,1.99,1.999,2.01,3.] if name=='top' else [1.]):
  K=kap+2*J*C; beta=-2*J*C
  xe=brentq(lambda x:kap-beta*np.sin(x)/x,1e-9,np.pi) if K<0 else 0.
  if K<0:
   maxeq=max(maxeq,abs(kap*xe-beta*np.sin(xe)))
   if kap>=1.99:
    pred=np.sqrt(6*(1-kap/beta)); maxscale=max(maxscale,abs(xe/pred-1))
  a0=np.sqrt(n)*np.exp(1j*rng.uniform(0,2*np.pi,N)); b0=np.fft.ifft(a0,norm='ortho'); x0=xe+.015; p0=0.; T=60.; ts=np.linspace(0,T,601)
  def red(t,y):
   x,p=y;return [p/I,-kap*x-2*J*C*np.sin(x)]
  rr=solve_ivp(red,(0,T),[x0,p0],rtol=2e-12,atol=2e-13,t_eval=ts,method='DOP853');assert rr.success
  def full(t,y):
   b=y[:N];x,p=y[N:].real
   f=np.exp(-1j*x)*np.roll(b,-1); g=np.exp(1j*x)*np.roll(b,1)
   Hb=4*b-J*(f+g); Hprime=1j*J*(f-g)
   return np.r_[-1j*Hb,p/I,-kap*x-np.vdot(b,Hprime).real]
  errs=[]
  for tol in [1e-8,1e-10]:
   sol=solve_ivp(full,(0,T),np.r_[b0,x0,p0],rtol=tol,atol=tol*.1,t_eval=ts,method='DOP853');assert sol.success
   b=sol.y[:N];x,p=sol.y[N:].real; modes=np.fft.fft(b,axis=0,norm='ortho');pop=abs(modes)**2
   E=p*p/(2*I)+kap*x*x/2+np.sum(pop*(4-2*J*np.cos(k[:,None]-x)),axis=0)
   err=np.max(abs(sol.y[N:].real-rr.y)); errs.append(err)
   if tol==1e-10:
    maxE=max(maxE,np.max(abs(E-E[0])));maxA=max(maxA,np.max(abs(pop.sum(axis=0)-1)));maxM=max(maxM,err)
  print(name,kap,'C',C,'K',K,'xe',xe,'freq',np.sqrt((kap+2*J*C*np.cos(xe))/I),'errors',errs)
assert maxE<1e-7 and maxA<1e-7 and maxM<1e-6 and maxeq<1e-10 and maxscale<.002
print('summary energy action site/reduced equilibrium threshold scaling',maxE,maxA,maxM,maxeq,maxscale)
for seed in [-1e-5,1e-5]:
 for kap in [1.,3.]:
  C=-1.; t=np.linspace(0,5,501)
  sol=solve_ivp(lambda t,y:[y[1],-kap*y[0]+2*np.sin(y[0])],(0,5),[seed,0],t_eval=t,rtol=1e-12,atol=1e-15,method='DOP853');assert sol.success
  pred=seed*(np.cosh(t) if kap==1 else np.cos(t)); err=np.max(abs(sol.y[0]-pred))/max(abs(pred));assert err<1e-6
  print('seed',seed,'kap',kap,'end/seed',sol.y[0,-1]/seed,'linear relative discrepancy',err)
~~~

RESUME HERE: do not repeat flux bifurcation sweeps. Manager may audit fixed-hopping population conservation and dimensional scaling. The exact reduction shows why a genuine internal instability cannot by itself select an arithmetic hierarchy; an independently derived mechanism changing occupations is necessary, but PCE35/36 already address related adaptive hopping. Preserve all prior notes, gates, workflows and schedules.