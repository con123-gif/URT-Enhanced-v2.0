# PS67 — nonlinear transverse conversion distinguishes calibrated linearly identical media
2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped model; P1 OPEN. Manager audit requested. No arithmetic-specific discovery.

Preflight: current root AGENTS.md, docs/CONTINUITY_PROTOCOL.md (61459cfddab270c187cf628ed60b84749d290a0c), BOARD.md (first 4500 characters), SCATTERING.md (9a87e9996518b22effdd7c7beec0081ad5611d57, first 10000 characters), full PS66 on current branch (prior commit 0d96dde2168d6e6a4874a1c2e835daad69aa1676). Nested AGENTS 404; full historical conversations and unrelated Cathedral queue/CI not checked. PS66 establishes exact scalar linear horn/graded-guide equivalence and transverse angle reconstruction. New delta: local autonomous nonlinear mode conversion breaks that equivalence if the nonlinear material coefficient is independently calibrated; the equivalence persists for a deliberately transformed nonlinear coefficient. This is not a claim of literature novelty. Related background: https://www.nature.com/articles/srep02009 (analogue transformations in acoustics); not needed for derivation.

## Model, exact law, falsifiable measurement
Dimensionless z in [0,T], T=log 4, angular y periodic 2pi, dimensionless time t=c0*t_phys/b. Horn metric b^2(dz^2+exp(-2z)dy^2), real scalar displacement U and positive local quartic energy with dimensionless coefficient g>0. Action density (dimensionless) e^(-z)[(U_t^2-U_z^2-e^(2z)U_y^2)/2 -g U^4/4]. Dirichlet ends at both z=0,T (closed cavity; deliberately replaces PS66 scattering lead for the autonomous experiment). Set f=e^(-z/2)U. Integrating the cross derivative f f_z produces zero boundary term. Exact transformed dynamics:
f_tt=f_zz+e^(2z) f_yy - f/4 - G(z) f^3, G(z)=g e^z.
Positive conserved energy E=int dz dy [ (f_t^2+f_z^2+e^(2z)f_y^2+f^2/4)/2 + G f^4/4 ]. Integration by parts with periodic/Dirichlet boundaries gives E'=0. No external forcing or prescribed phases after initial preparation. The flat isotropic scalar guide from PS66, v(x)=1+x, z=log(1+x), has inertia 1/v, stiffness v, onsite linear restoring 1/(4v), and local quartic energy G(z) f^4/(4v) per physical dx dy in dimensionless variables. Its optical-coordinate action is exactly the above action. Thus the horn's constant physical quartic law becomes an exponential effective coefficient; the flat guide with G constant has an identical linear spectrum but different nonlinear dynamics. The flat guide with G=g e^z has identical nonlinear dynamics too, including all mode conversions; no curvature identification without independent constitutive calibration. The linear cutoff in flat guide is deliberately inserted as before. This does not establish equivalence for arbitrary real materials.

Choose g=1 in dimensionless units, f(z,y,0)=B(z)(a+c cos y), f_t=0, B=sin(pi z/T), a=.5,c=.4. These amplitudes and geometry are chosen, not fitted or arithmetic-derived. Define C2(z,t)= (1/pi) int_0^(2pi) f cos(2y)dy. Initially C2=C2_t=0. The linear operator preserves angular Fourier number, and the coefficient of cos 2y in (a+c cos y)^3 is 3ac²/2. Therefore
C2_tt(z,0)= -(3/2) a c² G(z) B(z)^3.
For smooth G, local early time C2=-(3/4)ac² G B³ t²+O(t⁴) away from boundaries; for bounded piecewise G use the initial acceleration in L², giving o(t²) remainder there. This yields a direct local nonlinear material probe where B is nonzero; mode conversion cannot occur in the linear control. Physical acceleration of dimensionless C2 is multiplied by (c0/b)², and displacement scale must be calibrated when comparing U vs f. At fixed initial energy, the initial nonlinear angular acceleration profile still distinguishes uniform and exponential G. No need to infer prime frequencies or resonance locations. This is genuine local interaction of transverse channels, but not a constructed noncommuting gauge connection.

## Executed experiment
Local container, OPENBLAS_NUM_THREADS=1 python /tmp/ps67.py, final exit 0. Finite-difference longitudinal grid, FFT transverse derivatives, velocity Verlet time integration to t=.8. 12 runs: two resolutions for horn, deliberately identical matched flat, uniform G, power law G proportional to (1+z)^2, random eight-block G (fixed seed 6701 and same block layout across grids), zero nonlinearity. Uniform, power and random normalized to same initial quartic energy as horn (and same initial linear field/energy). No zeta or prime inputs. Diagnostics: P=int C2 B dz, L2 norm of C2, relative total energy drift, short-time Taylor diagnostic. Output:
64 24 horn 0.00017865712614134686 0.002550550087589218 4.422037487294972e-07 0.0005168353998038931
64 24 matched 0.00017865712614134686 0.002550550087589218 4.422037487294972e-07 0.0005168353998038931
64 24 uniform -4.496486611859204e-05 0.0021264644801212104 4.435355709375699e-07 0.0004873323481583451
64 24 power 0.00022260899852540172 0.002638395139404284 4.4197451620764383e-07 0.0005246577074515501
64 24 random -0.00016850799973392353 0.001800847679648413 4.4418198164031253e-07 0.005937863025605239
64 24 linear 3.5225206998452746e-17 1.592846569442513e-16 4.0700034364959947e-07 1.2242877075242653e-11
128 48 horn 0.00017911175993209197 0.0025493386267170007 1.1056048776492133e-07 0.0005179174872364384
128 48 matched 0.00017911175993209197 0.0025493386267170007 1.1056048776492133e-07 0.0005179174872364384
128 48 uniform -4.436213666210343e-05 0.002124670395491418 1.108936279470285e-07 0.0004883491641697612
128 48 power 0.0002230353815367612 0.002637259000215051 1.1050314030480735e-07 0.0005267616499698267
128 48 random -0.00016711465526654876 0.0018012688252464803 1.1105125863331011e-07 0.015354269909075504
128 48 linear 1.3936720617398943e-17 1.237468074520387e-16 1.0176063669486979e-07 2.5000693793812315e-11

