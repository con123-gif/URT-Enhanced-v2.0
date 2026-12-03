# P-Z45 — Subcritical energetic spin–strain transition with exact conserved population floor

2026-12-03. Manager audit requested. P1/G1 OPEN. Preflight: read root AGENTS, research state/log/protocol/continuity extracts, BOARD through M45, P-Z44 full note (10c9455ea9508a969161c54b38557417ddfff2a1), directory listing, and preceding conversation receipts P-Z41–44. M45 concerns bistable mechanical defects; P-Z44 explicitly leaves nonlinear saturation open. This is the nonlinear continuation of the same autonomous strain mediator, not a new fitted model or M45 wall threshold. Full auxiliary files, archived conversations and latest separate Cathedral CI were not independently recovered this run. Related established nonlinear magnetoelastic physics: Phys Rev B 113 014430 (2026), https://doi.org/10.1103/d12l-krcy (abstract inspected; no priority claim). No changes to old project, gates, workflows, schedules or manager board.

## Exact result: linear stability does not select the energetic transition

Use precisely P-Z44 Hamiltonian, periodic length L=2pi for the numerical example, dimensionless units as there; mean norm <|a|²+|b|²>=1, mean energy E, gap D>0, elastic wave speed c>0, gap w>0, strain coupling g. Real fields q,p=q_t, spin S=2 Re(conj(a)b). At fixed a,b, minimizing over q,p gives p=0 and q=g (w²-c² partial_x²)^(-1) partial_x S. Thus reduced energy
E_red=< (|a_x|²+|b_x|²)/2 + D|b|² + (n-1)²/2 > - (g²/2)< S R S >,
R=-partial_x²/(w²-c² partial_x²).
This is an exact static minimization, not elimination of the mediator in its finite-frequency dynamics. Fourier multiplier R_k=k²/(w²+c²k²). Uniform a=1,b=q=p=0 has E=0. P-Z44 linear threshold at k is g_k²=epsilon/(2R_k), epsilon=D+k²/2; minimum over allowed k. Set k=1,c=1,w²=1/(2D) to place the continuum minimum at k=1, also an allowed finite-ring mode. These are investigator-chosen material relations for isolating the test, not universal relations.

Norm-exact real trial:
b=A cos(kx), a=sqrt(1-A²/2-u² A⁴/2)+u A² cos(2kx).
For small A and fixed u, at g=g_k,
E_red=C(u) A⁴+O(A⁶),
C(u)=k²u²+(u+1/4)²+epsilon/4-epsilon*u/2.
Derivation: a constant term 1-A²/4+O(A⁴), density modulation A²(2u+1/2)cos(2kx); gradient energy of a gives k²u² A⁴; spin S=2A cos(kx)+2 A³[(-1/4+u/2)cos(kx)+(u/2)cos(3kx)]+O(A⁵); reduced elastic term contributes epsilon/4-epsilon*u/2 to the quartic. Spin b energy epsilon A²/2 cancels at threshold. Minimize the explicit quadratic C over u, not fit:
u*=(epsilon/2-1/2)/(2(k²+1)),
C*=1/16+epsilon/4-(epsilon/2-1/2)²/[4(k²+1)].
At k=1 this becomes (1+10epsilon-epsilon²)/32. It is negative for D>4.5+sqrt(26), positive for 0<D<4.5+sqrt(26). Positive sign is only a statement about this family, not proof of global supercritical transition. Negative sign proves existence of norm-preserving arbitrarily small patterned trials of negative energy exactly at linear threshold. By continuity, each sufficiently small fixed nonzero negative-energy trial also has negative energy over a nonempty interval of strictly subthreshold g. At those g the uniform state's linear spin/elastic squared frequencies are positive; the a sector has ordinary stable density modes plus neutral global phase. Hence linear stability and global energetic preference differ. This is a rigorous subcritical energetic obstruction, not a proof of a dynamically attracting patterned equilibrium or of hysteresis. Translational phase and arbitrary preparation are not selected by the proof.

## Independent dynamical consequence

