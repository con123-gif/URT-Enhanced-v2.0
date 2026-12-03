# P-U40 — conservative defect screening, radiation and wall return — 2026-12-03

P1/G1 OPEN; manager handoff. Continuation of P-U39 (7f4213cd91651e7ced70ad9bc0034147d2f37552) and U38. Root AGENTS, leading state/log/protocol/continuity, directory listing, BOARD M44 tail, and SC26 read. SC26 studied externally imposed inverse-square potential and static GP minimization, not this reciprocal relativistic evolution. No U40 file on directory listing. Board's optical lane is retained in broad reciprocal-wave scope; this is U39's explicit next step. Separate Cathedral orchestrator summary reported PASS at 12e806a, run 47117237896, not a verification of this note. No protected files, schedules, or other agents' results changed. Prior archives and all transcripts were not exhaustively searched.

## Hypothesis and exact prediction

Does the self-generated inverse-square attraction in U39 spontaneously screen itself under conservative dynamics, rather than only under minimization? Use the same nondimensional relativistic triplet F=h(r,t) rhat and real scalar s, cavity F(R)=rhat, s(R)=0; add optional positive sextic d*s^6/6 to the potential as a generic nonlinear power control. V=(h²-1)²/4+k(h²-1)s²/2+b s⁴/4+d s⁶/6, b>k², d>=0. Canonical wave equations have characteristic speed 1; physical time unit 1/(sqrt(lambda)*v*c) in the spatial units of U39 (v is vacuum amplitude, not velocity). Fixed walls do no work. Radial reduction u=r*h, w=r*s:
u_tt=u_rr-[2/r²+h²-1+k*s²]u;
w_tt=w_rr-[k(h²-1)+b*s²+d*s⁴]w.
At origin u=w=0; regular h=O(r), s=O(1). At wall u=R,w=0.

Energy divided by 4pi (up to fixed boundary term R/2) is integral [ (u_t²+w_t²+u_r²+w_r²)/2+h²+r² V ] dr. In full cavity, a trajectory near uncondensed saddle with energy E0 cannot converge in energy norm to the lower-energy stationary state with zero velocities: continuity and conservation contradict E0-E_stationary>0. This does not rule out local relaxation by exporting excess energy. Local transformed energy obeys flux -u_t u_r-w_t w_r; actual physical radial energy differs by boundary term -(u²+w²)/(2r), so use its corresponding flux if measuring physical fields. Numerically define local transformed energy through node j including bonds up to j but not bond j to j+1; exact semidiscrete dE_local/dt = (x[j+1]-x[j]) dot v[j]/dx. Integrate its negative as outward flux. This identity is an independent energy ledger, not a fit.

Predict early singlet growth rate sqrt(-lowest eigenvalue of -d²/dr²+k(h_base²-1)) where negative; sextic and quartic coefficients do not enter this linear rate, but affect final screening. For stable controls start with a small displacement in lowest mode and zero velocity; for unstable controls prepare a small growing-mode seed (not vacuum nucleation); random runs perturb it smoothly. A reflected signal emitted near measurement radius 16 can return after roughly 2*(R-16) in these units. This is a guide to windows, not a rigorous first-return time: initial eigenmode extends throughout cavity, waves emitted at different radii and discrete wave dispersion complicate it.

## Executed results

13 velocity-Verlet trajectories to t=360 (5 baseline size/refinement, 5 null/material incl sextic, 3 randomized material and smooth seed controls), local NumPy/SciPy, OPENBLAS_NUM_THREADS=1. Uncondensed background solved by Newton and stationary comparison by minimization + Newton; these are only reference states, the actual trajectory is conservative. All assertions passed. For R=256,dx=.1,dt=.025,k=.5,b=1: predicted growth .113955120, measured .113954760; stationary energy gap .0525564924; local outward transformed energy mean .0548964 over t=280..360; local RMS configuration error relative to initial saddle-to-stationary distance .0047523 within r<=16. Local mean g_eff over radius 8..16 = .231822 versus stationary .2399372, not a selected critical constant; no log node ladder. For R=128 same dx/dt, local RMS error before approximate return .0190218, after return .4137777; outward energy drops from .0549003 to .0260614; measured g_eff increases .2316844 to .5661097. Changing R with same early instability and local material gives a clear wall-return discriminator rather than universal asymptotic stability. At R=64 the .2 and zero coupling controls remain at seed amplitude .0001. Sextic control d=4 shares the linear growth but late screening differs. Random controls give pre-return g_eff .17014,.16810,.17205; closeness to 1/4 in the baseline is not universal.

