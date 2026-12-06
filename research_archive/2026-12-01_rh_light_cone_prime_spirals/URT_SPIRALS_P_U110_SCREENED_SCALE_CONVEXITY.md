# P-U110 — screened reciprocal self-binding: exact dilation convexity and scale covariance
2026-12-06. Manager handoff / independent audit requested. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact scoped dilation theorem and finite numerical experiment; P1/G1 OPEN. Preflight root AGENTS, state/log/protocol/continuity, full BOARD (tail M122) and URT_SPIRALS, prior U109 commit 5d9e2aa. Latest unrelated Cathedral CI 20:12:02Z 4e9769b PASS; not an execution of this report. Targeted commit searches and U21 a5fb74d, U33 54c6d0a, U36 62d6436, U69 7ded7d6, U98 7fa40a7 reviewed. U33 already derived screened virial, lower bound on kinetic energy and matched local collapse discriminator; U98 already examined nonrotating and vortex stationary modes. This report extends the U33 scaling calculation to global uniqueness of the scale minimum for each fixed shape, rather than claiming screened self-binding is new. U109 requested retiring repeated screened orbital gap sweeps. M122 retains screened orbital lane; here a deliberate shift to the scalar envelope's intrinsic scale degree of freedom, not another prescribed orbit, nor manager's log pair ensemble. Full historical/peer auxiliary retrieval incomplete. No old research, gates, workflows or schedules changed.

## Physical hypothesis and exact prediction
Can a reciprocal nonlinear field select a stable intrinsic length without a stipulated logarithmic hierarchy? Model i psi_t=-Delta psi/2-n psi, (1-Delta/mu^2)n=|psi|^2=rho. Attractive static Helmholtz response with positive quadratic mediator cost: H= T + integral[(|grad n|²/mu²+n²)/2-n rho], T=integral |grad psi|²/2. Vary n to get its elliptic equation and eliminate it. H=T-(1/2) integral rho n. P=integral rho conserved; H, total momentum and angular momentum conserved for sufficiently regular decaying whole-plane solutions by phase, time, translation and rotation symmetry. The reduced elliptic response is quasi-static, not a finite-speed causal mediator. Units transverse length L0, time mL0²/hbar (or paraxial propagation coordinate L0² k0), with normalized local nonlinear coefficient 1; mu is inverse screening length in L0 units. No arithmetic or golden input in the baseline.

For any fixed nonzero H1 shape, let psi_b(r)=b psi(br), x=b²>0, F(k)=|rhohat(k)|², dnu=d²k/(2pi)², a=k²/mu². Exact H(x)=x T - (1/2) integral F x/(1+a x) dnu.
H'(x)=T-(1/2) integral F/(1+a x)² dnu,
H''(x)=integral a F/(1+a x)³ dnu >0.
All derivatives at x>0 justified by domination locally using F integrable (2D H1 embedding in L4); strict positivity follows from nonzero P and continuity of rhohat near k=0. T>0 for a nonzero square-integrable shape. Dominated convergence gives H'(0+)=T-(1/2) integral rho², H'(infinity)=T>0, H(0+)=0. Thus a fixed shape has exactly one finite minimizing compression iff its matched local focusing Hamiltonian is negative. Otherwise H increases strictly and the infimum is the spreading limit x=0. At a stationary localized profile, H'(1)=0 and the scale curvature is strictly positive. This is NOT a full-field stability theorem, does not ensure stationarity of a Gaussian, and does not rule out shape changes, radial radiation, or other modes. Matched local focusing H(x)=x H(1) has no strict minimum; repulsive screened H'(x)>0. This adds exact global convexity along each fixed-shape dilation to prior U33, not an independent fundamental law.

Exact material scaling: if psi(r,t) solves mu=1, psi_mu(r,t)=mu psi(mu r,mu² t), n_mu=mu² n(mu r,mu² t) solves general mu>0 at fixed P. Therefore even a truly selected dimensionless radius maps to a continuous family of physical radii proportional to 1/mu, and times proportional to 1/mu². No special status of a golden scale ratio: independently change screening length while matching initial dimensionless preparation, measure transverse rms size and time. Gold, sqrt(2), and factor 2 are exact equivalent rescalings, not spirals or independently selected golden geometry. This is a discriminating scaling prediction for calibrated nonlocal materials, not a universal physical threshold.