For any smooth conservative continuum solution at fixed norm, define B=<|b|²>, K=<|a_x|²>. Complete the elastic gradient square, use S²<=4|a|²|b|² and drop other nonnegative terms:
E >= K/2 - 2g² B ||a||_infty²/c².
There exists x0 with |a(x0)|²<=<|a|²><=1; integrating the derivative and applying Cauchy-Schwarz yields ||a||_infty²<=1+2L sqrt(K). Minimizing the resulting quadratic in sqrt(K) gives
E >= -alpha B - beta B²,
alpha=2g²/c², beta=8 g⁴ L²/c⁴.
For E<0 this implies the strictly positive bound B(t)>=2|E|/(alpha+sqrt(alpha²+4 beta |E|)) throughout the lifetime of the conservative solution. No assumption of damping, prime spectrum, or zeta amplitudes. This does not guarantee persistence of a particular spatial Fourier mode, nor prove global regularity. It is a directly measurable population exclusion: negative-energy configurations cannot return fully to the uniform polarized state even though that state is linearly stable. For E>=0 there is no analogous positive lower bound from this estimate.

## Executed receipt (local NumPy FFT, not independent audit)

Static comparisons: D=1,10,30,50; k=1, c=1, w²=1/(2D); three amplitudes .02,.01,.005 at threshold (12 quartic checks), three amplitudes .025,.05,.1 below threshold g²/gc²=.999 (36 mode/power/random trial energies). Direct elastic and reduced energies agree to 1e-12; norm-exact construction checked. C*=.4296875,-.1328125,-19.5078125,-63.8828125 respectively; A=.005 measured E/A⁴=.4296875411,-.1327969174,-19.50766163,-63.88238706. At A=.1 below threshold, selected sinusoidal preparation E=-.001786341269 for D=30 and -.006096138839 for D=50; power controls E=.004678473965,.005280114353 and randomized controls .042618452034,.043230329169. D=1 mode E=.0000504375758. Controls match initial b RMS and total norm, not total energy or a's density profile; their different energies are not evidence of autonomous mode selection.

Executed 18 full Hamiltonian trajectories: D=1,30,50; mode, power-law, randomized preparation; N=128,dt=.0005 and N=256,dt=.00025, final T=.5. Max absolute energy-density drift 1.276158313e-5 coarse and 3.189714703e-6 fine (not relative to signed near-zero E); max norm drift 2.153832668e-14; max paired population error 9.182538771e-7. Negative-energy D=30 fine B range .00501417010–.00553379899, analytic floor .00005124348948; D=50 fine range .00509843045–.00608282694, floor .00008828355511. These are sampled windows, no convergence enclosure. Initial T=4 run at D=30 failed energy check (absolute drift .40345083 vs |E0|=.00178634); abandoned long-time result, narrowed observation to T=.5 and halved dt. Therefore long-time saturation and strong focusing numerics are NOT verified. No claim of robustness under arbitrary finite perturbations, or evidence of independently generated logarithmic/prime frequencies. Both the trial wavelength and material selection in this test were prescribed after P-Z44 linear calculation. No external forcing after initial preparation.

## Reproduction (equivalent compact form of executed algorithm; local script used separate trial/evolve implementations)

