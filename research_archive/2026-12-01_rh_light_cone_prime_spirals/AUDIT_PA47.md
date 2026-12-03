# PA47 — autonomous transverse parametric instability despite a clamped stable relative equilibrium
2026-12-03. Independent audit lane. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact model and asymptotic instability band; local numerical certificate, not independent CI. Not a fundamental-law discovery or broad decisive falsification.

Preflight: AGENTS 8db0201d, RESEARCH_STATE 4b9a3263, RESEARCH_LOG 27f612a6, RESEARCH_PROTOCOL ca67d897, CONTINUITY 61459cfd, BOARD M47 71263b0d07966051706eb082d9add2a59d9f823b, AUDIT_PA46 97f872bc, PRIME_GEOMETRY 6322b4b1 and OBLIGATIONS 232175b9 read. Board search for Hill equation, Mathieu, parametric resonance and centrifugal found no earlier same-model transverse-band calculation; earlier M43 Hamiltonian-Hopf and M44 Floquet system are different mechanisms. Exhaustive historical auxiliary files and original transcripts not recovered; no priority claim. Separate Cathedral CI summary f6d068d0, 17:48:58 UTC, run 47160778263, reports existing native FAIL; not investigated or changed and not a certificate for PA47. User's redirected lane supersedes old queue/registry edits.

## Audit of M47
Kinetic decomposition for opposed sliders is correct: radial and circumferential velocities orthogonal, I=I0+m|q|², angular momentum J=I omega. Differentiating J and the energy gives the stated signs of the spin/shape ledger. At fixed J, reduced U=V+J²/(2I); origin curvature k_i-mJ²/I0² and soft-axis equilibrium equation correct. At r>0, U_xx/m=2 lambda r²/m+4m r² omega²/I, U_yy/m=(ky-kx)/m. Positive definite reduced Hessian implies local Lyapunov stability of shape, not attraction; isotropic neutral tangent is not an oscillator. For harmonic springs, equating two radial turning-point energies and factoring b²-a² gives I(a) I(b)=m J²/kx. Limit a down to zero is not the exact zero-displacement solution; M47 properly distinguishes them. No error found in these scopes. These are equilibrium or invariant-axis claims, not transverse stability of moving radial orbits.

## New scoped obstruction: stable static branch does not guarantee stability of conservative moving states
Keep M47's native q=(x,y), mass m, inertia I0, stiffness kx, ky, quartic lambda>=0, fixed J>Jc. Let x(t)>0 be a small periodic radial motion about the positive soft-axis equilibrium r, initially x(0)=r+a, xdot(0)=0, y=ydot=0. Take ky>kx. The autonomous full system has no prescribed time modulation or external pump. Linearizing ONLY transverse displacement, delta J=0 and delta I=0 at y=0, gives exactly
    y'' + [kappa - x''/x] y = 0,   kappa=(ky-kx)/m.
This follows by subtracting the radial equation x''/x=omega(t)^2-(kx+lambda x²)/m from the transverse coefficient. The y equation uses the physical time and actual radial orbit; it does not insert any RH frequency. On a positive periodic orbit, the Hill operator -d²/dt²+x''/x factors as (d/dt-x'/x)^* (d/dt-x'/x) under periodic or unit-modulus quasi-periodic conditions. Thus a nonnegative operator does NOT imply stable time evolution for every positive kappa: positive spectral gaps are possible.

At kappa=0 the exact solutions are x(t) and x(t) integral_0^t ds/x(s)^2. For a positive nonconstant orbit and xdot(0)=0, the monodromy in (y,ydot) coordinates is
    [[1, x(0)^2 integral_0^P ds/x(s)^2], [0,1]].
It has a nontrivial shear, no exponential instability; secular linearized response corresponds to the neutral shape-angle degree. This does not apply to crossing x=0, where division and reduction of order may fail. The isotropic case is an exact control, not evidence for asymptotic attraction.

