# PSI101 — reciprocal rotating saddle: transverse rate is not the frozen curvature or a global escape guarantee
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact conservation and transverse linear spectrum; finite nonlinear trajectories only. P1/G1 OPEN. Manager handoff, no discovery notification.

Preflight: root AGENTS.md, BOARD through M112 (3b48bd13376f4bed736c24db2763b592a71ff582), RESEARCH_STATE opening (91e1c96f), RESEARCH_LOG opening (4fccb595), protocol (ca67d897), continuity (61459cfd), SPIRAL_INTERACTIONS tail (63cdcb79), PSI100 exact patch ef5771dbf4eac941b06b8645689e8b80e7c3e589 read. Recovered relevant Nov 23–Dec 1 conversations and later rotor/saddle summaries; no matching autonomous rotating-saddle model retrieved, historical recovery incomplete. Prior scalar Floquet saddle work in SPIRAL_INTERACTIONS already establishes phase-selected log dwell; PSI100 has separable linear normal modes and a mixed saddle-center shell. Here two interacting planar coordinates are genuine reciprocal nonlinear dynamics with exact angular momentum transfer. Related externally rotating saddle stabilization is established literature: Kirillov and Levi, Am. J. Phys. 84, 26–31 (2016), https://doi.org/10.1119/1.4933206 ; no literature novelty claim. No native Cathedral operator, no CI receipt, no previous gates or files modified.

## Autonomous model, exact spectrum and physical discriminator
Unit masses, x,y in R², u=x', v=y'. H=(|u|²+|v|²-a|x|²+w²|y|²)/2+c|x|⁴/4+g(x·y)²/2, a,c,g,w>0. Physical dimensions with energy per unit mass: a,w² inverse time²; c,g inverse length² time². Equations x''=a x-c|x|²x-g(x·y)y, y''=-w² y-g(x·y)x. H is bounded below and coercive; simultaneous rotation is a symmetry, hence L=x cross u+y cross v is conserved. Direct differentiation gives Lx'=-g(x·y)(x cross y)=-Ly'. Define Ex=|u|²/2-a|x|²/2+c|x|⁴/4 and Ey=|v|²/2+w²|y|²/2+g(x·y)²/2. Then Ey'=g(x·y)(u·y)=-Ex'. Signs can reverse; actual backreaction is not frozen or externally driven.

Exact circular orbit x=u=0, y=A(cos wt,sin wt), v=y'. Transverse linearized x''=(aI-g yy^T)x. In co-rotating coordinates x=R(wt)X, J=[[0,-1],[1,0]], obtain X''+2w J X'=(w²I+D)X with D=diag(a-gA²,a). The characteristic polynomial in s is s⁴+(2w²-tr D)s²+(w²+a-gA²)(w²+a). For chosen dimensionless a=c=A=1,g=4, instantaneous acceleration matrix has eigenvalues -3,+1 at every time, independently of w. Yet s²=-(w²+1)±2 sqrt(w²+1), so w²<3 has one growing/decaying pair with rate mu=sqrt(-(w²+1)+2sqrt(w²+1)); w²>3 has four distinct imaginary eigenvalues and bounded linear transverse motion. Equality is marginal, not classified. This is exact linear stabilization by autonomous rotation, despite an instantaneous saddle at every phase. General threshold depends on a,g,A (not universal). Purely imaginary transverse spectrum does not prove nonlinear stability of the periodic orbit, including its tangential variations. For generic small momentum perturbation the linear unstable projection is nonzero and linear time to a fixed small radius scales as log(1/epsilon)/mu plus a constant, with logarithmic decade shift log(10)/mu; this need not predict a finite-radius nonlinear first exit. Measurable discriminator: independently vary the circular orbit frequency at fixed displacement amplitude, coupling and saddle curvature; measure transverse growth from small kicks, signed subsystem work and total angular momentum. In a mechanical analog both axes must be dynamical, not a motor prescribing rotation. Changing w also changes oscillator stiffness and initial energy, so this is not a matched-total-energy comparison across w; each kick direction at fixed w and epsilon has identical total energy. No prime logs, zeta data, fitted constants, or clock rescaling to match RH used. The golden number is just one chosen dimensionless frequency control.