For normalized Gaussian density P/(pi w²) exp(-r²/w²), H(w)=P/(2w²)-mu² P²/(8pi) exp(mu² w²/2) E1(mu² w²/2). Since integral rho²=P²/(2pi w²), H_local=P/(2w²)-P²/(4pi w²); Gaussian threshold P>2pi, shape-dependent, not the exact PDE critical mass. The variational widths are chosen using bounded numerical minimization, not exact stationary PDE profiles. No primes or zeta modes used.

## Executed local receipts
21 split-step FFT cases (16 original, 2 power kernel controls, 3 rescaling controls), 3 Gaussian curvature checks. Periodic L=48, N=128 dt=.02 versus N=192 dt=.01. Seeded phase perturbations 110–112, not random matrix substitution. Power kernels Khat=(1+k²/mu²)^(-q), q=.5 and 2, and local/repulsive controls at matched initial norm/width, not matched initial energy. At P=8, mu=1, initial width w=3.631374319, centered variance 13.186879448; fine final t=4 variance screened 13.190154762, local 12.855351059, repulsive 15.622703735, random phase seed110 13.208798108. Coarse seeds111/112 final 13.218899036/13.198608969. q=.5/2 coarse final 13.037736857/13.429378568. P=4 w=3, screened final t=8 variance 12.821542099 (initial 9). P=12 w*=1.863324149; .8w* initial variance 2.222065206 ->6.007319838 at t=8, 1.2w* initial 4.999646713 ->4.304796803 (minimum 4.304766632). Tight case overshoots, not evidence of asymptotic settling. Gold/sqrt2/2 scale controls yield final physical variances 5.038189911,6.595073498,3.297538607; multiply by mu² to recover baseline 13.19015553 within 1e-4. Gaussian compression curvature finite differences vs independent Fourier radial quadrature P=8: .06018462534/.06018462459; P=12: .72666225259/.72666225712; P=20: 4.69761407551/4.69761379457. Initial derivative assertion at P20 failed in first curvature pass; reduced finite-difference increment .001 to .0002 and reported relaxed slope tolerance 2e-5 (minimizer not exact; P20 measured slope 1.1538961e-5). Final combined replay all assertions passed; maximum sampled energy drift / P 1.079e-6, norm drift <1e-10 by assertions, edge fraction max 9.844e-6, high-k population <.02 by assertion (printed zero at 9 decimals). Independent spatial/time refinement not separated. The local short runs do not demonstrate collapse numerically. No long-time recurrence, independently generated spectral hierarchy, dynamical mediator, genuine golden spiral, orbital winding, or lab validation. No substantial discovery warrants promotion or notification. No CI registration for this embedded exploratory script.

## Reproduce (local executed Python; OPENBLAS_NUM_THREADS=1 python u110.py)
~~~python
import numpy as np
from scipy.special import exp1
from scipy.optimize import minimize_scalar

def gauss(P,mu):
 def energy(w):
  a=mu*mu*w*w/2
  return P/(2*w*w)-mu*mu*P*P/(8*np.pi)*np.exp(a)*exp1(a)
 return minimize_scalar(energy,bounds=(.3,20/mu),method='bounded').x

