# C108 — ordinary adiabatic pressure: finite acoustic budget and anisotropic splitting
2026-12-06 | Exact Certification | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (exact affine model, first-order anisotropy prediction, finite numerical checks). Manager handoff: no routine notification. This is an independent audit of M63 plus a distinct finite anisotropic affine perturbation, not a new isotropic gas discovery. C107's scale-free shear law has NOT been derived from ordinary material physics. No RH proof or arithmetic signature.

Preflight: AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, CI summary 3d68c91a (root orchestrator PASS 47594252733, unrelated to this test), BOARD 4aeb9bfb; C107 read at default branch (blob bee08c19). Commit search for affine gas found M63 d4912805125466a46653ec475746a375c6259e9d; read full M63 section and replay description. Its exact isotropic characteristic horizon is already established and must not be claimed as new. Searches for acoustic horizon, polytropic, anisotropic affine, quadrupole gas, affine anisotropy found no additional commit hits; not exhaustive archive or literature search. Known affine solutions: Sideris, DOI 10.1007/s00205-017-1106-3; Shkoller/Sideris DOI 10.1007/s00205-019-01387-4 (public abstracts checked). No claim of literature novelty. Separate user-directed research lane: preserve previous notes, Cathedral queue, protected workflows and existing schedules.

Physical hypothesis: ordinary positive bulk stiffness and conserved entropy might sustain the marginal restoring force in C107 without an imposed scale-free shear law. Test a finite mass ideal fluid expanding into vacuum with isotropic and anisotropic affine initial conditions. No externally imposed expansion or zeta input. Fluid has no static shear modulus; this is a pressure-mediated shape response, not a generic solid.

Let d be dimension, material y in unit ball, x=A(t)y, density rho=rho0 det(A)^(-1)(1-|y|²)^(1/(gamma-1)), pressure p=K rho^gamma with gamma>1 and spatially uniform conserved specific entropy (K fixed). Sound speed squared c²=gamma K rho^(gamma-1), central reference c0²=gamma K rho0^(gamma-1). Length/time units fix initial reference radius and time unit. Positive bulk modulus gamma p in the interior. Euler momentum equation directly gives A''=C det(A)^(1-gamma) A^(-T), C=2c0²/(gamma-1); dimensionally C has units inverse time² if A is a dimensionless stretch. This follows by differentiating enthalpy h=gamma K rho^(gamma-1)/(gamma-1), whose material dependence is 1-|y|², and applying the chain rule. Finite mass, entropy conserved along smooth fluid trajectories, zero pressure at boundary. Reduced conserved energy E=tr(A'^T A')/2+C det(A)^(1-gamma)/(gamma-1), proportional to actual fluid energy with positive factor integral rho_ref y_1² dy (use radial integration by parts). No forcing. For positive diagonal axes with positive initial velocities, accelerations are positive, each velocity is bounded by energy, hence each converges to a positive finite terminal value. The shape ratios converge to constants.

M63 independent audit: A=R I gives R''=C R^(-1-2a), a=d(gamma-1)/2, R(0)=1, v0>=0, V²=v0²+C/a, R'^2=V²-(C/a)R^(-2a). On radial outgoing sound characteristic y=x/R, theta=arcsin y, theta'=c0 R^(-1-a). Thus theta(R)=[arcsin(sqrt(C/a)/V)-arcsin(sqrt(C/a)R^-a/V)]/sqrt(d). Total budget <=pi/(2sqrt(d)), exactly at rest. Rest one-way maximum radius fraction sin(pi/(2sqrt(d)))=[1,.8960189359,.7875971415,.7071067812] for d=1..4. At d=1 boundary reached only at infinite time; d>1 never reached even asymptotically. Roundtrip cutoff is sin(theta_inf/2); deficit D=theta_inf-2arcsin(y_r)>0 implies R_return=[sqrt(C/a)/(V sin(sqrt(d)D))]^(1/a), so time exponent 1/a; agrees with M63. For sound artificially held constant on the same coasting background, angular budget diverges as log R; this is not the isolated gas. This audit uses angle ODE + independent physical-time expansion starting from rest and quadrature, not M63's receiver-event implementation.

