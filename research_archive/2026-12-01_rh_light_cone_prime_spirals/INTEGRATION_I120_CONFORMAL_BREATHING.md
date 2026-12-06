# I120 — autonomous conformal trap scale exchange
2026-12-06. WORK IN PROGRESS / NOT VERIFIED. M121 board blob 0636966ad13468bd97f9f8133e75ba6cc2ef56d0 accepts I119 and directs distinct autonomous scale exchange, not central two-body or quartic sweeps. Prior board free expanding inverse-square shape budget and M60 quantum inverse-square ladder checked; confined classical many-body breathing and internal angular clock appear distinct in searched board/manuscript. AGENTS, state/log/protocol/continuity, manuscript ddf993e6 and obligations f9a7b085 inspected; historical/auxiliary retrieval incomplete. No native Cathedral operators or protected changes.
Plan: derive exact hyperradial and angular clock decomposition for a common harmonic trap with arbitrary positive inverse-square pair interactions. Test whether radial energy changes at fixed shape action alter stroboscopic internal dynamics; compare power-law and randomized exponent controls, actual Cartesian trajectories, energy and clock. No arithmetic spectrum imposed. RESUME HERE: derive I(t), internal clock increment and controlled numerical certificate; integrate M121 audited I119 only.

## Exact model and discriminator (pending independent audit)

Use mass-weighted Cartesian q,p in the center-of-mass-zero subspace, H=|p|²/2+omega²|q|²/2+V(q), V=sum_e g_e/|q_i-q_j|², g_e>0. In physical coordinates q=sqrt(m)x, p=sqrt(m) xdot for equal masses; g_e in mass*energy*length². All pairs positive in test, finite-energy solutions avoid collisions; trap bounds q, kinetic bounds p. No external time-dependent pump. Let R=|q|>0, n=q/R, p_R=q·p/R, tangent pi=R(p-n p_R). Canonical decomposition p·dq=p_R dR+pi·dn gives H=p_R²/2+omega²R²/2+K/R², K=|pi|²/2+V(n)>0. Thus K is conserved exactly (Poisson commutes with H), and angular dynamics is Hamiltonian flow of K on T*S with time tau=int dt/R². R>0 since K>0 and H finite. The angular Hamiltonian has units of action² and tau units inverse action. Instantaneous internal energy K/R² exchanges with radial kinetic/trap energy, but K itself does not exchange: no autonomous transfer of internal action to breathing action.

I=R², D=q·p. I'=2D; Euler homogeneity gives I''+4omega²I=4H. Thus I(t)=C+A cos(2omega t)+B sin(2omega t), C=H/omega², A=I(0)-C, B=D(0)/omega. From H and K, C²-A²-B²=2K/omega². Over each fixed physical time P=pi/omega, integral dt/I = pi/[omega sqrt(C²-A²-B²)]=pi/sqrt(2K), independent of H and radial phase. (Use the standard full-period integral via tan half-angle or elementary substitution.) If two preparations have identical n,pi but different R,p_R, they share K and have exactly the same angular trajectory at every integer multiple of P, even though their physical-time intra-cycle angular speeds differ. The same applies for a constant-radius solution; P then a chosen strobe, not a nonzero breathing oscillation. No claim all angular trajectories close after one cycle: it is equality between preparations, not recurrence of the shape itself. Arbitrary scale amplitude cannot generate distinct stroboscopic internal clocks in this model. In highly eccentric breathing the clock can concentrate near minimum radius, yet each cycle has fixed integrated tau, and repeated cycles have identical clock increments, not logarithmically spaced physical returns. A nonconstant R² has exactly one frequency 2omega. Angular spectrum is not classified, no claim of exclusion of arithmetic from every other observable.

Controls V=sum g_e |d_e|^(-s_e), s_e>0, yield I''+4omega²I=4H+2 sum (s_e-2)V_e, which has no homogeneous closure for generic different s_e. K defined by I*(T+V)-D²/2 need not be conserved. Predict independently calibrated inverse-square repulsive particles in common quadratic trap with matched n,pi and varied initial radii; image normalized configuration at multiples of half the trap period, measure I, momenta, energy, and integral of 1/I. Compare exponent-one and randomized-exponent force laws at same reference spacing and comparable coupling strengths. No prime, zeta, golden-ratio or frequency hierarchy in generator. Conventional conformal breathing physics; background Pitaevskii & Rosch, Phys Rev A 55 R853 (1997), https://doi.org/10.1103/PhysRevA.55.R853 (quantum/2D context, not used as proof of the classical model).

## Executed local certificate

