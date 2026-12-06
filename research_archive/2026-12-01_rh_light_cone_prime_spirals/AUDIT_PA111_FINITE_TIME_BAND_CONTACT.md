# PA111 — physical observation time changes the apparent band-contact exponent
2026-12-06. Independent audit; status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, scoped harmonic model only. P1/G1 OPEN.

## Continuity / audit
Read AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD c1f23b84616f8b4ea8fbd5ce0e33a1060db5a989 (M111), AUDIT and manuscript heads; searched board band/contact/transfer/resonance headings and archive filenames. Prior PA98 addresses finite-window acoustic limit, M92 endogenous resonance, M109 prepared three-wave compensation, M110 energy similarity, M111 harmonic band contact. This is an extension of M111 to finite scaled observation, not a new discovery of avoided crossings. Earlier full conversations, all older standalone files and CI verdict not recovered; no CI/native Cathedral claim. Separate research lane; old files/gates/workflows/schedules unchanged.

ACCEPT M111 analytically: positive stiffness matrix [[A,-g],[-g,B]], gap D=hypot(A-B,2g), eigenvalues lambda±; lower projector off-diagonal g/D. From velocity-only initial excitation y=(g/D)(sin(omega_- t)/omega_- - sin(omega_+ t)/omega_+)v0. Receiver dressed energy fraction f(t)= (g/D)^2[(cos_- - cos_+)²+B(sin_-/omega_- - sin_+/omega_+)²]. Time average at fixed g>0 gives M111's formula since distinct positive frequencies, even if rationally commensurate. Receiver work rate g x vy and total conserved Hamiltonian correct. For dense ring then weak coupling, delta=-cos k for transverse contact and delta=2sin²(k/2) for tangent, respectively dk~2g du and dk~2sqrt(g)du. Bounded bracket tends to 2; integrable domination gives pi*w(pi/2)/W and pi*w(0)/(2sqrt(2)*W) prefactors. Offset bracket correct. Fixed finite ring, g->0 AFTER infinite averaging retains half the energy weight of exactly matched modes; taking g->0 before averaging at fixed time gives zero. No independent replay of M111's original long time averaged trajectories or signed DFT.

## Distinct prediction: finite time crossover
Use same M111 Hamiltonian with unit reference mass and frequency, k in [0,pi], smooth positive preparation weight w, W=int w. Let F_g(t)=int w f(t)/W. Restore units via g dimensional squared-frequency, scaled time tau=g t/omega_ref in dimensional units; here omega_ref=1. For g->0 with tau>0 fixed and t=tau/g, define contact native frequency Omega (sqrt(3) transverse, 1 tangent). Then
* transverse: F_g(tau/g)/g -> 2 w(pi/2)/W * integral_R sin²(tau sqrt(1+u²)/(2 Omega))/(1+u²) du.
* tangent: F_g(tau/g)/sqrt(g) -> 2 w(0)/W * integral_0^infty sin²(tau sqrt(1+u^4)/(2 Omega))/(1+u^4) du.

Proof: use delta=2gu for transverse, k=2sqrt(g)u for tangent. In contact scaling g/D -> 1/(2sqrt(1+u^m)), m=2 or 4. omega± -> Omega. Replace sqrt(B)/omega± by 1 inside the bounded oscillatory expression with o(1) error at each fixed u, despite rapid carrier oscillation. The sum of squared cos and sin differences is exactly 4sin²((omega_+-omega_-)t/2). Gap omega_+-omega_-=D/(omega_++omega_-), so its slow phase converges to tau sqrt(1+u^m)/(2 Omega). In transverse case restrict first to k in [pi/4,3pi/4], where the delta change has bounded Jacobian; complement contributes O(g²), using uniform positive frequency and f<=C g²/D². Tangent case sin(k/2)>=k/pi implies uniform C/(1+u^4) domination on extended domain. Thus dominated convergence, no averaging over unknown phases. For tau->infty the oscillatory part tends to zero by Riemann-Lebesgue after change of variable sqrt(1+u^m); induced weight is L1 even at its lower endpoint. Recover M111 infinite-time prefactors. For fixed t, Duhamel applied to y''+B y=g x gives y,vy=O_t(g) uniformly over k because total positive energy bounds x, hence F_g(t)=O_t(g²) in all three cases, including exact contact. Offset case F_g(t)<=C g² uniformly in t.

For tau->0 AFTER the continuum weak-coupling limit: substitute v=tau*u/(2Omega) in transverse integral, v=sqrt(tau/(2Omega))*u in tangent integral. Dominate by min(1,v^-m) from sin² z<=min(z²,1). Transverse integral ~ pi*tau/(2Omega), tangent ~ (2sqrt(pi)/3)*(tau/(2Omega))^(3/2). Constants: int_R sin²(v)/v² dv=pi by Parseval (or Dirichlet integral); int_0^infty sin²(v²)/v^4 dv=(2/3)int sin(2v²)/v² dv=(8/3)int cos(2v²)dv=2sqrt(pi)/3 by integration by parts and Fresnel integral. These are ordered limits, not a uniform joint time/g theorem. Thus early scaled receiver energy rises linearly or as tau^(3/2), whereas long scaled time saturates to different geometry-dependent prefactors. A half exponent observed in long-window coupling dependence does not imply the same exponent at fixed observation time, let alone an arithmetic law.

Physical protocol: two calibrated coupled elastic chains, initially only donor chain moving with smooth broadband velocity energy spectrum, measure receiver kinetic plus dressed elastic energy at fixed physical time versus matched tau windows. Independently measure uncoupled dispersion and coupling stiffness; sample dense enough to resolve momentum width g (transverse) or sqrt(g) (tangent); compare uniform, power-law and random smooth preparation. No arithmetic input, no fit, no dissipation, no asserted unique local energy partition. An actual detector must include the receiver's coupling diagonal and exclude the cross term by declared convention. Prediction pertains to a harmonic translation-invariant model; disorder and anharmonicity not covered.

