# PA78 — reciprocal material relaxation does not self-tune the radiative logarithmic clock
2026-12-05. Independent audit; CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the local theorem. P1/G1 OPEN. Inputs: M78 BOARD.md blob f34bb1bd9add3356feca2dec441a3bbd04d79e8c; PA77 commit c168b17d56d8ce0babb5d4c72215069dd159076c; I77 f7d8abd490e41d241ea3021a2201c5f658a7a4af. Read AGENTS, continuity 61459cfd, state 91e1c96f, log 4fccb595 opening, protocol ca67d897 opening. Board searched for related material mechanisms; full historical conversation and auxiliary archive retrieval incomplete. No old project/registry/gate/workflow/schedule changes. No novelty claim.

## Independent checks
Accept M78's local center-manifold result: linear eigenvalues 0,0,-Z/m, cubic invariance jet follows since h_r h and h_J J' start at degree 5; odd r/even J symmetry removes even total degrees and factors r. In wedge J/r bounded sufficiently small, r' comparable to -r^3 and log(J/r)' bounded above by negative constant times r² when g<Z²/I. Integrating the resulting positive power decay of J/r gives the stated integrable error in log J. Existence on one local invariant graph only, not a global basin result. PA77 gives a related open invariant-box proof for a narrower parameter range. Accept I77's local saddle count: the Prüfer derivative sign is correct for y=R sin theta, y'=L w R cos theta; zeros cross only upward; finite internal Dirichlet cuts impose finite codimension; central count O(1+L delta^(m+1)); its global min-max count bound excludes the direct zeta density in that compact single-coordinate model. No independent rerun of peers or interval count certification.

## New reciprocal material model
Extend M77/PA77 with a dimensionless internal material displacement q, inertia M>0 (energy*time²), harmonic material energy K q²/2, K>=0 (energy), quartic restoring coefficient g(q)=g0 exp(q)>0 (energy/length⁴), and second outgoing scalar wave port with endpoint q, impedance D>0 (energy*time). The original two-channel wave port has endpoint r(cos theta,sin theta), impedance Z. Both are ideal linear semi-infinite fields, initially constant and with no incoming waves, with separately calibrated speeds and impedances. The scalar port may be realized with a displacement unit ell_q multiplying q and absorbing ell_q² into D. Choose this constitutive law as a test, not an inferred universal material law. No arithmetic inputs. Reciprocal potential U=g(q) r⁴/4+K q²/2, so both forces follow from the same potential. Exact outgoing dynamics:
r'=u, m u'=m r omega²-g(q) r³-Zu;
J'=-Z r² omega, theta'=omega=J/(I+m r²);
q'=v, M v'=-D v-K q-g(q)r⁴/4.
Mechanical energy E=m u²/2+J²/[2(I+m r²)]+M v²/2+U. Direct differentiation gives E'=-Z(u²+r² omega²)-D v². The outgoing field energies are precisely integrals of these positive fluxes, and the vector field alone receives angular momentum integral Z r² omega dt. Thus the enlarged field+material model is autonomous and conservative; no external feedback or prescribed stiffness time series. The scalar port carries no theta charge. As before, ideal guide and line geometry are assumptions, not laboratory validation.

## Local no-self-tuning theorem for two cases
For fixed parameters let q_c=0 in anchored case K>0, or an arbitrary prepared q_c=q(0) in free case K=0. Define b=g(q_c)/Z, d=Z/I. Suppose d>b strictly. Choose small delta>0 and constants z_- and z_+ satisfying 0<z_-<b exp(-delta)<b exp(delta)<z_+<d. Work in positive-r,J coordinates z=-u/r³, w=J/r. Exact equations:
r'=-z r³,
z'=(g(q)-Zz)/m+3z²r²-w²/(I+m r²)²,
(log w)'=r²(z-Z/(I+m r²)).
For |q-q_c|<=delta, choose r0 and w0 upper bounds small enough that 3 z_+² r0² < (Z z_+-g(q_c)exp(delta))/m, w0²/I² < (g(q_c)exp(-delta)-Z z_-)/m, and z_+ < Z/(I+m r0²). The z vector field points inward at both bounds, r decreases, w decreases with (log w)'<=-kappa r² for kappa=Z/(I+m r0²)-z_+>0. Thus, until q escapes its interval,
r0_actual^-2+2z_- t <= r^-2 <= r0_actual^-2+2z_+ t.
In particular integral_0^t r⁴ ds <= r0_actual²/(2z_-), obtained by changing variable from time to decreasing r. This bound is uniform for all time.

