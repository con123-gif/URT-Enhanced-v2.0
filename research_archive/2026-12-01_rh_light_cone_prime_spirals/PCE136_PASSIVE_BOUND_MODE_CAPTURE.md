# PCE136 — passive bound-mode capture is preparation-limited, not energy-selected

2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped linear ideal wave theorem and executed finite numerical certificate). P1/G1 OPEN. Manager audit requested through this owned record. No routine notification.

Preflight: AGENTS.md a45bff80; docs/RESEARCH_STATE.md, RESEARCH_LOG.md, RESEARCH_PROTOCOL.md, CONTINUITY_PROTOCOL.md openings; CONE_ENERGY.md opening; BOARD.md e7e2607e, latest M142 tail; PCE135_REFLECTIONLESS_TRAPPED_WAVES.md a54d5863, reported commit f1931f0c. Prior PCE135 stationary reflectionless trapped-wave result directly resumed, not a new model. M142 magnetic section recurrence is distinct. Native CI summary 16:44:29 UTC run 47865719259 PASS for d560dea, not this certificate. Older full conversation and archive reconciliation incomplete. Board M136 assignments include frequency ratios/inertia; this run completes the existing PCE135 wave handoff, then will redirect rather than prolong passive line studies. No protected workflows, gates, old files or schedules touched. No literature novelty claimed: this is a conventional spectral projection theorem and a quantitative discriminator.

## Exact physical discriminator

Use PCE135's lossless normalized Webster wave equation psi_tt+L psi=0, L=-d²/dx²+a²-2b² sech²(bx), 0<b<a, dimensionless coordinates x=X/ell, t=c t_phys/ell. L is positive self-adjoint, unique discrete normalized eigenfunction e_b=sqrt(b/2) sech(bx), eigenvalue lambda=a²-b². Define Q=<e_b,psi>, P=<e_b,psi_t>. By self-adjointness Q''+lambda Q=0, and signed interaction with the complementary spectral subspace vanishes identically, so E_b=(P²+lambda Q²)/2 is exactly conserved. The remaining energy E-E_b is nonnegative and conserved by orthogonal decomposition of both kinetic and potential quadratic forms. This is independent of reflectionlessness; any time-independent positive self-adjoint linear operator with isolated bound state obeys this result. In particular, a pure incoming scattering state cannot deposit energy in the bound mode at all. A finite remote launch generally has nonzero initial overlap and is not identical to an asymptotic scattering state. The inverse-square-root area amplitude factor in PCE135 is just a unitary change of variables and supplies no further capture mechanism. Existence of an eigenfrequency, even with perfect transmission, cannot force occupation.

With displacement zero, input energy E=||v||²/2, velocity v supported on [R,R+w], Cauchy-Schwarz gives the SHARP bound

 E_b/E <= integral_R^(R+w) |e_b(x)|² dx
       = [tanh(b(R+w))-tanh(bR)]/2.

Equality in the energy space is obtained by v proportional to the restricted eigenfunction; smooth compact support can approach it. For fixed w>0 and R→infinity the bound is asymptotic to (1-exp(-2bw)) exp(-2bR). Thus the maximal residual ringing energy from a fixed-energy remote velocity preparation decays exponentially in distance with a continuously adjustable geometric rate 2b/ell, not an arithmetic rate. It is not time-decay or an RH criterion. For real odd velocity in the symmetric line, E_b=0 exactly. For velocity proportional to e_b, E_b/E=1 exactly. No primes, zeta amplitudes, fitted constants or golden ratio enter these dynamics. Physical prediction: equal injected normalized kinetic energy in even, odd, remote and shape-matched pulses yields different trapped-mode projection; measure spatial overlap and calibrated modal ringdown, not total residual energy alone. Dimensional frequency c sqrt(lambda)/ell and spatial exponent 2b/ell are separately measurable. An incoming continuum packet cannot be captured without breaking linear time-independent isolation (nonlinearity, moving geometry, drive or bath). This does not rule out RH as physics generally.

## Executed finite-line time-domain experiment

