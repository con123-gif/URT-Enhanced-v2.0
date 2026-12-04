# P-Z54 — Finite deformation modes cannot cancel an unlimited harmonic cascade in a separable reciprocal source
2026-12-04. P1/G1 OPEN. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped obstruction). Manager audit requested. No routine notification.

Continuity: root AGENTS (8db0201d), excerpts of state/log/protocol/continuity (d5399d3e/65e391bc/ca67d897/61459cfd), BOARD f81f1154 through M55, ZERO_EXCLUSION 9dcabf1b, prior P-Z53 complete commit 255371ab6d6deaf411984d7475c162fa746dba7a. P-Z53 rigid geometry has incompatible second-harmonic requirements in two open channels. This run adds independent dynamical deformation coordinates, not another rigid source sweep. It is a reduced oscillator model, not a derivation of autonomous field solitons; the latter remains outstanding. Related higher-harmonic breather radiation is established physics, e.g. https://doi.org/10.3390/e26090756. No novelty claim for the general mechanism. Latest separate Cathedral CI summary 50417d19 reports PASS at 01:09:52Z, run 47237151743, not a test of this result. Full historical transcripts and all auxiliary specialist files not retrieved. Old gates, archive, schedules, registry and workflows unchanged.

## Model
Dimensionless units length ell, time ell/c, energy E0; x and y are generalized dimensionless source displacements; frequencies in c/ell. x scalar, y real finite-dimensional deformation vector, M positive definite mass, K positive definite stiffness. Independent massive scalar continua i, k>0, A_i=k²+m_i², m_i>0. Separable source J_i=f_i(k)[(Gy)_i+b_i x²], nonzero vector b. f_i real, sufficiently decaying and nonzero at each open harmonic wavenumber. For the numerical experiment y has two coordinates, G is invertible 2x2, M=I.

Hamiltonian E=xdot²/2+w0² x²/2+kap x⁴/4+ydot^T M ydot/2+y^T K y/2+sum_i integral (udot_i²+A_i u_i²)/2 - sum_i integral J_i u_i.
Let r_i=integral f_i u_i. Equations xddot=-w0² x-kap x³+2x b^T r, M yddot=-K y+G^T r, uddot_i=J_i-A_i u_i. Direct differentiation gives energy conservation. Let R0=diag integral f_i²/A_i. Complete the square in u and y: require S=K-G^T R0 G positive definite and kap/4 > b^T [R0+R0 G S^-1 G^T R0] b/2. Then energy is bounded below by a positive quartic in x, quadratic in x,y (in shifted variables), nonnegative kinetic and field square. This ensures a genuinely stable energy model, not a negative-mass or unbounded-potential trick.

## Exact scoped no-periodic-branch theorem
Assume kap>0, finite-energy regular periodic solution of frequency nu>0 with x(t+pi/nu)=-x(t), y(t+pi/nu)=y(t), and 2nu>max_i m_i. Every nonzero even harmonic l of the source is inside every propagation continuum. For an even l, field Fourier coefficient U_i,l(k)=f_i(k)[(G y_l)_i+b_i (x²)_l]/(A_i-(l nu)²). Its numerator must vanish at k=sqrt((l nu)²-m_i²), else it is not in L². Positive m_i and finite field energy imply L²; homogeneous solutions supported only at an isolated k cannot be L². Because f_i at that root is nonzero and the bracket is independent of k, the entire bracket vanishes and U_i,l=0. Odd source harmonics are zero by symmetry, and there is no nonzero L² homogeneous field solution at any frequency, including a threshold. Thus u is time independent.

It follows that for l!=0, (K-(l nu)² M)y_l=0. Since M>0 and y has only finitely many degrees of freedom, y has finitely many nonzero harmonics. For every other even l!=0, b(x²)_l=0, hence (x²)_l=0 since b!=0. Therefore z=x² is a finite trigonometric polynomial. With the field static, the x equation reduces to the autonomous Duffing oscillator xddot=-a x-kap x³, a=w0²-2 b^T r0 (sign unrestricted). Its first integral C=xdot²/2+a x²/2+kap x⁴/4 gives zddot=4C-4a z-3kap z². If z is nonconstant with highest positive Fourier index N, z² has a nonzero coefficient z_N² at 2N while zddot and z have none. Contradiction. Hence z is constant. Continuity and half-wave antisymmetry then force x=0.

The theorem excludes nontrivial x oscillations in this symmetry sector regardless of the finite number of deformation coordinates, even when the radiation cancellation matrix has full rank at a selected harmonic. It does not exclude other symmetry sectors, continuum internal deformation modes, k-dependent nonseparable source geometry, zeros of the form factors, different potentials, finite-energy quasiperiodic states or finite-amplitude regimes with closed channels. It is not a general breather no-go or a long-time decay estimate.

