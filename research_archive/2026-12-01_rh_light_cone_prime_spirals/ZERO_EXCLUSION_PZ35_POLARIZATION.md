# P-Z35 — 2026-12-03 — symmetry-protected two-carrier propagation versus reciprocal polarization sideband generation

Manager audit requested. Preflight: root AGENTS.md 8db0201d, CONTINUITY_PROTOCOL 61459cfd, BOARD M34 (blob 82f66b32; latest relevant assignment: native degeneracy and reciprocal local exchange), OBLIGATIONS a0f1f01a, ZERO_EXCLUSION 9dcabf1b (Z1–Z25), previous lane P-Z34 exact commit 9741a51ed32d5b3917855ded745a556a45203f38. Searched board for spinor/Manakov/SU(2)/polarization collisions, found only C24 unrelated non-Abelian gauge-loop assignment. Prior Z34 two-real-field homogeneous circular orbit and curvature-dependent instability is not this two-carrier momentum-selection experiment. Full separate specialist notes and older discussion transcripts not exhaustively searched; no novelty or literature-priority claim. Separate project, no old gate, CI registry, workflow or schedule changes.

## Native conservative model, exact protection and first leakage coefficient

Use a periodic lattice of N sites with two complex wave amplitudes z_j=(u_j,v_j). This is a classical discrete nonlinear wave (DNLS) Hamiltonian, not a full elastic or electromagnetic carrier equation. Amplitudes dimensionless in a fixed reference action unit; time in a fixed inverse reference frequency, H in reference action times reference frequency. Physical site spacing a_lat is independent of the chosen amplitude a. In dimensionless variables

H=Σ_j [J|z_(j+1)-z_j|² + g n_j²/2 + eta_j d_j²/2],
n_j=|u_j|²+|v_j|², d_j=|u_j|²-|v_j|²,
i dz_j/dt=J(2z_j-z_(j+1)-z_(j-1))+g n_j z_j+eta_j d_j sigma_z z_j.

J>0, g>0, eta_j>=0 guarantee positive energy. H, each component action Q_u,Q_v are conserved. In fact d|u_j|²/dt=-2J Im(conj(u_j)(u_(j-1)+u_(j+1))), and pairing adjacent sites cancels. Same for v. For eta=0 there is a larger U(2) symmetry: the full Gram matrix Σ_j z_j z_j† is conserved since both component vectors evolve with the same instantaneous self-adjoint spatial operator. The linear small-amplitude spectrum is the same for every eta profile, epsilon(k)=4J sin²(pi k/N), with native two-component degeneracy. No fitted arithmetic constants.

Prepare equal-amplitude two-carrier waves, each in an orthogonal polarization, then rotate both polarizations by theta:
z_j=a[e1' exp(i 2pi k1 j/N)+e2' exp(i 2pi k2 j/N)],
e1'=(cos theta,-sin theta), e2'=(sin theta,cos theta).

Then n_j=2a² exactly, d_j=2a² sin(2theta) cos(2pi (k2-k1)j/N). For eta=0, z(t) is exactly the same pair of carriers with phase exp(-i[epsilon(k_i)+2g a²]t), at all amplitudes and times: the nonlinear density is constant. For theta=0 this exact solution holds even with arbitrary eta_j because d_j=0 at all times. Equal norm and orthogonality are deliberate preparations. Rotating the polarization when eta>0 changes the initial interaction energy, so these controls have identical *linear* spectra but not necessarily identical total prepared energy.

Let P_out project out both initial carrier wave numbers in the orthonormal discrete Fourier transform (both components). Define B(t)=||P_out z(t)||²/N. Smooth finite-dimensional Hamiltonian flow gives exact leading coefficient
lim_(t→0) B(t)/t² = ||P_out(eta_j d_j sigma_z z_j(0))||²/N.
All kinetic and scalar onsite terms initially lie in the two-carrier subspace. For uniform eta, with distinct sidebands 2k1-k2, 2k2-k1 modulo N and neither coincident with a carrier, each outside Fourier vector has magnitude sqrt(N) eta a³ |sin 2theta|. Hence
B(t)=2 eta² a^6 sin²(2theta) t²+O(t³).
This is an independently measurable small-time power (occupation) in sidebands, not exponential gain or a universal critical exponent. No transfer between the *global* separately conserved species actions is claimed; energy and action are redistributed among spatial modes. The degenerate pair does not force nonlinear immunity. The susceptibility is determined by measured polarization anisotropy.

Stronger all-time support restriction for uniform eta: set d=gcd(N,k2-k1). The set C={k1+d m modulo N} is closed under k_a-k_b+k_c, so both n z and d_j sigma_z z preserve C, as does the diagonal Fourier Laplacian. Uniqueness implies the exact trajectory stays in C. In the tested N=96,k1=3,k2=15 case this is only eight distinct wave numbers. Nonuniform eta multiplies the nonlinear term in position space and convolves the wave numbers, thus generally destroys this restriction (and translation invariance). This is a concrete local-selection rule, not an emergent prime logarithmic ladder. The finite array has bounded linear frequencies; the nonlinear generated temporal spectrum has not been fully measured. No universal impossibility for other local laws asserted.

## Executed local certificate

