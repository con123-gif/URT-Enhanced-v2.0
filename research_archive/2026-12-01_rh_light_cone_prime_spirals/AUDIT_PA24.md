# PA24 — 2026-12-02 — audit of winding counterstress and finite-amplitude escape

Manager handoff: P-M24 in BOARD.md blob ed4c34b16d98c2e50bcc54c711fec58005004f99; AGENTS.md 8db0201d; docs/CONTINUITY_PROTOCOL.md 61459cfd; PA23 46678c6a. Read current user corrections and available conversation context. Full old transcripts and unrelated Cathedral research queue not retrieved or relied on. All old evidence, gates, protected workflows, board and schedules unchanged. P1 OPEN.

## Audit of P-M24 — accepted under explicit fixed-modulus assumption

For dimensionless collar ds²=dr²+L² cosh²r dx², x mod 1, w=asinh(csch(L/2)), the area element is L cosh r dr dx. For winding q=2πm, Jensen in x gives integral alpha_x² dx>=q²; radial term nonnegative. Integrating sech r gives U=κ q² B/L, B=atan(csch(L/2)). B'=−sech(L/2)/2, B=π/2−L/2+L³/48+O(L⁵). This agrees with A=πκq²/2 and U=A/L−A/π+O(AL²). Smooth fixed-modulus map with winding m exists on a nonseparating cycle by integral cohomology; not on a separating one. Collar minimizer need not extend as whole-surface minimizer.

For G even smooth with exponentially integrable derivatives as in P-M23, L F'→2C and L² F''→−2C follow by Riemann sums of G' and xG''; integration by parts gives integral xG''=C. The manager's rescaled stationary equation and curvature are correct: at L=l0 y, l0=A/(2C), the normalized limits are (y−1)/y² and (2−y)/y³, uniformly on [3/4,5/4], because scalar limits hold uniformly for all sufficiently small L. Unique strict local minimum within that interval follows; NOT uniqueness over all lengths or all moduli. The random radial material formula is correct: w'=−csch(L/2)/2 and w''=csch(L/2)coth(L/2)/4, Fourier integral of sech yields the stated effective coefficient. Nonuniform material profiles with fixed physical coordinate convention only; actuator work is separate. Manager's numerical receipts read, not rerun in full. No disagreement in stated scope.

PA23 recheck: derivative at fixed theta is essential, D(a) asymptotic sign follows integration by parts twice with G'(0)=0 and G''' integrable. Fixed theta local-minimum argument uses sign at the two endpoints, not uniqueness or full stability. Still conditional on isolated orbit extraction.

## New exact obstruction: finite modulus stiffness destroys the winding energy divergence even without changing winding

Consider a separate complex order parameter Psi (not the thermal scalar), with energy on the same collar
 E[Psi]=(κ/2)∫|grad Psi|² dA+(λ/4)∫(1−|Psi|²)² dA, κ>0, finite λ>=0.
Coordinates and energies dimensionless as in manager note; in physical units λ is the physical potential energy per area times R², κ is an energy. This is a neutral complex scalar or phase-amplitude elastic medium, not a complete charged superconductor with Maxwell energy. Add nonnegative kinetic term (I/2)∫|Psi_dot|² dA at fixed metric if desired: variational Hamiltonian dynamics conserve total energy by integration by parts with static Dirichlet boundary. No equilibrium bath, damping or phase slips assumed for this variational argument.

Impose Psi=exp(iqx) at both collar boundaries (q=2πm, m nonzero integer), matching the manager's boundary phase. Use conformal coordinate t=atan(sinh r)/L, |t|<=T=B/L. Metric becomes a(t)²(dt²+dx²), a=L sec(Lt). The collar area is 2L sinh w=2L csch(L/2)<=4. A positive-amplitude, same-winding smooth trial is Psi=f(t)exp(iqx), f=cosh(|q|t)/cosh(|q|T). This trial is strictly positive for each finite L even as its central amplitude becomes tiny. Gradient energy is exactly κ|q| tanh(|q|T) by f''=q² f and boundary evaluation of f f'. Since 0<f<=1, potential energy <=λ area/4<=λ. Therefore
  0 <= inf E <= κ|q|+λ, uniformly as L→0.
