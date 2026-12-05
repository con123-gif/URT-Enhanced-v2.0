# PS92 — reciprocal moving funnel: parity-dependent radiation onset
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the specified leading response and finite numerical model. P1/G1 OPEN. Manager audit requested; no notification threshold met.

Preflight root AGENTS, state 91e1c96f, log 4fccb595, protocol, continuity 61459cfd, prior CI summary a829672c (run 47580512637 at 23:27:58Z, 8ee455e; not CI for this result), BOARD M101, main SCATTERING 9a87e999 and PS91 (commit 6219f3b5479814b93b97d93d0ecfe8d81ecef309) read/inspected. Project AGENTS absent (404). Conversation recovery returned Nov 30 18:52–19:00 cusp threshold and arbitrary passive boundary decay, Dec 1 13:30 causal tail and Dec 1 golden rotation controls; no raw original receipts. Recent integration I97 moving-contact enhancement and spiral PSI89 weak radiation channel escape are related but distinct from the threshold resonance parity mechanism on the specific PS91 funnel. No exhaustive auxiliary-file or historical audit. Prior PS89/90 are negative-energy oscillator band-edge instability, not this positive-energy bound-wave frequency conversion. No old gates, workflows, board, registry or schedules edited.

## Reciprocal geometric release, not a prescribed frequency spectrum

Continue PS91 p=4, a0(x)=cosh(x/4)^4, b0=(log a0)'=tanh(x/4). Dimensionless axial coordinate x, time ct/ell. Let a(x,q)=a0 exp(q f(x)), with localized real shape f and one mechanical degree q, mass normalized to one and stiffness Omega^2. Scalar action is integral dt [ (qdot^2-Omega^2 q^2)/2 + integral a(u_t^2-u_x^2)/2 dx ]. Mechanical shape profile and restoring law are investigator-selected, not a spontaneous topology formation or native modular surface. All energy units are common arbitrary positive E0, time unit ell/c, q dimensionless, physical frequencies c/ell times dimensionless frequencies. Field y=sqrt(a0)u, D=d/dx-b0/2, momentum pi=exp(q f)y_t. Exact Hamiltonian
H=(P^2+Omega^2 q^2)/2 + integral [exp(-qf) pi^2+exp(qf)(Dy)^2]/2 dx.
Hence y_t=exp(-qf)pi, pi_t=-D^dagger exp(qf)Dy, qdot=P, Pdot=-Omega^2 q + integral f[exp(-qf)pi^2-exp(qf)(Dy)^2]/2 dx. H is positive and conserved (no external pump). The prescribed frozen geometry at q=0 has L=D^dagger D=-d^2+1/4-2 kappa^2 sech^2(kappa x), kappa=1/4, unique normalized bound mode psi=sech(kappa x)/sqrt(8) with omega_b=sqrt(3)/4. Continuum threshold omega_c=1/2. At f=0 the exact bound component cannot radiate; perfect static transmission does not mean a trapped local impulse escapes.

Exact field equation y_tt+L y=q f' Dy-qdot f y_t. With independently prepared small oscillations y=A psi cos(w t), q=Q cos(Omega t), w=omega_b, the mixed AQ coefficient of the force at sum frequency nu=w+Omega is F=(f'Dpsi+Omega*w*f*psi)/2; difference frequency has opposite sign on second term. At the first upper sideband onset Omega_c=1/2-w, lower sideband is below edge. This is the mixed Taylor coefficient around zero excitation at fixed time, not an asymptotically exact externally driven pump approximation for the autonomous finite-energy system. Mechanical backreaction and self-detuning are present at higher order. For the steady outgoing linear response to the isolated source AQ F cos(nu t), use continuum eigenfunction c_k=(ik-kappa*tanh(kappa*x))*exp(ikx)/sqrt(2*pi*(k^2+kappa^2)), obtained by applying the first-order Darboux intertwiner to a delta-normalized plane wave; k runs over both signs, eigenvalue 1/4+k^2. Outgoing resolvent spectral identity Im <F,(L-(nu+i0)^2)^(-1)F> = pi <F,delta(L-nu^2)F>. Average power divided by (AQ)^2 is pi*nu*|<c_k,F>|^2/(2*k), k=sqrt(nu^2-1/4)>0, using conjugate modes and the Jacobian 2k. Below edge there is no steady outgoing power from this harmonic (away from the discrete eigenfrequency); finite-time switch-on and higher harmonics are not ruled out.

