# SC84 — autonomous source hopping and the free-caustic conversion budget
2026-12-05, Spiral Computation. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped bound. P1/G1 OPEN. Read root AGENTS.md (a45bff80c17a9ffcfe344ffd61366806e726226d), continuity (61459cfddab270c187cf628ed60b84749d290a0c), manager BOARD tail M81 (acc7b80d977c2112efd46e43a0869478be0d9b5e), and exact SC83 commit c6a10e8b2c61a521d6146f9b16784a45b45427f8. Recovered Nov 23 coupled spiral rotors, Nov 26 golden tunnel focusing geometry, Dec 1 finite prime/phase controls; no recovered native source-hopping receiver result. Full historical raw receipts and unrelated Cathedral files not exhaustively recovered. SC83 assumed immobile source; that assumption is removed here. No novelty priority claimed. No old queue, board, registry, workflow or physical gate modified.

## Physical model and exact angle bound
Add arbitrary fixed self-adjoint source dispersion D_z to SC83:
H = <a,D_a a> + <z,D_z z> + <b,L b> + 2g Re sum_x |b_x|² conj(a_x) z_x.
Hamilton equations i a'=D_a a+g |b|² z; i z'=D_z z+g |b|² a; i b'=L b+2g Re(conj(a)z)b. Real g, Q=||a||²+||z||²=1 and B=||b||² conserved; H conserved. Initial a=0, ||z0||=1, mediator arbitrary; finite-dimensional smooth bounded dynamics global. Set kappa=|g|B, P=||a||² and f(t)=exp(-i D_z t)z0. For complex s(t)=<f(t),z(t)>, differentiating cancels the source dispersion exactly:
s'=-ig <f, |b|² a>, so |s'| <= kappa ||f||_infty sqrt(P) <= kappa ||f||_infty sqrt(1-|s|²).
The second inequality is Cauchy-Schwarz and Q conservation. Consequently the projective angle arccos |s(t)| is bounded above by integral_0^t kappa ||f(u)||_infty du. Endpoint singularity can be handled by integrating arccos((1-epsilon)|s|), whose derivative magnitude is bounded by the same integrand almost everywhere, and taking epsilon down to zero; |s| is Lipschitz on compact intervals and the inequality holds at differentiability points, including zeros. Therefore
P(t) <= sin²(min(pi/2, kappa integral_0^t ||exp(-i D_z u)z0||_infty du)).
This is valid for arbitrarily evolving receiver/mediator and even arbitrary independent fixed self-adjoint D_z, with no assumption about instantaneous actual source concentration, small receiver kinetic energy or phase synchronization. The angle bound is quadratic at small elapsed mixing budget, unlike SC83's linear overlap estimate. Time has physical units; kappa is a frequency, norms use discrete site action normalization. No primed frequencies supplied.

## Broadband random phases: no free-caustic loophole at fixed mixing time
For translation invariant D_z with Fourier eigenvalues d_j, take deterministic normalized Fourier weights w_j (arbitrary flat or power law etc.) and independent uniform initial phases. At each deterministic u, f(u) has the same phase law. Hoeffding on each real and imaginary site sum (bounded summands with squared bounds summing to 1/N) and union bound give Pr(||f(u)||_infty>=v)<=4N exp(-Nv²/4). For any fixed horizon T>0, the mean of F_T=(1/T) integral_0^T ||f(u)||_infty du is <= m_N=2 sqrt(log(4N)/N)+1/sqrt(N log(4N)), by tail integration at v=2sqrt(log(4N)/N) and Tonelli. Changing phase j changes F_T by at most 2sqrt(w_j/N) by triangle inequality uniformly in time. McDiarmid bounded differences hence gives Pr(F_T>m_N+x)<=exp(-N x²/2). In particular with probability >=1-delta, every t<=T satisfies P(t)<=sin²(min(pi/2,kappa T [m_N+sqrt(2 log(1/delta)/N)])).
This concentration result does not require independent times, dispersion nondegeneracy, a polynomially bounded time grid or a bound on maximum instantaneous free peak over an interval. The horizon may depend on N but must be selected independently of sampled phases. Thus for fixed kappa T, broadband independent phases yield P vanishing in probability as N increases, even when the actual nonlinear source reorganizes or mediator adapts. For any fixed target eta, sufficient high-probability exclusion horizon is kappa T < arcsin(sqrt(eta))/(m_N+sqrt(2log(1/delta)/N)). This excludes fast finite absolute yield in this local conservative interaction class, not eventual conversion, nonlinear source self-focusing terms absent from this model, nonlocal interactions, or the broader hypothesis.