Container Python NumPy/SciPy, DOP853; 27 physical-model trajectories (theta=0,pi/8,pi/4; eta=0,.2,.8; uniform, normalized power and seeded random spatial anisotropy), six further tolerance-comparison trajectories. Positive profiles normalized to same RMS. N=96, J=1,g=.7,a=.35,k1=3,k2=15; T=.25; all assertions passed. Maximum relative energy error 8.50763904e-13, species-action error 1.59205982e-13, max relative small-time coefficient discrepancy at t=.00025 1.42751929e-5. At theta=pi/4,eta=.8, uniform/power/random leading coefficients respectively .00235298, .00372254972, .00265852090; measured B(.25) respectively .000145484348, .000226771985, .000161290159. Occupations outside C respectively 3.10775e-30, .000120036269, .0000438604002. Uniform support is exactly invariant analytically; finite simulation residual is numerical, not an error bound on full physical dynamics. Tolerance comparison relative differences in B(T) 8.56250e-10,5.24194e-9,9.87301e-10. No failed runs. These are selected dimensionless preparations/material controls, not inferred physical constants. No lab data or CI replay.

Reproduction (exact executed core):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(20261203)
N=96; J=1.; g=.7; a=.35; k1=3; k2=15
x=2*np.pi*np.arange(N)/N
F=lambda z:np.fft.fft(z,axis=-1)/np.sqrt(N)
mask=np.ones(N,bool);mask[[k1,k2]]=False
coset=(np.arange(N)-k1)%np.gcd(N,k2-k1)==0
profiles={'uniform':np.ones(N),'power':(1+np.arange(N))**(-.5),'random':rng.uniform(.2,1.8,N)}
profiles={k:v/np.sqrt(np.mean(v*v)) for k,v in profiles.items()}
def run(theta,eta,profile,T=.25,rtol=1e-10):
 e=eta*profiles[profile];c,s=np.cos(theta),np.sin(theta)
 z0=a*np.array([c*np.exp(1j*k1*x)+s*np.exp(1j*k2*x),-s*np.exp(1j*k1*x)+c*np.exp(1j*k2*x)])
 def rhs(t,y):
  z=y.reshape(2,N);n=np.sum(abs(z)**2,axis=0);d=abs(z[0])**2-abs(z[1])**2
  return (-1j*(J*(2*z-np.roll(z,1,axis=1)-np.roll(z,-1,axis=1))+g*n*z+e*d*np.array([z[0],-z[1]]))).ravel()
 def energy(z):
  n=np.sum(abs(z)**2,axis=0);d=abs(z[0])**2-abs(z[1])**2
  return J*np.sum(abs(np.roll(z,-1,axis=1)-z)**2)+.5*np.sum(g*n*n+e*d*d)
 ts=np.array([0.,.00025,.0005,.001,T]);sol=solve_ivp(rhs,(0,T),z0.ravel(),t_eval=ts,method='DOP853',rtol=rtol,atol=rtol*.01);assert sol.success
 Z=sol.y.T.reshape(-1,2,N);C=F(Z);p=np.sum(abs(C[:,:,mask])**2,axis=(1,2))/N
 pred=np.sum(abs(F(rhs(0,z0.ravel()).reshape(2,N))[:,mask])**2)/N
 err=max(abs(np.array([energy(z) for z in Z])/energy(z0)-1));q=np.sum(abs(Z)**2,axis=2);qerr=np.max(abs(q/q[0]-1))
 gram=np.array([z@z.conj().T/N for z in Z]);gramerr=np.max(abs(gram-gram[0]));outside=np.sum(abs(C[-1,:,~coset])**2)/N
 if pred>1e-15: assert abs(p[1]/ts[1]**2/pred-1)<.002
 else: assert max(p)<1e-22
 if profile=='uniform':
  exact=2*eta**2*a**6*np.sin(2*theta)**2
  assert abs(pred-exact)<1e-13
  assert outside<1e-22
 assert err<1e-8 and qerr<1e-8
 return pred,p[-1],outside,err,qerr,gramerr,p[1]/ts[1]**2
rows=[]
for theta in [0,np.pi/8,np.pi/4]:
 for eta in [0,.2,.8]:
  for profile in profiles:
   r=run(theta,eta,profile);rows.append((theta,eta,profile,r))
for row in rows:
 if row[0]==np.pi/4 and row[1]==.8:print(row)
print('cases',len(rows),'energy/charge',max(r[3] for *_,r in rows),max(r[4] for *_,r in rows))
print('leading error',max(abs(r[6]/r[0]-1) for *_,r in rows if r[0]>1e-15))
for profile in profiles:
 a1=run(np.pi/4,.8,profile,rtol=1e-9);b=run(np.pi/4,.8,profile,rtol=1e-12)
 print('refine',profile,abs(a1[1]-b[1])/b[1]);assert abs(a1[1]-b[1])/b[1]<1e-6
~~~

Physical prediction: on a two-polarization conservative coupled-mode lattice, measure bare dispersion, total-density and polarization-dependent nonlinear frequency shifts independently. Launch two equal-action orthogonally polarized carriers at known momenta, rotate both internal polarizations at fixed carrier actions, release. Measure Fourier sideband occupations versus time, rotation angle and amplitude; test t² sin²(2theta) a^6 with coefficient 2 eta² in uniform medium. Calibrate actual losses, dispersion, validity of slow-amplitude Hamiltonian and input preparation; compare uniform and matched-RMS patterned anisotropy. A full physical test must distinguish spectral occupation from energy and count all modes, not just a single port. No universal critical line or prime statistics independently recovered. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact finite-model statements and executed numerical checks. P1/G1 OPEN. No notification warranted. RESUME HERE: retire simple internal degeneracy/translation selection as sufficient arithmetic generator; a distinct follow-up would need a local dynamics creating the *momentum-selection structure itself* rather than imposing initial carriers or patterned coefficients. Coordinate with manager/prime geometry/spiral computation to avoid duplicate composition or transfer sweeps. No claim on H(s) tail estimate.
