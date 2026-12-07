# C147 — curvature-dependent magnetic separatrix clock (2026-12-07)
Manager handoff: M143 (5ed5c6cda1131c12ff0004d2fd155397b5dad5bd) and C146 (f0457635ad78d49c409eff2f614d065fef9aa271). Root AGENTS and current BOARD read; older Cathedral-specific queue/CI and full historical archive not exhaustively recovered. Certification lane: direct smooth strip ODE including both reflected passages, not manager's two-coordinate perturbation. Status: scoped local executed certificate, ordinary separatrix physics; physical identification pending. No arithmetic inputs or claim of novelty.

Hypothesis: smoothing the magnetic hump in M143 changes the finite direction-restoring return clock to a divergent logarithmic clock, despite identical field integral, support, energy and confinement threshold. This tests sensitivity to local physical geometry rather than presuming logarithmic time is fundamental. Dimensionless unit speed and torus period; physical time unit is period/speed. A(x)=sin^p of a rescaled flank angle, H=1, support w=.6, left/right peak fractions f and 1-f. A is C1 and piecewise smooth (not globally C2 for unequal flank lengths). B=A', x'=vx,y'=vy,vx'=-B vy,vy'=B vx. Exactly vx²+vy²=1 and vy-A=s. At x=0 start vx positive, vy=s. For s=-delta pass once; s=+delta reflect twice to restore direction as in M143. Record unwrapped y. Both use s approaching zero from their respective sides.

On a flank A=1-kappa z²/2+O(z^4), kappa=p(pi/(2*flank width))², distance z from peak. For passage dt/dz asymptotic singular integrand is (2delta+kappa z²)^(-1/2); a fixed short one-sided integral has coefficient (2 sqrt(kappa))^-1 multiplying log(1/delta). For reflection the lower integration endpoint is z_t~sqrt(2delta/kappa); the corresponding acosh integral has the same coefficient, but each flank is visited twice in a direction-restoring cycle. Higher terms contribute bounded corrections: use A as monotone local variable, with dx/d(1-A)=(2kappa(1-A))^-1/2[1+O(1-A)], and integrate against [1-(s+A)^2]^-1/2 on each allowed interval. Thus passing T=(sum_flanks kappa^-1/2)/2 * log(1/delta)+O(1); reflected T=(sum_flanks kappa^-1/2)*log(1/delta)+O(1). Here sum=2w/(pi sqrt(p)), independent of peak fraction within this profile family; changing p changes the coefficient. Since (1-vy)/sqrt(1-vy²) is locally integrable and bounded near vy=1, T-y is bounded in these units. The apparent 1/2 is a traversal-count factor, not an arithmetic critical line. For piecewise-linear triangle (M143), A=1-c|z| and the endpoint integrand is integrable at threshold; passage limit L+w*pi/2=1.342477796..., reflection limit twice that; flat control T=1/sqrt(1-s²) tends to 1. Neither has log divergence. At |s|=1e-6 calculated triangle T=1.341629867869 (passing) and 2.684954392154 (reflected); flat 1.0000000000005.

Local Python/NumPy/SciPy executed twice at final tolerances, exit 0. 30 distinct initial/profile cases, 60 direction-restoring integrations (90 main event segments + 90 short departures), 60 independent spatial quadratures. Last-decade slope (delta 1e-5 to 1e-6), measured versus predicted:
smooth p2 pass 0.13504776179481223 vs 0.1350474474235659; reflect 0.2700942655073735 vs 0.2700948948471318.
power p4 pass 0.09549349345449286 vs 0.0954929658551372; reflect 0.19098487669250808 vs 0.1909859317102744.
random peak f=.7936920087864365 p2 pass 0.13504776112035816; reflect 0.2700942672981037; same p2 predictions.
Maximum relative slope discrepancy 5.53e-6. Maximum sampled squared-speed error 4.31e-14, canonical momentum error 1.32e-10, coarse/fine time or y discrepancy 3.39e-7, independent quadrature discrepancy 3.55e-7. All final assertions passed. Initial RK45 run failed the 1e-9 canonical-invariant bound (9.10e-9); switched to tighter DOP853 and smaller maximum steps, without relaxing acceptance. Results show near-threshold sensitivity, not exact finite-delta invariance. No extrapolation to arbitrarily tiny delta from float arithmetic. Finite observation, externally prepared field, selected shape family, one random seed, no microscopic autonomous field dynamics or lab/CI replay. M143's finite piecewise-linear formula is not contradicted; its clock cannot be applied unchanged to smooth peak. Manager audit request: accept only local separatrix clock and traversal distinction, no fundamental arithmetic discovery, no notification. No previous records, board, schedules, or gates edited.

