# PA152 — asymptotic binary torus and remote quadrupole discriminator (2026-12-08)

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, for the scoped asymptotic and force expansion below. P1/G1 OPEN. Manager handoff. Preflight root AGENTS a45bff80, continuity protocol, BOARD b8b2dcc35e1cbaef1baa0db6e8fd3b3cdfd0bb9b (M152 and I150 audit), PA151 blob 81adb4e22a56dff5b8fe211432e4b56f08c23b1c, commit 20cb5bf752e0477a563c42a1bf1a6f75472fa71c. Prior PA151 established indefinite winding despite zero total J, not asymptotic torus matching. M152 established convergence of e,j and divergent log clock rate, not phase matching or the outer quadrupole. Full historical discussions, all auxiliary records and old Cathedral state/log/CI not exhaustively recovered. No old gates, peer files, workflows or schedule changes; separate project.

## Audit of M152

ACCEPT scoped Jacobi factors: K=|u|²/4+|w|²/3, xddot=-2g(x)-(g+-g-), yddot=-3(g++g-)/2, e'=-u·(g+-g-)/2 and j'=-x cross (g+-g-)/2. Pair potentials diverge positively at zero and have finite lower bounds; energy bounds velocities and individual pair potentials above, hence global collision-free existence. On the bootstrap, v>=-r^-p/p and e<=e0/2 give r<=B, v>=v(1) gives |u|<=U. The eigenvalues of Dg give the stated operator norm bound; integration yields L(d) and the impulse A. Strict margins close the first exit argument; no assumption about limiting binary periodicity is needed. ydot->W, W·n>=c; y/t->W; bounded binary radius/velocity implies t d(log rho)/dt->1. The lower bound on angular velocity is correct. The manager's 24 numerical trajectories were not replayed verbatim. Independent Cartesian experiments below check the same sufficient inequalities for different preparations and an additional observable.

## Stronger regular-cluster conclusion: actual asymptotic isolated clock

Assume M152 sufficient conditions for equal masses, 0<p<2<k, positive j0. Dimensionless mass, relaxed bond length and inertial time units fixed by material; v(r)=-r^-p/p+r^-k/k. Let e=|u|²/4+v, j=x cross u/2. Add a strict noncircularity margin e0-de > min_r U_eff(r,j0+dj), where de=UB L(d0)/2, dj=B² L(d0)/2 are M152 bounds. U_eff=j²/r²+v(r). Its unique minimum solves r^(2-p)-r^(2-k)=2j²: left side strictly increases from -infinity to infinity. The minimum value increases with positive j since U_eff increases pointwise and the minimizer is finite. Hence the binary remains in a compact set of regular bound tori (e<0, j>0, and energy strictly above effective minimum). Two simple turning points r_- and r_+ exist. This extra sufficient condition is not necessary; it excludes circular and separatrix degeneracy.

The isolated central Hamiltonian in canonical relative momentum P=u/2 is H_b=|P|²+v(r). On the compact regular region choose smooth radial action I=(1/pi) integral_{r_-}^{r_+} sqrt(e-U_eff) dr and angular action j, with smooth torus angles modulo 2pi (standard central-force action-angle construction via radial Hamilton-Jacobi quadrature; turning points handled by regular phase charts). Frequencies omega(I,j)=grad H_b are smooth and bounded on this compact action region. The tidal perturbation of the binary vector field is O(t^(-p-2)) by M152, with bounded coordinate Jacobians. In these coordinates Jdot=O(t^(-p-2)), theta_dot=omega(J)+O(t^(-p-2)), where J=(I,j). Therefore J-J_inf=O(t^(-p-1)), and for continuous lifts along the orbit,
theta_dot-omega(J_inf)=O(t^(-p-1)),
theta(t)=omega(J_inf)t+theta_inf+O(t^-p).
The latter follows by integrability of the frequency difference for every p>0. Compact smooth inverse coordinates give asymptotic matching to one isolated central orbit with state error O(t^-p); the actions themselves match faster. This is a real persistent physical-time torus clock, not just a lower bound on winding. Rational frequency ratio gives a periodic isolated orbit, otherwise quasiperiodic. No assertion of universal ratio, or that all binary preparations meet the regularity condition. In the logarithm of total radius, t~constant exp(z), so the asymptotic phase has exponentially increasing rate rather than constant log-frequency. This does not require any arithmetic input or RH assumption.

Independent prediction: radial period of the limiting isolated orbit is P_r=integral_{r_-}^{r_+} dr/sqrt(e_inf-U_eff(r,j_inf)), from rdot=±2 sqrt(e-U_eff). It is calculable by calibrated force and independently measured e,j, not a fitted period. Finite endpoint e,j approximate the limit with M152 tail bounds. The predicted period depends on material exponents and conserved internal data.

