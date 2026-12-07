# P-U116 — rotationally invariant vortex instability and logarithmic spiral seed controls
2026-12-07. PHYSICAL IDENTIFICATION PENDING; P1/G1 OPEN. Manager handoff. Preflight AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, CI f2f22d18 (PASS at unrelated 4c0c22d), BOARD 05e57ffc M129 retains screened nonlocal orbital rotation lane. U115 d67c8ac retrieved directly, including replay. Earlier U113–115 Cartesian roots and frozen outgoing amplitudes do not establish localization or stability. Historical search incomplete, no priority claim. This executes U115 next assignment with polar geometry rather than square anisotropy. No protected files, native gates, or schedules changed.

## Physical hypothesis and model
A rotationally symmetric self-confined two-envelope vortex may spontaneously select an angular instability and spiral phase, even without a prescribed orbit or arithmetic spectrum. Use i d_t psi_j = -laplacian psi_j/2 - (K rho) psi_j, rho=sum_j |psi_j|², K=(1-ell² laplacian)^(-q), q=1 baseline. Instantaneous scalar response, symmetric positive kernel. Conserved energy E=sum_j integral |grad psi_j|²/2 - integral rho K rho/2; each component norm and total angular momentum conserved by phase and rotational symmetries. Units as U115, physical time m_phys L0²/hbar, ell measured in L0; physical growth rate gamma hbar/(m_phys L0²). Identical co-rotating components psi_j=f(r)exp(i m theta-i mu t), each norm P, with real f; solve independently for f, mu. No zeta or prime input; chosen P=8 matches U115, then P=24 explicitly chosen to obtain localized vortex. Finite radial disk Dirichlet outer boundary and regular origin; symmetric finite-volume radial Laplacian in u=sqrt(2pi r h) f variables. K evaluated by spectral calculus of radial Laplacian separately in each angular sector.

For common perturbation a exp(i(m+l)theta-i omega t)+conj(b)exp(i(m-l)theta+i conj(omega)t) in stationary frame, BdG matrix B=[[A_+ + C,C],[-C,-A_- - C]], A_±=-radial_laplacian_(m±l)/2 + V - mu, C=-2 diag(f) K_l diag(f). Antisymmetric component perturbation leaves total density unchanged to first order: C=0 and both diagonal blocks self-adjoint, no exponential mode in that sector. B is J-self-adjoint for J=diag(I,-I), hence the indefinite linearized norm is conserved even with complex frequencies. Nonzero imaginary omega yields exponential growth without dissipation or prescribed motion. Sidebands mu±Re(omega) indicate where a real-frequency continuation would be above free threshold, but complex modes are not steady outgoing waves; no flux inferred.

Exact continuum scaling in 2D at fixed norm and q: f_ell(r)=ell^(-1) f_1(r/ell), mu_ell=ell^(-2)mu_1, omega_ell=ell^(-2)omega_1, for corresponding infinite-domain states (or proportionally scaled domains). This follows from Laplacian, density and kernel rescaling, not golden selection. Physical prediction: changing screening length at fixed norm and dimensionless kernel shape should change instability time quadratically; compare angular Fourier amplitudes of a prepared vortex under small calibrated perturbations. A fixed phase spiral perturbation with constant phase l theta+beta log(r/r0), beta=-l theta_g/log(s), advances by theta_g=2pi/phi² when radius is multiplied by s. Compare s=phi,sqrt2,2, straight radial phase and one seeded random beta at equal norm. These are genuine spiral *phase seeds*, not a geometric spiral potential or a self-consistent spiral stationary state.

## Executed experiment
OPENBLAS_NUM_THREADS=1 python /tmp/u116.py in local container, NumPy/SciPy. Final exit 0, 11 stationary profiles, 55 common-sector angular spectra l=1..5 and antisymmetric reality controls, 10 spiral seed projections, two finite-difference checks of the full nonlinear polar RHS, two linear spectral propagations. Initial run timed out in stiff expm_multiply; replaced with spectral replay, not an independent time integrator. Baseline P=8 spread with box: R=16/24 width 8.58305/12.80369, outer quarter norm .07454/.07086, l=2 growth .0291916/.0141987; reject these as evidence of isolated localized vortex. At P=24, R16 N160 root mu=-.82472980, rms width 1.98224576, tail norm 7.82e-12, normalized residual 2.0e-12. l=1 omega=.878662+.305578i, l=2=.645212+.502987i, l=3..5 numerically real. R16 N240 growth l2=.50249463 (relative difference .0009795), R24 N240=.50298682, tail 1.58e-18. Maximum residual across all profiles 8.42e-12. Nonrotating m=0 control no imaginary modes for l=1..5. All antisymmetric spectra real as expected. l=2 unstable despite both real-part sideband energies negative (-.17952,-1.46994); no open real-frequency sideband is necessary for instability. l=1 has one positive real-part sideband (.05393). Not a claim of radiation from growing modes.

