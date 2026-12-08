# I154 — Phase-sensitive internal overlap in negative-energy localized reciprocal waves — 2026-12-08

Status: WORK IN PROGRESS / manager audit pending. P1/G1 OPEN. Read root AGENTS, continuity, I153 (blob 098e389d835699b7771d6e7bec976e79f8325a6a), manuscript bf070473, obligations f63ce6b6 and BOARD M155 e0ca41f758afa272ebd864ac97ef8759254a83e5 at parent b5d67bc688c459049001051e4004d9edd8ad1ef3. M155 accepts I153's scoped bound; no independent numerical replay. Current conversation and prior I144–153 summaries available; full older conversations, auxiliary records, unrelated Cathedral log and CI not retrieved. No literature novelty claimed. Distinct from I147 prepared mode cancellation: here the native continuum negative-energy medium and its density-overlap time trace are measured, without selected resonant modes or a soliton.

## Exact matched-invariant discriminator
Use I153's dimensionless model i u_j,t=-Delta u_j/2-h rho_other u_j+b rho_j² u_j, h,b>0. Two launches (v,v) and (v,conj(v)), v=sqrt(rho) exp(i S), real smooth positive localized rho and S. Equal initial densities, component masses, kinetic and total energy; both negative H if selected phase gradient is modest. For radial rho and S even in each coordinate and antisymmetric under coordinate exchange, each component has zero net momentum, angular momentum and dilation moment, hence these also match. Neither launch is a stationary solution by assumption. Let O=int rho1 rho2. Write d=-div(rho grad S). At launch, rho1'=d in both, rho2'=d or -d respectively. In density-phase variables, velocity w=grad S, rho_t=-div(rho w), w_t=-grad(|w|²/2-h rho_other+b rho²-Delta sqrt(rho)/(2sqrt(rho))). At identical initial densities, w_t is unchanged by reversal of that component's velocity. Thus rho_tt=-div(rho_t w+rho w_t) is unchanged, since both rho_t and w reverse. This can also be expressed in current variables to avoid dividing by density near zeros. For smooth rapidly decaying fields permitting differentiation and integration, the exact overlap acceleration difference is

O_same''(0)-O_opposite''(0)=4 int d².

First derivatives both zero because int rho d=0 by exchange symmetry. Therefore O_same(t)-O_opposite(t)=2 t² int d²+o(t²). For Gaussian rho=M_j exp(-r²/w²)/(pi w²), S=c(x²-y²)/2, d=2c(x²-y²)rho/w² and int d²=c² O(0). The prediction is positive for c≠0. This falsifies determination of the entire gauge-invariant overlap trace by the listed conserved scalars and initial density. It does not assert different asymptotic frequencies, or rule out a universal subset of spectral lines. Both preparations obey I153's localization bound at negative H (on regular intervals). No arithmetic amplitude or frequency encoded.

Physical measurement: identical intensity profiles, phase masks with aligned or opposing astigmatic curvature; independently calibrate D,h_phys,b_phys and initial phase gradients. Measure polarization-resolved overlap in time or propagation distance, with equal measured component action, total energy and zero initial momentum/dilation. Predict quadratic separation, coefficient determined by initial current divergence and D (physical d=-D div(rho grad S)). Multiplying D,h_phys,b_phys simultaneously by lambda>0 at fixed initial dimensional fields rescales physical time t->lambda t exactly; all temporal frequencies multiply by lambda. This is a constitutive covariance prediction, not an independent material scaling simulation or a universal frequency. For I153's units, spectral conversion is h0²/b0. A laboratory can vary material/diffraction independently; jointly scaling all coefficients is an ideal control. Loss, anisotropy, polarization conversion, finite resolution or imperfect phase masks invalidate ideal assumptions.

## Executed certificate
Local numpy FFT Strang solver, scipy periodogram, h=b=1, component mass 16, w=3, c=1/16, L=36, T=8. Paired Gaussian, tapered power and seeded random smooth antisymmetric phase controls. Each profile matches H exactly within its aligned/opposite pair, but not between profiles. Two resolutions per pair, 12 trajectories. All assertions passed first executed run. Observed fine results (H, O0, predicted quadratic coefficient, first sampled Taylor ratio, max overlap trace difference, RMS spectral frequency same/opposite in cycles per dimensionless time):
Gaussian -1.04821847,4.52707394,.0353677651,.99993471,.3073080592,.1655822851/.1805649650.
Power -.758033249,3.74792688,.0268494807,.99992662,.2893809287,.1731085690/.1525923013.
Random -1.50188715,4.52707394,.0693685923,.99938162,.0782117948,.1758408059/.1696224561.
All dominant nonzero FFT peaks were at first bin .1243781095 cycles per time, not evidence of a discrete native oscillator. RMS frequencies are detrended Hann-window summaries only; spectral differences are launch-sensitive and do not establish distinct asymptotic eigenfrequencies. Max fine energy/action drift 1.40872703e-6 / 5.44453371e-12, edge mass 1.06940654e-5. Max intergrid trace difference 1.37565688e-5. Fine first sampled Taylor ratios within .00062 of one. Same finite periodic box and solver, joint refinement, one seed, selected coefficients/launch, no independent material variation, CI or laboratory. No prime statistics, zeta frequency matches, or RH physical law established.

