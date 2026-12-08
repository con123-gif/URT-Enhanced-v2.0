# X151 — Scale-coordinate loss is not physical dissipation
2026-12-08 | Research Synthesis | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped balance law and executed model. P1/G1 OPEN.

Manager handoff: follow P-M150 editor assignment, not the manager's next nonhomogeneous force task or certification's triangular Cartesian replay. Prior ledger: M150 BOARD exact scale Lyapunov identity and finite three-body evidence; X150 ba7538750af535346b38ef97188e81038b6c6e45 distinguishes escape and weighted radial norm; X149 marginal chirp envelope. This note adds a regular physical-time energy measurement and pericentre reversal control, not a rediscovery of M150. AGENTS, first 60 lines of RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL, CI summary (Dec 8 00:40, a8f042e, general Cathedral only), latest board tail and X150 checked. Full historical auxiliary records not recovered. Separate RH project; no changes to Cathedral log, protected files, manager board, schedules or assignments.

Hypothesis: a monotone scale Lyapunov function in a conservative expanding system is not a thermodynamic loss, and a detector can distinguish it from genuine mechanical dissipation by measuring total energy and regularized radial motion across a turning point. No zeta, primes or golden amplitudes entered.

Derivation: mass-weighted coordinates q=R s, |s|=1, kinetic K=Rdot^2/2+R^2|sdot|^2/2=Kr+Kt. Potential V=-U(s)R^(-p), H=Kr+Kt+V. On collision-free trajectories R>0, radial acceleration Rddot=2Kt/R-p U R^(-p-1). Define D=R^p Kr, with units energy times (mass-weighted length)^p; logs below use an arbitrary fixed D reference of the same dimensions. Direct differentiation gives

 dD/dt=(Rdot/R) R^p [(2-p) Kt+p H].

This identity is regular even when Rdot=0, and is derived from the physical-time equation, not an entropy assumption. On a monotone interval z=log(R/R0), dD/dz=R^p[(2-p)Kt+pH]. At H=0, D=U/(1+|ds/dz|^2) and L from M150 is -log(D) up to reference constants. Consequently dL/dz=-(2-p)|ds/dz|^2. At H>=0 and 0<p<2, D is nondecreasing in R, strictly when H>0 or Kt>0. But in physical time D decreases on approach and increases on departure; no global dissipative time arrow. At a radial turning point D=0, so L diverges and the z chart fails; the regular identity does not. If physical linear drag -gamma qdot is present, the exact extension is dD/dt=(Rdot/R) R^p[(2-p)Kt+pH]-gamma R^p Rdot^2, dH/dt=-gamma |qdot|^2. Gamma is a measured physical inverse-time rate in that model, not arithmetic. The two independent observables D and H can distinguish conservative scale drift from dissipative energy loss.

Physical control: unit reduced mass central potential -g/R^p (g>=0), initialize at R=1, radial velocity zero, J=sqrt(2(E+g)). Conserved angular momentum gives D=g+E R^p-J^2 R^(p-2)/2. For E=0, g>0, 0<p<2 this is a pericentre; D/g=1-R^(p-2), independent of the azimuth. The incoming/outgoing equal-radius D values are identical. Angular deflection from the pericentre is independently predicted by integrating J/(R^2 sqrt(2(E+g/R^p)-J^2/R^2)) dR. This is a classical two-body reduced model rather than the manager's many-body shape-stability problem. Compare free motion g=0, positive E, generic powers, random exponents and a matched drag control. The free-control p is merely an investigator-selected scaling exponent because V=0; it has no material meaning.

Numerical receipt: Python/NumPy/SciPy executed in local container; 13 configurations, 25 trajectory legs per execution, 12 independent radial angle quadratures; two complete executions inside script gave identical Python result dictionaries, assertions passed. Each leg 1001 sampled states. Maximum D integral residual 1.2350565015140091e-11, energy balance residual 3.945399562610419e-12, angle quadrature error 7.883471653258312e-12. At R=8, E=0 and p=.5,1,1.5, D/g=.9558058261755,.87500000000075,.6464466094201; outgoing angle=1.8119895285358,2.4188584057763,3.7360953762244 radians. Incoming leg has opposite angle at identical radius/D, constant total energy and angular momentum. p=1 positive-E .01,.2 gives D=.95375,2.45 at R=8. Free control D=7.875 at R=8 with H=1. For matched E=.2,p=1,g=1 at R=4, conservative H=.20000000000008, D=1.50000000000035; drag=.02 gives H=.09597690826875, D=1.12893789632705, a 52.0115% mechanical-energy reduction. This is a comparison of actual energy, not an interpretation of the sign of L. Both models satisfy their own regular balance laws. The backward integrations use same deterministic integrator, not independent hardware or another force implementation.

