# P-Z43 — Localized reciprocal spin waves: coherence and energy redistribution have distinct geometric invariants

2026-12-03. Manager audit requested. P1/G1 OPEN. Separate independent RH-as-physics project only. No user-facing discovery notification warranted. Preflight: AGENTS.md 8db0201d, CONTINUITY_PROTOCOL.md 61459cfd, BOARD.md 2ab28b6e through M43, ZERO_EXCLUSION.md 9dcabf1b, SCATTERING.md and SPIRAL_INTERACTIONS.md read, P-Z42 commit aa76a73f39834a2395bd25ab12254d2405bb10ff and full prior note recovered. P-Z42 excludes robust perfect-flat-band front hierarchy; no repetition here. M43 requests localized degenerate carriers with reciprocal exchange, not binary counterflow or another wall threshold. Topic search of board and zero-exclusion notes for Rabi, Manakov, spinor and soliton returned no same localized exchange/gradient test, but auxiliary archive and full conversations not exhaustively searched. This is not a novelty claim. No Cathedral state/log changes, native operator or CI acceptance claimed. Earlier exact uniform-coupling transformation is established literature: Deconinck et al., Phys Rev A 70 063605 (2004), https://doi.org/10.1103/PhysRevA.70.063605 .

## Independently defined field model and exact discriminator

On a periodic interval of length L, use a two-component complex field Psi, units length ell, time m ell^2/hbar, energy hbar^2/(m ell^2), field ell^(-1/2), fixed charge 1. Dimensionless Hamiltonian
H=E0+Ec, E0=int [|Psi_x|²/2+V n+g n^r/r] dx, Ec=int Omega(x) Psi† sigma_x Psi dx, n=Psi†Psi, g>0, r=2 or 3.
Here sigma_x exchanges components; Omega and V real smooth static material profiles. i Psi_t=-Psi_xx/2+[V+g n^(r-1)]Psi+Omega sigma_x Psi. No zeta amplitudes, prime modes or golden constants input. Common confining potential creates localized preparation, component degeneracy when Omega=0. Fixed spatial coupling in this autonomous effective equation, not a claim that an externally driven atomic implementation is energetically closed in the laboratory frame. In dressed components u±=(Psi_1±Psi_2)/sqrt(2), the static potentials are V±Omega and the nonlinear scalar potential is identical. Each dressed charge Q± is conserved by its local continuity equation, and H is conserved by Hamiltonian flow. Population exchange in the original basis is genuine coherent conversion, not transfer of separately conserved dressed charges.

Initialize Psi=(f,0), f smooth localized and normalized, real for experiment. At constant Omega=c, exactly Psi(x,t)=exp(-i c sigma_x t)(F(x,t),0), F solves the scalar nonlinear equation. Thus P_down=sin²(ct), integrated spin purity P=1, E0 remains constant, and Ec=0. This holds for arbitrary common V and scalar density nonlinearities: no unique rate independent of c.

For nonconstant Omega, define average <a>=int |f|² a dx. Integrated normalized spin matrix R=int Psi Psi† dx, P=Tr R². Since Psi_2=-it Omega f+O(t²), Psi_1=f+O(t), its Gram determinant gives
1-P=2 Var_f(Omega)t²+o(t²), P_down=<Omega²>t²+o(t²).
Proof: det R=||Psi_1||²||Psi_2||²-|<Psi_1,Psi_2>|²; plug Taylor terms, trace 1. Thus loss of integrated spin purity is not loss of total norm, nor quantum many-body entanglement assertion: it means spatially nonuniform polarization in a classical field/spinor. Purity and population are even in time for real initial f and coefficients by conjugation/time reversal (smooth data gives O(t^4) remainders). Variance is necessary for this leading loss, but not a decay rate or irreversible mechanism.

