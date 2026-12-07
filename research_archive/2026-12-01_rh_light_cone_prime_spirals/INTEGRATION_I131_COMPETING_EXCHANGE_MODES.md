# I131 — competing conservative exchange modes despite common mean phase rate (2026-12-07)

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic statements, pending manager audit; P1/G1 OPEN. Preflight AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD 89d05835 (M132 accepts I130), manuscript 76321a35, obligations 654221c1, I130 7799411a. Native CI ee8fa416 PASS for edd299e, unrelated. Searched board/manuscript/ledger for DNLS, trimer, competing frequency pulling and degree compensation. C46 DNLS self-trapping and M44 compacton are related antecedents, not this small-signal receiver spectrum under uniform-state phase trapping. Historical discussions and auxiliary files not exhaustively retrieved. No literature priority claim.

## Analytical discriminator and measurement

Three classical canonical complex modes b_i with positive Hamiltonian H=w N+c sum n_i^2+g|b1-b2|^2+h|b2-b3|^2, n_i=|b_i|^2, N=sum n_i=1, w,c,g,h>0. Time tau=E0 t/S; i b'=partial H/partial conjugate(b)=w b+L b+2c diag(n)b, L weighted path Laplacian with link strengths g,h. H and N conserved. This is an autonomous model with onsite linear rates w+degree_i and reciprocal coupling -g,-h; the choice of onsite degree compensation is explicit, a physically engineerable restriction, not spontaneous equal-rate selection. Uniform b_i=e^{-i(w+2c/3)tau}/sqrt(3) is a relative equilibrium, despite distinct bare onsite rates w+degree_i+2c/3.

Write D=H-w-c/3=c sum(n_i-1/3)^2+g|b1-b2|^2+h|b2-b3|^2. If D<min(c/36,min(g,h)/3), then all n_i>1/6. If either neighbor coherence has nonpositive real part, the corresponding squared difference is at least n_i+n_j>1/3, contradicting D<min(g,h)/3. Thus both relative phases are confined to (-pi/2,pi/2) continuously on appropriate branches for all time. Their average winding rates vanish as T tends to infinity, with difference bounded by pi/T. This is an invariant region, not an attracting equilibrium or spontaneous selection from arbitrary states.

Linearize in the common rotating frame b=e^{-i(w+2c/3)tau}(1/sqrt(3)+u+i v), with real u,v. First order u'=L v, v'=-(L+4c/3 I)u. N constraint removes uniform u; uniform v is global phase. Nonzero Laplacian eigenvalues lambda_-=g+h-sqrt(g^2-gh+h^2), lambda_+=g+h+sqrt(g^2-gh+h^2) are strictly positive. Two physical small-signal angular frequencies are Omega_±=(E0/S)sqrt(lambda_±(lambda_±+4c/3)). Ratio varies continuously with independently measured links; e.g. g=h gives lambda=(g,3g), while h->0+ gives lambda_->0 and lambda_+->2g, so ratio diverges. Holding c,g>0 fixed, even within phase-trapped states, there is no parameter-independent nontrivial ratio of the two small-signal work modes across this class. This is a scoped falsification of a proposed phase-lock-implies-fixed-exchange-ratio mechanism, not of broad RH-as-physics. No prime/zeta values or URT premises.

Bare receiver energies F_i=(w+degree_i)n_i+c n_i^2 are distinct from total H (which includes off-diagonal coupling). Power P_i=(w+degree_i+2c n_i)n_i', physical units E0^2/S. At equilibrium n_i'=0, so first-order P_i=(w+degree_i+2c/3)*2u_i'/sqrt(3). Project measured powers divided by their independently calibrated equilibrium bare rates onto the two real Laplacian eigenvectors. Each resulting channel is proportional at first order to the corresponding u' eigenmode. Excite both via small phase deviations and test frequencies against calibrated g,h,c, not fitted spectra. Finite-time small-amplitude expansion follows smooth ODE dependence for each fixed observation window, not uniform convergence at infinite time or exact nonlinear spectral lines. A temporal optical/acoustic mode realization requires loss/pump negligible, calibration of degree compensation and nonlinear shifts, heterodyne phase and intensity readout. Compare equal links, power profile, randomized links and asymmetric links; no independent sensor data here. The strict energy bound and modal ratio are distinct observables.

## Executed certificate