~~~python
import numpy as np
from numpy.fft import fft,ifft,fftfreq
def model(D,N,A,ratio,kind):
 x=2*np.pi*np.arange(N)/N;k=fftfreq(N,1/N);kd=k.copy();kd[N//2]=0
 w2=1/(2*D);nu2=w2+k*k;gc2=(D+.5)*(1+w2)/2;g=np.sqrt(gc2*ratio)
 u=((D+.5)/2-.5)/4
 rng=np.random.default_rng(321)
 if kind=='mode':
  b=A*np.cos(x);a2=u*A*A*np.cos(2*x)
 else:
  j=np.arange(1,9);coeff=rng.normal(size=(2,len(j)))
  weights=j**(-1.) if kind=='power' else rng.uniform(.2,2,len(j))
  b=(coeff[0]*weights)@np.cos(j[:,None]*x)+(coeff[1]*weights)@np.sin(j[:,None]*x)
  b*=A/np.sqrt(2*np.mean(b*b));a2=np.zeros_like(b)
 a=(np.sqrt(1-np.mean(b*b+a2*a2))+a2).astype(complex);b=b.astype(complex)
 op=lambda z:ifft(1j*kd*fft(z)).real
 q=ifft(g*1j*kd*fft(2*np.real(a.conj()*b))/nu2).real;p=np.zeros(N)
 def energy(a,b,q,p):
  n=abs(a)**2+abs(b)**2;S=2*np.real(a.conj()*b)
  return np.mean(.5*(abs(ifft(1j*k*fft(a)))**2+abs(ifft(1j*k*fft(b)))**2)+D*abs(b)**2+.5*(n-1)**2+.5*(p*p+w2*q*q+abs(ifft(1j*k*fft(q)))**2)+g*op(q)*S)
 S=2*np.real(a.conj()*b);n=abs(a)**2+abs(b)**2
 red=np.mean(.5*(abs(ifft(1j*k*fft(a)))**2+abs(ifft(1j*k*fft(b)))**2)+D*abs(b)**2+.5*(n-1)**2)-g*g/2*np.mean(S*ifft(kd**2/nu2*fft(S)).real)
 E0=energy(a,b,q,p);assert abs(E0-red)<1e-12 and abs(np.mean(n)-1)<1e-12
 return a,b,q,p,k,nu2,g,op,energy,E0
def evolve(D,N,dt,kind,A=.1,T=.5):
 a,b,q,p,k,nu2,g,op,energy,E0=model(D,N,A,.999,kind);nu=np.sqrt(nu2)
 Q0=np.mean(abs(a)**2+abs(b)**2);cs=np.cos(nu*dt);sn=np.sin(nu*dt)
 ea=np.exp(-.5j*k*k*dt);eb=np.exp(-1j*(D+.5*k*k)*dt)
 def kick(h):
  nonlocal a,b,p
  n=abs(a)**2+abs(b)**2;S=2*np.real(a.conj()*b)
  p+=h*g*op(S);theta=h*g*op(q);phase=np.exp(-1j*h*(n-1))
  a,b=phase*(np.cos(theta)*a-1j*np.sin(theta)*b),phase*(np.cos(theta)*b-1j*np.sin(theta)*a)
 drift=charge=0.;bs=[]
 for i in range(round(T/dt)):
  kick(dt/2);a=ifft(ea*fft(a));b=ifft(eb*fft(b));Q=fft(q);P=fft(p)
  q=ifft(cs*Q+sn/nu*P).real;p=ifft(-nu*sn*Q+cs*P).real;kick(dt/2)
  if (i+1)%round(.05/dt)==0:
   drift=max(drift,abs(energy(a,b,q,p)-E0));charge=max(charge,abs(np.mean(abs(a)**2+abs(b)**2)-Q0));bs.append(np.mean(abs(b)**2))
 bound=0.
 if E0<0:
  alpha=2*g*g;beta=8*g**4*(2*np.pi)**2
  bound=2*(-E0)/(alpha+np.sqrt(alpha**2+4*beta*(-E0)))
  assert min(bs)>bound and drift<abs(E0)/10
 assert charge<1e-10 and drift<.001
 print(D,N,dt,kind,E0,drift,charge,min(bs),max(bs),bound)
 return np.array(bs),drift,charge,E0
if __name__=='__main__':
 for D in [1,10,30,50]:
  ep=D+.5;C=(1+10*ep-ep*ep)/32
  for A in [.02,.01,.005]:
   v=model(D,128,A,1,'mode')[-1]/A**4;print('quartic',D,A,v,C)
   assert abs(v-C)<max(.003,abs(C)*.02)
  for A in [.025,.05,.1]:
   print('below',D,A,[model(D,128,A,.999,z)[-1] for z in ['mode','power','random']])
 for D in [1,30,50]:
  for kind in ['mode','power','random']:
   a=evolve(D,128,.0005,kind);b=evolve(D,256,.00025,kind)
   e=np.max(abs(a[0]-b[0]));print('refinement',e);assert e<.001
~~~

Physical prediction: calibrate D,w,c,g and density compressibility by independent spectroscopy; compare onset from small noise with energy of finite-amplitude preparations with calibrated static strain response; hold isolated and measure integrated minority spin population and total energy against the derived bound. A negative energy reference must be measured relative to the same uniform state, and support/reservoir energy must be included. Material existence and isolation at these dimensionless values not established; continuum Hamiltonian idealization. Sign of C identifies a material-dependent mechanism for energetic pre-emption, not a universal constant. No new fundamental physical discovery or decisive general RH falsification. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact trial coefficient, subcritical existence and conditional conserved-population floor; numerical evidence limited to stated short window.

RESUME HERE: retire further simple wavelength sweeps; energetic and linear critical thresholds are distinct even with the same autonomous mediator. If manager approves, independently audit whether a genuinely native localized spin/strain excitation has a quantized internal action and frequency under conserved norm (avoid PG topological charge, M45 bistability and AS cluster duplication). Do not interpret the above negative-energy sector as a stable attractor or arithmetic selection. Manager audit requested through this separate lane record.
