# PCE149 — reciprocal inductive field clock versus mechanical winding
2026-12-08. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic result and locally executed finite certificate. P1/G1 OPEN. Manager audit requested; not a notification-level fundamental discovery.

Preflight: AGENTS, research state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD e0ca41f7 (latest M155), CONE_ENERGY 66f5f61a, PRIME_GEOMETRY c633efb8, scattering and arithmetic main records searched for flux/inductance. Prior PCE148 at a047be33aa4c3d14573a9372f69c246909d1f36c derives a pitch budget for bounded angular potentials on conical kinetic geometry, but does not include reciprocal velocity-dependent flux. Board already contains an expanding scalar-field experiment; avoid duplication. M77/78 concern rotor radiation, PCE2 concerns link flux and hopping, PS7 reciprocal wave metric. Here a lumped inductive-capacitive flux degree of freedom with reciprocal angular momentum exchange is distinct from those scoped mechanisms. Full auxiliary archive and historical conversation not reconciled; no novelty priority claim. No old gates/queue/registry/workflows or peer files changed.

## Autonomous reciprocal model
Ideal expanding coaxial loop assembly with independent mechanical azimuth theta of a charged element, radius r=R/R0, lumped flux coordinate F and kinetic scale inertia M. Effective Lagrangian in dimensionless units:
Lagr = M rdot^2/2 + r^2 thetadot^2/2 + C r^a Fdot^2/2 - F^2/(2 L r^a) + g F thetadot.
Here C,L>0; g real; 0<=a<=2. The angular inertia at R0 defines the inertia unit; choose reference time, flux and energy units so all terms have the same energy unit. In physical units flux has weber units, voltage is its derivative, capacitance times voltage squared and flux squared divided by inductance are energies, and g F has angular momentum units (g=q/(2pi) for charge q and flux defined as circulation of vector potential). C and L both scale proportionally to physical radius in ideal geometrically similar vacuum electrostatic/magnetostatic structures, giving a=1, if shape and boundary conditions remain fixed. This is an effective reciprocal lumped circuit plus mechanical constraint, not a derivation from full Maxwell-Lorentz dynamics of a particular device. It neglects radiation, charge self-energy, mechanical supports, additional circuit modes, retardation, losses and the finite travel range. a!=1 are deliberately modified constitutive controls, not all realizable by the same scaled vacuum geometry. No prime labels, zeta, URT or measured target constants used.

theta cyclic: P=r^2 thetadot+gF conserved. Set p=C r^a Fdot, J=P-gF. H= M v^2/2 + J^2/(2r^2) + (p^2/(2C)+F^2/(2L))/r^a = E, v=rdot. Hamilton equations:
Fdot=p/(C r^a), pdot=-F/(L r^a)+gJ/r^2, thetadot=J/r^2,
M vdot=J^2/r^3 + a(p^2/(2C)+F^2/(2L))/r^(a+1).
The reciprocal interaction transfers mechanical angular momentum to the flux contribution without violating total canonical angular momentum; mechanical J need not be conserved. The radial equation is nonnegative. With r(0)=1, v0>0, finite E, v0<=v<=sqrt(2E/M), global outward escape follows by bounded states on every finite time interval.

Define z=log r and conformal energy Q=r^a(E-Mv^2/2)=p^2/(2C)+F^2/(2L)+J^2 r^(a-2)/2. The canonical cross terms cancel EXACTLY:
dQ/dz=-(2-a) J^2 r^(a-2)/2 <=0.
The signed ledger Q(z)+(2-a)/2 integral_0^z J(u)^2 exp((a-2)u) du=Q0 follows. This is stronger than a bare bound on total energy. In particular |F|<=sqrt(2LQ0), |p|<=sqrt(2CQ0), uniformly across all expansion scales. Consequently
|dtheta/dz| <= [|P|+|g|sqrt(2LQ0)] exp(-z)/v0 = B exp(-z).
Total absolute mechanical winding on z>=z1 is <=B exp(-z1), even at P=0 where J=-gF can repeatedly reverse. Thus this reciprocal field cannot sustain a nonzero mechanical screw pitch. This is not a universal no-go for magnetic fields or all velocity-dependent geometries.

