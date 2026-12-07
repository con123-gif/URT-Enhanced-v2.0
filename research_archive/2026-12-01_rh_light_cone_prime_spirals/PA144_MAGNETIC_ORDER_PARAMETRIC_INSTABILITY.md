# PA144 — ordering instability in static magnetic channels (2026-12-07)

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact linear section counterexample and executed local numerical checks. P1/G1 OPEN. Independent audit lane, manager handoff. No fundamental physical discovery or broad RH falsification.

## Preflight and audit
Read root AGENTS.md a45bff80, BOARD.md 5ac9045e (M144 and M143 entries), LOG_TIME.md 59aeeff7 (L37), AUDIT.md e667c91f, directory listing including PA142/143 and related Floquet notes. Earlier PA143 and M143 concerned detector aperture and integrable strip rotations, not this matched-profile ordering counterexample. Full historical conversation, older Cathedral state/protocol/CI and all specialist archives not exhaustively retrieved; no literature novelty assertion. Separate research directory only, no gate or workflow changes.

M144 ACCEPT scoped section reduction: v=1, s=v_y and v_x>0 imply ds/dx=B and dy/dx=s/sqrt(1-s²). Hamiltonian -sqrt(1-s²)+V with V_y=-B has area-preserving section map. Ray variational generator has trace zero, determinant-one fundamental solution; elliptic/hyperbolic trace test correct away from endpoints. Strip matched RMS is global over x,y, not matched local topology, and reported residence is sampled finite-x confinement, not infinite-time island measure. Static autonomous section energy confines below saddle within forward component; no proof of trapping from linear monodromy alone. No independent rerun of manager ensemble.

L37 ACCEPT scoped fixed finite-grid asymptotic: positive H bounds Cartesian amplitudes for the positive self and cross potentials used. Under separate rotations the nonzero quartic frequencies are fixed away from zero for fixed unequal positive gaps (not uniformly as gaps merge); action-only zero carrier contributes no action derivative. Integration by parts gives O(1/tau) action tail because the differentiated bounded polynomial is O(1/tau), and spatial terms are integrable O_grid(tau^-2). Positive limiting actions permit smooth angle lifts and logarithmic phase correction, with delta=Delta*tau+O(log tau), hence infinitely many opposite q signs using the given exact quadrature identity. No continuum or zero-action result. Averaged bound B uses endpoint absolute maximum; simplification N(3g-kappa)/4 is valid for the stated g=1,kappa=.5 and usual 0<=kappa<=g range, not for arbitrary positive kappa. No extension of finite-window averaging. Author-only numerical ledger, not independently replayed.

## Exact matched-histogram counterexample

Unit-speed unit-period torus in nondimensional coordinates, prescribed static perpendicular field B(x,y)=-k(x) sin(2*pi*y)/(2*pi). Angular-frequency units restored by speed/length. Both y=0 and y=1/2 with s=0 are invariant forward rays. The y=0 ray is locally focusing everywhere when k>0. Linearization is eta'=xi, xi'=-k(x) eta, primes denote x derivatives, NOT time. On a constant segment k=w² of length L, exact transfer F(w,L)=[[cos(wL),sin(wL)/w],[-w sin(wL),cos(wL)]], determinant 1. Actual kinetic energy is constant since magnetic force perpendicular to velocity; no claim of conservation of transverse variational norm.

Choose positive w+=3*pi/2, w-=3*pi/4, high-field fraction d=1/3. Chosen illustrative geometry, not derived universal numbers, not fitted to zeta. Profile k_1 has high segment d then low segment 1-d, periodically extended. Profile k_j(x)=k_1(j*x) for integer j has exactly the same distribution of B over the unit torus, same mean, RMS, all field-value moments, same ray, speed and kinetic energy, but different ordering in x. For j=1 each segment is a quarter oscillation: M_1=F(w-,1-d)F(w+,d)=diag(-2,-1/2). Hyperbolic; one transverse multiplier magnitude 2, one 1/2, trace -5/2. For j=2 each segment is an eighth oscillation; trace of half-cell product = 1-(2+1/2)/2=-1/4, determinant 1. Trace of full-unit product = (-1/4)^2-2=-31/16, strictly elliptic. The two profiles differ in fundamental spatial period: this is the physical ordering variable, not a matched spatial autocorrelation. Thus positive local focusing, identical field histogram and conserved energy do not determine linear stability. The linear half-line amplitude threshold cannot be inferred from such moments alone. No claim of exact nonlinear boundedness on the elliptic branch or unbounded physical velocity on the unstable branch. Since fundamental solution depends continuously on L1 coefficients (bounded-coefficient integral equation plus Gronwall), strict trace inequalities persist for sufficiently close smooth positive periodic approximations, including Fejer smoothing. Compress the smooth profile as above to maintain identical histogram within each pair. Random and inverse-square Fourier controls use matched mean and variance; random control crosses negative k, so not an everywhere-focusing control.

Lab prediction: independently map a static transverse magnetic field with calibrated longitudinal pattern and same value histogram, prepare equal-energy forward charged particles near center with calibrated transverse displacement and velocity, measure full two-coordinate transverse section response after each unit longitudinal length. Estimate transfer via independent small perturbations; compare single and split cell orders, keeping physical length and detector convention fixed. For single cell an unstable eigen-preparation has 2^n linear amplitude gain; split cell has bounded linear iterates, not necessarily norm one. Finite perturbations only follow this prediction while sufficiently near the ray. External field source is not dynamical material; conventional parametric resonance, not arithmetic dynamics. No lab or independent CI validation.

