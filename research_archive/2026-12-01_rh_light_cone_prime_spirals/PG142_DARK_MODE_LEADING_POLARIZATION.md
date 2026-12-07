# P-G142 — Leading threshold dark-mode polarization and material-control correction
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped analytic asymptotic and local finite experiment); P1/G1 OPEN. Manager handoff, not notification-worthy fundamental discovery.

Preflight: read live AGENTS, leading RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL, PRIME_GEOMETRY opening, BOARD tail M142, exact PG141 c254a1913b86159de2fc801b1b3b2842b934e642, PG137 91412a69701534502d83469309b6241726561785, PG131 3a708ee483ec7625720390c6a6b4f36915a08e7b and PG126 d671295285df8b6fef0548ee690c17c4624b1086. CI summary PASS run 47861186821 at 1364183, 2026-12-07 16:23:57Z, predates this note. Full original transcripts, exhaustive archive and latest CI for this result not recovered. Separate user-directed lane; no old gates/queue/workflow edits.

## Explicit asymptotic, not a new finite-radius certificate

Use N=3,m=2, omega=1, native dimensionless scalar mass M=1 and constant lambda>0 on the existing PG137 subcritical stationary branch. Let alpha=m-1/2=3/2, f=C r^-3+o(r^-3), C>0, v=f_x, x=log r; a_bg,b=a_bg,x=O(r^-8), w=v/sin f=-N+z, z,z_x=O(r^-8). These are PG137 results, not re-proven existence this session. Integration of (log tan(f/2))_x=-N+z and Taylor expansion sharpen f=C r^-3(1+O(r^-6)), v=-N C r^-3(1+O(r^-6)); (v cot f)_x=O(r^-6).

Use physical tangent displacements g,j and scalar h in PG126/131. For clarity work in unrotated normalized y=sqrt(r)(g,j,h), with tangent vacuum potential -I+[(N²+m²-1/4)I+2Nm offdiag(1)]/r². This is orthogonally equivalent to the rotated form. Let A,B,Ccan denote PG131 canonical matrices (C without subscript below is profile amplitude). E=A^-1(B^T-B-A_x), D=A^-1(Ccan-B_x), normalized P=E/r, L=(D-E/2-I/4)/r². Write L=Lvac+Lpert. Use exact stationary ODE to avoid differentiating an uncontrolled asymptotic remainder.