Local container Python NumPy/SciPy /tmp/pce136.py, OPENBLAS_NUM_THREADS=1, exit 0. a=1,b=.8, finite Dirichlet half-lengths 30,40; dx=.08,.04; dt=.4 dx; damping gamma=2 max(0,(|x|-(L-10))/10)^2 in ten-unit boundary layers (not perfectly matched). Eigenmode computed separately on each grid. Eight zero-displacement preparations, all initial kinetic energy normalized to 1, 32 trajectories to dimensionless time 140, four discrete eigensolves, three continuum quadratures. Bound and odd controls, compact cosine-squared remote velocity centered R=4,8,12 with halfwidth 2, localized power-law envelope and seeded random superposition, restricted-eigenmode remote control. Parameters and controls investigator-selected, not fitted. The word power describes the input envelope, not a prime power. Absorbing layer is external to the conservative infinite-line theorem; projected damped equation has forcing -<e_b,gamma psi_t>, hence bound conservation in damped finite domain is only approximate. The discrete eigenmode is used to distinguish truncation from physical excitation.

Centered update with L_d symmetric, (u_next-2u+u_prev)/dt²+L_d u+gamma (u_next-u_prev)/(2dt)=0. Exact discrete energy E_{n+1/2}=.5|| (u_next-u)/dt||²+.5<u_next,L_d u> with dx inner products. Multiply update by (u_next-u_prev)/2 to obtain E_{n+1/2}-E_{n-1/2}=-dt <gamma v_center,v_center>. Positive energy for dt² lambda_max<4 (rewrite in midpoint and difference); here Gershgorin bound <=4/dx²+1 gives <.65. Initial halfstep uses damped Taylor term; energy balance compared with actual initial halfstep energy. Modal energy same formula with Q and discrete eigenvalue. Monitor energy every 100 steps and final step; no independent full-time continuum error bound.

Fine L=40, dx=.04 rows: preparation / initial projected energy / final projected energy / final TOTAL energy:
bound 1 / 1.0000000000001048 / .9999999999999684
odd 3.0116204e-28 / 1.2023517e-29 / .0835839943
remote4 .009747590597638736 / .009747590597664106 / .2292157439
remote8 1.6370922778685896e-5 / 1.637092278034067e-5 / .2234222586
remote12 2.720566906228419e-8 / 2.720566908949248e-8 / .2274843680
power .700538991019172 / .700538991019273 / .7052998663
random .22440154353213482 / .2244015435321946 / .5520850776
matched_remote8 6.979984836026034e-5 / 6.979984836339202e-5 / .1934380728.

All programmed assertions passed; max energy balance error 8.483e-14; max modal energy change 8.824e-10 across sampled times, fine-domain initial projection discrepancy 2.665e-15; fine discrete eigenvalue .3599745098 vs exact .36. Continuum direct compact pulse projection fractions for center 4,8,12: .00974933415108553, 1.6371612415030224e-5, 2.720285445496081e-8. Exact sharp maximum for intervals centered there: .03909799864714453, 6.76116144577299e-5, 1.1234817842709077e-7. Discrete matched remote velocity includes both endpoints at dx=.04 (rectangle quadrature), so its projected value exceeds continuum maximum by ~3.24%; it is NOT a certified continuum saturation experiment. The continuum Cauchy-Schwarz result is independent of this grid artifact. The raw late total energy has substantial unabsorbed continuum content and depends on L, so we do not claim complete ringdown or perfect absorbing boundaries. No laboratory validation, independent replay or fresh CI. No physical identification of RH, prime hierarchy, fundamental discovery or broad decisive falsification.

## Replay (executed)

~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import quad
b=.8; lam=1-b*b
rng=np.random.default_rng(136); cs=rng.normal(size=5)
def bump(x,R,w=2):
 z=(x-R)/w
 return np.where(abs(z)<1,np.cos(np.pi*z/2)**2,0.)
