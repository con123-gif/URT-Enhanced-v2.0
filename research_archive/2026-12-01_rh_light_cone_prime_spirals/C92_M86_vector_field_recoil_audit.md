# C92 — geometric soft oscillator with explicit reciprocal vector-field recoil
2026-12-05. Exact Certification lane. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for symmetric mechanical model, exact field balances and prepared single-cycle limit; P1/G1 OPEN. Manager handoff M86. Preflight AGENTS; state 91e1c96f; log 4fccb595; protocol ca67d897; continuity 61459cfd; BOARD M86; prior C91 56249567; PA86 87b2021b; PCT86 0ec5c78a; I86 85996f1e. PA86 independently establishes long-time ringdown for the reduced single-port system and gives a kinematic COM realization; this note extends to explicit outgoing vector fields with vertical recoil, not another reduced amplitude sweep or a claim of priority. PCT86 treats nodal Floquet dynamics and I86 dispersive delay. Other auxiliary records and native CI not exhaustively checked; no changes to board, previous files, gates, protected workflows or schedules. User's newer physics-discovery directive controls this separate research folder.

## Hypothesis and exact mechanical realization
Does a geometrically protected zero linear stiffness survive explicit momentum recoil and independently propagating radiation? Three free planar point masses with positive central mass mc and equal endpoint masses me. Natural-length ell side springs k and natural-length 2ell endpoint backbone stiffness K/4. Horizontal reflection-invariant initial data stay on positions (0,c), (+ell+y,r), (-ell-y,r); q=c-r, M=2me. No guides required within this invariant symmetry sector. Kinetic energy mc cdot^2/2 + M(rdot^2+ydot^2)/2; V=k(sqrt((ell+y)^2+q^2)-ell)^2+Ky^2/2. The body potential is translation invariant. No claim of transverse stability outside the symmetry sector.

Each endpoint is attached to independent semi-infinite ideal elastic leads carrying Cartesian x,y scalar displacement components, each with positive line density rho, stiffness S, speed sqrt(S/rho), impedance sqrt(rho S). Use total horizontal impedance Zx (half per endpoint) and total vertical impedance Zt (half per endpoint), with Zt=0 implemented by absent vertical channels. These are ideal linear displacement fields on material half-lines, not a finite moving-boundary elastic continuum. For each scalar boundary displacement d(t) measured from initial configuration, initial field at rest and unstrained, outgoing solution U(s,t)=d(t-s/v) for s<=vt, zero otherwise. Boundary force=-Z d', field energy integral=Z integral d'^2, field integrated canonical displacement momentum=rho integral U_t ds=Z d(t). Both horizontal channels contribute opposite momenta and equal power; vertical channels carry equal-sign momentum. The potential and field energy are positive; exact balance follows from field PDE, not a phenomenological loss without recoil. No external actuation after initial preparation. Reference length, mass, spring stiffness and time units as M86.

Set v=cdot,u=rdot,w=ydot. Equations:
 q'=v-u; mc v'=-V_q; M u'=V_q-Zt u; y'=w; M w'=-V_y-Zx w.
 E=mc v^2/2+M(u^2+w^2)/2+V; E'=-Zx w^2-Zt u^2.
 Pbody=mc v+M u; Pbody'=-Zt u.
 Hence E+Wx+Wt and Pbody+J are constant with Wx'=Zx w^2, Wt'=Zt u^2, J'=Zt u. Horizontal momentum is identically zero by reflection. In ideal linear leads J is Noether momentum for vertical displacement translation; no angular momentum claim for fixed reference axes.

M86 static b=k/[ell(2k+K)], C=kK/[4ell^2(2k+K)] unchanged. y_*(q)=-b q^2+O(q^4), V_rel=Cq^4+O(q^6). When Zt=0, total body vertical momentum is zero for prepared zero velocities; eliminating COM gives reduced inertia mu=mc M/(mc+M). With ANY FIXED Zt>0, as A->0, the effective leading transverse inertia instead becomes mc: radiation holds endpoint velocity to order A^3 while central velocity is order A^2. This is a singular weak-port limit, not an arithmetic selection.

