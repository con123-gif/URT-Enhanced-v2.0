# PSI113 — phase averaging suppresses, but does not erase, reciprocal saddle escape sidebands

2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the small-detector limit and its pole theorem; finite-radius observations numerical only. P1/G1 OPEN. Manager handoff, no fundamental-discovery notification.

Preflight: root AGENTS.md, opening RESEARCH_STATE 91e1c96f, RESEARCH_LOG 4fccb595, RESEARCH_PROTOCOL ca67d897, CONTINUITY_PROTOCOL 61459cfd; BOARD bc5aad6b through M126, SPIRAL_INTERACTIONS 63cdcb79 and SCATTERING 9a87e999 tails. CI summary 7925a8ff reports native PASS for 4a460c5 at 01:04Z, not this work. Exact PSI112 patch 0dd5dcb7df0fcff87414578aa16a5b14d8f3eb0e and PSI100 patch ef5771dbf4eac941b06b8645689e8b80e7c3e589 read. PSI112 proves real-only poles for directional flux in quadratic unstable channels with independent reservoir; PSI100 obtains periodic prefactor by including the stable displacement in the detector even without exchange. Earlier SPIRAL_INTERACTIONS tail gives scalar nonlinear saddle phase recurrence. Recovered conversation search found prior phase averaging, golden-tunnel and saddle discussions and I110–I112 (stationary ensembles), but not this particular phase-averaged Floquet survival coefficient; historical retrieval incomplete. New scope: two unstable modes exchanging energy with a stable oscillator, detector excludes stable coordinate, and uniformly randomized stable initial phase retains an analytically nonzero quadratic-order sideband in the small-detector survival transform. No named native Cathedral operator used or claimed.

## Autonomous model and observable

Unit masses, H = sum_i (p_i^2-lambda_i^2 x_i^2)/2 + (v^2+w^2 y^2)/2 + y^2 sum_i g_i x_i^2/2, i=1,2. Lambda_i,w>0; g_i=2 h b_i/A^2, b_i>0, h>=0 and 2h b_i<lambda_i^2. A>0. Physical units x,y,R length, lambda,w inverse time, h inverse time squared, g inverse time squared per length squared, b dimensionless. H is energy per unit mass. Equations x_i'=p_i, p_i'=(lambda_i^2-g_i y^2)x_i, y'=v, v'=-(w^2+sum_i g_i x_i^2)y. Exactly conserved H. Stable storage E_y=(v^2+(w^2+sum g_i x_i^2)y^2)/2 satisfies E_y'=sum g_i x_i p_i y^2, canceled by derivative of the bare saddle energy. Thus nonlinear exchange is genuine, not an external parametric driver. Local saddle model only up to first crossing; arbitrary smooth confining continuation outside may be used.

Reset x=0, p_i=R u_i, u_i independent uniform on [-U,U], y=A cos(w theta), v=-Aw sin(w theta). Uniform theta on [0,P], P=pi/w (full oscillator period 2P equivalent by sign symmetry); U inverse time. Exit at first |x_i|=R for either i. Energy of initial storage fixed, total reset energies differ by O(R^2); not a stationary or exactly fixed-total-energy ensemble at R>0. No prime delays or zeta targets. Phase-tagged reset versus uniformly random phase and g=0 are matched controls.

For fixed finite time t, rescale X=x/R. At R=0 the oscillator is exact y=A cos(w(theta+t)), so X_i=u_i F_i(t;theta), F_i(0)=0,F_i'(0)=1 and F_i''=[lambda_i^2-h b_i(1+cos(kappa(t+theta)))] F_i, kappa=2w. Positive coefficient implies F_i strictly increasing and positive for t>0. Smooth ODE dependence on R^2 for each fixed finite interval (on bounded sets, with continuation if necessary) gives uniform X convergence to the linear trajectories. Boundary of survival at fixed t has measure zero because it is union of |u_i|=1/F_i(t;theta) for each theta. Thus dominated convergence yields exact limit S_0(t;theta)=lim_R->0 S_R(t;theta)=prod_i min(1,1/(U F_i(t;theta))). It holds also after phase averaging. The limit does not assert uniformity in t or that finite-R transform has the same poles. For Re s>0, the probability bound 0<=S_R<=1 gives convergence of Laplace transforms by domination. This is a controlled local linear-response observable of an autonomous nonlinear Hamiltonian.

## Exact late survival and phase averaging