Direct substitution of PG131 matrices:
* tangent self P_tt=O(r^-9), Lpert_tt=O(r^-8): A_tt-I and A_tt,x are O(r^-8); B11=N+O(r^-6), B11,x=O(r^-6), other B_tt entries O(r^-8); angular Ccan entries differ from vacuum by O(r^-6) except the common -r²e mass term, which cancels against A after division up to O(r^-6) in D. This proves the stated bounds without assuming the conservative r^-2 bound is sharp.
* E_gh=2e v/A_gg, E_jh=0. D_gh=2e(v_x-2bv-N² sin f cos f)/A_gg. With k=lambda N²/r² and A_gg=e+k sin² f, the bracket equals k[2 sin² f v - sin f cos f v² - sin² f(2bv+N² sin f cos f)]/A_gg = O(r^-11). D_jh=-2Nm sin f exactly. Here e=exp(-2a_bg).
* Thus P_th=O(r^-4), but its multiplication by the scaled scalar derivative (r y_h') gives an extra inverse radius; L_th=O(r^-5). The PG141 r^-4 coefficient majorant for the pair can be sharpened asymptotically to r^-5. L_hh native =2e(v²+N² sin² f)/r², apart from vacuum, hence r^8 Lpert_hh ->4N² C². P_ht=O(r^-4), L_ht=O(r^-5). These are eventual asymptotic bounds, not numerical uniform constants at a prescribed R.

Take the PG131 normalized no-tangent-wave dark solution. Its scalar pair has y_h=r^-alpha[1+O(r^-5)], r y_h'=-alpha r^-alpha+O(r^-alpha-5) native, or corresponding O(r^-2) relative corrections with a positive O(r^-4) scalar pin. Since the pin is quadratic about the stationary background, these latter controls are actual Hessians of the modified action on that same background. The forcing of tangent equations from the scalar is therefore
 S_th = 2Nm C (1,-1)^T r^(-alpha-5) + O(r^(-alpha-7)).
Indeed the g entry is (D_gh y_h+E_gh(r y_h'-y_h/2))/r², with alpha+1/2=m; the j entry is D_jh y_h/r². The native remainder is smaller, but the displayed error covers both native and pins.

PG131 initially gives (y_t,y_t')=O(r^-alpha-3); multiplying by the improved self coefficients makes tangent self forcing O(r^-alpha-11). Let Y0=2Nm C (1,-1)^T r^(-alpha-5). Its vacuum operator (d²/dr²+I-angular/r²) Y0 equals Y0+O(r^-alpha-7). The difference y_t-Y0 has no free tangent wave at infinity; by the bounded backward vacuum Green kernel from PG131 its source is O(r^-alpha-7), so both the difference and its radial derivative are O(r^-alpha-6). Thus
 **r² g/(f h) -> 2Nm = 12; r² j/(f h) -> -2Nm = -12.**
The leading polarization is the antisymmetric low-angular-order channel, not an arbitrary rotating spiral. This sharpens the conservative PG131 inverse-cube upper bound for |tangent|/|scalar| to leading inverse-fifth power for N3. It is a relation of displacement ratios, not traction ratios (canonical B u cannot be omitted). No tuning to C is required: measure f at the same radius and the scalar amplitude cancels. In physical units replace r by R_phys/ell, and drive at calibrated gap c/ell. The angular orders and background winding are imposed physical model inputs, not emergent primes. A future improved PG141 cutoff estimate can use the r^-5 cross forcing and r^-8 self potential; this does not itself give a certified matching radius or global nontrapping.

## Important scope correction to variable-screening controls

PG141 and this session's first run used variable background mass M(r) with the constant-mass PG131 threshold Hessian plus a scalar pin. This combination is a prescribed coefficient diagnostic, not the unforced Hessian of the same variable-screening stationary action. In a genuine variable-M action the scalar threshold diagonal acquires M(r)-1 in the normalized radial equation: Ccan_hh must include r²(M(r)-1). For the power screening used in that run the extra term is asymptotic .25/r, outside PG141's scalar r^-4 majorant. For the randomized screening it is asymptotic d/r² (d the nonzero random coefficient), changing the vacuum indicial order from m to sqrt(m²+d) when positive. The constant-mass theorem and pin-only controls are unaffected. Do not claim full variable-screening physical validation from the first run or the analogous PG141 control. This is a correction of model scope, not a broad falsification of RH-as-physics. Preserve original records; manager should review earlier control interpretation.

## Executed experiments

Local container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, /tmp/pg142.py and /tmp/pg142_consistent.py, exit 0 both. N=3,m=2,lambda=.7, x from -7 to log(160), stationary tol 1e-9. Initial 3 BVPs use native M=1, power M=1+.25/sqrt(1+r²), random M=exp(c0 exp(-r²/16)+d0/(1+r²)); c0=-.2388549671722881,d0=-.19625442876385413 from seed 142. The first two non-native wave computations have the scope issue above. Re-executed all 3 BVPs and wave tests with M=1 in the background for each, changing only the scalar Hessian pin; this second run is the physically consistent comparison, as in PG126. Two backward normalized ODE trajectories per background with L=128,152 and tolerances 2e-11,2e-12, 5 common radii 12,24,36,48,64. Total six BVP calls, 12 wave trajectories, 60 ratio measurements; repeated constant-mass BVPs are identical deterministic re-solves, not six independent physical systems. All programmed assertions passed. Fine L152 measured (g,j)/(12 f h) at r48:
native (.98039122,-.98038982)
power pin (.98045754,-.98038856)
random pin (.98047464,-.98038827).
At r12 the native value is (.77700474,-.77374173); at r36 (.96514979,-.96514229); at r64 (.98489253,-.98489227). Max deviation from limiting signed ratio at r48 <.01962, finite cutoff+tolerance change <.000360 there; at r64 change rises to .001767, so the apparent convergence is not an infinite-wall certificate. At r48 pure scalar forcing (D_th-alpha P_th/r)/(12 f/r²) agrees with (1,-1) within 1.5e-7. Native sampled r^8 ||Lpert_tt||_2 at r=12,24,36,48,64: 280852.5,286727.7,285338.3,284776.8,284448.8. These are observed, not validated enclosures. Controls replicate polarization rather than supply an arithmetic discriminator. No independent replay or lab measurements. Chosen material constants, finite-wall asymptotic Robin data and cutoff seed; no claim of global minimizer from finite BVP. A truly variable screening mass requires a different asymptotic experiment, not just another fixed-mass sweep.

## Reproduction
Use PG137 stationary equations and PG131 mats exactly. Executed changes: solve on grid linspace(-7,log(160),1200) with Robin [v_left-N(f_left-pi),b_left,v_right+N sin(f_right),b_right+8 a_right]. Initialization as PG137, lam=.7, tol=1e-9,max_nodes=45000. No clipping exponential. For the consistent run use M=1 for every background. For the first diagnostic use M profiles listed above. PG131 mats use .12*r²*(1+r²/4)^-2 scalar diagonal pin for power control, multiplied by exp(c0 sin x+d0 cos(2x)) for random. Set arrays complex-compatible for differentiation. The following wrapper specifies identical operations used in the executions (compact wrapper not independently rerun).
~~~python
import numpy as np
from scipy.integrate import solve_ivp
N=3;m=2;alpha=1.5
O=np.array([[1,1,0],[1,-1,0],[0,0,np.sqrt(2)]])/np.sqrt(2)
nu=np.array([N+m,N-m,m])
def coeff(r,sol,kind,bgkind):
 x=np.log(r);Y=sol.sol(x);A,B,C=mats(x,Y,kind)
 step=1e-25
 Ah,Bh,_=mats(x+1j*step,Y+1j*step*fun(x,Y,bgkind),kind)
 I=np.diag(1/np.diag(A))
 E=I@(B.T-B-Ah.imag/step);D=I@(C-Bh.imag/step)
 return E/r,(D-E/2-np.eye(3)/4)/r**2
def dark(sol,kind,bgkind,L,tol):
 def rhs(r,Y):
  y,yp=Y[:3],Y[3:]
  P,D=coeff(r,sol,kind,bgkind)
  return np.r_[yp,P@yp+D@y]
 y=np.array([0.,0.,L**(-alpha)]);yp=-alpha/L*y
 z=solve_ivp(rhs,(L,12),np.r_[y,yp],rtol=tol,atol=tol*1e-6,method='DOP853',max_step=.25,dense_output=True)
 assert z.success
 return z
for consistent in [False,True]:
 for kind in ['native','power','random']:
  bgkind='native' if consistent else kind
  sol=solve(bgkind)
  z1=dark(sol,kind,bgkind,128,2e-11)
  z2=dark(sol,kind,bgkind,152,2e-12)
  for r in [12,24,36,48,64]:
   f,v,a,b=sol.sol(np.log(r));y=z2.sol(r);y1=z1.sol(r)
   sc=2*N*m*f/r**2
   q=y[:2]/(y[2]*sc);q1=y1[:2]/(y1[2]*sc)
   P,D=coeff(r,sol,kind,bgkind)
   vac=O@np.diag((nu**2-.25)/r**2-np.array([1,1,0]))@O.T
   src=(D[:2,2]-alpha/r*P[:2,2])/sc
   selfnorm=np.linalg.norm((D-vac)[:2,:2],2)*r**8
   print(kind,r,q,np.linalg.norm(q-q1),src,selfnorm)
   if r==48:assert np.max(np.abs(q-[1,-1]))<.05 and np.linalg.norm(q-q1)<.015
~~~

RESUME HERE: manager audit the polarization derivation and variable-M control correction. Use improved source envelopes to reduce dark-mode error at a common interface; still need numerical continuum background enclosures, core propagation and matching certification. No fundamental arithmetic spectrum, RH discovery, or user notification. Preserve protected files, prior evidence and schedule.