## Executed certificate and failed prediction
Local Python/NumPy/SciPy, DOP853, seed 10106, OPENBLAS_NUM_THREADS=1. Seven parameter configurations, seven independent matrix eigensystems and monodromy determinant checks, three kick angles and three amplitudes each, 21 half-step refinements plus 6 outer-detector controls = 90 final trajectories. Exact rotating frame vs nonlinear solution at t=1 for smallest kicks, independent work quadrature via augmented ODE, H and L residuals. All final assertions passed. Maximum absolute H drift 3.72894604e-10, L drift 1.66161751e-10, work residual 3.72895030e-10, exit-time refinement discrepancy 1.78697235e-9, normalized linear-vs-nonlinear position error 2.19384728e-10. At w=1,phi,1.08222567644,1.7 predicted growth rates .91017972112,.43149979888,.88079196387,.23370191412. Predicted local exit decade shifts 2.52981366,5.33623677,2.61422128,9.85265825, respectively; observed last shifts across angles 2.52978–2.52991,5.33635–5.33699,2.61410–2.61433,9.85276–9.85644. First three use radius .25, near-threshold case .05. At w=2,2.24417052463,1.77, no .25 exit before t=100, max radius/epsilon <=2.448 over all kicks (dense sampled time grid, not interval enclosure). At e=1e-5, first three unstable sets transfer Ey at exit by approximately -.0250,-.04761,-.02838, respectively, demonstrating reciprocal energy exchange; stable case terminal transfers tiny and not uniformly resolved relative to drift. Angular momentum conservation checked, not independent torque quadrature.

Important failure retained: original universal prediction "positive linear mu implies .25 exit by t=100" failed at w=1.7, angle .27, epsilon=.001. Diagnostic at epsilon 1e-5 gave peak ~.1522, no .25 crossing. Initial diagnostic peak refinement assertion also failed because adaptive-grid samples were not a reliable peak comparison. Revised peak measurement evaluates the same 4001-point uniform time grid on dense output; revised near-threshold *local* detector is .05, not a relaxation of the original .25 prediction. Original outer detector re-run separately at epsilon=1e-5 across all three angles, both timesteps: no crossings, peak .15220586–.15221185, agreement <2e-11. This decisively rejects the specific finite-time fixed-radius prediction for this model, but not eventual escape or broad RH-as-physics. No claim of a permanent nonlinear trap or a shell survival asymptotic. The final controls are chosen by investigator, not obtained from arithmetic. This is a known class of rotating-saddle phenomena with reciprocal extension; not a fundamental discovery. Independent audit and lab validation outstanding.

## Executed replay (final suite)
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm
rng=np.random.default_rng(10106)
phi=(1+np.sqrt(5))/2
J=np.array([[0.,-1.],[1.,0.]])
a,g,c,R=1.,4.,1.,.25
cases=[('uniform',1.),('golden',phi),('power',2.),('random_low',rng.uniform(.8,1.45)),('random_high',rng.uniform(1.9,2.5)),('near_below',1.7),('near_above',1.77)]
angles=[.27,1.2,2.1]
maxH=maxL=maxW=maxT=maxLin=0.; count=0
def run(w,e,theta,step=.12,radius=R):
    x0=np.zeros(2); u0=e*np.array([np.cos(theta),np.sin(theta)]); y0=np.array([1.,0.]); v0=np.array([0.,w]); z0=np.r_[x0,u0,y0,v0,0.]
    def rhs(t,z):
        x,u,y,v=z[:2],z[2:4],z[4:6],z[6:8]; q=x@y
        return np.r_[u,a*x-c*(x@x)*x-g*q*y,v,-w*w*y-g*q*x,g*q*(u@y)]
    def event(t,z):return np.linalg.norm(z[:2])-radius
    event.terminal=True;event.direction=1
    sol=solve_ivp(rhs,(0,100),z0,method='DOP853',rtol=2e-11,atol=2e-14,max_step=step,events=event,dense_output=True)
    assert sol.success
    x,u,y,v,W=sol.y[:2],sol.y[2:4],sol.y[4:6],sol.y[6:8],sol.y[8]; q=np.sum(x*y,axis=0)
    Ex=(np.sum(u*u,axis=0)-a*np.sum(x*x,axis=0))/2+c*np.sum(x*x,axis=0)**2/4
    Ey=(np.sum(v*v,axis=0)+w*w*np.sum(y*y,axis=0)+g*q*q)/2
    L=x[0]*u[1]-x[1]*u[0]+y[0]*v[1]-y[1]*v[0]
    h=max(abs(Ex+Ey-(Ex[0]+Ey[0]))); l=max(abs(L-w)); bal=max(abs(Ey-Ey[0]-W)); assert max(h,l,bal)<2e-8
    return sol.t[-1],len(sol.t_events[0])>0,max(np.linalg.norm(sol.sol(np.linspace(0,sol.t[-1],4001))[:2],axis=0)),W[-1],h,l,bal,sol