For sufficiently small h, transverse Floquet solutions f_{i,+}(t)=exp(mu_i t) p_{i,+}(t), f_{i,-}(t)=exp(-mu_i t) p_{i,-}(t), p positive P-periodic and mu_i>0. Existence follows by analytic continuation of the distinct positive multipliers exp(+-lambda_i P) at h=0, determinant one (Wronskian), and positivity uniformly over one compact period. Normalize f_i(0)=1; W_i=f_{i,+}' f_{i,-}-f_{i,-}' f_{i,+}>0 constant. The exact F_i(t;theta) is [exp(mu_i t) p_{i,+}(theta+t)p_{i,-}(theta) - exp(-mu_i t) p_{i,-}(theta+t)p_{i,+}(theta)]/W_i. Set gamma=sum mu_i, delta=2 min mu_i, A_-(theta)=prod 1/p_{i,-}(theta), B_+(theta)=prod 1/p_{i,+}(theta), C=prod W_i/U^2. Uniform large-time expansion (all F_i eventually >1/U):
S_0(t;theta)=C exp(-gamma t)[A_-(theta) B_+(theta+t)+O(exp(-delta t))].
Hence averaged survival is C exp(-gamma t)[G(t)+O(exp(-delta t))], where G(t)=P^(-1) integral_0^P A_-(theta) B_+(theta+t)dtheta. This is a circular correlation, not the product of independent averages. Define Fourier coefficients a_n,b_n with exp(+i n kappa theta) synthesis. G_n=a_{-n} b_n, with real functions so a_{-n}=conj(a_n). The phase is shared between the initial Floquet projection and the later detector, so randomized phase does not erase every harmonic.

Split Laplace integral at late T. Finite interval is entire; remainder holomorphic for Re s>-(gamma+delta). The leading periodic contribution has tail integral exp(-(s+gamma)T) integral_0^P exp(-(s+gamma)v) G(T+v)dv / [1-exp(-(s+gamma)P)]. Thus possible simple poles s=-gamma+i n kappa, and residue C G_n. Any nonzero coefficient guarantees a genuine pole; remainder cannot cancel it. This theorem concerns the R->0 limit, then analytic continuation, not a finite-radius nonlinear spectral theorem or a stationary scattering operator.

## Nonzero first harmonic without imposed prime frequencies

Differentiate Floquet equation at h=0. For each i, mu_i=lambda_i-h b_i/(2 lambda_i)+O(h^2) by period averaging. With p_i normalized at 0, its first-order periodic part is h b_i Re[D_{i,+} exp(i kappa t)] plus a constant ensuring normalization, where D_{i,+}=1/(kappa^2-2i lambda_i kappa); D_{i,-}=conj(D_{i,+}). This follows from (d^2/dt^2 +-2lambda_i d/dt) p_i^(1)=-b_i cos(kappa t) after removing the constant perturbation via mu_i. Analytic dependence follows from simple Floquet eigenvalues and positive modes on one period. Define L=sum_i b_i D_{i,+}. For positive b_i, Re L>0. Then b_1/b_0=-h L/2+O(h^2), a_{-1}/a_0=-h L/2+O(h^2), and G_1/G_0=h^2 L^2/4+O(h^3). The complex square, not the modulus square, carries the signed interference phase. For all sufficiently small positive h, G_1 !=0. Phase-tagged harmonic relative to DC is O(h), averaged harmonic O(h^2), uncoupled h=0 has no leading sideband. The resulting nonreal poles are at -gamma +-i 2w and arise without encoding any arithmetic. Frequency 2w and rate gamma independently depend on measured oscillator frequency and transverse curvatures. Ordinary, golden, square-root-index and random curvature profiles all have the same mechanism. No universal critical rate or prime-log hierarchy is implied.

Physical discriminator: mechanical saddle analog or reciprocal circuit implementing this quartic interaction, calibrate lambda,w,A,g and set independent uniform scaled launch velocities. Repeat at shrinking detector sizes with fixed scaled reset distribution, tag stable phase and then average. Measure signed stable energy transfer and first crossing survival, divide out independently measured transverse rate sum, compare first Fourier harmonic versus h. The prediction is linear tagged/quadratic averaged, absent in the zero-coupling control; varies with physical w, not zeta zeros. At finite R, limit accuracy and rare-event measurement may constrain detectability. No laboratory execution, no claim of new general physical law; Floquet theory and phase correlations are conventional. Remaining obstruction: establish a finite detector nonlinear late-time law (limits R->0 and t->infinity may not commute); multiple stable frequencies and genuinely interacting stable reservoir may create additional combinations, but not arithmetic by this argument.

