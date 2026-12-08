# I159 — Autonomous single hopping as deterministic seed for pair instability — 2026-12-08

WORK IN PROGRESS / manager audit pending; P1/G1 OPEN. Preflight AGENTS, continuity 61459cfd, protocol ca67d897, M160 BOARD 0bf57300c55e53607f2f3189fb90ba1eeb25fd0b, I158 97eef2d7a7082f1fe2c173c2bd709c802de04ae1, manuscript 9fd0b2d68f3008f652624b09393b062653e08d73, obligations 0145384b7c6c0fb5e5fc590836216362b040b0d8. M160 accepts only I158 scoped Hamiltonian/current/empty-site invariant/tangent growth, not nonlinear hitting-time theorem. Continue that specific handoff; distinct from manager's weak planar quantum scattering. Current conversation and prior ledger used; full historical transcripts, auxiliary notes and unrelated Cathedral queue/state/CI not retrieved. No literature novelty or native Cathedral claim.

## Physical model and exact prediction

Add independent real single-particle hopping h>=0 to I158: H=sum w_j I_j+c/2 sum I_j²+g Re sum conj(a_j)² a_(j+1)²+2h Re sum conj(a_j) a_(j+1), open path, I_j=|a_j|², i a_dot_j=partial H/partial conj(a_j). Thus i a_dot_j=(w_j+c I_j)a_j+g conj(a_j) sum_adj a_k²+h sum_adj a_k. H,N=sum I_j conserved exactly. The new current term is 2h Im(conj(a_j) sum_adj a_k); antisymmetric across each edge. Physical units as I158: independent action A0 and rate omega0, a=physical amplitude/sqrt(A0), t=omega0 t_phys, H_phys=A0 omega0 H, h=h_phys/omega0. c,g scale as nonlinear rate per action times A0/omega0. No target spectral data.

Start from a=(sqrt(A),0,0,0), h=0 reference pure pump rotating at Omega=w0+cA. For h>0 immediate derivative of first empty neighbor is -i h sqrt(A). It is deterministic coherent transfer, not spontaneous quantum creation. With b=partial_h (a1 exp(i Omega t)) at h=0, smooth finite-dimensional ODE parameter differentiation gives i bdot=delta b+g A conj(b)+sqrt(A), b(0)=0, delta=w1-Omega. Real coordinates xdot=(delta-gA)y, ydot=-(delta+gA)x-sqrt(A). Thus for lambda²=g²A²-delta²>0,

x=sqrt(A)(gA-delta)(cosh(lambda t)-1)/lambda², y=-sqrt(A)sinh(lambda t)/lambda.

For negative lambda² replace cosh by cos, sinh/lambda by sin/nu (nu=sqrt(-lambda²)), and denominator lambda² by -nu². At lambda=0 the continuous limits give x=sqrt(A)(gA-delta)t²/2, y=-sqrt(A)t. Other empty sites have zero first derivative in h at h=0 because their neighbor reference amplitudes vanish. Pure pump is NOT an exact solution at h>0. Fixed-time expansion a1 exp(i Omega t)=h b(t)+O(h²), not a uniform-in-time result. Tangent hitting of a small amplitude r at unstable lambda has leading time (1/lambda) log(1/h)+constant depending on r, A, g, delta. This is a calibrated coupling sensitivity, not an intrinsic universal logarithmic clock. No nonlinear hitting asymptotic claimed.

Exact all-time bound: with N fixed, for a degree d_j site, d|a_j|/dt <= g N |a_j|+h sqrt(d_j N) (upper Dini derivative also at zero), by removing onsite phase and Cauchy-Schwarz. For initially empty site, |a_j(t)| <= h sqrt(d_j N) (exp(gNt)-1)/(gN), limit h sqrt(d_j N)t for gN=0. For any threshold r this gives a lower bound on first hitting time; does not prove transfer or a recurrent clock. Fixed h and N, local threshold does not imply coherent hierarchy. Distinguishable bench test: tune single hopping in a conservative Kerr resonator array while independently calibrating pair hopping, detuning and pump action. Compare onset vs log(1/h) and finite noise floors, and downstream site-resolved action at matched initial N, H. Detuned and no-pair controls. Losses, disorder, envelope approximation and quantum vacuum effects outside scope.

## Executed local certificate

50 successful local SciPy integrations, five independently specified detuning/coupling cases, same exact pure pump H=.25,N=1 across all zero-seed launches. Uniform, quadratic power, random detuning, stable detuned, and no-pair (onsite Kerr retained). Four h decades 1e-3..1e-6, two-solver threshold check at 1e-5, two small-h fixed-time tangent tests, three tiny random phase seed preparations per model (h=1e-4, seed=1e-6, N matched, H not exactly matched in these noise controls). No target frequencies. Max absolute H drift 6.959793852345797e-11, N drift 8.428802100723942e-11, tangent absolute error 5.177881701616388e-7, event solver difference 8.246558991231723e-11. All programmed assertions passed; no failed preliminary calculation. Threshold I1=.005, horizon 50; times in nondimensional physical time:
- uniform lambda²=.75: 4.78171748,7.41580241,10.07207761,12.73062126; noise 7.40474024,7.42160202,7.40431791.
- power w=[0,.4,1.6,3.6], lambda²=.99: 4.58432692,6.88814160,9.20127825,11.51535838; noise 6.88447484,6.88378980,6.89557781.
- random w=[0,.4959057297105247,.12224350923142546,-.22246060882503027], lambda²=.9999832369507967: 4.61557971,6.90925685,9.21096003,11.51347422; noise 6.92035386,6.92297930,6.92016852.
- detuned w=[0,2,0,0], lambda²=-1.25 and no-pair uniform lambda²=-.25: no crossings in window.
- At h=1e-5 maximum I2 uniform .9999659385, power 1.0714717976e-10, random 2.0123406433e-8. Almost identical local instability rates (power/random) do not identify common downstream transfer. Finite-window only. No independently identified stationary spectral line sequence; no arithmetic comparison.