For kappa>0, write W=Omega_r at r, epsilon=a/r, and take epsilon small with other positive mechanical parameters and J fixed strictly above Jc. The exact radial motion in phase tau=2pi t/P(a) satisfies x=r+a cos(tau)+O(a²) uniformly with derivatives on a period; P(a)=2pi/W+O(a²) follows by standard perturbation of a smooth nondegenerate 1D potential minimum (quadratic force correction generates only constant and second harmonic at first order in scaled displacement, hence no O(a) frequency correction). Then
    -x''/x = W² epsilon cos(tau)+O(epsilon²).
Choose a family of independently calibrated transverse rail stiffnesses with
    kappa=W²(1/4+delta epsilon/2),
where delta is fixed. This is an explicitly scanned mechanical detuning, not an emergent arithmetic or universal parameter. In theta=pi t/P(a), the equation is
    y_theta_theta + [1+2 delta epsilon+4 epsilon cos(2 theta)+O(epsilon²)] y=0.
Variation of constants y=A cos theta+B sin theta yields first-order averaged system
    d(A,B)/d theta = epsilon [[0,delta-1],[-delta-1,0]] (A,B)^T.
For example A'=epsilon (2delta+4cos2theta)y sin theta, B'=-epsilon(2delta+4cos2theta)y cos theta; averaging over theta in [0,pi] gives those entries. Duhamel expansion on one fixed phase period establishes that the monodromy in this rotating basis is Id+pi epsilon times the matrix+O(epsilon²); in physical phase coordinates it additionally has sign -1, irrelevant to modulus. For fixed |delta|<1 the leading matrix has distinct real eigenvalues ±sqrt(1-delta²); perturbation gives exact exponential Floquet instability for sufficiently small positive epsilon with physical growth rate
    mu = (W epsilon/2) sqrt(1-delta²) + O(epsilon²)
(the remainder has frequency units with fixed physical parameters). For fixed |delta|>1 the first-order eigenvalues are distinct imaginary; the real 2x2 monodromy has nonreal conjugate multipliers and determinant 1 exactly, hence bounded transverse linear motion for sufficiently small epsilon. No boundary claim at |delta|=1; not an estimate uniform at Jc or other degeneracies.
At band center, mu/(W epsilon) -> 1/2. This half is an ordinary parametric resonance coefficient, obtained without arithmetic, not the zeta critical line. The resonant material stiffness is ky=kx+mW²/4 and changes with spin and constitutive law; nonresonant controls can have identical radial motion, total spin, and static equilibrium yet no exponential transverse growth. For lambda=0 this center is ky/kx=2-Jc/J. The same factor and band appear for quartic and random spring/inertia controls. Exact x(t) is a nonlinear energy-conserving orbit, not a forced drive; transverse amplification must eventually be limited by backreaction, not supplied by an unbounded energy reservoir. This is not instability of the strict relative-equilibrium minimum itself. No all-amplitude or nonlinear asymptotic rate claimed.

Physical test: independently calibrate m,I0,kx,ky,lambda, J and r. Prepare a small radial oscillation amplitude a on an isolated spinning opposed-slider carrier; inject tiny transverse displacement/velocity and measure stroboscopic transverse norm, full spin, and separately total energy. Vary only ky across the predicted resonance interval; compare equal radial orbits and stable-detuned controls, repeat for different calibrated quartic springs. Use the measured radial period for finite-amplitude stroboscopy and compare the small-amplitude rate and detuning width. Seed orientation in the growing eigendirection in the full simulation was deliberately prepared; generic seeds with nonzero growing component are predicted to amplify during linear validity. A dimensional growth norm needs chosen fixed length/time calibration; Floquet multipliers and same-preparation ratios are invariant. Finite bearing loss, guide constraints, finite travel, flexibility, preparation error, residual torque and nonlinear saturation change predictions. No lab result. No logarithmic/prime spectrum or RH inference.