Screening controls ell=phi,sqrt2,2 give l2 growth .19191518,.25127189,.12557947 versus baseline .50298682, consistent with ell^-2 within 1%. Power-law kernel exponent q=.75 gives .83066583, seeded smooth positive random spectral multiplier .31562881. No golden preference. Baseline normalized growing-mode coefficient for gold/sqrt2/factor2/radial/random spiral phase seeds respectively .00954450/.00137351/.05583083/.71028508/.00491592; ell=phi gives .00959296/.00104785/.05570654/.71066792/.00497735. Radial nonspiral seed excites instability far more efficiently than any tested spiral seed; not a claim about all initial conditions or long-term behavior. Relative nonlinear RHS directional derivative discrepancies 7.96e-12 and 7.04e-12. Spectral propagation over 3 e-fold times gave growth 20.08553692319 (expected exp(3)); max indefinite norm error 1.50e-14. This replay is algebraically correlated with eigenanalysis, independent derivative check only. All final programmed guards passed. No nonlinear time-evolution saturation, no outgoing boundary, no l=0 or l>5 stability test, no CI replay or laboratory validation. Single random multiplier and beta, selected material norms and kernel, no physical calibration. Radial finite-volume origin singular discretization and finite angular bandwidth remain limitations. No universal threshold, prime spectrum, zeta mode or RH physical law. No literature novelty asserted.

## Executed replay
Run OPENBLAS_NUM_THREADS=1 python u116.py.
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal,eig,eigvals
from functools import lru_cache

