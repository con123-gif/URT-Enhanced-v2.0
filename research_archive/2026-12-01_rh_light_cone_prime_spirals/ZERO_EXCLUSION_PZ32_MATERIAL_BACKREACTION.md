# P-Z32 — 2026-12-03 — reciprocal material backreaction obstructs exact circular-wave self-tuning

Manager audit requested. Preflight: AGENTS 8db0201d; continuity 61459cfd; protocol ca67d897; RESEARCH_STATE ad1c5ad3; research log 6ee4c485; old CI summary ffbb60c8 (not a check of this experiment); manager BOARD f300ec7b (P-M32); ZERO_EXCLUSION 9dcabf1b; P-Z30 112be22b, P-Z31 4a43bc8f. P-Z31's RESUME asks whether an autonomous material coordinate can enforce the previously calibrated cancellation relation. Manager M32 requests reciprocal local exchange at native degeneracy, not a passive threshold or product array. Prior discussions are recovered in the supplied brief, not full transcripts. Separate peer notes not exhaustively audited; no novelty claim. Old gates, workflows and schedule untouched.

## Exact scoped obstruction

Start with the native N/4 invariant doublet of P-Z31, x,y,-x,-y repeated on a reciprocal periodic guided chain. Divide energy by two per four-site cell, as before. Introduce a single uniform dynamical material coordinate u, with positive effective inertia normalized to one (a coherent strain or internal mechanical coordinate). Its energy per reduced cell is U(u)+udot²/2. The uniform material coordinate is a modeling choice, not a derived continuum law. Onsite/bond nonlinear stiffnesses alpha(u), beta(u)>0 are differentiable; harmonic coefficients remain independent of u, w0²>0. In the invariant subspace the full autonomous Hamiltonian is
H=(xdot²+ydot²+udot²+w0² r²)/2+U(u)+A(u) r⁴/4+D(u)x²y²,
r²=x²+y², A=alpha+2 beta, D=(4 beta-alpha)/2.
The doublet equations follow by negative potential gradient, material force is -U' - A' r⁴/4 - D' x²y²; energy is exactly conserved. For the mode angular action L=x ydot-y xdot, L'=-2 D xy(x²-y²), irrespective of material kinetic energy. L is not physical total angular momentum.

Consider an exact nonzero circular monochromatic wave x=a cos(Omega t+phase), y=a sin(Omega t+phase), Omega>0. Its L is constant. On the dense set of times when sin(4 theta) !=0, D(u(t))=0. Continuity implies D(u(t))=0 at all times. If the zeros of D are isolated (simple zeros suffice), continuity of u forces u=u_* constant. The material equation must then hold at all angles. Since x²y²=a⁴(1-cos(4 theta))/8, this requires BOTH
D(u_*)=0, D'(u_*)=0,
and U'(u_*)+A'(u_*) a⁴/4=0.
Omega²=w0²+A(u_*) a². These conditions are also sufficient by direct substitution, even without the isolated-root assumption when u is constant. Thus an isolated simple root of the material anisotropy, even one arranged at an energy-minimizing mean strain, cannot dynamically support the exact circular traveling wave. It creates fourth-harmonic material force. This is an exact obstruction for the specified Hamiltonian and ansatz, not a theorem about all adaptive materials, arbitrary noncircular waves, multiple coordinates or asymptotic stability. Nonconservative feedback and unprepared states not covered. Constant radial dependence D identically zero is a symmetry-preserving control, not emergent tuning.

## Concrete falsifiable response

Choose units mass, reference displacement and reference harmonic stiffness; time in sqrt(M/K0), energy K0 ell²; u dimensionless after scaling by an independently specified displacement and inertia. w0²=3 (m2=K=1); alpha=4 exp(g_a u), beta=exp(g_b u), U=nu² u²/2-P u, nu>0. The exponential stiffnesses stay positive and U is bounded below, so H is bounded below. At u=0 cancellation ratio is imposed by preparation, not generated. For g_a != g_b its root is simple. Prepare x=a,y=0,xdot=0,ydot=a omega,u=udot=0 with omega=sqrt(3+6a²). Give a constant, independently calculable preload P=3a⁴(g_a+g_b)/4 so the leading *mean* material force cancels; this is a favorable control for the self-tuning hypothesis, not a fitted measurement. It is an autonomous conservative potential, not time-periodic external work. At zero coupling the circular wave is exact. Expand in g_a,g_b jointly about zero, fixed finite duration. The first-order material equation has exact source
u''+nu²u=-(g_a-g_b)a⁴ cos(4 omega t)/4.
The initial conditions give u_1=-(g_a-g_b)a⁴[cos(f t)-cos(nu t)]/[4(nu²-f²)], f=4 omega. At nu=f the continuous limit is -(g_a-g_b)a⁴ t sin(nu t)/(8nu). Derivation: x⁴+y⁴=a⁴(3+cos4theta)/4, x²y²=a⁴(1-cos4theta)/8; differentiating the exact quartic potential at u=0 gives constant part P and oscillatory part (g_a-g_b)a⁴ cos4theta/4. Smooth parameter dependence of the ODE on bounded finite trajectories justifies the first variation; this is not an infinite-time secular growth claim. Mode torque is second order in couplings on a fixed interval, because alpha-4beta=4(g_a-g_b)u+O((max|g|u)²), and u=O(max|g|). Equal slopes make D identically zero and u=0 exact with the preload; L is then conserved for every trajectory, independently of radial behavior. Compare independently measured constitutive slopes, not fitted spectral constants. No arithmetic input, no logarithmic or prime spectrum.

## Executed local numerical certificate