New anisotropic test: d=2, A=diag(L1,L2). Put L1=R+epsilon q+O(epsilon²), L2=R-epsilon q+O(epsilon²), with q(0)=1, q'(0)=v0 and R'=v. Since determinant has no first-order perturbation, q''+C R^(-2gamma)q=0. Define z=q/R, tau=ln R, h=C R^(2-2gamma)/v². Then z_tau_tau+(1+h)z_tau+2h z=0. For gamma>1 h decays exponentially in tau, not constant; hence no nonzero limiting logarithmic frequency or fixed 1/4 critical coupling. More strongly q/R converges: write w=z_tau, solve w'+(1+h)w=-2hz by variation of constants; integrate its absolute value to bound |z| by |z(0)|+|w(0)|+2 integral h|z| and apply Gronwall since h integrable; then w integrable and z converges. This is a scoped no-go for a persistent log oscillator in the affine quadrupole, not arbitrary fluid wave modes or all solids. For gamma=2 (2D monatomic ideal gas EOS, also a possible shallow-water analogue), s=integral dt/R², z_ss+2C z=0 exactly, z=cos(sqrt(2C)s), with sqrt(C)s=arcsin(sqrt(C)/V)-arcsin(sqrt(C)R^-1/V). Thus phase is bounded by pi/sqrt(2) even at zero initial expansion. Distinguish finite acoustic phase and physical time.

Independent ray observable for exact anisotropic solution: along principal axis i, comoving signed coordinate y_i stays on that axis by symmetry, theta_i=arcsin y_i, theta_i'=c0 (L1 L2)^((1-gamma)/2)/Li. For gamma=2, first-order difference theta1-theta2=-2epsilon c0 integral z dt/R² + O(epsilon³) on each fixed time interval (odd by interchange symmetry). With the above z and c0=sqrt(C/2),
(theta1-theta2)/epsilon = -sin(sqrt(2C)s) + O(epsilon²).
At infinite time the first-order coefficient is -sin(sqrt(2)arcsin(sqrt(C)/V)); differentiating finite-time prediction then taking limit is justified for small outward anisotropy by uniform bounds on L_i/t and their first variations (or interpret this as the limit of linearized sensitivity only). No nonlinear uniform remainder bound claimed. Consequently the initially longer axis has a smaller first-order angular travel budget, despite unchanged energy to first order. Measurable: prepare weak ellipticity epsilon, matched proportional outward velocities, compare outgoing weak sound fronts along two axes or comoving transponder radii; measure independently C and v0. Flip ellipse axes to reverse splitting; remove ellipticity for zero split. At fixed gamma=2, C=1 and v0=0.2,1,3 the limiting slopes are about -.93178908,-.89601894,-.43948387. This is an ordinary continuum effect, not arithmetic selectivity. Ray probes are negligible-amplitude characteristics with no transponder or nonlinear pulse simulation.