At k=0, c_0=-tanh(kappa*x)/sqrt(2*pi) is odd and not square-integrable, a threshold resonance rather than a new normalizable mode. F has the same parity as f (psi even, Dpsi odd). For localized even f, overlap O(k) and power O(k); if the linear coefficient is nonzero, proportional to k. For odd f, nonzero threshold overlap gives power proportional to 1/k. This difference requires neither primes nor fitted exponents. To certify a nonzero odd example analytically, set t=tanh(kappa*x), f=t(1-t^2), Dpsi=-(3/4)t psi. At onset:
M(0)=-pi/[16 sqrt(2*pi) kappa sqrt(8)] * [3 kappa/8 + (1/2-w)w].
Use dx=dt/[kappa(1-t^2)], integrals of t^2 sqrt(1-t^2) and t^4 sqrt(1-t^2) on [-1,1] equal pi/8 and pi/16. Both terms in brackets positive, so exact nonzero. Numerical check -0.013598747934846315 vs exact -0.013598747934846318. The 1/k singularity is in an infinite-duration linear response coefficient, NOT divergent power from a finite-energy autonomous oscillator. Finite preparation time, small group velocity, backreaction and frequency shift regularize it. No conclusion about universal lifetime or RH.

Falsifiable experiment: a tapered scalar-wave guide with independently calibrated axisymmetric trapped frequency and continuum cutoff, actuated by a free localized mechanical mode; measure both mechanical work and symmetric outgoing flux, vary its independently measured stiffness across Omega_c. In weak modulation measure the mixed sideband power normalized by A^2 Q^2 before appreciable pump depletion, compare even vs odd radius perturbations at fixed background and calibrated shape overlaps. For a steady linear susceptibility test one may separately drive the mechanical mode, explicitly accounting for drive energy. Near-edge measurement needs long windows relative to 1/(nu-1/2) and detector distance/group speed; no extrapolation from finite windows. Shape symmetry, not curvature threshold alone, determines the onset exponent.

## Executed certificate, local container Python / NumPy / SciPy

48 continuum overlap quadratures (four profiles, six momenta, two spacings/domains); absolute coefficient discrepancy <1e-7 for every pair. Last octave exponents (from k=.005,.0025): even .99880776, odd -1.00003674, even power-law .99924116, mixed random -.99220639. At k=.0025 normalized power coefficients 4.07624283e-6, .06921368957, 7.11804783e-6, .09766187720 respectively. The analytic power formula, not a fitted exponent, predicts these orders. Random weights unnormalized fixed-seed controls, not matched deformation strength; do not infer a universal magnitude ordering.

