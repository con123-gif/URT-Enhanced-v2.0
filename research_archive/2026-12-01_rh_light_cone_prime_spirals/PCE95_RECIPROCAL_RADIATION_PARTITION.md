# PCE95 — outgoing radiation partition and noncommuting observability limits

2026-12-05. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped linear model; P1/G1 OPEN. Manager audit requested; no routine notification. Preflight: AGENTS.md, CONE_ENERGY.md blob 66f5f61a (PCE-HESSIAN), BOARD.md M99 tail (rotor lane), PCE94 exact commit d24413a3b7c1b336f71425837b00d3c03de51989 and its sole file/diff, continuity 61459cfd, state 91e1c96f, log 4fccb595, protocol ca67d897 inspected (large records only excerpts). Unrelated latest Cathedral CI summary 21:49:08 UTC run 47570960237 at 71d17fc PASS, not verification of PCE95. Earlier full records and independent audit not exhaustive. Follow PCE94 outgoing-flux handoff. No old queues, gates, workflows, board or schedule edited.

## Physical model and exact signed identity
Independently specified two mass-normalized oscillators x,y with positive stiffness K=[[a,c],[c,b]], a,b>0, 0<c²<ab. Each can be attached to a separate semi-infinite nondispersive taut string with no incoming waves, no initial string excitation and boundary displacement equal to its oscillator displacement. String tension tau, linear mass density mu, speed v=sqrt(tau/mu); outgoing solution u(r,t)=q(t-r/v) where retarded argument positive, zero otherwise. Reaction tau*u_r(0,t)=-(tau/v)*qdot, exact for this continuum (unit effective oscillator mass). This yields x''+d x'+a x+c y=0, y''+e y'+b y+c x=0, where d>=0 and e>0 are string impedances divided by respective oscillator masses; d=0 means absent x string. a,b,c have time^-2 units, d,e time^-1; calculations nondimensionalized by an independently chosen reference frequency. No arithmetic or fitted constants. This is an isolated two-mode mechanical model motivated by the parity-protected wave / rotor-coupled mode in PCE94, NOT a derivation of the entire PCE94 network's continuum-loaded reduction.

Take initial x=y=y'=0, x'=1 in reduced units. E=(x'^2+y'^2+a x²+2cxy+b y²)/2, E(0)=1/2. Exact balance E'=-d x'^2-e y'^2; outgoing powers are nonnegative and account for full lost local energy in the strings. All modes decay for c!=0: dissipativity excludes eigenvalues of positive real part; an imaginary-axis mode must have y'=0 by energy equality, hence y=0 for nonzero frequency, then x=0 by coupling; zero frequency excluded by K>0. This proves exponential decay for fixed coefficients, not uniform in c. Sign of c is immaterial.

Write A=int_0^infty x'^2 dt, B=int y'^2 dt, S=int x y' dt=-int y x' dt, C=int x'y' dt; all finite. Integrated kinetic balance gives d A+e B=1/2 and e B=-c S. Integrated derivative of x'y' gives (d+e)C=(b-a)S. Integrated derivatives of xx', yy', xy', yx' eliminate position covariances: multiplying the xy' equation by a and the yx' equation by b and subtracting gives c(A-B)=(a-b)C-(a e+b d)S. Hence c(A-B)=-L S, L=(a-b)^2/(d+e)+a e+b d. In particular c(A-B) is signed, whereas both outlet energies are positive.

Exact total fraction of initial energy emitted into y string:
F_y=2e B=e/[d+e+d e L/c²].
For d=0, F_y=1 for every c!=0, no matter how small or detuned. For fixed d>0, F_y tends to zero as c->0. At equal bare squared frequencies a=b, F_y=e/(d+e)*c²/(c²+d e a). This is a calibrated branching prediction; the dimensionless crossover depends on independently measured stiffness, coupling and impedances. At c=0 the y outlet receives nothing for this preparation, even if d=0. The discontinuity at (c,d)=(0,0) and infinite observation time is genuine, not a new arithmetic threshold.