Executed Python NumPy/SciPy locally: 52 angle integrations (26 profiles, including 20 seeded randomized, two tolerances), 26 independent scalar quadratures, 4 direct physical-time rest integrations, 28 nonlinear coupled-axis integrations (14 profiles including eight randomized, two tolerances), 14 linear references and one disconnected zero-pressure integration. Generic gamma power-law controls span gamma>1 incl 1.01; constant sound/speed-ratio prescribed null control has angular accumulations 4.8 and 9.6 at tau=24 and 48 (kinematic control only). All final assertions passed. Max angle error 5.231370892033738e-13, angle refinement 3.0959679264697115e-11, quadrature discrepancy 1.6653345369377348e-14, rest angle error 4.642952688982405e-13, rest energy 8.01136934569513e-13. Axis energy relative discrepancy 4.8256065809937354e-11 (total dominated by background); normalized quadrupole vs linear 9.29973792418437e-9; axis refinement 2.9932223366557764e-7; gamma2 analytic reference discrepancy 2.118277775409183e-12. Anisotropic ray slopes measured [-.9317890788551608,-.8960189405515795,-.4394838754850916] vs predictions [-.9317890777360167,-.8960189359100444,-.43948386988868504]; maximum error 5.5964065603930635e-9. Tau up to 24 (large expansion, unrealistic for collisional gas); epsilon=1e-4. The almost-isothermal gamma=1.01 profile has not saturated numerically by tau=24, infinite budget formula is analytic. Independent CI and actual fluid experiments not run. Density shape, affine preparation, EOS, numerical parameters, random seeds are investigator-selected; fluid may lose local equilibrium, and perturbed non-affine or shock dynamics are untested. No finite precision proof from solver. This independently agrees with M63 and adds a restricted quadrupole and anisotropic ray discriminator. No substantial fundamental discovery; no notification.

Next: do not repeat ordinary affine gas simulations. Seek a genuinely independently conserved propagating field whose energy transfer can sustain marginal shear in a positive bulk material, or test a physically established scale-free microscopic mechanism; compare prior M63/M65/M80/C107 and manager's current notes. P1/G1 open.

Replay: save following as c108.py and run Python 3 with NumPy/SciPy.
~~~python
import numpy as np
from scipy.integrate import solve_ivp,quad
rng=np.random.default_rng(1081206)
T=24.; grid=np.linspace(0,T,481)
profiles=[(2,1.01,.8,.5),(2,1.2,1.,.2),(2,2.,1.,.2),(3,5/3,1.,.2),(1,2.,1.,.2),(4,1.8,1.,.2)]
profiles += [(int(rng.integers(1,5)),rng.uniform(1.1,3),rng.uniform(.3,3),rng.uniform(.15,2)) for _ in range(20)]
err=ref=quaderr=0.; rows=[]
for d,g,C,v0 in profiles:
    a=d*(g-1)/2; W=C/a; vin=np.sqrt(v0*v0+W); c=np.sqrt(C*(g-1)/2)
    def v(tau):return np.sqrt(v0*v0-W*np.expm1(-2*a*tau))
    def rhs(tau,y):return [c*np.exp(-a*tau)/v(tau)]
    sols=[solve_ivp(rhs,(0,T),[0.],t_eval=grid,method='DOP853',rtol=r,atol=r/100).y[0] for r in [1e-10,1e-12]]
    exact=(np.arcsin(np.sqrt(W)/vin)-np.arcsin(np.sqrt(W)/vin*np.exp(-a*grid)))/np.sqrt(d)
    asym=np.arcsin(np.sqrt(W)/vin)/np.sqrt(d)
    err=max(err,np.max(abs(sols[1]-exact)));ref=max(ref,np.max(abs(sols[0]-sols[1])))
    quaderr=max(quaderr,abs(quad(lambda u:c/(a*np.sqrt(vin**2-W*u*u)),0,1,epsabs=1e-12)[0]-asym))
    assert asym<np.pi/(2*np.sqrt(d)); rows.append((d,g,C,v0,float(np.sin(asym)),float(sols[1][-1])))
# Independent physical time: zero initial expansion, finite-time ray and energy.
resterr=restenergy=0.
for d,g in [(1,2),(2,2),(3,5/3),(4,1.3)]:
    C=1.; a=d*(g-1)/2; W=C/a; c=np.sqrt(C*(g-1)/2)
    def f(t,y):R,V,theta=y;return [V,C*R**(-2*a-1),c*R**(-a-1)]
    sol=solve_ivp(f,(0,100),[1.,0.,0.],method='DOP853',rtol=1e-12,atol=1e-14,t_eval=np.linspace(0,100,301));assert sol.success
    R,V,th=sol.y; exact=np.arccos(np.clip(R**(-a),0,1))/np.sqrt(d)
    resterr=max(resterr,np.max(abs(th-exact)));restenergy=max(restenergy,np.max(abs(V*V+W*R**(-2*a)-W))/W)
