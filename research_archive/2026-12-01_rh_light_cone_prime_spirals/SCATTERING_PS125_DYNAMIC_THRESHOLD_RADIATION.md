# PS125 — autonomous threshold crossing: passive impedance cannot reverse recoil
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the specified Hamiltonian; full geometric backreaction and broad RH hypothesis OPEN. Manager audit requested. No notification-level discovery.

Continuity: read root AGENTS.md, opening BOARD.md, PS124 (commit 3d983130cfc5dd1463c4a07923cc6d324b6a6e87), SCATTERING.md (blob 9a87e999...), opening native state/log/protocol/continuity, CI summary a0f9e00b... (PASS at a1888d7, unrelated), directory AGENTS.md absent. Full old transcripts and later board entries not recovered. Separate lane only; no edits to old files, manager board, native registry, workflows or schedules. This is a threshold impedance surrogate, not the exact PS124 cap. No originality claim.

## Exact model and physical prediction
In dimensionless x (length/R) and t (physical time c/R), the transformed axisymmetric cusp field satisfies a Klein–Gordon exterior with mass squared m²=1/4. Couple its boundary to a free mechanical coordinate q through the autonomous action with field energy
H = (1/2) integral_0^infty [u_t²+u_x²+m²u²] dx + (q/2) u(0)² + p²/(2M),
p=M qdot. The energy unit and M in these rescaled variables are arbitrary experiment preparations, not constants of nature. Variation gives u_x(0)=q u(0), u_tt=u_xx-m²u, pdot=-u(0)²/2. Exact energy conservation follows from field flux at 0 (negative u_t u_x), cancellation with the derivative of boundary energy, and mechanical work. On the infinite line assume finite energy, sufficient regularity and no flux at infinity at finite time (or use a finite Dirichlet end). No fixed wave action is assumed.

At frozen q<0 the normalized bound profile sqrt(-2q) exp(qx) has omega²=m²-q²; restrict -m<q<0 for positive frequency. For an incoming harmonic e^(-ikx), reflection amplitude is (ik+q)/(ik-q) with unit modulus for real k and real q, and bound pole k=-iq. The propagation edge stays 1/4 as q crosses zero. This is not modular scattering and has no zeta factors. For finite-width controls replace boundary energy by (q/2) integral V(x)u² dx, impose Neumann at 0, take V>=0 and integrable with integral 1. Then exactly
p(t)-p(0) = -(1/2) integral_0^t integral V(x)u(x,s)² dx ds <= 0.
The analogous identity holds for the point boundary. Radiation transfer, mode mixing and nonadiabaticity cannot reverse this force for any finite-energy solution in this class. Starting at rest on q<0 cannot select q=0. Starting with positive velocity may cross; that is inertial overshoot, not attraction. At q>=0 the quadratic form is >=m² and there are no below-threshold bound states. This is a prediction of fixed-sign stiffness coupling, not of energy conservation alone. For the free mechanical model the full potential is not globally bounded below as q goes negative; no global existence or stable completion asserted. External elastic forces change the monotonicity of total momentum.

## Exact limitation for real cap geometry
PS124's variable metric action has generalized force proportional to integral g(x)(u_t²-u_x²) dx /2 in dimensionless coordinates. It is not the sign-definite impedance action above. At any fixed q and zero field displacement, choose smooth compactly supported initial velocity in a region g>0 or g<0; force signs are opposite even at equal instantaneous field energy (rescale the packets). This is an exact admissible initial-data counterexample to importing the impedance monotonicity into the actual metric model. It does not establish the force direction for the particular bound-mode initial state undergoing a threshold crossing. It identifies the missing physical ingredient: nonadiabatic kinetic versus gradient stress in the cap. Next: implement the variable-mass action directly in canonical variables on the PS123 cap, with conserved total energy and area-preserving g, and integrate the signed impulse through the crossing. Do not infer the sign from the frozen eigenvalue derivative.

