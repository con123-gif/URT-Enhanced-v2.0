# PCE118 — exact nonlinear dark manifold versus transverse instability
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped theorem and sandbox certificate); P1/G1 OPEN. Manager audit requested. Continuation of PCE117_ROTOR_PORT_SPECTRAL_PROTECTION.md (3684f77f), and CONE_ENERGY.md (66f5f61a) mixed Hamiltonian. PCE117 establishes radial linear darkness about the minimum, not nonlinear transverse stability. Root AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD opening and prior files inspected. CI summary read: 47698091779, 413f4f3, predates this work. Historical transcripts not exhaustively recovered; no priority claim. Separate project per explicit directive; no old files, gates, registry, workflows or schedules changed.

## Exact nonlinear invariance and obstruction
Use H=-2 sum_edges w Re(a_u* exp(i theta) a_v)+sum P²/(2I), fixed norm N, wave adot=i A(theta)a, theta_dot=P/I, P_dot=-2g Im(a_u* exp(i theta) a_v). Tree phases zero. Units as in PCE117. H and N conserved exactly: autonomous canonical Hamiltonian and global phase symmetry. No external driving or dissipation.

On the decorated complete binary tree with level-uniform positive tree and sibling weights, a level-constant wave with every theta=P=0 stays in this manifold for arbitrary positive rotor inertias: adjacency at zero phases preserves radial vectors; each sibling product is real nonnegative, so all rotor torques vanish. Uniqueness of ODE then proves exact invariance at arbitrary wave amplitude and time. The radial evolution itself is linear and its frequencies are adjacency eigenvalues, not intrinsically generated logarithmic frequencies. No nonlinear internal leakage if initial conditions and geometry are exactly symmetric.

But invariance does NOT imply transverse stability, even with exact conservation and a globally bounded-below H. Analytic counterexample on the single triangle, root r, symmetric c=(a_u+a_v)/sqrt(2), antisymmetric b=(a_u-a_v)/sqrt(2), tree weight w and sibling weight g. Radial adjacency A_rad=[[0,sqrt(2)w],[sqrt(2)w,g]], eigenvalues lambda±=g/2±Omega with Omega=sqrt(2w²+g²/4). Prepare the lower eigenstate, norm 3. In frame rotating at lambda-, c=C real nonzero, b=0, theta=P=0. Set d=g+lambda-=3g/2-Omega. Linearized transverse equations (b=x+iy):
xdot=d y-g C theta; ydot=-d x; theta_dot=P/I; Pdot=2g C y-g C² theta.
Thus yddot=-d² y+d g C theta, theta_ddot=(2g C/I)y-g C² theta. Characteristic polynomial in growth rate s is
s^4+(d²+g C²/I)s²+d g C²(d-2g)/I=0.
If g>w>0 then 0<d<2g. Constant term is strictly negative for EVERY I>0, so polynomial in s² has one positive root. The exact radial eigenstate is transversely linearly unstable for an open parameter region, irrespective of positive inertia. The real exponent also gives nonlinear orbital instability of the relative equilibrium in the smooth phase-reduced system by the linearized instability theorem (norm fixed; phase removed; transverse perturbations tangent to both). This does not contradict positive quadratic energy at the Perron minimum, since the excited state is not that minimum. Nor does instability establish energy unboundedness or violation of conservation. The existence of a conserved signed-energy exchange is insufficient to constrain all physical modes to imaginary growth exponents. This excludes a particular proposed stability implication, not RH or a universal physical law.

More general radial preparation is a mixture with weight m on lower eigenstate and 1-m on upper, initial eigenbasis coefficients sqrt(3m),sqrt(3(1-m)). In the g/2 rotating frame c(t) is periodic with period 2pi/Omega. Linear transverse equations are bdot=-i(3g/2)b-g theta c(t), Pdot=-2g Im(b* c(t))-g |c(t)|² theta, theta_dot=P/I. Real variational matrix in replay. Floquet multipliers measured by integrating the fundamental matrix; symplectic form checked using Poisson matrix diag([[0,1/2],[-1/2,0]],[[0,1],[-1,0]]). No interval certification for mixed-state numerical instability rates; analytic stationary counterexample independent of numerics.

## Executed local certificate
Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, /tmp/pce118.py. 180 Floquet systems (six coupling controls, six mixtures, five inertias). Uniform g=w=1; generic power ratio g=2^(-.7), not a spatial power-law spectrum; four random g from seed 118. Numerical rate >1e-5 in 18/30 uniform, 18/30 power-ratio, 72/120 random; all 30 Perron-only controls numerically neutral to 1e-7. Max relative symplectic matrix discrepancy 9.835307291546894e-10. Additional 12 analytic stationary comparisons g=1.1,1.25,1.5,2; I=.1,1,10: max rate discrepancy 2.353672812205332e-14.

