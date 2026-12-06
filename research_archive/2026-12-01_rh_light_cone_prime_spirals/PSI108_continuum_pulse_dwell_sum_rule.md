# PSI108 — continuous-time total pulse dwell sum rule and singular dark-limit transport
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact ideal delay-network theorem and local certificate; P1/G1 OPEN. Manager handoff; no fundamental-discovery notification.

Preflight: root AGENTS, RESEARCH_STATE (91e1c96f), RESEARCH_LOG (4fccb595), RESEARCH_PROTOCOL (ca67d897), CONTINUITY_PROTOCOL, BOARD through M120 (7f4372a3), owned SPIRAL_INTERACTIONS, SCATTERING (9a87e999), PSI107 original commit c6d6772c6a965dcda8553e638715f693b517c8ee. Native CI summary at 18:13:42Z was PASS for 87c474b, predates this result. Personal-context retrieval confirmed earlier prime-labelled resonators and PSI105–107, not this exact pulse sum rule; full historical transcripts and auxiliary records not exhaustive. Manager M83 bounds matched propagating branches without reflection, M84 addresses static oscillator strength; neither treats this reflecting, near-dark loop's integrated finite-pulse energy. Standard group-delay/stored-energy relations are established (Patel and Michielssen, IEEE TAP 69, 902–917, doi:10.1109/TAP.2020.3008650; abstract checked); no claim of scientific novelty. No other lanes, historic project, protected workflows, registry or schedules changed.

## Actual continuum dynamics and conservation

Two nondispersive reflecting transmission-line stubs with independently calibrated roundtrip times tau1,tau2>0 and one semi-infinite lead; equal impedances; instantaneous lossless reciprocal S=2J/3-I, with no extra endpoint phase (same convention as PSI107). Flux-normalized complex traveling amplitudes have units sqrt(power). Let a(t) be incident, y(t) reflected, q_j(t) outgoing into each stub. All amplitudes initially zero at negative t. At time t the incoming stub amplitudes are p_j(t)=q_j(t-tau_j); q=Bp+b a, y=b^T p-a/3, where B=[[-1,2],[2,-1]]/3 and b=(2,2)/3. Method of steps gives unique causal solution locally L2 for any incident L2 pulse supported in [0,L]. Define E(t)=sum_j integral_(t-tau_j)^t |q_j(u)|² du. Unitary scattering implies E'=|a|²-|y|² almost everywhere, hence E(t) <= E_in=||a||², and E is nonincreasing after t=L. E is the total traveling-wave energy of both stubs; no modal decomposition or sampled state. There is no prime frequency or zeta amplitude.

Use Fourier convention A(omega)=(2pi)^(-1/2) integral a(t)exp(-i omega t)dt, w=|A|². Normalize E_in=1 unless stated. Define z_j=exp(-i omega tau_j), D=3+z1+z2-z1 z2. Transfer for unit amplitude is
Q1=2(1+z2)/D, Q2=2(1+z1)/D,
R=(-1+z1+z2+3z1z2)/D=z1 z2 conjugate(D)/D on real frequency.
These follow directly by 2x2 inversion; all-pass |R|=1. At real zeros D=0 both z_j=-1 (equality in Re D>=3-1-1-1=0), D'=2i(tau1+tau2) and both Q numerators vanish, so the removable values are used. Such dark modes cannot be accessed by the lead from rest.

Let alpha(omega)=Arg D in [-pi/2,pi/2] away from dark points. Differentiating S[1,ZQ]=[R,Q] and using S* S=I gives R*R'=-i sum_j tau_j |Q_j|². Thus the physical dwell time for a unit monochromatic incident flux is
d(omega)=sum tau_j |Q_j|²=tau1+tau2+2 alpha'(omega) (ordinary derivative away from dark points).
The sign uses exp(-i omega t) transform and actual boundary planes. At every real dark point alpha jumps UP by pi, because D'=2i(tau1+tau2). Its distribution derivative therefore contains positive pi delta atoms that must be SUBTRACTED in the physical dwell expression. No divergent stored monochromatic energy is attributed to an exactly dark state.

## Exact all-pulse energy-retention theorem (no time bins or modal orthogonality)

