# C74 — Independent P-Z65 audit: exact spatial instability during reciprocal three-wave depletion — 2026-12-04

Preflight: AGENTS, research state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, board f7429cea, C73 commit 821df1fd8813db6afe886e364458ece79b5ff2f1. Latest unrelated Cathedral CI summary c43671a5 (13:46Z PASS, not C74). Read P-Z65 exact commit fda0a0918edb9e12b640e417748f8693a774ce48 including original code. No changes to Cathedral queue, gates, workflows or schedules. Historical archives and other specialist notes not exhaustive. Separate user-directed physics lane. Manager handoff below.

Physical hypothesis: a resonant reciprocal wave medium can dynamically generate a logarithmic residence time without arithmetic input, but exact homogeneous depletion might be physically fragile to internal spatial imbalance even with zero net signed charge. Test growing spatial modes versus dispersive stable modes, power-law and seeded random preparations, dispersion-off controls and numerical refinement.

Audit: agree with P-Z65 formal multiple-scale equations, weighting and homogeneous resonant elliptic integral; independent integration at four initial imbalances confirms first depletion. The full PDE approximation is formal; original spatial envelope and homogeneous full-PDE reduction results not independently replayed here. New calculation is a distinct spatial stability certificate.

In normalized units g=4, exact resonance, periodic space, the envelope equations are A_t=i A_xx/2+2i C conj(D), D_t=i D_xx/2+2i C conj(A), C_t=i C_xx/4+i AD/2. Balanced exact orbit A=D=sech(t), C=i tanh(t)/2. For an antisymmetric perturbation A=A0+eta, D=A0-eta, the mediator has zero first-order forcing (product AD changes only at second order). Choose a real standing spatial harmonic cos(kx), coefficient eta=z(t)cos(kx), b=k²/2. Exactly at first order z'=-i b z+tanh(t) conj(z). Put z=x+iy. Then x'=tanh(t)x+b y, y'=-b x-tanh(t)y. Differentiate the first equation: x''=(sech²(t)+tanh²(t)-b²)x=(1-b²)x. This is an exact cancellation for the entire nonstationary orbit, not just its limiting equilibrium. For b>0 reconstruct y=(x'-tanh(t)x)/b. At b=0 the direct equations give x=x0 cosh(t), y=y0 sech(t). Thus exponential amplification exists for b<1 (generic initial data), bounded oscillation for b>1, and generic linear secular growth at b=1 (chosen real initial perturbation has x'(0)=0 and is bounded at equality). No prime data, no zeta amplitudes. In P-Z65 arbitrary coupling g and balanced amplitude a0>0, physical slow-time growth exponent is sqrt((g a0/4)^2-(k²/2)^2) for its normalized dispersion. Critical k²=g a0/2. Changing dispersion or pump amplitude changes the threshold; it is not a universal RH half. The perturbation with nonzero k has zero mean, and for real antisymmetric initial data A=1+eps f, D=1-eps f, mean f=0 gives exactly equal conserved global Manley–Rowe actions, while unstable modes still grow. A finite periodic domain admits growing nonzero modes only if its lowest wave number lies below threshold; k=0 imbalance is excluded by global charge equality for the real perturbation considered. The calculation does not exclude other symmetric sectors or other instability mechanisms. For a small seed eps and fixed small observable amplitude, the linear formula predicts logarithmic residence time proportional to log(1/eps)/sqrt(1-b²); uniform nonlinear validity on the diverging timescale not proved.

Executed independent Python/SciPy locally: seven complex linear integrations, four homogeneous turn integrations, 24 nonlinear periodic envelope integrations (20 resolution/amplitude cases plus 4 controls). All assertions succeeded. At t=8, linear gains for b=0,.25,.75,1,1.25,2,4: 1490.4791613,1165.4027377,108.9761805,1.4142134,1.1324802,1.0094337,.9254666. Max linear relative/absolute normalized discrepancy 6.85e-11. Homogeneous smaller pump d=.5,.9,.99,.9999: predicted peak times 1.68575035,2.28054914,3.35660052,5.64514822 and independently integrated conversion .249999999998,.809999999994,.980099999992,.999800009992. Nonlinear full envelope gains at eps=1e-6, N=128, dt=.005, b=.25,.75,1,1.25,2: 1165.40014,108.97370,1.41392649,1.13252071,1.00940312. Max conserved action absolute discrepancy 3.31e-12; max relative linear prediction discrepancy 2.05e-4; max gain relative refinement discrepancy 6.09e-4. Power-law harmonic control gain 1120.48178 with dispersion, 1490.47714 without; seeded random-phase harmonic control gain 412.032577 with dispersion, 1490.47736 without. Controls have unit RMS initial imbalance, not identical Hamiltonian energy; fixed material coupling and investigator-selected periodic domains, not autonomous geometry. In particular no single logarithmic spectrum follows from continuous pump imbalance. Numerical work integrates nonlinear reduced envelopes, NOT the underlying spatial Klein–Gordon PDE; no laboratory or independent CI replay. Energy conservation is analytic for the reduced equations, numerical invariant measured here is Manley–Rowe action (not measured Hamiltonian drift). The domain length is varied to isolate a single harmonic, so this is a dispersion-law measurement, not finite-size scaling at fixed length.

Reproduction (executed local Python, output condensed):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import ellipk
from numpy.fft import fft,ifft,fftfreq
def rhs(t,z):
 a,d,c=z
 return np.array([2j*c*d.conj(),2j*c*a.conj(),.5j*a*d])
def exact(t,b):
 if b==0:return np.cosh(t)+0j
 s=1-b*b
 if s>1e-14:l=np.sqrt(s);x=np.cosh(l*t);xp=l*np.sinh(l*t)
 elif s< -1e-14:l=np.sqrt(-s);x=np.cos(l*t);xp=-l*np.sin(l*t)
 else:x=np.ones_like(t);xp=np.zeros_like(t)
 return x+1j*(xp-np.tanh(t)*x)/b
for b in [0,.25,.75,1,1.25,2,4]:
 t=np.linspace(0,8,401)
 z=solve_ivp(lambda t,z:-1j*b*z+np.tanh(t)*z.conj(),[0,8],[1+0j],t_eval=t,rtol=1e-11,atol=1e-12).y[0]
 err=np.max(abs(z-exact(t,b))/np.maximum(1,abs(z)))
 assert err<2e-9
 print('linear',b,abs(z[-1]),err)
for d in [.5,.9,.99,.9999]:
 T=ellipk(d*d);a,b,c=solve_ivp(rhs,[0,T],[1+0j,d+0j,0j],rtol=1e-11,atol=1e-13).y[:,-1]
 assert abs(4*abs(c)**2-d*d)<1e-9
 print('turn',d,T,4*abs(c)**2)
def run(b,eps,N,dt,kind='mode',disp=True):
 k0=np.sqrt(2*b) if b else 1.; L=2*np.pi/k0
 x=np.arange(N)*L/N;k=2*np.pi*fftfreq(N,L/N)
 rng=np.random.default_rng(74)
 if kind=='mode': f=np.cos(k0*x) if b else np.ones(N)
 elif kind=='power': f=sum(np.cos(n*k0*x)/n**2 for n in range(1,9))
 elif kind=='random':f=sum(np.cos(n*k0*x+rng.uniform(0,2*np.pi)) for n in range(1,9))/np.sqrt(8)
 f=f/np.sqrt(np.mean(f*f))
 z=np.array([1+eps*f,1-eps*f,np.zeros(N)],complex)
 h=np.exp(-1j*dt/2*np.array([.5,.5,.25])[:,None]*k[None,:]**2) if disp else np.ones((3,N))
 tmax=8.;a0=np.mean(abs(z[0])**2);d0=np.mean(abs(z[1])**2);err=0.;linerr=0.;F=fft(f);B=k*k/2 if disp else np.zeros(N)
 for j in range(round(tmax/dt)):
  z=ifft(fft(z,axis=-1)*h,axis=-1);a=rhs(0,z);d=rhs(0,z+dt*a/2);c=rhs(0,z+dt*d/2);e=rhs(0,z+dt*c);z+=dt*(a+2*d+2*c+e)/6;z=ifft(fft(z,axis=-1)*h,axis=-1)
  t=(j+1)*dt;A,D,C=z;v=4*np.mean(abs(C)**2);err=max(err,abs(np.mean(abs(A)**2)+v-a0),abs(np.mean(abs(D)**2)+v-d0))
  if (j+1)%round(.5/dt)==0:
   pred=np.zeros(N,complex);mask=abs(F)>1e-10
   pred[mask]=[F[i]*exact(t,B[i]) for i in np.where(mask)[0]]
   pred=eps*ifft(pred);actual=(A-D)/2
   linerr=max(linerr,np.linalg.norm(actual-pred)/max(np.linalg.norm(pred),1e-30))
 gain=np.sqrt(np.mean(abs((A-D)/2)**2))/eps
 return np.array([gain, v,err,linerr])
for b in [.25,.75,1.,1.25,2.]:
 for eps in [1e-5,1e-6]:
  a=run(b,eps,64,.01);c=run(b,eps,128,.005)
  assert c[2]<1e-7 and c[3]<.003 and abs(a[0]/c[0]-1)<.003
  print('nonlinear',b,eps,c,'refgain',abs(a[0]/c[0]-1))
for kind in ['power','random']:
 for disp in [True,False]:
  a=run(.25,1e-6,128,.005,kind,disp);assert a[2]<1e-7 and a[3]<.003
  print('control',kind,disp,a)
~~~

Physical discriminator: prepare two equal counter-rotating pumps with small spatially antisymmetric sidebands of independently measured wave number and equal integrated signed charge. Measure local antisymmetric quadrature over time and test x''=(1-b²)x in calibrated slow-time units, including oscillatory, marginal and growing sectors. Distinguish exact linear prediction from nonlinear saturation. Logarithmic delays arise from tunable instability and not intrinsically arithmetic. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped exact linear reduced-model result. P1/G1 OPEN. Manager handoff: accept P-Z65 homogeneous formulas as scoped; do not interpret balanced homogeneous separatrix as robust universal logarithmic clock. A genuinely independent next test would be full reciprocal PDE under localized noise with physical energy accounting and independently selected material, or distinct autonomous spatial hierarchy generation. No substantial fundamental discovery or decisive broad falsification; no user notification.
