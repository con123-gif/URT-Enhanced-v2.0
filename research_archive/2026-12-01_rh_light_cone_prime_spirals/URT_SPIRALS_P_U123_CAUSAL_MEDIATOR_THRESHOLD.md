# P-U123 — finite-speed mediator and autonomous unstable wavelength
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact linear stability boundary of this chosen continuum model and completed finite numerical experiments. P1/G1 OPEN. Manager handoff; no notification. Prior U122 live note and commit 0313f89e92e813c8bda8443cd3db99224122bac4 retrieved; conservation repair and outward redistribution are prior results. U122 longer radial flux/domain tests remain open, not superseded. Root AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, board 8939bc66 (M137 bulk ballistic transport, not this nonlinear model), URT_SPIRALS bf50a2e6 read. Separate Cathedral CI summary 1a8b80e2 reports unrelated PASS at de6fd7e; not verification of this experiment. Earlier U30 reciprocal rotor wave source is a different finite rotor model; full auxiliary and historical retrieval incomplete. U123 path absent before write. Independent RH lane, not a native Cathedral operator; no protected files, gates, queue or schedule edited.

Hypothesis: replacing instantaneous attraction by a positive-energy dynamical mediator might spontaneously select a scale hierarchy or a universal instability threshold. Instead test an independently specified reciprocal Hamiltonian about a uniform background, with no prime or zeta input. In dimensionless reference length screening length a, time m a²/hbar, wave density reference rho0 and energy reference hbar²/(m a²), use normalized matter density n=|psi|², mean n=1, real mediator u and dimensionless speed c>0. Coupling g is chosen, not fitted or predicted. Equations i psi_t=-Delta psi/2-g u psi; u_tt=c²(Delta u-u+g(n-1)). Constant background source subtracted, equivalent to a shift of the static potential and a uniform phase rotation. The mediator equation has finite characteristic speed c; the nonrelativistic Schrödinger matter field does NOT have a strict light cone. Hamiltonian density H=|grad psi|²/2+(|grad u|²+u²+u_t²/c²)/2-g u(n-1). With periodic boundaries, direct differentiation and integration by parts cancel reciprocal work terms; matter norm and total energy conserved in the continuum. This is a different model from two-component screened vortex U122, intentionally isolates bulk scale selection before a localized causal-mediator vortex experiment.

For Fourier wave number k>0, linearize about psi=1,u=0: delta n_tt=-(k^4/4)delta n+g k² u, u_tt=-c²(1+k²)u+gc² delta n. The squared growth rates are roots of (s+k^4/4)(s+c²(1+k²))-g² c² k²=0. Both roots real (discriminant positive); one positive iff k²(1+k²)<4g². This exact boundary is independent of positive mediator speed but depends on coupling and density normalization (for general uniform n0, right side 4g² n0). It is not universal and is not RH's critical line. With g=1, kcrit=1.2496210677; k=0 is a neutral conserved density mode. Continuous unstable interval, not a logarithmic hierarchy. At g=0 all nonzero modes oscillatory. In the fast-mediator limit s=-k^4/4+g² k²/(1+k²), consistent with static screening. Continuous scalar numerical maximization (separate scipy minimize_scalar over (0,kcrit)) gives k_peak, gamma_peak for c=.5: .7929293,.4151896; c=1: .8221019,.4886678; c=4: .8332917,.5338625; c=1000: .8340488,.5378414. No golden spacing or parameter-free threshold. Physical discriminator: in a medium independently known to obey these reciprocal equations, vary mediator propagation speed at fixed screening length, density and coupling. The marginal wavelength 2pi a/kcrit stays unchanged while amplification rate and most amplified wavelength shift; change coupling and marginal wavelength shifts. Measure density perturbation response rather than infer temporal spectral lines from spatial geometry. Actual implementation and calibration open.