## Executed local numerical experiment
Real scalar field, full time evolution (not adiabatic), finite volume/lumped linear-element spatial stiffness, canonical mass normalization, symplectic velocity Verlet. Domain 100, right Dirichlet; left endpoint half weight. Four profiles point/exp/power/seeded random, two initial velocities 0 and .04, two initial oscillator phases 0 and pi/2, two mesh sizes .2 and .1: 32 runs, each with 24 time units and dt=dx/8. Initial displacement and momentum are the lowest eigenmode at q=-.15 with amplitude .3; M=20. No arithmetic data or fits. All final assertions executed successfully. Every zero-speed run moved negative; every positive-speed run crossed and ended positive. Finest q endpoints at rest range -0.255102 to -0.215494; with positive initial speed .762812 to .770247. Finest maximum relative sampled energy error 9.104e-6; coarse maximum 3.598e-5. Maximum cross-resolution q discrepancy .000833 and momentum discrepancy .001613. Max impulse residual <6e-15 (same quadrature as integrator, not independent). All force samples nonpositive. Fine far-field energy fraction at t=24 for crossing cases ranges .05012 to .06104; includes initial tail, is NOT isolated outgoing flux or radiated fraction. No reflection from the remote boundary for compactly supported signals at these times; initial bound tails are not compact. Finite-box calculation is not a certified continuum solution. First attempt amplitude 1 and duration 32 overflowed for point/rest; the unconfined mechanical potential is not bounded below, so do not claim a numerical instability cause was identified. Reduced amplitude and duration are explicit investigator choices, not a fit; retained assertions. No lab data, independently certified error or independent audit.

Replay (NumPy/SciPy, local sandbox):
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal

def run(dx,kind,v0,phase):
    L=100.; n=round(L/dx); x=np.arange(n)*dx
    w=np.full(n,dx);w[0]=dx/2
    d=np.full(n,2/dx**2+.25)
    e=-1/(dx*np.sqrt(w[:-1]*w[1:]))
    if kind=='point':
        V=np.zeros(n);V[0]=1/w[0]
    else:
        if kind=='exp': f=np.exp(-x/.8)
        elif kind=='power': f=(1+x/.8)**-4
        elif kind=='random':
            rng=np.random.default_rng(125); c=rng.uniform(-.3,.3,4)
            f=np.exp(-x/.8)*(1+sum(c[j]*np.cos((j+1)*x) for j in range(4)))
        assert np.min(f)>=0
        V=f/(w@f)
    q=-.15;M=20.;p=M*v0
    eig,vec=eigh_tridiagonal(d+q*V,e,select='i',select_range=(0,0));lam=eig[0];assert 0<lam<.25
    u=.3*vec[:,0]*np.cos(phase); pi=-.3*np.sqrt(lam)*vec[:,0]*np.sin(phase)
    dt=dx/8; steps=round(24/dt)
    def A(u,q):
        z=(d+q*V)*u;z[:-1]+=e*u[1:];z[1:]+=e*u[:-1];return z
    def energy():return .5*(pi@pi+u@A(u,q)+p*p/M)
    E0=energy();p0=p;imp=0.;err=0.;maxforce=-np.inf;maxq=q;cross=False
    def kick(h):
        nonlocal p,pi,imp,maxforce
        F=-.5*np.dot(V,u*u);pi-=h*A(u,q);p+=h*F;imp+=h*F;maxforce=max(maxforce,F)
    for j in range(steps):
        kick(dt/2);u+=dt*pi;q+=dt*p/M;kick(dt/2)
        maxq=max(maxq,q);cross |= q>0
        if j%20==0 or j==steps-1:err=max(err,abs(energy()/E0-1))
    far=x>=12; uf=u[far];pf=pi[far];farE=.5*(pf@pf+.25*(uf@uf)+np.sum(np.diff(uf)**2)/dx**2)
    tail0=np.sum(vec[far,0]**2)
    assert err<.0005 and abs(p-p0-imp)<1e-11 and maxforce<=0
    if v0==0:assert q<=-.15 and p<0
    else:assert cross
    return np.array([q,p,err,abs(p-p0-imp),maxforce,maxq,farE/E0,tail0,lam])
if __name__=='__main__':
 for k in ['point','exp','power','random']:
    for v in [0,.04]:
      for phase in [0,np.pi/2]:
        a=run(.2,k,v,phase);b=run(.1,k,v,phase)
        print(k,v,phase,'coarse',a,'fine',b,'qdiff',abs(a[0]-b[0]),flush=True)
        assert abs(a[0]-b[0])<.008 and abs(a[1]-b[1])<.008
~~~

Manager: audit sign and scope of energy identity, distinguish genuine moving metric from fixed-sign surrogate. RESUME HERE: exact canonical variable-mass model, compute integrated signed impulse from bound initial data across q=0; no broad RH conclusion.