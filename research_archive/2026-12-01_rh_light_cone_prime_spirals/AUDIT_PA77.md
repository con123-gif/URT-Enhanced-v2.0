# PA77 — soft-core radiative rotor: logarithmic phase is a tuned transition, not universal
2026-12-04. Independent audit lane; manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped theorem, P1/G1 OPEN. Preflight AGENTS a45bff80, BOARD cbb2ef05 (M77), AUDIT main e667c91f historical, PA76 commit 8ea593661022867ecef347c5f013517ec5a175e8; state 91e1c96f, log 4fccb595 opening, protocol ca67d897 opening, continuity 61459cfd opening. Cathedral CI summary d79e9037, run 47447384499 PASS at 23:50:58Z unrelated to this certificate. I76 bfd57fa2 read. Full historical and auxiliary retrieval incomplete; prior PA75 saddle logarithms and M46–48 closed rotors distinct from this finite-mass open radiative mechanism. No claim of literature priority. No old project, registry, gates, workflow or schedule changes.

## Audit M77 and I76
Accept M77 harmonic-core theorem with stated assumptions. Outgoing Y=F(t-x/c) up to front, constant beyond, gives S Y_x=-Z Fdot and global field energy and Noether angular charge exactly as stated. Boundary displacement continuous, front derivative jump finite energy. Reduced compact energy sublevel (theta mod 2pi or eliminated), LaSalle zero dissipation requires rdot=0 and r omega=0; if r!=0, omega=0, nonzero U' forces departure. Thus r,rdot->0. If J_inf=0, linear time-dependent radial equation tends to the stable harmonic matrix; fixed positive Lyapunov form gives exponential convergence and finite integral r^2 dt, contradicting J_inf=0 via the exact J exponential. No inference for flat core, unstable axial initial equilibrium or reflected waves beyond scope.
Accept I76's exact fixed-potential parity derivative and pure-power asymptotics: differentiating the Wronskian produces -y²; differentiating exterior normalization y'/k supplies the stated endpoint term. Incoming/outgoing ratio exp(-2i theta) and transmission as difference imply phase derivative minus sum of parity angle derivatives (no zeros since W=1). Bessel scaling l=Z^m gives face norm A²/l and integral prefactor l²/A²; m=1 integral divergence is (A²/2)log Z in each parity, so D=(L/2)log L+O(L). For m>1 integrals finite, endpoint bounded at k=1. No perturbed-profile limit, front velocity, or independent replay of either peer's numerical trajectories.