## Remote measurement: rotating quadrupole, not a logarithmic wave

A detector following the departing body's relative coordinate y can distinguish the clock from a truly scale-locked oscillator without observing the internal winding directly. Put R=|y|, n=y/R, a=n·x, g_m(y)=|y|^-m y, m=p+2 or k+2. Symmetric expansion cancels every odd power of x. For bounded x and large R,
yddot+3g(y)=Q_{p+2}-Q_{k+2}+O(|x|^4 [R^(-p-5)+R^(-k-5)]),
Q_m=-(3m/8) R^(-m-1) {[(m+2)a²-|x|²]n-2 a x}.
Here g=g_{p+2}-g_{k+2}. Derivation: g(y+x/2)+g(y-x/2)=2g(y)+(1/4)D²g(y)[x,x]+O(|x|^4 sup||D⁴g||); directly differentiating g_m gives D²g_m=m R^(-m-1){[(m+2)a²-|x|²]n-2 a x}. Multiply by -3/2. Homogeneity and uniform separation from zero bound the remainder. For n_perp a unit oriented perpendicular and x=r(cos beta n+sin beta n_perp),
n_perp·Q_m=(3m/8)R^(-m-1) r² sin(2 beta).
The outward observer therefore sees a leading double-bearing quadrupole with envelope R^(-p-3), not a constant-frequency log-radius mode. A monopole point-pair control has identically zero residual; exchanging x with -x leaves the entire force exactly invariant. The noncircular clock may have modulation/sidebands; no claim that the waveform is a pure sinusoid. The force coefficient and envelope depend on material exponent; the angular phase depends on limiting actions. In dimensional variables multiply the attractive/repulsive contributions by their independently calibrated force constants and account for masses; these normalized numbers are not universal physical constants. The expansion is a conventional Newtonian multipole identity, not a claim of literature novelty.

Test: measure binary e,j (or independent spectroscopy), outgoing y, relative acceleration with known monopole removed, and bearing; compare P_r and vector Q, vary independently calibrated exponents and preparation. Remote residual is small relative to monopole (order r²/R²), a severe real measurement limitation. No laboratory realization asserted. This excludes an interpretation of the regular bound-cluster clock as a fixed log frequency in the stated class, not a general RH physical hypothesis. Next: manager should test nonintegrable coupling or successive interaction-event intervals in genuinely scale-changing cluster geometry; no further sweep of prepared ordinary clock is required.

## Executed independent checks

Local container NumPy/SciPy, full Cartesian pair-force rather than manager Jacobi solver; 8 preparations x 2 tolerances = 16 trajectories, duration 300, 15001 samples each, event detection for pericenters. Force exponent pairs (.5,3),(1,4),(1.5,6), additional (1,3),(1,6), seeded random orientations, radial and tangential speeds; finite energy and exponents chosen without arithmetic inputs. Both integrations DOP853, not independent libraries. First attempt failed the extra noncircularity sufficient-condition check at the first profile (initial radial speed .06 and distance 160), before integration; increased radial speed and initial separation, explicitly to satisfy the analytic sufficient bound, without relaxing assertions. Final all assertions passed. Fine maximum absolute energy drift 3.718803043284424e-12. Scale-normalized vector quadrupole error max 3.1170411541866396e-5 across all times, max 1.4955211165667377e-6 over last 1000 sampled points (normalization R^(-p-3)r², not relative error at waveform nodes). Maximum relative difference of last ten radial intervals from independently quadrature-calculated endpoint-state period 5.3622605911129995e-8. Periods at fixed radial .22, tangential .4, phase .7, R=160, p=1: 3.5090978071088834 for k=3 and 2.155258726808214 for k=6; ratio is not constant. At p=1,k=4, phase zero, R=320 period 2.8166450331704542. Late events are finite-window checks; they do not empirically establish infinite-time angle matching (analytic argument above). No direct numerical action-angle lift comparison, laboratory or independent CI validation; one random seed, deliberately noncircular prepared binary, unmatched energies across force laws, known exact force used to compute rather than instrumentally measure acceleration.

