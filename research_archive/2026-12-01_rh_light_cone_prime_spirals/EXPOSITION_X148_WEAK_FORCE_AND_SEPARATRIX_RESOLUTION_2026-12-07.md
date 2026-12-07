# X148 — Detector resolution: weak signed force and separatrix ambiguity
2026-12-07 | Research Synthesis | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact identities and local simulation. P1/G1 OPEN.

Continuity: X147 acecda714edf1a02e0faf7dbb78936e4075fbb0a and P-M147 77b1e7706cd59bfdd44e67319fee253e5a9980bf retrieved. Latest 15 commits, AGENTS, BOARD opening, state/log/protocol/continuity first 40 lines, CI summary reviewed (unrelated CI PASS 21:44:39 UTC, run 47922229291). Full historical search incomplete. M147 assigns editor finite-time conversion vs separatrix vs recurrent population; X147 follow-up detector noise is included as complementary independent measurement. No duplicate full slow-time sweeps, no native gate, schedule or board changes.

Hypothesis: weak displacement readout can identify calibrated shared geometry without differentiating noisy data; finite-time energy readout cannot certify separatrix capture. Model and controls from X147 (reciprocal common, local, free; equal, inverse-square, random phases; matched H). For smooth real test function psi with psi=psi'=0 at endpoints, exact weak residual integral a_j(psi''+w_j^2 K_c psi)dt=0 under common law by integration by parts. K_c=1+Qbar+Qbar² is independently measured common geometry (arithmetic mean of local Q_j for local control). No derivative of measured displacement. Discretized linear map B; independent Gaussian displacement errors of known variance s² imply residual covariance s²BB^T, not diagonal before whitening. If C C^T=BB^T, whitened noise exactly standard normal; squared norm chi-square under exact null (quadrature error is a small deterministic noncentrality). Finite windows use sin^4 envelope times cos/sin(w_j u). Bare squared frequency calibration error is confounded with constant multiplicative stiffness; a force residual alone cannot decide between them. Free and common both compatible with their measured geometry, so not a classifier between free and common without independent nonzero Q. No arithmetic frequencies.

Executed Python NumPy/SciPy local container, two identical stdout runs of weak test. 108 DOP853 trajectories (repeated physical preparations across measurement settings), 144 model/profile/settings rejection experiments, 1000 simulated independent Gaussian whitened observations each, 3 window lengths, 2 sample spacings, 2 noise levels. Largest energy drift 3.07e-13. Every local and deliberately miscalibrated common configuration rejected in all 1000 trials; correct free/common rejection rates .003–.025 (nominal .01). At coarse dt=.04, shortest window L=2, noise 1e-5 of max initial amplitude, deterministic quadrature residual norm up to 1.85 noise units; at fine dt=.02, same window, max .163. At fine L=4, noise 1e-4, norm <=.002 for correct models; local minimum 98.102, calibration error (0.1% in squared frequency) minimum 62.187. This highlights that calibration error can mimic a rejected geometry. Noise idealized, covariance known; no noisy Q, no independent calibration, selected windows and bias; no claim of universal classification. Same seed replay not independent stochastic validation.

M147 reduced separatrix discriminator: let N=|A|²+2|B|², r=|B|², r(0)=0. Energy conservation gives r'^2=4g²N²r-(16g²N+d²)r²+16g²r³. On the nontrivial launched branch, differentiation gives r''=2g²N²-(16g²N+d²)r+24g²r² (extends continuously at turning points). Thus r=g²N² tau²-(16g²N+d²)g²N² tau⁴/12+O(tau⁶). Relative early detuning contrast is d² tau²/12. At N=1/2, observed mechanical fraction 4r, difference from resonant tanh²(g tau) begins g²d² tau⁴/12. Exactly identical populations for opposite detuning signs: transformation A->conj(A), B->-conj(B), d->-d preserves equations and initial real A, B=0. At known Gaussian energy noise sd=.001, equal-prior optimal one-sample classification accuracy Phi(|difference|/.002). Eight averaged DOP853 trajectories at d=±.02,.05,.1,.2 (not full physical trajectories) confirm sign symmetry within 1e-12, action within 1e-11, early quartic ratio .999656–.999739. At d=.02, tau=4,8,16, energy contrast 6.25688939e-5,8.57679902e-4,.0102389192; accuracy .512479,.665980,.99999985. For d=.2 same times contrast .00612425093,.0782877047,.612485023. Arbitrarily small nonzero detuning makes finite-time population data indistinguishable from exact resonance at fixed resolution by continuous dependence. This does not rule out independent signed phase/frequency measurements, nor extend compact-slow-time averaging to infinite physical time. A finite observation of conversion is not evidence of asymptotic capture. No laboratory or independent CI validation. No fundamental discovery.

