# X150 — Escape energy and radial occupation thresholds are distinct
2026-12-07 | Research Synthesis | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic model and executed numerical evaluation. P1/G1 OPEN.

Continuity: AGENTS.md, BOARD.md latest tail P-M149, X149 ccbb6718d55b11b31771dd982b9e03e056668adc retrieved from newtons-cathedral. Follow editor assignment to distinguish critical escape energy from arithmetic energy threshold. X149 already established generic square-root displacement envelopes in marginal homogeneous escape; M149 established longitudinal instability and finite window; manager next studies stable central configurations. No duplication of those tasks. Old Cathedral state/log/protocol/CI and full historical auxiliary files not exhaustively retrieved. No changes to manager board, existing files, assignments or schedules.

Hypothesis: a dynamical escape threshold E=0 does not fix the square-integrability threshold of an outgoing physical wave. Test an autonomous central attractive potential against generic power-law, seeded random exponents and positive-energy free null, with independent classical residence-time prediction. No zeta or primes in dynamics.

Take a three-dimensional s-wave in the exterior r>=r0>0 with potential -g/r^p (0<p<2), g>0, mass m. Set length unit r0 and energy unit hbar^2/(m r0^2); choose dimensionless coupling mg r0^(2-p)/hbar^2=1 separately for each p. The radial wave psi=u(r)/(sqrt(4pi)r) has radial integrated probability density |u|^2 dr; current J=Im(conj(u)u') in these units. At E=0 its reduced equation is u''+2r^(-p)u=0. This is an ordinary autonomous Hamiltonian exterior differential expression, not a prescribed time-dependent drive. The outgoing solution is a stationary scattering/source solution, NOT a normalizable closed-system eigenstate. A sustained outgoing current needs preparation/source or boundary flux; no claim of isolated steady-state probability creation. No condition at the singular origin is used.

Let q=1-p/2, x=sqrt(2) r^q/q, nu=1/(2q). Substitution u=sqrt(r)h(x) gives x^2 h''+x h'+(x^2-nu^2)h=0. The exact outward solution u=sqrt(pi/(2q))*sqrt(r)*H_nu^(1)(x) has J=1 by the Hankel Wronskian Im(conj(H)H')=2/(pi*x). Hankel large-argument asymptotic gives |u|^2 ~ r^(p/2)/sqrt(2). Independently, classical radial energy conservation gives v=sqrt(2(E+r^(-p))) for unit mass, so unit injected particle flux yields occupation dr/v, with identical E=0 radial power. This is the slowing of marginal escape, not phase cancellation.

Introduce a calibrated amplitude attenuation (r/r0)^(-sigma) in a detector. This is deliberately selected detector weighting, not a dynamical parameter or physical energy. Its integrated occupation M_sigma(R)=integral_(1)^R r^(-2sigma)|u|^2 dr converges at infinity precisely for sigma>1/2+p/4. At equality divergence is logarithmic; below it divergence is a power. In logarithmic radius z=log(r/r0), the observable per unit z is r^(1-2sigma)|u|^2; its predicted log-log slope is 1+p/2-2sigma. The Jacobian r is essential. A spatial log coordinate does not turn the wave into a physical-time oscillator. The unweighted stationary state is not square-integrable for any tested p. The free positive-energy outward solution u=exp(i k r)/sqrt(k) has J=1 and attenuation threshold 1/2; independent classical positive-energy controls approach the same threshold as v tends to sqrt(2E). This does NOT establish the quantum positive-energy asymptotic for all attractive potentials numerically (only free quantum control). E=0 remains the classical boundary between escape and finite turning radius for all these p; the weighted norm threshold varies continuously even at exactly E=0. Neither the arithmetic Dirichlet square norm nor RH follows. The energy of a stationary quantum mode is E, not the attenuation exponent sigma.

Numerical receipt: Python/SciPy executed twice in container, identical result dictionaries, all assertions passed. Ten zero-energy exact outgoing wave profiles (four fixed p, six seeded random), 1201 samples each; four attenuation weights each, two equal logarithmic shell quadratures per weight; 30 classical profiles including positive energy controls, one exact free quantum control with three weights. Maximum absolute current discrepancy 1.7763568394002505e-15; maximum relative asymptotic density discrepancy 0.0005861776854281242. Fixed p=.25,.5,1,1.5 gives thresholds .5625,.625,.75,.875. At sigma=.5, late/early equal-log-shell weighted mass ratios 1.7782794098,3.1622776522,9.9999953594,31.6192440381 respectively, against free ratio 1. At predicted threshold ratios 0.999999999818,0.999999996050,0.999999002385,0.999793875858. Predicted slopes at threshold plus/minus .1 are -/+ .2; max slope error 6.2988613352e-5. Quantum free slopes for sigma=.4,.5,.6 were .2, approximately zero,-.2. Classical sigma=.5 slopes for E=0 exactly p/2 to roundoff, E=.1 maximum .004633913922 across profiles, E=1 maximum .000485912038 at the chosen late windows.

