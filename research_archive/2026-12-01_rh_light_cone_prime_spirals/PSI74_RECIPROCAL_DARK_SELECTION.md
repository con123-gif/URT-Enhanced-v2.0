# PSI74 — autonomous mechanical backreaction does not generically select dark modes
2026-12-05, Spiral Interactions lane, manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the specified model. Read AGENTS.md, state/log/protocol/continuity openings, BOARD and SPIRAL_INTERACTIONS openings, and exact PSI73 commit 32537e5cc65682be20b063c822efad00104034c8. PSI73 held the geometry fixed; its resume question was whether endogenous modulation selects a dark configuration. This note tests a minimal reciprocal oscillator surrogate, not the actual distributed two-arm delay line. Complete archive, full board tail, old transcripts and CI not retrieved. No changes to previous files, gates, registry, schedules, or other lanes.

## Exact obstruction
Use mass-normalized real bright and dark oscillator coordinates b,d and a dimensionless moving geometry x (units fixed by a reference length, time by reference oscillator frequency, energies by reference mass times length squared over time squared). Hamiltonian in these units:
E = (vb²+vd²+vx²+wb² b²+wd² d²+k(x-x0)²)/2 + g tanh(x) b d.
Here wb,wd>0, k>0, |g|<wb wd, g!=0; damping beta>0 on bright momentum and eta>0 on geometry momentum, zero intrinsic dark damping. Parameters are independently prescribed, not fitted; x0 is the bare equilibrium. Equations:
b''=-wb² b-g tanh(x)d-beta b'
d''=-wd² d-g tanh(x)b
x''=-k(x-x0)-g sech²(x)b d-eta x'.
Coupling forces follow from the same potential, not a one-way controller. Damping describes passive outgoing reservoirs; define Q'=beta b'²+eta x'² so E+Q is exactly constant, Q nondecreasing. The optical quadratic is uniformly positive definite because |g tanh x|<=|g|<wb wd; k>0 makes energy sublevels compact. Smooth autonomous solutions global. This is a lumped mechanical/wave analog with one bright port and one mechanical reservoir, not a calibrated optical device.

Theorem: for x0!=0 every finite initial condition converges to (b,d,x,vb,vd,vx)=(0,0,x0,0,0,0). Proof: by LaSalle invariance on compact energy sublevels the omega-limit lies in the largest invariant subset of E'=0, i.e. vb=vx=0. There b,x are constant. If x!=0 then b''=0 forces d constant (g tanh x !=0). The positive-definite optical stiffness forces b=d=0, and x''=0 forces x=x0. If x=0, b''=0 forces b=0, and x''=k x0, incompatible with invariance for x0!=0. Thus the largest invariant set is the unique rest point, proving convergence. No finite pulse or arbitrary initial displacement can sustain a nonzero dark oscillator indefinitely under these premises. If x0=0, the invariant set consists instead of b=vb=x=vx=0 with d''=-wd²d (including rest). Any state initialized there retains all dark energy, and arbitrary trajectories approach this invariant set in distance, but a positive retained energy is not guaranteed. This is a strict difference between symmetry-protected confinement and autonomous self-tuning. It relies on positive damping of the geometry and on the dark condition making the reciprocal force vanish. It does not cover externally pumped, dispersively shifted, frictionless, multi-mode, or more general distributed systems.

## Independent measurable small-offset prediction
Linearize about the zero-field rest point; mechanical perturbations decouple to first order. The bright/dark roots satisfy
(s²+beta s+wb²)(s²+wd²)-g² tanh²(x0)=0.
Near s=i wd the simple root shifts by g² tanh²(x0)/[2i wd(wb²-wd²+i beta wd)]+O(x0^4). Therefore amplitude leakage gamma = -Re s = C x0²+O(x0^4), C=g² beta/[2((wb²-wd²)²+beta² wd²)]>0. Energy decays at twice the amplitude rate in the late-time linear regime (an oscillatory energy prefactor is possible; log-slope is asymptotic). Physical experiment: vary the independently calibrated static alignment offset, with identical mechanical and bright damping, and monitor moving geometry, bright output power, and both reservoir losses after a finite initial pulse. The small-offset leakage should scale quadratically with a calculable coefficient, not pick a preferred irrational offset. At exact symmetry a dark initial preparation is trapped. Any sustained nonzero field at fixed nonzero offset falsifies this particular passive model. Distinguish transient displacement toward darkness from steady selection; a drive must be switched off for this test.