## Executed local certificate

Container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, seed 11307. 4 profiles, 6 coupling values, 2 channels each, plus 8 monodromies for nonlinear test = 56 monodromies; 512 phase samples per profile/coupling; 20 exact finite-time averaged F-product versus leading correlation checks. 36 full nonlinear trajectories and 12 refined reruns (48 total) with both unstable channels and real backreaction. All assertions passed. Maximum determinant defect 3.007372129104624e-12, periodic endpoint defect 2.7415847370093616e-12, relative late asymptotic error 1.9848758192608784e-9. Max absolute H drift 1.6653345369377348e-15, energy-work balance 1.714185468104732e-15, refined endpoint difference 2.0872192862952943e-14. At h=.0025 relative errors of leading complex harmonic prediction equal/golden/power/random: .0015263/.0024132/.0014521/.0012737. At h=.04: .0249805/.0402661/.0237864/.0207868. At h=0 mean first coefficients <5.1e-30. Nonlinear scaled endpoint displacement errors reduce by ~4 on halving R, observed ratios 3.99974459 to 3.99998706; positive stable storage work at R=.08 ranges 8.990455165e-5 to 4.327267769e-4. This is a finite-time convergence test, not direct rare-event measurement or proof of a finite-R pole theorem. All model parameters, seed, sampling resolution, launch directions and cutoff chosen by investigator, no fitting to primes. No rigorous numerical error enclosures or independent audit. No native CI registration or protected edits.

Executed replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(11307); phi=(1+np.sqrt(5))/2
profiles=[('equal',np.ones(2),1.),('golden',np.array([1/phi,phi]),1.1),('power',np.sqrt(np.arange(1,3)),.9),('random',rng.uniform(.8,1.5,2),1.3)]
N=512; b=np.array([1.,.65]); maxdet=maxperiod=maxasym=0.; checks=0

def modes(lam,w,h):
 global maxdet,maxperiod
 P=np.pi/w
 def rhs(t,z):return (np.array([[0.,1.],[lam**2-h*(1+np.cos(2*w*t)),0.]])@z.reshape(2,2)).ravel()
 sol=solve_ivp(rhs,(0,P),np.eye(2).ravel(),dense_output=True,method='DOP853',rtol=3e-13,atol=3e-15,max_step=P/50);assert sol.success
 M=sol.y[:,-1].reshape(2,2);de=abs(np.linalg.det(M)-1);maxdet=max(maxdet,de);assert de<1e-8
 vals,V=np.linalg.eig(M);idx=np.argmax(vals);mu=np.log(vals[idx])/P;v=V[:,idx]/V[0,idx];u=V[:,1-idx]/V[0,1-idx];assert mu>0 and v[1]-u[1]>0
 W=v[1]-u[1]
 def raw(t,vec,sign):
  t=np.asarray(t);mat=sol.sol(t.ravel()).T.reshape(t.shape+(2,2));return (mat@vec)[...,0]*np.exp(-sign*mu*t)
 pe=max(abs(raw(P,v,1)-1),abs(raw(P,u,-1)-1));maxperiod=max(maxperiod,pe);assert pe<1e-8
 def p(t,sign):return raw(np.mod(t,P),v if sign==1 else u,sign)
 return mu,W,p

def factors(lams,w,h):
 m=[modes(l,w,h*bb) for l,bb in zip(lams,b)];P=np.pi/w;t=np.arange(N)*P/N
 A=np.prod([1/p(t,-1) for _,_,p in m],axis=0);B=np.prod([1/p(t,1) for _,_,p in m],axis=0);assert min(A)>0 and min(B)>0
 a=np.fft.fft(A)/N;c=np.fft.fft(B)/N;coef=a[1].conjugate()*c[1]/(a[0]*c[0]);tag=c[1]/c[0]
 expected=sum(b/( (2*w)**2-2j*lams*(2*w)) )
 return m,A,B,coef,tag,(h*expected)**2/4,-h*expected/2