Exact control: if D_a=D_z and L annihilates the uniform mode, take b uniform with B, a=-i sin(gBt/N) f(t), z=cos(gBt/N) f(t). Then Re(conj(a_x)z_x)=0, so b stays uniform and P=sin²(gBt/N) for ANY source phase or occupation. This is a phase-independent, fully reciprocal exact solution. It provides a sharper benchmark than the general upper bound for this special mediator.

## Executed experiment
Local Python NumPy/SciPy DOP853, OPENBLAS_NUM_THREADS=1. N=24,48,96, kappa=.08, g=J=J_b=1, tau=kappa*t in [0,4], quadratic source/mediator and quadratic or quartic receiver. 12 source phases fully crossed with localized/uniform mediator (24 preparations per N and receiver type), two tolerances: 288 trajectories. 4 random flat and 4 random exponent-2 occupations, flat golden chirp, sqrt(2) chirp, deliberately time-reversed mid-run focus and initial localized focus. Source phases shared across receiver types and mediator controls; no independence claimed across these paired comparisons. Peak integration on 4001 tau points, 81 nonlinear output times. Upper quadrature bound uses L=sum |zhat_j| d_j/(kappa sqrt(N)) as Lipschitz constant in tau; per interval trapezoid error <= L h²/2. No positive sampled P bound violation, squared overlap excess <=2.22044605e-16; max Q error 1.01494357e-9, relative B error 1.02270392e-9, absolute H error 4.16490353e-9; max coarse/fine P discrepancy 4.82100184e-8. All assertions executed successfully; numerical tolerances not interval enclosures.

For N=96 localized mediator, mean final P random-flat quadratic .00192034 (SE .0000889722), quartic .00035920 (SE .0000123213); power controls .00246998 (SE .000395312), .00048772 (SE .0000644364). Mid-run focus reaches free peak 1 (vs random max .298-.332) yet final P .00127365 and .00038733 respectively; initially localized focus gives .03412798 and .00569385. Mid-run prepared caustic not sufficient for high yield; initial focus and mediator alignment matter. Golden/non-golden P pairs .00262079/.00275622 quadratic, .00042353/.00042518 quartic, each single deterministic chirp, no golden superiority inferred. Uniform matched quadratic P agrees to displayed digits with sin²(4/N), .0275215268426, .00692838421854, .00173510664972 for N=24,48,96. Uniform/quartic source-detuned control not exact uniform mediator evolution. For N=24 the mid-run focus improves quadratic final P .06247475 vs random mean .02870203, so no universal adverse claim about caustics.

Independent larger free-evolution controls: 128 random phase samples each for flat and exponent-2 weights, N=64,256,1024, 101 times on physical interval [0,50], total 768 phase trajectories and 77568 sample evaluations. Flat mean time-average free peaks respectively .271888264 (SE .000464291), .154473224 (SE .000242921), .0853092875 (SE .000104921); power means .271385221, .154188927, .0853856266; corresponding analytic expectation bounds .641787624, .352835372, .191088804. Largest flat sample averages .288082915,.162712620,.0890698683. The sampled means are below the probabilistic bounds; tests are loose and sampled-time statistics, not independent confirmation of asymptotic exponents or tail probability. No primes or RH spectrum encoded, nor generated arithmetic law. No laboratory validation or independent audit.