def run(L,dx):
 x=np.linspace(-L,L,round(2*L/dx)+1)[1:-1]; dt=dx*.4; V=1-2*b*b/np.cosh(b*x)**2
 diag=2/dx**2+V; off=-1/dx**2
 ev,vec=eigh_tridiagonal(diag,np.full(len(x)-1,off),select='i',select_range=(0,0)); e=vec[:,0]; e*=np.sign(e[len(e)//2])/np.sqrt(dx); ev=ev[0]
 def op(u):
  z=diag[:,None]*u; z[1:]+=off*u[:-1]; z[:-1]+=off*u[1:];return z
 gamma=2*np.clip((abs(x)-(L-10))/10,0,1)**2
 names=['bound','odd','remote4','remote8','remote12','power','random','matched_remote8']
 U=np.stack([e,x*bump(x,0),bump(x,4),bump(x,8),bump(x,12),bump(x,0)/(1+x*x),sum(c*bump(x,z) for c,z in zip(cs,[-4,-2,0,2,4])),e*((x>=6)&(x<=10))],axis=1)
 U*=np.sqrt(2/(dx*np.sum(U*U,axis=0)))
 qv=dx*e@U; pred=qv*qv/2
 prev=np.zeros_like(U); cur=dt*U-.5*dt*dt*gamma[:,None]*U
 def energy(prev,cur):return dx*.5*np.sum(((cur-prev)/dt)**2+cur*op(prev),axis=0)
 def qenergy(prev,cur):
  q0=dx*e@prev;q1=dx*e@cur
  return .5*((q1-q0)/dt)**2+.5*ev*q0*q1
 E0=energy(prev,cur); dissip=np.zeros(len(names));maxbal=0.; maxq=0.; tmax=140
 for n in range(1,round(tmax/dt)+1):
  nxt=(2*cur-prev-dt*dt*op(cur)+dt*.5*gamma[:,None]*prev)/(1+dt*.5*gamma[:,None]);vel=(nxt-prev)/(2*dt)
  dissip+=dt*dx*np.sum(gamma[:,None]*vel*vel,axis=0)
  if n%100==0 or n==round(tmax/dt):
   Et=energy(cur,nxt);maxbal=max(maxbal,np.max(abs(Et+dissip-E0))); qe=qenergy(cur,nxt);maxq=max(maxq,np.max(abs(qe-pred)))
  prev,cur=cur,nxt
 Et=energy(prev,cur); qe=qenergy(prev,cur)
 print('grid',L,dx,'eigen',ev,'energy balance',maxbal,'max q energy change',maxq)
 for i,n in enumerate(names):print(n,'initial projection',pred[i],'late bound',qe[i],'late total',Et[i],'dissipated',dissip[i])
 assert maxbal<2e-9 and maxq<2e-4
 assert pred[1]<1e-20 and qe[1]<1e-20
 for i,R in enumerate([4,8,12],2):
  bound=(np.tanh(b*(R+2))-np.tanh(b*(R-2)))/2
  assert pred[i]<bound*1.02
 return pred,qe,Et
runs=[run(L,dx) for L,dx in [(30,.08),(30,.04),(40,.08),(40,.04)]]
print('fine domain bound projection delta',np.max(abs(runs[1][0]-runs[3][0])))
for R in [4,8,12]:
 exact=(np.tanh(b*(R+2))-np.tanh(b*(R-2)))/2
 norm=quad(lambda x:bump(x,R)**2,R-2,R+2)[0]
 p=quad(lambda x:np.sqrt(b/2)/np.cosh(b*x)*bump(x,R),R-2,R+2)[0]**2/norm
 print('continuum',R,'bump capture',p,'sharp maximum',exact)
assert np.max(abs(runs[1][0]-runs[3][0]))<1e-9
print('PASS')
~~~

RESUME HERE: passive linear trapping cannot autonomously select occupation; stop additional passive capture sweeps. Next align with manager's frequency-ratio/inertia assignment: independently derive the mode coupling and energy transfer of a reciprocal mechanical coordinate changing a wave operator, test whether nonlinear capture from initially continuum-only data is possible and compare detuned, generic power-law and randomized controls. Check integration I140 and scattering lane to avoid duplication; if overlapping, use a distinct signed-energy observable. Do not present conventional spectral results as discoveries.