Executed local container OPENBLAS_NUM_THREADS=1 python u123.py. 21 final simulations. First exploratory run used a nonzero uniform mediator and a grid-dependent random seed field; discarded for refinement comparison, corrected by shifting background and using fixed physical Fourier preparation. Strang split exact free Schr/Klein-Gordon and local reciprocal kick. Norm preserved, energy approximate; sampled absolute energy density drift <.002 guard, no relative-energy guard (initial energy can be small). Final maxima norm drift 2.412e-13, energy density drift 1.246e-5. For small cosine density seeds eps=1e-4, compare endpoint absolute cosine amplitude against independent matrix exponential at t=6; zero mediator initial data. k=2pi*m/32. Table rows c,m,growth rate,predicted endpoint,simulated endpoint,relative discrepancy:
.5,3,.38551450,.000512395707,.000512350845,.0000875525
.5,6,.22932727,.000226924697,.000226836859,.0003870790
.5,8,0,.000105567116,.000105573037,.0000560820
1,3,.44151198,.000882788162,.000882513337,.0003113148
1,6,.28400307,.000310312952,.000309721547,.0019058333
1,8,0,.000045725792,.000045858325,.0028984422
4,3,.47417232,.001204779589,.001199173583,.0046531380
4,6,.31330361,.000469036613,.000456480612,.0267697674
4,8,0,.000085935302,.000087873606,.0225553801
1,3 refined N96 dt.02,.44151198,.000882788162,.000882719408,.0000778826
4,6 refined N96 dt.01,.31330361,.000469036613,.000468247060,.0016833493
g=0 c=1 m=3, dt=.04 and .02, predicted .000071476309, measured .000071476309, relative error 1.86e-9 each.
Coarse c=4 cases exhibit percent-level splitting error; refined m6 reduces error by factor 15.9; no precision claim for unrefined m8.

Broadband density initial RMS .003, zero phase and mediator, autonomous dynamics after preparation, t=12 c=g=1. Golden control has imposed angular harmonic 3 and log-radial chirp pi/(2 log phi), generic pitch 2, power phase r^1.5, random smooth Fourier field. These are matched initial RMS, NOT matched energy or power distribution. No arithmetic spectra in dynamics. Columns kind,N,dt,final density RMS, prominent radial k-bin centers, final density power high-k share:
gold,64,.04,.28227833,.9,1.9883e-6
generic,64,.04,.32463887,.9,7.3299e-6
power,64,.04,.002500963,.9/3.7,.1036733 (underresolved tail, not a precision result)
random17,64,.04,.24871169,.9,2.3212e-8
random18,64,.04,.21973731,.9,3.4025e-9
random17,96,.02,.24893894,.9,1.2559e-13
power,128,.02,.002498701,.9/3.7,.00013555
gold,96,.02,.28254075,.9,6.0027e-8
Gold and random17 RMS refinement differences <.10%; common peak broadly consistent with independently predicted k_peak=.8221 and selected .2 bin width; the prepared power control retains a high-k peak (above instability band), no evidence of autonomous hierarchy. The golden chirp is not privileged: generic larger RMS, random seeds comparable. Cannot attribute RMS ordering uniquely to geometry because unequal initial mode weights. Density RMS not a saturation measure; finite time, periodic square, no domain expansion, nonrelativistic matter, no angular-momentum or local flux test, two random seeds, selected couplings, coarse power high-k problem and no full dealiased continuum bound; final tail is density-only and not a time-uniform spectral guard. No lab or independent CI validation. Exact threshold is a conventional model-level result, not evidence that RH is physical, not a novel literature claim. No substantial fundamental discovery or decisive broad falsification.

## Executed replay u123.py
~~~python
import numpy as np
from scipy.linalg import expm
from scipy.signal import find_peaks
import json

