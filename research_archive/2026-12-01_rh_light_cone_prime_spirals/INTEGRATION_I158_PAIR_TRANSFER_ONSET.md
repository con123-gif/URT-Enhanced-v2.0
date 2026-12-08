# I158 — Autonomous intensity-assisted pair transfer and seed-dependent logarithmic onset — 2026-12-08

WORK IN PROGRESS / manager audit pending; P1/G1 OPEN. Preflight AGENTS a45bff80, continuity 61459cfd, protocol ca67d897, BOARD M159 540f00d5a92bdc23b5b7cf36534560470833cac8, I157 358276d266c2636486512196b4305755313ce6b2, manuscript e54c1525 and obligations 0071748d inspected. M159 accepts only I157 quadratic source, full phase component and discrete budget, not continuum radiation. Prior C46 DNLS trapping, I122/I123 dimer pulses, I145 local cubic triad and I157 harmonic response checked via manuscript. Distinct model: quartic pair hopping between four localized complex envelopes, no linear hopping or external pump. This is an independently specified effective Hamiltonian model, not derived from I157 continuum, and no literature novelty or native Cathedral claim. Current directives and preceding reports used; full historical transcripts, auxiliary specialist notes, unrelated Cathedral queue/state/CI not retrieved.

## Physical prediction

For dimensionless canonical complex amplitudes a_j on an open path, H=sum w_j |a_j|² + c/2 sum |a_j|⁴ + g Re sum conj(a_j)² a_(j+1)². Dynamics i a_dot_j=(w_j+c |a_j|²)a_j+g conj(a_j) sum_(k adjacent j) a_k². H and N=sum |a_j|² conserved by Hamiltonian and global phase symmetry; g>=0, c real. Effective physical unit: choose independent action A0 and rate omega0, a=physical amplitude/sqrt(A0), t=omega0 t_phys, w=bare angular frequency/omega0, c,g=physical nonlinear angular frequency per action times A0/omega0, H_phys=A0 omega0 H. A common frequency shift is a rotating-frame convention, not a fitted spectral normalization. Coefficients selected independently, not calibrated to primes/zeros.

Exact site-current law d I_j/dt=2g Im[conj(a_j)² sum a_k²], I_j=|a_j|²; opposite edge currents cancel. Thus |dI_j/dt|<=2g I_j sum_adj I_k. An empty site stays empty exactly by uniqueness. If initially nonzero, integrating the differential inequality yields |a_j(t)|<=|a_j(0)| exp(g int_0^t sum_adj I_k ds). Positivity at finite t follows from lower Gronwall too. A localized initial pump cannot autonomously create any formerly empty site in this classical pair-only model. Finite seeds, noise or a different term are necessary.

For pure pump a_0=sqrt(A) exp(-i Omega t), Omega=w_0+c A, all others zero, tangent perturbation in neighbor j in pump frame b satisfies i b_dot=delta_j b+g A conj(b), delta_j=w_j-Omega; other initially empty nonadjacent sites have free phase only at first order. Writing b=x+iy gives xdot=(delta_j-g A)y, ydot=-(delta_j+g A)x. Real growth exponent lambda=sqrt(g² A²-delta_j²) iff |delta_j|<g A. Equality gives nilpotent or zero block, not exponential. For exactly growing eigenvector and infinitesimal seed epsilon, tangent amplitude grows epsilon exp(lambda t), crossing a fixed tangent threshold r at log(r/epsilon)/lambda. This is a logarithmic seed-sensitivity clock in ordinary physical time, not logarithmic arithmetic spectrum; its scale depends on independent detuning and pump action. Nonlinear finite-threshold time increments below are measured, not a proved asymptotic hitting-time theorem. Nonadjacent sites must be seeded and have no exponential growth in the linearization at the pure pump. At g=0 no transfer. Bench test: four coupled Kerr resonators engineered to suppress single-particle hopping but permit reciprocal four-wave pair exchange; independently calibrate detuning, nonlinear coupling and pump action, prepare equal seed amplitudes with growing quadrature or independently randomized phase; measure site-resolved action and complex phase, energy and action ledger, onset shift per seed decade, include detuned and uncoupled controls. Classical zero cannot be equated with quantum vacuum; losses, noise, unwanted single hopping and breakdown of envelope approximation matter.

## Local executed certificate

30 trajectories in local container NumPy/SciPy, OPENBLAS_NUM_THREADS=1. Five choices of w (uniform, quadratic power detuning, seeded random detuning, deliberately stable detuning, uncoupled), c=.5, g=1 except uncoupled. Two solvers on local tangent checks, three seed levels on fully seeded 100-time nonlinear trajectories per model, exact empty controls. Same initial N=1, not matched H across seed or material controls. At seed 1e-6, two-solver finite tangent agreement with matrix exponential, maximum relative error 1.0696744784401212e-9; exact downstream zeros. Max absolute H drift 2.5219271115872743e-12, N drift 5.043854223174549e-12. All assertions passed including integrated downstream growth ceiling to sampled trapezoid tolerance 2e-4 and onset increments within .15 of log(10)/lambda for unstable models. Uniform lambda=.8660254038, p1=.05 onset times 3.62,6.28,8.94; power w=(0,.4,1.6,3.6), lambda=.9949874371, times 3.15,5.465,7.78; random w=(0,1.4073944,.83645315,.28508684), lambda=.4202801427, times 8.21,13.675,19.15. Stable detuned w=(0,2,0,0) and uncoupled never reached .05 in window. At seed 1e-4 maximum downstream p2 uniform .99983476, power 1.0028136e-7, random 1.2826703e-8. These are finite-window differences, not all-time exclusion. Uniform dominant non-DC FFT bins for p1 at seeds 1e-2,1e-3,1e-4 are .188486,.188486,.251315; power .628287,.376972,.314144; random .251315,.188486,.125657. Bins are diagnostics of nonstationary trace, not discrete mode estimates; uncoupled fluctuations are roundoff and meaningless as FFT peaks. No arithmetic comparison since no independently generated arithmetic frequency sequence.