## Finite aperture in time, complex poles and observability
At fixed d=0 and e>0, the characteristic polynomial is (s²+a)(s²+es+b)-c². At c=0 the root s0=i sqrt(a) is simple. Implicit differentiation in c² gives s=s0+c²/[2s0(b-a+e s0)]+O(c^4) and
-Re(s)=c² e/[2((b-a)^2+a e²)]+O(c^4).
Thus at any fixed radiation impedance, the protected amplitude decay rate is quadratic in symmetry-breaking coupling even at exact bare-frequency degeneracy, despite the linear splitting in the closed system. The expansion is not uniform in e->0 or degeneracy of the full polynomial. It does not imply universal ratios or an RH critical exponent.

For any finite T define F_y(T)=2e int_0^T y'^2 dt. Bright energy E_y=(y'^2+b y²)/2 obeys E_y'=-e y'^2-c x y' <= -(e/2)y'^2+c² x²/(2e). Since x²<=1/lambda_min(K) by total initial energy, F_y(T)<=2c² T/(e lambda_min(K)). Also F_y(T)<=F_y<=F_y(T)+2E(T) from balance. Thus finite-time radiation vanishes as c->0 at fixed e,T even when the infinite-time fraction equals one. This is a precise noncommuting limit, not a statement about a specific detector's linewidth or a finite physical string with reflections.

Physical measurement: calibrate stiffness matrix statically, independently measure string impedance from tension and density, prepare a unit mass-normalized x velocity pulse with y initially resting, record outgoing y energy flux (tau/v times boundary velocity squared, restoring units). Sweep weak coupling at equal bare frequencies and repeat with small independent x outlet. Compare predicted branching curve and ringdown exponent, and check energy at all times. Controls: detuning, power-law b/a, randomly selected stiffnesses, absent x outlet and finite x outlet. Finite observation can underestimate eventual radiation even with no competing loss. Experiment requires reflection-free observation window or absorbing termination and linear small-amplitude operation. No physical device tested.

## Executed certificate
Container Python/NumPy/SciPy/mpmath. 24 material configurations, 504 primary covariance/pole cases (432 standard +72 weak), 20 direct ODE trajectories with paired covariance calculations, four additional competition checks. All final assertions passed. First double-precision weak-coupling Lyapunov test failed absolute 2e-8 tolerance (2.33281575e-7 residual at a=b=1,e=2,c=.0005); replaced weak-coupling covariance solve with 50-digit linear system, reran whole script without loosening tolerance. Max primary identity residual 3.4841463048e-11, max pole relative residual 7.49861816285e-6. Direct energy balance max 4.5200073018e-8, max eventual flux interval numerical violation 4.5200073044e-8. Finite bound checked at all solver output times. Some integration windows capped at 2500 time units; interval bound rather than pretending full decay. At a=b=1,e=.5,d=0,c=.05, t=2500, F_y(T)=.999996611323, remaining normalized energy .000003375071, predicted eventual 1. With d=.05,c=.05, eventual .0826446280992, measured .0826446280233 at t=575.293. With d=.05,c=.25, eventual .649350649351, measured .649350649333. At a=b=1,d=.001,e=.5, c=.1,.03,.01,.003 gives predicted and covariance-checked fractions .9504799924,.6415739949,.1663339987,.0176464360. Numerical verification does not establish laboratory performance. Conventional passive mechanical radiation and mode coupling, no literature novelty asserted, no RH-specific discovery or broad falsification. No fresh CI or independent audit.

Reproduce exactly:
~~~python
import numpy as np
from scipy.linalg import solve_continuous_lyapunov, eigvals
from scipy.integrate import solve_ivp
import mpmath as mp
rng=np.random.default_rng(951205)