All final programmed assertions passed, including exact initial discrete angular acceleration (absolute max threshold 1e-10), energy drift, no conversion linear, exact equality matched (same operator/code, not independent physical implementation), and uniform/horn projection separation. Initial trial randomized individual grid points and failed finite-time Taylor threshold; replaced with fixed eight-block random control and matched initial energy; excluded discontinuous random case from the smooth-profile finite-time Taylor assertion, explicitly reported its larger error. Spatial/time/angle resolution changed together, not isolated error estimation. Maximum relative energy drift 4.442e-7, fine-grid horn projection positive while uniform and random negative, power positive. No laboratory validation, open lead scattering, dealiased Galerkin convergence certificate, interval validation, independent manager audit, or arithmetic-specific spectrum. Random short-time error increases on refinement because of discontinuities and finite-time smoothing; no universal convergence claim at fixed .01. This is a closed-cavity transient, not a resonance width or hyperbolic spectral gap result.

Reproduction (executed):
~~~python
import numpy as np
T=np.log(4.)
def run(N,Ny,dt,kind):
 h=T/(N+1); z=h*np.arange(1,N+1); y=2*np.pi*np.arange(Ny)/Ny; dy=2*np.pi/Ny
 q=np.fft.rfftfreq(Ny,1/Ny); a=np.exp(z); base=np.sin(np.pi*z/T)
 G={'horn':a,'matched':a,'uniform':np.full(N,a.mean()),'power':(1+z)**2,'random':np.exp(T*(np.random.default_rng(6701).permutation(8)[np.minimum((8*z/T).astype(int),7)]+.5)/8),'linear':np.zeros(N)}[kind].copy()
 if kind in ['power','random','uniform']: G*=np.dot(a,base**4)/np.dot(G,base**4)
 u=base[:,None]*(.5+.4*np.cos(y))[None,:]; p=np.zeros_like(u)
 def lapz(u): return (np.pad(u,((1,1),(0,0)))[2:]-2*u+np.pad(u,((1,1),(0,0)))[:-2])/h**2
 def acc(u): return lapz(u)+a[:,None]**2*np.fft.irfft(-q**2*np.fft.rfft(u,axis=1),n=Ny,axis=1)-.25*u-G[:,None]*u**3
 def energy(u,p):
  uz=np.diff(np.pad(u,((1,1),(0,0))),axis=0)/h; uy2=np.fft.irfft(-q**2*np.fft.rfft(u,axis=1),n=Ny,axis=1)
  return h*dy*(.5*(np.sum(p*p-a[:,None]**2*u*uy2+.25*u*u)+np.sum(uz*uz))+.25*np.sum(G[:,None]*u**4))
 def c2(u): return 2*np.mean(u*np.cos(2*y),axis=1)
 exact=-.5*3*.5*.4**2*G*base**3
 assert np.max(abs(c2(acc(u))-exact))<1e-10
 e0=energy(u,p); maxerr=0.; n=round(.8/dt); dt=.8/n
 short=None
 for j in range(n):
  p+=.5*dt*acc(u); u+=dt*p; p+=.5*dt*acc(u)
  if j+1==round(.01/dt): short=np.linalg.norm(2*c2(u)/(.01**2)-exact)/max(np.linalg.norm(exact),1)
  if j%100==0 or j==n-1: maxerr=max(maxerr,abs(energy(u,p)/e0-1))
 c=c2(u); obs=h*np.dot(c,base); norm=np.sqrt(h*np.dot(c,c));
 assert maxerr<2e-5 and (kind=='random' or short<.01)
 return np.array([obs,norm,maxerr,short])
if __name__=='__main__':
 for N,Ny,dt in [(64,24,.0005),(128,48,.00025)]:
  results={k:run(N,Ny,dt,k) for k in ['horn','matched','uniform','power','random','linear']}
  for k,v in results.items():print(N,Ny,k,*v)
  assert np.array_equal(results['horn'],results['matched'])
  assert results['linear'][1]<1e-12
  assert abs(results['uniform'][0]-results['horn'][0])>1e-4
~~~

## RESUME HERE
Manager audit: local conversion tests distinguish independently calibrated nonlinear coefficients, but they cannot distinguish a matched nonlinear graded guide from the horn. No arithmetic-specific modes. Next single question: with an open guide, does a finite pulse generate an observable outgoing converted spectrum or threshold that differs from energy-matched power-law/random controls, with independent calibration and time/space refinement? Avoid further scalar equivalence exercises if no new physical payoff. No old research, gates, schedules, board or workflows modified.