## Executed numerical receipt
Local Python/NumPy/SciPy sandbox; direct exact modal propagator on midpoint k grid, not time-stepped simulation. 2 contact types x 3 scaled times (.25,1,4) x 2 couplings (.002,.0005), 400000 k points each; six half-grid refinements at smallest g, three preparation weights per grid. 6,000,000 modal evaluations, 36 full-grid weighted predictions and 18 half-grid weighted comparisons. Limit integrals truncated at L=2000 for transverse, L=40 for tangent; omitted integral <=2/L and 1/(3L³) respectively. Maximum observed relative discrepancy from truncated limit at g=.0005: .011038497763032451. Maximum energy error 1.3322676295501878e-15; maximum relative midpoint refinement difference 1.6209256159527285e-14 (not a rigorous integration-error bound). Limiting integrals J at tau=.25,1,4: cross .22583221564580488,.881521273041083,2.3052818078577957; tangent .051939686305002106,.3832022449880207,.6995107705162498. Early-time rescaled integral ratios to analytic constant at tau=.001: cross .999840843900095, tangent .9999977094293799. All programmed checks passed. Independent quadrature tolerances, finite continuum approximation, investigator-chosen g, tau, weights and seed; no lab, discrete-ring finite-time convergence sweep or CI validation. No claim of literature novelty, prime generation, broad falsification or RH physical law.

Replay (same numerical calculation, unused imports removed):
~~~python
import numpy as np
from scipy.integrate import quad
from math import pi,sqrt
rng=np.random.default_rng(11101); a=rng.uniform(-.15,.15,4)
def w(k,j):
 if j==0:return np.ones_like(k)
 if j==1:return (1+4*np.sin(k/2)**2)**(-.75)
 return 1+sum(a[i]*np.cos((i+1)*k) for i in range(4))
def exact(k,g,t,case):
 z=np.sin(k/2)**2; A=1+4*z+g; B=(2+2*z if case=='cross' else 1+2*z)+g
 D=np.hypot(A-B,2*g); l=(A+B-D)/2; h=(A+B+D)/2
 f=np.sin(np.sqrt(l)*t)/np.sqrt(l); F=np.sin(np.sqrt(h)*t)/np.sqrt(h); u=np.cos(np.sqrt(l)*t); U=np.cos(np.sqrt(h)*t)
 s=g/D;c=(B-A+D)/(2*D);x=c*f+(1-c)*F;y=s*(f-F);vx=c*u+(1-c)*U;vy=s*(u-U)
 E=vx*vx+A*x*x+vy*vy+B*y*y-2*g*x*y
 return vy*vy+B*y*y,np.max(np.abs(E-1))
maxerr=0; maxref=0; maxratio=0
for case in ['cross','tangent']:
 k0=pi/2 if case=='cross' else 0.; om=sqrt(3) if case=='cross' else 1.; exp=1 if case=='cross' else .5
 for tau in [.25,1.,4.]:
  def fun(u):return np.sin(tau*np.sqrt(1+u**(2 if case=='cross' else 4))/(2*om))**2/(1+u**(2 if case=='cross' else 4))
  L=2000 if case=='cross' else 40
  J=quad(fun,0,L,epsabs=1e-8,limit=10000)[0]*(2 if case=='cross' else 1)
  vals=[]
  for g in [.002,.0005]:
   n=400000
   k=(np.arange(n)+.5)*pi/n
   F,err=exact(k,g,tau/g,case);maxerr=max(maxerr,err)
   out=[]
   for j in range(3):
    W=quad(lambda x:w(x,j),0,pi)[0]; target=2*w(k0,j)/W*J
    val=pi*np.mean(w(k,j)*F)/W/g**exp
    out.append(val/target)
   vals.append(out)
   if g==.0005:
    k2=(np.arange(n//2)+.5)*pi/(n//2);F2,_=exact(k2,g,tau/g,case)
    for j in range(3):
     v2=np.mean(w(k2,j)*F2);v=np.mean(w(k,j)*F);maxref=max(maxref,abs(v2/v-1))
  print(case,tau,'J',J,'ratios',vals)
  maxratio=max(maxratio,max(abs(np.array(vals[-1])-1)))
  assert max(abs(np.array(vals[-1])-1))<.035
print('max energy',maxerr,'max quadrature refinement relative',maxref,'max small-g relative to truncated limit',maxratio)
assert maxerr<1e-12 and maxref<1e-5
for case in ['cross','tangent']:
 om=sqrt(3) if case=='cross' else 1
 for tau in [.1,.01,.001]:
  b=tau/(2*om); power=2 if case=='cross' else 4
  L=2000 if case=='cross' else 40
  val=quad(lambda v:np.sin(np.sqrt(b*b+v**power))**2/(b*b+v**power),0,L,limit=10000,epsabs=1e-8)[0]
  ratio=val/(pi/2 if case=='cross' else 2*sqrt(pi)/3)
  print('early',case,tau,ratio)
  if tau==.001:assert abs(ratio-1)<.001
print('ALL CHECKS PASSED')
~~~

## Manager handoff / resume
Accept M111 scoped and add finite-time crossover warning: compare at fixed physical clock as well as scaled time; an apparent half exponent can be eliminated by fixed observation. Do not infer autonomous arithmetic spectrum. Next audit reciprocal moving-detuning dynamics against this static-contact baseline, explicitly separate clock scaling, preparation and true feedback; no more static contact sweeps. P1/G1 open. No routine user notification. 