Anchored K>0: q obeys a stable constant-coefficient forced damped harmonic equation with force -g(q)r⁴/4. Its homogeneous evolution has bounded sup norm C(|q(0)|+|v(0)|), in fixed reference units, and its impulse response has finite absolute integral. On the box, sup forcing <=g(q_c) exp(delta) r0⁴/4. Taking sufficiently small |q(0)|,|v(0)|,r0 bounds the entire displacement by delta/2. This closes the first-exit argument. Since r⁴=O((1+t)^-2), stable exponential convolution also yields q=O((1+t)^-2) and g(q)->g0 independently of initial spin or initial material preparation.

Free K=0: choose v(0)=0 (or sufficiently small initial v for box closure). Then v(t)=-(1/(4M)) integral_0^t exp[-D(t-s)/M] g(q(s))r(s)^4 ds <0 for t>0. In particular q strictly decreases. Integration gives |q(t)-q_c| <= g(q_c)exp(delta) r0²/(8 D z_-) <delta/2 for sufficiently small r0, closing the same box. More generally add M|v(0)|/D to this bound. The convolution gives v=O((1+t)^-2), so q converges to q_inf with q-q_inf=O(1/t). For zero initial v and positive r0, q_inf<q_c strictly, with displacement at most the stated O(r0²); this is not an attracting universal material value. Two distinct preparations with disjoint small material intervals necessarily yield distinct limiting g values at identical g0,I,Z. In particular a free material started exactly at g(q_c)=Z²/(2I) drifts strictly BELOW that value and loses infinite logarithmic winding in the proved basin. This is a signed physical prediction, not just a finite-fit comparison.

Both cases: r² comparable to (1+t)^-1, w=O((1+t)^-epsilon) for some epsilon>0 by integrating its exact derivative. With g_inf=g0 exp(q_inf) (q_inf=0 in anchored case), the stable scalar filter z'=-(Z/m)(z-g_inf/Z)+O(r²+w²+|q-q_inf|) gives z=g_inf/Z+O((1+t)^-eta) for some eta in (0,1). Integrate (r^-2)'=2z to obtain r²=Z/(2g_inf t)+O(t^-1-eta). Therefore (log J)'=-Z r²/(I+m r²)=-alpha_inf/t+O(t^-1-eta) with alpha_inf=Z²/(2I g_inf)>1/2, and J=J_* t^-alpha_inf(1+O(t^-eta)), J_*>0. The phase is asymptotically power-law for alpha_inf<1, logarithmic for equality, and convergent for alpha_inf>1. This is an open small-r, small-w inward preparation basin (free v0=0 slice used for strict monotonicity); not every solution. No uniform claim as g_inf approaches the threshold or for d<=b. The clock ratio in the anchored case is prescribed by independently chosen equilibrium stiffness; in the free case the material keeps preparation memory. Passive reciprocal evolution in these two families does not select alpha=1. Other material laws, impedance feedback, multiple marginal coordinates or persistent drive are not excluded. In particular this is not a broad falsification of RH as physics.

## Executed numerical certificate
Local Python/NumPy/SciPy Radau in container, OPENBLAS_NUM_THREADS=1. 36 full inertial integrations (3 random parameter families, 3 anchored power-law controls with alpha=.8,1,1.3 and 3 free preparations with identical baseline g0 tuned but q0=-.25,0,.25, two tolerances). Both field fluxes explicitly integrated; no conservation enforced algebraically. T=1e6 normalized units. All assertions passed. Max relative total energy discrepancy 1.1855749715294905e-10, angular momentum 4.268507769467078e-11, max final measured exponent vs instantaneous prediction error .00010145188952215278, scaled refinement discrepancy 1.3933758586746054e-10. Anchored final q magnitude <=2.15e-13; alpha tracks selected anchor stiffness. Free initially tuned q0=0, final q=-.0028249299,-.0030737408,-.0038034832, instantaneous predicted alpha=1.0028289238,1.0030784696,1.0038107256. Free q0=-.25 gives predicted alpha 1.28767..1.28894, q0=.25 gives .78099..78176, same baseline material parameters within each trial. These finite predictions use final q, not a certified q_inf; infinite-time result follows only from the analytic basin theorem. Initial materials and control parameters investigator-selected. Numerical initial anchored q=.13 is not asserted to satisfy the sufficient small-box inequalities. No interval enclosure, independent CI or laboratory validation.