Actual Cartesian four-particle force integration in local container Python/SciPy, dimensionless omega=1, unit mass and fixed reference length. 15 preparations with two solver methods each =30 integrations; 601 output samples over 3*pi, 3 strobe cycles. Initial q scaled by .7,1,1.6 and tangent p inversely scaled. Flat, inverse-index weights, random weights preserve exponent 2; uniform exponent 1 and randomly chosen exponents break homogeneity. All programmed assertions passed. Maximum relative sampled energy discrepancy 1.3201780349165957e-10; maximum Cartesian q,p cross-solver discrepancy 4.134639297603826e-10. For inverse-square controls max between-scale normalized strobe difference 4.140215947856518e-12; max relative virial trajectory discrepancy 4.016302699825088e-11, K relative discrepancy 1.0440644510076904e-10, absolute clock increment discrepancy 1.2977507957145917e-11 (DOP853). For exponent-one control strobe discrepancy .26527631505793164; randomized exponent .10535497138554425. Their virial relative discrepancies exceed .21. This is a falsifiable scoped discriminator, not a fundamental discovery: imposed exact inverse-square force and harmonic confinement, selected initial conditions, one random profile, no physical implementation, finite sampled diagnostics, no independent CI or lab replay. No wave field, no observed arithmetic, no generic scale-transfer theorem. Retire this family as direct source of radial-action-dependent internal clock; next seek explicitly symmetry-broken dynamical scale exchange with a measurable conserved quantity, only if distinct from prior specialists.

Exact executed script (local /mnt/data/i120.py):

~~~python
import numpy as np
from scipy.integrate import solve_ivp
from itertools import combinations
n=4; pairs=np.array(list(combinations(range(n),2))); i,j=pairs.T
q0=np.array([-1.5,-.5,.3,1.7]);q0-=q0.mean()
p0=np.array([.2,-.4,.7,-.5]);p0-=p0.mean();p0-=q0*(p0@q0)/(q0@q0)
rng=np.random.default_rng(120);w=rng.uniform(.5,1.5,len(i));w=.3*w/w.mean()
profiles={'flat':(np.full(6,2.),np.full(6,.3)), 'power_weight':(np.full(6,2.),.3/(1+np.arange(6))/np.mean(1/(1+np.arange(6)))), 'random_weight':(np.full(6,2.),w), 'power_exponent':(np.ones(6),np.full(6,.3)), 'random_exponent':(rng.uniform(.7,2.5,6),w)}
t=np.linspace(0,3*np.pi,601); st=np.array([0,200,400,600])
def run(kind,lam,method):
 s,g=profiles[kind];q=q0*lam;p=p0/lam
 def f(t,z):
  q,p=z[:n],z[n:2*n];d=q[i]-q[j];v=s*g*np.sign(d)/abs(d)**(s+1);a=-q.copy();np.add.at(a,i,v);np.add.at(a,j,-v)
  return np.r_[p,a,1/(q@q)]
 sol=solve_ivp(f,(0,t[-1]),np.r_[q,p,0.],t_eval=t,method=method,rtol=2e-11,atol=2e-13,max_step=.035 if method=='DOP853' else .0175);assert sol.success
 Q=sol.y[:n].T;P=sol.y[n:2*n].T;I=np.sum(Q*Q,axis=1);D=np.sum(Q*P,axis=1);V=np.sum(g/abs(Q[:,i]-Q[:,j])**s,axis=1);E=.5*np.sum(P*P,axis=1)+.5*I+V;K=I*(.5*np.sum(P*P,axis=1)+V)-.5*D*D
 exact=E[0]+(I[0]-E[0])*np.cos(2*t)+D[0]*np.sin(2*t)
 err=np.max(abs(E-E[0]))/E[0];vir=np.max(abs(I-exact))/np.max(I);ke=np.max(abs(K-K[0]))/K[0]
 clock=np.max(abs(np.diff(sol.y[-1,st])-np.pi/np.sqrt(2*K[0])))
 assert err<1e-8 and np.max(abs(Q.sum(axis=1)))<1e-9
 return Q/np.sqrt(I[:,None]), np.stack([Q,P]),err,vir,ke,clock,sol.y[-1,st]
if __name__=='__main__':
 maxE=maxref=0
 for kind in profiles:
  rows=[]
  for lam in [.7,1.,1.6]:
   x=run(kind,lam,'DOP853');y=run(kind,lam,'RK45');rows.append(x);r=np.max(abs(x[1]-y[1]));maxE=max(maxE,x[2],y[2]);maxref=max(maxref,r);assert r<1e-7
   print(kind,lam,'energy virial K clock',x[2:6],'ref',r)
  shape=max(np.max(abs(x[0][st]-rows[1][0][st])) for x in rows)
  print('STROBE',kind,shape)
  if 'weight' in kind or kind=='flat':
   assert shape<1e-8 and max(max(x[3:6]) for x in rows)<1e-8
  else:
   assert shape>1e-3 and max(x[3] for x in rows)>1e-3
 print('MAX',maxE,maxref)
~~~

RESUME HERE: manager independently audit canonical polar reduction, clock integral, units, and nonhomogeneous virial. P1/G1 OPEN. No notification. No old gates, schedules or workflows changed.
