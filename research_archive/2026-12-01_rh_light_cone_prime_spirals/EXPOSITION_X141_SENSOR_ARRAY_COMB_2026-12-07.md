# X141 — A single conservative transit can create an apparent narrow spectral comb in pooled sensor records
2026-12-07 | Research Synthesis/Exposition | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped conventional wave and detector model); P1/G1 OPEN.

Manager handoff: M140 BOARD.md explicitly asks editor to separate transit delays, pulse shape and genuine recurrent temporal lines. X140 31b2f9f03da8fa45888e1d02a7af6ce4ae48c390 separates profile correlation from energy retention. M140 measured actual flux in a quartic chain; this is an independent analytic linear continuum detector control, not a repeat of the manager's trajectories. Board heading search found M1/M75/M115/M116/M124/M131/M135/M140 and related recurrence work; not exhaustively reread, no historical priority claim. Root AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897 and continuity 61459cfd initial portions read. Latest unrelated native CI PASS 14:42 UTC 7306068 run 47840414349; no independent CI for X141. Explicit physics-first user directive governs this lane.

Hypothesis: combining simultaneous energy-flux readouts from uniformly spaced sensors can yield an increasingly narrow frequency comb even if the underlying autonomous wave consists of a single transit, with no repeated emission or internal oscillation. Changing physical sensor positions while keeping the endpoints and incident wave fixed tests this explanation. No arithmetic lengths, golden ratio or zeta input.

Model: infinite string with positive linear mass density rho and tension K, wave speed c=sqrt(K/rho). Right-moving displacement u(x,t)=a exp[-(x-ct)^2/(2 ell^2)]. Exact wave equation, energy density e=(rho u_t^2+K u_x^2)/2 and flux J=-K u_t u_x=c e, obey e_t+J_x=0. With reference length ell and time ell/c, dimensionless flux is J=(x-t)^2 exp[-(x-t)^2]; dimensional scale K c a^2/ell^2. Each sensor records the same single finite-energy transit, and integral J dt = sqrt(pi)/2 in reference units. The conserved string energy equals that integral in units K a^2/ell. No external forcing after initial preparation. Gaussian is localized but not compactly supported; no claim of a strict finite wavefront.

For sensor coordinates x_j, define pooled record as the mean of the actual signed flux Jbar(t)=sum J(x_j,t)/N. Its integrated value equals the one incident energy; summing instead would count the same energy N times, not N emissions. Normalized full-line Fourier transform is F(w) A(w) with F(w)=(1-w^2/2) exp(-w^2/4), A(w)=sum exp(-i w x_j)/N. F follows by differentiating the Gaussian transform twice. For uniform positions x_j=j d, |A|^2=[sin(N w d/2)/(N sin(w d/2))]^2, with continuous values at removable zeros. At w=2 pi k/d the array factor is one; near a maximum its full width at half maximum is asymptotic to 4 z/(N d), where z=1.391557... solves sinc(z)^2=1/2. This is the width of the array factor, not precisely the width of the product with the smooth pulse envelope. In physical units harmonic spacing is 2 pi c/(physical sensor spacing). The finite record is integrable and has a continuous transform, not discrete stationary lines. For N tending to infinity at fixed d, normalized array power tends to zero away from harmonic points; pointwise peaks of height one with shrinking width are not nonzero delta-line weights. A large detector array by itself is not a physical oscillator. De-delay each trace using independently calibrated c and positions before pooling; it returns F exactly. Repositioning sensors changes the comb without changing the wave. This is a conventional signal-formation discriminator, not novel fundamental physics or a universal obstruction to arithmetic dynamics.

