# P-Z128 — 2026-12-07 — Autonomous relative holonomy: exact equilibrium bias without dynamical locking

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped ideal Hamiltonian. P1/G1 OPEN. Manager audit requested. Read root AGENTS, continuity 61459cfd, research state 91e1c96f, log 4fccb595, protocol ca67d897, BOARD b3962cfd through M135, ZERO_EXCLUSION 9dcabf1b, SCATTERING 9a87e999 and ARITHMETIC_SPECTRUM e3034a7c. Exact previous P-Z127 diff 7c7900f31394fdf54a3bec4d6d283823b108029d retrieved. Searched board and zero/scattering records for microcanonical and holonomy determinant overlap; older microcanonical models differ. Not exhaustive auxiliary history or literature retrieval. Prior P-Z127 establishes spectral invisibility at articulation and sixth-moment angular response with bridge; here angle is a dynamical coordinate with reaction torque, and the stationary ensemble is computed, not imposed as a fitted angle or prescribed trajectory. No native Cathedral operator, old workflow/gate/queue edits or scheduling changes.

## Exact result

Use P-Z127 five unit masses, 4 real displacement coordinates per mass, positive traps b_i, bonds 01,12,02,03,34,04,24. All bond maps identity except Q02=U=L(i), Q04=V(theta)=L(i cos theta+j sin theta). Left quaternion multiplication L, theta is a periodic generalized coordinate with constant inertia J>0 and conjugate momentum p. Bridge stiffness e=k24>=0; all others positive. Dimensionless H=(v^Tv+x^TK(theta)x+p²/J)/2, K positive definite (sum of positive traps and passive spring squares). Equations x'=v, v'=-Kx, theta'=p/J, p'=-x^T K_theta x/2. Autonomous conservative; no rotor potential or externally maintained drive. In dimensional units J is a generalized rotational moment of inertia, torque has units energy per radian, and the previous displacement, mass and frequency references give the energy scale. No conservation of p asserted.

Let d_i=b_i+sum incident k, eliminate nodes 1 and 3 by scalar Schur complements, defining a=k01*k12/d1, b=k02, c=k03*k34/d3, f=k04 and D0=d0-k01²/d1-k03²/d3, D2=d2-k12²/d1, D4=d4-k34²/d3. The remaining off-diagonal row blocks are -(aI+bU), -(cI+fV), and the bridge -eI. Eliminate nodes 2 and 4 using their scalar 2x2 block tensor I4. The self products are (a²+b²)I and (c²+f²)I, while symmetrized cross product is 2(ac+bf cos theta)I. Consequently

det K(theta) = [d1 d3 (A-B cos theta)]^4,
A=D0(D2 D4-e²)-D4(a²+b²)-D2(c²+f²)-2eac,
B=2ebf.

All matrices are positive definite by positive traps; scalar Schur factors positive for every theta, hence A>B>=0. This is determinant at spectral parameter zero, not a fitted frequency law.

Canonical stationary ensemble at inverse temperature beta>0: Gaussian integration over x,v,p gives angle weight (det K)^(-1/2), hence normalized angular density proportional to (A-B cos theta)^(-2), exactly independent of beta and J. Microcanonical stationary shell delta(H-E)dtheta dx dv dp for E>0: at fixed theta transform to y=(K^(1/2)x,v,p/sqrt J) in R^41, Jacobian sqrt J/sqrt(det K). Integral over the shell is a theta-independent factor proportional to E^(41/2-1). Thus same angular law for every E and J. Integrals of (A-B cos theta)^(-2) and cos theta times it are respectively 2pi A/(A²-B²)^(3/2) and 2pi B/(A²-B²)^(3/2), by differentiation of the elementary reciprocal integral. Exact mean cos theta=B/A and mean sin theta=0. With bridge absent distribution uniform although individual trajectories can exchange rotor energy. Positive bridge gives unique density maximum modulo 2pi at aligned holonomies theta=0 and minimum at pi, no noncollinear maximum; maximum/minimum ratio ((A+B)/(A-B))². No golden angle or universal bias value. This is a stationary ensemble, not an ergodic assumption or proof of dynamical attraction.