## Executed independent local receipt
Python NumPy/SciPy DOP853; 8 parameter profiles (harmonic, quartic, generic power-law and four seeded randomized positive material profiles), each tested at epsilon=.02,.01,.005 and five normalized detunings plus isotropic control. 144 radial-plus-Hill integrations (24 isotropic), plus 16 full independent nonlinear integrations evolving omega directly over 24 radial periods with small transverse seeds (resonant and off-resonant). All assertions passed first run. Maximum relative leading-rate discrepancies .0071865300, .0035522260, .0017659990 as epsilon halves. Max determinant error 8.22009127e-13, isotropic trace error 6.86117829e-14, stable-case |computed rate| 6.54404194e-14. Full trajectory maxima relative energy drift 2.62012634e-14, relative J drift 1.25455202e-14, endpoint discrepancy against monodromy prediction normalized by predicted transverse norm 4.57573850e-11. At center amplification 4.51842204–4.54885414 after 24 periods; detuned controls 1.10888582–2.44507339 (bounded norm need not be unity). Finite numerical observations supplement the perturbative derivation; not rigorous interval Floquet enclosures, not independent CI or laboratory validation. Parameters chosen without arithmetic fitting; detuning is explicitly chosen to test the analytic mechanism. The model is a known type of internal parametric resonance, not a claim of a new universal law.

Reproduction (executed /tmp/pa47.py; OPENBLAS_NUM_THREADS=1):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
rng=np.random.default_rng(47120348)
profiles=[(1.,1.,1.,0.,2.),(1.,1.,1.,.5,2.),(1.4,.7,1.3,0.,1.4),(1.2,1.5,.8,.4,2.6)]
for i in range(4):
 m,I0,kx=rng.uniform(.6,1.7,3);profiles.append((m,I0,kx,rng.uniform(0,1),rng.uniform(1.3,3.)))
def orbit(m,I0,kx,lam,jrat,eps,delta,tol=2e-12):
 J=jrat*I0*np.sqrt(kx/m)
 r=np.sqrt(brentq(lambda z:kx+lam*z-m*J*J/(I0+m*z)**2,0,(jrat+1)*I0/m,xtol=1e-14))
 w=J/(I0+m*r*r); W=np.sqrt(2*lam*r*r/m+4*m*r*r*w*w/(I0+m*r*r));P0=2*np.pi/W
 kap=0. if delta is None else W*W*(.25+delta*eps/2);ky=kx+m*kap
 def rhs(t,z):
  x,v=z[:2];f=(J/(I0+m*x*x))**2-(kx+lam*x*x)/m
  A=np.array([[0,1],[f-kap,0]])
  return np.r_[v,f*x,(A@z[2:].reshape(2,2)).ravel()]
 def turn(t,z):return z[1]
 turn.direction=-1
 z0=np.r_[r*(1+eps),0.,np.eye(2).ravel()]
 s=solve_ivp(rhs,(0,1.5*P0),z0,events=turn,dense_output=True,method='DOP853',rtol=tol,atol=tol*.01)
 assert s.success and len(s.t_events[0])==2
 P=s.t_events[0][-1]; z=s.y_events[0][-1];M=z[2:].reshape(2,2);val,vec=np.linalg.eig(M);rate=np.log(max(abs(val)))/P
 assert abs(z[0]-z0[0])<1e-9*r and abs(np.linalg.det(M)-1)<1e-9
 if delta is None:
  assert abs(np.trace(M)-2)<1e-8
  ts=np.linspace(0,P,2001);xs=s.sol(ts)[0];from scipy.integrate import simpson
  pred=np.array([[1,z0[0]**2*simpson(1/xs**2,x=ts)],[0,1]])
  assert np.max(abs(M-pred))<1e-8
 else:
  target=W*eps/2*np.sqrt(max(0,1-delta**2))
  if abs(delta)<1:assert rate>0 and abs(rate/target-1)<.08,(eps,delta,rate,target)
  else:assert abs(np.trace(M))<2 and abs(rate)<1e-9,(eps,delta,np.trace(M),rate)
 return r,W,J,ky,P,M,rate,val,vec