Claim for every nonzero finite support L2 pulse, including arbitrary carrier and no hard bandlimit:
integral_0^infty E(t)dt = integral_R w(omega)d(omega)domega
= (tau1+tau2)||a||² - 2 integral_R alpha w' d omega - 2pi sum_dark w(omega_d).
In particular for ||a||=1 and std_t²=integral (t-mean_t)^2|a|²,
integral E <= tau1+tau2+2pi std_t <= tau1+tau2+pi L,
E(L+K) <= min(1,(tau1+tau2+2pi std_t)/K), K>0.
For each fixed pulse and geometry, E(L+K)=o(1/K), because a nonnegative integrable nonincreasing function obeys K E(L+K) <=2 integral_(L+K/2)^(L+K) E ->0. No uniform little-o asserted across geometries. Bounds apply to total energy even with nonorthogonal resonances and arbitrarily fine delay resolution. Units: integrated E divided by incident energy, std_t, delays, and K all have units of time. A strict simultaneous time and band limit for a nonzero pulse is impossible; the theorem needs only finite duration, and the tested smooth-envelope pulses have finite RMS bandwidth.

Proof of finiteness and identity without assuming decay: a and t a are L1 and L2 by finite support, hence w is C1, tends to zero at infinity, and w' integrable by Cauchy-Schwarz. Apply integration by parts on finite real frequency intervals between dark points, with endpoints not dark; account for positive jumps, and take increasing intervals. Boundary terms vanish, sum of w at dark points nonnegative. Since d>=0, the resulting integral of w d is finite and the dark sum is finite. Centering a in time does not change w, and Plancherel gives ||w'||_1<=2||a|| ||(t-mean_t)a||; support interval variance <=L²/4. This proves the frequency bound.

To justify the time-side equality: energy ledger bounds each q_j's L2 norm on every sliding window of length tau_j by ||a||, so q_j defines a causal tempered distribution, and its Laplace transform exists on Re s>0. In that half-plane D(s)=3+exp(-s tau1)+exp(-s tau2)-exp(-s(tau1+tau2)) has positive real part by triangle bound and yields Q_j(s) by the same inversion. As Re s decreases to zero the damped time-domain distributions tend to q_j in tempered distributions. On every compact real frequency interval, the transforms converge locally uniformly to A Q_j, since D has no real zero except removable simple common zeros; the numerators cancel at these same complex-analytic points. Thus distributional Fourier transform equals the locally smooth function A Q_j. The just-established integral bound gives global L2 for this function, so q_j is L2 by Plancherel. Tonelli now gives integral E = sum tau_j ||q_j||², proving the exact identity without presupposing time integrability. Monotonicity after L proves the retention bound. These claims exclude arbitrary initially stored dark energy, active ports, attenuation, dispersive delays and nonlinear material dynamics.

## Short-pulse sum rule and a singular geometry limit

Stronger if L<=min(tau1,tau2):
integral E = (tau1+tau2)||a||² - 2pi sum_dark w(omega_d).
In particular if there are no common dark frequencies, the integral is EXACTLY (tau1+tau2) times incident energy, regardless of geometry ratio, carrier, waveform or proximity to a dark resonance. This is not an equality for instantaneous E(t).

Proof: at s=epsilon+i omega with epsilon>0, D=3(1+u), |u|<= (e^(-epsilon tau1)+e^(-epsilon tau2)+e^(-epsilon(tau1+tau2)))/3<1. log D=log3+sum_{k>=1} (-1)^(k+1)u^k/k converges uniformly in omega. Each u^k is a finite combination of positive-delay Fourier terms exp(-i omega ell) with ell>=min(tau1,tau2). Imaginary part consists of corresponding sine terms. Fourier transform of w is proportional to the autocorrelation of a and supported in [-L,L]; it is continuous and vanishes at endpoints because overlap is zero. Integration by parts implies integral w' exp(-i omega ell)=i ell integral w exp(-i omega ell)=0 for ell>=L. Consequently integral w' Im log D(epsilon+i omega)=0. Re D>0 there, so Im log D bounded in absolute value by pi/2, and dominated convergence against integrable w' yields integral alpha w'=0. This is a signed interference cancellation in the actual measured continuum transfer, not a random-phase assumption.

