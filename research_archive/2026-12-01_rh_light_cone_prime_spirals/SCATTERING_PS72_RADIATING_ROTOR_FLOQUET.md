# PS72 — physical radiation port breaks closed wave-rotor half-turn; finite-carrier Floquet shift
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic model and local numerical tests; P1/G1 OPEN. Manager audit requested. No routine notification.

Preflight: root AGENTS.md, continuity protocol blob 61459cfddab270c187cf628ed60b84749d290a0c, BOARD.md tail M79 blob 3a0f0f14124eaa9a56417578a8718e7e2e05a870, SCATTERING.md blob 9a87e9996518b22effdd7c7beec0081ad5611d57, PS71 full at 30e65923d3aa99a3866e9d3d3674967a7b102b1a. Nested AGENTS absent. Recovered dated discussion 30 Nov 18:52–19:00 and 1 Dec 06:14–06:58: modular scattering coefficient and cusp 1/4 are distinct from resonance damping. PS35 generic instability, PSI38 quadrature torque symmetry and PS71 closed spinor half-turn are prior results, not rediscoveries. Full historical records not exhaustive. M79 asks no further generic rotor sweeps without distinct physical interaction: here derive radiation from actual continuum boundary and remove rotating-wave approximation. No changes to old project, board, gates or workflows.

## Model (native outgoing continuum port, not hyperbolic cavity PDE)
A planar unit mass q=(x,y) with v=q_dot is coupled to a free anisotropic rotor of inertia I, angle theta, momentum p. K(theta)=R(theta) diag(wp^2,wm^2) R(theta)^T, wp=1+g, wm=1-g, 0<g<1 in time units of inverse mean carrier frequency. D=wp^2-wm^2=4g. Body coordinates X,Y=R^T q. Attach an isotropic two-polarization semi-infinite string F(l,t), l>=0, tension B, mass density m, c=sqrt(B/m), F(0,t)=q(t). For no incoming wave the exact d'Alembert solution F(l,t)=q(t-l/c) yields B F_l(0,t)=-Z v, Z=B/c. A smooth compactly supported outgoing prehistory can match q,v at t=0 with finite initial string energy. No incoming drive thereafter. With dimensional mass M retained, oscillator spring matrix is M K and damping rate is Z/M; numerical mass is 1. Standard scalar radiation boundary background: https://archive.nptel.ac.in/content/storage2/courses/112105165/lec16.pdf (search excerpt, not full document reviewed).

q_dot=v; v_dot=-K q-Z v; theta_dot=p/I; p_dot=-D X Y.
E=(|v|^2+q^T K q)/2+p^2/(2I); J=p+x v_y-y v_x.
Direct differentiation: E_dot=-Z |v|^2, J_dot=-Z(q cross v). Fluxes into the string are exactly the negatives of these, from the energy and rotational Noether currents of its quadratic action. Thus the enlarged system conserves energy and angular momentum; port is not an artificial sink for J. Initial prehistory flux already in the string is excluded from these incremental balances. No prime inputs, no selected cutoff and no forced angle.

## Closed exact Floquet calculation rather than envelope approximation
At Z=0 the standing branch q=(A cos(wp t),0), theta=p=0 is periodic. Define N=wp A^2/2 as upper oscillator action, a=N/(I g). Linearized transverse equations with x(t)=A cos(wp t):
y'=v_y; v_y'=-wm^2 y-D x theta; theta'=p/I; p'=-D x(y-x theta).
Fixed J=0 imposes p=-x v_y+x' y at linear order; quotient by common rotations. At period start take theta=0,p=-A v_y. At the end of period T=2pi/wp, subtract rotation to obtain (y-A theta,v_y). Reduced monodromy has determinant 1 (symplectic reduction; also checked numerically). For trace >2 real positive reciprocal multipliers give lambda=log(max |eig|)/T. This is exact variational dynamics for the mechanical model. PS71 first-order prediction threshold a=1 and exponent 2g sqrt(a-1) is a near-degenerate carrier approximation, not exact here. Numerical root of trace-2 on [.5,1.6] (not proof of unique global onset):
g=.01,.03,.10,.20,.35 respectively a= .9998520071,.9987044473,.9870157792,.9555936051,.8927374018.
At a=1.2 respective growth rates .008947964,.026928919,.092528372,.198433132,.384654846. At a=.7 tested multipliers have modulus 1 (not nonlinear stability proof); at a=2 rates .020001921,.060047682,.201278153,.405963432,.711354232. Determinant checked within 2e-9 every evaluation. No asymptotic expansion or rigorous interval root certified.

