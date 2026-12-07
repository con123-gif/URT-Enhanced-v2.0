# I139 — finite-bandwidth reciprocal contact: Floquet escape beyond a single harmonic (2026-12-07)

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytical result, pending manager audit. P1/G1 OPEN. Read AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd (initial portions), BOARD a2939a99d (M140 ACCEPT I138, assigns higher harmonic contact), manuscript 19075cb0 and obligations 0fe786fd. Direct I138 source 73656afb08e0f3c3c80e5c630424ec02d23316e7, commit d59a5bc3b71bbbd45bf86b62da302b23d977c646. Historical retrieval returned Dec 1 cone/echo, Dec 3 PA53, Dec 5 P-G84, I99–I101 radiation node and sideband work; no earlier multiharmonic theorem recovered. Partial history, no priority claim, no direct live dispatch or CI verdict. No changes to old Cathedral or protected paths.

## Exact finite-bandwidth obstruction

I138 reciprocal half-line, dimensionless bulk hopping J>0, receiver detuning delta, time periodic real first link g(t)=sum_(k=-m)^m g_k exp(-ik O t), g_-k=conj(g_k), m>=1, g_m nonzero. a'=-i C(t)a, N=||a||² constant, physical angular frequencies measured in E0/S and H_field=E0(w N+<a,Ca>) for positive common offset w chosen large enough. No arithmetic input. For a prescribed contact there is external work.

**If m O <= 2J/3, U(2pi/O) has no point spectrum for any mean link and receiver detuning.** More generally sufficient that every quasienergy has at least 6m consecutive open/edge sidebands. This is a sufficient bandwidth condition, not sharp, not a necessity.

Proof: Floquet vector has l² Fourier coefficients A_n with sideband energies E_n=eps+n O, u_n=A_n(0), v_n=A_n(1), convolution Gz=sum g_k z_(n-k). The equations are (E_n-delta)u_n=(Gv)_n, E_n v_n=J A_n(2)+(Gu)_n, E_n A_n(j)=J[A_n(j-1)+A_n(j+1)] for j>=2. For E_n in [-2J,2J] the half-line recurrence has no nonzero square-summable tail (including edges); and at any E_n, v_n=0 implies zero tail (outside band one decaying root). Band length 4J includes at least 6m consecutive sidebands because 4J/O>=6m. Thus v=0 on this block. Remove m indices at each end: at least 4m consecutive interior u vanish except possibly one index E_n=delta. Deleting one from 4m consecutive indices leaves a run of >=2m consecutive zeros, since the remaining 4m-1 split into at most two runs. On that run both u,v zero.

Let [a,b] be a run of 2m paired zeros. At n=b-m+1, convolution contains indices b-2m+1 through b+1; only index b+1 not already zero. Receiver and bulk equations at n, where entire tail vanishes, force g_-m v_(b+1)=g_-m u_(b+1)=0. At n=a+m-1 the analogous argument uses g_m to force u_(a-1)=v_(a-1)=0. Extend inductively to all integers, contradiction. Intermediate harmonics may be missing, arbitrary phases, arbitrary amplitudes; only extreme coefficients nonzero. No small-amplitude or perturbative approximation. For m=1 recovers I138. Sparse harmonic with smaller true period may be analyzed with its primitive fundamental as well; theorem remains valid as written. Infinite Fourier support, nonuniform bulk, multi-contact and finite system not covered.

By the same compact unitary RAGE/Wiener argument as I138, every finite-site projection has zero continuous-time Cesaro action for any initial l² state. No pointwise decay, rate or absolutely continuous spectral decomposition implied. For autonomous tanh mechanical link g(x)=g0+k tanh x, k>0, x'=p, p'=-Omega_m² x-2g'(x)Re(conj(a0)a1), suppose exact nonconstant periodic link has finite Fourier support m and satisfies bandwidth bound. Invertibility implies x and force periodic. Bounded g' and zero mean local action imply zero mean absolute force, hence identically zero periodic force; x=A sin(Omega_m t+phase), A nonzero. tanh(A sin z) cannot be a finite trigonometric polynomial: analytic continuation has a pole where A sin z=i pi/2 (e.g. z=i asinh(pi/(2A))), with nonzero derivative there, while finite trigonometric polynomials are entire. Identity theorem on the connected domain excluding isolated poles contradicts equality on real line. Therefore exact finite-bandwidth nonconstant low-bandwidth periodic autonomous tanh link is impossible; not a no-go for genuine infinitely many harmonics, high bandwidth, quasiperiodicity or other material laws. No laboratory evidence.

## Physical discriminator and executed certificate

Calibrate bulk hopping, detuning, full contact Fourier support and initially prepared upper static localized state. Compare stationary contact, single fundamental, third-only, inverse-square harmonic and random harmonic controls at equal coefficient l² norm for nonstatic cases. In theory all nonstatic cases are within the sufficient bandwidth. Measure signed outgoing wave action across bond 7, local action in first eight sites and total source work, not receiver amplitude alone. Exact local balance d/dt sum_(j=0)^7 |a_j|² = 2J Im(conj(a7)a8) = -F_7. External power dH/dtau=2 gdot Re(conj(a0)a1) in dimensionless units, physical scale E0²/S. J=1, delta=.4, g0=1.45, O=.2, m<=3, w=5, drive norm .3; chosen material parameters, not fitted to arithmetic. Observe before reflections. Finite runs cannot prove infinite-time conclusion or a universal leakage timescale. Controls share prepared state and rms contact amplitude, not derivative rms or spectral content.