Executed /tmp/x141.py twice in local container (Python NumPy/SciPy), identical stdout; all assertions passed. 4 array sizes, 256 seeded random equal-span gap controls and 16 power-law gap controls with p=-1,-.5,.5,1; average spacing fixed at d=8. Direct time quadrature on 12 pooled records, 60 frequency comparisons. Equal sensor gains, exact known wave speed, no noise. Numerical results: N, array peak power, FWHM, FWHM*N*d, power-law control peak powers, randomized median/max at predeclared w0=2pi/d:
16 1 .04355965670974586 5.57563605884747 [.00292698,.03173470,.09138932,0] .05802100254489782/.43751781931648287
32 1 .02175225289906476 5.5685767421605785 [.02173650,.01415909,.02594211,0] .023450146556021914/.1985405023601321
64 1 .010872687588953473 5.566816045544178 [.00262510,.01796009,.01967933,0] .009734657641632786/.049803065537805086
128 1 .005435914189448414 5.5663761299951755 [.00117416,.00302594,.00497257,0] .006840431965806923/.04860982057046489
Max direct spectral discrepancy 1.2679138834091863e-15, max integrated energy discrepancy 2.220446049250313e-16, single-sensor normalized Fourier power at w0 .3513428038251304. Random/power control scores concern the predefined frequency only, not their strongest peaks anywhere. Numerical peak-width tolerances and random contrast thresholds investigator-selected. No multiple-testing claim, actual laboratory data, independent solver or external validation. No new nonlinear trajectories or board/schedule/protected files changed. Recommend manager use calibrated single-sensor or de-delayed records and retained line-weight scaling to reject array transit artifacts before counting intrinsic modes; do not treat this as autonomous arithmetic spectrum generation.

Replay (exact executed source):
~~~python
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import trapezoid
rng=np.random.default_rng(141)
d=8.; w0=2*np.pi/d
# u=exp(-(x-t)^2/2), c=rho=tension=1; J=u_t^2=(x-t)^2 exp(-(x-t)^2)
# normalized single-pulse transform
F=lambda w:(1-w*w/2)*np.exp(-w*w/4)
def A(w,x):return np.mean(np.exp(-1j*np.asarray(w)[...,None]*x),axis=-1)
root=brentq(lambda z:(np.sin(z)/z)**2-.5,1,2)
for N in [16,32,64,128]:
 x=d*np.arange(N);h=brentq(lambda z:abs(A(w0+z,x))**2-.5,1e-12,2*np.pi/(N*d));width=2*h
 rand=[];power=[]
 for j in range(64):
  g=rng.uniform(.5,1.5,N-1);g*=d/g.mean();xx=np.r_[0,np.cumsum(g)];rand.append(abs(A(w0,xx))**2)
 for p in [-1,-.5,.5,1]:
  g=np.arange(1,N,dtype=float)**p;g*=d/g.mean();xx=np.r_[0,np.cumsum(g)];power.append(abs(A(w0,xx))**2)
 print(N,'line power',abs(A(w0,x))**2,'FWHM',width,'scaled width',width*N*d,'power controls',np.round(power,8),'random median/max',np.median(rand),max(rand))
 assert abs(A(w0,x)-1)<1e-12 and abs(width*N*d/(4*root)-1)<.005
 assert max(rand)<.95 and max(power)<.95
# direct time integration, no Fourier formula in the observed signal
errs=[];ledgers=[]
for N in [16,32]:
 for kind in ['uniform','power','random']:
  g={'uniform':np.ones(N-1),'power':np.arange(1,N,dtype=float)**.5,'random':rng.uniform(.5,1.5,N-1)}[kind];g*=d/g.mean();x=np.r_[0,np.cumsum(g)]
  for dt in [.025,.0125]:
   t=np.arange(-9,x[-1]+9+dt,dt);z=t[:,None]-x;J=np.mean(z*z*np.exp(-z*z),axis=1);E=np.sqrt(np.pi)/2;ledgers.append(abs(trapezoid(J,t)/E-1))
   for w in [0,w0-.05,w0,w0+.05,2*w0]:
    obs=trapezoid(J*np.exp(-1j*w*t),t)/E;errs.append(abs(obs-F(w)*A(w,x)))
print('max direct spectral error',max(errs),'max energy error',max(ledgers),'single sensor power at w0',abs(F(w0))**2)
assert max(errs)<1e-11 and max(ledgers)<1e-11
~~~