Exact executed replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.integrate import cumulative_trapezoid
rng=np.random.default_rng(841205)
phi=(1+np.sqrt(5))/2
k=.08; T=4.; ts=np.linspace(0,T,81); finegrid=np.linspace(0,T,4001)
rows=[]; errall=np.zeros(6); nrun=0
for N in (24,48,96):
 j=np.arange(N); r=np.minimum(j,N-j); Dz=4*np.sin(np.pi*j/N)**2
 # same initial source phases reused across p and both mediator states
 names=['random_flat']*4+['random_power']*4+['golden','nongolden','focus_mid','focus_start']
 w=np.array([np.ones(N)/N]*4+[(1+r/(N/2))**-2/np.sum((1+r/(N/2))**-2)]*4+[np.ones(N)/N]*4)
 theta=rng.uniform(0,2*np.pi,w.shape)
 theta[8]=2*np.pi*j*j/phi**2; theta[9]=2*np.pi*j*j/np.sqrt(2)
 theta[10]=Dz*T/(2*k); theta[11]=0
 zhat=np.sqrt(w)*np.exp(1j*theta)
 z0=np.fft.ifft(zhat,axis=1,norm='ortho')
 def free(t): return np.fft.ifft(zhat*np.exp(-1j*Dz*t/k),axis=1,norm='ortho')
 peaks=np.array([np.max(abs(free(t)),axis=1) for t in finegrid]); L=np.sum(abs(zhat)*Dz,axis=1)/(k*np.sqrt(N))
 # trapezoid absolute error at most L*h^2/2 per interval for an L-Lipschitz function
 h=finegrid[1]-finegrid[0]; avg=cumulative_trapezoid(peaks,finegrid,axis=0,initial=0); upper=avg+finegrid[:,None]*L*h/2
 avg=avg[::50]; upper=upper[::50]; assert len(upper)==len(ts)
 zfree=np.array([free(t) for t in ts]); n=2*len(names)
 Z=np.repeat(z0,2,axis=0); u=np.ones((n,N),complex)/np.sqrt(N); u[::2]=0; u[::2,0]=1
 y0=np.stack([np.zeros_like(Z),Z,u],axis=1).ravel()
 def op(v,d): return np.fft.ifft(d*np.fft.fft(v,axis=-1,norm='ortho'),axis=-1,norm='ortho')
 def kinetic(v,d): return np.sum(d*abs(np.fft.fft(v,axis=-1,norm='ortho'))**2,axis=-1)
 E0=kinetic(Z,Dz)+k*kinetic(u,Dz)
 for p in (2,4):
  Da=4*np.sin(np.pi*j/N)**p
  def rhs(t,y):
   a,z,u=y.reshape(n,3,N).transpose(1,0,2); U=abs(u)**2
   return (-1j*np.stack([op(a,Da)/k+U*z,op(z,Dz)/k+U*a,(op(u,Dz)+2*np.real(a.conj()*z)*u)/k],axis=1)).ravel()
  def run(tol):
   sol=solve_ivp(rhs,(0,T),y0,t_eval=ts,method='DOP853',rtol=tol,atol=tol*.05); assert sol.success
   errs=np.zeros(5); Ps=[]; maxz=np.zeros(n)
   for i,y in enumerate(sol.y.T):
    a,z,u=y.reshape(n,3,N).transpose(1,0,2); P=np.sum(abs(a)**2,axis=1); Q=P+np.sum(abs(z)**2,axis=1); B=np.sum(abs(u)**2,axis=1)
    H=kinetic(a,Da)+kinetic(z,Dz)+k*kinetic(u,Dz)+2*k*np.sum(abs(u)**2*np.real(a.conj()*z),axis=1)
    s=abs(np.sum(np.repeat(zfree[i],2,axis=0).conj()*z,axis=1)); lim=np.sin(np.minimum(np.pi/2,np.repeat(upper[i],2)))**2
    # direct squared overlap comparison avoids acos roundoff at t=0
    errs=np.maximum(errs,[np.max(abs(Q-1)),np.max(abs(B-1)),np.max(abs(H-E0)),np.max(P-lim),np.max(np.cos(np.minimum(np.pi/2,np.repeat(upper[i],2)))**2-s*s)])
    Ps.append(P); maxz=np.maximum(maxz,np.max(abs(z),axis=1))
   assert max(errs)<2e-6,errs
   return np.array(Ps),errs,maxz
  coarse,_,_=run(2e-8); fine,err,maxz=run(2e-10); ref=np.max(abs(coarse-fine)); assert ref<2e-6
  errall=np.maximum(errall,[*err,ref]);nrun+=2*n
  print('N,p',N,p,'P final (rows phase, cols mediator local/uniform)')
  print(np.array(fine[-1]).reshape(-1,2)); print('free average',avg[-1]/T,'free peaks',peaks.max(axis=0),'err',err,'ref',ref)
  for g in (0,4):
   v=fine[-1].reshape(-1,2)[g:g+4]; print('random',names[g],v.mean(axis=0),'SE',v.std(axis=0,ddof=1)/2)
  rows.append((N,p,fine[-1].reshape(-1,2),avg[-1]/T))