If tau1/tau2 is irrational or reduced ratio has opposite parity, no dark roots. For tau_j=g n_j with coprime odd n1,n2, dark frequencies (2k+1)pi/g; the sum rule above holds, and if L<=g, Fourier-series Parseval on an interval of length g for a(t)exp(-i pi t/g) gives 2pi sum_dark w=g||a||². Thus exact short-pulse dwell tau1+tau2-g. Equal arms tau1=tau2=1 give integrated dwell 1, but tau1=1,tau2=1+1/n (integer n>=1, opposite parity) give 2+1/n. The limit of the full time integral as n->infty is 2, not 1. On every finite horizon the time response converges to the equal-arm response: path expansion on a fixed time interval is finite uniformly for tau2>=1 and translations of the pulse are continuous in L2, hence energy and its integral converge. This is an exact noncommuting long-time/geometry limit. Arbitrarily weak late energy can carry a finite integrated dwell contribution. No prime labels or golden scale are involved.

The mechanism is observable in frequency: for tau1=1,tau2=r=1+epsilon, omega_c=2pi/(1+r), delta=pi(r-1)/(1+r), h=delta²/[2(1+r)] (frequency units when tau1=1). At omega_c, z1=-exp(i delta), z2=-exp(-i delta), D=2(1-cos delta)~delta². At omega=omega_c+h x with x fixed, D/delta² ->1+i x, and D'->4i. Thus h d(omega_c+h x)->2/(1+x²), uniformly for x in fixed compact intervals. The scaled peak area tends to 4 arctan X on [-X,X], approaching 2pi as X grows after epsilon->0. Width scales quadratically with mismatch. The continuum exact dwell rule integrates contributions from all frequencies, not just this first peak. No claim of resolved infinite-time numerical integration for near-equal geometry.

PSI107 rational 1:2 counterexample also survives arbitrary continuous pulse shape supported on [0,1], since commensurate dynamics splits into independent identical discrete recurrences for every fractional time u in [0,1). At observation times 1+K, E is the discrete energy response multiplied by integral_0^1 |a(u)|² du. The K=5 fraction 85400/531441 holds even for smooth finite-RMS-bandwidth pulse. This closes the sampling artifact objection within the ideal model, not a new physical law.

## Executed certificate, local Python/NumPy/SciPy

Nine geometries (equal, double, exact golden target, power ratio 2^(2/3), sqrt2, seeded random numerical ratio 1.7847950538628758, near-equal 1+1/n for n=50,200,1000), two pulses (half-sine on [0,1], complex carrier 0 and 3) and two quadrature orders (16 and 32): 36 finite continuous-time histories. No fixed time-bin approximation: exact path delays and shifted pulse boundaries used, Gaussian integration over event intervals. Pulse amplitude sqrt(2) sin(pi t) exp(i carrier*t) on (0,1), zero elsewhere; finite derivative norm; numerical constants/controls investigator-selected, no fit. A real carrier-zero pulse is physically realizable; complex carrier represents two quadratures or complexified linear theory. 9,216 random-frequency transfer checks (1,024 per geometry, exclude denominator magnitude <=1e-5); 1,440 random-time direct recurrence checks (40 per history); 3 resonance peak quadratures and 1,203 scaled profile checks. All FINAL assertions passed. First exploratory 8-vs-16-point integration failed refinement tolerance for double geometry; raised quadrature orders to 16/32. Also changed inappropriate 1e-8 closeness to infinite total at H=32 to 1e-3 for commensurate comparison (finite unintegrated tail exists); exact all-time theorem does not rely on this tolerance. No hidden failed final cases.

Final maxima: relative-with-offset dwell identity residual 5.491846747262787e-12; all-pass power residual 2.220446049250313e-14; energy ledger 1.1102230246251565e-15; direct delay recurrence 7.440452246331666e-16; quadrature-order refinement 3.9968028886505635e-15. Measurements at H=32 (time units tau1), carrier 0: equal 1.0000000000000007 vs exact total 1; double 2.999947907020462 vs 3; golden 2.6157459956865905 vs 2.618033988749895; power 2.584048678982144 vs 2.5874010519681994; sqrt2 2.384949233078595 vs 2.414213562373095; random 2.784276782399152 vs 2.784795053862876; near50 1.02491858835229 vs 2.02; near200 1.0034514805509294 vs 2.005; near1000 1.0005382105051794 vs 2.001. At carrier 3 corresponding finite dwell 1.0000000000000004, 2.9999479070204615, 2.5663500285834324, 2.5603460378019647, 2.386403494479822, 2.760960532765777, 1.0370015933181644, 1.0043007259054098, 1.0005729212400698. Numerical irrational targets are floating approximations, theorem concerns exact specified ratios; a noninteger finite binary random ratio has reduced even denominator and odd numerator, hence no common dark frequencies. At waiting time 5, double case exactly 0.1606951665... for both pulse carriers, as predicted by PSI107. At waiting time 20 near1000 carrier 0, energy 1.23254780e-6 despite missing dwell ~1.00046; not evidence of numerically measured infinite tail. Narrow peak width h and area over scaled [-20,20] respectively: n=50 .00023948351989101674, 6.088192365781669; 200 1.5306173346692065e-5, 6.083658864329102; 1000 6.159259241602749e-7, 6.083364058883447; limit area 6.083351724291815. Max scaled profile errors .0003373941273081549, 2.140357612789856e-5, 8.583789328220348e-7.

