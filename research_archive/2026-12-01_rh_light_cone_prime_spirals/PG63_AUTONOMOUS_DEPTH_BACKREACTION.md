# P-G63 — 2026-12-04 — autonomous well depth does not lock to threshold resonance

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped stationary constrained-energy result; P1/G1 OPEN. Manager handoff. Preflight root AGENTS, research state/log/protocol/continuity, PRIME_GEOMETRY (through PG50), PG62 at a61d6d0ed6141d98e8616f7fefb43f0ed4b24902, current BOARD M63 (d4912805), recent directory commit history. Prior PG62 derived distributed parity-selective edge enhancement, but calibrated well depth and mechanical frequency; this tests whether reciprocal uniform depth backreaction supplies the first calibration spontaneously. Full Nov23–Dec1 transcripts and full peer archive not retrieved; current user directives and prior conversation excerpts available. Separate from native Cathedral physical gates; no old queue, board, workflow or schedule changes.

## Model and exact equilibrium obstruction

Use PG62 dimensionless units x=z_phys/R, t=ct_phys/R. Keep one angular sector with effective positive gap M=sqrt(mu²+m²); the real uniform elastic degree of freedom d changes potential depth, U=-d W(x), W=sech² x. The mechanical kinetic mass J>0, stiffness K>0 and bare depth d0 are independently calibrated. This is a different, uniform depth deformation from PG62's zero-mean angular deformation, not a claim about that whole nonlinear PDE. The actual reciprocal equations are
u_tt-u_xx+(M²-d W)u=0,
J d_tt=-K(d-d0)+(1/2) integral W |u|² dx.
Energy H=(J d_t²+K(d-d0)²+integral [|u_t|²+|u_x|²+(M²-dW)|u|²]dx)/2 and U(1) charge Q=-Im integral conj(u)u_t dx are conserved. Differentiate and use integration by parts. The term involving d_t W cancels between wave and mechanics. No external pump drive after preparation. We restrict to local region where the wave stiffness is positive; linear depth law is not a globally stable material model for arbitrarily large d. Physical frequencies are c/R times dimensionless frequencies.

Let d=L(L+1), L>0, L<M. The normalized ground f=sech^L x/sqrt(B(1/2,L)) has omega=sqrt(M²-L²). At fixed positive total Q, the minimum wave energy for each fixed d is Q omega. Proof: Cauchy-Schwarz gives Q≤||u|| ||u_t||; the ground spectral inequality gives integral [|u_x|²+(M²-dW)|u|²] ≥ omega²||u||². AM-GM then yields the claim with equality for u=A f exp(-i omega t), A²=Q/omega. Thus exact constrained potential for ground standing-wave/rotating-phase equilibria is
F_Q(d)=K(d-d0)²/2+Q sqrt(M²-L(d)²).
It is not an adiabatic approximation for static states. Stationarity:
K(d-d0)=Q L/[(2L+1)omega].
By PG62 bounded zero-energy axial scattering resonance exists at positive integer L=n; the ground mode is separated from axial threshold and its energy is smooth there. Hence stationary threshold geometry requires
Q_n=K[n(n+1)-d0](2n+1)sqrt(M²-n²)/n,
n<M, Q_n>0 (or the unpumped bare-depth exception). This is an isolated charge calibration for fixed d0,K,M, not a resonance plateau. No additional prime condition, and a second matching of mechanical sideband frequency would impose an additional obligation. At a nondegenerate local minimum F''>0,
F''=K-Q[1/((2L+1)^3 omega)+L²/((2L+1)^2 omega³)],
partial d_eq/partial Q = [L/((2L+1)omega)]/F'' >0.
Thus a stable ground equilibrium moves continuously with charge, including through any integer L. At F''=0 the implicit formula breaks down, but the stationary charge calibration still holds. Strict local constrained energy minima imply local energetic control in the positive-stiffness region (not a nonlinear asymptotic stability theorem); no ground-state minimum energy mechanism pins d to the axial threshold over an open range of Q.

For generic nonnegative smooth localized W, the simple positive-frequency ground eigenvalue obeys omega'(d)=-<f,W f>/(2omega)<0 by Hellmann-Feynman. At any nondegenerate constrained minimum, d_eq'(Q)=-omega'/F''>0. This generalizes the nonlocking susceptibility to the power-law and asymmetric controls, irrespective of whether a threshold resonance occurs. Does not exclude multimode states, charge partition between radiation and bound mode, time-periodic locking, engineered elastic nonanalyticity, or self-selection in other media. In particular Q in the static formula is bound-mode charge; if radiation exports charge from a local subsystem, global charge need not equal it.

