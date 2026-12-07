# P-G143 — Asymptotic boundary seed improves dark-mode cutoff error
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped asymptotic derivation and finite experiment. P1/G1 OPEN. Prime Geometry manager handoff, no notification-worthy fundamental discovery.

Preflight: live AGENTS, leading RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL, PRIME_GEOMETRY opening, BOARD tail M143, exact PG142 96ef798747ca9413e30734a455c3c4fed2512f78, PG141 c254a1913b86159de2fc801b1b3b2842b934e642, PG131 3a708ee483ec7625720390c6a6b4f36915a08e7b and PG137 91412a69701534502d83469309b6241726561785. Latest CI summary PASS at 18444c5, run 47873939957 2026-12-07 17:26:23Z, predates this note. Full original conversations, unrelated archive and registry not recovered. User-directed independent lane, no old queue/gate/workflow edits.

## Conditional asymptotics and boundary error
Take N=3, m=1 or 2, scalar mass M=1, subcritical stationary branch, constant stiffness lambda, threshold omega=1. Assume PG137's actual infinite background estimates f=C r^-3(1+O(r^-6)), v=f_x=-3 C r^-3(1+O(r^-6)), a_bg,b=O(r^-8), w+N and its x derivative O(r^-8). C>0. Consider native Hessian or add positive scalar quadratic pin V(r)=.12(1+r²/4)^-4, optionally multiplied by exp(c exp(-r²/16)+d/(1+r²)). The pin is about the stationary background and does not change its first variation; normalized scalar Hessian changes by V(r). Write V=V0 r^-8+O(r^-10), V0=0 or .12*256. These are independent comparison materials, not prime-labelled spectra.

Use PG131 normalized unrotated y=sqrt(r)(g,j,h), E=A^-1(B^T-B-A_x), D=A^-1(Ccan-B_x), P=E/r, L=(D-E/2-I/4)/r². Let a=m-.5, k=a+5, nu=N-m, e_-=(1,-1)^T. The vacuum tangent operator is d²/dr²+I-angular/r², with e_- eigenvalue nu²-.25 of angular matrix. Scalar operator d²/dr²-a(a+1)/r². PG142 coefficient bounds P_tt=O(r^-9), Lpert_tt=O(r^-8), P_th=O(r^-4), L_th=O(r^-5), P_ht=O(r^-4), L_ht=O(r^-5); E_gh=2 exp(-2a_bg)v/A_gg, E_jh=0; D_gh=O(r^-11), D_jh=-2Nm sin f. The same direct formulas hold for m=1; the proof uses only fixed positive m and 0<m<N. Scalar perturbation L_hh=(4N² C²+V0)r^-8+O(r^-10), P_hh=0.

The PG141 contraction applies eventually (native or fast pin s=8), with seed h_y=r^-a. PG142 bootstrap yields y_t=2Nm C e_- r^-k+O(r^-k-1), y_t'=O(r^-k-1). To spell out the bootstrap: initial y_t,y_t'=O(r^-a-3); scalar row then gives y_h=r^-a[1+O(r^-5)] and similarly scaled derivative. Tangent forcing leading 2Nm C e_- r^-k with residual O(r^-k-2) after subtracting the vacuum operator on the leading particular solution, yielding error and its derivative O(r^-k-1) by bounded backward Green kernel; no free tangent waves. Now scalar source is (4N² C²+V0)r^-a-8+O(r^-a-10), because P_ht*y_t' and L_ht*y_t are each O(r^-a-10). Subtract the exact scalar particular solution H r^-a-6, H=(4N² C²+V0)/(6(2a+7)). The scalar backward kernel gives
y_h=r^-a+H r^-a-6+O(r^-a-8), r y_h'=-a r^-a-(a+6)H r^-a-6+O(r^-a-8).
Thus the tangent source is 2Nm C e_- r^-k+O(r^-k-6), using the explicit E,D formulas, f,v corrections O(r^-6) relative, scaled scalar derivative expansion, and smaller tangent self terms.

Define B1=nu²-.25-k(k+1), B2=B1[nu²-.25-(k+2)(k+3)]. Vacuum tangent operator applied to 2Nm C e_- (r^-k+B1 r^-k-2+B2 r^-k-4) gives exactly the leading source plus O(r^-k-6): terms at powers k+2 and k+4 cancel algebraically. Subtract and integrate using bounded backward vacuum kernel. Then y_t differs from this three-term particular expression by O(r^-k-5), and the radial derivative differs from its derivative by the same O(r^-k-5). In particular the measurable displacement ratios satisfy
r²(g,-j)/(2Nm f h) = (1+B1/r²+B2/r^4)(1,1)+O(r^-5).
For m=2, B1=-48, B2=3840; for m=1, B1=-32, B2=1920. The ratio cancels C and scalar amplitude. In physical units r=R_phys/ell, omega=c/ell; measure f and h and both tangent components at that radius. These are angular wave corrections, not arithmetic constants.

Cutoff improvement: impose the above three-term tangent polynomial and two-term scalar polynomial and their derivatives at L, solve the exact variable-coefficient ODE inward. Terminal pair errors in the PG141 weak weights are O(L^-10) tangent and O(L^-8) scalar, versus O(L^-5) and O(L^-6) using vacuum scalar-only seed. For r<=L the homogeneous vacuum tangent backward propagator is bounded by exp(max(nu_t²-.25)/R), and weighted r^a<=L^a. The scalar homogeneous solution is a linear combination of r^-a and r^(a+1); its weighted pair norm for r<=L is bounded by a fixed constant times the weighted terminal pair norm (solve two-by-two system at L; growing branch contributes (r/L)^(2a+1)<=1). Variation of constants on [R,L] and the PG141 weak resolvent bound (I-Gweak)^-1 therefore give O(L^-8) corrected cutoff error in the pair norm for fixed sufficiently large R, when exact C is used. This is a conditional asymptotic estimate, not an explicit certified fixed-R numerical constant. A finite-wall estimate of C introduces extra seed error. No conclusion on global matching or interior separation.