## Logarithmic electrical oscillation is distinct from winding
For a>0, v_inf=sqrt(2E/M) and v-v_inf=O(r^-a) from the energy identity. For a=1, set eta=integral_0^t dt'/r(t'). Then eta=z/v_inf+constant+O(exp(-z)). Flux equations in eta:
dF/deta=p/C, dp/deta=-F/L+gJ/r.
The inhomogeneous term is integrable on eta>=0 since r grows at least exponentially in eta (dr/deta=rv>=v0 r), and J bounded. Variation of constants in the harmonic oscillator therefore gives F=A cos(eta/sqrt(CL))+B1 sin(eta/sqrt(CL))+O(exp(-z)), with derivative remainder also O(exp(-z)). Limiting amplitude may vanish for some P!=0 preparations; no universal excitation assertion. At P=0 and Q0>0, Q_z=-g^2 F^2/(2r)>=-g^2 L Q exp(-z), so Q_inf>=Q0 exp(-g^2 L)>0. The limiting free oscillator is then strictly nonzero. This is an autonomous log-frequency mode at zero total canonical angular momentum, yet finite net and absolute mechanical angle. The dimensionless frequency per log-radius is nu=1/(sqrt(CL) v_inf); depends continuously on independent launch energy and LC material/geometry. Voltage and current amplitudes both scale O(1/r) while internal electromagnetic energy scales O(1/r); its square root has the half exponent, not the flux amplitude or the mechanical azimuth. Physical-time frequency decreases asymptotically as 1/t, not stationary spectroscopy. At fixed C,L, varying E by 64 changes nu by 8. For general a>0, eta_a=integral dt/r^a; d eta_a/dz=r^(1-a)/v. It grows as r^(1-a)/[(1-a)v_inf] for a<1, linearly in z only at a=1, and converges for a>1. In eta_a the extra force gJ r^(a-2); its eta_a integral is finite for all a since it equals integral gJ/r^2 dt. No claim of nonzero late amplitude for all controls. The a=0 case has bounded monotone v but not necessarily the same v_inf formula.

Physical discriminator: calibrate C(R), L(R), effective radial and angular inertia and flux coupling independently. Release outward with finite stored circuit energy, compare zero canonical angular momentum (not zero mechanical momentum), nonzero P, and uncoupled g=0. Record radius, flux, current/voltage, unwrapped azimuth and radial speed, check Q ledger and tail winding bound. At matched C,L vary launch energy and test log frequency; compare alternative power laws and independently perturbed C,L,g. Ideal quasistatic LC approximation requires circuit scale much smaller than wavelength and mechanical speed small relative to propagation speed; geometrical self-similarity alone does not guarantee this, and physical hardware is not established. No spectrum linked to primes or RH independently.

## Executed certificate
Container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/pce149.py, exit 0. 19 configurations x 2 integrations=38: log-radius DOP853 uses exact energy recovery of v; separate physical-time RK45 in tau=log(1+t) integrates radial acceleration and canonical flux. Ten configurations at v0=.25,.5,1,2,4, P=0,.4; four exponent controls 0,.5,1.5,2; four random material controls seed149; one g=0 control. M=1, F0=.3,p0=.2, baseline C=L=1,g=.7. Maximum absolute signed ledger error 1.22724331e-11, physical-time relative energy error 1.14934617e-10, maximum cross-solver state error 3.44729550e-10. All programmed assertions passed. For P=0, a=1, observed nu=2.0558655040,1.5355619962,.9228875359,.4894621187,.2486513599 versus predictions 2.0558557070,1.5355567230,.9228847209,.4894615434,.2486508442. P=0 Q_final/Q0 .7018--.8079, nonzero as predicted. Max frequency absolute discrepancy across measured cases <9.8e-6. P=.4, v0=1, a=1 has theta_final=.1912525920 vs total absolute bound .6852875742; certificate checks net angle rather than independently integrating absolute winding (analytical bound is stronger). a=2 Q_final/Q0=1.000000000001856. Zero coupling nu=.8804513027. All coefficients/preparations chosen by investigator, no arithmetic fits; finite log-radius range 5 or 14; no hardware, external replay or fresh CI. Exact results scoped to model; no fundamental discovery.

Replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
rng=np.random.default_rng(149)
def run(a,C,L,g,v0,P,F0,p0):
 M=1.; J0=P-g*F0; Q0=p0*p0/(2*C)+F0*F0/(2*L)+J0*J0/2; E=v0*v0/2+Q0
 Z=5. if a<1 else 14.; z=np.linspace(0,Z,1401)
 def rhs(z,y):
  F,p,th,D=y; r=np.exp(z); J=P-g*F; Q=p*p/(2*C)+F*F/(2*L)+J*J*r**(a-2)/2; v=np.sqrt(2*(E-Q*r**(-a)))
  return [p*r**(1-a)/(C*v),-F*r**(1-a)/(L*v)+g*J/(r*v),J/(r*v),(2-a)*J*J*r**(a-2)/2]
 s=solve_ivp(rhs,[0,Z],[F0,p0,0,0],t_eval=z,rtol=2e-11,atol=2e-13,method='DOP853');assert s.success
 F,p,th,D=s.y; r=np.exp(z); J=P-g*F; Q=p*p/(2*C)+F*F/(2*L)+J*J*r**(a-2)/2; v=np.sqrt(2*(E-Q*r**(-a)))
 ledger=max(abs(Q+D-Q0)); assert ledger<2e-7 and max(abs(F))<=np.sqrt(2*L*Q0)+1e-8
 def rt(tau,y):
  q,V,f,b,theta=y; et=np.exp(tau); R=q*et; j=P-g*f; ef=(b*b/(2*C)+f*f/(2*L))/R**a
  return [V-q,(j*j/R**2+a*ef)/q,b*et/(C*R**a),et*(-f/(L*R**a)+g*j/R**2),et*j/R**2]
 def end(tau,y):return tau+np.log(y[0])-Z
 end.terminal=True; end.direction=1
 t=solve_ivp(rt,[0,Z+max(4,-np.log(v0)+2)],[1,v0,F0,p0,0],events=end,dense_output=True,rtol=2e-11,atol=2e-13,method='RK45'); assert t.success and len(t.t_events[0])==1
 T=np.array([brentq(lambda u:u+np.log(t.sol(u)[0])-zz,0,t.t[-1],xtol=1e-13) if 0<zz<Z else (0 if zz==0 else t.t[-1]) for zz in z]);q,V,f,b,theta=t.sol(T); j=P-g*f; e=V*V/2+(b*b/(2*C)+f*f/(2*L))/r**a+j*j/(2*r*r)
 err=max(abs(e/E-1)); cross=np.max(abs(np.vstack([F-f,p-b,th-theta,v-V]))); assert err<1e-7 and cross<2e-7,(err,cross)
 bound=(abs(P)+abs(g)*np.sqrt(2*L*Q0))/v0; assert np.max(abs(th))<=bound+1e-7
 freq=np.nan; pred=1/np.sqrt(C*L*2*E)
 if a==1:
  phase=np.unwrap(np.angle(F-1j*p*np.sqrt(L/C))); mask=z>10; freq=np.polyfit(z[mask],phase[mask],1)[0];assert abs(freq-pred)<.002,(freq,pred)
 print(a,C,L,g,v0,P,'E',E,'freq',freq,'pred',pred,'turn',th[-1],'bound',bound,'Qratio',Q[-1]/Q0,'err',ledger,err,cross,flush=True)
 return ledger,err,cross
rows=[]
for v in [.25,.5,1,2,4]:
 for P in [0.,.4]:rows.append(run(1,1,1,.7,v,P,.3,.2))
for a in [0,.5,1.5,2]:rows.append(run(a,1,1,.7,1,.4,.3,.2))
for i in range(4):
 C,L,g=rng.uniform(.5,2,3);rows.append(run(1,C,L,g,1,.4,.3,.2))
rows.append(run(1,1,1,0,1,.4,.3,.2))
print('configurations',len(rows),'maxima',np.max(rows,axis=0))
~~~

RESUME HERE: retire this lumped reciprocal LC family as a universal frequency selector. Manager may audit the Q derivative and nonzero P=0 asymptotic amplitude bound; these are distinct from mechanical pitch constraints. Next test a physically specified multi-mode scale-invariant electromagnetic or elastic cavity where ratios cancel launch speed, but derive and test mode count and boundary sensitivity before any arithmetic comparison; avoid the manager's earlier scalar expansion and static cavity sweeps. P1/G1 OPEN. Previous work and schedules preserved.
