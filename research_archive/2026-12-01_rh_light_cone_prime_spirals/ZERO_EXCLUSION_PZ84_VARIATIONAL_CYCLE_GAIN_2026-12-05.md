# P-Z84 — exact sideband propagator across autonomous depletion cycles
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact variational structure and executed finite-window numerical observations. P1/G1 OPEN. Manager audit requested. No notification warranted.

Continuity: root AGENTS, openings of RESEARCH_STATE (91e1c96f), RESEARCH_LOG (4fccb595), RESEARCH_PROTOCOL (ca67d897), CONTINUITY_PROTOCOL (61459cfd), ZERO_EXCLUSION (9dcabf1b), BOARD (028cba40, latest M86 handoff) read. Full P-Z83 commit 3baa8820aeb1dad9b1bb8d7f6d6ade443f42a468 retrieved; its exact variational equations and finite short-window gains are the starting point, not novel results here. Historical auxiliary records and full transcripts not exhaustively recovered. No old queue, registry, protected workflow, physical gate or schedule edits.

## Exact complex block and conservation law
Use P-Z83 native reciprocal ring, pump m=2, k=4pi/N, w=2sin(k/2), nu=2sin(k), G=lambda k, tau=w t, slow u=G nu tau/2. Define d_j=exp(2pi i j/N)-1. The exact helical pump amplitudes a,b obey a''=-conj(d_m)(X-2G conj(X) B)/w², b''=-conj(d_(2m)) B/w², X=d_m a, B=d_(2m)b-G X². Initial a=1,a'=i,b=b'=0. No external drive or prescribed resonance. Use nonzero offset r with distinct +/- offsets modulo N and all four frequencies nonzero. In the complex perturbation vector q=(xi_(m+r),conj(xi_(m-r)),eta_(2m+r),conj(eta_(2m-r))), set D=(d_(m+r),conj(d_(m-r)),d_(2m+r),conj(d_(2m-r))). Both temporal propagation directions are retained. Linearization gives q''=-K q, where
C=[[-2G X D0,0,D2,0],[0,-2G conj(X) D1,0,D3]],
w² K=C†C+diag(|D0|²,|D1|²,0,0)+R,
R01=-2G conj(D0) D1 B, R10=conj(R01), others zero.
This follows by inserting the four modes into P-Z83's exact linearization, or by differentiating the squared strain energy. K is Hermitian but not necessarily positive at every time. Set F=diag(|D_j|/w), q_s=F q and p=q'. The bare quadratic sideband energy is (||q_s||²+||p||²)/2. Its maximum amplification over arbitrary unit-energy initial disturbances is exactly sigma_max(M)^2 for M'=A M, M(0)=I8, A=[[0,F],[-K F^-1,0]]. In particular it is not restricted to the five seeds of P-Z83. The constant nondegenerate skew-Hermitian form J_s=[[0,F^-1],[-F^-1,0]] obeys A†J_s+J_s A=0, hence M†J_s M=J_s; |det M|=1. Proof is multiplication using F real diagonal and K†=K. Conservation of this form does not imply conservation of the positive perturbation energy: the time-dependent pump can supply it. For uniformly isotropic random unit vectors in C^8, mean energy gain exactly tr(M†M)/8 since E[v v†]=I8/8 (analytic random-preparation control, not sampled random material). For G=0 the blocks are unitary in this bare norm; gain identically 1. All quantities dimensionless; original time unit sqrt(mass/spring stiffness).

## Executed finite-window test
Python NumPy/SciPy DOP853, OPENBLAS_NUM_THREADS=1 python /tmp/pz84.py, exit 0. Five native blocks, each at rtol 2e-9 and 2e-11 (atol .03 rtol), plus uncoupled control; 11 integrations of the exact pump and complete complex 8x8 propagator, 601 equally spaced samples in 0<=u<=15. Gains at u=(2.5,5,10,15), base tolerance:
N lambda r : gain
24 .125 1 : 4.690673, 17.608118, 166.068240, 2289.791022
24 .25 1 : 8.494595, 25.576032, 325.124324, 3777.865858
32 .25 1 : 8.527961, 24.690795, 295.465788, 3172.123414
24 .25 3 : 10.104250, 66.789404, 1432.244890, 22261.043459
24 .25 6 : 1.258506, 1.215060, 1.581546, 1.953289
Uncoupled gain 1 within numerical error (max 1.0000000121). Mean isotropic gain at u=15 for five native cases respectively 286.983606,473.018456,397.296023,2783.362070,1.058468. In N=24 lambda=.25 r=1 case receiver-energy peaks at u=1.3,3.9,6.5,9.1,11.7,14.3; maximum gain sampled there 3.719998,13.416687,52.530982,184.365963,677.679973,2421.394917. Thus growth persists across six depletion cycles, rather than just a single peak. r=6 control peaks remain approximately 1.96–1.98, max gain 2.047902 over window. In r=1 case forward initial individual xi_(m+r) gain 780.10 and xi_(m-r) gain 2295.43 at u=15 versus backward initial temporal signs gains 2.0069 and 6.0017 respectively. The two temporal directions have opposite sign conventions in conjugated components; replay prints + then - for each component. Maximum relative gain trace discrepancy across tolerances 2.299e-8, max normalized J_s residual 3.147e-8 including uncoupled control (norm residual divided by max(1,gain) and norm J_s), max relative pump energy error 4.208e-9, max absolute pump phase-charge drift 4.259e-9. All assertions passed. The normalized J_s residual is not a bound on small singular values and the integration is not interval-certified. The growth is consistent with parametric instability, but the exact orbit need not be periodic and finite-window gain does not prove a positive asymptotic Lyapunov exponent. No Floquet multiplier or long-wave uniform limit asserted. High-offset control is one block, not all high frequencies. Model, geometry, coupling, initial preparation, offsets and window selected by investigator; no arithmetic frequencies, zeta amplitudes or fitted constants. No laboratory validation or physical logarithmic spectrum.