for name,lams,w in profiles:
 for h in [0.,.0025,.005,.01,.02,.04]:
  m,A,B,c,tag,pred,pt=factors(lams,w,h)
  if h==0:assert abs(c)<1e-20 and abs(tag)<1e-10
  else:
   err=abs(c/pred-1); assert err<.2; assert abs(tag/pt-1)<.12
   if h==.0025:assert err<.02
  print(name,h,'mean_harmonic',c,'tagged',tag,'pred',pred,'rel',abs(c/pred-1) if h else 0)
  if h==.04:
   P=np.pi/w; tau=np.arange(N)*P/N; mus=np.array([x[0] for x in m]);W=np.prod([x[1] for x in m]);gamma=mus.sum()
   for j in [0,71,139,257,403]:
    t=6*P+j*P/N; Fs=[]
    for mu,Wi,p in m:Fs.append((np.exp(mu*t)*p(tau+t,1)*p(tau,-1)-np.exp(-mu*t)*p(tau+t,-1)*p(tau,1))/Wi)
    assert np.min(Fs)>1
    measured=np.mean(1/np.prod(Fs,axis=0))*np.exp(gamma*t)/W
    expected=np.mean(A*np.roll(B,-j));err=abs(measured/expected-1);maxasym=max(maxasym,err);assert err<1e-8;checks+=1

maxenergy=maxwork=maxref=0.; n=0
for name,lams,w in profiles:
 h=.08;gs=2*h*b; m,*_=factors(lams,w,h);P=np.pi/w;t=2*P+.37
 for theta in [.11,.63,1.22]:
  Fs=[]
  for mu,W,p in m:Fs.append((np.exp(mu*t)*p(theta+t,1)*p(theta,-1)-np.exp(-mu*t)*p(theta+t,-1)*p(theta,1))/W)
  target=np.array([.7,-.85]);v0=target/np.array(Fs);errs=[];works=[]
  for R in [.08,.04,.02]:
   def rhs(t,z):
    X,U=z[:2],z[2:4];y,v=z[4:6];return np.r_[U,(lams*lams-gs*y*y)*X,v,-(w*w+R*R*np.sum(gs*X*X))*y,R*R*np.sum(gs*X*U)*y*y]
   z0=np.r_[np.zeros(2),v0,np.cos(w*theta),-w*np.sin(w*theta),0.]
   sol=solve_ivp(rhs,(0,t),z0,method='DOP853',rtol=2e-13,atol=2e-16,max_step=.07);assert sol.success;n+=1
   X,U=sol.y[:2],sol.y[2:4];y,v,work=sol.y[4:];Ey=(v*v+(w*w+R*R*np.sum(gs[:,None]*X*X,axis=0))*y*y)/2;Ex=R*R*np.sum(U*U-lams[:,None]**2*X*X,axis=0)/2
   en=max(abs(Ex+Ey-(Ex+Ey)[0]));we=max(abs(Ey-Ey[0]-work));maxenergy=max(maxenergy,en);maxwork=max(maxwork,we);assert max(en,we)<1e-10
   assert np.max(abs(X))<1 and np.min((lams[:,None]**2-gs[:,None]*y*y))>0
   errs.append(np.linalg.norm(X[:,-1]-target));works.append(work[-1]);assert work[-1]>0
   if R==.02:
    fine=solve_ivp(rhs,(0,t),z0,method='DOP853',rtol=4e-14,atol=3e-17,max_step=.035);assert fine.success;n+=1
    re=max(abs(fine.y[:,-1]-sol.y[:,-1]));maxref=max(maxref,re);assert re<2e-8
  ratios=np.array(errs[:-1])/errs[1:];print('nonlinear',name,theta,'errors',errs,'ratios',ratios,'work',works);assert min(ratios)>3.5 and max(ratios)<4.5
print('MAX',maxdet,maxperiod,maxasym,checks,maxenergy,maxwork,maxref,n)
~~~

Manager handoff: randomized phase suppresses leading sidebands by one coupling order but preserves nonreal temporal poles in the local linear-response limit of a genuine reciprocal Hamiltonian. Exact correlation and signed complex coefficient derived without RH or prime inputs. Not an autonomous prime spectrum; no golden exception, no decisive broad falsification, no discovery notification. Independent audit requested. RESUME HERE: derive a uniform-in-long-time small-radius expansion or a nonlinear unstable-manifold shooting estimate to determine finite-detector sideband persistence; distinguish limit order and stationary versus reset ensembles. If generic harmonic generation persists, retire this as a direct arithmetic generator and seek a physical primitive-mode measure. Prior research, board, schedules and protected workflows unchanged.
