# I145 — autonomous local recoil: resonant transfer and material detuning (2026-12-07)

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped finite-model averaging result and local numerical certificate; manager audit pending. P1/G1 OPEN. Preflight AGENTS a45bff80, continuity 61459cfd, BOARD 7eb93135e11741667df4c5a6aefc5c388e7019e0 M146, I144 d5a1220c240c0a7756089824dcfa1c619f60133f, manuscript and obligations at parent fb9986af77b1bf971f981002d4c467da1501092e, current conversation. Old Cathedral state/log/CI, full historical and auxiliary records not exhaustively retrieved; no literature novelty claim. Distinct from manager global breathing: distributed local recoil, traveling wave/phonon triads. No primes or zeta inputs, no fitted constants. Resonance deliberately calibrated, not autonomously selected.

## Governing model and discriminating prediction

Use I144 Hamiltonian with uniform g, positive M,w,J and C>=0, periodic N sites. Unitary FFT, bare wave eps_k=-2J cos(2pi k/N), phonon om_q=sqrt(w²+4C sin²(pi q/N)/M). In scaled units time 1/J_ref, energy J_ref times action unit; x measured in selected length. Define canonical phonon B_q=sqrt(M om_q/2) X_q+i P_q/sqrt(2M om_q). Then X_q=(B_q+conj(B_-q))/sqrt(2M om_q), free mechanical energy=sum om_q |B_q|². H_int=g/sqrt(N) sum_{k,l} conj(A_k) A_l X_(k-l). Wave U(1) action and full energy conserved; fixed initial action bounds mechanical coordinates uniformly for bounded g by completing square. No independent energy reservoir or prescribed drive.

Interaction-picture wave a_k=A_k exp(i eps_k t), b_q=B_q exp(i om_q t). Rotating terms proportional to g/sqrt(2MN om_q) with phases eps_k-eps_l-om_q, q=k-l (mod N), plus their conjugates. For a resonant pair eps_k-eps_l=om_q>0, put v=g/sqrt(2MN om_q), tau=v t. If the resonant vector field is tangent to the three-mode subspace with only a_k=u,a_l=z,b_q=b nonzero, the limiting system at fixed compact tau is
i u'=b z, i z'=conj(b) u, i b'=u conj(z).
Exact limiting invariants |u|²+|z|², |u|²+|b|² and 2 Re(conj(u)b z). This is wave-to-phonon action transfer, NOT an extra conserved phonon action in the full model. For initial b=0 and equal real wave seeds, b=-iy, u,z real, y'=uz, u'=-yz,z'=yu, y²+u²=1/2,z²-y²=1/2. First complete upper-mode depletion occurs at finite tau integral from 0 to sqrt(1/2) of dy/sqrt((1/2-y²)(1/2+y²)); this is recurrent exchange, not irreversible damping. For unequal nonzero seeds replace 1/2 by respective squared amplitudes; max |b|² equals initial upper action. Phases removable in limiting triad.

Proof of compact-slow-time averaging: in interaction picture dZ/dtau is a finite sum of polynomial vector fields times exp(i delta tau/v). Uniform full-solution boundedness on fixed-action energy shells follows from positive phonon quadratic form and bounded interaction linear in phonon norm. On a compact slow-time interval the derivatives of Z are uniformly bounded. For each nonzero fixed detuning, integration by parts bounds the integral of its oscillating term by O(v/|delta|), because polynomial and its derivative are bounded there. Gronwall against the locally Lipschitz resonant vector field gives O(v) uniform amplitude convergence on any fixed compact slow-time interval, with material parameters held fixed. No infinite-time assertion or uniform small-detuning estimate.

For N=16,J=M=1,C=.2,k=3,l=1,q=2, D=eps_3-eps_1=1.0823922002923938. Set w=sqrt(D²-4C sin²(pi q/N)/M)=1.0268474023575405 (positive). Escape terms in averaged equation from this subspace would require production of b_0 or b_-2 by seed density (zero or negative energy gap cannot equal positive om), or wave modes k+q=5,l-q=15 from b_q and seeds. Their gaps eps_5-eps_3=4 cos(3pi/8)=1.5307... and eps_1-eps_15=0 differ from D; thus exact tangency. Other resonant triads can exist but do not create an escape term. With w replaced by 1.15w, only two wave seeds and zero phonons is invariant in averaged system, since positive-gap seed difference no longer equals om_q. Thus at compact slow time the detuned phonon amplitude is O(g), action O(g²); resonant action is order one, independently of small g. This is conventional material-dependent resonance; no logarithmic or prime frequencies. The numerical enumeration of all 256 ordered pairs found four near-zero detunings and minimum nonzero absolute detuning .09386926, but exact tangency argument does not rely on float classification.

## Executed experiment

Local container Python NumPy/SciPy DOP853, 18 full nonlinear trajectories plus 21 repeated reduced-triad references (3 initial profile references and one per full trajectory), 251 samples tau=0..5, g=.08,.04,.02, physical max step .8, full rtol 1e-10 atol 1e-12, reduced rtol 2e-12 atol 2e-14. Profiles equal unit wave action, inverse-square amplitudes on k=3,1, and seed-145 random relative phases with equal magnitudes. Same initial H and action within each on/off and coupling comparison; power profile H differs from equal because energy populations differ. For each full run output peak canonical phonon q action, maximum sum squared other amplitudes (mixed canonical wave/phonon diagnostic, not energy fraction), maximum absolute three-mode population error vs on-resonance reference, maximum sampled absolute H error and wave action error.