def run(N,R,m=1,ell=1,q=1,seed=None,do_seed=False,P=8):
 h=R/N;r=(np.arange(N)+.5)*h;w=np.sqrt(2*np.pi*r*h)
 off=-np.arange(1,N)*h/(h*h*np.sqrt(r[1:]*r[:-1]));d=np.full(N,2/h**2);d[-1]+=R/(h*h*r[-1])
 @lru_cache(None)
 def L(l):return d+l*l/r**2
 @lru_cache(None)
 def K(l):
  e,Q=eigh_tridiagonal(L(l),off);a=(1+ell**2*e)**(-q)
  if seed is not None:
   c=np.random.default_rng(seed).uniform(-.25,.25,4);a*=np.exp(sum(c[i]*np.cos((i+1)*ell*np.sqrt(e)) for i in range(4)))
  return (Q*a)@Q.T
 def V(u):return -(K(0)@(2*u*u/w))/w
 def kinetic(u,l):return .5*(L(l)*u+np.r_[off*u[1:],0]+np.r_[0,off*u[:-1]])
 u=w*r**m*np.exp(-r*r/8);u*=np.sqrt(P)/np.linalg.norm(u)
 for i in range(6000):
  v=V(u);e,z=eigh_tridiagonal(.5*L(m)+v,.5*off,select='i',select_range=(0,0));z=z[:,0]*np.sqrt(P);z*=np.sign(z@u);err=np.linalg.norm(z-u)
  u=.65*u+.35*z;u*=np.sqrt(P)/np.linalg.norm(u)
  if err<1e-11:break
 v=V(u);mu=u@(kinetic(u,m)+v*u)/P;res=np.linalg.norm(kinetic(u,m)+(v-mu)*u)/np.sqrt(P)
 width=np.sqrt(np.dot(u*u,r*r)/P); tail=np.dot(u[r>R*.75],u[r>R*.75])/P
 print('root',N,R,m,ell,q,seed,P,i,mu,res,width,tail,flush=True);assert res<1e-8
 def mat(l):return np.diag(.5*L(l)+v-mu)+np.diag(.5*off,1)+np.diag(.5*off,-1)
 best=None
 for l in [1,2,3,4,5]:
  a,b=mat(abs(m+l)),mat(abs(m-l));C=-2*(u/w)[:,None]*K(l)*(u/w)[None,:];B=np.block([[a+C,C],[-C,-b-C]])
  ev=eigvals(B);idx=np.argmax(ev.imag);omega=ev[idx]; anti=max(abs(eigvals(a).imag).max(),abs(eigvals(b).imag).max());assert anti<1e-10
  print('mode',l,omega.real if omega.imag>1e-7 else None,omega.imag,'side', (mu+omega.real,mu-omega.real) if omega.imag>1e-7 else None,flush=True)
  if best is None or omega.imag>best[0].imag:best=(omega,l,B)
 om,l,B=best
 if do_seed and om.imag>1e-4:
  ev,vl,vr=eig(B,left=True,right=True);j=np.argmax(ev.imag);right=vr[:,j];left=vl[:,j];left=left/np.conj(np.vdot(left,right));
  # independently prepare perturbations with common radial amplitude and log-spiral phase. Projection onto growing mode, not forced frequency.
  phi=(1+np.sqrt(5))/2; theta=2*np.pi/phi**2; rng=np.random.default_rng(116)
  for label,beta in [('gold',-l*theta/np.log(phi)),('sqrt2',-l*theta/np.log(np.sqrt(2))),('power2',-l*theta/np.log(2)),('radial',0),('random',rng.uniform(-l*theta/np.log(np.sqrt(2)),0))]:
   f=u*np.exp(1j*beta*np.log(r/width));x=np.r_[f,np.conj(f)];x/=np.linalg.norm(x);c=abs(np.vdot(left,x));print('seed',label,beta,c,flush=True)
  # Linear dynamics from generic random seed: spectral replay, not independent nonlinear evolution.
  x=rng.normal(size=2*N)+1j*rng.normal(size=2*N);x/=np.linalg.norm(x);t=3/om.imag
  # Independent finite difference of full nonlinear RHS in polar Fourier basis.
  if N<=160:
   th=2*np.pi*np.arange(32)/32; a,b=x[:N],x[N:]; base=u[:,None]*np.exp(1j*m*th);pert=a[:,None]*np.exp(1j*(m+l)*th)+b.conj()[:,None]*np.exp(1j*(m-l)*th)
   def rhs(z):
    F=np.fft.fft(z,axis=1)/32;rho=np.fft.fft(2*abs(z)**2/w[:,None],axis=1)/32
    modes=np.fft.fftfreq(32,1/32).astype(int);Vf=np.column_stack([-K(abs(j))@rho[:,k]/w for k,j in enumerate(modes)]);Tf=np.column_stack([kinetic(F[:,k],j) for k,j in enumerate(modes)])
    return np.fft.ifft(32*Tf,axis=1)+(np.fft.ifft(32*Vf,axis=1)-mu)*z
   e=1e-5;fd=np.fft.fft((rhs(base+e*pert)-rhs(base-e*pert))/(2*e),axis=1)/32;z=np.r_[fd[:,(m+l)%32],-fd[:,(m-l)%32].conj()];fderr=np.linalg.norm(z-B@x)/np.linalg.norm(B@x);print('linearization',fderr,flush=True);assert fderr<1e-7
   y=vr@(np.exp(-1j*ev*t)*np.linalg.solve(vr,x));ratio=abs(np.vdot(left,y)/np.vdot(left,x));J=lambda x:np.vdot(x[:N],x[:N]).real-np.vdot(x[N:],x[N:]).real
   print('growth',t,ratio,np.exp(3),'Jerr',abs(J(x)-J(y)),flush=True);assert abs(ratio/np.exp(3)-1)<1e-6 and abs(J(x)-J(y))<1e-6
 return om,l
if __name__=='__main__':
 phi=(1+np.sqrt(5))/2
 cases=[(160,16,1,1,1,None,False,8),(240,24,1,1,1,None,False,8),(160,16,1,1,1,None,True,24),(240,16,1,1,1,None,False,24),(240,24,1,1,1,None,False,24),(160,16,0,1,1,None,False,24),(160,16,1,phi,1,None,True,24),(160,16,1,np.sqrt(2),1,None,False,24),(160,16,1,2,1,None,False,24),(160,16,1,1,.75,None,False,24),(160,16,1,1,1,116,False,24)]
 results=[run(*c) for c in cases]
 g=np.array([a.imag for a,l in results]);assert g[2]>.4 and abs(g[2]/g[3]-1)<.01 and abs(g[2]/g[4]-1)<.01 and g[5]<1e-7;assert g[1]<.6*g[0];assert abs(g[6]*phi**2/g[2]-1)<.01 and abs(g[7]*2/g[2]-1)<.01 and abs(g[8]*4/g[2]-1)<.01; print("all guards passed")
~~~

Manager handoff / RESUME HERE: distinguish common-channel instability of a localized co-rotating vortex from antisymmetric neutral linear sector, and both from earlier two-center orbital roots. Next distinct experiment: nonlinear angular-mode transfer following the l=2 unstable mode, using polar split-step propagation and conserved norm/energy/angular momentum, verify early growth and test nonlinear saturation or breakup vs equal-norm spiral phase seeds. Avoid generic screening sweeps. This is conventional model physics; no substantial new fundamental discovery or decisive falsification of broader RH-as-physics hypothesis; no notification.