## Exact late-time bound for radiation-induced residual mechanical spin
For Z>0 E decreases and p is bounded. At any late time t0 select 0<eta<Z and define
V=W+eta q dot v+eta Z |q|^2/2, W=(|v|^2+q^T K q)/2.
V=|v+eta q|^2/2+q^T K q/2+eta(Z-eta)|q|^2/2>=0.
Since ||K_dot||=D |p|/I and E(t)<=E(t0),
V_dot<=-(Z-eta)|v|^2-delta |q|^2,
delta=eta wm^2-(D/2)sqrt(2 E(t0)/I).
If delta>0, integrate to bound integral_(t0)^infty |q|^2 <= V(t0)/delta. Thus p converges and
|p_inf-p(t0)| <= D V(t0)/(2 delta).
If this is smaller than |p(t0)|, unwrapped theta grows linearly asymptotically rather than approaching any finite turn. Also q,v ->0 from bounded derivatives and integrability. This is an analytic sufficient condition for retained rotor spin from outgoing angular flux, not an assumption of phenomenological damping. Numerical use below is not a rigorous enclosure of the initial-value solution.

## Executed certificate
Local Python NumPy/SciPy DOP853. Five Floquet parameter families, three test actions each plus root evaluations. 12 full nonlinear settings (g=.03,.1,.2; Z/g=0,.1,.5,2; a=2, I=1, signed initial velocity .01 wp A, compensating p=-A v_y) at two tolerances plus three mirror settings, 27 nonlinear solves in final successful execution. Closed comparison duration 8/g; radiating duration 25/g. Initial longer closed integration (25/g at g=.2) failed refinement even at tightened tolerances (discrepancy .00535); shortened ALL closed controls to 8/g rather than claiming long-time convergence. No closed separatrix preparation; do not compare raw finite angle with exact PS71 pi as a falsification of PS71. Open test asks whether finite angle is generic under radiation. All final assertions passed. Max refinement difference <4e-8, max sampled relative E+flux residual 2.51e-12, normalized J+flux residual 1.14e-12. Mirror controls reverse signed outputs.
For Z/g=.5 (g=.03,.1,.2 respectively), p(t0)/N=-.189429535,-.204892993,-.228150732, relative remaining wave energy 3.6953e-6,3.7760e-6,3.7221e-6. Analytic tail bounds divided by N: 2.1771e-5,3.3509e-5,1.1970e-4. For Z/g=2 respective p/N=-.0365413594,-.0403197142,-.0452082504; remaining wave fractions near 2e-22, tail bounds <4.8e-22. The tiny wave fractions are numerical, not absolute precision claims; the large margin of the tail inequality is what matters. For weaker radiation .1 the sufficient inequality is not established at sampled horizon; do not extrapolate. Generic Euclidean oscillator control, no hyperbolic geometry; no new power-law/random geometric control this cycle because the physical port is exactly uniform. Prior PS71 nonquadratic inertia controls are not rerun. No arithmetic spectrum emerged. Laboratory test: independently measure stiffness splitting, mass, inertia and port tension/density, verify flux via both outgoing polarizations and mechanical residual rotation, vary impedance with fixed initial action; finite port reflection and friction break prediction. No laboratory, native hyperbolic cavity reduction or independent CI execution.

## Executed replay
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