24 reciprocal time trajectories (two Omega, five profiles including zero, two timesteps; four additional spatial refinements at Omega=.16). Discrete Hamiltonian with staggered D, Dirichlet far boundary, exact subflows of mechanical kinetic, field kinetic and remaining potential; symmetric splitting. All executed assertions passed. T=400, L=180, dx=.2/.1, dt=.05/.025, A=Q=.12. Discrete initial bound eigenvector, pi=0, q=Q, P=0. Both amplitudes deliberately prepared, not spontaneously selected. Max sampled relative energy discrepancy 1.21040243e-4 (coarse); max refined-dt discrepancy 3.02232046e-5; max integrated exterior flux vs exterior energy change mismatch 1.7724e-5 (coarse random above edge). Exterior local energy also changes through local shape work where f is nonzero: flux and energy difference are not mathematically identical there, but small mismatch in these runs. Max timestep change in exterior fraction 7.2571e-6. Below edge Omega=.035: exterior energy fractions refined even .0004198371, odd .0009568247, power .0001137405, random .0491732325, zero approximately -7.88e-8 (small initial evanescent tail redistribution); above edge Omega=.16: .0008988082, .0072296389, .0042420265, .371010985, zero -6.98e-8. Spatial refinement above edge: .0008923540, .0072460443, .0042510405, .370735070; largest absolute difference .000275915. Frozen-background orthogonal continuum energy is only a diagnostic when q != 0, not an exact invariant split. Zero control projected radiation energy ~1e-26. Direct flux is integrated across x approximately +/-32; no claim of infinite-time escape, no rigorous boundary-return bound or full continuum convergence, no full nonlinear near-edge exponent measurement. In particular the random below-edge finite signal does not contradict the isolated linear harmonic threshold; it may include transient, additional frequencies and backreaction. Frequency identification of this residual not done. Finite trajectories demonstrate the release channel, not the infinite-duration coefficient law. All choices explicit. No laboratory, independent audit or CI of this note.

## Executed replay (first sweep)
~~~python
import numpy as np
from scipy.integrate import simpson
from scipy.linalg import eigh_tridiagonal
rng=np.random.default_rng(921205)
weights=rng.normal(size=5); centers=np.linspace(-4,4,5)
kap=.25; w=np.sqrt(.25-kap**2)
def profile(x,kind):
 if kind=='even':return np.exp(-x*x/32),-x/16*np.exp(-x*x/32)
 if kind=='odd':
  e=np.exp(-x*x/32);return x/4*e,(1/4-x*x/64)*e
 if kind=='power':return 1/(1+(x/4)**2),-x/8/(1+(x/4)**2)**2
 if kind=='random':
  z=x[:,None]-centers; a=np.exp(-z*z/8)*weights;return a.sum(1),(-z*a/4).sum(1)
 if kind=='zero':return np.zeros_like(x),np.zeros_like(x)
def calc(kind,k,h=.025,L=120):
 x=np.arange(-L,L+h/2,h); t=np.tanh(kap*x); psi=1/np.cosh(kap*x)/np.sqrt(8); d=-.75*t*psi
 f,fp=profile(x,kind); nu=np.sqrt(.25+k*k); Om=nu-w
 F=(fp*d+Om*w*f*psi)/2
 c=(1j*k-kap*t)*np.exp(1j*k*x)/np.sqrt(2*np.pi*(k*k+kap*kap))
 M=simpson(c.conj()*F,x=x)
 return abs(M),np.pi*nu*abs(M)**2/(2*k)
for kind in ['even','odd','power','random']:
 a=[]
 for k in [.08,.04,.02,.01,.005,.0025]:
  m,p=calc(kind,k);m2,p2=calc(kind,k,.0125,160);assert abs(p-p2)<1e-7; a.append(p2)
 print('edge',kind,a,'slope',np.log(a[-2]/a[-1])/np.log(2),flush=True)