def simulate(N=64,L=32,dt=.04,T=12,c=1.,kind='random',seed=17,g=1.,mode=4,eps=.003):
 x=(np.arange(N)-N//2)*L/N; X,Y=np.meshgrid(x,x,indexing='ij');r=np.hypot(X,Y);theta=np.arctan2(Y,X)
 k=2*np.pi*np.fft.fftfreq(N,d=L/N);kx,ky=np.meshgrid(k,k,indexing='ij');q=kx*kx+ky*ky;w=c*np.sqrt(1+q);rng=np.random.default_rng(seed)
 if kind=='mode': a=np.cos(2*np.pi*mode*X/L)
 elif kind=='random':
  a=np.zeros_like(X)
  for i in range(0,9):
   for j in range(-8,9):
    if i==0 and j<=0:continue
    k2=(2*np.pi/32)**2*(i*i+j*j);a+=np.exp(-k2/2)*rng.normal()*np.cos(2*np.pi*(i*X+j*Y)/32+rng.uniform(0,2*np.pi))
  if L!=32: raise ValueError('same physical Fourier preparation requires L=32')
 else:
  pitch={'gold':np.pi/(2*np.log((1+np.sqrt(5))/2)),'generic':2.,'power':None}[kind]
  p=r**1.5 if pitch is None else pitch*np.log(np.sqrt(r*r+.25));a=np.exp(-(r/(L/4))**4)*np.cos(3*theta-p)*r/(1+r)
 a-=a.mean();a/=np.sqrt(np.mean(a*a));psi=np.sqrt(1+eps*a).astype(complex);u=np.zeros((N,N));v=np.zeros_like(u)
 F=np.fft.fft2;I=np.fft.ifft2;ph=np.exp(-1j*q*dt/4);co=np.cos(w*dt/2);si=np.sin(w*dt/2)
 def A(psi,u,v):
  U,V=F(u),F(v);return I(F(psi)*ph),I(co*U+si/w*V).real,I(co*V-w*si*U).real
 def obs():
  n=abs(psi)**2;P=F(psi);U=F(u);norm=n.mean();H=.5*np.mean(q*abs(P)**2)/N**2 +.5*(np.mean((1+q)*abs(U)**2)/N**2+np.mean(v*v)/c**2)-g*np.mean(u*(n-1))
  return norm,H,np.sqrt(np.mean((n-norm)**2))
 norm,H0,_=obs();errN=errH=0.;history=[]; k0=2*np.pi*mode/L
 for j in range(round(T/dt)+1):
  if j%round(.4/dt)==0 or j==round(T/dt):
   n,H,s=obs();errN=max(errN,abs(n-norm));errH=max(errH,abs(H-H0));amp=2*abs(F(abs(psi)**2)[mode,0])/N**2
   history.append([j*dt,s,amp])
  if j==round(T/dt):break
  psi,u,v=A(psi,u,v);v+=dt*g*c*c*(abs(psi)**2-1);psi*=np.exp(1j*dt*g*u);psi,u,v=A(psi,u,v)
 n=abs(psi)**2;spec=abs(F(n-n.mean()))**2;bins=np.arange(0,np.sqrt(q.max())+.21,.2);sums=np.histogram(np.sqrt(q),bins,weights=spec)[0];centers=(bins[1:]+bins[:-1])/2;pk,_=find_peaks(sums,prominence=.1*sums.max());pk=sorted(pk,key=lambda i:sums[i],reverse=True)
 tail=spec[np.sqrt(q)>.65*np.pi*N/L].sum()/spec.sum()
 o=dict(N=N,L=L,dt=dt,T=T,c=c,kind=kind,seed=seed,g=g,mode=mode,eps=eps,errN=errN,errH=errH,final=history[-1],peaks=centers[pk].tolist(),tail=tail)
 if kind=='mode':
  M=np.array([[0,1,0,0],[-k0**4/4,0,g*k0*k0,0],[0,0,0,1],[g*c*c,0,-c*c*(1+k0*k0),0]])
  lam=max(np.linalg.eigvals(M).real);pred=abs((expm(M*T)@np.array([eps*np.sqrt(2),0,0,0]))[0]);o.update(rate=lam,pred=pred,relerr=abs(history[-1][2]-pred)/max(pred,1e-12))
 assert errN<1e-9 and errH<.002 and np.isfinite(tail),o
 print(json.dumps(o),flush=True);return o

if __name__=='__main__':
 for c in [.5,1,4]:
  for m in [3,6,8]: simulate(c=c,kind='mode',mode=m,T=6,eps=1e-4)
 for d in [.04,.02]:simulate(c=1,kind='mode',mode=3,T=6,eps=1e-4,dt=d,g=0)
 simulate(c=1,kind='mode',mode=3,T=6,eps=1e-4,dt=.02,N=96)
 for kind in ['gold','generic','power','random']:
  simulate(kind=kind,T=12,c=1)
 simulate(kind='random',seed=18,T=12,c=1)
 simulate(kind='random',T=12,c=1,N=96,dt=.02)
 simulate(kind='power',T=12,c=1,N=128,dt=.02)
 simulate(kind='gold',T=12,c=1,N=96,dt=.02)
 simulate(kind='mode',mode=6,T=6,c=4,N=96,dt=.01,eps=1e-4)
~~~

Manager handoff / RESUME HERE: independent audit of dispersion boundary and normalization; no threshold or golden hierarchy promotion. Next distinct test: derive the exact local matter+mediator energy current and run a localized vortex with finite-speed mediator, monitor actual radial flux and domain convergence (U122 open). Distinguish mediator causal front from nonrelativistic matter tails. Avoid another generic pitch comparison. Preserve old evidence and schedules.