## Executed autonomous controls

Local Python NumPy/SciPy. 72 static branch calculations with finite-difference ground eigensolves and a second charge-shift solve each, of which 24 have exact continuum PT comparators. M=10,K=J=1 independent dimensionless choices. Bare depths 1.5,5.1,11.2,19 and seeded randomized controls; Q=4,12,24. Generic power W=(1+x²)^(-2), asymmetric mixture .65 sech²(x-.35)+.35 exp(-((x+.6)/.85)^2). The latter has chosen (not fitted) coefficients, not random dynamics. All observed depth slopes positive; minimum 0.02698250640049693. Max PT depth discrepancy 4.61926969173021e-5, max finite-difference susceptibility discrepancy 2.5194109236625906e-6, min exact curvature 0.9243318267527119.

32 autonomous wave-mechanics trajectories (8 material/charge settings, bare-depth release or +.08 perturbed stationary branch, two discretizations), finite Dirichlet box [-16,16], t=30, velocity Verlet. Relative max energy drift 1.4882668710081148e-5, relative charge drift 3.219646771412954e-15, maximum absolute depth observable refinement discrepancy .0032095182749678486. All assertions passed first run. No forcing after initialization. Representative fine-grid d0=1.5, Q=24: equilibrium 2.33179460235, bare release range [1.50000936,3.10289865], crossing first resonance depth 2 without locking; prepared perturbation range [2.25564260,2.41179368]. d0=5.1,Q=24: PT stationary 6.08185240, released range [5.10001196,7.04819259], power control stationary 5.98710976, asymmetric control 5.89984215. These finite times and reflecting boundaries cannot establish radiation loss or absence of eventual capture. The exact equilibrium condition, not finite time motion, is the nonlocking proof for pure ground states. The pump carrier, potential class and stiffness are selected model inputs. No logarithmic spectrum or RH law emerges; no laboratory verification or independent replay.

Exact local reproduction (OPENBLAS_NUM_THREADS=1):
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq
rng=np.random.default_rng(631204)
M=10.;K=1.;mass=1.
def nu(d):return (np.sqrt(1+4*d)-1)/2
def freq(d):return np.sqrt(M*M-nu(d)**2)
def force(d):return nu(d)/((2*nu(d)+1)*freq(d))
def curvature(d,Q):
 n=nu(d);w=freq(d);return K-Q*(1/((2*n+1)**3*w)+n*n/((2*n+1)**2*w**3))
def grid(dx,R=16):
 N=int(round(2*R/dx));dx=2*R/N;x=np.linspace(-R,R,N+1)[1:-1];return x,dx
def shape(x,kind):
 if kind==0:return 1/np.cosh(x)**2
 if kind==1:return (1+x*x)**-2
 return .65/np.cosh(x-.35)**2+.35*np.exp(-((x+.6)/.85)**2)
def ground(d,x,dx,W):
 val,vec=eigh_tridiagonal(2/dx**2+M*M-d*W,np.full(len(x)-1,-1/dx**2),select='i',select_range=(0,0));f=vec[:,0]/np.sqrt(dx);return np.sqrt(val[0]),f,dx*np.dot(W,f*f)
def equilibrium(d0,Q,x,dx,W):
 def F(d):
  w,f,o=ground(d,x,dx,W);return K*(d-d0)-Q*o/(2*w)
 d=brentq(F,d0,d0+5,xtol=1e-12);w,f,o=ground(d,x,dx,W);return d,w,f,o
maxstat=0.;maxslope=0.;mincurv=1.;minresponse=1.;nstat=0
for kind in range(3):
 x,dx=grid(.025);W=shape(x,kind)
 for d0 in [1.5,5.1,11.2,19.0,*rng.uniform(1,20,4)]:
  for Q in [4.,12.,24.]:
   d,w,f,o=equilibrium(d0,Q,x,dx,W);d2=equilibrium(d0,Q+.01,x,dx,W)[0];s=(d2-d)/.01;minresponse=min(minresponse,s);assert s>0
   if kind==0:
    exact=brentq(lambda a:K*(a-d0)-Q*force(a),d0,d0+5);maxstat=max(maxstat,abs(d-exact));curv=curvature(exact,Q);mincurv=min(mincurv,curv);assert curv>0
    maxslope=max(maxslope,abs(s-force(exact)/curv));nstat+=1