Uniform case g=w=1, I=.3,m=.5: period 4.1887902047863905, rate .5913060286448288, real multiplier 11.903790761991411. Independent full nonlinear lab-frame ODE: four initial transverse seeds 1e-7,1e-6,3e-6,1e-5 along Floquet vector. After four periods linear gain 20078.9564588491, actual gains 20078.960344, 20079.347653, 20082.475610, 20117.851150. Max trajectory relative discrepancies 8.0143e-7,8.0177e-5,.000721762,.00804102 respectively. Initial all-seed .005 assertion failed at largest seed; retained that as finite-amplitude deviation and added smaller seed to verify local convergence; not an assertion of uniform linear behavior. Four geometric symmetry-breaking runs (tree weights w(1±delta), zero initial transverse seed); final transverse norms for delta=0,1e-7,1e-6,1e-5: 0,.0026545639,.0265465364,.2663536814. Maximum absolute H/N drift among eight nonlinear runs 7.243e-12. Final replay exit 0. No integration beyond four periods, no asymptotic nonlinear saturation or chaotic spectrum claim. Parameters, preparations, tolerance, controls investigator-selected, no fitting; strongest uniform mixed case chosen from grid for nonlinear follow-up, not a blind prediction. Full-history reconciliation, independent audit, laboratory validation and fresh CI outstanding.

Physical discriminator: independently set symmetric couplings and rotor inertia; prepare stationary radial upper/lower adjacency eigenstates or a coherent mixture; add a calibrated tiny antisymmetric wave or rotor seed and record angle, angular momentum (from inertia times angular velocity), and antisymmetric complex amplitude. In units of reference hopping energy J0 and time action/J0, physical growth rates multiply J0/action. For g>w, excited-state early-time growth predicted by positive square root of the above polynomial, with no external pumping. Compare Perron state, exactly symmetric zero-seed, equal and unequal tree couplings, and independent inertia interventions. Observe total H and norm while radial energy redistributes; do not mistake a numerical gain in mixed-coordinate norm for energy amplification. Loss, thermal fluctuations, preparation and calibration errors not modeled. No prime data or golden input. No RH-specific discovery; no user-facing notification warranted.

## Executed reproduction
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigh
from itertools import product
# r,c in frame rotating at g/2. b=(u-v)/sqrt(2).
def prep(w,g,mix):
 A=np.array([[0,np.sqrt(2)*w],[np.sqrt(2)*w,g]])
 ev,V=eigh(A); omega=(ev[1]-ev[0])/2
 z0=np.sqrt(3)*np.array([np.sqrt(mix),np.sqrt(1-mix)])
 coeff=V@np.diag(z0)
 def rc(t):return coeff@np.exp(1j*(ev-g/2)*t)
 return omega,rc

def floquet(w,g,I,mix,tol=2e-10):
 om,rc=prep(w,g,mix); T=2*np.pi/om
 def mat(t):
  c=rc(t)[1]; x,y=c.real,c.imag
  return np.array([[0,1.5*g,-g*x,0],[-1.5*g,0,-g*y,0],[0,0,0,1/I],[-2*g*y,2*g*x,-g*abs(c)**2,0]])
 sol=solve_ivp(lambda t,z:(mat(t)@z.reshape(4,4)).ravel(),[0,T],np.eye(4).ravel(),rtol=tol,atol=tol*.01,method='DOP853')
 assert sol.success
 M=sol.y[:,-1].reshape(4,4); mu=np.linalg.eigvals(M); rate=np.log(max(abs(mu)))/T
 J=np.array([[0,.5,0,0],[-.5,0,0,0],[0,0,0,1],[0,0,-1,0]])
 err=np.linalg.norm(M@J@M.T-J)/np.linalg.norm(J)
 assert err<1e-6,(w,g,I,mix,err)
 return rate,M,T,err