Equal profile on resonance peak .5000612616/.5000019173/.4999873231 at g=.08/.04/.02; reference .4999824456 (sampled). Other-mode diagnostic .0008539814/.0002126464/.0000537310, three-mode population errors .0002485617/.0000582666/.0000160882. Detuned peak .00754402185/.00188123316/.00047002917, approximately factor four reduction per halving g. Power on peak .0121971283/.0121954466/.0121950275 vs reference .0121948878; detuned .00035242465/.000089930095/.000022603732. Random phase peaks agree with equal within roundoff, consistent with limiting phase invariance; exact full-system phase invariance is not established. Maximum sampled absolute H error 1.060375e-11, wave action 1.993e-13. Solver success, triad upper-action invariant and full energy/action assertions passed. Other comparison ratios read from outputs, not programmed assertions. No direct work quadrature this run, no independent solver, no lab or CI, single size, one random seed, fixed max timestep, selected resonant materials and prepared seeds. Full and reduced simulations finite slow time, not evidence for asymptotic rates in physical time. No temporal frequency spectrum measured.

Physical prediction: calibrate dispersion in identical reciprocal resonator ring and phonon array independently; inject equal traveling-wave action at 1,3 with mechanics at rest. Scan bare mechanical stiffness through independently measured wave difference frequency while reducing optomechanical g at fixed slow time (duration proportional to 1/g). On shell expect order-one cyclic transfer to phonon 2; fixed-detuned peak scales quadratically in g. Monitor absolute energy and wave action, mechanical canonical action from calibrated displacement/momentum; inverse-square and phase controls distinguish population dependence from phase. Not fundamental arithmetic.

Executed replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
N=16; M=1.; J=1.; C=.2; k=3;l=1;q=(k-l)%N
j=np.arange(N); eps=-2*J*np.cos(2*np.pi*j/N); D=eps[k]-eps[l]; w0=np.sqrt(D**2-4*C*np.sin(np.pi*q/N)**2/M)
print('D,w0',D,w0)
rng=np.random.default_rng(145); phase=rng.uniform(0,2*np.pi,2)
profiles={'equal':np.array([1,1],complex)/np.sqrt(2),'power':np.array([k**-2,l**-2],complex)/np.linalg.norm([k**-2,l**-2]),'randomphase':np.exp(1j*phase)/np.sqrt(2)}
neg=(-j)%N; ts=np.linspace(0,5,251)
def triad(initial):
 def rhs(t,z):
  u,v,b=z;return -1j*np.array([b*v,b.conjugate()*u,u*v.conjugate()])
 s=solve_ivp(rhs,[0,ts[-1]],np.r_[initial,0j],t_eval=ts,rtol=2e-12,atol=2e-14,method='DOP853');assert s.success
 assert np.max(abs(abs(s.y[0])**2+abs(s.y[2])**2-abs(initial[0])**2))<1e-10
 return s.y
def full(g,w,initial):
 om=np.sqrt(w*w+4*C*np.sin(np.pi*j/N)**2/M); v=g/np.sqrt(2*M*N*om[q]); T=ts/v
 z0=np.zeros(2*N,complex);z0[[k,l]]=initial
 def phys(t,z):
  a=z[:N]*np.exp(-1j*eps*t);b=z[N:]*np.exp(-1j*om*t)
  X=(b+b[neg].conjugate())/np.sqrt(2*M*om);x=np.fft.ifft(X,norm='ortho').real; ar=np.fft.ifft(a,norm='ortho')
  return a,b,x,ar
 def rhs(t,z):
  a,b,x,ar=phys(t,z)
  da=-1j*g*np.fft.fft(x*ar,norm='ortho')*np.exp(1j*eps*t)
  db=-1j*g*np.fft.fft(abs(ar)**2,norm='ortho')/np.sqrt(2*M*om)*np.exp(1j*om*t)
  return np.r_[da,db]
 s=solve_ivp(rhs,[0,T[-1]],z0,t_eval=T,method='DOP853',rtol=1e-10,atol=1e-12,max_step=.8);assert s.success
 H=[]; action=[]
 for t,z in zip(T,s.y.T):
  a,b,x,ar=phys(t,z);H.append(eps@abs(a)**2+om@abs(b)**2+g*np.dot(x,abs(ar)**2));action.append(np.sum(abs(a)**2))
 err=max(abs(np.array(H)-H[0]));ac=max(abs(np.array(action)-1));assert max(err,ac)<1e-7
 obs=s.y[[k,l,N+q]];other=np.delete(s.y,[k,l,N+q],axis=0);leak=np.max(np.sum(abs(other)**2,axis=0));ref=triad(initial)
 poperr=np.max(abs(abs(obs)**2-abs(ref)**2));peak=np.max(abs(obs[2])**2)
 return peak,leak,poperr,err,ac
for name,z in profiles.items():
 ref=triad(z);print('ref',name,np.max(abs(ref[2])**2))
 for g in [.08,.04,.02]:
  for w in [w0,w0*1.15]:
   print(name,g,'on' if w==w0 else 'off',full(g,w,z),flush=True)
~~~

RESUME HERE: audit canonical phonon normalization, tangent triad and fixed-slow-time averaging, distinguish exact vs reduced invariants. Next distinct local recoil test: characterize multi-triad resonance connectivity with independently calibrated dispersion and small fixed detunings, then determine whether generic waves produce any scale hierarchy rather than investigator-selected on-shell triads. I107 outstanding. No board, protected workflow, physical gate or schedule edits. No notification.