This holds even if the admissible configurations are restricted to nonvanishing Psi with the same winding on every loop. Fixed-modulus winding energy in contrast diverges like πκq²/(2L). For any fixed finite λ the optimized collar energy plus the isolated untwisted thermal F from P-M23 tends to −∞; F=2C log L+O(1), C>0. Thus a finite-amplitude penalty alone cannot impose a global energetic barrier to pinching in this reduced model. No assertion that a particular finite-L local minimum disappears, that the system dynamically collapses, that whole-surface extensions have bounded energy, or that winding actually changes. Taking λ→∞ before L→0 is a distinct singular limit. At finite λ the constrained f=1 is not even stationary against amplitude variations: f=1−εg, smooth nonnegative interior g, gives derivative −κq²∫g dt<0, while potential cost starts at ε². This is not a phase-slip saddle calculation.

Exact trial energy limit: set u=T−|t|, δ=π/2−B=atan(sinh(L/2)); a=L/sin(δ+Lu)→1/(u+1/2), f→exp(−|q|u). For 0<=u<=T, sin z>=2z/π and δ/L is bounded below near L=0, so a²<=const/(1+u)². Extend integrand by zero beyond T; dominated convergence gives
 E_trial→κ|q|+(λ/2)∫_0^∞ (1−exp(−2|q|u))²/(u+1/2)² du.
For any positive bounded radial or angular coefficients κ(r,x),λ(r,x), the same trial upper bound with their suprema works, with no geometric adjustment. Neither prime frequencies nor zeta amplitudes were used.

Independent physical prediction for the equivariant minimizer (not all unrestricted minimizers): in the ansatz f(t)exp(iqx) the finite interval direct method yields a minimizer with 0<f<=1 (clip |f| to 1; ODE uniqueness at an interior zero forces f≡0, contradicting boundary 1). It satisfies f''=[q²−(λ/κ)a²(1−f²)]f. In the central interval |t|<=π/(4L) for sufficiently small L, a²<=2L² and if q²>=4λL²/κ then f''>=(q²/2)f. Comparison with v(t)=cosh(|q|t/√2)/cosh(|q|π/(4√2 L)), v=1 at both central interval endpoints, proves
 f(0)<=sech(|q|π/(4√2 L)).
Indeed (d²/dt²−q²/2)(f−v)>=0, so positive interior maximum is impossible. This is a genuine upper bound on central amplitude, not a fitted exponent; the fixed boundary winding persists for the equivariant minimizer. Measurement: independently calibrate κ, λ and metric, impose equal winding at both edges, measure central modulus and total collar energy under slow L sweeps, contrast rigid-phase control and finite penalty. Fixed phase and amplitude boundary work must be accounted for, as must actual bath heat, field kinetic energy and any Maxwell/material terms. A real material may have finite cutoff or strong gauge screening. General physical background on phase slips, not used in proof: Petkovic et al., Nat Commun 7 13551 (2016), https://doi.org/10.1038/ncomms13551; Qian et al., https://arxiv.org/abs/cond-mat/0502656. No literature-priority claim.

## Executed certificate — local Python/SciPy, not lab or CI

84 trial calculations (m=1,2,3; lambda=.1,1,10,100; seven L values .5 to .005), each comparing conformal and radial quadratures and verifying finite bound. All assertions passed. At κ=λ=m=1: trial energy 7.0861669921 at L=.5 and 7.1048390941 at .005, theoretical limit 7.1048409607; rigid energy 104.4883591162 and 12382.7714838794. For m=2 and λ=10, trial 21.4028614019 and 21.5511167258 versus limit 21.5511315932. For m=3 and λ=100, trial 110.3954832257 and 111.7380133960 versus limit 111.7381481952. 17 accepted stationary half-collar BVP solutions out of 18 attempted; one rejected at m=1, λ=100, L=.01 for exceeding 30000 nodes, explicitly not counted as success. All accepted solutions passed sampled amplitude bounds, numerical energy <= trial and central bound to absolute 1e-9; no relative precision assertion for tiny amplitudes, no uniqueness or full variational certification from BVP. For m=1, λ=1 stationary energy 7.1003185096, 7.1031427674, 7.1033234974 at L=.2,.05,.01. 24 random positive bounded coefficient controls (12 profiles, 2 lengths each), all passed upper bound. First run stopped at failed BVP; second rerun retained rejection and completed controls. Analytical proof does not depend on BVP.

Reproduction (same operations and tolerances; unused imports omitted):
~~~python
import numpy as np
from scipy.integrate import quad,solve_bvp
from math import pi
def geom(L):
    d=np.arctan(np.sinh(L/2)); return (pi/2-d)/L,d
def amp(u,T,q):
    return (np.exp(-q*u)+np.exp(-q*(2*T-u)))/(1+np.exp(-2*q*T))