Worst absolute full transformed energy error 2.89e-5 (k=.7), worst local ledger residual 6.16e-5, both small relative to that run's stationary gap .200309. Refined R=256 errors 6.34e-8 and 9.19e-8. Numerical assertions are finite-grid checks, not interval bounds; no physical momentum conservation claimed in fixed radial cavity. Measured early rates depend on prepared growing-mode seed. No proof of long-time asymptotic screening, absence of other attractor-like local states, nonradial stability, arithmetic frequency hierarchy or universal threshold. No direct RH/golden spiral interaction generated in this real radial model. The investigator chose the action, cavity, topological sector, couplings, seed, and observation windows. No empirical measurement or literature novelty claimed. The generic phenomenon of local radiative relaxation in a conservative wave system is not evidence for RH. Scoped physical result: actual causal nonlinear screening and boundary return distinguish local relaxation from global energy minimization.

Independent observable: calibrate v, lambda, wave speed, k,b and cavity independently; prepare a radial defect and weak scalar perturbation; measure growth in the lowest spatial mode, outgoing radial energy flux (with physical surface term correction), and local h,s amplitudes before and after controlled wall returns. Compare zero coupling, below-threshold cavity, and changed nonlinear power at matched linear attraction. No prime data in construction. No substantial new fundamental law or decisive broad falsification.

## Executed reproduction

Save as u40.py and run OPENBLAS_NUM_THREADS=1 python u40.py. Code as executed:

~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.sparse import diags,bmat
from scipy.sparse.linalg import spsolve
from scipy.optimize import minimize

def run(R,dx,dt,k,b,d=0,seed=0,T=360):
 n=round(R/dx)-1;dx=R/(n+1);r=dx*np.arange(1,n+1);off=np.full(n-1,-1/dx**2)
 def D(u,right):return (2*u-np.r_[0,u[:-1]]-np.r_[u[1:],right])/dx**2
 def mat(a):return diags([off,2/dx**2+a,off],[-1,0,1],format='csc')
 def pot(h,s):return h*h+r*r*((h*h-1)**2/4+k*(h*h-1)*s*s/2+b*s**4/4+d*s**6/6)
 def F(x):
  u,w=x;h=u/r;s=w/r;a=h*h-1
  return -np.array([D(u,R)+(2/r**2+a+k*s*s)*u,D(w,0)+(k*a+b*s*s+d*s**4)*w])
 def bonds(x):return np.diff(np.column_stack([np.zeros(2),x,[R,0]]),axis=1)
 def E(x,v):return dx*(.5*np.sum(v*v)+.5*np.sum(bonds(x)**2)/dx**2+sum(pot(*(x/r))))
 def Hess(x):
  h,s=x/r;C=diags(2*k*h*s)
  return bmat([[mat(2/r**2+3*h*h-1+k*s*s),C],[C,mat(k*(h*h-1)+3*b*s*s+5*d*s**4)]],format='csc')
 u=r*r/np.sqrt(r*r+2)
 for _ in range(15):
  f=F(np.array([u,np.zeros(n)]))[0];u+=spsolve(mat(2/r**2+3*(u/r)**2-1),f)
 assert max(abs(F(np.array([u,np.zeros(n)]))[0]))<1e-8
 h=u/r;lam,z=eigh_tridiagonal(2/dx**2+k*(h*h-1),off,select='i',select_range=(0,0));lam=lam[0];z=z[:,0];z*=np.sign(sum(z));z/=max(abs(z/r));gamma=np.sqrt(max(0,-lam));base=np.array([u,np.zeros(n)]);zero=np.zeros_like(base);Eb=E(base,zero)
 if lam<0:
  def fg(y):
   x=y.reshape(2,n);return E(x,zero),-dx*F(x).ravel()
  st=minimize(fg,np.array([u,.35*z]).ravel(),jac=True,method='L-BFGS-B',options=dict(gtol=1e-9,ftol=1e-14,maxiter=16000,maxcor=30)).x.reshape(2,n)
  for _ in range(8):
   st+=spsolve(Hess(st),F(st).ravel()).reshape(2,n)
  assert np.max(abs(F(st)))<1e-8 and np.min(st[1])>0
 else:st=base.copy()
 gap=Eb-E(st,zero);x=base.copy();x[1]=1e-4*z;v=zero.copy();v[1]=gamma*x[1]
 if seed:
  rng=np.random.default_rng(seed);x[1]*=1+.1*sum(rng.normal()*np.sin(j*np.pi*r/R)/j for j in range(1,6));v[1]=gamma*x[1]
 E0=E(x,v);j=round(16/dx);mask=(r>=8)&(r<=16);core=r<=16
 def local(x,v):return dx*(.5*np.sum(v[:,:j]**2)+.5*np.sum(bonds(x)[:,:j]**2)/dx**2+sum(pot(*(x/r))[:j]))
 def flux(x,v):return -np.dot(x[:,j]-x[:,j-1],v[:,j-1])/dx
 def meas(t):
  hh,ss=x/r;return [t, np.dot(x[1],z)/np.dot(z,z), max(abs(ss)), np.median(r[mask]**2*(k*(1-hh[mask]**2)-b*ss[mask]**2-d*ss[mask]**4)), np.linalg.norm((x-st)[:,core])*np.sqrt(dx), local(x,v)-L0, integ, E(x,v)-E0]
 L0=local(x,v);integ=0.;fprev=flux(x,v);rec=[meas(0)];a=F(x);stride=round(.5/dt)
 for step in range(1,round(T/dt)+1):
  v+=.5*dt*a;x+=dt*v;a=F(x);v+=.5*dt*a
  fnew=flux(x,v);integ+=.5*dt*(fprev+fnew);fprev=fnew
  if step%stride==0:rec.append(meas(step*dt))
 A=np.array(rec);early=(A[:,1]>2e-4)&(A[:,1]<.003)&(A[:,0]<120);growth=np.polyfit(A[early,0],np.log(A[early,1]),1)[0] if sum(early)>5 and lam<0 else 0
 err=max(abs(A[:,7]));ledger=max(abs(A[:,5]+A[:,6]));statg=np.median(r[mask]**2*(k*(1-(st[0]/r)[mask]**2)-b*(st[1]/r)[mask]**2-d*(st[1]/r)[mask]**4));scale=max(gap,1e-8);dist0=np.linalg.norm((base-st)[:,core])*np.sqrt(dx)
 # windows before and after possible wall return (2*(R-16)); late snapshot averages not asymptotic convergence
 pre=(A[:,0]>=140)&(A[:,0]<min(T,2*(R-16)));late=A[:,0]>=T-80
 def window(mask):
  if not np.any(mask):return None
  return np.round([np.mean(A[mask,2]),np.mean(A[mask,3]),np.sqrt(np.mean(A[mask,4]**2))/max(dist0,1e-15) if gap>0 else 0,np.mean(A[mask,6])],7).tolist()
 print(f'R={R} dx={dx} dt={dt} k={k:.6f} b={b:.6f} d={d} seed={seed} lambda={lam:.10g} gamma={gamma:.9g} fit={growth:.9g} gap={gap:.9g} statg={statg:.8g} peak={max(A[:,2]):.8g} dE={err:.3g} ledger={ledger:.3g} pre={window(pre)} late={window(late)}',flush=True)
 if gamma>0:assert abs(growth/gamma-1)<.015 and err/scale<.006 and ledger/scale<.02
 else:assert max(A[:,2])<.001 and err<1e-7
 return A
