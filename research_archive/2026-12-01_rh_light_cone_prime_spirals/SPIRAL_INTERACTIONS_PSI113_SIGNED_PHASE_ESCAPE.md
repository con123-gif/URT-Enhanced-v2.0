# PSI113 — uniform phase preparation retains nonreal escape sidebands, unless signed couplings cancel
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact local Hamiltonian, leading survival asymptotic and scoped pole statement. P1/G1 OPEN. Manager handoff; no fundamental discovery notification.

Preflight: root AGENTS, CONTINUITY_PROTOCOL, RESEARCH_STATE and RESEARCH_PROTOCOL read (opening portions for longer files), RESEARCH_LOG tail 4fccb595, BOARD 264186f3 through M125, SPIRAL_INTERACTIONS tail through PSI21, exact PSI112 patch 0dd5dcb7df0fcff87414578aa16a5b14d8f3eb0e and PSI100 patch ef5771dbf4eac941b06b8645689e8b80e7c3e589 read. Recovered conversation search identified PSI21 (transverse Floquet recurrence), PSI100 (stable but separable detector modulation), PSI112 (directional reset flux, real-only poles), I110/I112 (near-separatrix delays), C103/C104 (angular escape), AS63/64 (saddle delay); not exhaustive full transcripts or raw receipts. No matching signed common-phase survival theorem found in retrieved material. M125 assigns this lane many-channel escape. New here: genuine nonlinear reciprocal stable-action exchange, detector excludes stable coordinate, uniform initial phase, exact leading nonreal pole family and signed cancellation at fixed decay exponent. No literature novelty claim, no native Cathedral operator or old gate edits, no current CI validation claimed.

## Physical model
Canonical saddle quadratures x_j,p_j (both with units sqrt(action)), one stable oscillator angle theta and action I>0. D_j=x_j p_j. Local autonomous Hamiltonian
H = omega I + sum_j (lambda_j+g_j cos(theta)+eta_j I) D_j.
omega,lambda,g have units inverse time; eta inverse time/action. Dimensionless simulation uses a fixed reference action and time unit. The uncoupled saddle quadratures are a linear canonical transform of physical displacement and momentum, and I,theta are usual oscillator action-angle coordinates away from the origin. The interaction is an engineered phase- and action-dependent saddle stiffness in canonical coordinates, not derived from a particular material. H is local, not claimed bounded below globally; only the first outward quadrature crossing is observed. Unlike independent quadratic modes, stable oscillator action changes and its phase speed has reciprocal D-dependent backreaction. The model is integrable, not generic chaos. No arithmetic frequency input.

Prepare x_j independently uniform on [0,1] (in chosen quadrature units), p_j=d>0, I=I0, theta uniform on [0,2pi). This reset ensemble is not fixed total energy or equilibrium microcanonical flux. Detector triggers when any x_j=1. Let G=sum g_j D_j, h=sum eta_j D_j, Omega=omega+h, b_j=lambda_j+eta_j I0. Assume eta>=0, omega>0, I0>2d sum|g|/omega, and a_j=lambda_j-|g_j|+eta_j(I0-2d sum|g|/omega)>0. From Hamilton's equations,
x'_j=(lambda_j+g_j cos theta+eta_j I)x_j, p'_j=-(same)p_j,
I'=G sin theta, theta'=Omega, D'_j=0.
Hence H conserved; energy of bare stable oscillator changes by omega*(I-I0), balanced exactly by other terms of H (including interaction). This is energy exchange, not necessarily separately positive channel energies. The bare oscillator energy stays positive in the stated parameter domain. Exact solution:
theta(t)=theta0+Omega t,
I(t)=I0+G/Omega*(cos theta0-cos(theta(t))),
L_j(t)=log(x_j(t)/x_j(0)) = b_j t + eta_j G/Omega cos(theta0)t + (g_j-eta_j G/Omega)/Omega [sin(theta(t))-sin(theta0)],
p_j(t)=p_j(0)exp(-L_j(t)).
All x increase with rate >=a_j, hence first-crossing survival equals the endpoint rectangular inequalities, not a sampled occupancy approximation.

