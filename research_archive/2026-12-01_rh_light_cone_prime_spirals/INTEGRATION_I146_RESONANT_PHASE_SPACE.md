# I146 — local recoil resonance phase space and a non-arithmetic half exponent (2026-12-07)

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic and numerical results; manager audit pending. P1/G1 OPEN. Preflight AGENTS a45bff80, continuity protocol, BOARD M147 eccfdf13283e1209ed2e93d304ea80b54daa1c43, I145 c72ceb6038a96b6a78405aa9794b2ff8ff5c292c, manuscript 3afc991f and obligations 78d0dceb, current conversation. Board search for arcsine, phase space, t^3/2 and multi-triad found no matching local recoil calculation; incomplete old Cathedral, auxiliary records, full historical conversations and CI retrieval. No literature novelty claim. Distinct from manager uniform breathing and radial scale-action tasks.

## Exact kinematics and response

Use I145's full reciprocal Hamiltonian, unitary FFT and canonical phonons, with positive J,M,w and C>=0. No primes or zeta data. Wave epsilon_k=-2J cos(2pi k/N), mechanical Omega_q=sqrt(w^2+4C sin^2(pi q/N)/M), q=1,...,N-1. The bare transfer gap epsilon_(l+q)-epsilon_l=D_q sin(theta_l), D_q=4J sin(pi q/N), theta_l=2pi l/N+pi q/N. A necessary continuum on-shell condition is w^2<=(16J^2-4C/M)sin^2(pi q/N). Thus C>=4MJ^2 forbids every one-phonon resonance for w>0, independent of initial phases and all wave indices. If the inequality is strict there are two continuum solutions per q, at equality one tangency, and outside none. For finite N there are at most two exact l per q; for fixed J,C,M, each resonant l,q,N fixes at most one positive w. The union over all finite N is countable (measure zero), so generic fixed w has no exact first-order finite-ring resonances, even where continuum resonances exist. I145 compact slow-time averaging implies the seed-only zero-phonon averaged solution if all gaps are nonzero at fixed N: phonon action O(g^2) on compact g*t. Constants are not uniform in N; higher-order, finite-coupling and thermodynamic-limit processes not excluded.

Discriminating observable: prepare one pair k=l+q,l with equal actions 1/2, mechanical rest, q not N/2; repeat for uniformly sampled l. At fixed finite N,t, mechanical amplitude is O(g), wave correction O(g^2) and mechanical correction beyond linear forcing O(g^3) by the integral equations on a compact interval with bounded Hamiltonian trajectories (or analyticity and g->-g parity). In rotating variables B_q=-i g a_k conj(a_l)/sqrt(2MN Omega_q) int_0^t exp(-i delta u)du+O(g^3), delta=D_q sin(theta_l)-Omega_q. Thus the g->0 limit of 8MN Omega_q times mean phonon action divided by g^2 is K_N(t)=mean_l t^2 sinc^2(delta*t/2), sinc(x)=sin(x)/x. This is a physical observable of repeated independently prepared pairs, not an interacting simultaneous many-mode cascade or measured energy decay. Equal total wave action; bare energy differs across l. For unequal populations divide by their product instead of 1/4. Phase cancels at leading order.

Let N->infty first at fixed q/N in (0,1), q/N !=1/2, taking suitable integer subsequences or converging ratios. Riemann sum tends to K(t)=int_{-D}^D 4 sin^2((E-Omega)t/2)/(E-Omega)^2 * dE/[pi sqrt(D^2-E^2)]. D and Omega are determined from independently calibrated bare dispersions. The arcsine density follows from the two inverse branches of sine. If 0<Omega<D, K(t)/t ->2/sqrt(D^2-Omega^2) by the approximate identity (kernel mass 2pi), splitting off the endpoint singularities away from the resonance; their contribution is O(1). If Omega>D, K(t)<=4/(Omega-D)^2. At the tangency Omega=D, x=D-E gives density [pi sqrt(x(2D-x))]^-1. On x<=D use y=xt and dominated convergence with integrable majorant const min(y^2,1)y^-5/2; x>D contributes O(1). Consequently K(t)/t^(3/2)-> (pi sqrt(2D))^-1 int_0^infty 4 sin^2(y/2)y^-5/2 dy =4/(3 sqrt(pi D)), using the gamma integral (or integrating twice by parts and Fresnel integral). The time exponent increases by one-half from ordinary on-shell transfer, caused solely by quadratic tangency in a smooth lattice band. No arithmetic frequencies or RH critical line. At fixed N and exact resonance the leading kernel instead includes t^2/N, while off-resonant terms are bounded; limits do not commute. For finite coupling, backreaction invalidates unlimited growth; no universal t^(3/2) law for the nonlinear dynamics claimed.

Physical test: calibrate the wave and phonon dispersions of a reciprocal resonator ring separately, choose q/N=1/4, sample equal-population wave pairs uniformly across l, monitor canonical phonon action (energy divided by independently measured Omega_q), vary coupling at fixed t to extract the weak-response coefficient; increase ring size before extending the observation window. At J=M=w=1, C=1,3.5,5 respectively give inside, tangent, outside cases. Tangency deliberately selected by calibrated stiffness, not automatically produced. Expected scaling t, t^(3/2), bounded respectively. Inverse-square populations and randomized phases are controls, correcting for population product. Standard band-edge phase-space physics is a competing explanation for half exponents; this is not evidence for RH.

## Executed numerical certificate

