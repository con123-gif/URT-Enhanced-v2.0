# PSI120 — bound recoil: elastic dark fringe is not an inclusive escape null
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact oscillator form factors and sum rules, perturbative on-shell prediction and finite executed scattering certificate. P1/G1 OPEN. Manager handoff. Preflight AGENTS.md, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, board 525ad66ef (M133), owned SPIRAL_INTERACTIONS.md 63cdcb79, PSI119 cf3ac80c inspected. Native CI a1ba3b22 PASS at 08:12 UTC on 1c20671, unrelated to this new model. Recovered conversation search: 1 Dec Golden Tunnel relative-phase proposal, PSI25 static cancellation, PSI56/57 shared-field/recoil cancellation, PSI118 fixed scatterers and PSI119 unconfined free scatterers; X89/SC59 recoiling mirror clocks, X90/SC60 clock detuning, SC129 molecular receiver transfer. None of the retrieved records supplied this specific on-shell bound-dimer backscatter/elastic-dark versus inelastic-open calculation. Full historical transcripts, auxiliary records and literature priority not exhaustively checked. This is ordinary quantum scattering physics, not a claim of literature novelty. Separate from the microscopic transition spectroscopy lane: actual probe scattering with energy-dependent outgoing momenta and flux.

## Independently specified conservative physical model
Use 1D distinguishable particles, target masses m1,m2 and a harmonic spring binding their signed separation r=d+u. This is a labeled, oriented ideal oscillator, not an impenetrable hard dimer. Probe mass m0, relative coordinate y from target COM, reduced probe mass nu=m0 M/(m0+M), target mass M=m1+m2, internal reduced mass mu=m1 m2/M. Define a=m2/M and b=m1/M. Remove total COM, set hbar=1 and subtract oscillator ground energy. Hamiltonian:
H = p_y^2/(2 nu)+p_u^2/(2 mu)+mu omega^2 u^2/2-omega/2
    + g [f(y-a(d+u))+f(y+b(d+u))].
f is a normalized real Gaussian of width w, g has units energy times length. All masses positive and omega>0. In the laboratory this is translationally invariant and conserves total energy and momentum; no imposed detector phases, no external drive. Inelastic channels emerge from the independent spring stiffness. Numerical settings below are investigator-selected normalized parameters, not fitted physical constants or predictions of their values.

For momentum transfer q (in inverse-length units at hbar=1), target form factor rho_q = exp(i q a r)+exp(-i q b r). With internal state initially ground, exact amplitude into nth oscillator eigenstate is
A_n(q) = [exp(i q a d - eta_a/2)(i sqrt(eta_a))^n + exp(-i q b d - eta_b/2)(-i sqrt(eta_b))^n]/sqrt(n!),
where the square-root notation is for q>=0, eta_a=q^2 a^2/(2 mu omega), eta_b=q^2 b^2/(2 mu omega). For negative q use signed q. Derive by writing u=(c+c^dagger)/sqrt(2 mu omega), BCH normal ordering exp(i v(c+c^dagger))=exp(-v^2/2)exp(i v c^dagger)exp(i v c), then apply to vacuum. Hence each channel has signed cross term proportional to (-1)^n cos(qd). Distinct final internal states are orthogonal: add probabilities across channels, not amplitudes.

Exact fixed-q inclusive sum from completeness:
sum_n |A_n|^2 = 2+2 cos(qd) exp[-q^2/(4 mu omega)].
Independent energy-weighted identity for initial target at rest:
sum_n [q^2/(2M)+n omega]|A_n(q)|^2 = q^2/(2m1)+q^2/(2m2).
Proof: use the ground-state quadratic form identity <rho psi|(H_target-E0)|rho psi>=sum_j (1/(2m_j)) integral |psi|^2 |partial_j rho|^2, by integration by parts with ground state equation, or regulate the COM by a periodic plane wave. Each derivative acts on only its own exponential, giving q^2. The spectral resolution includes recoil kinetic energy. No sign assumption about the cross terms. This identity is for fixed q, not a sum of on-shell cross sections at changing q.