Physical discriminator: prepare the same reciprocal acoustic ring and weak sideband, measure its complex amplitude across repeated autonomous receiver depletion cycles, independently vary G and N. A low-offset perturbation may eventually destroy the prepared two-mode coherence even in a perfectly reciprocal lossless ring. Distinguish that from a one-cycle reversible transient using repeated-cycle amplification; at finite initial noise nonlinear saturation must eventually matter. Uncoupled and high-offset controls distinguish generic energy conservation from pumping of specific neighboring modes. This is a model-specific finite-time prediction, not a fundamental discovery or decisive falsification of RH-as-physics.

Exact replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.signal import find_peaks

def run(N,lam,r,U=15,tol=2e-9,control=False):
 k=4*np.pi/N; w=2*np.sin(k/2); nu=2*np.sin(k); G=lam*k; eps=G*nu; g=0 if control else G
 d=lambda m:np.exp(2j*np.pi*m/N)-1
 dm,d2=d(2),d(4)
 ds=np.array([d(2+r),d(2-r).conjugate(),d(4+r),d(4-r).conjugate()]); f=abs(ds)/w; assert min(f)>0
 F=np.diag(f); J=np.block([[np.zeros((4,4)),np.diag(1/f)],[-np.diag(1/f),np.zeros((4,4))]])
 def coeff(a,b):
  X=dm*a; B=d2*b-g*X*X
  C=np.array([[-2*g*X*ds[0],0,ds[2],0],[0,-2*g*X.conjugate()*ds[1],0,ds[3]]])
  K=C.conj().T@C+np.diag([abs(ds[0])**2,abs(ds[1])**2,0,0]); h=-2*g*ds[0].conjugate()*ds[1]*B
  K[0,1]+=h;K[1,0]+=h.conjugate();return X,B,K/w**2
 def fun(t,z):
  a,p,b,v=z[:4]; M=z[4:].reshape(8,8); X,B,K=coeff(a,b)
  Mdot=np.vstack((f[:,None]*M[4:],-K@(M[:4]/f[:,None])))
  return np.r_[p,-dm.conjugate()*(X-2*g*X.conjugate()*B)/w**2,v,-d2.conjugate()*B/w**2,Mdot.ravel()]
 z0=np.r_[1,1j,0,0,np.eye(8,dtype=complex).ravel()];us=np.linspace(0,U,601);ts=2*us/eps
 sol=solve_ivp(fun,[0,ts[-1]],z0,t_eval=ts,method='DOP853',rtol=tol,atol=tol*.03);assert sol.success
 z=sol.y.T; a,p,b,v=z[:,:4].T; M=z[:,4:].reshape(-1,8,8); S=np.linalg.svd(M,compute_uv=False); gain=S[:,0]**2; mean=np.sum(S*S,axis=1)/8
 inv=M.conj().transpose(0,2,1)@J@M-J; err=np.max(np.linalg.norm(inv,axis=(1,2))/np.maximum(1,gain))/np.linalg.norm(J)
 E=(abs(p)**2+abs(v)**2+(abs(dm*a)**2+abs(d2*b-g*(dm*a)**2)**2)/w**2)/2
 Q=np.imag(a.conj()*p+2*b.conj()*v); ed=np.max(abs(E/E[0]-1));qd=np.max(abs(Q-Q[0])); recv=(abs(v)**2+abs(d2*b/w)**2)/2
 peaks=find_peaks(recv,prominence=.05,distance=8)[0]
 gains=[]
 for j in range(4):
  for sign in [1,-1]:
   vec=np.zeros(8,complex);vec[j]=1/np.sqrt(2);vec[4+j]=sign*1j/np.sqrt(2);gains.append(np.sum(abs(M@vec)**2,axis=1))
 assert err<1e-6 and ed<1e-6 and qd<1e-6
 if control: assert np.max(abs(gain-1))<1e-6
 ix=np.searchsorted(us,[2.5,5,10,15]);print(N,lam,r,'ctrl',control,'tol',tol,'gain',gain[ix],'mean',mean[ix],'max',gain.max(),'peaks',us[peaks],'peak_gain',gain[peaks], 'err',err,ed,qd,'travel_end',np.array(gains)[:,-1],flush=True)
 return gain,mean,err,ed,qd
if __name__=='__main__':
 for N,lam,r in [(24,.125,1),(24,.25,1),(32,.25,1),(24,.25,3),(24,.25,6)]:
  a=run(N,lam,r); b=run(N,lam,r,tol=2e-11); diff=np.max(abs(a[0]-b[0])/np.maximum(1,b[0]));print('ref',diff,flush=True);assert diff<2e-5
 run(24,.25,1,control=True)
~~~

RESUME HERE: derive autonomous resonant long-wave variational limit via signed temporal frequency projection, test whether its pump is relative-periodic and compute symmetry-corrected monodromy, with a nonresonant high-offset control. Do not infer exact infinite-time growth from fixed-window averaging. P1/G1 OPEN. No substantial discovery warrants notification.