## Leading survival and signed spectrum
Put alpha=min a_j>0, Lambda=sum b_j, A=sum g_j/omega. Any survivor has x_j(0)<=exp(-a_j t), hence D_j<=d exp(-a_j t). On that entire shrinking initial box, uniformly in phase,
L_j=b_j t+(g_j/omega)[sin(theta0+omega t)-sin(theta0)]+O((1+t)e^(-alpha t)).
Explicit bound E_j(t)=eta_j G_b t/omega + 2|g_j|h_b/omega^2 + |g_j|h_b t/omega + 2eta_j G_b/omega^2, where G_b=sum |g_j| d exp(-a_j t), h_b=sum eta_j d exp(-a_j t). Follows from |1/Omega-1/omega|<=h_b/omega^2 and Lipschitz sine. For fixed theta0, the survival set lies between rectangles with edges exp(-b_j t-(g_j/omega)DeltaSin +/- E_j), DeltaSin=sin(theta0+omega t)-sin(theta0). For the inner rectangle, for all sufficiently late t these edges lie inside the shrinking box since b_j>=a_j and if equality holds the corresponding g_j=0 and the inner edge<=exp(-a_j t). Thus the bound applies also to the inner rectangle, whose points have x_j(t)<=1. Boundary measure zero is not needed for sandwich asymptotic (strict inequalities can be used for lower bound).
The conditional volume is exp(-Lambda t-A DeltaSin)[1+O((1+t)e^(-alpha t))] uniformly in phase. Average over uniform phase using DeltaSin=2sin(omega t/2)cos(theta0+omega t/2). Exact leading law:
S(t)=exp(-Lambda t) I_0^{Bessel}(2A sin(omega t/2))+O((1+t)exp(-(Lambda+alpha)t)).
Here I_0^{Bessel} is the modified Bessel function, distinct from initial action I0. Uniform randomization of initial phase does NOT generally eliminate temporal oscillation, because initial and final phase are correlated by the autonomous flow. The oscillatory factor is periodic with frequency omega. Fourier series is sum_{k in Z} c_k exp(i k omega t), c_k=(-1)^k I_k^{Bessel}(A)^2: multiply the absolutely convergent Fourier expansions of exp(-A sin(theta+omega t)) and exp(+A sin theta) and integrate theta. Equivalently follows from the Bessel addition identity. Coefficients are absolutely summable (factorial decay for fixed A). For A!=0 every c_k is nonzero by the positive series for I_k(|A|); for A=0 all except c_0 vanish. This is signed cancellation of a measured ensemble survival sideband even though individual channels remain modulated and exchange energy for generic D. It is not cancellation of arithmetic prime phases.

For the causal residence survival transform integral_0^infty e^(-st) S(t) dt, the remainder is holomorphic on Re s>-(Lambda+alpha), by the derived absolute bound, and the leading series continues there as sum_k c_k/(s+Lambda-i k omega), normally convergent off its discrete poles. Thus all the stated leading-line poles are genuine for A!=0, with the stated residues, and only the real pole at -Lambda persists in that strip for A=0. No assertion about deeper poles. This proves existence of nonreal temporal poles despite reciprocal energy exchange, uniform initial phase, and no stable coordinate in the detector, contrasting PSI112's real-only poles in its linear reset-flux model. No inference of zeta modes: the pole spacing is a single independently adjustable omega and the decay rate Lambda varies with material parameters and initial action, not universally 1/2. The signed balanced control g=(g,-g) and same lambda/eta/I0/omega as ordinary control removes leading sidebands without eliminating nonlinear exchange. The convergence proof is analytic, not inferred from finite FFT or simulation.