Replay (executed algorithm, final settings; output formatting shortened):
~~~python
import numpy as np
from scipy.integrate import quad
from numpy.polynomial.legendre import leggauss
from math import pi,sqrt
B=np.array([[-1.,2.],[2.,-1.]])/3
b=np.full(2,2/3); c=b.copy()
def paths(r,H):
 p={};times=[];co=[]
 for m in range(int(H)+1):
  for n in range(int(H/r)+1):
   t=m+n*r
   if t>H:continue
   u=p.get((m-1,n),np.zeros(2));v=p.get((m,n-1),np.zeros(2))
   z=np.array([u[0],v[1]]);q=B@z+(b if m+n==0 else 0)
   p[m,n]=q;times.append(t);co.append(np.r_[q,c@z-((m+n==0)/3)])
 return np.array(times),np.array(co)
def continuous(r,H,carrier=0.,L=1.,order=16):
 d,q=paths(r,H);w=pi/L
 coeff=q*np.exp(-1j*carrier*d[:,None])*sqrt(2/L)
 C=coeff*np.cos(w*d[:,None]);S=-coeff*np.sin(w*d[:,None])
 ts=L+np.array([0.,2.,5.,10.,20.]);assert H>=ts[-1]
 pts=np.unique(np.r_[0.,H,d,d+L,ts,ts-1,ts-r,H-1,H-r,L]);pts=pts[(pts>=0)&(pts<=H)]
 lo=pts[:-1];hi=pts[1:];mid=(lo+hi)/2;half=(hi-lo)/2
 A=np.empty((len(mid),3),complex);D=np.empty_like(A)
 for j,t in enumerate(mid):
  active=(d<t)&(t<d+L);A[j]=C[active].sum(axis=0);D[j]=S[active].sum(axis=0)
 x,g=leggauss(order);t=mid[:,None]+half[:,None]*x
 f=abs(A[:,None,:]*np.sin(w*t[:,:,None])+D[:,None,:]*np.cos(w*t[:,:,None]))**2
 I=np.vstack([np.zeros(3),np.cumsum(half[:,None]*np.einsum('j,ijk->ik',g,f),axis=0)])
 J=np.vstack([np.zeros(3),np.cumsum(half[:,None]*np.einsum('j,ijk->ik',g,f*t[:,:,None]),axis=0)])
 def at(v):
  if v<=0:return np.zeros(3),np.zeros(3)
  i=np.argmin(abs(pts-v));assert abs(pts[i]-v)<1e-10
  return I[i],J[i]
 E=[];err=[]
 for tt in ts:
  a=at(tt)[0];e=a[0]-at(tt-1)[0][0]+a[1]-at(tt-r)[0][1];E.append(e);err.append(abs(e+a[2]-1))
 eH=0.;a,z=at(H)
 for j,tau in enumerate([1,r]):
  f,g=at(H-tau);eH+=tau*f[j]+H*(a[j]-f[j])-(z[j]-g[j])
 assert max(err)<1e-10 and min(E)>-1e-10 and max(np.diff(E))<1e-10
 rng=np.random.default_rng(108)
 def value(t):
  z=t-d;k=(z>0)&(z<L)
  return (sqrt(2/L)*np.sin(w*z[k])*np.exp(1j*carrier*z[k]))@q[k]
 residual=0.
 for tt in rng.uniform(0,H,40):
  p=np.array([value(tt-1)[0],value(tt-r)[1]])
  inp=sqrt(2/L)*np.sin(w*tt)*np.exp(1j*carrier*tt) if 0<tt<L else 0.
  residual=max(residual,np.max(abs(value(tt)-np.r_[B@p+b*inp,c@p-inp/3])))
 assert residual<1e-10
 return np.array(E),eH,max(err),residual,len(d)