if __name__=='__main__':
 rng=np.random.default_rng(118); best=None; rows=[]
 for label,w,g in [('uniform',1.,1.),('power',1.,2**(-.7))]+[('random',1.,float(g)) for g in rng.uniform(.25,1.5,4)]:
  for mix,I in product([0,.1,.3,.5,.75,1.],[.1,.3,1.,3.,10.]):
   rate,M,T,err=floquet(w,g,I,mix);rows.append((label,w,g,I,mix,rate,err))
   if mix==0:assert abs(rate)<1e-7,(w,g,I,mix,rate)
   if best is None or rate>best[-1]:best=(label,w,g,I,mix,rate)
 print('rows',len(rows),'max symplectic err',max(r[-1] for r in rows),'best',best)
 for lab in ['uniform','power','random']:
  r=[x for x in rows if x[0]==lab]; print(lab,'unstable',sum(x[-2]>1e-5 for x in r),'total',len(r),'max',max(x[-2] for x in r))
 print('uniform cases',[(r[3],r[4],round(r[5],8)) for r in rows if r[0]=='uniform'])
 w=g=1.;I=.3;mix=.5
 rate,M,T,err=floquet(w,g,I,mix,2e-12)
 vals,vecs=np.linalg.eig(M);j=np.argmax(abs(vals));mu=vals[j];v=np.real(vecs[:,j]);v/=np.linalg.norm(v)
 print('selected rate',rate,'mu',mu,'period',T,'v',v)
 om,rc=prep(w,g,mix);r,c=rc(0)
 def full(eps,delta,periods,tol):
  b=eps*(v[0]+1j*v[1]);a=np.array([r,(c+b)/np.sqrt(2),(c-b)/np.sqrt(2)])
  a*=np.sqrt(3/np.vdot(a,a).real); y0=np.r_[a.real,a.imag,eps*v[2],eps*v[3]]
  def deriv(t,y):
   a=y[:3]+1j*y[3:6];th,P=y[6:];phase=np.exp(1j*th)
   A=np.array([[0,w*(1+delta),w*(1-delta)],[w*(1+delta),0,g*phase],[w*(1-delta),g*phase.conjugate(),0]])
   da=1j*A@a;dP=-2*g*np.imag(a[1].conjugate()*phase*a[2]);return np.r_[da.real,da.imag,P/I,dP]
  s=solve_ivp(deriv,[0,periods*T],y0,t_eval=np.arange(periods+1)*T,rtol=tol,atol=tol*.01,method='DOP853');assert s.success
  a=s.y[:3]+1j*s.y[3:6];th,P=s.y[6:];b=(a[1]-a[2])/np.sqrt(2)*np.exp(-1j*g*s.t/2)
  Y=np.array([b.real,b.imag,th,P]);H=-2*np.real(w*(1+delta)*a[0].conj()*a[1]+w*(1-delta)*a[0].conj()*a[2]+g*a[1].conj()*np.exp(1j*th)*a[2])+P**2/(2*I)
  norm=(abs(a)**2).sum(0);conservation=max(np.max(abs(H-H[0])),np.max(abs(norm-norm[0])));assert conservation<1e-8
  return Y,conservation
 for eps in [1e-7,1e-6,3e-6,1e-5]:
  Y,cons=full(eps,0,4,2e-12);pred=np.column_stack([eps*np.linalg.matrix_power(M,k)@v for k in range(5)]);er=np.linalg.norm(Y-pred,axis=0)/np.linalg.norm(pred,axis=0)
  print('seed',eps,'gain',np.linalg.norm(Y[:,-1])/eps,'pred gain',np.linalg.norm(pred[:,-1])/eps,'max relative linear mismatch',max(er),'conservation',cons);assert max(er)<.005 if eps<=3e-6 else max(er)>.005
 for delta in [0,1e-7,1e-6,1e-5]:
  Y,cons=full(0,delta,4,2e-12);print('asymmetry',delta,'transverse norm',np.linalg.norm(Y[:,-1]),'conservation',cons)
  if delta==0:assert np.max(abs(Y))<1e-10
  else:assert np.linalg.norm(Y[:,-1])>delta
 for g in [1.1,1.25,1.5,2.]:
  lam,V=eigh(np.array([[0,np.sqrt(2)],[np.sqrt(2),g]])); d=g+lam[0];c2=3*V[1,0]**2;assert 0<d<2*g
  for I in [.1,1,10]:
   B=d*d+g*c2/I;C=d*g*c2*(d-2*g)/I
   pred=np.sqrt((-B+np.sqrt(B*B-4*C))/2)
   rate,*_=floquet(1.,g,I,1.,2e-12);assert abs(rate-pred)<1e-9
   print('analytic excited',g,I,'rate',pred,'err',abs(rate-pred))
~~~

RESUME HERE: manager audit requested for exact invariance vs open-region instability. Next investigate whether independently arising nonlinear resonant transfer has a robust scale-free observable under energy conservation, rather than merely unstable exponents. No arithmetic hierarchy established. Do not repeat stationary gap or torque-port sweeps.