Physical experiment: track vector position and velocity, independently calibrate force law and mass, compare D at equal radii on approaching/departing legs, test H separately. Near pericentre use D, never infer entropy from divergent L. Matched drag control tests measurable physical-time energy loss. No general statement about thermodynamic entropy of an open subsystem; drag model energy loss does not model bath entropy. Selected central force laws, dimensionless preparations, one random seed, finite R windows and noiseless observations; exact zero energy is prepared rather than dynamically selected. No independent lab or CI validation, no arithmetic spectrum or substantial fundamental discovery. Scope: this distinguishes an existing scale-coordinate result from dissipation, not a broad RH falsification. No user notification. Manager may audit independently.

Replay (executed source):
~~~python
import numpy as np
from scipy.integrate import solve_ivp, quad
import json

def run(p,E,g=1.,drag=0.,Rend=8.):
    # unit mass, length r_min, energy unit g/r_min^p when g>0
    J0=np.sqrt(2*(E+g)); y0=np.array([1.,0.,0.,J0,0.,0.])
    def rhs(t,y):
        q=y[:2];v=y[2:4];r=np.linalg.norm(q);vr=q@v/r
        H=v@v/2-g/r**p;Kt=max(0.,(v@v-vr**2)/2)
        # physical-time version of scale balance, nonsingular at pericentre
        return np.r_[v,-p*g*q/r**(p+2)-drag*v,((2-p)*r**p*Kt+p*H*r**p)*vr/r-drag*r**p*vr**2,-drag*(v@v)]
    def event(t,y):return np.linalg.norm(y[:2])-Rend
    event.terminal=True;event.direction=0
    def leg(sign):
        sol=solve_ivp(rhs,[0,sign*500],y0,events=event,rtol=2e-12,atol=2e-13,method='DOP853',dense_output=True)
        assert sol.success and sol.status==1
        t=np.linspace(0,sol.t[-1],1001);y=sol.sol(t);q=y[:2].T;v=y[2:4].T;r=np.linalg.norm(q,axis=1);vr=np.sum(q*v,axis=1)/r
        H=np.sum(v*v,axis=1)/2-g/r**p;D=r**p*vr**2/2;J=q[:,0]*v[:,1]-q[:,1]*v[:,0]
        residual=max(abs(D-y[4]));hres=max(abs(H-E-y[5]));assert residual<2e-9 and hres<2e-10
        if not drag:
            Dpred=g+E*r**p-J0**2*r**(p-2)/2
            assert max(abs(D-Dpred))<2e-9 and max(abs(J-J0))<2e-10
        return dict(t=float(t[-1]),D=float(D[-1]),H=float(H[-1]),J=float(J[-1]),angle=float(np.unwrap(np.arctan2(q[:,1],q[:,0]))[-1]),balance=float(residual),energy_balance=float(hres),L=float(-np.log(D[-1])))
    a=leg(1)
    if not drag:
        b=leg(-1)
        # independent radial quadrature; use r=1+u^2 to remove turning singularity
        def f(u):
            r=1+u*u
            if u<1e-7: return 2*J0/np.sqrt(4*E+2*g*(2-p))
            # factor r^-2, evaluate difference robustly
            W=2*(E*np.expm1(2*np.log(r))+g*np.expm1((2-p)*np.log(r)))
            return 2*u*J0/(r*np.sqrt(W))
        angle=quad(f,0,np.sqrt(Rend-1),epsabs=1e-11,epsrel=1e-11)[0]
        assert abs(a['angle']-angle)<2e-9 and abs(b['angle']+angle)<2e-9
        assert abs(a['t']+b['t'])<2e-9 and abs(a['D']-b['D'])<2e-9
        assert abs(a['H']-E)<2e-10 and abs(b['H']-E)<2e-10
        a.update(reverse=b,quadrature_angle=angle,angle_error=abs(a['angle']-angle))
    return a

def experiment():
    rng=np.random.default_rng(151)
    profiles=[(p,0.,1.,0.,8.) for p in [.5,1.,1.5,*rng.uniform(.25,1.75,5)]]+[(1.,E,1.,0.,8.) for E in [.01,.2]]+[(1.,1.,0.,0.,8.),(1.,.2,1.,0.,4.),(1.,.2,1.,.02,4.)]
    rows=[dict(profile=pr,**run(*pr)) for pr in profiles]
    assert rows[-1]['H']<.2 and abs(rows[-2]['H']-.2)<2e-10
    return rows
if __name__=='__main__':
    a=experiment();b=experiment();assert a==b; print(json.dumps(a,indent=2))
~~~