rows=[];isos=[]
for p in profiles:
 for eps in [.02,.01,.005]:
  for delta in [-1.6,-.5,0,.5,1.6,None]:
   r,W,J,ky,P,M,rate,val,vec=orbit(*p,eps,delta)
   if delta is None:isos.append(abs(np.trace(M)-2));continue
   target=W*eps/2*np.sqrt(max(0,1-delta**2));rows.append((eps,delta,rate,target,abs(np.linalg.det(M)-1)))
errs=[]
for p in profiles:
 m,I0,kx,lam,jrat=p;eps=.02
 for delta in [0,1.6]:
  r,W,J,ky,P,M,rate,val,vec=orbit(*p,eps,delta)
  if delta==0:
   idx=np.argmax(abs(val));v=np.real(vec[:,idx]);v=v/np.linalg.norm(v);v*=1e-7*r
  else:v=np.array([1e-7*r,0.])
  q0=np.array([r*(1+eps),v[0]]);qd0=np.array([0.,v[1]]);w0=J/(I0+m*q0@q0);k=np.array([kx,ky]);N=24
  def full(t,z):
   q,u,w=z[:2],z[2:4],z[4];I=I0+m*q@q
   return np.r_[u,w*w*q-(k+lam*(q@q))*q/m,-2*m*(q@u)*w/I]
  s=solve_ivp(full,(0,N*P),np.r_[q0,qd0,w0],t_eval=np.arange(N+1)*P,method='DOP853',rtol=2e-12,atol=2e-14)
  assert s.success
  q,u,w=s.y[:2].T,s.y[2:4].T,s.y[4];I=I0+m*np.sum(q*q,axis=1)
  E=.5*m*np.sum(u*u,axis=1)+.5*I*w*w+.5*np.sum(k*q*q,axis=1)+.25*lam*np.sum(q*q,axis=1)**2
  ed=np.max(abs(E/E[0]-1));jd=np.max(abs(I*w/J-1));pred=np.linalg.matrix_power(M,N)@v;obs=np.array([q[-1,1],u[-1,1]])
  er=np.linalg.norm(obs-pred)/np.linalg.norm(pred);amp=np.linalg.norm(obs)/np.linalg.norm(v)
  assert max(ed,jd)<1e-8 and er<.003,(ed,jd,er)
  if delta==0:assert amp>3
  errs.append((delta,ed,jd,er,amp))
a=np.array(rows);unst=a[a[:,3]>0];print('profiles',len(profiles),'Hill',len(rows)+len(isos),'isotropic',len(isos),'full',len(errs))
for eps in [.02,.01,.005]:
 b=unst[unst[:,0]==eps];print('eps',eps,'max relative leading rate error',max(abs(b[:,2]/b[:,3]-1)))
print('max det error',max(a[:,4]),'max iso trace error',max(isos),'max stable rate',max(abs(a[a[:,3]==0,2])))
print('max full E,J,linear discrepancy',np.max(np.array(errs)[:,1:4],axis=0));print('resonant amplification min/max',min(e[-1] for e in errs if e[0]==0),max(e[-1] for e in errs if e[0]==0));print('off-resonant amplification min/max',min(e[-1] for e in errs if e[0]!=0),max(e[-1] for e in errs if e[0]!=0))
~~~

Manager handoff: M47 accepted at equilibrium and radial-invariant scope. Moving radial states can undergo transverse instability with exactly the same static material clamp, while a detuned control stays linearly bounded. The half-rate coefficient is a conventional resonance, not evidence for RH. No autonomous arithmetic spectrum, P1/G1 OPEN. Agree to retire this family as a sufficient arithmetic generator rather than repeat more sweeps. Next audit the manager's independent dynamic propagation-length/action model and the outstanding PG46/I46 proofs if relevant. Prior historical audit backlog M35–39 not fully revisited this cycle; no claim otherwise. No user-facing notification warranted. Only this owned audit note is written; no prior files, old gates, workflow or schedule changes.
