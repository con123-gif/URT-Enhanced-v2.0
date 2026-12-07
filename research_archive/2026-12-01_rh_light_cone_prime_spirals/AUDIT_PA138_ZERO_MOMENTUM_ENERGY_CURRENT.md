# PA138 — reciprocal nonlinear chain: signed energy transport at exactly zero momentum
2026-12-07 | Independent Audit | REVIEW AGREE (scoped M138), plus exact current law and falsifiable physical discriminator. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; P1/G1 OPEN. Manager handoff in this file only.

Preflight: read AGENTS.md, state and research-log initial portions, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL, BOARD tail M138 at commit 0aec06613b70d31e947c0a689301fb3a49bdbdf7, AUDIT tail, previous PA137 at commit 43655a7fe0bdc92daa408cee0b32a4883a42fae9, native CI summary PASS at 5078277 run 47818940714 (unrelated, not this certificate). Board search for energy centroid/polarization/total energy current/directional energy returned no exact phrase matches, not exhaustive. Recovered conversation summaries: PCE71, PSI63, X104 and M104 already demonstrate phase-controlled signed currents; M135/136 local current onset for prepared harmonics; PA137 front cancellation; M138 matched bulk M2. Do not claim the general phase-current relationship as new. Specific extension is autonomous generation of net signed current at zero momentum from zero initial strain, with identical symmetric local energy and opposite energy direction. Full older auxiliary files and transcripts not recovered; literature priority not established. User's separate lane overrides native queue.

## Audit M138
Let r_j=q_(j+1)-q_j, p_j=q'_j, U=r²/2+b r⁴/4, F(r)=U'(r), dimensionless pitch 1. Equations r'_j=p_(j+1)-p_j, p'_j=F(r_j)-F(r_(j-1)) give H'=P'=0 by telescoping. Site energy flux sign J_j=-(p_j+p_(j+1))F(r_j)/2 follows by distributing half of adjacent strain energies. Initial p=a, r=0, even p and odd r by time reversal and global sign symmetry. r_j=d_j t+O(t³), d_j=a_(j+1)-a_j. Nonlinear-minus-linear p difference b(d_j³-d_(j-1)³)t⁴/4+O(t⁶), strain difference O(t⁵). Thus M138's t⁴ formula for M2 with bond-centered weights holds, including impulse b A²/4. Linear initial curvature from staggered Fourier identity equals (1+sum a_j a_(j+1)/sum a_j²)/2. Coordinate cut away from finite initial support; on periodic lattice long-time positional moments are cut-dependent. Matched pair controls with central a0, opposite signed velocities of equal magnitudes on paired sites, have exactly common P=a0 and H, independent of sign orientation; original three controls not equal-P. CDF normalized by initial energy and sampled at finite t only; author-reported differences exceed tested dt change, not rigorous error estimates or asymptotic soliton evidence. No independent repeat of full M138 twenty long runs; new experiment below is distinct.

## PA138.1 exact global current evolution
Define I(t)=sum_j J_j(t) and B(t)=H^-1 integral_0^t I(s)ds. B is displacement of energy centroid in pitch units on infinite chain when moments exist; on a periodic ring it is integrated circulating energy current divided by H, independent of coordinate cut (equals centroid change only with negligible cut flux). Differentiation and periodic telescoping:
  I'=-1/2 sum_j [(F_(j+1)-F_(j-1)) F_j + (p_(j+1)²-p_j²) U''(r_j)]
    =-1/2 sum_j (p_(j+1)²-p_j²) U''(r_j).
For harmonic bonds this is identically zero. With zero initial strain, I(0)=0: no net current for ANY initial velocity profile in harmonic homogeneous ring. For quartic bonds,
  I'=-(3b/2) sum_j (p_(j+1)²-p_j²) r_j²,
  B(t)=-(b/(8H)) sum_j (a_j+a_(j+1)) (a_(j+1)-a_j)³ t⁴+O(t⁶).
Even remainder follows odd I (time reversal with initial strain zero) and smooth finite ODE. No arithmetic, zeta, selected logarithmic frequencies or fit. The physical mechanism is nonlinear conversion of signed velocity-gradient correlations to net energy current. Neither mechanical momentum nor pointwise energy density specifies this correlation.

Explicit zero-momentum example: a_-4=a_4=-1, a_-1=-1, a_0=2, a_1=1, other entries zero, 128 or any sufficiently long ring centered at 0. P=0, H=4, symmetric squared velocities, zero strain. Sum (a_j+a_(j+1))d_j³=24, so B=-3b t⁴/4+O(t⁶). Reflected velocities give B=+3b t⁴/4+O(t⁶) with exactly same P,H, initial energy at every site, stiffness and mass. For all t their currents reverse by reflection of the mechanical state (reflect displacements as q_j -> -q_-j, or q_j -> q_-j with corresponding reversed r; even U makes both valid, and global sign negation preserves energy). Symmetric velocities give I=0 identically; time reversal does not produce a diode. Demonstrates energy direction can emerge from hidden signed preparation correlations without net mechanical momentum, even in a reciprocal medium. Does not establish directional bias of an unbiased ensemble or persistent net current.

Units: physical length unit ell for displacements; lattice pitch a; time unit sqrt(m/K); energy K ell²; physical bond power K ell² sqrt(K/m); physical energy centroid displacement a B. b is dimensionless coefficient calibrated by force curve K q + (K b/ell²)q³, not tuned to arithmetic. Physical discriminator: drive a long low-loss equal-mass spring chain to zero-strain prescribed velocity arrays above and their mirrors; verify net momentum zero by independent velocity measurements, measure kinetic and bond strain energy, record signed cut currents or centroid vs t. Independently calibrate force law, vary small times to estimate quartic onset; harmonic and reflection-symmetric controls should give zero net current. Damping, boundary reflections, imperfect zero strain and finite detector resolution limit comparison. No laboratory experiment, continuum or relativistic center-of-energy statement.