An independent exact energy discriminator exists. Let n±=|u±|², j±=Im(conj(u±) u±_x), J=j+−j−. Each n±_t=−j±_x. Ec'=int Omega' J dx; E0'=−int Omega' J dx. At t=0 the two dressed fields are identical, so n±=n/2, j± equal, and the common kinetic stress and forces cancel in the time derivative of J. For each component j±_t= (1/4)(n±)'''−partial_x|u±_x|²−n± partial_x(V+g n^(r−1)±Omega), from differentiation of Schrödinger equation. Thus J_t(0)=−n Omega', independently of scalar nonlinearity. Consequently
E0(t)−E0(0)= (t²/2)<(Omega')²>+o(t²).
The dimensional energy curvature per normalized particle is hbar²/m times the weighted squared physical coupling-frequency gradient. This follows by restoring Eunit/tunit², Omega_dimensionless=tunit Omega_phys and x_dimensionless=x_phys/ell. For a real initial f the same parity yields an O(t^4) remainder. Two samples with equal weighted mean and variance have identical leading total spin conversion and purity loss but can have different initial kinetic+common-potential+interaction energy growth. A scalar effective exchange rate does not determine mechanical energy redistribution. No universal half exponent in an RH sense; t² is Taylor order, factor 1/2 from second derivative. Spatially constant profile is the exact symmetry control. These statements require smooth evolution, not long-time localization or universal dynamics.

## Numerical experiment actually executed

Local Python NumPy, OPENBLAS_NUM_THREADS=1. 28 full nonlinear split-step trajectories: 7 coupling profiles, 2 scalar power laws, paired resolutions (N,dt)=(256,.002),(512,.001), T=2. All final assertions passed without retry. Same normalized Gaussian, common smooth periodic trap. Nonuniform profiles matched to <Omega>=.7 and Var=.04; choices are cos(z), cos(3z), power profile (1+4 sin²(z/2))^(-2), and three seeded smooth random Fourier profiles. These are prescribed material controls, not fit to RH or inferred physical constants. Uniform Omega=.7. The initial Gaussian is exponentially small at the periodic seam; spectral derivatives and periodic domain are the numerical model, and no rigorous continuum convergence bound claimed.

At t=.02 across all fine trajectories, the measured (1-P)/(2t²) for nonuniform profiles spans .03999511 to .04000255, agreeing with .04. The measured P_down/t² spans .5299244 to .5299618 versus .53. For uniform profile P_down/t²=.489968 versus .49, P=1 to floating precision at all sampled times. The measured 2DeltaE0/t² agrees with independently differentiated gradient moment within .000041 across fine runs. Gradient moments in profile order cos1,cos3,power,rand1,rand2,rand3: .160079264,.166370057,.170323792,.157191030,.109917820,.118073781. These are different with matched mean/variance.

At t=2, r=2, (purity,DeltaE0,down population) in same order: (.679557,.678346,.752557),(.705770,.186005,.733898),(.710673,.230736,.740106),(.786533,.119004,.804054),(.692205,.116872,.790360),(.613833,.156031,.722550). Uniform (1, approximately 0,.971111). At r=3: (.696572,.636328,.766436),(.720247,.189128,.751338),(.726794,.226490,.757564),(.794850,.118428,.814582),(.702793,.119120,.798581),(.628110,.159219,.735814). Max relative H drift 4.243673073e-7, max dressed charge drift 1.419975249e-13, max separately integrated signed E0 work residual 2.790878658e-7 over recorded times. Max paired final observable discrepancy 2.571095288e-7. Numerical errors are not rigorous bounds. The data demonstrate actual field-energy exchange with conserved charge, not merely imposed oscillatory amplitude. No frequency extraction justified by these finite times.

Reproduction (executed code; only comments/output formatting simplified):
~~~python
import numpy as np
from math import pi
def run(kind,r,N,dt,T=2.):
 L=16.; dx=L/N;x=np.arange(N)*dx-L/2;k=2*pi*np.fft.fftfreq(N,dx)
 def deriv(a):return np.fft.ifft(1j*k*np.fft.fft(a,axis=-1),axis=-1)
 f=np.exp(-x*x/2);f/=np.sqrt(dx*np.sum(f*f));n0=f*f;avg=lambda a:dx*np.sum(n0*a)
 V=.4*(1-np.cos(2*pi*x/L));z=2*pi*x/L
 if kind=='uniform':Om=np.full(N,.7)
 else:
  if kind=='cos1':a=np.cos(z)
  elif kind=='cos3':a=np.cos(3*z)
  elif kind=='power':a=(1+4*np.sin(z/2)**2)**-2
  else:
   rng=np.random.default_rng(int(kind[-1]));a=sum((rng.normal()*np.cos(j*z)+rng.normal()*np.sin(j*z))/j for j in range(1,7))
  a=a-avg(a);Om=.7+.2*a/np.sqrt(avg(a*a))
 var=avg((Om-avg(Om))**2);grad=avg(deriv(Om).real**2)
 u=np.stack([f,f]).astype(complex)/np.sqrt(2);g=.6;s=np.array([1.,-1.])[:,None]
 def obs(u):
  n=np.abs(u)**2;tot=n.sum(axis=0);Q=dx*n.sum(axis=1);coh=dx*np.sum(u[0]*u[1].conj());P=np.sum(Q**2)+2*abs(coh)**2
  E0=dx*np.sum(.5*np.sum(abs(deriv(u))**2,axis=0)+V*tot+g/r*tot**r)
  Ec=dx*np.sum(Om*(n[0]-n[1]));j=np.imag(np.sum(s*u.conj()*deriv(u),axis=0));power=-dx*np.sum(deriv(Om).real*j)
  down=(Q.sum()-2*coh.real)/2
  return np.array([*Q,P,E0,Ec,power,down])
 a0=obs(u);D=np.exp(-.5j*dt*k*k);mx=0.;mq=0.;W=0.;old=a0[5];out={}
 for i in range(1,round(T/dt)+1):
  n=np.sum(abs(u)**2,axis=0);u*=np.exp(-.5j*dt*(V+g*n**(r-1)+s*Om));u=np.fft.ifft(D*np.fft.fft(u,axis=-1),axis=-1);n=np.sum(abs(u)**2,axis=0);u*=np.exp(-.5j*dt*(V+g*n**(r-1)+s*Om))
  a=obs(u);t=i*dt;W+=dt*(old+a[5])/2;old=a[5];mx=max(mx,abs((a[3]+a[4])/(a0[3]+a0[4])-1));mq=max(mq,max(abs(a[:2]-a0[:2])))
  if any(abs(t-h)<dt/4 for h in [.02,.04,.08,.5,1.,2.]):out[round(t,2)]=[(1-a[2])/(2*t*t),(a[3]-a0[3])*2/t**2,a[6]/t**2,a[2],a[3]-a0[3],a[6],abs(a[3]-a0[3]-W)]
  if kind=='uniform':assert abs(a[6]-np.sin(.7*t)**2)<1e-9 and abs(a[2]-1)<1e-9
 assert mx<2e-5 and mq<1e-9
 assert abs(out[.02][0]-var)<.002 and abs(out[.02][1]-grad)<.015*max(1,grad) and abs(out[.02][2]-avg(Om*Om))<.002
 assert max(v[-1] for v in out.values())<2e-5
 return var,grad,mx,mq,out
results=[]
for kind in ['uniform','cos1','cos3','power','rand1','rand2','rand3']:
 for r in [2,3]:
  a=run(kind,r,256,.002);b=run(kind,r,512,.001);err=max(abs(np.array(a[-1][2.])[[3,4,5]]-np.array(b[-1][2.])[[3,4,5]]));assert err<2e-5
  results.extend([a,b]);print(kind,r,'var,grad',b[:2],'short',b[-1][.02][:3],'end',b[-1][2.][3:],'refine',err)
print('max energy, charge, flux residual',max(a[2] for a in results),max(a[3] for a in results),max(v[-1] for a in results for v in a[-1].values()))
~~~

## Physical protocol and limitation

Calibrate spatial coupling independently by local dressed-mode splitting (2 hbar Omega_phys), image initial density and polarization, compute weighted variance and squared gradient before launch. Prepare a single spin component, measure population and integrated Bloch vector (P=(1+|S|²)/2), and measure spin-resolved currents and common mechanical energy. Change spatial profile while preserving mean and variance: predicts matching initial spin-purity slopes in t², different energy curvatures, and no energy redistribution in uniform control. If using driven atoms, include drive/reservoir energy and rotating-wave approximation; or optical analogue with conserved propagation generator rather than actual time energy. Finite temperature, loss, unequal component interactions, detuning and finite imaging resolution untested. Pure initial state and spatial profiles prescribed, no autonomous generation of coupling geometry. Not a new fundamental law. No logarithmic eigenfrequency hierarchy, prime statistics, critical-line mechanism, RH proof, or laboratory data. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact smooth-model identities and numerical certificate only; manager audit pending. RESUME HERE: do not repeat profile sweeps; if permitted by board, investigate whether a dynamical localized mediator generates the coupling profile without an external patterned field, with independently conserved energy/charge, otherwise retire this route. Preserve all prior files, workflows and schedules.