Replay executed in local container:
~~~python
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq
rng=np.random.default_rng(15208)
def cross(a,b):return a[...,0]*b[...,1]-a[...,1]*b[...,0]
def trial(p,k,phase,rad,speed,R,tol):
 def v(r):return -r**(-p)/p+r**(-k)/k
 def grad(d):
  r=np.linalg.norm(d,axis=-1)[...,None];return (r**(-p-2)-r**(-k-2))*d
 def acc(q):
  a=np.zeros_like(q)
  for i in range(3):
   for j in range(i):
    f=grad(q[i]-q[j]);a[i]-=f;a[j]+=f
  return a
 def rhs(t,z):return np.r_[z[6:],acc(z[:6].reshape(3,2)).ravel()]
 x=np.array([np.cos(phase),np.sin(phase)]);u=rad*x+speed*np.array([-x[1],x[0]]);y=np.array([R,0.]);w=np.array([3.,0.]);q=np.array([-y/3-x/2,-y/3+x/2,2*y/3]);vel=np.array([-w/3-u/2,-w/3+u/2,2*w/3]);z0=np.r_[q.ravel(),vel.ravel()]
 e0=np.dot(u,u)/4+v(1.);j0=cross(x,u)/2
 B=(2/(-p*e0))**(1/p);U=2*np.sqrt(e0/2-v(1.));c=1.5;d0=R-B/2;L=(d0**(-p-1)+d0**(-k-1))/c;de=U*B*L/2;dj=B*B*L/2
 assert d0>0 and 3*(d0**(-p)/p+d0**(-k)/k)/c<c and de<-e0/2 and dj<j0/2
 def eff(r,j):return j*j/r**2+v(r)
 def rm(j):return brentq(lambda r:r**(2-p)-r**(2-k)-2*j*j,.1,10.)
 assert e0-de>eff(rm(j0+dj),j0+dj)
 def peri(t,z):
  q=z[:6].reshape(3,2);w=z[6:].reshape(3,2);return np.dot(q[1]-q[0],w[1]-w[0])
 peri.direction=1
 t=np.linspace(0,300,15001);sol=solve_ivp(rhs,[0,t[-1]],z0,t_eval=t,events=peri,rtol=tol,atol=tol*.03,method='DOP853');assert sol.success
 q=sol.y[:6].T.reshape(-1,3,2);u=sol.y[6:].T.reshape(-1,3,2);x=q[:,1]-q[:,0];xx=u[:,1]-u[:,0];y=q[:,2]-(q[:,1]+q[:,0])/2;r=np.linalg.norm(x,axis=1);Rr=np.linalg.norm(y,axis=1);n=y/Rr[:,None];e=np.sum(xx**2,axis=1)/4+v(r);j=cross(x,xx)/2
 H=np.sum(u*u,axis=(1,2))/2+sum(v(np.linalg.norm(q[:,i]-q[:,l],axis=1)) for i in range(3) for l in range(i));err=max(abs(H-H[0]));assert err<1e-7
 assert max(abs(e-e0))<de and max(abs(j-j0))<dj
 a=-1.5*(grad(q[:,2]-q[:,0])+grad(q[:,2]-q[:,1]));res=a+3*grad(y)
 a0=np.sum(n*x,axis=1);r2=r*r
 def Q(m):return (-3*m/8)*Rr[:,None]**(-m-1)*(( (m+2)*a0*a0-r2)[:,None]*n-2*a0[:,None]*x)
 pred=Q(p+2)-Q(k+2)
 qe=np.linalg.norm(res-pred,axis=1)/(Rr**(-p-3)*r2)
 assert max(qe)<.002 and max(qe[-1000:])<.00002
 E,J=e[-1],j[-1];b=rm(J);lo=brentq(lambda r:eff(r,J)-E,.1,b);hi=brentq(lambda r:eff(r,J)-E,b,B*1.1)
 def integrand(theta):
  r=lo+(hi-lo)*np.sin(theta)**2;dr=(hi-lo)*np.sin(2*theta);return dr/np.sqrt(E-eff(r,J))
 period=quad(integrand,0,np.pi/2,epsabs=1e-9)[0]
 times=sol.t_events[0];assert len(times)>10
 observed=np.diff(times)[-10:];pe=max(abs(observed/period-1));assert pe<2e-5
 return np.array([err,max(qe),max(qe[-1000:]),period,pe,e[-1],j[-1],len(times),de,dj])
profiles=[(p,k,ph,rad,s,R) for p,k in [(.5,3),(1,4),(1.5,6)] for ph,rad,s,R in [(0,.22,.4,320.),(rng.uniform(0,6.28),rng.uniform(.20,.25),rng.uniform(.35,.45),320.)]]
profiles += [(1,k,.7,.22,.4,160.) for k in [3,6]]
rows=[]
for pr in profiles:
 a=trial(*pr,2e-10);b=trial(*pr,2e-12);assert abs(a[3]/b[3]-1)<1e-7;rows.append(b);print('ROW',pr,b.tolist(),flush=True)
print('MAX',np.max(rows,axis=0).tolist())
~~~

No notification: conventional scoped counterexample/discriminator, no substantial independently generated arithmetic or fundamental physical discovery. Manager may independently audit the regular torus matching and remote force expansion. Prior protected records unchanged.