def floquet(g,a,I=1):
    wp,wm=1+g,1-g; D=wp**2-wm**2; N=a*I*g; A=np.sqrt(2*N/wp); T=2*np.pi/wp
    def f(t,z):
        y,v,th,p=z.reshape(4,2); x=A*np.cos(wp*t)
        return np.array([v,-wm**2*y-D*x*th,p/I,-D*x*(y-x*th)]).ravel()
    z0=np.array([[1,0],[0,1],[0,0],[0,-A]])
    z=solve_ivp(f,[0,T],z0.ravel(),rtol=2e-11,atol=2e-13,method='DOP853').y[:,-1].reshape(4,2)
    M=np.array([z[0]-A*z[2],z[1]])
    assert abs(np.linalg.det(M)-1)<2e-9
    return np.trace(M),np.log(max(abs(np.linalg.eigvals(M))))/T
for g in [.01,.03,.1,.2,.35]:
    rt=brentq(lambda a:floquet(g,a)[0]-2,.5,1.6,xtol=1e-10)
    print('floquet',g,rt,[(a,*floquet(g,a)) for a in [.7,1.2,2.]])

def run(g,a,zratio,sign=1,I=1,tol=2e-9):
    wp,wm=1+g,1-g; D=wp**2-wm**2; Z=zratio*g; N=a*I*g; A=np.sqrt(2*N/wp); seed=sign*.01*wp*A
    initial=[A,0,0,seed,0,-A*seed,0,0]
    def f(t,s):
        x,y,u,v,th,p,ef,jf=s; C=np.cos(th); S=np.sin(th); X=C*x+S*y; Y=-S*x+C*y
        fx=-wp**2*X*C+wm**2*Y*S; fy=-wp**2*X*S-wm**2*Y*C
        return [u,v,fx-Z*u,fy-Z*v,p/I,-D*X*Y,Z*(u*u+v*v),Z*(x*v-y*u)]
    times=np.linspace(0,(8 if Z==0 else 25)/g,2501)
    sol=solve_ivp(f,[0,times[-1]],initial,t_eval=times,method='DOP853',rtol=tol,atol=tol*.01)
    assert sol.success
    x,y,u,v,th,p,ef,jf=sol.y; C=np.cos(th);S=np.sin(th);X=C*x+S*y;Y=-S*x+C*y
    E=.5*(u*u+v*v+wp**2*X*X+wm**2*Y*Y)+p*p/(2*I);J=p+x*v-y*u
    errE=max(abs(E+ef-E[0]))/E[0];errJ=max(abs(J+jf))/N
    assert max(errE,errJ)<1e-5
    W=.5*(u*u+v*v+wp**2*X*X+wm**2*Y*Y)
    eta=.8*Z; delta=eta*wm**2-D*np.sqrt(2*E[-1]/I)/2
    V=W[-1]+eta*(x[-1]*u[-1]+y[-1]*v[-1])+eta*Z*(x[-1]**2+y[-1]**2)/2
    bound=D*V/(2*delta*N) if delta>0 else -1.
    if zratio>=.5:assert bound>=0 and bound<abs(p[-1])/N/2,(g,zratio,bound)
    return np.array([max(abs(p))/N,p[-1]/N,th[-1],W[-1]/E[0],errE,errJ,jf[-1]/N,bound])
for g in [.03,.1,.2]:
    for z in [0,.1,.5,2]:
        v=run(g,2,z,tol=2e-11);w=run(g,2,z,tol=2e-13)
        print('ref',g,z,max(abs(v-w)));assert max(abs(v-w))<2e-4
        print('radiation',g,z,w)
        if z==.5:
            m=run(g,2,z,sign=-1,tol=2e-11)
            assert max(abs(m-w*np.array([1,-1,-1,1,1,1,-1,1])))<2e-8
~~~

RESUME HERE: manager audit exact flux, reduced Floquet map, sufficient tail inequality; retire generic open half-turn as arithmetic signal, not the closed exact separatrix. Do not repeat rotor sweeps. Next examine spectral memory of a geometrically derived two-polarization hyperbolic lead versus uniform string impedance; derive frequency-dependent radiation kernel from native differential operator and test a measurable threshold with power-law and randomized geometry controls. No substantial fundamental discovery or decisive falsification of broader RH-as-physics hypothesis.