Replay (executed local, OPENBLAS_NUM_THREADS=1):
~~~python
import numpy as np
from numpy.fft import fft2,ifft2,fftfreq
from scipy.signal import periodogram
rng=np.random.default_rng(154); coeff=rng.uniform(-1,1,3); c=1/16
def run(N,dt,profile,sign,scale=1.,T=8.):
 L=36.;dx=2*L/N;x=(np.arange(N)+.5)*dx-L;X,Y=np.meshgrid(x,x,indexing='ij');R=X*X+Y*Y; w=3.; k=2*np.pi*fftfreq(N,dx);k2=k[:,None]**2+k[None,:]**2
 a=np.exp(-R/(2*w*w)) if profile!='power' else (1+R/(4*w*w))**-2*np.exp(-R/(16*w*w))
 a*=np.sqrt(16/(dx*dx*np.sum(a*a)));rho=a*a
 phase=c*(X*X-Y*Y)/2
 if profile=='random':phase=c*w*w*sum(b*(np.cos(m*X/w)-np.cos(m*Y/w)) for m,b in enumerate(coeff,1))/3
 v=a*np.exp(1j*phase);u=np.array([v,v if sign==1 else v.conj()])
 def obs():
  r=abs(u)**2;O=dx*dx*np.sum(r[0]*r[1]);K=dx*dx*np.sum(k2*abs(fft2(u,axes=(-2,-1)))**2)/(2*N*N); H=K-O+dx*dx*np.sum(r**3)/3; M=dx*dx*r.sum(axis=(1,2));edge=dx*dx*np.sum(r[:,R>(.8*L)**2]);return O,H,M,edge
 O0,H0,M0,_=obs();assert H0<0,(profile,H0)
 f=fft2(v);jx=np.imag(v.conj()*ifft2(1j*k[:,None]*f));jy=np.imag(v.conj()*ifft2(1j*k[None,:]*f));d=-ifft2(1j*k[:,None]*fft2(jx)+1j*k[None,:]*fft2(jy)).real;pred=2*dx*dx*np.sum(d*d)
 steps=round(T/dt);dt=T/steps;lin=np.exp(-.5j*k2*dt);oo=[];errH=errM=edge=0.
 for i in range(steps+1):
  if i%max(1,round(.04/dt))==0 or i==steps:
   O,H,M,E=obs();oo.append((i*dt/scale,O));errH=max(errH,abs(H-H0));errM=max(errM,max(abs(M-M0)));edge=max(edge,E)
  if i==steps:break
  r=abs(u)**2;u*=np.exp(-.5j*dt*(-r[::-1]+r*r));u=ifft2(lin*fft2(u,axes=(-2,-1)),axes=(-2,-1));r=abs(u)**2;u*=np.exp(-.5j*dt*(-r[::-1]+r*r))
 assert errH<3e-4 and errM<1e-9 and edge<2e-4,(N,profile,errH,errM,edge)
 return np.array(oo),np.array([H0,O0,pred,errH,errM,edge])
if __name__=='__main__':
 for profile in ['gauss','power','random']:
  res=[]
  for N,dt in [(144,.02),(192,.01)]:
   a,ma=run(N,dt,profile,1);b,mb=run(N,dt,profile,-1);assert abs(ma[0]-mb[0])<1e-10
   t=a[:,0];d=a[:,1]-b[:,1];rat=d[1:4]/t[1:4]**2/ma[2];assert abs(rat[0]-1)<.015,(profile,rat)
   out=[]
   for x in [a,b]:
    f,P=periodogram(x[:,1],fs=1/.04,window='hann',detrend='linear');out.append((f[np.argmax(P[1:])+1],np.sqrt(np.sum(f[1:]**2*P[1:])/sum(P[1:]))))
   print(profile,N,'metrics',ma,mb,'Taylor ratios',rat,'maxdiff',max(abs(d)),'freq peak/rms cycles',out,flush=True)
   res.append(np.array([a[:,1],b[:,1]]))
  print('convergence max',np.max(abs(res[0]-res[1])),flush=True);assert np.max(abs(res[0]-res[1]))<.05
~~~

RESUME HERE: manager audit the time reversal of initial current acceleration, matching of momenta/dilation, Gaussian coefficient and finite-window spectral scope. I107 pending. Next distinct test: measure whether a native stationary branch, found by independently calibrated energy minimization rather than frequency targeting, has linearized internal modes robust to initial conditions but sensitive to independently changed material ratios, or retire the wave family if no arithmetic discriminator. Do not equate localization or window peaks with a stable oscillator. No routine notification.