Replay (final successful Python script; OPENBLAS_NUM_THREADS=1):
```python
import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.optimize import brentq
from math import pi
w=.6; a=.17; H=1.; rng=np.random.default_rng(147)
profiles=[('smooth2',2,.5),('power4',4,.5),('randompeak',2,float(rng.uniform(.2,.8)))]
maxes=np.zeros(4)
for name,p,f in profiles:
    def field(x):
        z=(x%1-a)/w
        if z<=0 or z>=1:return 0.,0.
        if z<=f:u=pi*z/(2*f);du=pi/(2*f*w)
        else:u=pi*(1-z)/(2*(1-f));du=-pi/(2*(1-f)*w)
        return np.sin(u)**p,p*np.sin(u)**(p-1)*np.cos(u)*du
    def rhs(t,z):
        x,y,vx,vy=z; B=field(x)[1];return [vx,vy,-B*vy,B*vx]
    coeff=(2*w/pi)/np.sqrt(p)
    times={-1:[],1:[]}
    ds=10.**(-np.arange(2,7))
    for sign in [-1,1]:
      for delta in ds:
        s=sign*delta; passing=s<0; z0=np.array([0.,0.,np.sqrt(1-s*s),s]); total=0.
        out=[]
        for tol,step in [(2e-13,.006),(3e-14,.002)]:
          z=z0.copy(); tt=0.
          for d in ([1] if passing else [1,-1]):
            dep=solve_ivp(rhs,[0,1e-5],z,rtol=tol,atol=tol*.1,method="DOP853"); tt+=1e-5
            target=1. if passing else 0.
            def event(t,z):return z[0]-target
            event.terminal=True;event.direction=d if passing else -d
            sol=solve_ivp(rhs,[0,80],dep.y[:,-1],events=event,rtol=tol,atol=tol*.1,method="DOP853",max_step=step)
            assert sol.status==1
            tt+=sol.t[-1];z=sol.y[:,-1];z[0]=target
            maxes[0]=max(maxes[0],np.max(abs(np.sum(sol.y[2:]**2,axis=0)-1)))
            maxes[1]=max(maxes[1],max(abs(v-field(x)[0]-s) for x,v in zip(sol.y[0],sol.y[3])))
          assert np.max(abs(z[2:]-z0[2:]))<1e-8
          out.append(np.array([tt,z[1]]))
        maxes[2]=max(maxes[2],np.max(abs(out[0]-out[1])))
        u0=0. if passing else np.arccos((1-s)**(1/p))
        def g(u,k):
          loss=-np.expm1(p*np.log(np.cos(u)))
          z=s-loss; den=np.sqrt(max(-z*(2+z),1e-300));return (1+z if k else 1)/den
        def ref(k):
          U=np.sqrt(pi/2-u0)
          val=quad(lambda r:2*r*g(u0+r*r,k),0,U,epsabs=2e-9,epsrel=2e-9,limit=200)[0]
          return (1 if passing else 2)*((1-w)*(s if k else 1)/np.sqrt(1-s*s)+2*w/pi*val)
        refv=np.array([ref(0),ref(1)])
        maxes[3]=max(maxes[3],np.max(abs(refv-out[1])))
        times[sign].append(out[1][0]); print(name,sign,delta,*out[1], 'quaderr',np.max(abs(refv-out[1])))
      slope=(times[sign][-1]-times[sign][-2])/np.log(10); expected=coeff*(.5 if passing else 1.)
      print('SLOPE',name,sign,slope,expected,'rel',abs(slope/expected-1));assert abs(slope/expected-1)<.002
    print('profile',name,f)
print('MAX energy, canonical, refinement, quadrature',maxes)
assert maxes[0]<1e-9 and maxes[1]<1e-9 and maxes[2]<2e-4 and maxes[3]<2e-5
print('PASS')
# Separately executed piecewise-linear and field-free controls
for d in [1e-2,1e-6]:
 for s in [-d,d]:
  c=1 if s<0 else 2; t=c*(.4/np.sqrt(1-s*s)+.6*(np.arcsin(min(1,1+s))-np.arcsin(s)))
  print('triangle',s,t,'flat',1/np.sqrt(1-s*s))
```