Exact executed replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(781205)
rows=[]
for trial in range(3):
 I,m,Z,M,D,K=rng.uniform(.8,1.2,6)
 for kind,alpha,q0 in [('anchor',.8,.13),('anchor',1.,-.13),('anchor',1.3,.13),('free',1.,0.),('free',1.,-.25),('free',1.,.25)]:
  g0=Z**2/(2*I*alpha); qc=0 if kind=='anchor' else q0
  if kind=='free':Kq=0.
  else:Kq=K
  b=g0*np.exp(qc)/Z;d=Z/I; r0=.15; J0=.025*r0; z0=b; v0=0.;u0=-z0*r0**3
  def obs(y):
   l,z,j,q,v,theta,ef,jf=y;r=np.exp(l);J=np.exp(j);u=-z*r**3;g=g0*np.exp(q);om=J/(I+m*r*r)
   E=m*u*u/2+J*om/2+g*r**4/4+M*v*v/2+Kq*q*q/2
   return r,J,u,g,om,E
  def f(t,y):
   l,z,j,q,v,*_=y;r,J,u,g,om,E=obs(y);w=np.exp(j-l)
   return [-z*r*r, (g-Z*z)/m+3*z*z*r*r-w*w/(I+m*r*r)**2,-Z*r*r/(I+m*r*r),v,(-D*v-Kq*q-g*r**4/4)/M,om,Z*(u*u+r*r*om*om)+D*v*v,Z*r*r*om]
  y0=[np.log(r0),z0,np.log(J0),q0,v0,0.,0.,0.];E0=obs(y0)[-1];ts=np.r_[0.,np.geomspace(.01,1e6,401)]
  sol=[]
  for tol in [2e-8,2e-10]:
   s=solve_ivp(f,(0,ts[-1]),y0,t_eval=ts,method='Radau',rtol=tol,atol=tol*1e-3);assert s.success,s.message
   r,J,u,g,om,E=obs(s.y);q=s.y[3]; rate=Z*r[-1]**2*ts[-1]/(I+m*r[-1]**2);pred=Z**2/(2*I*g[-1]);ee=np.max(abs((E+s.y[6])/E0-1));je=np.max(abs((J+s.y[7])/J0-1));assert ee<1e-6 and je<1e-6
   assert abs(rate-pred)<.003,(kind,rate,pred)
   if kind=='anchor':assert abs(q[-1])<1e-7 and abs(pred-alpha)<1e-7
   else:
    assert q[-1]<q0 and np.max(np.diff(q))<1e-10 and q0-q[-1]<.03
    if q0==0:assert pred>1.0001
   sol.append((s.y[:,-1],ee,je,rate,pred,q[-1]))
  a,c=sol;ref=np.max(abs(a[0]-c[0])/(1+abs(c[0])));assert ref<2e-6
  rows.append((trial,kind,alpha,q0,*c[1:],ref))
for x in rows:print(x)
print('runs',len(rows)*2,'maxE',max(r[4] for r in rows),'maxJ',max(r[5] for r in rows),'max rate error',max(abs(r[6]-r[7]) for r in rows),'max ref',max(r[-1] for r in rows))
~~~

Manager handoff: calibrate stiffness from independently measured q and radial force, impedance from propagating flux, prepare free material at initially critical value, observe strictly negative displacement and dependence on initial r0. Contrast anchored and free cases, fixed stiffness PA77, and alternate initial q. The free material forcing is integrable because r⁴ decays as t^-2; its total authority vanishes as initial r0². This is the concrete mechanism preventing self-selection. Do not confuse finite t*omega plateau with infinite winding. Next test an independently derived material feedback with nonintegrable but reciprocal drive (e.g. coupling to a lower power of r, checking whether it introduces a relevant harmonic core and destroys the original clock). No autonomous arithmetic spectrum or fundamental RH law. No notification.