# I123 — reciprocal dimer pulse work and independently calibrated receiver frequency (2026-12-06)

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic response and local numerical certificate; manager audit pending. P1/G1 OPEN. Preflight AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, board M124 e2842edc, manuscript 99326474, obligations 5a4ee01a, I122 bc4f8334. M124 accepts I122 analytically, not independent numerical replay. PSI66 cfb17f6e and PSI67 345185b1 concern transverse saddle return/bifurcation, not signed energy kick into a periodic receiver. Board keyword search for Melnikov and separatrix splitting returned no hits; coupled dimer match was M124 assignment. Recovered conversation summaries include previous localization in coupled oscillators and prime-encoded scattering, but no specific separatrix reciprocal work formula; full historical and auxiliary retrieval incomplete. No priority claim; conventional perturbative Hamiltonian response. No native Cathedral operators, old gates, workflows or schedules touched.

## Model and prediction
Two normalized classical spin/dimer Bloch spheres s1=(x,y,z), s2=(u,v,w), each with bracket convention s'=grad(h) cross s (so h=-x gives z'=-y). Equal action scales S, common physical energy E0, dimensionless tau=E0*t/S. Hamiltonian h=Lambda*z^2/2-x+F(u)+epsilon*z*w, F(u)=-omega0*u+beta*u^2/2. Lambda>1, beta>=0, omega0 positive; epsilon reciprocal interaction in energy units E0. W(u)=-F'(u)=omega0-beta*u. Exact equations:
x'=-(Lambda*z+epsilon*w)*y;
y'=z+(Lambda*z+epsilon*w)*x; z'=-y;
u'=-epsilon*z*v; v'=W(u)*w+epsilon*z*u; w'=-W(u)*v.
Both norms and total h are conserved by cross-product dynamics, global smooth flow on compact product of spheres. Bare receiver energy E2=E0 F(u) and exact work dE2/dtau=E0 epsilon W(u) z v (physical rate multiply E0/S). Interaction energy accounts for source and receiver imbalance. No prescribed external drive.

At epsilon=0 prepare source positive homoclinic orbit of I122, k=sqrt(Lambda-1), A=2k/Lambda, z=A sech(k tau), y=k z tanh(k tau), x=Lambda*z^2/2-1. Receiver u=X fixed with |X|<1, B=sqrt(1-X^2), omega=W(X)>0, v=B sin(omega*tau+theta), w=B cos(omega*tau+theta). For each finite observation interval [-T,T], initialize all epsilon trajectories at the SAME unperturbed state at -T. Smooth dependence gives
lim_(epsilon->0) [F(u(T))-F(u(-T))]/epsilon
= integral_-T^T omega A B sech(k tau) sin(omega tau+theta) d tau.
This is exact first variation of actual reciprocal energy transfer. In the iterated limit T->infinity AFTER epsilon->0:
Q(theta,omega)=pi A B (omega/k) sech(pi omega/(2k)) sin(theta).
Fourier identity follows by substitution r=exp(k tau), then integral sech(k tau) exp(-i nu tau) d tau = (2/k) integral_0^infty r^(-i nu/k)/(1+r^2) dr = pi/k sech(pi nu/(2k)) via Beta/reflection. Odd sine term integrates to zero. Tail of finite-window Q bounded by 4 omega A B exp(-kT)/k. Physical kick to first order is E0 epsilon Q with specified limit ordering; not uniform in T at fixed epsilon. No claim of exact nonlinear homoclinic return, separatrix splitting, chaos, long-term mixing or sustained secular energy transfer.

The signed kick can be reversed by theta->-theta, zero at theta=0,pi. Uniform phase preparations have zero mean and RMS equal to magnitude coefficient /sqrt(2), but no autonomous phase distribution is assumed. For fixed source and receiver radius, amplitude versus calibrated receiver frequency has unique maximum at omega/k=(2/pi)*r*, r* tanh(r*)=1: derivative of r sech r has sign 1-r tanh r and r tanh r strictly increases from 0 to infinity. Numerical root .763739142875128 for omega/k. This number is not a material-independent frequency; k is source saddle rate, tunable with Lambda. Receiver nonlinear dispersion beta changes W away from X but does not change first variation at matched omega. No golden or zeta inputs.

Frequency-resolved observable: first-order physical work waveform divided by E0 epsilon (and using tau as clock) is p(tau)=omega A B sech(k tau) sin(omega tau+theta). Its full pulse Fourier transform at angular nu is
P(nu)=pi omega A B/(2 i k) [ exp(i theta) sech(pi(nu-omega)/(2k)) - exp(-i theta) sech(pi(nu+omega)/(2k)) ].
These are interfering continuous pulse envelopes, not persistent stationary lines. Finite-window error has same tail bound. The frequency centers and width can be shifted independently by receiver calibration and saddle rate, so a logarithmically long saddle residence plus reciprocal work plus nonharmonic pulse spectrum does not uniquely select an arithmetic spectrum in this family. This is a scoped discriminator, not a general no-go or a proof of RH.

Lab prediction: two classical macrospin analogues or dimer simulators with reciprocal imbalance coupling; prepare source near saddle excursion, receiver phase and action independently. Measure receiver energy from calibrated F, pulse work from both trajectories, and frequency response versus omega/k with small positive/negative coupling. Controls: phase inversion, zero coupling, generic inverse-power and random receiver rates, matched local frequency with nonlinear receiver. No fitting to zeta. For actual laboratory finite precision, use finite T formula, then test convergence as coupling decreases; unstable saddle prohibits taking T arbitrarily large first. Independent laboratory validation not done.