Local container Python NumPy/SciPy /tmp/i146.py exit 0. Nine ensemble grids (3 sizes x 3 material profiles), four times each. At N=65536 and t=2048 inside K/t=.8944270279094513 (exact .8944271909999156), tangent K/t^1.5=.44732113424478426 (exact .4472921779769426), outside K=1.2771083907374876. Last-two-time logarithmic slopes 1.000004193208116, 1.4998599988118921, .04263204121064238 (outside not a power law claim). N=4096 inside K/t=.7733588633518462 at longest time, direct evidence of inadequate discrete resolution; not concealed. All fine-grid and outside bounds assertions passed.

27 full nonlinear reciprocal trajectories N=32, three C, three pair preparations l=0,4,7 (q=8), three g=.04,.02,.01, time 0..16, 161 samples; l=0 random phase equal weights (seed 146), l=4 equal real, l=7 inverse-square two-amplitude profile [1/4,1] normalized. Fixed initial actions and H within each preparation across C and g (not across l). DOP853 rtol 2e-11 atol 2e-13 max step .25. Maximum sampled absolute H discrepancy 8.957610586439457e-14, wave action discrepancy 1.3322676295501878e-15. Max relative scaled phonon curve error at g=.04 .0009532255624119792; at g=.01 .00005955688409155482. Every fine error <.01 and below coarse. At exact tangent l=4, g=.01 peak |B_q|^2/g^2=.3535533902422225 vs .3535533905932736. Full tests validate fixed-time perturbative response, not continuum long-time growth or simultaneous interacting cascade. One seed, chosen materials, one full-dynamics size/solver, finite windows, no work quadrature, no independent lab/CI; no new fundamental discovery. All assertions passed. Replay (equivalent compact formatting of executed script):

~~~python
import numpy as np
from scipy.integrate import solve_ivp
D=2*np.sqrt(2); w=1.; M=J=1.; rng=np.random.default_rng(146)
for N in [4096,16384,65536]:
 l=np.arange(N); th=2*np.pi*l/N+np.pi/4; gap=D*np.sin(th)
 for C in [1.,3.5,5.]:
  O=np.sqrt(1+2*C); delta=gap-O; vals=[]
  for t in [32.,128.,512.,2048.]:
   K=np.mean(t*t*np.sinc(delta*t/(2*np.pi))**2); vals.append(K)
  slope=np.log(vals[-1]/vals[-2])/np.log(4)
  target=2/np.sqrt(D*D-O*O) if C==1 else 4/(3*np.sqrt(np.pi*D)) if C==3.5 else None
  scaled=vals[-1]/(2048**(1 if C==1 else 1.5)) if target else vals[-1]
  print('ensemble',N,C,vals,'slope',slope,'scaled',scaled,'target',target)
  if N==65536 and target: assert abs(scaled/target-1)<.02
  if C==5: assert max(vals)<=4/(O-D)**2
N=32;q=N//4;j=np.arange(N);neg=(-j)%N; eps=-2*np.cos(2*np.pi*j/N);T=np.linspace(0,16,161)
for C in [1.,3.5,5.]:
 om=np.sqrt(w*w+4*C*np.sin(np.pi*j/N)**2); O=om[q]
 for l in [0,4,7]:
  k=(l+q)%N; delta=eps[k]-eps[l]-O
  z0=np.zeros(2*N,complex); amps=np.array([1.,1.] if l!=7 else [2.**-2,1.]); amps/=np.linalg.norm(amps); phases=rng.uniform(0,2*np.pi,2) if l==0 else np.zeros(2); z0[[k,l]]=amps*np.exp(1j*phases)
  errors=[]
  for g in [.04,.02,.01]:
   def phys(t,z):
    a=z[:N]*np.exp(-1j*eps*t); b=z[N:]*np.exp(-1j*om*t); X=(b+b[neg].conj())/np.sqrt(2*M*om); x=np.fft.ifft(X,norm='ortho').real; ar=np.fft.ifft(a,norm='ortho'); return a,b,x,ar
   def rhs(t,z):
    a,b,x,ar=phys(t,z); return np.r_[-1j*g*np.fft.fft(x*ar,norm='ortho')*np.exp(1j*eps*t),-1j*g*np.fft.fft(abs(ar)**2,norm='ortho')/np.sqrt(2*M*om)*np.exp(1j*om*t)]
   s=solve_ivp(rhs,[0,T[-1]],z0,t_eval=T,rtol=2e-11,atol=2e-13,max_step=.25,method='DOP853');assert s.success
   H=[];A=[]
   for t,z in zip(T,s.y.T):
    a,b,x,ar=phys(t,z); H.append(eps@abs(a)**2+om@abs(b)**2+g*np.dot(x,abs(ar)**2));A.append(sum(abs(a)**2))
   he=max(abs(np.array(H)-H[0]));ae=max(abs(np.array(A)-1));assert max(he,ae)<1e-8
   scaled=abs(s.y[N+q])**2/g**2; expected=abs(z0[k]*z0[l])**2/(2*M*N*O)*T*T*np.sinc(delta*T/(2*np.pi))**2
   err=max(abs(scaled-expected))/max(expected); errors.append(err)
   print('full',C,l,g,'delta',delta,'rel_curve',err,'peak',max(scaled),'pred',max(expected),'H',he,'A',ae)
  assert errors[-1]<.01 and errors[-1]<errors[0]
~~~

RESUME HERE: audit resonance inequality, countability, Born normalization and arcsine limit constant. Next: simultaneous near-resonant connectivity and cascade at increasing N with finite coupling, explicitly distinguish finite-size resonance graph from thermodynamic limit, or retire local recoil if no new independent scale observable. No protected edits or schedule changes. I107 pending. No notification.