## New finite-mass theorem
Use M77's exact semi-infinite two-channel outgoing model, no incoming field, I,m,Z,g>0, k=0, even p>=4, U=g r^p/p, signed slider r, angular momentum J. Native equations
r''=r[J/(I+m r²)]²-(g r^(p-1)+Z r')/m,
J'=-Z r² J/(I+m r²), theta'=J/(I+m r²).
Rotor plus field energy and angular momentum conserved as in M77. There is no imposed time reparametrization, no prime labels, no zeta amplitudes. Work on an open basin of positive r,J, inward small radial speed, not all initial conditions.

Let n=p-2, b=g/Z, d=Z/I; z=-r'/r^(p-1), w=J/r^(n/2). Exact coordinate equations on r,J>0:
r'=-z r^(n+1),
z'=(g-Zz)/m +(p-1)z² r^n - w²/(I+m r²)²,
(log w)'= (n/2) z r^n - Z r²/(I+m r²).
Choose strictly positive r0,w0 and z0 strictly between b/2 and 3b/2 satisfying
w0²/I²<g/(2m),
(p-1)(3b/2)² r0^n<Zb/(2m),
(3bn/4) r0^(n-2)< Z/(I+m r0²).
For p=4 these exist whenever d>3b/2, including a neighborhood of the logarithmic transition below; for p>4 they exist for every positive material tuple by taking sufficiently small r0. The inequalities are sufficient, not a classification of all initial conditions. At z=b/2 the vector field points strictly upward, at z=3b/2 strictly downward. In the box 0<r<=r0,0<w<=w0, r decreases and (log w)'<=-κ r² for κ=Z/(I+m r0²)-(3bn/4)r0^(n-2)>0. First-exit argument proves invariance. Neither r nor J vanishes at finite time from bounded z and exact J equation.

Integrating (r^-n)'=nz bounds r between (r0^-n+3nbt/2)^(-1/n) and (r0^-n+nbt/2)^(-1/n). Hence r->0 and integral r² diverges for n>=2, so w->0. The z equation is a stable scalar linear filter of forcing O(r^n+w²) tending to zero; convolution gives z->b and r~(nbt)^(-1/n).

For quartic p=4, n=2, w²=O((1+t)^(-2κ/(3b))) from the lower r² bound. Thus for some 0<δ<min(1,2κ/(3b)), z-b=O((1+t)^(-δ)) by splitting the exponentially decaying convolution at t/2. Integration yields r²=(2bt)^-1(1+O(t^-δ)); no quasistatic approximation or massless limit. Set a=d/b=Z²/(Ig). Exact derivative
(log(J/r^a))' = r²[a z - Z/(I+m r²)].
The right side is O(t^(-1-δ)), so J/r^a -> C>0, with relative error O(t^-δ). Consequently
omega(t)=theta'(t)= A t^(-a/2)(1+O(t^-δ)), A=C/[I (2b)^(a/2)]>0.
For 3/2<a<2, theta~A t^(1-a/2)/(1-a/2); for a>2, theta converges with tail ~A t^(1-a/2)/(a/2-1). At a=2,
theta(t)=A log(t/t_ref)+O(1), t_ref any fixed positive reference time.
This is a genuinely generated logarithmic physical phase within the open initial-condition basin at the single material constraint g=Z²/(2I). It is NOT robust under independent perturbations of material parameters: a near but not equal to 2 changes the infinite-time behavior. The logarithmic coefficient A is preparation-dependent (not universal, not quantized); e.g. C can approach zero as J0->0 at fixed small r0,z0, since the bounds on the integrable derivative can be chosen uniformly for all 0<w0<=fixed w_max. Varying J0 is an independent physical discriminator. Units: b has length^(-n)/time, d length^-2/time; a is dimensionless only in quartic case. g=Z²/(2I) dimensionally valid for quartic stiffness. At criticality r²~1/(2bt), angular momentum J~IA/t, outgoing torque flux -J'~IA/t²; field energy flux Z(rdot²+r²omega²)~Z[(b²/(2b)^3)+(A²/(2b))] t^-3. Independent rotor tracking and field flux distinguish a real log phase from an externally reparametrized clock. Critical ratio, not a fundamental numerical constant.

For p>4, n>2, r~(nbt)^(-1/n) gives
log(J/J0) ~ -d (nb)^(-2/n) t^(1-2/n)/(1-2/n)
by integrating the exact J equation (positive regularly varying integrand, elementary integral comparison). Hence theta converges for every preparation in this sufficient basin. This excludes universal logarithmic winding across generic higher power materials; it does not classify all trajectories (e.g. invariant unstable r=0, non-small starts, possible different basins) or rule out other mechanisms. No arithmetic spectrum.

## Executed certificate
Local Python NumPy/SciPy Radau, OPENBLAS_NUM_THREADS=1; full finite-mass ODE in exact nonsingular positive-domain coordinates, not overdamped reduction. Four seeded independent randomized material/preparation families, quartic a=1.7,2,2.5 and sextic/octic controls; two tolerances, 501 log-spaced measurement times plus initial point, 40 successful integrations. Quartic T=1e7, higher powers T=1e9 in investigator-chosen normalized units. g deliberately selected to probe critical and neighboring ratios; no fit to arithmetic. Energy/charge radiation flux integrated as additional states, not set equal to initial-minus-final; conservation residuals max 3.245326229972534e-11, 9.461209593553122e-12; max componentwise scaled final-state refinement discrepancy 1.1670824260870284e-11. For quartic final -t J'/J ranges .8499981–.85000023 (a=1.7), .99999562–.99999666 (a=2), 1.24999391–1.24999444 (a=2.5). Critical final t omega across four trials .30958208,.37052734,.32651631,.42730422. For higher powers direct J underflows late; integrated log J retained and checked against analytic stretched-exponential law. All assertions passed. Long duration is a numerical idealization; finite field length, return reflections, manufacturing tolerance of flat potential, noise, and guide torque must be assessed experimentally. No interval enclosure, independent CI replay or laboratory validation.

Replay, exact code executed:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(771204)
rows=[]
for trial in range(4):
 I,m,Z=rng.uniform(.7,1.4,3); d=Z/I
 for p,ratio in [(4,1.7),(4,2.),(4,2.5),(6,2.),(8,2.)]:
  b=d/ratio; g=b*Z; n=p-2
  r0=.24*rng.uniform(.8,1.2); w0=.1*rng.uniform(.8,1.2)*I*np.sqrt(g/m); z0=b*rng.uniform(.85,1.15)
  while not (3*b/2*n/2*r0**(n-2)<Z/(I+m*r0*r0) and (p-1)*(1.5*b)**2*r0**n<Z*b/(2*m)):r0*=.8
  assert w0**2/I**2<g/(2*m)
  J0=w0*r0**(n/2);u0=-z0*r0**(p-1)
  E0=m*u0*u0/2+g*r0**p/p+J0**2/(2*(I+m*r0*r0))
  def obs(y):
   l,z,j,theta,Ef,Jf=y;r=np.exp(l);J=np.exp(j);u=-z*r**(p-1);om=J/(I+m*r*r)
   return r,J,u,om,m*u*u/2+g*r**p/p+J*om/2
  def f(t,y):
   l,z,j,*_=y;r,J,u,om,E=obs(y);w=np.exp(j-n*l/2)
   return [-z*r**n,(p-1)*z*z*r**n-w*w/(I+m*r*r)**2+(g-Z*z)/m,-Z*r*r/(I+m*r*r),om,Z*(u*u+r*r*om*om),Z*r*r*om]
  T=1e7 if p==4 else 1e9
  ts=np.r_[0.,np.geomspace(1e-3,T,501)]
  sol=[]
  for tol in [2e-9,2e-11]:
   s=solve_ivp(f,(0,T),[np.log(r0),z0,np.log(J0),0,0,0],method='Radau',rtol=tol,atol=tol*1e-2,t_eval=ts)
   assert s.success,s.message
   r,J,u,om,E=obs(s.y);z=s.y[1];phase=s.y[3]
   eerr=np.max(np.abs((E+s.y[4])/E0-1));jerr=np.max(np.abs((J+s.y[5])/J0-1));assert eerr<2e-6 and jerr<2e-6,(eerr,jerr)
   assert z.min()>=.5*b and z.max()<=1.5*b
   assert abs(z[-1]/b-1)<.005
   assert abs(n*b*T*r[-1]**n-1)<.015
   if p==4:
    rate=Z*r[-1]**2*T/(I+m*r[-1]**2)
    assert abs(rate-ratio/2)<.015
    C=np.exp(s.y[2]-ratio*s.y[0]);crel=abs(C[-1]/C[-30]-1);assert crel<.025
    if ratio==2: assert abs(T*om[-1]/(C[-1]/(2*b*I))-1)<.015
   else:
    exponent=1-2/n; rate=Z*r[-1]**2*T/(I+m*r[-1]**2)
    pred=d*(n*b)**(-2/n)*T**exponent
    assert abs(rate/pred-1)<.015
    assert abs((s.y[2,-1]-np.log(J0))/(-pred/exponent)-1)<.03
    crel=0
   sol.append((s.y[:,-1],eerr,jerr,rate,crel,phase[-1],r[-1],om[-1]))
  a,c=sol;ref=np.max(abs(a[0]-c[0])/(1+abs(c[0])));assert ref<2e-6,ref
  rows.append((trial,p,ratio,I,m,Z,g,c[1],c[2],ref,c[3],c[4],c[5],c[6],c[7]))
for row in rows:print(' '.join(f'{x:.9g}' for x in row))
print('runs',2*len(rows),'max E,J,ref',*[max(x[j] for x in rows) for j in [7,8,9]])
~~~

RESUME HERE: manager can audit invariant box, power error estimate and material tuning; no need to repeat the same flat-core numerical sweep. Next independent audit: determine whether reciprocal physical material dynamics (not choosing g to satisfy equality) can stabilize the ratio a=2 under perturbations, using a separately conserved field/material model, or reject this as a generic clock. A positive harmonic core is a relevant perturbation that M77 already shows destroys the logarithmic asymptote. No fundamental RH law or autonomous prime spectrum; no notification.
