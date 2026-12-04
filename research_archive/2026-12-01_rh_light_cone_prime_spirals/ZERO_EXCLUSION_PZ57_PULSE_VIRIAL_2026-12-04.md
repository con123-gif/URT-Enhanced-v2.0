# P-Z57 — Autonomous pulse retention and a continuum virial discriminator
2026-12-04. P1/G1 OPEN. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact scoped virial result; finite numerical observations only. Manager audit requested. No routine notification.

Continuity: AGENTS 8db0201d; RESEARCH_STATE cb6b54a1; log 8b070977; protocol ca67d897; continuity 61459cfd; BOARD 43b1464a (M58 tail), ZERO_EXCLUSION 9dcabf1b (Z1/Z2), exact P-Z56 commit d8fccc1a7fb945a914c9eb8d4ef83387bc217e8a. P-Z56 prescribed an exact breather and asked for autonomous formation. This run removes that initial profile, comparing identical impulse energy and linear dispersion. M58 concerns classical wave ensemble forces, not continuum pulse localization. Latest unrelated Cathedral CI summary 3e796f9e reports PASS run 47269757329; not rerun and not evidence for this result. Full historical conversations and all auxiliary peer records not exhaustively recovered. No old gates, board, workflows, schedules or registry changed.

## Exact physical discriminator
Consider the homogeneous real Klein-Gordon continuum u_tt-u_xx+V'(u)=0 on R, V(0)=V'(0)=0, V''(0)=1. Time unit inverse vacuum mass-frequency, length c times that unit; energy unit fixed by the field normalization. Energy E=int (u_t²+u_x²)/2+V(u) dx is conserved. Assume a smooth periodic-in-time solution with sufficient spatial localization that integration by parts with u and x u_x has vanishing boundary terms (exponential localization suffices). Over one period let A=int u_t², B=int u_x², C=int u V'(u), D=int V(u), all space-time integrals. Multiplication by u yields -A+B+C=0; multiplication by x u_x gives (A+B)/2-D=0. Therefore
2B=int [2V(u)-u V'(u)] dx dt.
Thus any nontrivial localized periodic wave needs a positive integrated softening contribution. If u V'(u)>=2V(u) for every u, B=0 and localization implies u=0. This holds for all positive-coefficient even hardening polynomials including the linear, hard and random controls below. No amplitude smallness assumption, but this does not prove decay for arbitrary nonperiodic solutions, nor does it exclude slowly decaying oscillons in soft potentials. Known virial mechanism, no novelty claim. Related context: https://arxiv.org/abs/1607.06421 (distinct small odd solution setting); https://doi.org/10.3390/e26090756 (continuum breather stability in heterogeneous media).

Second discriminator: in SG V=1-cos(u), a localized configuration with u->0 at both ends and reaching 2pi or -2pi needs E>=16 in these units. Indeed (u_x²/2)+V>=|u_x| sqrt(2V); the integral over the excursion out and back is at least 2 int_0^(2pi) 2 sin(u/2) du=16. The impulse experiments have E=10. Thus on the infinite line they cannot create a full kink/antikink excursion. No topology or breather prepared, no prime input.

## Local execution
Conservative fourth-order split-step Fourier evolution on [-224,224), N=1024/2048, dt=.08/.04, T=160. Initial field zero, positive velocity pulse shape normalized to energy 10; same Gaussian pulse for all five laws. Extra algebraic spatial pulse in SG. All have identical linear dispersion omega²=1+k². Potentials: SG 1-cos u; soft polynomial u²/2-u^4/24+u^6/720 (nonnegative, matches SG through sixth order); hard u²/2+u^4/24; random positive-coefficient even polynomial with fixed seed; linear u²/2. No fit. Retention is mean energy fraction in |x|<=12 sampled over 120<=t<=160; frequency is estimated from successive positive center maxima, not an eigenvalue extraction. Finite box is longer than causal travel to boundary from main pulse; noncompact initial tails, Fourier discretization and finite aperture mean no rigorous continuum error bound. The initial attempted 30-run sweep timed out after 12 completed trajectories (six coarse/fine pairs); only those receipts reported, remaining cases not executed to completion. Final numerical assertions on the printed receipts were executed separately in JS and passed. No claim of asymptotic convergence or exact breather identification.

|shape|potential|coarse retention|fine retention|fine max sampled relative energy drift|fine center frequency|fine retention min/max|
|---|---|---:|---:|---:|---:|---|
|gauss|sg|0.9952235370723264|0.9952151559451864|3.1809815670413855e-7|0.7853981633974483|0.9951431086909237|0.9952907257544654|
|gauss|soft|0.9929850847772898|0.99297060335933|2.985954008494218e-7|0.8055365778435363|0.9926742050173851|0.9933676428617334|
|gauss|hard|0.10811608917009483|0.10713047587323732|1.5112246143367258e-7|1.0069207223044212|0.09245282733645074|0.12430702517630658|
|gauss|random|0.13409275302152404|0.13287475206464866|8.088468139710869e-8|1.000507214519042|0.11524296786185033|0.15520546062713156|
|gauss|linear|0.19400566492228855|0.1922662579197801|3.0253577421035516e-13|1.002635953273338|0.16725489631573545|0.22139431632927664|
|power|sg|0.9309887975575025|0.93089040353927|4.494721721481909e-7|0.8159980918415047|0.9299838342220632|0.9317827048355526|
Max refined drift 4.494721721481909e-7; max absolute coarse/fine mean retention difference 0.0017394070025084363. Gaussian controls with identical energy: both soft laws retain >99%; all three hardening/linear controls retain <20% over this finite window. SG algebraic pulse retains ~93%; preparation matters. Soft polynomial shows near-identical finite retention without exact SG integrability being assumed. This does not distinguish genuine breathers from metastable oscillons. The observed sub-vacuum frequencies are generated by the dynamics, but they do not yield an arithmetic or logarithmic spectrum.

Reproduction of completed subset (Python NumPy/SciPy; original sweep used additional cases and timed out; below limits loop to completed cases):
~~~python
import numpy as np
import math
from scipy.signal import find_peaks
rng=np.random.default_rng(571204)
w=rng.uniform(.2,1,3); w/=w.sum()
def V(u,kind):
 if kind=='sg': return 2*np.sin(u/2)**2
 if kind=='soft': return u*u/2-u**4/24+u**6/720
 if kind=='hard': return u*u/2+u**4/24
 if kind=='random': return u*u/2+sum(a*u**(2*j+4)/math.factorial(2*j+4) for j,a in enumerate(w))
 return u*u/2
def kick(u,kind):
 if kind=='sg':return u-np.sin(u)
 if kind=='soft':return u**3/6-u**5/120
 if kind=='hard':return -u**3/6
 if kind=='random':return -sum(a*u**(2*j+3)/math.factorial(2*j+3) for j,a in enumerate(w))
 return np.zeros_like(u)
def run(kind,shape,N,dt,T=160):
 L=224.;dx=2*L/N;x=(np.arange(N)-N//2)*dx;k=2*np.pi*np.fft.rfftfreq(N,dx);om=np.sqrt(1+k*k)
 z=x/2
 if shape=='gauss':v=np.exp(-z*z/2)
 if shape=='power':v=(1+z*z)**-2
 p=v*np.sqrt(20/(dx*np.dot(v,v)));u=np.zeros(N)
 def grad(a):return np.fft.irfft(1j*k*np.fft.rfft(a),n=N)
 def energy():return .5*(p*p+grad(u)**2)+V(u,kind)
 mask=np.abs(x)<=12; E0=dx*energy().sum(); err=0.; samples=[];peak=[]
 n=round(T/dt);dt=T/n;b=2**(1/3);hs=dt*np.array([1/(2-b),-b/(2-b),1/(2-b)])
 rot=[(h,np.cos(h*om),np.sin(h*om)) for h in hs]
 for i in range(n):
  for h,c,s in rot:
   p+=h/2*kick(u,kind);U=np.fft.rfft(u);P=np.fft.rfft(p)
   u=np.fft.irfft(c*U+s/om*P,n=N);p=np.fft.irfft(c*P-s*om*U,n=N);p+=h/2*kick(u,kind)
  if (i+1)%max(1,round(.2/dt))==0 or i==n-1:
   t=(i+1)*dt;e=energy();err=max(err,abs(dx*e.sum()/E0-1))
   if t>=120: samples.append(dx*e[mask].sum()/E0);peak.append((t,u[N//2]))
 a=np.array(peak);idx=find_peaks(a[:,1])[0];freq=2*np.pi/np.mean(np.diff(a[idx,0])) if len(idx)>=3 else float('nan')
 return np.mean(samples),np.min(samples),np.max(samples),err,freq
if __name__=='__main__':
 print('random coefficients',w,flush=True)
 rows=[]
 for shape,kind in [('gauss',k) for k in ['sg','soft','hard','random','linear']]+[('power','sg')]:
  a=run(kind,shape,1024,.08);b=run(kind,shape,2048,.04)
  print(shape,kind,a,b,flush=True);rows.append((shape,kind,a,b))
 assert max(r[3][3] for r in rows)<2e-5
 assert max(abs(r[2][0]-r[3][0]) for r in rows)<.03
 assert rows[0][3][0]>.95 and rows[1][3][0]>.95
 assert all(r[3][0]<.25 for r in rows[2:5])
~~~
The last assertions are equivalent to the separate executed receipt checks; the trimmed full script has not been rerun. Random polynomial coefficients were [0.43138784,0.38179508,0.18681707] rounded.

Lab prediction: homogeneous nonlinear transmission line or torsional continuum with independently calibrated V, vacuum dispersion, and matched impulse energy and width. Measure center frequency, aperture energy and outward flux; in a candidate periodic localized state also measure period-averaged gradient energy and the constitutive virial deficit. Hardening controls cannot support exact localized periodic states in the stated homogeneous scalar continuum even if linear spectra are identical. Lattice discreteness, heterogeneous potentials, losses, vector fields, boundary confinement and finite-time metastability are outside theorem scope. Constitutive laws, pulse width and energy investigator-selected; no laboratory data or physical universality. No independent prime spectrum.

RESUME HERE: manager audit requested. Distinguish exact SG inverse scattering bound-state content from soft polynomial long-lived pulse by deriving an independent spectral diagnostic or controlled longer-time flux; do not infer asymptotic localization from finite retention or repeat a broad parameter sweep. P1/G1 open. No substantial fundamental discovery.