## Executed local certificate
Local Python NumPy/SciPy DOP853, 17 full nonlinear integrations including exact symmetry, golden offset .12*phi, generic power offset .12*2**.8, three seeded random offsets, two initial amplitudes, displaced-geometry and tightened-tolerance controls. No prime or zeta spectrum in equations. Maximum sampled relative E+Q accounting discrepancy 4.075654223834046e-9. All programmed assertions passed. For nonzero offsets, final E/E0 ranged 5.20878e-8 to 1.11679e-7 at L=8/gamma; late slope ratios rounded to 0.999998..1.00000. At x0=.12, gamma=.0010873181; high-amplitude geometry moved by .10758 about bare equilibrium, yet all energy decayed. With x0=0, exact dark preparation retained energy to about 2.4e-9 relative numerical error; geometry-displaced high-amplitude preparation retained .98365834 at t=120 (finite-time result only). Predicted C=.07681802663024925; exact linear eigenvalue gamma/(C*x0²) at offsets .1,.03,.01,.003,.001 was .988109731684131,.99892062558744,.9998799785909638,.9999891972471848,.9999988008435597. The root rate is not estimated by fitting nonlinear parameters. Numerical slope fit is a measurement only; sampling not interval-certified. Parameters and initial data chosen for model comparison. No claim of new physics-literature theorem, experimental confirmation, RH falsification, or prime generation.

Reproduce (OPENBLAS_NUM_THREADS=1 python psi74.py):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from math import sqrt
wb,wd,g,k,beta,eta=1.4,1.,.6,.7,.5,.4
phi=(1+sqrt(5))/2

def rhs(t,y,x0):
    b,d,x,vb,vd,vx,Q=y
    f=np.tanh(x);c=g*f
    return [vb,vd,vx,-wb**2*b-c*d-beta*vb,-wd**2*d-c*b,-k*(x-x0)-g*(1-f*f)*b*d-eta*vx,beta*vb**2+eta*vx**2]
def energy(y,x0):
    b,d,x,vb,vd,vx,Q=y
    return .5*(vb*vb+vd*vd+vx*vx+wb**2*b*b+wd**2*d*d+k*(x-x0)**2)+g*np.tanh(x)*b*d

def rate(x0):
    A=np.array([[0,0,1,0],[0,0,0,1],[-wb**2,-g*np.tanh(x0),-beta,0],[-g*np.tanh(x0),-wd**2,0,0]])
    z=np.linalg.eigvals(A);return -np.max(z.real)

def run(x0,A,pert=0.,tol=2e-10):
    gam=rate(x0);L=120. if gam<1e-14 else max(120.,8/gam)
    y0=np.array([0.,A,x0+pert,0.,0.,0.,0.]);E0=energy(y0,x0)
    t=np.linspace(0,L,2001)
    sol=solve_ivp(rhs,(0,L),y0,args=(x0,),t_eval=t,method='DOP853',rtol=tol,atol=tol*1e-2)
    assert sol.success
    e=energy(sol.y,x0);err=np.max(abs(e+sol.y[-1]-E0))/E0
    tail=sol.t>=.65*L
    slope=np.polyfit(sol.t[tail],np.log(e[tail]),1)[0]
    print(f'{x0:.8f} {A:.3f} {pert:.3f} gamma={gam:.8g} L={L:.4f} Efinal={e[-1]/E0:.8g} bal={err:.4g} rate_ratio={-slope/(2*gam) if gam>1e-14 else float("nan"):.6g} max_displacement={np.max(abs(sol.y[2]-x0)):.5g}')
    assert err<2e-6
    if gam>1e-14:
        assert e[-1]/E0<1e-3
        assert abs(-slope/(2*gam)-1)<.03
    elif pert==0:
        assert abs(e[-1]/E0-1)<2e-7
    return err
if __name__=='__main__':
    rng=np.random.default_rng(742026)
    xs=[0,.12,.12*phi,.12*2**.8,*rng.uniform(.15,.35,3)]
    errs=[run(x,A) for x in xs for A in [.1,1.5]]
    errs.append(run(.12,1.5,.18))
    errs.append(run(.12,1.5,.18,2e-11))
    errs.append(run(0,1.5,.18))
    c=g*g*beta/(2*((wb*wb-wd*wd)**2+(beta*wd)**2))
    for x in [.1,.03,.01,.003,.001]:print('linear asymptote',x,rate(x)/(c*x*x))
    assert abs(rate(.001)/(c*1e-6)-1)<1e-5
    print('max balance',max(errs),'runs',len(errs),'small offset coefficient',c)
~~~

## RESUME HERE
The no-go is specific but identifies a required ingredient: a nonzero reciprocal static force on the dark subspace. Next test an independently dispersive dark-mode action with reciprocal geometry dynamics, asking whether a conserved internal action can balance a biased spring without encoding a dark alignment. Check whether nonzero confinement then exists only on a tuned action shell or is actually selected from an open set of preparations. Manager: please audit the precise scope of LaSalle and small-offset root; no user notification warranted for this model-specific obstruction. Prior RH question still open.
