# P-Z85 — relative-periodic long-wave pump and signed sideband instability
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for analytic limiting dynamics; numerical multipliers not interval-certified. P1/G1 OPEN. Manager audit requested. No notification warranted.

Continuity: root AGENTS, openings of RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL and ZERO_EXCLUSION (9dcabf1b), latest BOARD handoff M87, and complete P-Z84 commit d24262390a4370e905e15cba46f55ce85f9fe722 read. P-Z84 establishes exact finite lattice propagator and finite-window amplification only. No old queues, gates, workflow, registry or schedules changed. Historical auxiliary records and transcripts not exhaustively retrieved; no claim of literature priority.

## Analytic limit and exact return
Use precisely P-Z84 reciprocal acoustic ring, m=2, k=4pi/N, w=2sin(k/2), G=lambda*k, lambda>0, tau=w*t. Here choose u=lambda*k²*tau (differs from P-Z84 slow variable by 1+O(k²)). Write forward helical pump a=A exp(i tau), b=B exp(2i tau) at leading order. Its exact equations are those in P-Z84. Expand d_j=exp(ijk/2)-1; d_m~ik, d_2m~2ik, (nu/w)²=4-k²+O(k^4). Projection to matching temporal signs gives
 A_u=-2 conj(A) B,  B_u=A²/2-i delta B, delta=1/(4lambda), A(0)=1,B(0)=0.
For fixed x=r/2, c=(1+x,x-1,2+x,x-2), all nonzero and distinct offsets modulo N, project exact variational q_j to rotating temporal signs exp(ic_j tau). The leading coupling L has diagonal i c_j(1-c_j²)/(24lambda), and only these offdiagonal entries (zero-based):
 L01=2c1 B, L10=-2c0 conj(B), L02=-c2 conj(A), L20=c0 A, L13=c3 A, L31=-c1 conj(A).
Indeed K02~2i lambda k² c0 c2 conj(A) exp(-i tau), K13~-2i lambda k² c1 c3 A exp(i tau), K01~-4i lambda k² c0 c1 B exp(2i tau); divide -K by 2ic_j lambda k² in the rotating second-order equation. Diagonal dispersion follows from (2sin(c_j k/2)/w)²=c_j²[1+(1-c_j²)k²/12+O(k^4)]. Opposite temporal signs are nonresonant on each coupling edge (matching a different sign would require a zero c or zero edge frequency). They retain only diagonal dispersion at leading order. For fixed x, lambda and bounded u, this projection follows by writing each oscillator in both exact rotating components (q +/- q_tau/(ic))/2 times exp(∓ic tau); the slow equations have bounded smooth resonant polynomial part, oscillatory terms at fixed nonzero frequencies divided by lambda*k² in their phases, and coefficients converging uniformly on bounded states. Integrate nonzero-frequency terms by parts on a bounded u interval (derivatives of amplitudes uniformly bounded there), then Gronwall with a local boundedness bootstrap from the limiting orbit. This yields convergence on each fixed slow-time interval, not infinite-time uniformity. No resonant frequencies are externally driven.