Selected growing quadrature (not spontaneous selection), fixed downstream phases, one random detuning seed; no phase-randomized ensemble yet, no long-time nonlinear solver refinement, finite four-site path, no lab/CI, no microscopic material derivation. No failed numerical assertions in this executed script. A direct logarithmic onset is conditional on seed and detuning, not a universal clock.

Replay (executed):
~~~python
import numpy as np
from scipy.integrate import solve_ivp, cumulative_trapezoid
from scipy.linalg import expm
rng=np.random.default_rng(158)
models=[('uniform',np.array([0.,0.,0.,0.]),.5,1.),('power',.4*np.arange(4.)**2,.5,1.),('random',np.r_[0.,rng.uniform(-1.5,1.5,3)],.5,1.),('detuned',np.array([0.,2.,0.,0.]),.5,1.),('uncoupled',np.zeros(4),.5,0.)]
maxH=0.;maxN=0.;maxerr=0.;runs=0
for name,w,c,g in models:
 def rhs(t,a):
  z=np.zeros_like(a);z[1:]+=a[:-1]**2;z[:-1]+=a[1:]**2
  return -1j*((w+c*abs(a)**2)*a+g*a.conj()*z)
 def en(a):
  return w@abs(a)**2+c/2*np.sum(abs(a)**4,axis=0)+g*np.real(np.sum(a[:-1].conj()**2*a[1:]**2,axis=0))
 def run(a,t,method='DOP853',step=.1):
  global maxH,maxN,runs
  s=solve_ivp(rhs,[0,t],a,method=method,rtol=2e-11,atol=2e-13,max_step=step,dense_output=True);assert s.success
  H=en(s.y);N=np.sum(abs(s.y)**2,axis=0);maxH=max(maxH,np.max(abs(H-H[0])));maxN=max(maxN,np.max(abs(N-N[0])));runs+=1
  assert maxH<2e-8 and maxN<2e-8
  return s
 delta=w[1]-w[0]-c;B=np.array([[0,delta-g],[-delta-g,0.]])
 lam=np.sqrt(max(0,g*g-delta*delta))
 if lam>0: v=np.array([delta-g,lam]);v/=np.linalg.norm(v)
 else: v=np.array([.6,.8])
 seed=1e-6;a=np.array([np.sqrt(1-seed**2),seed*complex(*v),0,0],complex)
 for method in ['DOP853','RK45']:
  s=run(a,3,method,.05);b=s.y[1,-1]*np.exp(1j*(w[0]+c)*3)/seed;ref=expm(3*B)@v;err=np.linalg.norm(np.array([b.real,b.imag])-ref)/max(1,np.linalg.norm(ref));maxerr=max(maxerr,err);assert err<2e-6 and np.max(abs(s.y[2:]))==0
 times=[];spec=[]
 for seed in [1e-2,1e-3,1e-4]:
  a=np.r_[np.sqrt(1-3*seed**2),seed*complex(*v),seed*np.exp(.7j),seed*np.exp(-.9j)].astype(complex)
  s=run(a,100);t=np.linspace(0,100,20001);p=abs(s.sol(t))**2
  neigh=np.zeros_like(p);neigh[1:]+=p[:-1];neigh[:-1]+=p[1:];bound=g*cumulative_trapezoid(neigh,t,axis=1,initial=0)
  assert np.max(np.log(np.maximum(np.sqrt(p[1:]),1e-300)/seed)-bound[1:])<2e-4
  hits=np.flatnonzero(p[1]>=.05);times.append(t[hits[0]] if len(hits) else None)
  x=p[1]-p[1].mean();f=np.abs(np.fft.rfft(x));idx=np.argmax(f[1:])+1;spec.append((idx*2*np.pi/(len(t)*(t[1]-t[0])),float(np.max(p[1])),float(np.max(p[2]))))
 s=run(np.array([1,0,0,0],complex),20);assert np.max(abs(s.y[1:]))==0
 if lam>0 and all(t is not None for t in times):
  inc=np.diff(times);assert max(abs(inc-np.log(10)/lam))<.15,(name,inc,lam)
 print(name,'w',w,'lambda',lam,'times',times,'FFT, max p1,p2',spec,flush=True)
print('runs',runs,'max H',maxH,'max norm',maxN,'tangent relative error',maxerr)
~~~

RESUME HERE: manager audit I158 Hamiltonian derivative, current, empty-site invariance and pure-pump instability; numerical nonlinear onset not a theorem. I107 pending. Next physical discriminator: restore weak independently specified single-particle hopping, which removes the invariant empty-site obstruction, and test whether seed-independent logarithmic onset or transport hierarchy appears, with controlled hopping/noise comparisons and reciprocal energy accounting. Coordinate with other lanes; do not infer prime spectrum. No old research, protected workflows, gates, board or schedules changed. No substantial fundamental discovery or decisive broad falsification, no notification.