Replay (first block was run twice, second once; OPENBLAS_NUM_THREADS=1):
```python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import cholesky,solve_triangular
from scipy.stats import chi2
w=np.array([1.,1.4,1.8]); M=2.; O=2.; eps=.12
rng=np.random.default_rng(148)
profiles={'equal':(np.ones(3),np.zeros(3)), 'power':(np.arange(1,4.)**-2,np.zeros(3)), 'random':(np.arange(1,4.)**-2,rng.uniform(0,2*np.pi,3))}
for dt in [.04,.02]:
 t=np.linspace(0,24,round(24/dt)+1); N=len(t)
 for L in [2.,4.,8.]:
  h=round(L/dt); u=np.linspace(0,L,h+1); b=np.sin(np.pi*u/L)**4
  z=np.pi*u/L; k=np.pi/L; bp=4*k*np.sin(z)**3*np.cos(z); bpp=4*k*k*(3*np.sin(z)**2*np.cos(z)**2-np.sin(z)**4)
  for noise in [1e-5,1e-4]:
   summaries={name:[] for name in ['free','common','local','common_bias']}; driftmax=0.
   for name,(A,ph) in profiles.items():
    A=eps*A/np.linalg.norm(w*A)
    for kind in ['free','common','local']:
     n=3 if kind=='local' else 1; m=M/n
     def rhs(t,z):
      a,p=z[:3],z[3:6]; Q,V=z[6:6+n],z[6+n:]; K=1+Q+Q*Q if kind!='free' else 1.
      f=-(1+2*Q)*w*w*a*a/2 if kind=='local' else -(1+2*Q)*np.sum(w*w*a*a)/2 if kind=='common' else np.zeros(n)
      return np.r_[p,-w*w*K*a,V,-O*O*Q+f/m]
     sol=solve_ivp(rhs,(0,24),np.r_[A*np.cos(ph),-w*A*np.sin(ph),np.zeros(2*n)],method='DOP853',rtol=2e-13,atol=2e-15,max_step=.08,t_eval=t);assert sol.success
     a,p=sol.y[:3],sol.y[3:6]; Q,V=sol.y[6:6+n],sol.y[6+n:]; K=1+Q+Q*Q if kind!='free' else np.ones_like(Q)
     H=(p*p+w[:,None]**2*K*a*a).sum(0)/2+m*(V*V+O*O*Q*Q).sum(0)/2; driftmax=max(driftmax,np.max(abs(H/H[0]-1)))
     q=Q.mean(0); Kc=1+q+q*q
     for label,bias in [(kind,0.)]+([('common_bias',.001)] if kind=='common' else []):
      obs=[]; exact=[]; sig=noise*np.max(A)
      for j in range(3):
       rows=[]
       for start in range(0,N-h,h):
        sl=slice(start,start+h+1)
        for f,fp in [(np.cos(w[j]*u),-w[j]*np.sin(w[j]*u)),(np.sin(w[j]*u),w[j]*np.cos(w[j]*u))]:
         psi=b*f; psipp=bpp*f+2*bp*fp-w[j]**2*b*f
         row=np.zeros(N); row[sl]=dt*(psipp+w[j]**2*(1+bias)*Kc[sl]*psi);rows.append(row)
       B=np.array(rows); C=cholesky(B@B.T,lower=True); r=solve_triangular(C,B@a[j],lower=True)/sig
       exact.extend(r)
      exact=np.array(exact);df=len(exact); threshold=chi2.ppf(.99,df)
      z=exact+rng.normal(size=(1000,df)); rejection=np.mean(np.sum(z*z,axis=1)>threshold)
      summaries[label].append((rejection,float(np.linalg.norm(exact)),df))
   assert driftmax<1e-10
   print('dt',dt,'L',L,'noise',noise,'drift',format(driftmax,'.3g'), {k:[(round(x,3),round(y,3),z) for x,y,z in v] for k,v in summaries.items()})
```
```python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.stats import norm
M=2.;g=1/(4*np.sqrt(4*M));N=.5
for d in [.02,.05,.1,.2]:
 t=np.array([.25,.5,1.,2.,4.,8.,16.])
 def rhs(t,z):
  A,B=z;return [-2j*g*np.conj(A)*B,-1j*(d*B+g*A*A)]
 def run(d):
  def f(t,z):
   A,B=z;return [-2j*g*np.conj(A)*B,-1j*(d*B+g*A*A)]
  s=solve_ivp(f,[0,t[-1]],[np.sqrt(N)+0j,0j],t_eval=t,rtol=1e-13,atol=1e-15,method='DOP853');assert s.success
  A,B=s.y;assert max(abs(abs(A)**2+2*abs(B)**2-N))<1e-11
  return 4*abs(B)**2
 a=run(d); b=run(-d); ref=np.tanh(g*t)**2; delta=ref-a
 assert max(abs(a-b))<1e-12
 pred=g*g*d*d*t**4/12
 assert abs(delta[0]/pred[0]-1)<.002
 acc=norm.cdf(abs(delta)/.002)
 print('d',d,'early quartic ratio',delta[0]/pred[0],'delta',delta,'accuracy',acc)
```

RESUME HERE / manager handoff: require independent calibration and signed phase or sufficiently long energy observation before interpreting finite-time conversion as separatrix capture; weak signed displacement residual can reduce derivative-noise amplification but requires independently measured geometry. For next editor task follow current manager's scale-generating model, focus on observable identifiability and physical clock calibration without duplicating radial action or log-time lane. No arithmetic emergence, no decisive broad falsification. Preserve previous evidence; no notification.