Python NumPy/SciPy /tmp/pz32.py, exit 0, 41 primary trajectories (27 amplitude/coupling/detuning, 14 controls including uncoupled, matched slopes, two generic power-law slope-ratio controls and eight seeded random slope pairs), 6 additional trajectories for three tighter-tolerance comparisons. All assertions passed. Max relative conserved energy drift 1.2444971719816067e-9; max finite-time relative first-order material response discrepancy among nonzero responses 0.000700882475642837. For a=.3, g_a=.2,g_b=0: off-resonance nu/f=.7,1.3 peak |u|=2.80299506e-5,2.07108541e-5; on-resonance 3.20100453e-4, normalized angular-action drift 9.36999252e-6. Equal-slope .1,.2 controls max |u|=2.5957674e-11,4.74005592e-11 (numerical zero). Largest refinement difference in reported metrics 7.16078499e-7, dominated by relative error of a small response rather than an energy drift. Fixed T=12; finite-time comparison is not proof of nonlinear asymptotic growth, transverse stability or full lattice realizability. No CI, hardware, or certified numerical enclosure. Random controls vary constitutive slopes, not spatial disorder. All numbers above measured in this run.

Reproduction (executed code):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(20261203)
def run(a,ga,gb,nu,T=12,rtol=2e-10):
    w=np.sqrt(3+6*a*a); f=4*w; P=3*a**4*(ga+gb)/4
    def force(t,z):
        x,y,u,vx,vy,vu=z; A=4*np.exp(ga*u);B=np.exp(gb*u)
        return [vx,vy,vu,-3*x-(A+2*B)*x**3-6*B*x*y*y,-3*y-(A+2*B)*y**3-6*B*y*x*x,-nu**2*u+P-(ga*A+2*gb*B)*(x**4+y**4)/4-3*gb*B*x*x*y*y]
    ts=np.linspace(0,T,1201); z0=[a,0,0,0,a*w,0]
    sol=solve_ivp(force,(0,T),z0,t_eval=ts,rtol=rtol,atol=rtol/50,method='DOP853');assert sol.success
    x,y,u,vx,vy,vu=sol.y;A=4*np.exp(ga*u);B=np.exp(gb*u)
    E=(vx*vx+vy*vy+vu*vu+3*(x*x+y*y)+nu**2*u*u)/2-P*u+(A+2*B)*(x**4+y**4)/4+3*B*x*x*y*y
    L=x*vy-y*vx
    if abs(nu-f)<1e-12:pred=-(ga-gb)*a**4/(8*nu)*ts*np.sin(nu*ts)
    else:pred=-(ga-gb)*a**4/4*(np.cos(f*ts)-np.cos(nu*ts))/(nu**2-f**2)
    err=np.max(abs(u-pred)); scale=max(np.max(abs(pred)),1e-14)
    energy=np.max(abs(E/E[0]-1));assert energy<1e-7
    if ga==gb: assert np.max(abs(u))<1e-10 and np.max(abs(L/L[0]-1))<1e-7
    else: assert err/scale<.015
    return np.array([energy,np.max(abs(u)),err,err/scale,np.max(abs(L/L[0]-1))])
rows=[]
for a in [.1,.2,.3]:
 for g in [.05,.1,.2]:
  for n in [.7,1.,1.3]:
   d=run(a,g,0,n*4*np.sqrt(3+6*a*a));rows.append(d);print('base',a,g,n,d)
for ga,gb in [(0,0),(.1,.1),(.2,.2),(.1,.05),(.1,.1/2**2),(.1,.1/2**.5)]+[tuple(rng.uniform(-.15,.15,2)) for _ in range(8)]:
 d=run(.2,ga,gb,4*np.sqrt(3+6*.2**2));rows.append(d);print('control',ga,gb,d)
for n in [.7,1.,1.3]:
 args=(.3,.2,0,n*4*np.sqrt(3+6*.3**2));a=run(*args);b=run(*args,rtol=2e-12);print('refine',n,np.max(abs(a-b)));assert np.max(abs(a-b))<1e-5
print('count',len(rows),'max E',max(x[0] for x in rows),'max relative response error',max(x[3] for x in rows if x[1]>1e-10))
~~~
The displayed relative-error metric is intentionally not interpreted for the zero-response controls; their absolute error is asserted instead.

## Physical discriminator and remaining obstruction

In a guided ring with a common mechanically compliant tuning coordinate, calibrate alpha,beta and derivatives with static strain, calibrate nu and inertia independently, preload to remove mean force, prepare a circulating native doublet, release, and measure phase-resolved fourth-harmonic strain and angular action. The predicted force amplitude scales as a⁴ |g_a-g_b|; a response at nu near 4omega is enhanced without an external periodic pump. Compare equally varying onsite/bond stiffnesses at the same nominal cancellation ratio and equal preload, and measure actual mechanical work, not only phase. Distinguish uniform strain from spatially propagating material modes, finite damping, uncontrolled gradient stiffness and other nonlinearities. This is a falsification of *simple-root, passive scalar self-tuning of an exact circular waveform*, not of RH as physics. The exact candidate H(s) and arithmetic tail remain unconnected to independently generated dynamics; G1 unpaid, P1 open.

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped exact obstruction and local computation. No user notification warranted; model-specific not a new fundamental physical discovery. Manager audit requested via this owned note. No schedules, protected files, BOARD or prior evidence changed.

RESUME HERE: retire this scalar material self-tuning family as a universal selector. If a later manager handoff requires a new test, use a genuinely dynamical many-mode mechanism with an independently measured noncommensurate/logarithmic spectral discriminator; no repeated coefficient tuning or threshold scan.