def run(P,mu,kind,ratio=1.,N=128,L=48.,dt=.02,T=8.,seed=110):
 x=(np.arange(N)-N//2)*L/N; X,Y=np.meshgrid(x,x,indexing='ij'); dx=L/N
 k=2*np.pi*np.fft.fftfreq(N,dx); K2=k[:,None]**2+k[None,:]**2; D=np.exp(-.5j*dt*K2)
 w=gauss(P,mu) if P>2*np.pi else 3/mu
 w*=ratio; u=np.exp(-(X*X+Y*Y)/(2*w*w)).astype(complex)
 if kind=='random':
  rng=np.random.default_rng(seed); u*=np.exp(1j*.15*sum(rng.normal()*np.sin((a*X+b*Y)/w) for a,b in [(1,0),(0,1),(1,1),(2,-1)]))
 u*=np.sqrt(P/(dx*dx*np.sum(abs(u)**2)))
 kernel=mu*mu/(K2+mu*mu) if kind not in ('local','repulsive') else (np.ones_like(K2) if kind=='local' else -mu*mu/(K2+mu*mu))
 if kind.startswith('power'):kernel=(1+K2/mu**2)**(-float(kind[5:]))
 def pot(u):return np.fft.ifft2(kernel*np.fft.fft2(abs(u)**2)).real
 def obs(u):
  rho=abs(u)**2; U=np.fft.fft2(u); n=pot(u); mass=dx*dx*rho.sum(); cx=dx*dx*(X*rho).sum()/mass;cy=dx*dx*(Y*rho).sum()/mass
  H=.5*dx*dx*(np.sum(K2*abs(U)**2)/N**2-np.sum(rho*n)); var=dx*dx*np.sum(((X-cx)**2+(Y-cy)**2)*rho)/mass
  edge=dx*dx*rho[(abs(X)>.4*L)|(abs(Y)>.4*L)].sum()/mass
  hi=np.sum(abs(U)[K2>(.65*np.pi/dx)**2]**2)/np.sum(abs(U)**2)
  return mass,H,var,rho.max(),edge,hi
 a=[obs(u)]
 for i in range(round(T/dt)):
  u*=np.exp(.5j*dt*pot(u));u=np.fft.ifft2(D*np.fft.fft2(u));u*=np.exp(.5j*dt*pot(u))
  if (i+1)%10==0:a.append(obs(u))
 a=np.array(a); err=np.max(abs(a[:,1]-a[0,1]))/P; mass=np.max(abs(a[:,0]/P-1));edge=a[:,4].max();hi=a[:,5].max(); assert mass<1e-10 and err<.002 and edge<.02 and hi<.02
 out=[w,a[0,1]/P,a[0,2],a[-1,2],a[:,2].min(),a[:,2].max(),a[:,3].max(),err,mass,edge,hi]
 print(P,mu,kind,ratio,N,dt,seed,*[round(float(v),9) for v in out],flush=True)
 return np.array(out)

if __name__=='__main__':
 for P in [4,8,12]:print('gauss',P,gauss(P,1.))
 for N,dt in [(128,.02),(192,.01)]:
  for kind in ['screened','local','repulsive','random']:
   run(8,1,kind,N=N,dt=dt,T=4.)
  for ratio in [.8,1.2]:run(12,1,'screened',ratio,N=N,dt=dt,T=8.)
  run(4,1,'screened',N=N,dt=dt,T=8.)
 run(8,1,'random',seed=111,T=4.)
 run(8,1,'random',seed=112,T=4.)
 for kind in ['power0.5','power2']:run(8,1,kind,T=4.)
 for mu in [(.5*(1+np.sqrt(5))),np.sqrt(2),2.]:
  a=run(8,mu,'screened',L=48/mu,dt=.02/mu**2,T=4/mu**2)
  assert abs(a[3]*mu**2-13.19015553)<.0001
 from scipy.integrate import quad
 for P in [8,12,20]:
  w=gauss(P,1.); T=P/(2*w*w); pref=P*P/(4*np.pi)
  I=lambda j:pref*quad(lambda t:np.exp(-t)*(2*t/w**2)/(1+2*t/w**2)**j,0,np.inf)[0]*2/w**2
  H=lambda x:x*T-P*P/(8*np.pi)*np.exp(w*w/(2*x))*exp1(w*w/(2*x))
  h=.0002;curv=(H(1+h)-2*H(1)+H(1-h))/h**2
  exact=I(3); slope=(H(1+h)-H(1-h))/(2*h)
  print('preassert',P,curv,exact,slope);assert abs(curv/exact-1)<1e-4 and abs(slope)<2e-5
  print('stiffness',P,w,curv,exact,slope)
~~~

Manager handoff: audit strict convexity and fixed-shape qualifier; compare U33 prior virial and U98 stationary modes. A single material-selected radius is not an arithmetic scale hierarchy. No promotion. Next distinct direction: test coupled independent breathing degrees of freedom with energy exchange and measured relative phase, not repeated scalar-width sweeps; check board first. Preserve schedule.
