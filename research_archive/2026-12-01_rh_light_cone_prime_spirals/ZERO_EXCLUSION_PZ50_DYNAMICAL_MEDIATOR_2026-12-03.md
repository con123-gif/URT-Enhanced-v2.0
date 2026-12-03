# P-Z50 — Dynamical screened mediator and relative-mode inertia
2026-12-03. P1/G1 OPEN. Exact finite-dimensional relative-mode theorem CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; local numerical experiment, independent audit requested. No routine notification.

Continuity: root AGENTS 8db0201d, RESEARCH_STATE 88bfe9fe, log b8574ef0, protocol ca67d897, continuity 61459cfd, BOARD e51ab789 through M51, ZERO_EXCLUSION 9dcabf1b, URT_SPIRALS bf50a2e6 checked (selected relevant ranges); P-Z49 commit f7efb835c44e79f2ec41aa647db9f1f62b6b63a5 read in full. P-Z49 excludes a selected stationary spacing in local unimodal coupling class; the optical lane plans screened instantaneous transverse response and orbital motion, whereas here the object is the temporal inertia of a reciprocal massive propagating mediator in the 1D symmetric relative sector, not optical orbital binding. M51 chiral holonomy is distinct. Earlier transcripts and all auxiliary peer files not exhaustively inspected. Latest unrelated Cathedral CI PASS 7e17baf at 20:56 UTC, not a check of this result. No protected files, board, schedule, gates, prior notes or registry changed. Standard Yukawa attraction is established physics (M. Kachelriess, Free scalar field, https://doi.org/10.1093/oso/9780198802877.003.0003); no literature novelty claim.

## Physical model and exact result
Use length ell, wave speed c, time ell/c, energy E0; all displayed coordinates and coefficients dimensionless, relative mechanical mass unit E0/c^2. Two rigid symmetric sources at +/-d/2 with equal masses (reduced mass mu); same long-range scalar charge, opposite short-range scalar charges. Two positive-energy Klein–Gordon fields, with mass wave numbers m1,m2, independently calibrated couplings. Finite periodic box, Fourier Galerkin truncation; the reflection-symmetric sector (long even, short odd, particle center fixed) is invariant by symmetry. Constant mode for long field independent of d, omitted in its equilibrium; short constant mode zero. Orthogonal Fourier coordinates u, diagonal A=diag(k^2+m_i^2)>0, source vector J(d). Hamiltonian
 E = mu*d_dot^2/2 + |u_dot|^2/2 + u^T A u/2 - J(d)^T u.
Equations mu*d_ddot=J'(d)^T u, u_ddot=J(d)-Au. Energy derivative vanishes exactly by substitution. This is a reciprocal field with finite propagation speed before Galerkin truncation; the rigid-body motion is nonrelativistic, not a full relativistic field theory. No external trapping or imposed pitch.

Static elimination yields u0=A^-1 J(d), U(d)=-J^T A^-1 J/2. At U'=0 let p=J', K=U''=-J''^T u0-p^T A^-1 p. On the infinite line for unit point long charges and opposite short charges of magnitude g, the Green function is exp(-m|x|)/(2m) (solve derivative jump), so after removing constant self-energies V(d)=-exp(-m1*d)/(2m1)+g^2 exp(-m2*d)/(2m2). Single long channel is strictly attractive for d>0; adding the short channel with m2>m1 and g>1 gives d*=log(g^2)/(m2-m1), with positive V''=(m2-m1)exp(-m1*d*)/2. Continuous tunability, not arithmetic. For smooth extended sources actual U is used, not the point approximation. Finite-ring truncation can perturb monotonicity; single-channel numerical checks only at specified d.

At an equilibrium with K>0, the potential Hessian in (d,u) is [[-J''^T u0,-p^T],[-p,A]], with Schur complement K>0: strict local minimum in the symmetric sector. Completing the square in energy also gives local Lyapunov stability there (finite-dimensional, positive kinetic masses, local minimum; not asymptotic capture). For a mode e^{i omega t}, lambda=omega^2<min A, elimination gives delta u=(A-lambda)^-1 p delta d. Therefore the exact scalar dispersion law is
 K = lambda [mu + sum_j p_j^2/(A_j (A_j-lambda))].
The bracket is a positive frequency-dependent added inertia. If 0<K/mu<min A, the RHS is strictly increasing from zero and is >=K at lambda=K/mu, proving a unique positive root with lambda<=K/mu, strict when p!=0. No other eigenvalue can lie below min A (a zero-d coordinate would require lambda in spec A); hence lowest relative mode. This is a physically discriminating prediction: static stiffness alone overestimates the dynamical frequency, and field dressing depends on the measured mediator gap and source form factor. Low-frequency expansion gives mass increment sum p_j^2/A_j^2. The proof is not valid across a propagating continuum threshold; radiation, other symmetry sectors and nonlinear capture are not established. The two constitutive channels and charges are prescribed, sources rigid rather than autonomously formed; nothing here selects primes or H tail. A continuum proof of infinite-domain normal modes is not supplied; point-source equilibrium formula is exact static only.

## Execution
Local Python/NumPy/SciPy; 12 baseline trajectories (L=80,N=320 modes per field) and three paired larger-domain/higher-cutoff trajectories (L=100,N=640), each two periods of the exact predicted weak mode, 501 observations, DOP853. Independent symmetric mass-normalized Hessian eigensolve matched scalar roots within 1e-10 for all 15. Three static single-channel controls at six separations each, all attractive. Gaussian, power-law Fourier envelope (real-space exponential), and seeded positive Gaussian-mixture controls. Parameters investigator-selected, no fit or zeta input. At g=2,m2=1.5,mu=4, Gaussian d=1.46629301, K=.242605816, naive frequency .246275159, dynamic .237308729; power d=1.53862061, dynamic .228937023; random d=1.48208561, dynamic .236808679. Across 15 runs frequency reduction 1.66965314%–3.64081806%; max absolute sampled energy drift 1.5054624213917123e-13, max displacement error relative to .02 initial mode amplitude .017871521332157858 (finite-amplitude nonlinear deviation from linear prediction). All final assertions passed. Refinement changes in static d,K,naive,dynamic frequency individually <.002; power K remains most cutoff-sensitive (.000793075). Preliminary N=160 baseline and L=100,N=300 comparison failed the predeclared .002 criterion for power envelope (d discrepancy .00418897, K .00346950); retained as failure, increased cutoffs rather than loosening tolerance. No claim of a rigorous numerical error enclosure or laboratory validation. Two-period trajectory starts with dressed mode, not arbitrary initial state or capture test.

Operational prediction: calibrate static U'' from quasistatic separation force, independently measure reduced mass, wave gaps and source Fourier profile; displace slightly about a two-range equilibrium and measure oscillation and mediator amplitude/phase. Compare to instantaneous-elimination frequency, vary mass and field gaps, remove short repulsive channel, use matched smooth and power-spectrum sources. A low mode above sqrt(K/mu) would falsify the stated reciprocal passive model under its hypotheses. Finite width, nonlinear amplitude, asymmetry, dissipative or velocity-dependent coupling are separate possible explanations. No RH implication.

Exact executed final reproduction (OPENBLAS_NUM_THREADS=1 python script.py):
~~~python
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
from scipy.linalg import eigh
rng=np.random.default_rng(501203)
weights=rng.uniform(.1,1,4);weights/=weights.sum();widths=rng.uniform(.12,.28,4)
def model(L=80.,N=160,kind='gauss',g=2.,m2=1.5,mu=4.,short=True):
 k=2*np.pi*np.arange(1,N+1)/L
 if kind=='gauss': f=np.exp(-.5*(.2*k)**2)
 elif kind=='power': f=1/(1+(.2*k)**2)
 elif kind=='random': f=np.sum(weights[:,None]*np.exp(-.5*(widths[:,None]*k)**2),axis=0)
 A=np.r_[k*k+.5**2,k*k+m2*m2]; C=2*np.sqrt(2/L)*f; G=g if short else 0.
 def src(d):
  z=k*d/2; J=np.r_[C*np.cos(z),G*C*np.sin(z)]; jp=np.r_[-C*k/2*np.sin(z),G*C*k/2*np.cos(z)]; jpp=-np.tile(k*k/4,2)*J
  return J,jp,jpp
 def stat(d):
  j,p,pp=src(d);return -p@(j/A),-pp@(j/A)-p@(p/A)
 return A,src,stat,mu

def run(L,N,kind,g,m2,mu,short=True,do_time=True):
 A,src,stat,mu=model(L,N,kind,g,m2,mu,short)
 if not short:
  vals=[stat(d)[0] for d in [.5,1,2,3,5,7]];assert min(vals)>0;return vals
 d=brentq(lambda d:stat(d)[0],.5,7); j,p,pp=src(d);K=stat(d)[1];assert K>0
 naive=K/mu;assert naive<.25
 lam=brentq(lambda z: K-z*(mu+np.sum(p*p/(A*(A-z)))),0,naive)
 # independent generalized symmetric Hessian, mass normalized
 D=np.diag(np.r_[-pp@(j/A)/mu,A]);D[0,1:]=-p/np.sqrt(mu);D[1:,0]=D[0,1:]
 ev=eigh(D,subset_by_index=[0,0],eigvals_only=True)[0];assert abs(ev-lam)<1e-10
 # start in full coupled linear eigenvector; particle displacement 0.02 or 0.04
 if not do_time:return np.array([d,K,np.sqrt(naive),np.sqrt(lam)])
 eps=.02;u0=j/A+eps*p/(A-lam);y0=np.r_[d+eps,0.,u0,np.zeros_like(A)]; n=len(A)
 def rhs(t,y):
  d,v=y[:2];u=y[2:2+n];w=y[2+n:];J,P,_=src(d);return np.r_[v,P@u/mu,w,J-A*u]
 def energy(y):
  d,v=y[:2];u=y[2:2+n];w=y[2+n:];J,_,_=src(d);return .5*(mu*v*v+w@w+(A*u)@u)-J@u
 T=2*np.pi/np.sqrt(lam);s=solve_ivp(rhs,(0,2*T),y0,method='DOP853',rtol=2e-11,atol=2e-13,max_step=.07,t_eval=np.linspace(0,2*T,501));assert s.success
 err=max(abs(energy(y)-energy(y0)) for y in s.y.T)
 pred=d+eps*np.cos(np.sqrt(lam)*s.t);mis=max(abs(s.y[0]-pred))/eps
 assert err<1e-8 and mis<.12,(err,mis)
 return np.array([d,K,np.sqrt(naive),np.sqrt(lam),err,mis])
if __name__=='__main__':
 rows=[]
 for kind in ['gauss','power','random']:
  for g,m2,mu in [(1.7,1.5,4.),(2.,1.5,4.),(2.,1.8,4.),(2.,1.5,8.)]:
   a=run(80,320,kind,g,m2,mu);rows.append(a);print(kind,g,m2,mu,a,flush=True)
  print('single',kind,run(80,320,kind,0,1.5,4.,False),flush=True)
 ref=[]
 for kind in ['gauss','power','random']:
  a=run(100,640,kind,2.,1.5,4.);ref.append(a);print('ref',kind,a,'delta',a-rows[4*['gauss','power','random'].index(kind)+1],flush=True)
  assert max(abs(a[:4]-rows[4*['gauss','power','random'].index(kind)+1][:4]))<.002
 rows=np.array(rows+ref); print('FINAL',len(rows), 'max energy',rows[:,4].max(),'max normalized mismatch',rows[:,5].max(), 'freq reduction range',min(1-rows[:,3]/rows[:,2]),max(1-rows[:,3]/rows[:,2]))
~~~
RESUME HERE: do not further sweep static binding. The first unpaid physical question is whether mode persistence survives access to the propagating field continuum. Derive the infinite-line retarded self-energy and threshold spectral weight in the relative sector, independently check symmetry selection of the radiation channel and compare to generic power/random form factors; coordinate with PG BIC and SC52 to avoid duplicate forced-source tests. No arithmetic selection established. Manager audit requested for Schur complement, threshold restriction, and finite-amplitude limitations. No substantial fundamental physical discovery or decisive general falsification.
