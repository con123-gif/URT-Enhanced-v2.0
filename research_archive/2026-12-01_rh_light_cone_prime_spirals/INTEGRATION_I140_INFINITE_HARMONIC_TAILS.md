# I140 — infinite harmonic tails and reciprocal boundary back-action (2026-12-07)

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite-window analytic bounds; author-only numerical certificate, manager audit pending. P1/G1 OPEN. Prior I139 blob 9f6134b389c69a72b8abd721d88ce6bef11cc0a3, commit e49cd59373a77568633fb95e6165b50e7f1c7dc6; M141 BOARD blob 4886325004fdb5a361d7d313b2dc2ad3ac8dbf60 ACCEPT scoped analytic I139, explicitly assigns infinite-tail investigation. AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd read (partial for large files); CI summary e90c6585 unrelated prior PASS d60197c. Recovered conversation excerpts I138/I139 and I84–85, SC59 and related radiation/back-action studies: no identical truncation bound recovered; historical search incomplete, no priority claim. No protected/old changes.

## Finite-window bridge, not infinite-time spectral robustness

I139 model C(t) real symmetric half-line hopping J>0, receiver detuning delta and boundary contact g(t); only first bond differs between g and truncated g_m. Norm of difference is |g-g_m| (two-by-two off-diagonal matrix). Duhamel and unitarity for equal unit initial vectors give ||a(t)-a_m(t)|| <= integral_0^t |g(u)-g_m(u)|du <= t epsilon where epsilon=||g-g_m||_infinity. For any orthogonal finite-site projector P, difference of measured action <= 2||a-a_m|| by Cauchy-Schwarz. Thus over T, average local action <= min(1, ||A_T||+T epsilon), where A_T=T^-1 integral_0^T U_m(t)^* P U_m(t) dt. This is an exact finite-time bound, not a claim that absence of Floquet point spectrum is stable in operator norm.

If g_m periodic with nonzero extreme Fourier coefficient and m O<=2J/3, I139 gives no point spectrum for V=U_m(period). In fact ||A_(N period)|| ->0 uniformly over unit initial states: B=period^-1 integral_0^period U_m(t)^* P U_m(t)dt is trace-class, and A is the Cesaro average of V^-j B V^j. For rank-one B=|v><v| its squared Hilbert-Schmidt norm is N^-2 sum_(j,k)|<v,V^(j-k)v>|², which tends to zero by Wiener's lemma for atomless spectral measure (triangular weights bounded by the ordinary Cesaro mean). Approximate trace-class B by finite rank in Hilbert-Schmidt norm and use contractivity; operator norm <= HS norm. No rate follows. Consequently small uniform truncation residual only implies finite-window suppression when both A_T and T epsilon are small. No interchange of T->infinity and epsilon->0 at fixed material waveform.

If a truly periodic autonomous x(t) of period 2pi/O obeys M x''+M O_m² x=F=-2g'(x)Re(conj(a0)a1), g=g0+kappa tanh x, then |F|<=kappa action(first two sites). For integer periods T, period mean |F| <= kappa min(1,||A_T||+T epsilon). For its Fourier displacement coefficients x_n with O_m² != n² O², |x_n| <= kappa min(1,||A_T||+T epsilon)/(M |O_m²-n² O²|), by integration by parts. At mechanical resonance no such denominator bound. This is conditional on actual periodicity and a qualifying finite truncation; neither periodicity nor absence of point spectrum of full contact is proved. Direct measurement of g(t), local action and off-resonant displacement Fourier coefficients can test the inequality. All dimensionless in units time S/E0, energy E0; mass is dimensionless for dimensionless x, angular frequencies in E0/S, no arithmetic inputs.

## Exact harmonic-tail certificate for prescribed free mechanical orbit