Equal masses give eta_a=eta_b=eta. At qd=(2j+1)pi, even n vanish and odd n have |A_n|^2=4 exp(-eta) eta^n/n!. Elastic amplitude exactly zero, inclusive intensity 2(1-exp(-2 eta)) strictly positive for q!=0 and finite masses/frequency. In rigid-target limit with mu->infinity at fixed omega and d, variance->0 and this inclusive weight vanishes. Unequal masses with equal couplings generally lose the elastic null at the same qd because their two Debye-Waller factors differ. No golden privilege.

## Actual on-shell scattering rather than fixed-q form factor alone
In initial ground-state scattering at relative incident k>0, total relative energy E=k^2/(2nu), open channel n has k_n=sqrt(k^2-2nu n omega)>0. Backscattering momentum transfer magnitude q_n=k+k_n. In first Born, reflection flux
R_n = g^2 nu^2/(k k_n) exp(-w^2 q_n^2) |A_n(q_n)|^2 + O(g^3),
at fixed parameters strictly away from channel thresholds. This follows from outgoing 1D Helmholtz Green kernel -i nu exp(i k_n |y-y'|)/k_n and ratio k_n/k of channel velocities. Fourier of normalized Gaussian is exp(-w^2 q^2/2). At equal masses with 2kd=pi, elastic reflection amplitude has no first-order term (probability O(g^4)), whereas if 0<omega<E, q_1 d lies strictly between pi/2 and pi, so the n=1 odd amplitude contains a nonzero sin(q_1 d/2) and R_1=C g^2+O(g^3), C>0. The weak-coupling ratio R0/R1=O(g^2) is a physical prediction even with reciprocal recoil. If E<omega, all inelastic outgoing flux is forbidden. Elastic suppression need not be exact beyond Born; virtual closed channels affect it. Perturbative expansion assumes fixed nonthreshold k and localized potential; no uniform threshold or infinite-time recurrence inference.

Prediction: calibrated weak probe, symmetric bound pair, tune incident wavelength to geometric elastic cancellation, independently measure outgoing direction/energy and target excitation. Changing g or incident energy discriminates static interference from internal recoil channels. Equal total mass and relative incident k controls with unequal mass ratios; vary spring frequency, and approach heavy-target limit keeping reduced incident mass fixed by changing probe mass. The model can be tested by weak matter-wave scattering on an engineered labeled bound pair; finite-temperature occupations, transverse modes, exchange statistics, dissociation, nonharmonic binding, non-Gaussian form factors and finite linewidth all require separate treatment. Neither the exact sum rule nor the leading Born prediction is an RH-specific threshold. Internal energies are linear in n, not logarithmic prime energies; scattering kinematics modifies phases but does not select arithmetic ratios.

## Executed local certificate
Python NumPy/SciPy /tmp/psi120.py, exit 0, no failed assertions. 16 fixed-q cases, each 41 oscillator amplitudes against independent 128-node Gauss-Hermite matrix-element quadrature (656 amplitudes); max difference 1.576e-15, max absolute zeroth/first moment discrepancy 1.333e-15. 24 discrete multichannel scattering solves (12 mass controls, 9 refinements including repeat baseline, 3 frequency controls) and four further mass-scale solves. Outgoing radiation boundary conditions use exact free discrete dispersion, incident lattice wavenumber 1. Max absolute open flux residual 4.530e-14. This is conservation of the discretized Hermitian model, not proof of continuum convergence. Grid .06 to .03 and oscillator truncation 9 to 13 at equal masses show agreement at approximately 0.2% in elastic probability, 0.09% in first inelastic probability. On-shell Born n=1 coefficient at g=.0025 agrees within 0.18% for all four mass-ratio profiles. At g=.0025, reflected elastic and first-inelastic probabilities:
equal 6.45121503e-11 / 8.68895810e-6;
golden 4.37601725e-7 / 7.73344470e-6;
power 2.31543189e-7 / 8.18356391e-6;
random 1.11745322e-6 / 6.24971849e-6.
Total target mass 8, mass ratios 1, phi, sqrt(2), 2.2202484221497754. Fixed geometry d=pi/2, w=.3, omega=.2, nu=1. Equal-mass reflection slopes between g=.005 and .00125: (4.005276,2.00181175) coarse, (4.0052786,2.00181406) fine, (4.0052528,2.00180332) fine with 13 levels. At omega=.12/.3/.6 first inelastic reflection 6.12535372e-6 / 9.13648100e-6 / 0, last channel closed. Heavy-target mass per constituent 4,16,64,256 at same nu, g=.0025 and omega=.2 gives R1 8.68895810e-6,4.54050053e-6,1.36506753e-6,3.57382014e-7; m R1/g^2=5.56093,11.62368,13.97829,14.63837 approaching finite scale. Last four solves were a separate executed follow-up, with flux assertion. No distinguished golden behavior. Finite numerical model only; no lab or independent audit; no systematic continuum error certificate or arbitrary-energy strong coupling claim.

Replay (Python 3, NumPy/SciPy; equivalent compact code, all operations from executed scripts):
~~~python
import numpy as np
from scipy.special import roots_hermite, eval_hermite, factorial
from scipy.sparse import diags, block_diag, kron, eye
from scipy.sparse.linalg import spsolve
from math import pi
rng=np.random.default_rng(120)
phi=(1+5**.5)/2
D=pi/2; M=8.; nu=1.; w=.2; width=.3
def amplitude(q,n,m1,m2,w):
 mu=m1*m2/(m1+m2); a=m2/(m1+m2); b=m1/(m1+m2)
 A=1j*q*a/np.sqrt(2*mu*w); B=-1j*q*b/np.sqrt(2*mu*w)
 return (np.exp(1j*q*a*D-abs(A)**2/2)*A**n+np.exp(-1j*q*b*D-abs(B)**2/2)*B**n)/np.sqrt(factorial(n))
def sumrules(m1,m2,w):
 mu=m1*m2/(m1+m2); a=m2/(m1+m2); b=m1/(m1+m2)
 nodes,weights=roots_hermite(128); ns=np.arange(41); basis=np.array([eval_hermite(n,nodes)/np.sqrt(2.**n*factorial(n)) for n in ns]); rel=D+nodes/np.sqrt(mu*w)
 err=0.; momenterr=0.
 for q in [.25,1.,2.,3.]:
  form=np.exp(1j*q*a*rel)+np.exp(-1j*q*b*rel)
  gh=basis@(weights*form)/np.sqrt(pi); pred=amplitude(q,ns,m1,m2,w)
  err=max(err,np.max(abs(gh-pred)))
  S=abs(pred)**2; total=2+2*np.cos(q*D)*np.exp(-q*q/(4*mu*w)); moment=q*q/(2*m1)+q*q/(2*m2)
  recoil=q*q/(2*(m1+m2)); momenterr=max(momenterr,abs(S.sum()-total),abs(S@(ns*w+recoil)-moment))
 assert err<2e-12 and momenterr<2e-10
 return err,momenterr
def scatter(m1,m2,w,g,h,levels=9):
 mu=m1*m2/(m1+m2); a=m2/(m1+m2); b=m1/(m1+m2)
 x=np.arange(-12,12+h/2,h); N=len(x); n=np.arange(levels); E=(1-np.cos(h))/h**2
 kh=np.arccos((1-h*h*(E-n*w)).astype(complex)); kh=np.where(kh.imag<0,-kh,kh); z=np.exp(1j*kh)
 nodes,weights=roots_hermite(96); rel=D+nodes/np.sqrt(mu*w)
 B=np.array([eval_hermite(i,nodes)/np.sqrt(2.**i*factorial(i)) for i in n]); f=lambda y: np.exp(-y*y/(2*width**2))/(np.sqrt(2*pi)*width)
 V=np.einsum('aj,xj,bj,j->xab',B,f(x[:,None]-a*rel)+f(x[:,None]+b*rel),B,weights/np.sqrt(pi),optimize=True)
 diag=V*g+np.diag(n*w-E+1/h**2)[None,:,:]; diag=diag.astype(complex)
 diag[0]-=np.diag(z)/(2*h*h);diag[-1]-=np.diag(z)/(2*h*h)
 H=block_diag(list(diag),format='csc')+kron(diags([np.ones(N-1),np.ones(N-1)],[-1,1],shape=(N,N)),eye(levels),format='csc')*(-1/(2*h*h))
 rhs=np.zeros((N,levels),complex); rhs[0,0]=np.exp(1j*x[0])*(np.exp(-1j*h)-np.exp(1j*h))/(2*h*h)
 psi=spsolve(H,rhs.ravel()).reshape(N,levels)
 R=psi[0].copy();R[0]-=np.exp(1j*x[0]); T=psi[-1].copy(); op=E>n*w
 flux=np.where(op,np.sin(kh).real/np.sin(h),0.)
 r=abs(R)**2*flux;t=abs(T)**2*flux
 k=kh.real/h;q=1+k; v=np.sin(kh).real/h; pred=np.zeros(levels)
 pred[op]=g*g*np.exp(-(width*q[op])**2)*abs(amplitude(q[op],n[op],m1,m2,w))**2/(v[0]*v[op])
 err=abs((r+t).sum()-1); assert err<2e-10
 return r,t,pred,err
profiles={'equal':1.,'golden':phi,'power':2**.5,'random':float(np.exp(rng.uniform(.2,.9)))}
print('profiles',profiles)
for name,rat in profiles.items():
 m1=M/(1+rat);m2=M-m1;print('sumrules',name,sumrules(m1,m2,w))
 for g in [.01,.005,.0025]:
  r,t,p,e=scatter(m1,m2,w,g,.06)
  print(name,g,'r0,r1,r2',r[:3],'born',p[:3],'fluxerror',e,'ratio n1',r[1]/p[1]);assert abs(r[1]/p[1]-1)<.07
  if name=='equal' and g==.0025: assert r[0]<1e-3*r[1]
for h,lev in [(.06,9),(.03,9),(.03,13)]:
 rs=[]
 for g in [.005,.0025,.00125]:
  r,t,p,e=scatter(4,4,w,g,h,lev);rs.append(r[:2]); print('refine',h,lev,g,r[:2],r[1]/p[1],e)
 slopes=np.log(np.array(rs[0])/rs[-1])/np.log(4)
 print('slopes',slopes); assert abs(slopes[0]-4)<.15 and abs(slopes[1]-2)<.08
for ww in [.12,.3,.6]:
 r,t,p,e=scatter(4,4,ww,.0025,.06,13);print('omega',ww,'reflected',r[:5], 'born',p[:5], 'unitarity',e)
 if ww>.5: assert np.all(r[1:]==0) and np.all(t[1:]==0)
for mass in [4,16,64,256]:
 r,t,p,e=scatter(mass,mass,.2,.0025,.06,9);print('mass',mass,'ref',r[:3], 'scaled inelastic',mass*r[1]/.0025**2,'flux',e)
print('all assertions passed')
~~~

Manager handoff: closed elastic detector null is not closed inclusive physical escape channel when bound geometry can recoil. Exact fixed-q energy-weighted sum cannot be identified with an on-shell total cross section. Ordinary harmonic recoil produces no autonomous arithmetic spectrum; no notification warranted. RESUME HERE: P1/G1 OPEN. Avoid another harmonic oscillator frequency sweep. Next investigate independently generated continuum escape channels with a dissociable, finite-depth binding well (distinct from microscopic transition spectroscopy), ask whether the breakup threshold introduces material-independent signed spectral cancellation or only ordinary density-of-states scaling, compare rigid and generic/random binding shapes. Check updated board first. Prior records, old native gates/registry/workflows and schedules unchanged.