Instantaneous physical reaction torque F=-x^TK_theta x/2. At fixed angle canonical mean is -(1/(2 beta)) Tr(K^-1 K_theta) = -2 B sin theta/[beta (A-B cos theta)]. At fixed theta microcanonical sphere covariance is 2E/41 times identity, so mean replaces 1/beta by 2E/41. For a given theta this conditional torque restores toward alignment in mean, but individual torques need not have that sign. A lossless Hamiltonian cannot be assumed to relax to the angle maximizing density. The stationary distribution has nonzero fluctuations and all angles accessible at every E>0 (e.g. put all energy in rotor momentum). The equilibrium angular bias is a measurable consequence of bridge connectivity, not a selected arithmetic spectrum. Finite wave-plus-rotor system does not establish the echo's required signed decay bound.

Physical discriminator: prepare a calibrated quaternionic five-node spring network with independently free relative bond angle, measure thermal angle histogram and mean conditional torque at several independent temperatures and bridge strengths, or sample a calibrated microcanonical ensemble at several energies. Compare fixed-mass/inertia, zero-bridge, uniform, power-law and random stiffness profiles. Predict invariant angle histogram under temperature and inertia changes within the ideal classical model, linear torque scaling with temperature or microcanonical E, and angle bias B/A determined independently from measured stiffness. Need low parasitic rotor potential, angle-independent inertia and accurate generalized spring rotations. Quantum low-temperature occupations, damping and angle-dependent kinetic metric can invalidate this classical prediction. No single trajectory sampling equivalence assumed. No independent prime-log hierarchy measured, no laboratory validation, CI replay or novelty claim.

## Executed certificate

Local container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, /tmp/pz128.py exit 0. 9 independent angle integrals; 45 determinant/torque comparisons; 45 exact second-moment shell quadratures using antipodal coordinate-axis points on the 41-sphere (not random thermal samples, exact for quadratic moments); 9 independently evolving Hamiltonian trajectories, 1001 samples over [0,20]. Same fixed E=1, J=.7, selected positive trap values and weight profiles. All programmed assertions passed. Maximum log determinant discrepancy 1.4210854715202004e-14, canonical torque discrepancy 1.3877787807814457e-17, angle integral mean discrepancy 8.500145032286355e-17, shell torque discrepancy 1.1492543028346347e-17, sampled total energy drift 4.161226918597549e-11. The B/A values for bridge factor (0,.25,1) are flat (0,.01053455553685997,.029602524437500645), power (0,.004305525755287457,.013632403477891854), random (0,.016572993351426837,.038644797912542404). Peak-to-peak rotor energy ranges respectively flat (.07723550656597655,.06060964172214034,.107249081060808), power (.027265955753265597,.08124846671283195,.06639465159864846), random (.06316402900497434,.09110148036855341,.05345759971508443); these are reported observations, not ensemble convergence checks. A zero-bridge flat angular marginal does not imply vanishing instantaneous rotor-energy exchange. Different seeded initial directions per run, not matched trajectory comparisons. One seed, selected ideal graph and parameters, finite sample windows, no interval certification. No prime amplitudes or frequencies used.

Executed replay:
~~~python
import numpy as np
from scipy.integrate import quad,solve_ivp
from scipy.linalg import eigh
rng=np.random.default_rng(128)
E=np.eye(20);I4=np.eye(4);edges=[(0,1),(1,2),(0,2),(0,3),(3,4),(0,4),(2,4)]
def L(q):
 a,b,c,d=q
 return np.array([[a,-b,-c,-d],[b,a,-d,c],[c,d,a,-b],[d,-c,b,a]])
U=L([0,1,0,0]);W=L([0,0,1,0]);traps=1+np.arange(5)/5
def mat(th,w):
 K=np.diag(np.repeat(traps,4));Kp=np.zeros_like(K)
 V=np.cos(th)*U+np.sin(th)*W;Vp=-np.sin(th)*U+np.cos(th)*W
 for j,((a,b),k,Q) in enumerate(zip(edges,w,[I4,I4,U,I4,I4,V,I4])):
  D=E[4*a:4*a+4]-Q@E[4*b:4*b+4];K+=k*D.T@D
  if j==5:
   Dp=-Vp@E[4*b:4*b+4];Kp=k*(Dp.T@D+D.T@Dp)
 return K,Kp
def coeff(w):
 k01,k12,k02,k03,k34,k04,e=w
 d=traps.copy()
 for (i,j),k in zip(edges,w):d[i]+=k;d[j]+=k
 a=k01*k12/d[1];b=k02;c=k03*k34/d[3];f=k04
 d0=d[0]-k01**2/d[1]-k03**2/d[3];d2=d[2]-k12**2/d[1];d4=d[4]-k34**2/d[3]
 A=d0*(d2*d4-e*e)-d4*(a*a+b*b)-d2*(c*c+f*f)-2*e*a*c
 B=2*e*b*f
 return A,B,d[1]*d[3]