If x=A sin(O t), A>0, the free-contact profile g0+kappa tanh(A sin theta) has only odd sine harmonics. Let b_j=(j+1/2)pi, d_j=sqrt(b_j²+A²), r_j=A²/(d_j+b_j)². Log derivative of cosh product gives tanh x=sum_(j>=0) 2x/(b_j²+x²) for real x (uniform convergence on bounded real intervals). Geometric Fourier series of 1/(b²+A² sin² theta) is (1+2 sum_(l>=1) r^l cos(2l theta))/(b d). Multiplying by sin theta and collecting gives c_(2l+1)=2 kappa A sum_j (1-r_j) r_j^l/(b_j d_j), positive for kappa>0. Therefore truncation after harmonic 2L+1 has uniform error <= sum_(l>L)c_(2l+1)=2 kappa A sum_j r_j^(L+1)/(b_j d_j) <= kappa A r_0^(L+1), using sum_j b_j^-2=1/2. The bound is rigorous for the specified waveform and exact coefficients; FFT coefficients used in numerical replay are approximations. With A=.8, kappa=.3, r0=.0575915268956, tails after 1 and 3 are bounded by .01382196645 and .000796028153 respectively; evaluated sums .0101640112582 and .000576098923627. FFT first four odd coefficients .208285480,.00958791233,.000542978146,.0000312136945; 100000-term partial fraction evaluation agrees except first coefficient truncation ~4.87e-7 (no analytic error certification of FFT itself). At T=6 periods, O=.2, state difference bound for exact third-harmonic truncation .150047772. First harmonic bound exceeds 2 and is uninformative. The qualifying bandwidth m=3 satisfies .6<=2/3. No conclusion for infinite time.

## Executed physical experiment

Fully reciprocal mechanical extension with conserved action N=||a||² and H=w N+<a,C(x)a>+p²/(2M)+M O² x²/2, x'=p/M, p'=-M O²x-2g'(x)Re(conj(a0)a1). Offset w=5 makes physical field energy positive for these bounded links. J=1, delta=.4, g0=1.45, kappa=.3, O=.2, A=.8. Prepare upper static bound field at x=0, mechanical p=M O A. Compare M=1,4, prescribed free tanh orbit, its 1 and 3 harmonic truncations, inverse-square and seeded random controls matched to first-three coefficient norm, and static control. Autonomous initial mechanical energies differ with M; not a matched-total-energy comparison. Prescribed controls external work, not autonomous. Observe six periods, signed outgoing action through bond 7, local first-eight-site action, field work or combined H. No assertion of full trajectory periodicity; back-action increases displacement relative to prepared free amplitude.

Executed local container NumPy/SciPy DOP853 16 integrations, sizes 512/640, max steps .18/.09, rtol 2e-10 atol 2e-12; 256 samples/period. Fine rows (final local action, last-period sampled mean, net outgoing action, x_final, p_final, max |x|):
M1 .000120334252 .000100565013 .972243339 1.52987505 -.603324276 3.38244266
M4 .000193598883 .000567157797 .972170074 1.82382826 -.304057691 1.86301954
free .02378010 .03517898 .94858357 (prescribed)
trunc1 .02375695 .03525078 .94860672
trunc3 .02378174 .03517759 .94858193
power .02723333 .03772743 .94513035
random .05662110 .07742920 .91574257
static .972363673 .972363673 approximately zero.
Max sampled action error 3.15260740e-9, H/work ledger 2.22478747e-8, local flux ledger 3.06548091e-9, far-tail action <=1.513e-57 (sampled not certified boundary error), max diagnostic refinement 2.24593522e-9. For prescribed free vs trunc1, final full-state distance .0364418822269 vs sampled trapezoidal integral 1.15097543437; trunc3 distance .00161855627952 vs integral .0651665388478; sampled excess <=0 for both. All programmed assertions passed; exact bound is analytical, numerical integral not independently certified. Observations reject treating free-orbit waveform as quantitatively faithful to this prepared autonomous run, not a generic claim on periodic orbits. No arithmetic frequency or fundamental physical law. Limitations: one seed, selected parameters, differing total energy in mass controls, finite windows, size and step changed together, one solver, no autonomous long-time Fourier classification, independent numerical replay, CI or lab. No decisive broad falsification.