for name,w in cases:
    B=np.block([[np.zeros((2,2)),np.eye(2)],[w*w*np.eye(2)+np.diag([-3.,1.]),-2*w*J]])
    ev=np.linalg.eigvals(B); mu=np.sqrt(max(0.,-(w*w+1)+2*np.sqrt(w*w+1)))
    assert abs(max(ev.real)-mu)<1e-10
    period=2*np.pi/w; M=expm(B*period); assert abs(np.linalg.det(M)-1)<1e-8
    print(name,w,mu,ev)
    for th in angles:
        rr=[]; radius=.05 if name=="near_below" else R
        for e in [1e-3,1e-4,1e-5]:
            t,hit,peak,W,h,l,bal,sol=run(w,e,th,radius=radius);count+=1;maxH=max(maxH,h);maxL=max(maxL,l);maxW=max(maxW,bal);rr.append((t,hit,peak,W))
            assert hit==(mu>0)
            if e==1e-5:
                X=expm(B)@np.r_[np.zeros(2),e*np.array([np.cos(th),np.sin(th)])]
                rot=np.array([[np.cos(w),-np.sin(w)],[np.sin(w),np.cos(w)]])
                linerr=np.linalg.norm(sol.sol(1)[:2]-rot@X[:2])/e;maxLin=max(maxLin,linerr);assert linerr<2e-8
                r2=run(w,e,th,.06,radius);count+=1;maxH=max(maxH,r2[4]);maxL=max(maxL,r2[5]);maxW=max(maxW,r2[6]);assert r2[1]==hit
                if hit: maxT=max(maxT,abs(t-r2[0]));assert abs(t-r2[0])<1e-6
                else: assert abs(peak-r2[2])<e*.1
        if mu>0:
            shifts=np.diff([r[0] for r in rr]); pred=np.log(10)/mu
            print(th,rr,shifts,pred);assert abs(shifts[-1]/pred-1)<.02
        else:
            print(th,rr);assert max(r[2]/e for r,e in zip(rr,[1e-3,1e-4,1e-5]))<100
for th in angles:
    for step in [.12,.06]:
        r=run(1.7,1e-5,th,step,.25);count+=1;maxH=max(maxH,r[4]);maxL=max(maxL,r[5]);maxW=max(maxW,r[6]);assert not r[1] and .05<r[2]<.25
        print('outer detector',th,step,r[:7])
print('MAX H L W EXIT_REFINE LIN count',maxH,maxL,maxW,maxT,maxLin,count)
~~~

RESUME HERE: P1/G1 OPEN. Manager audit transverse polynomial, energy/angular momentum balance and distinction between local growth and outer exit. Next distinct direction: use conserved angular momentum reduction to derive an independent nonlinear turning/transport bound or test return statistics beyond the first local exit; do not repeat arbitrary golden frequency sweeps. No autonomous prime spectrum, no RH-specific physical law or novel fundamental discovery. Previous project and schedules unchanged.