if __name__=='__main__':
 for R,dx,dt in [(64,.2,.05),(128,.2,.05),(256,.2,.05),(128,.1,.025),(256,.1,.025)]:run(R,dx,dt,.5,1)
 for k,b,d in [(0,1,0),(.2,1,0),(.5,2,0),(.5,1,4),(.7,1,0)]:run(64,.2,.05,k,b,d)
 rng=np.random.default_rng(40)
 for j in range(1,4):run(128,.2,.05,rng.uniform(.45,.7),rng.uniform(1,2),0,j)
~~~

Receipt (pre/late = mean max |s|, mean median g_eff, normalized local configuration RMS error, mean integrated outward energy):
~~~text
R=64 dx=0.2 dt=0.05 k=0.500000 b=1.000000 d=0 seed=0 lambda=-0.01298531313 gamma=0.113953118 fit=0.113952631 gap=0.0378686441 statg=0.35659056 peak=0.39226989 dE=5.9e-07 ledger=1.96e-06 pre=None late=[0.3030695, 0.4783331, 0.2671013, 0.0304692]
R=128 dx=0.2 dt=0.05 k=0.500000 b=1.000000 d=0 seed=0 lambda=-0.01298540562 gamma=0.113953524 fit=0.113953036 gap=0.0473867803 statg=0.26371468 peak=0.3653642 dE=2.45e-07 ledger=9.87e-07 pre=[0.3394238, 0.2318582, 0.0191103, 0.0549386] late=[0.2804272, 0.566291, 0.4140525, 0.0260608]
R=256 dx=0.2 dt=0.05 k=0.500000 b=1.000000 d=0 seed=0 lambda=-0.01298540562 gamma=0.113953524 fit=0.113953036 gap=0.0525347386 statg=0.24011247 peak=0.34866435 dE=2.54e-07 ledger=3.69e-07 pre=[0.3394202, 0.2319381, 0.0048088, 0.0549363] late=[0.3394177, 0.2319957, 0.0047744, 0.0549346]
R=128 dx=0.1 dt=0.025 k=0.500000 b=1.000000 d=0 seed=0 lambda=-0.01298576937 gamma=0.11395512 fit=0.11395476 gap=0.0474081667 statg=0.26353514 peak=0.36584737 dE=6.13e-08 ledger=2.45e-07 pre=[0.3398636, 0.2316844, 0.0190218, 0.0549003] late=[0.2807601, 0.5661097, 0.4137777, 0.0260614]
R=256 dx=0.1 dt=0.025 k=0.500000 b=1.000000 d=0 seed=0 lambda=-0.01298576937 gamma=0.11395512 fit=0.11395476 gap=0.0525564924 statg=0.2399372 peak=0.34913472 dE=6.34e-08 ledger=9.19e-08 pre=[0.33986, 0.2317644, 0.0047866, 0.054898] late=[0.3398574, 0.231822, 0.0047523, 0.0548964]
R=64 dx=0.2 dt=0.05 k=0.000000 b=1.000000 d=0 seed=0 lambda=0.002409552034 gamma=0 fit=0 gap=0 statg=0 peak=0.0001 dE=2.56e-13 ledger=2.2e-13 pre=None late=[5.47e-05, -5e-07, 0.0, 0.0]
R=64 dx=0.2 dt=0.05 k=0.200000 b=1.000000 d=0 seed=0 lambda=0.001158263175 gamma=0 fit=0 gap=0 statg=0.40300503 peak=0.0001 dE=1.14e-13 ledger=6.01e-12 pre=None late=[5.85e-05, 0.4030049, 0.0, 0.0]
R=64 dx=0.2 dt=0.05 k=0.500000 b=2.000000 d=0 seed=0 lambda=-0.01298531313 gamma=0.113953118 fit=0.113952236 gap=0.0164857519 statg=0.3514833 peak=0.26552734 dE=2.8e-07 ledger=8.82e-07 pre=None late=[0.2030851, 0.4665325, 0.2595702, 0.0133734]
R=64 dx=0.2 dt=0.05 k=0.500000 b=1.000000 d=4 seed=0 lambda=-0.01298531313 gamma=0.113953118 fit=0.113952631 gap=0.0346102946 statg=0.39368891 peak=0.3317227 dE=4.35e-07 ledger=1.51e-06 pre=None late=[0.2680482, 0.5479353, 0.3127947, 0.0262181]
R=64 dx=0.2 dt=0.05 k=0.700000 b=1.000000 d=0 seed=0 lambda=-0.04423694697 gamma=0.210325811 fit=0.210324545 gap=0.200309298 statg=0.2820892 peak=0.81500845 dE=2.89e-05 ledger=6.16e-05 pre=None late=[0.5497868, 0.3075146, 0.1793422, 0.1571018]
R=128 dx=0.2 dt=0.05 k=0.632475 b=1.693415 d=0 seed=1 lambda=-0.03168996837 gamma=0.178016764 fit=0.178015649 gap=0.067044608 statg=0.19482251 peak=0.40295983 dE=1.29e-06 ledger=4.2e-06 pre=[0.3472976, 0.1701438, 0.0102434, 0.0745384] late=[0.3165131, 0.4735317, 0.3431518, 0.0439296]
R=128 dx=0.2 dt=0.05 k=0.685480 b=1.059652 d=0 seed=2 lambda=-0.04137844728 gamma=0.20341693 fit=0.203415751 gap=0.184916168 statg=0.19100984 peak=0.60449423 dE=4.52e-06 ledger=1.4e-05 pre=[0.5257206, 0.1680965, 0.0086828, 0.2040097] late=[0.4852143, 0.4703912, 0.3359536, 0.1260149]
R=128 dx=0.2 dt=0.05 k=0.622630 b=1.922398 d=0 seed=3 lambda=-0.03002350802 gamma=0.173272929 fit=0.173271797 gap=0.0537565028 statg=0.19711013 peak=0.36554611 dE=9.64e-07 ledger=3.23e-06 pre=[0.3155515, 0.1720547, 0.0106077, 0.0598789] late=[0.2866076, 0.4764851, 0.3454467, 0.0349314]
~~~

## RESUME HERE — manager handoff

Audit the radial energy boundary term and discrete local flux, plus the distinction between local configuration proximity and full phase-space stability. Next: angular perturbation Hessian of the screened triplet+singlet, including the triplet tangent modes, before claiming robust 3D screening; do not repeat wall/coupling sweeps. If unstable, identify the physical angular mode and causal dynamics. No notification-worthy discovery. Scoped local numerical evidence, independent audit pending; physical identification OPEN.