Executed replay (same calculation, compact formatting):
~~~python
import numpy as np
from scipy.integrate import solve_ivp,cumulative_trapezoid
from scipy.fft import rfft
D=.4;g0=1.45;kappa=.3;O=.2;w=5.;P=2*np.pi/O
q=2/(D+np.sqrt(D*D+4*(g0*g0-1)))
A=.8;ns=16384;phase=np.arange(ns)*2*np.pi/ns
free=kappa*np.tanh(A*np.sin(phase));c=-2*rfft(free).imag/ns
assert np.max(abs(c[2::2]))<1e-14
rng=np.random.default_rng(140);rv=rng.normal(size=3);rv*=np.linalg.norm(c[1:4])/np.linalg.norm(rv)
pow=np.arange(1,4,dtype=float)**-2;pow*=np.linalg.norm(c[1:4])/np.linalg.norm(pow)
print('free coefficients',c[[1,3,5,7]],'tails',sum(abs(c[2:])),sum(abs(c[4:])))
t=np.linspace(0,6*P,6*256+1);res={};maxerr=np.zeros(3)
for N,step in [(512,.18),(640,.09)]:
 for name,M in [('autonomous_M1',1.),('autonomous_M4',4.),('free',None),('trunc1',None),('trunc3',None),('power',None),('random',None),('static',None)]:
  a=np.r_[1,g0*q**np.arange(1,N)];a/=np.linalg.norm(a);y=np.r_[a.astype(complex),0j,(M or 1)*O*A+0j,0j,0j]
  coeff={'trunc1':c[1:2],'trunc3':c[1:4],'power':pow,'random':rv,'static':np.zeros(1)}.get(name)
  def link(t,x):
   if M is not None:return g0+kappa*np.tanh(x),0.
   if name=='free':return g0+kappa*np.tanh(A*np.sin(O*t)),kappa*A*O*np.cos(O*t)/np.cosh(A*np.sin(O*t))**2
   h=np.arange(1,len(coeff)+1);return g0+coeff@np.sin(h*O*t),(coeff*h*O)@np.cos(h*O*t)
  def rhs(t,y):
   a=y[:N];x,p=y[N:N+2].real;g,dg=link(t,x);h=np.zeros_like(a);h[:-1]+=a[1:];h[1:]+=a[:-1];h[0]=D*a[0]+g*a[1];h[1]+=(g-1)*a[0];coh=np.real(a[0].conj()*a[1]);F=-2*kappa/np.cosh(x)**2*coh
   return np.r_[-1j*h,p/M if M else 0.,-M*O**2*x+F if M else 0.,2*dg*coh if not M else 0.,-2*np.imag(a[7].conj()*a[8])]
  s=solve_ivp(rhs,(0,t[-1]),y,t_eval=t,rtol=2e-10,atol=2e-12,method='DOP853',max_step=step);assert s.success
  a=s.y[:N];x,p=s.y[N:N+2].real;g=np.array([link(tt,xx)[0] for tt,xx in zip(t,x)]);norm=np.sum(abs(a)**2,axis=0);local=np.sum(abs(a[:8])**2,axis=0);H=w*norm+D*abs(a[0])**2+2*g*np.real(a[0].conj()*a[1])+2*np.real(np.sum(a[1:-1].conj()*a[2:],axis=0))
  if M:H+=p*p/(2*M)+M*O**2*x*x/2
  err=np.array([max(abs(norm-1)),max(abs(H-H[0]-s.y[-2].real)),max(abs(local-local[0]+s.y[-1].real))]);maxerr=np.maximum(maxerr,err);assert np.max(err)<1e-6
  far=max(np.sum(abs(a[-10:])**2,axis=0));assert far<1e-12
  out=np.array([local[-1],np.mean(local[-256:]),s.y[-1,-1].real,x[-1],p[-1],max(abs(x)),np.mean(abs(g-g0))]);res[N,name]=out
  print(N,name,out,err,far)
  if name in ['free','trunc1','trunc3']:
   if name=='free':a_free=a.copy();g_free=g.copy()
   else:
    dd=np.linalg.norm(a-a_free,axis=0);b=cumulative_trapezoid(abs(g-g_free),t,initial=0)
    print('Duhamel sampled',name,dd[-1],b[-1],max(dd-b));assert max(dd-b)<5e-4
for name in ['autonomous_M1','autonomous_M4','free','trunc1','trunc3','power','random','static']:
 e=max(abs(res[512,name]-res[640,name]));print('refine',name,e);assert e<1e-5
print('max errors',maxerr)
b=(np.arange(100000)+.5)*np.pi;d=np.hypot(b,A);r=A*A/(d+b)**2;xx=2*kappa*A/(b*d)
print('r0',r[0],'coeff',[(xx*(1-r)*r**j).sum() for j in range(4)])
for m in [0,1]:print('tail',sum(xx*r**(m+1)),'bound',kappa*A*r[0]**(m+1),'T*bound',6*2*np.pi/O*kappa*A*r[0]**(m+1))
~~~

RESUME HERE: independent audit Duhamel, trace-class uniform mean, Fourier tail formula and conditional off-resonant bound. I107 pending. Next if assigned: determine whether nonzero periodic orbit can have localized Floquet component with infinite harmonics using analytic channel constraints, or pivot on manager request; no further finite-window sweeps without a distinct discriminator. No notification.