Physical test: an engineered Hamiltonian analog with calibrated quadrature-dependent gain/loss-free saddle flow, reciprocal modulation by an internal oscillator, action-dependent frequency, and phase-scrambled repeated resets. Measure both quadratures, stable action, phase, first passage, and work/energy balance. At fixed rates, reverse one coupling sign and balance the sum; normalized survival e^(Lambda t)S(t) should lose leading sidebands while individual quadratures and action exchange remain active. Independently change omega to distinguish harmonic pole spacing from any arithmetic spectrum. Actual device realization of the momentum-dependent interaction, bounded Hamiltonian extension, dissipation and nonideal reset distributions remain untested. This is a conditional mechanical/analog prediction, not laboratory physics or a fundamental law.

## Executed local certificate
Container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, seed 11307, six profiles: ordinary, golden, generic index-power, random, signed-balanced, uncoupled. 18 direct DOP853 trajectories compared to closed form, 30 scrambled Sobol integration cases (2^18 points per profile reused across 5 times; exact solution endpoint inequality, rare-event box analytically bounded), six 4096-point periodic FFT comparisons to analytic coefficients. All programmed assertions passed. Max direct state discrepancy 7.105427357601002e-15, max absolute H drift 6.661338147750939e-16, max D drift 5.204170427930421e-18, max net oscillator/other energy balance 6.916701640689166e-16, max Fourier coefficient error 6.661338147750939e-16. Largest relative normalized-survival discrepancy .0005127017047794613 (power t=4); t>=8 max .0002263326005684796 (balanced t=8). QMC discrepancy includes integration error and finite-time correction; no rigorous QMC error enclosure, no rare-event direct observation or FFT of raw trajectory spectrum. Uncoupled normalization equals 1 within roundoff. Ordinary Lambda=2.4, omega=1.1, A=.4727272727, first residues c0=1.11651542,c1=-.0590625875,c2=.000809842507,c3=-.00000498076574. Balanced Lambda=2.4, omega=1.1, A=0, coefficients 1,0,0,0; golden Lambda=1.81803398875, omega=1.61803398875, A=.19862232585, c1=-.00996038073; power Lambda=3.61701149595, omega=1.3,A=.39296672359,c1=-.0401203038; random Lambda=3.37432575012,omega=1.27,A=.37539962578,c1=-.0364908302. At t=8 normalized survival ordinary 1.21287308823 vs predicted 1.21283432137; balanced 1.00022633260 vs 1; golden 1.00130398576 vs 1.00139228902. Golden has no distinctive behavior. Model, rates, actions, detector, distributions, seed and controls investigator-selected, not fit to arithmetic. Independent audit and laboratory validation pending.