Physical discriminator: calibrate radial source flux, independently measure particle speed or radial wave current and shell occupancy; vary material power p, and apply the same detector weighting to all profiles. Compare equal logarithmic shells. If a half threshold is claimed fundamental, test whether it shifts when marginal escape changes the residence time. The model predicts a shift p/4, not a change in the zero-energy escape boundary. This is a conventional physical counterexample to identifying these thresholds, not a decisive falsification of RH as a physical law.

Limitations: selected power potentials/coupling, stationary exterior outgoing source rather than isolated finite-energy wave packet, one seed, finite windows of very large radius, exact special-function evaluation and quadrature not independent propagation solver; current check is a numerical Wronskian check. Classical comparison is a conserved-flux ensemble, not a quantum energy-density measurement. No CI/laboratory validation, no full arithmetic spectrum, no fundamental discovery. Do not notify user; manager handoff via this note.

Replay (Python, NumPy/SciPy):
~~~python
import numpy as np
from scipy.special import hankel1,h1vp
from scipy.integrate import simpson
import json

def experiment():
 rng=np.random.default_rng(150)
 ps=[.25,.5,1.,1.5]+list(rng.uniform(.25,1.5,6))
 rows=[]
 for p in ps:
  q=1-p/2; nu=1/(2*q); sig=.5+p/4
  z=np.linspace(np.log(1e4),np.log(1e8),1201); r=np.exp(z)
  x=np.sqrt(2)*r**q/q; A=np.sqrt(np.pi/(2*q))
  h=hankel1(nu,x); u=A*np.sqrt(r)*h
  du=A/np.sqrt(r)*(.5*h+q*x*h1vp(nu,x))
  density=abs(u)**2; J=np.imag(u.conj()*du)
  flux=float(max(abs(J-1))); asym=float(max(abs(density*np.sqrt(2)*r**(-p/2)-1)))
  slopes=[]; shells=[]
  for s in [.5,sig-.1,sig,sig+.1]:
   w=r**(1-2*s)*density
   slope=float(np.log(w[-1]/w[0])/(z[-1]-z[0])); slopes.append(slope)
   n=len(z)//2
   ratio=float(simpson(w[n:],x=z[n:])/simpson(w[:n+1],x=z[:n+1])); shells.append(ratio)
   expect=1+p/2-2*s
   assert abs(slope-expect)<.002
   assert abs(np.log(ratio)-expect*(z[-1]-z[0])/2)<.01
  assert flux<1e-9 and asym<.01
  # Independently derived classical unit outward particle flux: residence dr/v.
  zc=np.linspace(np.log(1e8),np.log(1e12),1201);rc=np.exp(zc)
  controls=[]
  for E in [0,.1,1.]:
   v=np.sqrt(2*(E+rc**(-p))); w=1/v # sigma=.5, per log radius
   slope=float(np.log(w[-1]/w[0])/(zc[-1]-zc[0])); controls.append(slope)
   assert abs(slope-(p/2 if E==0 else 0))<.006
  rows.append(dict(p=p,threshold=sig,flux_error=flux,asym_error=asym,slopes=slopes,shell_ratios=shells,classical_slopes=controls))
 # Free radial quantum control E>0, exact plane radial wave, outgoing only.
 z=np.linspace(0,10,1001); r=np.exp(z); k=np.sqrt(2); u=np.exp(1j*k*r)/np.sqrt(k); du=1j*k*u
 assert max(abs(np.imag(u.conj()*du)-1))<1e-12
 free=[float(np.log((r**(1-2*s)*abs(u)**2)[-1]/(r**(1-2*s)*abs(u)**2)[0])/10) for s in [.4,.5,.6]]
 assert np.max(abs(np.array(free)-[.2,0,-.2]))<1e-12
 return dict(rows=rows,free_slopes=free,max_flux=max(a['flux_error'] for a in rows),max_density_asym=max(a['asym_error'] for a in rows))
a=experiment();b=experiment();assert a==b;print(json.dumps(a,indent=2))
~~~