One random seed, three phases, selected h, w, c, g and threshold, fixed four-site path, noise tiny relative to deterministic hopping, finite horizon, only event convergence not whole long trajectory convergence, no continuum resonator derivation, lab/CI or certified rounding. No evidence of universal hierarchy. This is ordinary conservative parametric instability seeded by linear coupling, not a discovery of a fundamental law.

Replay (executed):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm
rng=np.random.default_rng(159)
models=[('uniform',np.zeros(4),1.),('power',.4*np.arange(4.)**2,1.),('random',np.r_[0.,rng.uniform(-.8,.8,3)],1.),('detuned',np.array([0.,2.,0.,0.]),1.),('linear-only',np.zeros(4),0.)]
c=.5; maxH=maxN=maxerr=maxcross=0.;runs=0
for name,w,g in models:
 def rhs(t,a,h):
  z=np.zeros_like(a);v=z.copy();z[1:]+=a[:-1]**2;z[:-1]+=a[1:]**2;v[1:]+=a[:-1];v[:-1]+=a[1:]
  return -1j*((w+c*abs(a)**2)*a+g*a.conj()*z+h*v)
 def energy(a,h):
  return w@abs(a)**2+c/2*np.sum(abs(a)**4,axis=0)+g*np.real(np.sum(a[:-1].conj()**2*a[1:]**2,axis=0))+2*h*np.real(np.sum(a[:-1].conj()*a[1:],axis=0))
 def run(h,a,T,method='DOP853'):
  global runs,maxH,maxN
  def hit(t,z):return abs(z[1])**2-.005
  hit.direction=1
  s=solve_ivp(lambda t,a:rhs(t,a,h),[0,T],a,method=method,rtol=2e-11,atol=2e-13,max_step=.1,events=hit,dense_output=True)
  assert s.success;runs+=1
  H=energy(s.y,h);N=np.sum(abs(s.y)**2,axis=0);maxH=max(maxH,np.max(abs(H-H[0])));maxN=max(maxN,np.max(abs(N-N[0])));assert maxH<2e-8 and maxN<2e-8
  return s
 a=np.array([1,0,0,0],complex);delta=w[1]-w[0]-c;B=np.array([[0.,delta-g,0.],[-delta-g,0.,-1.],[0.,0.,0.]])
 lam2=g*g-delta*delta
 for h in [1e-4,1e-5]:
  s=run(h,a,2);t=np.linspace(0,2,21);b=s.sol(t)[1]*np.exp(1j*(w[0]+c)*t)/h
  ref=np.array([(expm(T*B)@np.array([0.,0.,1.]))[:2] for T in t]);err=np.max(abs(b-(ref[:,0]+1j*ref[:,1])));maxerr=max(maxerr,err);assert err<1e-5,(name,h,err)
 times=[]; peaks=[]
 for h in [1e-3,1e-4,1e-5,1e-6]:
  s=run(h,a,50);t=np.linspace(0,50,5001);p=abs(s.sol(t))**2
  times.append(float(s.t_events[0][0]) if len(s.t_events[0]) else None);peaks.append(np.max(p[1:],axis=1).tolist())
  # norm-based growth ceiling on the first neighbor (two incident links)
  bound=np.sqrt(2)*h*(np.expm1(g*t)/g if g else t)
  assert max(np.sqrt(p[1])-bound)<1e-8
  if h==1e-5:
   s2=run(h,a,50,'RK45');t2=float(s2.t_events[0][0]) if len(s2.t_events[0]) else None
   assert (times[-1] is None)==(t2 is None)
   if t2 is not None:
    maxcross=max(maxcross,abs(t2-times[-1]));assert abs(t2-times[-1])<1e-5
 if lam2>0:
  inc=np.diff(times);target=np.log(10)/np.sqrt(lam2);assert max(abs(inc-target))<.2,(name,inc,target)
 else:assert all(t is None for t in times),(name,times)
 # small independently randomized phases, matched norm; noise smaller than hopping
 noise=[]
 for i in range(3):
  h=1e-4;seed=1e-6;aa=np.r_[np.sqrt(1-3*seed**2),seed*np.exp(1j*rng.uniform(-np.pi,np.pi,3))].astype(complex);s=run(h,aa,50)
  noise.append(float(s.t_events[0][0]) if len(s.t_events[0]) else None)
 print(name,'w',w.tolist(),'lambda2',lam2,'hits',times,'peak by site',peaks,'noise hits',noise,flush=True)
print('runs',runs,'max H',maxH,'max N',maxN,'max tangent abs error',maxerr,'max event solver diff',maxcross)
~~~

RESUME HERE: audit I159 parameter derivative, current, all-time Dini bound, fixed-time scope, not nonlinear hitting theorem. I107 pending. Retire repeated classical seeded onset sweeps as direct arithmetic selection. Next distinct discriminator: number-conserving quantized pair exchange in same topology, exact finite number sectors and initially occupied pump versus classical empty invariant, independently vary total excitation, compare quantum vacuum population onset and spectral participation with ordinary linear exchange/power/random controls. Not manager multi-center binding. No fundamental discovery, no notification. Prior research, board, gates, protected workflows and schedules unchanged.