Executed replay (same code, comments/printing compressed):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import iv
from scipy.stats import qmc
rng=np.random.default_rng(11307)
phi=(1+np.sqrt(5))/2
profiles=[('ordinary',np.array([.9,1.3]),np.array([.30,.22]),1.1),('golden',np.array([1/phi,1.]),np.array([.30,.22])/phi,phi),('power',.8*np.sqrt(np.arange(1,4)),.3/np.arange(1,4)**1.2,1.3),('random',rng.uniform(.8,1.4,3),rng.uniform(-.1,.3,3),1.27),('balanced',np.array([.9,1.3]),np.array([.30,-.30]),1.1),('uncoupled',np.array([.9,1.3]),np.zeros(2),1.1)]
I0=1.; d=.1
maxode=maxH=maxD=maxwork=maxfour=0.; count=0; rows=[]
for name,lam,g,w in profiles:
 n=len(lam); eta=np.linspace(.08,.12,n) if name!='uncoupled' else np.zeros(n); b=lam+eta*I0
 Gmax=d*sum(abs(g)); amin=lam-abs(g)+eta*(I0-2*Gmax/w); assert min(amin)>0 and I0>2*Gmax/w
 A=g.sum()/w
 def exact(x,theta,t):
  D=d*x; G=D@g; Om=w+D@eta
  phase=theta+Om*t
  ds=np.sin(phase)-np.sin(theta)
  I=I0+G/Om*(np.cos(theta)-np.cos(phase))
  L=b*t+G[...,None]/Om[...,None]*np.cos(theta)[...,None]*eta*t+(g-G[...,None]/Om[...,None]*eta)/Om[...,None]*ds[...,None]
  return L,I,phase
 for j in range(3):
  x0=rng.uniform(.015,.08,n);theta0=rng.uniform(0,2*np.pi);p0=np.full(n,d)
  def f(t,z):
   x,p=z[:n],z[n:2*n];I,th=z[-2:];D=x*p;rate=lam+g*np.cos(th)+eta*I
   return np.r_[rate*x,-rate*p,(g@D)*np.sin(th),w+eta@D]
  sol=solve_ivp(f,[0,1.3],np.r_[x0,p0,I0,theta0],rtol=2e-12,atol=2e-14,method='DOP853',max_step=.06);assert sol.success
  x,p=sol.y[:n],sol.y[n:2*n];I,th=sol.y[-2:];D=x*p
  H=w*I+np.sum((lam[:,None]+g[:,None]*np.cos(th)+eta[:,None]*I)*D,axis=0)
  L,ie,the=exact(x0,np.array(theta0),sol.t[-1]);xe=x0*np.exp(L);pe=p0*np.exp(-L)
  err=max(np.max(abs(x[:,-1]-xe)),np.max(abs(p[:,-1]-pe)),abs(I[-1]-ie),abs(th[-1]-the)); hd=max(abs(H-H[0])); dd=np.max(abs(D-D[:,0,None])); work=abs(w*(I[-1]-I0)+((H[-1]-w*I[-1])-(H[0]-w*I0)))
  assert max(err,hd,dd,work)<1e-9
  maxode=max(maxode,err);maxH=max(maxH,hd);maxD=max(maxD,dd);maxwork=max(maxwork,work);count+=1
 U=qmc.Sobol(n+1,scramble=True,seed=113).random_base2(18);theta=2*np.pi*U[:,-1]
 for t in [4.,6.,8.,10.,12.]:
  Dbound=d*np.exp(-amin*t); Gbound=abs(g)@Dbound; hbound=eta@Dbound
  E=eta*Gbound/w*t+2*abs(g)*hbound/w**2+abs(g)*hbound*t/w+2*eta*Gbound/w**2
  B=np.minimum(np.exp(-amin*t),np.exp(-b*t+2*abs(g)/w+E)); x=U[:,:n]*B
  L,_,_=exact(x,theta,t)
  hit=np.all(np.log(x)+L<0,axis=1)
  norm=hit.mean()*np.prod(B*np.exp(b*t));pred=iv(0,2*A*np.sin(w*t/2));rel=abs(norm/pred-1)
  assert rel<.04
  rows.append((name,t,norm,pred,rel))
  print(name,t,'scaled survival',norm,'limit',pred,'relative',rel,flush=True)
 phases=2*np.pi*np.arange(4096)/4096
 F=iv(0,2*A*np.sin(phases/2)); coeff=np.fft.fft(F)/len(F)
 expect=(-1.)**np.arange(9)*iv(np.arange(9),A)**2
 fe=max(abs(coeff[:9]-expect)); assert fe<1e-12; maxfour=max(maxfour,fe)
 print('lines',name,'Lambda',sum(b),'omega',w,'A',A,'coefficients',expect[:4],flush=True)
print('MAX',count,maxode,maxH,maxD,maxwork,maxfour,'late relative',max(r[-1] for r in rows if r[1]>=8), 'all relative',max(r[-1] for r in rows))
~~~

Manager handoff: scoped exact nonreal pole and signed-cancellation mechanism, not an arithmetic discovery. No evidence of autonomous prime-log or zeta spectral statistics. In this preparation, phase averaging alone cannot eliminate coherent temporal sidebands; balanced signed couplings can. Audit the shrinking-box inclusion and pole continuation. RESUME HERE: replace the exactly prepared single stable action by a continuous distribution of actions with genuinely action-dependent internal frequencies (nonlinear bare stable oscillator), and derive whether dephasing turns the isolated leading poles into bands/branch singularities or selects isolated frequencies; ensure independent action/energy preparation controls. No further generic parameter sweeps. No old archive, workflow, board, registry, gates or schedule changes.