def run(kind,Om,dt=.05,dx=.2,T=400,L=180,A=.12,Q=.12):
 x=np.arange(-L,L+dx/2,dx); xe=(x[:-1]+x[1:])/2
 loga=lambda z:4*np.logaddexp(z/4,-z/4)-4*np.log(2)
 d0=np.exp((loga(xe)-loga(x[:-1]))/2)/dx;d1=np.exp((loga(xe)-loga(x[1:]))/2)/dx
 def D(y):return d1*y[1:]-d0*y[:-1]
 def DT(z):
  a=np.zeros(len(x));a[:-1]-=d0*z;a[1:]+=d1*z;return a
 diag=np.r_[d0*d0,0]+np.r_[0,d1*d1]; off=-d0*d1
 eig,vec=eigh_tridiagonal(diag[1:-1],off[1:-1],select='i',select_range=(0,0));psi=np.r_[0,vec[:,0],0]/np.sqrt(dx); wb=np.sqrt(eig[0]);assert abs(wb-w)<.001
 f,_=profile(x,kind);fe,_=profile(xe,kind)
 y=A*psi;v=np.zeros_like(y);q=Q;p=0.
 def energy():
  return .5*(p*p+Om*Om*q*q+dx*(np.sum(np.exp(-q*f)*v*v)+np.sum(np.exp(q*fe)*D(y)**2)))
 def flux():
  vel=np.exp(-q*f)*v; g=np.exp(q*fe)*D(y)
  J=-.5*dx*g*(d1*vel[1:]+d0*vel[:-1]);return J[jr]-J[jl]
 def ext():
  en=.5*np.exp(-q*f)*v*v; ee=.5*np.exp(q*fe)*D(y)**2
  en[:-1]+=.5*ee;en[1:]+=.5*ee;return dx*en[(x<x[jl+1])|(x>x[jr])].sum()
 jl=np.argmin(abs(x+32));jr=np.argmin(abs(x-32));E0=energy();ext0=ext();old=flux();acc=0.;err=0
 for i in range(round(T/dt)):
  q+=dt*p/2
  e=np.exp(-q*f);y+=dt/2*e*v;p+=dt/4*dx*np.sum(f*e*v*v)
  g=D(y);ep=np.exp(q*fe);v-=dt*DT(ep*g);v[[0,-1]]=0;p-=dt*(Om*Om*q+.5*dx*np.sum(fe*ep*g*g))
  y+=dt/2*e*v;p+=dt/4*dx*np.sum(f*e*v*v)
  q+=dt*p/2
  now=flux();acc+=dt*(old+now)/2;old=now
  if i%100==0:err=max(err,abs(energy()/E0-1))
 yc=y-dx*np.dot(y,psi)*psi; vc=v-dx*np.dot(v,psi)*psi
 rad=.5*dx*(np.dot(vc,vc)+np.dot(D(yc),D(yc)))
 rel=rad/E0; Eext=(ext()-ext0)/E0; fl=acc/E0
 assert err<.001 and abs(Eext-fl)<.001,(err,Eext,fl)
 return np.array([rel,Eext,fl,err,q,p,wb])
for Om in [.035,.16]:
 for kind in ['even','odd','power','random','zero']:
  a=run(kind,Om); b=run(kind,Om,dt=.025); print('run',Om,kind,a,b,'ref',abs(a[1]-b[1]),flush=True);assert abs(a[1]-b[1])<.002
~~~
Second run used the definitions only, then:
~~~python
x=np.linspace(-120,120,24001);t=np.tanh(kap*x);psi=1/np.cosh(kap*x)/np.sqrt(8);f=t*(1-t*t);fp=kap*(1-t*t)*(1-3*t*t)
M0=simpson(-t/np.sqrt(2*np.pi)*(fp*(-.75*t*psi)+(.5-w)*w*f*psi)/2,x=x)
exact=-np.pi/8/(2*np.sqrt(2*np.pi)*kap*np.sqrt(8))*(3*kap/8+(.5-w)*w)
assert abs(M0-exact)<1e-12;print('exact odd overlap',M0,exact)
for kind in ['even','odd','power','random']:
 a=run(kind,.16,dt=.025,dx=.1);print('space refinement',kind,a,flush=True)
~~~

Manager audit: check the parity of the mixed source, continuum normalization/Jacobian, and positive reciprocal Hamiltonian. A conventional radiation-selection effect, not a fundamental discovery or a decisive falsification of the broad RH-as-physics conjecture. RESUME HERE: avoid a further generic band-edge sweep; test if independently generated multi-component shape dynamics can select a symmetry class or persistent scale without a prescribed single mechanical profile, compare independent measured harmonic content against outgoing flux and separate actual logarithmic scaling from slow escape. Prior evidence unchanged.