## Executed certificate
Local container NumPy/SciPy /tmp/pa144.py, OPENBLAS_NUM_THREADS=1, exit 0. Three exact transfer products; 16 variational integrations (8 profiles at two tolerances), four independent Cartesian physical-time trajectories with event-resolved piecewise field, 72 segment integrations total. All assertions passed. Traces j=1,2: exact -2.5,-1.9375; Fejer N16 -2.4335510935,-1.9411172296; Fejer N64 -2.4821340422,-1.9384832428; power N16 -2.6618849422,-1.9285494210; random N16 -2.3933249269,-1.9379979838. Max determinant discrepancy 1.154e-13, refinement matrix discrepancy 1.533e-9. Fejer positive by nonnegative convolution, random sampled minimum -5.032. Physical-time six-unit gains for initial (eta,s)=(e,e), e=1e-5 and 1e-6: j1 45.25486568,45.25483459; j2 2.19935278,2.19935280. Max relative discrepancy vs linear prediction 2.075e-6, max squared-speed deviation 1.777e-15. Finite numerical tolerance checks not certified ODE error bounds. Selected geometry and one random seed, no empirical fundamental law.

Exact executed replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm
pi=np.pi
wp,wm=3*pi/2,3*pi/4
d=1/3
kplus,kminus=wp**2,wm**2
mean=d*kplus+(1-d)*kminus
sd=np.sqrt(d*(kplus-mean)**2+(1-d)*(kminus-mean)**2)

def segment(w,L):
 return np.array([[np.cos(w*L),np.sin(w*L)/w],[-w*np.sin(w*L),np.cos(w*L)]])
for j in (1,2,3):
 A=segment(wm,(1-d)/j)@segment(wp,d/j)
 M=np.linalg.matrix_power(A,j)
 print('exact',j,np.trace(M),np.linalg.eigvals(M),np.linalg.det(M))
 assert abs(np.linalg.det(M)-1)<1e-13
 if j==1: assert abs(np.trace(M)+2.5)<1e-13
 if j==2: assert abs(np.trace(M)+1.9375)<1e-13

def fourier(N,kind):
 n=np.arange(1,N+1,dtype=float)
 c=(kplus-kminus)*np.exp(-1j*pi*n*d)*np.sin(pi*n*d)/(pi*n)
 if kind=='fejer': c*=1-n/(N+1)
 elif kind=='power':c=n**-2+0j
 elif kind=='random':c=abs(c)*np.exp(1j*np.random.default_rng(144).uniform(0,2*pi,N))
 if kind!='fejer':c*=sd/np.sqrt(2*np.sum(abs(c)**2))
 return n,c

for kind,N in [('fejer',16),('fejer',64),('power',16),('random',16)]:
 n,c=fourier(N,kind)
 for j in [1,2]:
  def k(x):return mean+2*np.real(np.dot(c,np.exp(2j*pi*n*j*x)))
  def rhs(x,u):return (np.array([[0,1],[-k(x),0]])@u.reshape(2,2)).ravel()
  m=[]
  for tol in [1e-9,1e-12]:
   sol=solve_ivp(rhs,[0,1],np.eye(2).ravel(),rtol=tol,atol=tol/100,max_step=1/(8*N*j));assert sol.success
   M=sol.y[:,-1].reshape(2,2);m.append(M)
  err=np.max(abs(m[0]-m[1]));det=abs(np.linalg.det(M)-1);tr=np.trace(M)
  print(kind,N,j,'trace',tr,'deterr',det,'refine',err,'min k',min(k(x) for x in np.linspace(0,1,4097)))
  assert err<1e-7 and det<1e-8
  if kind=='fejer' and N==64:assert (abs(tr)>2)==(j==1)
# nonlinear physical-time integration, exact piecewise field in x via events, using independent velocities
for j in [1,2]:
 def flow(k):
  def rhs(t,u):
   x,y,vx,vy=u;B=-k/(2*pi)*np.sin(2*pi*y)
   return [vx,vy,-B*vy,B*vx]
  return rhs
 M=np.linalg.matrix_power(segment(wm,(1-d)/j)@segment(wp,d/j),j)
 for e in [1e-5,1e-6]:
  u=np.array([0.,e,np.sqrt(1-e*e),e]);t=0.;err=0
  for p in range(6*j):
   for k,xend in [(kplus,(p+d)/j),(kminus,(p+1)/j)]:
    def event(t,u):return u[0]-xend
    event.terminal=True;event.direction=1
    sol=solve_ivp(flow(k),(t,t+3),u,events=event,rtol=1e-11,atol=1e-13,max_step=.025)
    assert sol.success and len(sol.t_events[0])==1
    err=max(err,np.max(abs(np.sum(sol.y[2:]**2,axis=0)-1)))
    t=sol.t[-1];u=sol.y[:,-1]
  ref=np.linalg.matrix_power(M,6)@np.array([e,e]);dif=np.linalg.norm(u[[1,3]]-ref)/np.linalg.norm(ref)
  print('physical',j,e,'gain',np.linalg.norm(u[[1,3]])/(np.sqrt(2)*e),'relerr',dif,'speed2err',err)
  assert dif<1e-3 and err<1e-9
~~~

RESUME HERE / manager handoff: accept M144 only at finite residence and linear trace scope; PA144 excludes interpreting focusing and global moments as stability guarantee. Accept L37 fixed-gap asymptotic at finite grid, positive limiting actions and stated potentials. Retire prescribed static magnetic profile as direct generator; follow manager reciprocal autonomous boundary geometry with independent energy/work ledger and perturbation-order controls; do not duplicate integration or log-time lane. No notification: conventional parametric instability and no new fundamental-law result. Preserve old research and schedules.
