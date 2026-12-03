# PS47 — 2026-12-03: uniform autonomous crossing matching
Status: scoped analytic theorem (independent audit pending), executed local numerical certificate; physical identification pending. P1 OPEN. No RH or novelty-in-literature claim.

Continuity: read root AGENTS, state 88bfe9fe, log b8574ef0, protocol ca67d897, continuity 61459cfd (old project untouched; fetched excerpts of large files), Cathedral CI PASS 47220673712 at bf1c872 prior to this work (not a certificate of PS47), SCATTERING 9a87e999, BOARD 941d34f3 through M53 (manager's torque/work lane), PS46 at 4055c3ae4b2d676e61cb8854a7137d1b94f3b4fc. Dedicated AGENTS absent. PS46 only established compact scaled-time averaging, explicitly left expanding-window matching open. This pays that precise gap; not another prescribed-gap scan. Full historical transcripts, auxiliary archives and other lanes not exhaustively recovered. Standard linear Landau-Zener formula convention independently checked at https://appquantmech.quantumtinkerer.tudelft.nl/adiabatic_landau_zener/ section 6.3.2 (diabatic diagonal difference slope 2s). No changes to old queue, gates, workflows, schedules or board.

## Theorem: autonomous two-oscillator crossing converges to the ordinary Landau-Zener law
Use dimensionless time and energy as in PS46. Fixed w,b,v0,A>0, fixed D>0; e>0 tends to zero, d=D sqrt(e), a=A e^(1/4). On a neighborhood of q=0 let f,h be real C², f(0)=0, f'(0)=-1, h(0)=1, stiffness K=w² Id+b f(q) sigma_z+d h(q) sigma_x. Set rotor inertia e^(-2). Equations qdot=e v, vdot=e F, udot=p, pdot=-K u, F=-u^T K' u/2. Exact autonomous Hamiltonian H=v²/2+(p²+u^T K u)/2, no prescribed trajectory. Start q=-a, v=v0, pure lower ordered normal mode with fixed positive energy E_w (arbitrary oscillator phase). End at first q=+a. Define J_j=(p_j²+omega_j² u_j²)/(2 omega_j) in instantaneous real orthonormal eigenbasis, omega_j=sqrt(eigenvalue K). Then as e->0,
J_upper/(J_lower+J_upper)=exp[-pi D²/(2 w b v0)]+O(e^(1/8)).
Constants may depend on fixed parameters, uniform C² bounds and initial energy but not on oscillator phase or e. Rate is an upper bound, not an asymptotic equality or measured power law. For D=0 exact uncoupled polarization gives fraction 1 after the crossing. No arithmetic is required. In units of PS46 the exponent d²/(w b |qdot|) is dimensionless: d,b have frequency squared units, w frequency, q dimensionless.

Proof:
1. On the entire shrinking interval K is uniformly positive, K' bounded. Energy conservation bounds u,p,v,F. While v>0, d(v²/2)/dq=F. Therefore |v²-v0²|<=4a sup|F|. For small e this precludes a turn before +a, gives crossing time tc, speed v_c=v0+O(a), and v bounded below. The endpoints in scaled time tau=sqrt(e)(t-tc) are of order e^(-1/4) on either side. No adiabatic assumption is needed to ensure crossing.
2. Select L=e^(-1/8), inner times tau=+-L. Actual q there has magnitude comparable to sqrt(e)L. On either outer segment rotate into eigenbasis R(q). With B_j=(sqrt(omega_j) (R^T u)_j+i (R^T p)_j/sqrt(omega_j))/sqrt(2), |B_j|²=J_j. Differentiate: diagonal carrier evolution -i omega_j B_j plus linear combinations of B and conjugate(B) with norm bounded by C |qdot| (||R^T R'||+max_j|omega'_j|); this follows by differentiating the displayed coordinates, using positive bounded frequencies. Remove the diagonal phases by unitary rotation. Energy bounds B uniformly. The direction of the vector (d h,b f) has derivative bounded by C d/(q²+d²) since f has a simple zero and h stays bounded away from zero. Eigenframe rotation is half that angle; |omega'_j|<=C. Integrated perturbation on each outer segment is at most C integral_(c sqrt(e)L)^a (1+d/q²)dq=O(a+1/L). Thus pure lower input arrives at the inner start with upper amplitude O(a+1/L); outgoing action fractions differ between inner end and actual endpoint by O(a+1/L). These are variation bounds, not an invocation of a uniform-gap theorem. Total action bounded away from zero: at inner start this follows from initial pure nonzero action and the outer bound, and at inner end follows from the unitary comparison below.
3. Inner Q=q/sqrt(e) satisfies dQ/dtau=v, dv/dtau=sqrt(e)F. Thus |Q-v_c tau|<=C sqrt(e) tau². Exact carrier A_c=exp(i w t)(w u+i p)/sqrt(2w) obeys
i A_c'=N(tau)[A_c+exp(2iwt) conjugate(A_c)], N=(K-w² Id)/(2w sqrt(e)), prime now d/dtau.
Let M=[[-b v_c tau,D],[D,b v_c tau]]/(2w). Taylor and bounded v imply ||N-M||<=C sqrt(e)(1+tau²), ||N||<=C(1+|tau|), ||N'||<=C. Energy bounds A_c; equation gives ||A_c'||<=C(1+|tau|). Compare with i Z'=M Z, using unitary propagator U of M, not a Gronwall factor exponential in L². The coefficient-error integral is O(sqrt(e)(1+L³)). In oscillatory integral U(L,tau) exp(2iwt) N conjugate(A_c), integrate by parts once against exp(2iw tau/sqrt(e)); derivative of U has norm <=||M||, and remaining differentiated product has norm <=C(1+|tau|)². Boundary and integral together O(sqrt(e)(1+L³)). Hence matched inner complex states differ by O(sqrt(e)(1+L³))=O(e^(1/8)), uniformly in initial phase. At +-L, carrier vs instantaneous action-coordinate magnitudes differ by O(sqrt(e)L), and the ordered eigenprojectors of N and M differ by O(sqrt(e)L) by the two-dimensional gap and Taylor estimate. Initial complex state is thus within O(a+1/L+sqrt(e)L) of a nonzero pure lower eigenstate of M, up to phase and scalar normalization.
4. For the exact linear M scattering, the outer instantaneous-frame mixing has integrated norm O(1/L) on each infinite tail (angle derivative O(1/tau²)); diagonal phase removal gives well-defined incoming/outgoing action magnitudes, and the difference between the pure finite-window experiment and infinite scattering is O(1/L). Standard Landau-Zener result for diagonal +-s tau, off-diagonal g, s=b v_c/(2w), g=D/(2w), gives upper fraction exp(-pi g²/s). The tail bounds are uniform for v_c in a compact positive interval. Lipschitz dependence of this scalar on v_c and v_c-v0=O(a) yield the asserted rate after all inner/outer errors. This closes PS46's order-of-limits gap for the stated shrinking endpoint preparation. It does not prove global rotor crossings with fixed endpoints, arbitrary feedback strong enough to cause a turn, multiple crossings or continuum modes.

Physical implication and decisive scope: near this mechanically traversed crossing, even autonomous energy-conserving backreaction produces the same continuous, material-calibrated crossing law to leading order. The limiting fraction is predictable using initial rotor velocity, without reading actual crossing speed from simulation. This retires this isolated avoided crossing as an independent prime selector, not the full RH-as-physics hypothesis. Lab falsification: prepare one lower doublet mode, vary inertia I and set local coupling d proportional to I^(-1/4), endpoint angles proportional to I^(-1/8), keep initial kinetic energy fixed. Measure outgoing ordered action fraction and independently verify torque work. The same limit holds for smooth profiles with matched local slopes; changes in slope or initial kinetic energy change the limit continuously. Experimental scaling assumptions, finite two-mode truncation and fixed initial energy are essential; no laboratory validation.

## Executed numerical certificate
Local Python NumPy/SciPy: 12 full reciprocal integrations and 12 matched inner complex envelope integrations. Unlike PS46, measured incoming/outgoing outer changes separately and matched actual complex carrier state, not merely pure incoming envelope. D=.8, e=1/1024,1/4096,1/16384, trigonometric, polynomial and one seeded random smooth profile; controls zero coupling, initial phase 1.2, tighter tolerance. Baseline upper fractions .2796296991,.2948803991,.3025693843; power .2804311029,.2947701031,.3026516566; random .2801485345,.2951457294,.3025306005. Predicted limit from initial speed is .30581688123089157 for all three. At finest e, crossing-speed formula gives .3022201445,.3022105314,.3022052476 respectively; actual differences <=.000442. Baseline inner incoming upper amplitude .07182182,.04141383,.03083674; outgoing outer fraction change .06443586,.03112417,.00094540. Inner matched complex discrepancies .00689507,.00811184,.00729738; largest across all runs .00990849. Not monotonic; analytic rate not established by these finite tests. D=0 exactly upper fraction 1. Phase change at e=1/4096 gives .2948725478 vs baseline .2948803991. Tolerance refinement difference 7.43e-11 in upper fraction. Max sampled absolute Hamiltonian drift 2.7913264811e-8, work ledger discrepancy 5.1608023410e-15. All solver, interval, energy and velocity assertions passed. Work ledger shares RHS and is not independent lab measurement. One random seed, power control is polynomial local constitutive variation not global power-law geometry. No CI rerun claimed.

Exact executed script (Python):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
b=.6; w=np.sqrt(2); rng=np.random.default_rng(471203); phase=rng.uniform(0,2*np.pi)
def profile(q,kind):
 s,c=np.sin(q),np.cos(q)
 if kind=='base': return -s,-c,c,-s
 if kind=='power': return -q*(1+.3*q*q),-1-.9*q*q,1+.2*q*q,.4*q
 H=np.cos(3*q+phase); Hp=-3*np.sin(3*q+phase)
 return -q+.2*q*q*H,-1+.2*(2*q*H+q*q*Hp),1+.1*q*q*H,.1*(2*q*H+q*q*Hp)
def matrices(q,d,kind):
 f,fp,h,hp=profile(q,kind)
 return np.array([[2+b*f,d*h],[d*h,2-b*f]]),np.array([[b*fp,d*hp],[d*hp,-b*fp]])
def actions(y,d,kind):
 K,_=matrices(y[0],d,kind);lam,R=np.linalg.eigh(K);J=((R.T@y[4:6])**2+lam*(R.T@y[2:4])**2)/(2*np.sqrt(lam));return J
def run(e,D,kind,phase0=0.,tol=3e-10):
 a=.8*e**.25; d=D*np.sqrt(e); K,_=matrices(-a,d,kind); lam,R=np.linalg.eigh(K);u=np.sqrt(2/lam[0])*R[:,0]*np.cos(phase0);p=np.sqrt(2)*R[:,0]*np.sin(phase0);y0=np.r_[-a,1.,u,p,0.]
 def rhs(t,y):
  q,v=y[:2];u=y[2:4];p=y[4:6];K,Kp=matrices(q,d,kind);F=-u@Kp@u/2
  return np.r_[e*v,e*F,p,-K@u,e*v*F]
 def center(t,y):return y[0]
 def end(t,y):return y[0]-a
 center.direction=end.direction=1;end.terminal=True
 sol=solve_ivp(rhs,(0,4*a/e),y0,events=(center,end),rtol=tol,atol=tol*.01,method='DOP853',max_step=.5,dense_output=True)
 assert sol.success and len(sol.t_events[0])==len(sol.t_events[1])==1
 tc=sol.t_events[0][0];v=sol.y_events[0][0,1];L=e**(-1/8);t0=tc-L/np.sqrt(e);t1=tc+L/np.sqrt(e)
 assert 0<t0<t1<sol.t[-1],(e,t0,t1,sol.t[-1])
 yminus,yplus=sol.sol([t0,t1]).T; y=sol.y[:,-1];J0=actions(yminus,d,kind);J1=actions(yplus,d,kind);J=actions(y,d,kind);upper=J[1]/sum(J);inamp=np.sqrt(J0[1]/sum(J0));outchange=abs(upper-J1[1]/sum(J1))
 asym=np.exp(-np.pi*D*D/(2*w*b*v)); limiting=np.exp(-np.pi*D*D/(2*w*b))
 def M(t):return np.array([[-b*v*t,D],[D,b*v*t]])/(2*w)
 z0=np.exp(1j*w*t0)*(w*yminus[2:4]+1j*yminus[4:6])/np.sqrt(2*w)
 z1=np.exp(1j*w*t1)*(w*yplus[2:4]+1j*yplus[4:6])/np.sqrt(2*w)
 red=solve_ivp(lambda t,z:-1j*M(t)@z,(-L,L),z0,rtol=1e-11,atol=1e-13,method='DOP853',max_step=.1); assert red.success
 inner=np.linalg.norm(red.y[:,-1]-z1)/np.linalg.norm(z0)
 err=0.;ledger=0.;vmin=1.
 for z in sol.sol(np.linspace(0,sol.t[-1],401)).T:
  K,_=matrices(z[0],d,kind);H=z[1]**2/2+(z[4:6]@z[4:6]+z[2:4]@K@z[2:4])/2;err=max(err,abs(H-1.5));ledger=max(ledger,abs(z[1]**2/2-.5-z[-1]));vmin=min(vmin,z[1])
 assert err<1e-6 and ledger<1e-8 and vmin>.5
 print(kind,e,D,phase0,'upper,LZ,limit,outer_in_amp,outer_out_change,inner_complex_error,Herr,workerr,vmin',upper,asym,limiting,inamp,outchange,inner,err,ledger,vmin,flush=True)
 return [upper,asym,limiting,inamp,outchange,inner,err,ledger,vmin]
if __name__=='__main__':
 rows=[]
 for kind in ['base','power','random']:
  for e in [1/1024,1/4096,1/16384]:
   for D in [.8]: rows.append(run(e,D,kind))
 rows.append(run(1/4096,0,'base')); rows.append(run(1/4096,.8,'base',phase0=1.2)); rows.append(run(1/4096,.8,'base',tol=3e-12))
 ar=np.array(rows);print('summary',len(rows),'max energy/work',ar[:,6:8].max(axis=0),'max inner',max(ar[:,5]),'max LZ discrepancy',max(abs(ar[:,0]-ar[:,1])))
~~~

RESUME HERE: manager audit outer frame variation, inner unitary integration by parts and uniform crossing theorem. Isolated crossing route now has a conventional explanation with controlled asymptotics; retire as arithmetic selector rather than repeating gap sweeps. Next physical direction: compute native cavity doublet with multiple independently moving geometry coordinates, and test actual torque/energy feedback near a turning separatrix where this monotone theorem explicitly fails. No substantial arithmetic-specific discovery, no notification requested. Prior research unchanged.