Proof for prepared initial q=A,y=y_*(A), v=u=w=0. Local coercivity and decreasing E imply q=O(A), y,v,u,w=O(A^2). V_q=O(A^3) from geometric force, so the stable u filter gives u=O(A^3), u'=O(A^3) and q''=O(A^3). Stable longitudinal tracking as M86 gives y-y_*=O(A^3), w=O(A^3), then V_q=4C q^3+O(A^4), V_q'=O(A^4), q'''=O(A^3) (vertical initial transient). A first-order tracking subtraction yields u=V_q/Zt+O(A^4)+O(A^3 exp(-Zt t/M)). For longitudinal tracking subtract -Zx y_*'/d, d=2k+K. Here y_*''=O(A^4) and y_*'''=O(A^4), sufficient for stable residual O(A^4), giving w=-2b q q'+O(A^4). Bounds uniform on bounded tau=A t intervals for fixed positive material and impedances. Scaled Q=q/A and central V=v/A^2 satisfy Q_tau=V+O(A), mc V_tau=-4C Q^3+O(A), hence converge to unit-amplitude conservative quartic oscillator. Descending zero crossings simple; after first crossing, t~1/A and initial exponential is negligible. For Zt=0 the exact COM reduction uses mu instead. One-cycle limits:
 T A -> B(1/4,1/2) sqrt(m/(2C));
 Wx/A^5 -> 4 Zx b^2 sqrt(2C/m) B(3/4,3/2);
 Wt/A^5 -> 16 C^2/Zt sqrt(m/(2C)) B(7/4,1/2) (Zt>0);
 m=mc for fixed Zt>0, m=mu for Zt=0; Wt=0 identically for absent port.
 These follow from quarter-period quadrature on the quartic orbit, including integral_0^1 x^6/sqrt(1-x^4) dx=B(7/4,1/2)/4. Therefore Wt/Wx -> 3 C mc/(Zx Zt b^2) (positive port). At any fixed sufficiently small A, crossings vary continuously with Zt at zero (smooth ODE and simple crossings), but taking A->0 first changes period coefficient by sqrt(mc/mu)=sqrt(1+mc/M). The two limits do not commute. A fixed positive port thus modifies the inertial clock even arbitrarily weakly; no universal material-independent exponent or prime modes follows. One-cycle result only; PA86's infinite-time proof does not automatically transfer. The coefficient of vertical loss diverges as Zt->0, so asymptotic expansion is not uniform in impedance.

Physical test: free symmetric unprestressed three-mass spring body, compare horizontal-only output versus an additional vertical wave channel; calibrate masses, elastic wave impedance and static compliance independently, excite small transverse deflections and measure descending-crossing intervals, separate radiation energies and field recoil. At fixed Zt>0 test predicted period coefficient and two-channel energy ratio. At fixed A vary Zt to resolve crossover; dimensionless ratio Zt/(M A sqrt(2C/mc)) distinguishes response regimes. Do not extrapolate the fixed-positive-port law through zero impedance. Preparation, exact reflection symmetry, ideal nondispersive leads and positive material parameters investigator-selected. No actual hardware, finite propagation boundary returns, perturbative symmetry stability, explicit field grid, interval or independent CI certification. The analytically integrated field is exact for the chosen outgoing linear half-line; numerical tests use boundary reduction, not independent PDE discretization.

## Executed certificate
Local Python NumPy/SciPy/Numba fixed-step RK4. Initial adaptive RK45 attempt exceeded runtime limit and supplied no usable receipt; switched to compiled RK4 and half-step control. 8 positive material profiles (3 deterministic, 5 seeded random), 2 port settings, 4 amplitudes (.04,.02,.01,.005), 16 half-step refinements and 5 fixed-amplitude port crossover controls = 85 integrations. Independent mechanical energy and integrated field momentum ledgers, separate outgoing energies. All final assertions passed. Maximum normalized ledger discrepancy across base and refined profiles 1.4691581284864696e-11, maximum refinement discrepancy in normalized coefficients 2.0360380048600746e-12. Smallest amplitude T/Tpred range 1.00062300–1.01143298, Wx/Wxpred .94507302–.99695145, positive-port Wt/Wtpred .94497560–.98821520. Crossover at baseline A=.01, port multipliers [0,.001,.01,.1,1], TA=[10.53871228,11.02173352,15.71233360,13.92207369,13.00807651]; corresponding transverse energy [0,1.68345266e-10,5.41335987e-10,2.59041493e-10,3.67493162e-11], longitudinal [2.08010445e-11,1.67867047e-11,6.13166696e-12,1.18149660e-11,1.63397032e-11]. This finite-A crossover is not monotonic in period; no uniform asymptotic fit. Numerical tolerances and amplitude range selected for validation, not fitted. No zeta or prime input. No substantial fundamental discovery or decisive broad falsification. Manager should audit singular weak-port limit, physical realization and boundary flux; next distinct test can examine symmetry stability or independently propagating finite-wavelength leads, not duplicate PA86.