Pump invariant |A|²+4|B|²=1. Put Z=conj(A)² B and q=|B|². q'=Re Z, Im Z'=-delta Re Z, hence Im Z=-delta q and
 (q')²=q[(1-4q)²-delta² q].
The first positive root qmax in (0,1/4) is simple (1-4q=delta sqrt(q)); starting at q=0, q''(0)=1/2, the solution reaches qmax in finite time and returns to 0 at T=2 integral_0^qmax dq/sqrt(q[(1-4q)²-delta² q]). Both endpoints integrable. At the first return, B=0, A=exp(i theta). A never vanishes. Autonomous U(1) covariance A->exp(i theta)A, B->exp(2i theta)B yields exact relative periodicity thereafter. This is not an assumption of periodicity of the original lattice.

L†J+JL=0 for J=diag(c), as direct multiplication shows. Put D=diag(exp(i theta*(1,-1,2,-2))). Then L(u+T)=D L(u) D^-1; fundamental solution M(0)=I obeys M(nT)=D^n (D^-1 M(T))^n. D is unitary and commutes with the bare forward energy weight diag(|c|). Thus the symmetry-corrected Floquet matrix R=D^-1 M(T) exactly controls infinite-cycle stability of the *limiting* system. It obeys R†JR=J. For x>2, J positive definite, giving a rigorous uniform bound on all repeated-cycle gains (indeed on all u); in the mixed-sign sectors x<2, J is indefinite and allows reciprocal-conjugate multiplier pairs off unit circle. This is an exact discrimination of energy-sign mixing from positive-energy conservation, not a proof that every mixed-sign sector is unstable. If rho(R)>1, asymptotic amplitude rate is log rho(R)/T in u, and physical energy growth exponent is 2 lambda k² w log rho(R)/T in original dimensionless time. These statements conditional on the limiting dynamics; finite k orbit is not proven relative-periodic.

## Executed tests
Local Python/NumPy/SciPy DOP853, OPENBLAS_NUM_THREADS=1, /tmp/pz85.py and /tmp/pz85native.py, both exit 0. 22 slow-system integrations (11 cases twice), plus four microscopic integrations and four slow reference integrations, 30 total. No fitted constants, zeta data or arithmetic spectra. First return detected by positive-going Re(B conj(A)²)=0 after initial zero; checked B near zero, |A| near one, charge conservation and J identity. Table lambda,x : T, rho(R), log rho/T, six-cycle max energy gain:
.125,.5 : 2.01890582,1.59709118,.23189985,425.836
.25,.5 : 2.74573912,1.90053350,.23386586,5035.793
.25,1.5 : 2.74573912,1.92001370,.23757986,15524.774
.25,3 : 2.74573912,1.00000000,0,1.841
.125,3 : 2.01890582,1.00000000,0,1.976
.25,.25 : 2.74573912,1.44589144,.13429027,543.613
.25,.75 : 2.74573912,1.86091370,.22619323,5258.781
.25,2.5 : 2.74573912,1.00000000,0,2.454
.25,4 : 2.74573912,1.00000000,0,1.102
.0625,.5 : 1.31102878,1.00000000,0,3.365
.5,.5 : 3.45618223,1.83101386,.17501098,8927.981
All T and rho tolerance differences <1e-7 (observed rho differences <4.1e-11); maximum normalized signed metric residual 1.465e-9, max charge discrepancy 3.764e-14. Fractional x=.25,.75 are continuum mode-ratio controls, not available with fixed m=2. Weak coupling and high offsets are controls, no random material model or power-law random comparison this cycle; the native N sweep tests the k² scaling. Numerical spectral separation is not interval proof of rho>1. For positive J controls unit-circle spectrum is analytic, irrespective of numerical calculation. For native lambda=.25,r=1 compare at fixed u=2.745739118:
 N=24 projected forward relative Frobenius error .1017609335, reverse leakage .0592061429, pump envelope error .0393042623;
 N=48 .0260711560,.0113894187,.0103720377;
 N=96 .0065582324,.0047712476,.0025577307;
 N=96 tighter tol .0065582357,.0047712476,.0025577311.
All assertions passed. Forward errors decrease approximately fourfold per doubling, reverse leakage decreases but not by a constant ratio. These are one-cycle native comparisons, not a uniform-in-cycle theorem. The numerical limit predicts genuine exponential growth rather than just a one-pass transient, with high-offset positive-sign controls bounded exactly. Physical prediction: measure gain across multiple receiver returns of an autonomous reciprocal acoustic ring, varying N and sideband offset independently; at fixed lambda expect the early gain per cycle to approach the table, and high offsets x>2 to lack sustained exponential growth in the limiting regime. Both carrier frequencies and material parameters are investigator-selected by lattice geometry and preparation; no prime spectrum, critical energy law or laboratory test. The limiting instability is a model-specific prediction, not a fundamental RH-related discovery.

## Exact replay, first file pz85.py
```python
import numpy as np
from scipy.integrate import solve_ivp

def run(lam,x,tol=1e-10):
 delta=1/(4*lam); c=np.array([1+x,x-1,2+x,x-2]); assert np.all(c!=0)
 def rhs(u,y):
  a,b=y[:2];M=y[2:].reshape(4,4)
  L=np.diag(1j*c*(1-c*c)/(24*lam));L[0,1]=2*c[1]*b;L[1,0]=-2*c[0]*b.conjugate();L[0,2]=-c[2]*a.conjugate();L[2,0]=c[0]*a;L[1,3]=c[3]*a;L[3,1]=-c[1]*a.conjugate()
  return np.r_[-2*a.conjugate()*b,.5*a*a-1j*delta*b,(L@M).ravel()]
 def event(u,y):return (y[1]*y[0].conjugate()**2).real
 event.direction=1
 y0=np.r_[1,0,np.eye(4,dtype=complex).ravel()];s=solve_ivp(rhs,[0,30],y0,events=event,rtol=tol,atol=.02*tol,method='DOP853',max_step=.05);assert s.success
 T=s.t_events[0][1];y=s.y_events[0][1];a,b=y[:2];M=y[2:].reshape(4,4);theta=np.angle(a);D=np.exp(1j*theta*np.array([1,-1,2,-2]));R=M/D[:,None];ev=np.linalg.eigvals(R);rho=max(abs(ev));weights=np.diag(abs(c));Rnorm=weights@R@np.linalg.inv(weights);gains=[np.linalg.svd(np.linalg.matrix_power(Rnorm,j),compute_uv=False)[0]**2 for j in [1,2,4,6]]
 J=np.diag(c);err=np.linalg.norm(M.conj().T@J@M-J)/max(1,np.linalg.norm(M)**2);en=max(abs(abs(s.y[0])**2+4*abs(s.y[1])**2-1));assert abs(b)<1e-7 and abs(abs(a)-1)<1e-7 and en<1e-7 and err<1e-7
 print(lam,x,'T',T,'theta',theta,'rho',rho,'rate',np.log(rho)/T,'gain',gains,'err',err,en,'ev',ev,flush=True)
 return T,rho,gains
if __name__=='__main__':
 for lam,x in [(.125,.5),(.25,.5),(.25,1.5),(.25,3),(.125,3),(.25,.25),(.25,.75),(.25,2.5),(.25,4),(.0625,.5),(.5,.5)]:
  a=run(lam,x);b=run(lam,x,2e-12);assert abs(a[0]-b[0])<1e-7 and abs(a[1]-b[1])<1e-7
```

Second file pz85native.py:
```python
import numpy as np
from scipy.integrate import solve_ivp
from pz85 import run

def compare(N,lam=.25,r=1,tol=2e-10):
 x=r/2;k=4*np.pi/N;w=2*np.sin(k/2);G=lam*k;c=np.array([1+x,x-1,2+x,x-2]);d=lambda j:np.exp(2j*np.pi*j/N)-1;dm,d2=d(2),d(4);ds=np.array([d(2+r),d(2-r).conjugate(),d(4+r),d(4-r).conjugate()])
 def slow(u,y):
  a,b=y[:2];M=y[2:].reshape(4,4);L=np.diag(1j*c*(1-c*c)/(24*lam));L[0,1]=2*c[1]*b;L[1,0]=-2*c[0]*b.conjugate();L[0,2]=-c[2]*a.conjugate();L[2,0]=c[0]*a;L[1,3]=c[3]*a;L[3,1]=-c[1]*a.conjugate();return np.r_[-2*a.conjugate()*b,.5*a*a-1j*b/(4*lam),(L@M).ravel()]
 T=2.745739118089754;v=solve_ivp(slow,[0,T],np.r_[1,0,np.eye(4,dtype=complex).ravel()],rtol=2e-12,atol=4e-14,method='DOP853').y[:,-1]
 def fun(t,z):
  a,p,b,v=z[:4];Q,P=z[4:].reshape(2,4,4);X=dm*a;B=d2*b-G*X*X;C=np.array([[-2*G*X*ds[0],0,ds[2],0],[0,-2*G*X.conjugate()*ds[1],0,ds[3]]]);K=C.conj().T@C+np.diag([abs(ds[0])**2,abs(ds[1])**2,0,0]);h=-2*G*ds[0].conjugate()*ds[1]*B;K[0,1]+=h;K[1,0]+=h.conjugate();return np.r_[p,-dm.conjugate()*(X-2*G*X.conjugate()*B)/w**2,v,-d2.conjugate()*B/w**2,P.ravel(),(-K@Q/w**2).ravel()]
 t=T/(lam*k*k);s=solve_ivp(fun,[0,t],np.r_[1,1j,0,0,np.eye(4,dtype=complex).ravel(),np.diag(1j*c).ravel()],rtol=tol,atol=.02*tol,method='DOP853');assert s.success
 z=s.y[:,-1];a,p,b,h=z[:4];Q,P=z[4:].reshape(2,4,4);F=(Q+P/(1j*c[:,None]))/2*np.exp(-1j*c*t)[:,None];R=(Q-P/(1j*c[:,None]))/2*np.exp(1j*c*t)[:,None];err=np.linalg.norm(F-v[2:].reshape(4,4))/np.linalg.norm(v[2:]);leak=np.linalg.norm(R)/np.linalg.norm(F);pump=np.linalg.norm([a*np.exp(-1j*t)-v[0],b*np.exp(-2j*t)-v[1]]);print(N,'err',err,'reverse',leak,'pump',pump,'nfev',s.nfev,flush=True);return np.array([err,leak,pump])
if __name__=='__main__':
 rows=np.array([compare(N) for N in [24,48,96]]);ref=compare(96,tol=2e-12);assert np.all(rows[2]<rows[1]) and np.all(rows[1]<rows[0]);assert max(abs(ref-rows[2]))<1e-6
```

RESUME HERE: model-specific asymptotic limiting instability now has a concrete signed metric mechanism; next investigate autonomous broadband nonlinear saturation, without two-mode preparation, as distinct from yet another multiplier sweep. Determine whether it produces an observable logarithmic spectral hierarchy and discriminate against ordinary dispersive cascade controls. No RH proof or gate closure.