maxdet=maxforce=maxquad=maxshell=maxdrift=0.;nq=0;nd=0;ns=0;nt=0
for profile in ['flat','power','random']:
 w0={'flat':np.ones(7),'power':(1+np.arange(7))**(-.65),'random':rng.uniform(.3,1.7,7)}[profile];w0*=7/w0.sum()
 for bridge in [0.,.25,1.]:
  w=w0.copy();w[-1]*=bridge;A,B,C=coeff(w);assert A>B>=0
  den=quad(lambda t:(1-B/A*np.cos(t))**(-2),0,2*np.pi,epsabs=1e-12)[0]
  num=quad(lambda t:np.cos(t)*(1-B/A*np.cos(t))**(-2),0,2*np.pi,epsabs=1e-12)[0]
  qerr=abs(num/den-B/A);maxquad=max(maxquad,qerr);nq+=1;assert qerr<1e-12
  for th in [0.,.3,np.pi/2,2.4,np.pi]:
   K,Kp=mat(th,w);sign,logdet=np.linalg.slogdet(K);assert sign==1
   d=abs(logdet-4*np.log(C*(A-B*np.cos(th))));maxdet=max(maxdet,d);nd+=1;assert d<1e-11
   tau=-.5*np.trace(np.linalg.solve(K,Kp));target=-2*B*np.sin(th)/(A-B*np.cos(th));ferr=abs(tau-target);maxforce=max(maxforce,ferr);assert ferr<1e-11
   lam,Q=eigh(K);invroot=(Q/np.sqrt(lam))@Q.T
   Y=np.sqrt(2)*np.eye(41);X=invroot@Y[:20];P=Y[20:40];J=Y[40]
   vals=.5*(np.sum(X*(K@X),axis=0)+np.sum(P*P,axis=0)+J*J);assert np.max(abs(vals-1))<1e-11
   tau_mc=np.mean(-.5*np.sum(X*(Kp@X),axis=0));err=abs(tau_mc-target/20.5);maxshell=max(maxshell,err);ns+=1;assert err<1e-12
  K,_=mat(np.pi/2,w);x0=rng.normal(size=20);x0*=np.sqrt(.8/(x0@K@x0));v0=rng.normal(size=20);v0*=np.sqrt(.8/(v0@v0));inertia=.7
  z0=np.r_[x0,v0,np.pi/2,np.sqrt(.4*inertia)]
  def rhs(t,z):
   x,v,th,p=z[:20],z[20:40],z[40],z[41];K,Kp=mat(th,w)
   return np.r_[v,-K@x,p/inertia,-.5*x@Kp@x]
  t=np.linspace(0,20,1001);s=solve_ivp(rhs,(0,20),z0,t_eval=t,rtol=2e-11,atol=2e-13,method='DOP853');assert s.success;nt+=1
  H=np.array([.5*(z[:20]@mat(z[40],w)[0]@z[:20]+z[20:40]@z[20:40]+z[41]**2/inertia) for z in s.y.T]);drift=max(abs(H-1));maxdrift=max(maxdrift,drift);assert drift<1e-8
  rotor=s.y[41]**2/(2*inertia)
  print(profile,bridge,'B/A',B/A,'torque_pi2',-2*B/A,'rotor_range',np.ptp(rotor),'energy_drift',drift)
print('counts',nq,nd,ns,nt,'max',maxdet,maxforce,maxquad,maxshell,maxdrift)
~~~

Correction of terminology: executed quadrature uses 41 positive coordinate axes, each implicitly paired with its antipode because all evaluated moments are even. The replay omits explanatory code comments only.

RESUME HERE: request manager independent audit of determinant, shell marginal and torque; no claim of a substantial new physical discovery or decisive broad falsification. The single-angle classical mechanism cannot select a universal noncollinear angle by equilibrium bias. Next distinct candidate: investigate multi-loop angle frustration with independently calibrated kinetic metric, checking whether a noncollinear stable configuration survives actual reciprocal energy exchange, not another externally prescribed angular scan. Arithmetic weighted signed tail estimate remains unpaid. Previous evidence and schedules preserved.