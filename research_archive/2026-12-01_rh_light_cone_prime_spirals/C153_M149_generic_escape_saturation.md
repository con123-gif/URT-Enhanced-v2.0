# C153 — independent generic-velocity escape saturation audit (2026-12-08)

REVIEW / CLOSED INTERNALLY for exact linear transfer, nonlinear finite numerical evidence only; P1/G1 OPEN. Manager handoff. Preflight: AGENTS a45bff80, BOARD opening 60453fca, M149 cf1577b60e88602c3d3f014e8d491561a6f0969b, C152 62687564e8637b55d8c04f33fad6739b73206278, recent commit titles including X150 (radial norm), PA149 (bending freeze), PCE143 (vortex). C152 covers full linearized spatial modes at E=0; M149 covers positive E pure growing branch and Cartesian trajectories. Here derive generic initial slope transfer and a cancellation branch, independently solve exact nonlinear collinear shape dynamics using radial coordinate, not another Cartesian tolerance sweep. Root native state, entire archive, CI and auxiliary records not fully re-read; no native Cathedral tasks, protected files or schedules changed.

Physical hypothesis: positive escape energy may freeze a shape oscillator at a universal residual irrespective of preparation. Test by varying both initial shape and its velocity at fixed energy. For three collinear equal masses with pair potential -r^(-p), normalized mass, force strength and initial radius R0=1, let q=R(r cos theta+h sin theta), r=(-1,0,1)/sqrt(2), h=(1,-2,1)/sqrt(6). Then potential -V(theta) R^(-p), V=sum over three dimensionless pair distances raised to -p; distances sqrt(2) cos theta and (cos theta +/- sqrt(3) sin theta)/sqrt(2) in the collision-free sector. U=V(0). z=log R, w=dtheta/dz. With positive outward Rdot, conserved energy E=(Rdot²+R² thetadot²)/2-V/R^p gives Rdot²=2(E+V/R^p)/(1+w²). Radial and angular Euler-Lagrange equations yield the exact reduced nonlinear dynamics
theta'=w; w'=(1+w²)[V_theta/(2(V+E exp(p z)))-(1-p V/(2(V+E exp(p z))))w].
This is derived from local conservative motion, not imposed log frequencies. Energy is eliminated exactly, not independently monitored numerically; no claim of full Cartesian energy replay.

Linearize at theta=0, e=E/U>0, y=e exp(pz), d=1-p/2, k=p/2+3p(p+1)/(2+2^(-p)), lambda=(-d+sqrt(d²+4k))/2, a=lambda/p. The linear equation is M149's theta''+(1-p/(2(1+y)))theta'-k theta/(1+y)=0. Independent decaying branch D(y)=y^(-1/p) 2F1(a+1/p,1/2-a;1+1/p;-1/y); substitution gives the hypergeometric ODE, or use the second branch at infinity of M149's hypergeometric solution. D~y^(-1/p) at infinity; the other branch tends to a finite nonzero constant. By Pfaff transform D=y^a/(1+y)^(a+1/p) 2F1(a+1/p,a+1/2+1/p;1+1/p;1/(1+y)), hence D>0. Abel identity W=theta D_z-theta_z D, W(z)=W(0) exp(-(1-p/2)z) sqrt((1+e)/(1+y)). Comparing the leading decaying branch gives the exact generic initial-slope linear limit
theta_inf = G(e,p) [v0 - c(e,p) theta0],
G=D(e) e^(1/p) sqrt((1+e)/e), c=p e D_y(e)/D(e).
Unlike the pure growing branch, one can cancel final linear shape completely at v0=c theta0. This slope is energy- and force-law-dependent, not a selected universal constant. Nonlinear reflection theta,w -> -theta,-w preserves dynamics; observed leading residual at the linear cancellation slope is cubic, not an exact nonlinear cancellation theorem. No arithmetic input. Experimental discriminator: at fixed independently measured E, initial radius and potential exponent, scan signed shape velocity and measure asymptotic normalized shape displacement, including sign reversal across c. Repeat at different E; a universal threshold independent of preparation would fail. Classical mechanics, no historical novelty claimed.