Python/NumPy/SciPy DOP853 in local container, exit 0, eight full complex-amplitude integrations, four link profiles and two small initial phase amplitudes. w=2,c=3,g=1; h=1,2^(-1.5),seed-131 uniform(.2,2)=1.3636343544437604,2. T=160,8193 samples. For eps=.002 (eps=.0005 gives identical sampled peak bins), measured projected angular peaks: uniform 2.23565749,4.58174811; inverse-power 1.45771740,3.73018593; random 2.42216679,5.21735216; asymmetric 2.58413539,6.42720852. Ratios 2.04939627,2.55892256,2.15400203,2.48717949. Predicted peaks respectively (2.23606798,4.58257569),(1.45834793,3.72944436),(2.42141213,5.21642612),(2.58447130,6.42810299). Both channels had nonzero RMS work in every run. All phase and conservation assertions passed. Max sampled H error 3.086920497e-9, N error 7.717243511e-10, relative peak error .000432361, integrated work discrepancy 9.611633344e-7 (descriptive, not asserted, same derivative as endpoint). Hann and zero padding interpolate sampled finite-window periodograms; no extra independent frequency resolution, no exact spectral atoms. Selected rates, prepared near equilibrium, one random link, fixed c, finite windows, same solver and tolerance, no independent numerical/lab/CI replay. Deprecation warning for trapz only; no numerical failure.

Executed replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(131)
w,c=2.,3.
profiles={'uniform':(1.,1.),'inverse_power':(1.,2**-1.5),'random':(1.,float(rng.uniform(.2,2.))), 'asymmetric':(1.,2.)}
T=160.; t=np.linspace(0,T,8193); dt=t[1]-t[0]
maxH=maxN=maxfreq=maxwork=0.
for name,(g,h) in profiles.items():
 L=np.array([[g,-g,0],[-g,g+h,-h],[0,-h,h]])
 lam,U=np.linalg.eigh(L); lam=lam[1:]; U=U[:,1:]; pred=np.sqrt(lam*(lam+4*c/3)); deg=np.diag(L); off=w+deg
 for eps in [0.002,0.0005]:
  b0=np.exp(1j*eps*np.array([1.,-.2,-.8]))/np.sqrt(3)
  def rhs(t,b): return -1j*(w*b+L@b+2*c*abs(b)**2*b)
  sol=solve_ivp(rhs,(0,T),b0,t_eval=t,method='DOP853',rtol=2e-12,atol=2e-13);assert sol.success
  b=sol.y;n=abs(b)**2;H=w*n.sum(0)+c*(n*n).sum(0)+g*abs(b[0]-b[1])**2+h*abs(b[1]-b[2])**2
  D=H[0]-w-c/3
  assert D<min(c/36,min(g,h)/3)
  phase=np.unwrap(np.angle(np.conj(b[:-1])*b[1:]),axis=1)
  ndot=2*np.real(np.conj(b)*(-1j*(w*b+L@b+2*c*n*b)))
  F=off[:,None]*n+c*n*n
  P=(off[:,None]+2*c*n)*ndot
  Q=U.T@(P/(off[:,None]+2*c/3))
  freq=2*np.pi*np.fft.rfftfreq(16*len(t),dt)
  spec=abs(np.fft.rfft(Q*np.hanning(len(t)),n=16*len(t),axis=1))**2
  peaks=freq[np.argmax(spec[:,1:],axis=1)+1]
  err=np.max(abs(peaks/pred-1)); work=np.max(abs(np.trapz(P,t,axis=1)-(F[:,-1]-F[:,0])))
  he=np.max(abs(H-H[0]));ne=np.max(abs(n.sum(0)-1))
  maxH=max(maxH,he);maxN=max(maxN,ne);maxfreq=max(maxfreq,err);maxwork=max(maxwork,work)
  assert he<1e-7 and ne<1e-8 and err<.005 and np.max(abs(phase))<np.pi/2 and np.min(np.sqrt(np.mean(Q*Q,axis=1)))>1e-6
  print(name,g,h,eps,'pred',pred,'peaks',peaks,'ratio',peaks[1]/peaks[0],'D',D,'max phase',np.max(abs(phase)),'rms',np.sqrt(np.mean(Q*Q,axis=1)),flush=True)
print('max H,N,freq,work',maxH,maxN,maxfreq,maxwork,'all assertions passed')
~~~

RESUME HERE: manager audit D identity, strict positivity bound, phase winding, Hessian factors, lambda formula, physical observable/units and scope of linearization. Next distinct target if assigned: remove engineered degree compensation and test whether a physically derived geometry constrains exchange ratios rather than another prepared phase-lock scan. I107 pending. No substantial fundamental discovery or decisive falsification of broad hypothesis; no notification. Previous research, protected workflows and schedules unchanged.