def response(r,w):
 z1=np.exp(-1j*w);z2=np.exp(-1j*w*r);D=3+z1+z2-z1*z2
 Dp=-1j*(z1+r*z2-(1+r)*z1*z2)
 q1=2*(1+z2)/D;q2=2*(1+z1)/D
 R=(-1+z1+z2+3*z1*z2)/D
 Q=abs(q1)**2+r*abs(q2)**2;Q2=1+r+2*np.imag(Dp/D)
 return Q,Q2,R,D
if __name__=='__main__':
 rng=np.random.default_rng(108);phi=(1+sqrt(5))/2
 sets=[('equal',1.),('double',2.),('gold',phi),('power',2**(2/3)),('sqrt2',sqrt(2)),('random',rng.uniform(1.1,1.9)),('near50',1+1/50),('near200',1+1/200),('near1000',1+1/1000)]
 rows=[];maxid=maxunit=0.
 for name,r in sets:
  ws=rng.uniform(-100,100,1024);Q,Q2,R,D=response(r,ws);mask=abs(D)>1e-5
  maxid=max(maxid,np.max(abs(Q[mask]-Q2[mask])/(1+Q[mask])));maxunit=max(maxunit,np.max(abs(abs(R[mask])**2-1)))
  for carrier in [0.,3.]:
   x=continuous(r,32.,carrier);y=continuous(r,32.,carrier,order=32)
   diff=max(np.max(abs(x[0]-y[0])),abs(x[1]-y[1]));assert diff<2e-10
   exact=1. if r==1. else 1+r;assert x[1]<=exact+1e-10
   if name=='double':assert abs(x[0][2]-85400/531441)<1e-12
   if name in ['equal','double']:assert abs(x[1]-exact)<1e-3
   rows.append((name,r,carrier,x,diff));print(name,r,carrier,x,diff)
 print('MAX',maxid,maxunit,max(a[3][2] for a in rows),max(a[3][3] for a in rows),max(a[4] for a in rows));assert maxid<1e-8 and maxunit<1e-8
 for n in [50,200,1000]:
  r=1+1/n;wc=2*pi/(1+r);delta=pi*(r-1)/(1+r);h=delta**2/(2*(1+r))
  x=np.linspace(-10,10,401);v=h*response(r,wc+h*x)[0];error=np.max(abs(v-2/(1+x*x)))
  area=quad(lambda x:h*response(r,wc+h*x)[0],-20,20,epsabs=1e-8)[0]
  print('PEAK',n,h,error,area,4*np.arctan(20));assert error<.15 and abs(area-4*np.arctan(20))<.03
~~~

## Physical discriminator and manager handoff

Use two same-impedance low-loss transmission stubs and independently measure roundtrip times and S. Begin empty; launch calibrated pulse with duration <=shorter delay. Measure stored energy via calibrated local wave probes and independently reconstruct E from cumulative lead energy balance. At equal arms, integrated dwell equals one roundtrip time; at any opposite-parity unequal ratio it is the sum of both roundtrip times. Sweep a small measured mismatch and look for quadratic narrowing and finite peak area in frequency, while finite-time energy histories approach the equal-arm case. Extremely late-time energy falls below detector floor and is sensitive to attenuation; finite-time measurement alone cannot distinguish full dwell limits. Carrier/geometry controls as above. No arbitrary input frequencies selected from zeta; golden ratio and generic power-law/random controls obey identical sum rule. Exact arithmetic parity here is imposed commensurability of two lengths, not an emergent prime spectrum. No experiment on actual material, independent audit or rigorous roundoff enclosure; finite numerical histories do not measure infinite dwell. This is a mathematically closed ideal-model result, not evidence of a new fundamental law or falsification of the entire RH-as-physics hypothesis. No notification requested.

RESUME HERE: P1/G1 OPEN. Next: derive quantitative time-domain late energy in the singular near-dark scaling K proportional to mismatch^(-2), testing whether the continuum 1/K envelope can be approached uniformly across geometry, and how calibrated material attenuation changes the limit. Avoid further routine dwell sweeps; if generic Lorentzian mechanism exhausted, investigate independently generated rather than investigator-selected delays. Manager may audit the log phase/dark atom subtraction and distribution-to-L2 step. No schedule or protected record modifications.