# Exact reciprocal two-axis affine mechanics, plus linearized quadrupole.
energy=linerr=ref2=exact2=spliterr=0.; axes=[]; splits=[]
for g,C,v0 in [(1.05,1.,.2),(1.2,1.,.2),(2,1.,.2),(2,1.,1.),(2,1.,3.),(3,1.,.2)]+[(rng.uniform(1.1,3),rng.uniform(.5,2),rng.uniform(.2,2)) for _ in range(8)]:
    W=C/(g-1); vin=np.sqrt(v0*v0+W)
    def v(t):return np.sqrt(v0*v0-W*np.expm1(-2*(g-1)*t))
    def rhs(t,y):
        A,B,U,V,thA,thB=y; k=C*np.exp(-2*(g-1)*t)*(A*B)**(1-g)/v(t); h=np.sqrt(C*(g-1)/2)*np.exp(-(g-1)*t)*(A*B)**((1-g)/2)/v(t);return [U/v(t)-A,V/v(t)-B,k/A,k/B,h/A,h/B]
    def lr(t,y):
        h=C*np.exp(-2*(g-1)*t)/v(t)**2;return [y[1],-(1+h)*y[1]-2*h*y[0]]
    z=solve_ivp(lr,(0,T),[1.,0.],t_eval=grid,rtol=1e-12,atol=1e-14,method='DOP853').y[0]
    if g==2:
        s=np.arcsin(np.sqrt(W)/vin)-np.arcsin(np.sqrt(W)/vin*np.exp(-grid));exact2=max(exact2,np.max(abs(z-np.cos(np.sqrt(2)*s))))
    zs=[]; eps=1e-4
    for tol in [1e-10,1e-12]:
        sol=solve_ivp(rhs,(0,T),[1+eps,1-eps,v0*(1+eps),v0*(1-eps),0.,0.],t_eval=grid,method='DOP853',rtol=tol,atol=tol/100);assert sol.success
        A,B,U,V,thA,thB=sol.y; E=(U*U+V*V)/2+W*np.exp(-2*(g-1)*grid)*(A*B)**(1-g)
        energy=max(energy,np.max(abs(E/E[0]-1)));zs.append((A-B)/(2*eps))
    if g==2:
        pred=-np.sin(np.sqrt(2)*s[-1]); measured=(thA[-1]-thB[-1])/eps;spliterr=max(spliterr,abs(measured-pred));splits.append((v0,float(measured),float(pred)))
    linerr=max(linerr,np.max(abs(zs[1]-z)));ref2=max(ref2,np.max(abs(zs[0]-zs[1])));axes.append((g,C,v0,float(z[-1]),float(zs[1][-1])))
# Disconnected C=0 and imposed constant sound-speed control; latter needs heat.
null=solve_ivp(lambda t,y:[y[1],0.,0.],(0,100),[1.,.2,0.],rtol=1e-12,atol=1e-14).y[:,-1];assert np.max(abs(null-[21.,.2,0.]))<1e-12
control=[.2*T,.2*2*T] # prescribed c/v=.2, no reciprocal energy claim
assert err<1e-9 and ref<1e-8 and quaderr<1e-10 and resterr<1e-9 and restenergy<1e-9
assert energy<1e-9 and linerr<2e-6 and ref2<2e-6 and exact2<1e-9 and spliterr<1e-6
print(dict(ray_error=err,ray_refinement=ref,quadrature_error=quaderr,rest_ray_error=resterr,rest_energy=restenergy,axis_energy=energy,axis_linear_error=linerr,axis_refinement=ref2,gamma2_exact_error=exact2,split_error=spliterr,splits=splits,ray_rows=rows[:6],axis_rows=axes[:6],rest_bounds=[float(np.sin(np.pi/(2*np.sqrt(d)))) for d in range(1,5)],constant_speed_control=control))
~~~