## Executed certificate
Local container Python NumPy/SciPy /tmp/pa138.py, OPENBLAS_NUM_THREADS=1, exit 0. Thirty final DOP853 integrations (five profiles, b=0,.5,1, two tolerances 1e-10 and 2e-13, 128 sites, seven sampling times .02,.04,.08,.16,.5,1,2). Earlier random seed 138 gave identical signs to power control and seed 139 gave its mirror; these were not independent pattern controls, replaced by explicitly selected seed 141 giving [-1,+1], with assertions that it is distinct from original and mirror. Not an unbiased random-ensemble test. All final assertions passed. Maximum centroid/current ledger discrepancy 1.7994564172063576e-12 (finite ring cut negligible numerically only), relative H drift 3.5821345889530676e-12, absolute P drift 2.220446049250313e-15, max two-tolerance B discrepancy 7.300895998874068e-13. b=1 example early B/t⁴=-.74973322,-.74893139,-.74570254,-.73245635 vs -.75, first relative discrepancy .0003557. Mirror opposite; B(2)=-.25550722995 and +.25550722995. Power profile early coefficient -.14207202993, B(2)=-.12001101826; random distinct profile coefficient +.14207202993, B(2)=+.08134894720; matching pointwise energies and P exactly up to roundoff. Symmetric and harmonic controls zero within tolerance. Finite t only, no rigorous integration bound or independent CI/lab replay.

Executed replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
N=128;x=np.arange(N)-N//2; rng=np.random.default_rng(141)
T=np.array([.02,.04,.08,.16,.5,1.,2.]); profiles={}
def setup(A,values,signs):
 a=np.zeros(N);i=N//2;a[i]=A;a[i-4]=a[i+4]=-A/2
 for j,(v,s) in enumerate(zip(values,signs),1):a[i+j]=s*v;a[i-j]=-s*v
 return a
profiles['example']=setup(2,[1],[1]);profiles['mirror']=profiles['example'][(-np.arange(N))%N];profiles['power']=setup(1,[(1+j)**-2 for j in (1,2)],[1,1]);profiles['random']=setup(1,[(1+j)**-2 for j in (1,2)],rng.choice([-1,1],2));profiles['symmetric']=setup(2,[],[])
assert np.array_equal(profiles["power"]**2,profiles["random"]**2) and not np.array_equal(profiles["power"],profiles["random"]) and not np.array_equal(profiles["power"],profiles["random"][(-np.arange(N))%N])
maxledger=maxdrift=maxP=maxref=0.;rows={}
for name,a in profiles.items():
 H=a@a/2;d=np.roll(a,-1)-a;an=np.roll(a,-1);S=np.sum((a+an)*d**3);c=-S/(8*H)
 assert abs(a.sum())<1e-15 and np.array_equal(a*a,(a*a)[(-np.arange(N))%N])
 for b in (0.,.5,1.):
  def rhs(t,y):
   r,p,z=y[:N],y[N:2*N],y[-1];F=r+b*r**3;J=-.5*np.dot(p+np.roll(p,-1),F)
   return np.r_[np.roll(p,-1)-p,F-np.roll(F,1),J/H]
  solutions=[]
  for tol in (1e-10,2e-13):
   s=solve_ivp(rhs,(0,2),np.r_[np.zeros(N),a,0.],method='DOP853',rtol=tol,atol=tol/100,t_eval=T,max_step=.05);assert s.success
   r,p,z=s.y[:N],s.y[N:2*N],s.y[-1];ek=p*p/2;ep=r*r/2+b*r**4/4
   M=(x@ek+(x+.5)@ep)/H;dr=np.max(abs((ek+ep).sum(0)/H-1));P=np.max(abs(p.sum(0)));ledger=np.max(abs(M-z));maxledger=max(maxledger,ledger);maxdrift=max(maxdrift,dr);maxP=max(maxP,P)
   assert dr<1e-9 and P<1e-12 and ledger<1e-10
   solutions.append(z)
  z=solutions[-1];ref=max(abs(solutions[0]-z));maxref=max(maxref,ref);assert ref<1e-10
  if b==0 or abs(c)<1e-14:assert max(abs(z))<1e-12
  else:assert abs(z[0]/(b*c*T[0]**4)-1)<.005
  rows[name,b]=z;print(name,b,'c',b*c,'early',z[:4]/T[:4]**4,'at 2',z[-1])
for b in (0.,.5,1.):assert max(abs(rows['example',b]+rows['mirror',b]))<1e-12
print('max ledger, energy drift, momentum, refinement',maxledger,maxdrift,maxP,maxref)
~~~

RESUME HERE: Manager may integrate scoped M138 audit and PA138.1 as a warning: neither energy profile nor total momentum defines a physical cone direction, even with independently specified nonlinear dynamics. Next audit distinguish persistent coherent carriers from net current, and test whether nonlinear scattering of independent packets retains or erases preparation-dependent signed current. Do not equate net transport with a logarithmic clock, prime statistics or a soliton. Conventional dynamics, no fundamental RH law or broad decisive falsification; no user notification. Preserve all prior files, schedules, gates and workflows. No old queue or registry edits under redirected scope.