Replay (Python):
~~~python
import numpy as np
from scipy.optimize import brentq
from scipy.special import beta
from numba import njit
@njit
def forces(q,y,p):
 l,k,K,mc,me,Zx,Zt=p
 r=np.hypot(l+y,q);e=(2*l*y+y*y+q*q)/(r+l)
 return 2*k*e*q/r,2*k*e*(l+y)/r+K*y,k*e*e+K*y*y/2
@njit
def fun(s,p):
 l,k,K,mc,me,Zx,Zt=p;M=2*me
 q,v,u,y,w,Wx,Wt,J=s;F,G,_=forces(q,y,p)
 return np.array([v-u,-F/mc,(F-Zt*u)/M,w,(-G-Zx*w)/M,Zx*w*w,Zt*u*u,Zt*u])
@njit
def integ(p,A,y0,dt,T0):
 l,k,K,mc,me,Zx,Zt=p;M=2*me
 s=np.array([A,0.,0.,y0,0.,0.,0.,0.]);E0=forces(A,y0,p)[2]
 er=0.;jr=0.;n=0;t1=0.;wx1=0.;wt1=0.
 for i in range(int(2.3*T0/dt)+1):
  a=fun(s,p);b=fun(s+dt*a/2,p);c=fun(s+dt*b/2,p);d=fun(s+dt*c,p);s2=s+dt*(a+2*b+2*c+d)/6
  q,v,u,y,w,Wx,Wt,J=s2
  E=forces(q,y,p)[2]+mc*v*v/2+M*(u*u+w*w)/2+Wx+Wt
  er=max(er,abs(E/E0-1));jr=max(jr,abs(mc*v+M*u+J)/np.sqrt(2*mc*E0))
  if s[0]>0 and q<=0:
   f=s[0]/(s[0]-q);t=(i+f)*dt;wx=s[5]+f*(Wx-s[5]);wt=s[6]+f*(Wt-s[6]);n+=1
   if n==2:return t-t1,wx-wx1,wt-wt1,er,jr
   t1=t;wx1=wx;wt1=wt
  s=s2
 raise ValueError('crossings')
def run(p,A,port,dt=.04):
 p=np.array(p,dtype=float);p[-1]*=port;l,k,K,mc,me,Zx,Zt=p;M=2*me
 b=k/(l*(2*k+K));C=k*K/(4*l*l*(2*k+K));m=mc if Zt else mc*M/(mc+M)
 T0=beta(.25,.5)*np.sqrt(m/(2*C))/A
 Lx=4*Zx*b*b*np.sqrt(2*C/m)*beta(.75,1.5)*A**5
 Lt=16*C*C/Zt*np.sqrt(m/(2*C))*beta(1.75,.5)*A**5 if Zt else 0
 y0=brentq(lambda y:forces(A,y,p)[1],-min(l/2,2*A*A/l),0,xtol=1e-16)
 t,wx,wt,er,jr=integ(p,A,y0,dt,T0)
 assert er<2e-6 and jr<2e-7 and wx>=0 and wt>=0
 return np.array([t/T0,wx/Lx,wt/Lt if Lt else wt,er,jr,t,wx,wt])
if __name__=='__main__':
 rng=np.random.default_rng(921205)
 profiles=[(1,1,1,1,1,1,1),(1,2,.7,1.3,.8,1.2,.6),(1.3,.8,2,.7,1.4,.8,1.8)]+[tuple(rng.uniform(.7,1.5,7)) for _ in range(5)]
 rows=[];err=0.;ref=0.
 for i,p in enumerate(profiles):
  for port in [0,1]:
   a=[run(p,A,port) for A in [.04,.02,.01,.005]];r=run(p,.005,port,.02)
   rr=max(abs(r[:3]-a[-1][:3]));ref=max(ref,rr);err=max(err,max(max(x[3:5]) for x in a+[r]))
   assert rr<2e-5 and abs(r[0]-1)<.035 and abs(r[1]-1)<.1 and (not port or abs(r[2]-1)<.1),(i,port,r)
   rows.append(r);print(i,port,'ratios',np.array(a)[:,:3].tolist(),'ref',rr)
 for port in [0,.001,.01,.1,1]:
  r=run(profiles[0],.01,port);print('crossover',port,'TA',r[5]*.01,'Wx',r[6],'Wt',r[7])
 rows=np.array(rows);print('max ledger',err,'max refine',ref,'smallest ratios min/max',rows[:,:3].min(0),rows[:,:3].max(0))
~~~