## Exact linear receiver prediction
Treat x²'s real-amplitude harmonic C at Omega as a calibrated input to the y/field subsystem. Retarded R(Omega)=diag integral f_i²/[A_i-(Omega+i0)²]. Y=(K-Omega² M-G^T R G)^-1 G^T R b C. Set F=G Y+b C. Outgoing power coefficient P/|C|²=(Omega/2) sum Im R_i |F_i/C|². All open channels with f_i(k_i)!=0 give positive weights Im R_i=pi f_i(k_i)²/(2k_i). For invertible G and C!=0, P=0 iff Y=-G^-1 b C and (K-Omega² M)G^-1 b=0, provided response is invertible. In this case the response is indeed invertible when all channels open: Im(-G^T R G) is negative definite. Thus tuning an independent bare elastic resonance can exactly cancel the second harmonic, but merely adding enough coordinates to solve the kinematic cancellation equations is insufficient. At other frequencies the residual persists; the theorem prevents perfect all-harmonic cancellation of a nonlinear autonomous oscillation even at exact tuning.

## Executed experiment
Local Python NumPy/SciPy, code below. Controls are Gaussian, generic power-law and seeded positive Gaussian mixture; no prime spectrum or zeta amplitudes in the Hamiltonian. Model constants investigator-selected; exact second-harmonic resonance deliberately tuned by K, detuned control +0.1; not spontaneous resonance selection. Spectral calculation: 3 profiles x 2 detunings x 2 cutoffs x 3 frequencies = 36 outgoing responses plus 12 static stability checks. Independent mechanical residual <=1.49e-16. Smallest static quartic stability margin .171502897; largest spectral refinement difference 1.773e-8. At Omega=2 tuned P/|C|² is roundoff <=3.50e-30, detuned .0294037679–.0388722946. Tuned at 2.06 gives .0591533545–.0698518603 and tuned at 4 gives .00591142330–.0160968867, per unit C amplitude squared. The latter is a calibrated harmonic response, not an assertion of an autonomous fourth-harmonic amplitude or radiation rate.

Autonomous finite continuum quadrature: 3 profiles x 2 detunings x 2 initial x amplitudes (.1,.3) x 2 k-grid resolutions =24 trajectories, all assertions passed. t<=30, k cutoff 24, dk=.1 and .05, DOP853. Initialize y and u at leading-order static plus tuned dark preparation, identical construction for detuned controls. Maximum relative energy drift 6.169e-15; largest paired resolution discrepancy 5.26e-13 in reported observables. At amplitude .1, tuned measured x frequency approx 1.002636; mean last 500 samples dynamic field energy fraction 4.03e-5–4.51e-5 vs detuned .00630–.00763. At amplitude .3, tuned frequency 1.02555–1.02611 and energy fraction .02354–.02636 vs detuned .01662–.02057: deliberately tuned cancellation can become WORSE than the detuned control once hardening shifts frequency. No zero radiation in finite-time trajectories asserted. Dynamic field energy excludes instantaneous static field displacement, but includes reactive energy; it is not pure outgoing flux. Finite bath can recur; no long-time or rigorous quadrature error estimate. Grid spacing convergence not a time-step or spatial cutoff convergence certificate; no laboratory realization. No failed final assertion, but numerical evidence is limited to this preparation. The model supplies a specific falsifiable mechanism, not fundamental arithmetic.

Exact executed code (OPENBLAS_NUM_THREADS=1 python script.py):
~~~python
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.signal import find_peaks
G=np.array([[1.,.3],[-.2,1.]])
b=np.array([.7,-.4]);v=np.linalg.solve(G,b);e=v/np.linalg.norm(v)
m=np.array([.6,1.2]);kap=1.;w0=1.
rng=np.random.default_rng(541204);ww=rng.uniform(.1,1,4);ww/=ww.sum();wid=rng.uniform(.2,.5,4)
def f(k,kind):
 if kind=='gauss':return .35*np.exp(-.5*(.3*k)**2)
 if kind=='power':return .35/(1+(.3*k)**2)
 return .35*np.sum(ww[:,None]*np.exp(-.5*(wid[:,None]*np.atleast_1d(k)[None,:])**2),axis=0) if np.ndim(k) else .35*np.sum(ww*np.exp(-.5*(wid*k)**2))
def stiffness(det):return (2+det)**2*np.outer(e,e)+2.8**2*(np.eye(2)-np.outer(e,e))
def response(kind,O,cut):
 def one(mi):
  F=lambda k:f(k,kind)**2
  if O<mi:return quad(lambda k:F(k)/(k*k+mi*mi-O*O),0,cut,epsabs=1e-11,limit=400)[0]
  k0=np.sqrt(O*O-mi*mi)
  pv=(quad(F,0,cut,weight='cauchy',wvar=k0,epsabs=1e-11,limit=400)[0]-quad(lambda k:F(k)/(k+k0),0,cut,epsabs=1e-11,limit=400)[0])/(2*k0)
  return pv+1j*np.pi*F(k0)/(2*k0)
 return np.diag([one(mi) for mi in m])