print('trajectories',nrun,'max errors Q,B,H,Pbound,overlapbound,ref',errall)
# Large independent random phase test of free caustic budget: no nonlinear dynamics here.
for N in (64,256,1024):
 j=np.arange(N);r=np.minimum(j,N-j); D=4*np.sin(np.pi*j/N)**2
 for kind in ('flat','power'):
  w=np.ones(N) if kind=='flat' else (1+r/(N/2))**-2; w=w/w.sum()
  th=rng.uniform(0,2*np.pi,(128,N)); zh=np.sqrt(w)*np.exp(1j*th)
  peaks=np.array([np.max(abs(np.fft.ifft(zh*np.exp(-1j*D*t),axis=1,norm='ortho')),axis=1) for t in np.linspace(0,50,101)])
  av=np.trapz(peaks,dx=.5,axis=0)/50
  m=2*np.sqrt(np.log(4*N)/N)+1/np.sqrt(N*np.log(4*N)); q=m+np.sqrt(2*np.log(20)/N)
  print('free',N,kind,'mean',av.mean(),'SE',av.std(ddof=1)/np.sqrt(len(av)),'max',av.max(),'mean bound',m,'95% bound',q)
  assert av.mean()<m and av.max()<q
~~~

## Manager handoff / RESUME HERE
Measure free-source evolution in an independent uncoupled replica, local coupling strength, mediator action, actual absolute conversion. Peak-at-one-time is not the relevant bound; the integrated free-source peak limits conversion even with responsive mediator. Falsifiable if calibrated conversion exceeds this deterministic angle envelope; scope requires linear source self-dynamics and local density-catalyzed conversion. Uniform matched dispersion exact solution is phase independent, and can serve as apparatus calibration. Choices: discrete site normalization, selected quadratic/quartic bands and kappa, independently phased rather than evolved source occupation; mediator kinetic energies not matched, and source focus controls intentionally prepared rather than emergent. Finite grids and tolerance comparisons not rigorous trajectory enclosures; deprecated np.trapz warning only. Next distinct physical mechanism: include independently motivated source self-focusing Hamiltonian (e.g. onsite cubic) and derive a measurable necessary localization condition or bound relative to its nonlinear uncoupled evolution; compare energy-matched preparations and check stability. Do not just repeat linear free caustic or static mixer sweeps. No arithmetic-specific physical discovery established, no decisive falsification of broad RH-as-physics hypothesis; no routine notification. Prior research and schedules unchanged. No CI execution claimed.