def run(kind,d0,Q,dx,dt,prepared):
 x,dx=grid(dx);W=shape(x,kind);deq,weq,feq,_=equilibrium(d0,Q,x,dx,W)
 d=deq+.08 if prepared else d0;w,f,_=ground(d,x,dx,W);u=(np.sqrt(Q/w)*f).astype(complex);v=-1j*w*u;p=0.
 def acc(u,d):
  lap=(-2*u).copy();lap[:-1]+=u[1:];lap[1:]+=u[:-1];lap/=dx*dx
  return lap-(M*M-d*W)*u,(-K*(d-d0)+.5*dx*np.dot(W,abs(u)**2))/mass
 def energy(u,v,d,p):
  grad=np.diff(np.r_[0,u,0])/dx
  return .5*(dx*(np.sum(abs(v)**2)+np.sum(abs(grad)**2)+np.dot(M*M-d*W,abs(u)**2))+mass*p*p+K*(d-d0)**2)
 E=energy(u,v,d,p);maxe=maxq=0.;ds=[];a,b=acc(u,d)
 steps=round(30/dt)
 for j in range(steps):
  v+=dt/2*a;p+=dt/2*b;u+=dt*v;d+=dt*p;a,b=acc(u,d);v+=dt/2*a;p+=dt/2*b
  if j%max(1,round(.1/dt))==0:
   maxe=max(maxe,abs(energy(u,v,d,p)/E-1));maxq=max(maxq,abs(-dx*np.vdot(u,v).imag/Q-1));ds.append(d)
 return np.array([deq,min(ds),max(ds),np.mean(ds[len(ds)//2:]),maxe,maxq,d])
rows=[];maxe=maxq=maxref=0.
for kind,d0,Q in [(0,1.5,4.),(0,1.5,24.),(0,5.1,24.),(0,11.2,12.),(0,19.,24.),(1,5.1,24.),(2,5.1,24.),(0,float(rng.uniform(2,15)),float(rng.uniform(5,20)))]:
 for prep in [False,True]:
  a=run(kind,d0,Q,.1,.01,prep);b=run(kind,d0,Q,.05,.005,prep);maxe=max(maxe,a[4],b[4]);maxq=max(maxq,a[5],b[5]);maxref=max(maxref,np.max(abs(a[[0,1,2,3,6]]-b[[0,1,2,3,6]])));rows.append((kind,d0,Q,prep,b.tolist()));print(rows[-1])
print('static PT',nstat,'all static',72,'max depth error',maxstat,'max slope error',maxslope,'min curvature',mincurv,'min positive depth response',minresponse)
print('runs',len(rows)*2,'energy',maxe,'charge',maxq,'ref',maxref)
assert maxstat<.005 and maxslope<.001 and maxe<.001 and maxq<1e-11 and maxref<.03
~~~

Physical discriminator: measure independently the bare depth, elastic stiffness, bound wave action/charge and carrier frequency, scan charge while measuring steady depth and weak-probe axial threshold transmission. For a stationary ground branch, an isolated crossing of perfect zero-energy resonance is predicted, with nonzero susceptibility on either side; a reproducible resonance plateau at varying bound charge would falsify this model. Finite dissipation, wave escape, imperfect depth law, additional mode occupancy and true material deformation change predictions. Do not interpret the prepared potential's integer sequence n(n+1) as spontaneous prime statistics.

Manager audit request: independently check constrained minimization, charge calibration and scope (bound vs total charge); PG62 edge exponents remain conditional. No broad decisive falsification or new fundamental physical discovery; no notification. RESUME: retire single-ground-mode elastic threshold pinning as sufficient generator. Distinct next mechanism: test whether conservation permits autonomous redistribution of bound vs continuum wave action to produce a robust *local* threshold plateau without calibrated bare depth; if it requires fine-tuned emitted charge or prepared reservoir, leave tuned scattering and investigate a distinct intrinsic multiplicative observable. Coordinate against PS57 charge capture and P-Z61 packet work before duplication. No CI acceptance claimed.