def check(a,b,c,d,e):
    K=np.array([[a,c],[c,b]]); assert np.linalg.eigvalsh(K)[0]>0
    D=np.diag([d,e]); M=np.block([[np.zeros((2,2)),np.eye(2)],[-K,-D]])
    ev=eigvals(M); assert ev.real.max()<0
    z=np.array([0.,0.,1.,0.]);
    if abs(c)/np.sqrt(a*b)<.001:
        with mp.workdps(50):
            R=mp.matrix(M.tolist()); G=mp.matrix(16,16); h=mp.matrix(16,1)
            for i in range(4):
                for j in range(4):
                    for k in range(4):
                        G[4*i+j,4*k+j]+=R[i,k];G[4*i+j,4*i+k]+=R[j,k]
                    h[4*i+j]=-int(i==j==2)
            P=np.array(list(mp.lu_solve(G,h)),float).reshape(4,4)
    else: P=solve_continuous_lyapunov(M,-np.outer(z,z))
    A,B=P[2,2],P[3,3]; S=P[0,3]; C=P[2,3]
    L=(a-b)**2/(d+e)+a*e+b*d
    f=e/(d+e+d*e*L/c**2)
    err=max(abs(2*e*B-f),abs(2*d*A+2*e*B-1),abs(e*B+c*S),abs((d+e)*C-(b-a)*S),abs(c*(A-B)+L*S)/(1+abs(L*S)))
    assert err<2e-8,(a,b,c,d,e,err)
    return M,f,err,ev

count=0; err=0.; poleerr=0.
materials=[(1.,1.),(1.,2.),(2.,1.)]+[(1.,float(j)**p) for j in (2,3,4) for p in (-.5,.5,1.)]+[tuple(rng.uniform(.5,3,2)) for _ in range(12)]
for a,b in materials:
    for e in (.2,1.,2.):
        for d in (0.,.01,.2):
            for frac in (.03,.2):
                c=frac*np.sqrt(a*b); M,f,x,ev=check(a,b,c,d,e);err=max(err,x);count+=1
    for e in (.2,1.,2.):
        c=.0005*np.sqrt(a*b); M,f,x,ev=check(a,b,c,0.,e);count+=1;err=max(err,x)
        root=ev[np.argmin(abs(ev-1j*np.sqrt(a)))]; pred=c*c*e/(2*((b-a)**2+a*e*e)); pe=abs(-root.real/pred-1);poleerr=max(poleerr,pe);assert pe<.001
print('lyapunov cases',count,'max identity abs residual',err,'max pole relative residual',poleerr)
maxen=maxflux=0.;n=0
for a,b in [(1.,1.),(1.,2.)]+[tuple(rng.uniform(.7,1.5,2)) for _ in range(3)]:
  for d in (0.,.05):
    for frac in (.05,.25):
      e=.5;c=frac*np.sqrt(a*b);M,f,_,ev=check(a,b,c,d,e);z0=np.array([0.,0.,1.,0.,0.,0.]);tmax=16/(-ev.real.max());tmax=min(tmax,2500.)
      def rhs(t,z):return np.r_[M@z[:4],2*d*z[2]**2,2*e*z[3]**2]
      sol=solve_ivp(rhs,[0,tmax],z0,method='DOP853',rtol=2e-9,atol=2e-11);assert sol.success;n+=1
      z=sol.y;H=a*z[0]**2+2*c*z[0]*z[1]+b*z[1]**2+z[2]**2+z[3]**2
      en=max(abs(H+z[4]+z[5]-1));maxen=max(maxen,en);assert en<2e-7
      q=max(z[5,-1]-f,f-z[5,-1]-H[-1],0);maxflux=max(maxflux,q);assert q<2e-7
      lmin=np.linalg.eigvalsh([[a,c],[c,b]])[0];assert np.max(z[5]-2*c*c*sol.t/(e*lmin))<2e-7
      if a==b==1.:print('time example',d,frac,'t',tmax,'F_y',z[5,-1],'remaining',H[-1],'infinite',f)
print('trajectory count',n,'max energy residual',maxen,'max flux interval violation',maxflux)
for c in (.1,.03,.01,.003):
    _,f,_,_=check(1.,1.,c,.001,.5);print('competition',c,f)
~~~

RESUME HERE: manager may audit exact integrated signed identity and the noncommuting limits. Next distinct experiment: replace nondispersive strings with independent dispersive lattice leads, whose impedance depends on frequency and has band edges; investigate whether genuine trapping and persistent energy invalidate unit escape at arbitrarily small coupling, with bound-mode projection and flux conservation independently checked. Do not merely repeat generic linewidth sweeps. Prior records preserved.