def check(kind,det,cut):
 K=stiffness(det);R=response(kind,0,cut);S=K-G.T@R@G
 assert np.min(np.linalg.eigvalsh(S))>0
 L=R+R@G@np.linalg.solve(S,G.T@R)
 margin=kap/4-b@L@b/2
 assert margin>0
 vals=[]
 for O in [2.,2.06,4.]:
  R=response(kind,O,cut);D=K-O*O*np.eye(2)-G.T@R@G
  Y=np.linalg.solve(D,G.T@R@b);F=G@Y+b
  P=O/2*np.sum(R.diagonal().imag*abs(F)**2)
  res=np.linalg.norm((K-O*O*np.eye(2))@Y-G.T@R@F)
  assert res<1e-11
  if det==0 and O==2:assert P<1e-23 and np.linalg.norm(Y+v)<1e-11
  else:assert P>1e-7
  vals.extend([P,np.linalg.norm(F),res])
 return np.r_[margin,vals]
def trajectory(kind,det,amp,dk):
 K=stiffness(det);k=np.arange(dk/2,24,dk);a=k[None,:]**2+m[:,None]**2;ff=f(k,kind)[None,:]*np.sqrt(dk);n=len(k)
 R=np.diag(np.sum(ff*ff/a,axis=1));c0=amp**2/2
 y0=np.linalg.solve(K-G.T@R@G,G.T@R@b*c0)
 u0=ff*(G@y0+b*c0)[:,None]/a
 # Prepare leading-order tuned cancellation for both tuned and detuned controls.
 y0=y0-v*c0
 def unpack(z):return z[0],z[1:3],z[3],z[4:6],z[6:6+2*n].reshape(2,n),z[6+2*n:].reshape(2,n)
 def rhs(t,z):
  x,y,xd,yd,u,ud=unpack(z);r=np.sum(ff*u,axis=1);J=ff*(G@y+b*x*x)[:,None]
  return np.r_[xd,yd,-w0*w0*x-kap*x**3+2*x*b@r,-K@y+G.T@r,ud.ravel(),(J-a*u).ravel()]
 def E(z):
  x,y,xd,yd,u,ud=unpack(z);J=ff*(G@y+b*x*x)[:,None]
  return .5*(xd*xd+w0*w0*x*x+yd@yd+y@K@y+np.sum(ud*ud+a*u*u))-np.sum(J*u)+kap*x**4/4
 z=np.r_[amp,y0,0.,0.,0.,u0.ravel(),np.zeros(2*n)];t=np.linspace(0,30,3001)
 sol=solve_ivp(rhs,(0,30),z,t_eval=t,rtol=2e-10,atol=2e-12,method='DOP853',max_step=.045)
 assert sol.success
 energy=np.array([E(z) for z in sol.y.T]);err=np.max(abs(energy-energy[0]))/energy[0];assert err<2e-8
 # Independent observable: wave energy excluding instantaneous static equilibrium field.
 dyn=[]
 for z in sol.y.T:
  x,y,xd,yd,u,ud=unpack(z);J=ff*(G@y+b*x*x)[:,None];dyn.append(.5*np.sum(ud*ud+a*(u-J/a)**2))
 peaks=find_peaks(sol.y[0])[0];assert len(peaks)>2
 w=2*np.pi/np.mean(np.diff(t[peaks]));out=np.array([err,w,np.mean(dyn[-500:])/energy[0],np.max(dyn)/energy[0]])
 return out
if __name__=='__main__':
 for kind in ['gauss','power','random']:
  for det in [0.,.1]:
   a=check(kind,det,60);b0=check(kind,det,120);assert np.max(abs(a-b0))<2e-5
   print('spectral',kind,det,b0,'delta',np.max(abs(a-b0)),flush=True)
 rows=[]
 for kind in ['gauss','power','random']:
  for det in [0.,.1]:
   for amp in [.1,.3]:
    a=trajectory(kind,det,amp,.1);c=trajectory(kind,det,amp,.05);assert np.max(abs(a-c))<.002
    rows.extend([a,c]);print('trajectory',kind,det,amp,c,'delta',np.max(abs(a-c)),flush=True)
 print('max relative energy drift',np.max(np.array(rows)[:,0]))
~~~

Physical falsifier: calibrate bare elastic modes, coupling G,b, propagation gaps and source form factors independently. Drive a weak harmonic modulation of x², measure channel-resolved outgoing flux. Exact cancellation at all channels should require alignment of the bare eigenvector with G^-1 b and drive frequency, not merely full-rank coupling. Then remove the drive, prepare conservative oscillations at several amplitudes, measure spectral harmonics and escaped energy (not just total bath energy). If a nonzero finite-energy periodic half-wave-symmetric solution with all even channels open is observed for the exact separable Duffing model, the theorem's premises or derivation must fail. Test separate nonseparable sources; absence of arithmetic structure in this model does not falsify RH as physics in general.

RESUME HERE: manager audit requested for Fourier support contradiction, stable energy condition and distinction between Fano cancellation and autonomous localization. Retire finite separable deformation channels as a standalone all-harmonic darkness mechanism. Next: native nonseparable deformable continuum source (e.g. reciprocal field soliton with a genuine shape mode), or integrable continuum control and perturbation, whose on-shell zero need not annihilate the entire source. Avoid a further finite-rank parameter sweep. No independent RH or new universal logarithmic law. No routine notification.