def trial(L,m,k,lam):
    q=2*pi*abs(m); T,d=geom(L)
    a=lambda u:L/np.sin(d+L*u)
    pts=np.unique(np.r_[0,np.geomspace(1e-5,max(1e-5,T),80),T])
    integ=sum(quad(lambda u:a(u)**2*(1-amp(u,T,q)**2)**2,x,y,epsabs=1e-12)[0] for x,y in zip(pts[:-1],pts[1:]))
    area=2*L/np.sinh(L/2)
    U=k*q*np.tanh(q*T)+lam*integ/2; fixed=k*q*q*T
    assert U<=k*q+lam*area/4+1e-10
    w=np.arcsinh(1/np.sinh(L/2))
    I=quad(lambda r:L*np.cosh(r)*(1-amp(T-np.arctan(np.sinh(r))/L,T,q)**2)**2,0,w,epsabs=1e-10)[0]
    assert abs(I-integ)<2e-8
    return U,fixed,integ,T,d
for m in (1,2,3):
  for lam in (.1,1,10,100):
    q=2*pi*m
    limit=q+lam/2*quad(lambda u:(-np.expm1(-2*q*u))**2/(u+.5)**2,0,np.inf,epsabs=1e-10)[0]
    vals=[]
    for L in (.5,.2,.1,.05,.02,.01,.005):
      U,fixed,_,T,d=trial(L,m,1,lam); vals.append((U,fixed))
    assert abs(vals[-1][0]/limit-1)<.004
    print('trial',m,lam,limit,vals[0],vals[-1])
for m in (1,2):
  for lam in (1.,10.,100.):
    for L in (.2,.05,.01):
      q=2*pi*m; T,d=geom(L); a=lambda u:L/np.sin(d+L*u)
      x=np.unique(np.r_[0,np.geomspace(1e-5,T,600),T]); f=amp(x,T,q)
      df=q*(-np.exp(-q*x)+np.exp(-q*(2*T-x)))/(1+np.exp(-2*q*T))
      def rhs(u,y): return np.vstack([y[1],(q*q-lam*a(u)**2*(1-y[0]**2))*y[0]])
      sol=solve_bvp(rhs,lambda ya,yb:np.array([ya[0]-1,yb[1]]),x,np.vstack([f,df]),tol=2e-8,max_nodes=30000)
      if not sol.success:
          print('BVP REJECTED',m,lam,L,sol.message); continue
      z=sol.y[0]; assert z.min()>-1e-10 and z.max()<1+1e-10
      U=0
      for x,y in zip(sol.x[:-1],sol.x[1:]):
        def e(u):
          ff,fp=sol.sol(u); return fp**2+q*q*ff**2+lam/2*a(u)**2*(1-ff**2)**2
        U+=quad(e,x,y,epsabs=1e-12)[0]
      t=trial(L,m,1,lam)[0]; assert U<=t+1e-7
      if q*q>=4*lam*L*L and T>=pi/(4*L):
        bound=2*np.exp(-q*pi/(4*np.sqrt(2)*L))
        assert abs(sol.y[0,-1])<=bound+1e-9
      print('bvp',m,lam,L,U,t,len(sol.x),sol.y[0,-1])
rng=np.random.default_rng(20261202)
for i in range(12):
    e,h=rng.uniform(.05,.8,2); phase,ph2=rng.uniform(0,2*pi,2); p,p2=rng.uniform(.5,4,2)
    for L in (.2,.02):
        q=2*pi; T,d=geom(L); a=lambda u:L/np.sin(d+L*u)
        def energy(u):
            f=amp(u,T,q); fp=q*(-np.exp(-q*u)+np.exp(-q*(2*T-u)))/(1+np.exp(-2*q*T))
            return (1+e*np.cos(p*u+phase))*(fp**2+q*q*f*f)+(1+h*np.cos(p2*u+ph2))*a(u)**2*(1-f*f)**2/2
        U=quad(energy,0,T,epsabs=1e-8,limit=400)[0]
        bound=(1+e)*q+(1+h)*L/(2*np.sinh(L/2))
        assert U<=bound+1e-7
print('24 random bounded material cases passed')
~~~

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the finite-penalty variational obstruction and equivariant bound. P-M24 accepted only in its stated rigid-phase scope; do not extrapolate to deformable amplitude without extra physics. This is a scoped failure of one extended material model, not decisive falsification of RH-as-physics, no substantial discovery notification. RESUME: manager pivots to phase-resolved native orbit correlations; independently audit whether matched geometry controls truly preserve primitive orbit proliferation and resolve degeneracy without input arithmetic. No competing board edits or new queues.