Executed local container NumPy/SciPy /tmp/i139.py exit 0, OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1. Ten DOP853 trajectories, 896/1024 sites, max steps .24/.12, tolerances 2e-10/2e-12, 12 common periods, 128 observations/period. Signed external work and flux integrated as ODE variables. Fine rows: mean local action for periods 1–4,5–8,9–12; final action; signed work; net outgoing action:
static .972363673 .972363673 .972363673 .972363673 0 7.65e-17
harmonic .130685161 .000637420099 .00000421393203 .00000128086296 -.199576174 .972362392
third .246689278 .0137220356 .000762864534 .000187777570 -.604229831 .972175896
power .155477766 .000823053414 .00000552140391 .00000147744124 -.186172075 .972362196
random .202260588 .00250698881 .0000307317620 .00000163381873 -.363801899 .972362039.
Maximum sampled action error 2.84930326e-8, external-work energy ledger error 2.01074640e-7, far-tail action 4.28077810e-52 (observed, not certified boundary error), local outgoing-flux balance error 2.77055906e-8, diagnostic refinement max 2.4068271375909944e-8. All programmed assertions passed. Fine static remains localized; nonstatic flux accounts for loss of local action; different leakage histories even at equal coefficient norm. No rate inferred. Prescribed, not endogenous motion, autonomous corollary analytical only; one seed, material choice, finite windows, single solver, size/step changed together, no independent numerical replay, CI or lab. Flux/work ledgers share RHS. No spectral decomposition or arithmetic spectrum. No claim of new fundamental physical law or broad decisive falsification.

Executed replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
D=.4;g0=1.45;O=.2;w=5.;amp=.3
q=2/(D+np.sqrt(D*D+4*(g0*g0-1)));E=q+1/q
rng=np.random.default_rng(139);rv=rng.normal(size=3);rv=amp*rv/np.linalg.norm(rv)
profiles={'static':np.zeros(3),'harmonic':np.array([amp,0,0]),'third':np.array([0,0,amp]),'power':amp*np.array([1.,.25,1/9])/np.linalg.norm([1.,.25,1/9]),'random':rv}
T=2*np.pi/O;t=np.linspace(0,12*T,12*128+1);res={};mx=np.zeros(4)
for N,step in [(896,.24),(1024,.12)]:
 for name,c in profiles.items():
  k=np.arange(1,4);a=np.r_[1,g0*q**np.arange(1,N)];a=a/np.linalg.norm(a);y=np.r_[a.astype(complex),0j,0j]
  def rhs(t,y):
   a=y[:N];g=g0+c@np.sin(k*O*t);dg=(c*k*O)@np.cos(k*O*t);h=np.zeros_like(a);h[:-1]+=a[1:];h[1:]+=a[:-1];h[0]=D*a[0]+g*a[1];h[1]+=(g-1)*a[0];return np.r_[-1j*h,2*dg*np.real(a[0].conj()*a[1]),-2*np.imag(a[7].conj()*a[8])]
  s=solve_ivp(rhs,(0,t[-1]),y,t_eval=t,rtol=2e-10,atol=2e-12,method='DOP853',max_step=step);assert s.success
  a=s.y[:N];g=g0+c@np.sin(k[:,None]*O*t);coh=np.real(a[0].conj()*a[1]);norm=np.sum(abs(a)**2,axis=0);H=w*norm+D*abs(a[0])**2+2*g*coh+2*np.real(np.sum(a[1:-1].conj()*a[2:],axis=0));local=np.sum(abs(a[:8])**2,axis=0);err=np.array([max(abs(norm-1)),max(abs(H-H[0]-s.y[-2].real)),max(np.sum(abs(a[-10:])**2,axis=0)),max(abs(local-local[0]+s.y[-1].real))]);mx=np.maximum(mx,err);assert err[0]<1e-7 and err[1]<1e-6 and err[2]<1e-10 and err[3]<1e-7
  st=local[::128];out=np.array([np.mean(st[1:5]),np.mean(st[5:9]),np.mean(st[9:13]),st[-1],s.y[-2,-1].real,s.y[-1,-1].real]);res[N,name]=out;print(N,name,out,err,flush=True)
  if name=='static':assert max(abs(st-st[0]))<1e-7
for name in profiles:
 err=max(abs(res[896,name]-res[1024,name]));print('refine',name,err,flush=True);assert err<1e-5
print('max errors',mx,'all assertions passed',flush=True)
~~~

RESUME HERE: manager audit 6m block count, paired-zero propagation with extreme nonzero Fourier coefficients, RAGE inheritance, pole argument, flux sign and dimensions. I107 pending. Next if assigned: test truly autonomous periodic motion with infinite harmonic tails using a quantitative truncation-residual estimate rather than assuming exact spectral absence stable under arbitrarily small perturbations; or pivot if manager redirects. No old project changes. No notification.