## Executed experiment
Local container Python SciPy/NumPy, OPENBLAS_NUM_THREADS=1, /tmp/pg143.py, exit 0. One native stationary BVP N3 lambda=.7 on x in [-7,log(200)], tol 1e-10, 10755 nodes. Approximate C=f(160)*160³=100.84690229080053. Two angular orders, native, fast power and randomized fast power pins (seed143 c=-.04333992012264137,d=.23839605025417654); same background, physically consistent Hessians. 48 backward trajectories: for each of six combinations two reference L180 trajectories, plus vacuum and corrected seeds at L32,48,64. Four polarization measurements per combination and three cutoff comparisons, fixed R24. All assertions passed. Maximum reference tolerance change 3.4e-15; comparison is to a finite corrected reference, not infinite truth. At r48 native m1 ratios (.98646194,.98645841), prediction .9864728009259259; m2 (.97985612,.97985472), prediction .9798900462962963. At r>=36 max absolute ratio discrepancy <.000190. At L32 native m1 weak trace error to reference 4.2160181e-5 ->2.0954923e-7; m2 4.4342670e-5 ->3.4655831e-7. At L64 native m1 6.9577921e-7 ->7.1707226e-10; m2 5.4818972e-7 ->1.1719306e-9. Across controls and Ls error reduction factors approximately 127.94 to 970.31. Controls reproduce geometry; randomized pin is deliberately weak on outer tail, not a strong discriminator. Selected material and boundary parameters, finite-wall C, no continuum enclosure, interval propagation, independent replay or lab validation. No measured physical values input, no fitted arithmetic amplitudes. No RH physical discovery.

## Reproduction
Use stationary equations and initialization from PG137 with the constant-M native profile and Robin conditions as there; PG131 mats with threshold frequency 1, N=3 and variable m, complex-compatible arrays, replace pin diagonal increment with r² V(r) as above. The following is the compact replay of the actual executed driver; reformatted driver not independently rerun. Use PG142 complex-step normalized coefficient algorithm exactly, with mats(x,Y,m,kind) and stationary fun(x,Y), no clipping. In the experiment x grid linspace(-7,log(200),1200), tol=1e-10,max_nodes=50000. Let sol be the stationary solve, coeff(r,m,kind) return P,L including vacuum, not perturbation only.
~~~python
import numpy as np
from scipy.integrate import solve_ivp
N=3; C=sol.sol(np.log(160))[0]*160**3
c,d=np.random.default_rng(143).uniform(-.25,.25,2)
# in mats: V=.12*(1+r2/4)**-4, multiply by exp(c*exp(-r2/16)+d/(1+r2)) for random
def seed(L,m,kind,order):
 a=m-.5;k=a+5;nu=N-m;B=nu**2-.25-k*(k+1);D=B*(nu**2-.25-(k+2)*(k+3));e=np.array([1.,-1.])
 y=np.zeros(3);yp=np.zeros(3);y[2]=L**(-a);yp[2]=-a*L**(-a-1)
 if order:
  for j,b in enumerate([1.,B,D][:order]):
   y[:2]+=2*N*m*C*b*L**(-k-2*j)*e
   yp[:2]-=2*N*m*C*b*(k+2*j)*L**(-k-2*j-1)*e
  H=(4*N*N*C*C+(0 if kind=='native' else .12*256))/(6*(2*a+7))
  y[2]+=H*L**(-a-6);yp[2]-=(a+6)*H*L**(-a-7)
 return np.r_[y,yp]
def dark(L,m,kind,order,tol=2e-12):
 def rhs(r,Y):
  P,Q=coeff(r,m,kind);return np.r_[Y[3:],P@Y[3:]+Q@Y[:3]]
 z=solve_ivp(rhs,(L,12.),seed(L,m,kind,order),rtol=tol,atol=tol*1e-7,method='DOP853',max_step=.4,dense_output=True)
 assert z.success
 return z
def trace(z,r,m):
 y=z.sol(r);return r**(m-.5)*np.r_[y[:3],y[3:5],r*y[5]]
for m in (1,2):
 a=m-.5;k=a+5;nu=N-m;B=nu**2-.25-k*(k+1);D=B*(nu**2-.25-(k+2)*(k+3))
 for kind in ('native','power','random'):
  ref=dark(180,m,kind,3,5e-13);replay=dark(180,m,kind,3,2e-12)
  dif=np.linalg.norm(trace(ref,24,m)-trace(replay,24,m));assert dif<1e-9
  for r in (24.,36.,48.,64.):
   y=ref.sol(r);f=sol.sol(np.log(r))[0];q=y[:2]/(y[2]*2*N*m*f/r**2)*np.array([1,-1]);pred=1+B/r**2+D/r**4
   print('ratio',m,kind,r,q,pred)
   if r>=36:assert np.max(abs(q-pred))<.001
  for L in (32.,48.,64.):
   z0=dark(L,m,kind,0);z1=dark(L,m,kind,3)
   e0=np.linalg.norm(trace(z0,24,m)-trace(ref,24,m));e1=np.linalg.norm(trace(z1,24,m)-trace(ref,24,m))
   print('cutoff',m,kind,L,e0,e1,e0/max(e1,1e-30));assert e1<e0/4
~~~
RESUME HERE: manager audit the corrected cutoff exponents and angular coefficients; next obtain explicit coefficient and C error bounds from actual infinite stationary background, not more finite radius sweeps. Use improved terminal condition for common interface matching. No independent validation or arithmetic specificity. No user notification; no schedule changes.