## Executed local certificate
Python/SciPy DOP853, 48 full six-component integrations (4 profiles x 3 phases x 2 magnitudes x 2 signs). All programmed assertions passed. Max sampled absolute dimensionless energy error 2.4424906541753444e-15; max sphere norm squared error 9.880984919163893e-15. Max central-difference kick slope discrepancy against finite-window quadrature 3.5041414270242655e-8; max coupling-refinement difference 1.0542261508206252e-7; max finite/infinite kick difference .00029238916511342694; max measured central-average normalized pulse Fourier discrepancy against finite quadrature 1.6741585382545229e-7 across three frequencies per comparison. At theta=pi/2, flat/inverse-power/random/matched nonlinear measured slopes 1.1868072379850325,1.1920728905934208,.5919465767556531,1.1868072372911431 respectively; negative phase reverses these. Theta=0 absolute measured slopes <=3.51e-8. No independent solver replay, CI or laboratory result; finite windows, selected source separatrix and phases, single random draw, arbitrarily chosen control parameters and tolerances, no autonomous preparation or stationary spectral statistics. Numerical errors are diagnostics, not certified uniform error bounds.

~~~python
import numpy as np
from scipy.integrate import solve_ivp, simpson
from scipy.optimize import brentq
rng=np.random.default_rng(123)
L=1.8;k=np.sqrt(L-1);A=2*k/L;X=.3;B=np.sqrt(1-X*X)
profiles={'flat':(k,0.),'inverse_power':(k*2**(-.8),0.),'random':(k*rng.uniform(.5,2.5),0.),'nonlinear_matched':(k,.7)}
max_energy=max_norm=max_slope=max_ref=max_tail=max_spec=0.;count=0
for name,(omega,beta) in profiles.items():
 w0=omega+beta*X
 def H2(x):return -w0*x+beta*x*x/2
 def f(t,s,e):
  x,y,z,u,v,w=s; W=w0-beta*u; g=L*z+e*w; j=e*z
  return [-g*y,z+g*x,-y,-j*v,W*w+j*u,-W*v]
 for phase in [0.,np.pi/2,-np.pi/2]:
  T=7/k; t=np.linspace(-T,T,8193);z=A/np.cosh(k*t);y=k*z*np.tanh(k*t);x=L*z*z/2-1
  v=B*np.sin(omega*t+phase);w=B*np.cos(omega*t+phase)
  s0=[x[0],y[0],z[0],X,v[0],w[0]]
  pred=omega*z*v; integral=simpson(pred,x=t)
  exact=omega*A*B*np.pi/k/np.cosh(np.pi*omega/(2*k))*np.sin(phase)
  tail=abs(integral-exact);max_tail=max(max_tail,tail);assert tail<.012
  F=omega*A*B*np.pi/(2j*k)*(np.exp(1j*phase)/np.cosh(np.pi*(np.array([0.,omega,2*omega])-omega)/(2*k))-np.exp(-1j*phase)/np.cosh(np.pi*(np.array([0.,omega,2*omega])+omega)/(2*k)))
  fs=np.array([0.,omega,2*omega]);finite=simpson(pred[None,:]*np.exp(-1j*fs[:,None]*t),x=t,axis=1);assert np.max(abs(finite-F))<.012
  slopes=[]
  for eps in [2e-6,1e-6]:
   ss=[]
   for e in [-eps,eps]:
    sol=solve_ivp(lambda t,s:f(t,s,e),(-T,T),s0,t_eval=t,rtol=2e-12,atol=2e-14,max_step=.045,method='DOP853');assert sol.success;count+=1
    xx,yy,zz,uu,vv,ww=sol.y;H=L*zz**2/2-xx+H2(uu)+e*zz*ww
    er=np.max(abs(H-H[0]));nr=max(np.max(abs(xx*xx+yy*yy+zz*zz-1)),np.max(abs(uu*uu+vv*vv+ww*ww-1)));max_energy=max(max_energy,er);max_norm=max(max_norm,nr);assert max(er,nr)<1e-9
    ss.append(sol.y)
   slope=(H2(ss[1][3,-1])-H2(ss[0][3,-1]))/(2*eps);slopes.append(slope)
   p=((w0-beta*ss[1][3])*ss[1][2]*ss[1][4]+(w0-beta*ss[0][3])*ss[0][2]*ss[0][4])/2
   spec=simpson(p[None,:]*np.exp(-1j*fs[:,None]*t),x=t,axis=1);se=np.max(abs(spec-finite));max_spec=max(max_spec,se);assert se<.002
  err=abs(slopes[-1]-integral);ref=abs(slopes[0]-slopes[1]);max_slope=max(max_slope,err);max_ref=max(max_ref,ref);assert max(err,ref)<.002
  print(name,phase,'omega',omega,'analytic',exact,'finite',integral,'measured',slopes[-1],'ref',ref)
root=brentq(lambda x:x*np.tanh(x)-1,.1,3);print('peak omega/k',2*root/np.pi)
print('count,energy,norm,slope,ref,tail,spec',count,max_energy,max_norm,max_slope,max_ref,max_tail,max_spec)
~~~

Checkpoint correction: initial committed bracket text reversed the cross-product order; corrected to grad(h) cross s, matching all explicitly stated equations and the executed code. No numerical rerun needed because equations and code were unchanged.

RESUME HERE: manager audit requested for bracket sign, work units, fixed-window derivative, Fourier transform, peak and limit ordering. Do not promote before audit. Next distinct question: physical stationary recurrence statistics in coupled autonomous systems, not another isolated pulse or perturbative kick. No substantial new fundamental discovery or decisive broad falsification; no notification.