Executed local container Python SciPy script below. 54 profiles (p=.5,1,1.5; e=.01,.1,1; six slopes including growing, zero, matched cancellation, opposite detunings and seeded random control), two tolerances =108 nonlinear solves; 18 further signed cubic-amplitude solves. Max normalized prediction discrepancy 4.97560220e-7, refinement discrepancy 1.54340531e-10, max observed absolute angle in first set 5.76401020e-4. Newtonian c=-1.9634156464,-1.8986403939,-1.5370642977 and gain 1090.59192098,41.14891968,3.09012762 for e=.01,.1,1. At e=.1 and theta0=.001,.0005,.00025, Newtonian signed residuals 1.42606043483e-7,1.78257365415e-8,2.22821653264e-9; halving amplitude reduced residual by factors 8.00000848,8.00000192. Across all p max deviation of cubic ratios from 8 is 8.48e-6. Signed reflection check <1e-14. All final assertions passed. Initial direct pair-derivative evaluation suffered cancellation and timed out at tight absolute tolerance; relaxed absolute tolerance failed the original refinement threshold; stable log1p/expm1 evaluation then passed at original tight tolerance and unchanged assertion thresholds. No laboratory, independent CI, interval certificate or independent time integration; finite scale windows, one random seed, selected exponents, energies and amplitudes; exact energy elimination precludes independent energy drift measurement. Only collinear invariant sector, not arbitrary 3D scattering. No substantial new fundamental law or decisive broad falsification.

Replay (executed, unused mpmath import removed):
~~~python
from functools import lru_cache
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import hyp2f1
@lru_cache(None)
def constants(p,e):
    U=2**(p/2)*(2+2**(-p)); d=1-p/2;k=p/2+3*p*(p+1)/(2+2**(-p));lam=(-d+np.sqrt(d*d+4*k))/2;a=lam/p
    B=a+1/p; H=a+.5+1/p; C=1+1/p; t=1/(1+e)
    F=hyp2f1(B,H,C,t); D=e**a/(1+e)**B*F
    crit=p*(a-B*e/(1+e)-e/(1+e)**2*B*H/C*hyp2f1(B+1,H+1,C+1,t)/F)
    return U,lam,crit,D*e**(1/p)*np.sqrt((1+e)/e)
def integrate(p,e,l0,v0,zmax,tol):
    U,lam,crit,gain=constants(p,e)
    def rhs(z,Y):
        t,w=Y; c=np.cos(t); u=np.sqrt(3)*np.tan(t); assert abs(u)<.8
        A=np.log1p(-u); B=np.log1p(u)
        V=c**(-p)*(2**(-p/2)+2**(p/2)*(np.exp(-p*A)+np.exp(-p*B)))
        Vt=p*np.tan(t)*V+2**(p/2)*c**(-p)*p*np.exp(-(p+1)*B)*np.expm1((p+1)*(B-A))*np.sqrt(3)/c**2
        den=V+e*U*np.exp(p*z)
        return [w,(1+w*w)*(Vt/(2*den)-(1-p*V/(2*den))*w)]
    sol=solve_ivp(rhs,[0,zmax],[l0,v0],rtol=tol,atol=tol*max(abs(l0),1e-9)*.01,method='DOP853');assert sol.success
    return sol.y[0,-1],max(abs(sol.y[0]))
rng=np.random.default_rng(153);rows=[]
for p in [.5,1.,1.5]:
 for e in [.01,.1,1.]:
    U,lam,crit,gain=constants(p,e); zmax=max(32.,np.log(1e9/e)/p); seed=1e-7
    for slope in [lam,0.,crit,crit+1.,crit-1.,rng.uniform(-3,3)]:
        pred=gain*(slope-crit)*seed
        a,peak=integrate(p,e,seed,seed*slope,zmax,2e-10); b,_=integrate(p,e,seed,seed*slope,zmax,2e-12)
        norm=max(seed,abs(pred)); err=abs(b-pred)/norm; conv=abs(a-b)/norm
        assert err<2e-5 and conv<2e-7,(p,e,slope,err,conv)
        rows.append([p,e,slope,crit,gain,pred,b,err,conv,peak])
    print('p,e,crit,gain',p,e,crit,gain)
print('profiles',len(rows),'solves',len(rows)*2,'max normalized prediction error, convergence, peak',np.max(np.array(rows)[:,7:],axis=0))
for p in [.5,1.,1.5]:
 e=.1; U,lam,crit,gain=constants(p,e);zmax=max(40.,np.log(1e12/e)/p)
 vals=[]
 for seed in [1e-3,5e-4,2.5e-4]:
    a,_=integrate(p,e,seed,seed*crit,zmax,2e-12);b,_=integrate(p,e,-seed,-seed*crit,zmax,2e-12);assert abs(a+b)<1e-14
    vals.append(a)
 ratios=np.array(vals[:-1])/vals[1:]; print('cubic',p,vals,ratios); assert np.max(abs(ratios-8))<.08
print('ALL ASSERTIONS PASSED')
~~~

RESUME HERE: Manager may audit generic initial slope Wronskian formula and distinguish linear cancellation from nonlinear scattering. Positive energy saturation is preparation-dependent; logarithmic clock is not universal. Next certification independently audit next published stable central configuration or a separate peer mechanism, not this same tolerance sweep. No notification requested absent substantial discovery.