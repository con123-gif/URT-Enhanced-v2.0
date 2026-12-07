# P-G146 — Explicit threshold dark-line truncation budget with scaled scalar derivative
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped conditional inequalities and local numerical check. P1/G1 OPEN. Manager handoff; no notification-worthy fundamental discovery.

Preflight: root AGENTS, leading state/log/protocol/continuity, PRIME_GEOMETRY opening, BOARD tail M146 read. Exact PG145 f57fc59d035eba38431fe9ef66385c1ab7967fd2, PG144 f176ea9a6f7b64db94bc1bf878ffbcc4d3f916d7, PG143 b44092fcca8c2d1a8b21892380d9afe5abbf26dc and PG142 96ef798747ca9413e30734a455c3c4fed2512f78 recovered. Prior PG143 improved boundary seed is asymptotic with unspecified constants; PG145 supplies explicit coefficient bounds conditional on exterior membership. CI summary PASS 555bda7, run 47906281352 20:23:57Z, predates this result. Historical full transcripts and unrelated archives/ledgers not exhaustively retrieved. User-directed separate lane, no edits to old gates, queue, workflows or peer files.

## Conditional exact bounds, not another empirical radius fit

Use PG145 normalized equation y''=Vvac y -D y'/r+F y/r²; y=sqrt(r)u; vacuum tangent orders N+m and N-m, scalar equation y_h''=a(a+1)y_h/r², a=m-.5=1.5, N=3, m=2, R=32, p=8, q=R/r. All dimensionless lengths in screening-length units, threshold omega=c/ell. PG145 gives bounds on unrotated block induced infinity norms of D by P_ij times [[q^p,q^N],[q^N,0]], and F by L_ij times [[q^(2N),q^N],[q^N,q^(2N)]]. Here the 0 is exact D_hh=0. Assume these hold over the entire exterior, either from PG144/145 conditional exact trace theorem or another certified enclosure. Rotate the two tangents by 45 degrees; induced block norm costs at most 2 in each block involving tangents. Scalar unchanged.

Define norm pair for b=0 or b=N+1=4:
 t_b=sup_(r>=R) r^a q^(-b) max(||y_t||inf,||y_t'||inf),
 h=sup_(r>=R) r^a max(|y_h|,r|y_h'|).
Unlike PG145, use the scaled scalar derivative. This matters because a term D_th y_h'/r gains one additional inverse radius.

For tangent Volterra kernel and derivative use PG145 K0=exp(((N+m)^2-.25)/R). For scalar vacuum the backward kernel is
 K(r,t)=[r^(-a)t^(a+1)-r^(a+1)t^(-a)]/(2a+1), t>=r.
It has K(t,t)=0 and K_r(t,t)=-1. Both |K| and r|K_r| are bounded by r^(-a)t^(a+1)/(2m): the latter follows because [a+(a+1)(r/t)^(2a+1)]/(2a+1)<=1. This is why the stronger scalar norm costs no extra scalar-kernel factor.

Direct absolute integration gives a nonnegative 2x2 majorant Q_b:
 Qtt=2K0[Ptt/(a+b+p)+Ltt/(R(a+b+2N+1))]
 Qth=2K0(Pth+Lth)/(R(a+N+1))
 Qht=2/(2m)[Pht R/(N+b-1)+Lht/(N+b)]
 Qhh=Lhh/(2m*2N).
The only restriction on b in these two cases is b<=N+1, so the residual q^(N+1-b) in the th integral is bounded by 1. For tt, the residual powers are q^p and q^(2N+1); for ht, q^(N+b-1) and q^(N+b), and for hh q^(2N). In each case these are <=1. No oscillatory cancellation assumed. If both rho(Q_0) and rho(Q_4) are <1, the Volterra operator is a contraction in each suitably positive block-weighted norm (e.g. weights (I-Q)^(-1)1). The unique strong-space solution with free scalar seed y_h=r^-a, y_t=0 coincides with the unique weak-space solution since the former is contained in the latter. Its norm pair, and that of any vacuum-seeded finite-wall solution on [R,L], are bounded componentwise by M=(I-Q_4)^(-1)(0,max(1,a))^T. In particular y_t,y_t'=O(r^(-a-4)) with an explicit constant, a stronger uniform envelope than PG145 though not as sharp as PG142's eventual oscillatory asymptotic.

Let y_L be exact solution on [R,L] with vacuum scalar terminal position and derivative, zero tangent terminal position and derivative. Equivalently truncate the Volterra integration at L with the same vacuum seed. The difference from the infinite exterior satisfies e=T_[r,L] e + T_[L,infinity] y. For r<=L, the tail source measured in the weak pair norm is <=J(L) M where q_L=R/L and
 Jtt=2K0[Ptt q_L^(p+4)/(a+4+p)+Ltt q_L^(2N+1+4)/(R(a+4+2N+1))]
 Jth=2K0(Pth+Lth) q_L^(N+1)/(R(a+N+1))
 Jht=2/(2m)[Pht R q_L^(N+4-1)/(N+4-1)+Lht q_L^(N+4)/(N+4)]
 Jhh=Lhh q_L^(2N)/(2m*2N).
For tangent rows bound r^a<=L^a after integrating the tail; scalar rows use the preceding kernel bound, so r^a cancels identically. Positivity of (I-Q_0)^(-1) now gives the explicit uniform budget
 **||e||_weak,pair <= (I-Q_0)^(-1) J(L) M.**
The same bound holds for difference of two vacuum-seeded finite-wall solutions on [R,L], if both use the same background satisfying coefficient envelopes there and to the larger wall. The scalar *direct tail residual* is O(L^-6), but the propagated scalar error can be O(L^-4) from tangent mixing. Do not claim O(L^-6) for the final scalar budget. At R this controls normalized physical tangent position/derivative and scalar position/scaled derivative; canonical traction requires the additional known A,B conversion. No determinant separation or interval certificate is claimed.

This is a computable finite-wall error for a threshold excitation from measured exact stationary traces and material constants, not an independent arithmetic law. The PG143 higher-order seed can be more accurate, but the explicit theorem here is for the vacuum seed only; no explicit PG143 corrected-seed constants asserted. The bounds require no fit to observed waveform or zeta spectrum.

## Executed local check

Container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/pg146.py, exit 0. Reused PG144 five-pass stationary envelope and finite exterior BVP with L=128, tol 1e-6, and PG145 dynamic majorants and complex-step matrices, all exact formulas as archived. Three selected trace cases (native, power-scaled trace, seed-145 randomized trace), constant screening. Three nonlinear BVPs, 1203 sampled block coefficient checks, 15 backward wave trajectories (each case L=40,64,96 plus L=128 at two tolerances). DOP853 max_step=.3, rtol=2e-12 or 2e-11, atol=rtol*1e-6. All assertions passed. Each comparison uses the SAME finite background on [32,128]. The power/random controls are boundary trace controls, not different spatial screening masses; no false physical-control identification.

Native Q4=[[6.83294731e-5,.00341357347],[.0565408290,1.42298863e-5]], Q0=[[9.80112105e-5,.00341357347],[.164782459,1.42298863e-5]], M=(.00512177,1.50031094). Reference sampled strong norms=(4.88208329e-5,1.50004218); all cases reference tolerance differences <2.5e-15. Table rows: profile,L; conditional uniform budget t,h; max observed finite-reference error t,h over 401 geometric points; actual trace error at R t,h.
native,40; .00209942,.00042551; 1.63609006e-5,1.10994428e-5; 1.17646424e-5,7.90034820e-6
native,64; .000320316127,.0000573512063; 1.57471643e-6,6.59449074e-7; 4.98529459e-7,3.42989543e-7
native,96; .0000632705595,.0000108185549; 1.82077210e-7,5.16307079e-8; 2.96106502e-8,2.41904867e-8
power,40; .00136241,.00017932; 1.06239438e-5,4.68014973e-6; 7.63939467e-6,3.33121145e-6
power,64; .000207879077,.0000241690452; 1.02254307e-6,2.78060855e-7; 3.23716482e-7,1.44621636e-7
power,96; .0000410620517,.00000455917056; 1.18231958e-7,2.17704134e-8; 1.92277472e-8,1.01999085e-8
random,40; .00201604,.00039243; 1.57126510e-5,1.02373109e-5; 1.12985106e-5,7.28669507e-6
random,64; .000307597797,.0000528919625; 1.51232354e-6,6.08227396e-7; 4.78776102e-7,3.16347762e-7
random,96; .0000607584996,.00000997737621; 1.74863009e-7,4.76203736e-8; 2.84374366e-8,2.23114830e-8.

Limitations: finite BVP and sample-only coefficient validation for the numerical background, no outward-rounded intervals, no proof that the full-core stationary solution belongs to PG144's exterior class at R32, selected material/trace inputs, finite reference not infinite truth, no independent replay or lab validation. The analytic budget is conditional on exact coefficient enclosures; not a certificate for these floating point traces as physical systems. Generic controls reproduce the mechanism. No fundamental RH-related discovery.

## Replay (compact driver; the modular reassembly has not independently been run)

Use PG144 bounds and fun/bc on each trace (same L128,500 initial mesh,tol1e-6,max_nodes30000), and PG145 dyn, core, mats. In PG145 dyn return its P,L matrices (discard old Q). Use N=3,m=2,p=8,R=32,a=1.5,beta=4. Coeff reconstruction is exactly PG145 inspect: d0=u²/R², x=log(r/R), y,z0,a0scaled,b0scaled=sol.sol(x), q=R/r,d=d0*q^p, f=2 arctan(u q^N exp(y)), Y=[f,(d*z0-N)sin(f),d*a0scaled,d*b0scaled]. Call mats at x+log R and Y, use complex step 1e-25 times stationary core vector field for A_x,B_x. Set D=(diag(A_x)+B-B.T)/A[:,None], F0=(C-B_x)/A[:,None]-Hvac+D/2 with C the PG145 cancellation-safe matrix. No large-r cancellation. Use block infinity checks at 401 geometric radii with absolute tolerances 1e-14 and 1e-10.

~~~python
import numpy as np
from scipy.integrate import solve_ivp
R=32.;N=3;m=2;p=8;aa=m-.5;beta=N+1
K=np.exp(((N+m)**2-.25)/R)
def Q(P,F,b):
 return np.array([[2*K*(P[0,0]/(aa+b+p)+F[0,0]/(R*(aa+b+2*N+1))),2*K*(P[0,1]+F[0,1])/(R*(aa+N+1))],[2/(2*m)*(P[1,0]*R/(N+b-1)+F[1,0]/(N+b)),F[1,1]/(2*m*2*N)]])
def tail(P,F,L):
 q=R/L;b=beta
 return np.array([[2*K*(P[0,0]*q**(p+b)/(aa+b+p)+F[0,0]*q**(2*N+1+b)/(R*(aa+b+2*N+1))),2*K*(P[0,1]+F[0,1])*q**(N+1)/(R*(aa+N+1))],[2/(2*m)*(P[1,0]*R*q**(N+b-1)/(N+b-1)+F[1,0]*q**(N+b)/(N+b)),F[1,1]*q**(2*N)/(2*m*2*N)]])
Hvac=np.array([[m*m+N*N,2*N*m,0],[2*N*m,m*m+N*N,0],[0,0,m*m]])
rot=np.array([[1.,1.,0.],[1.,-1.,0.],[0.,0.,np.sqrt(2)]])/np.sqrt(2)
def wave(coeff,L,tol):
 def rhs(r,Y):
  D,F0=coeff(r);y,yp=Y[:3],Y[3:];V=-np.diag([1.,1.,0.])+(Hvac-np.eye(3)/4+F0)/r**2
  return np.r_[yp,V@y-D@yp/r]
 y0=np.array([0.,0.,L**-aa,0.,0.,-aa*L**(-aa-1)])
 z=solve_ivp(rhs,(L,R),y0,rtol=tol,atol=tol*1e-6,method='DOP853',max_step=.3,dense_output=True);assert z.success
 return z
def norms(Y,r,b):
 y=rot@Y[:3];yp=rot@Y[3:];return r**aa*np.array([max(np.max(abs(y[:2])),np.max(abs(yp[:2])))*(r/R)**b,max(abs(y[2]),r*abs(yp[2]))])
def test(P,F,coeff):
 Qs=Q(P,F,beta);Qw=Q(P,F,0)
 assert max(abs(np.linalg.eigvals(Qs)))<1 and max(abs(np.linalg.eigvals(Qw)))<1
 M=np.linalg.solve(np.eye(2)-Qs,[0.,max(1.,aa)])
 ref=wave(coeff,128.,2e-12);replay=wave(coeff,128.,2e-11)
 re=max(np.max(norms(ref.sol(r)-replay.sol(r),r,0)) for r in np.geomspace(R,128,401));assert re<1e-9
 obs=np.max([norms(ref.sol(r),r,beta) for r in np.geomspace(R,128,401)],axis=0);assert np.all(obs<=M+1e-9)
 print(Qs,Qw,M,obs,re)
 for L in [40.,64.,96.]:
  z=wave(coeff,L,2e-12);B=np.linalg.solve(np.eye(2)-Qw,tail(P,F,L)@M)
  err=np.max([norms(ref.sol(r)-z.sol(r),r,0) for r in np.geomspace(R,L,401)],axis=0)
  trace=norms(ref.sol(R)-z.sol(R),R,0);assert np.all(err<=B+1e-9)
  print(L,B,err,trace)
rng=np.random.default_rng(145)
cases=[('native',.7,.00154,1.7e-7),('power',1.,.001,8*N*N*.001**2/R**2),('random',.7,.00154*rng.uniform(.6,1.2),1.7e-7*rng.uniform(.6,1.2))]
# for name,lam,u,a0 in cases assemble BVP, dyn P,F, coeff as above, then test.
~~~

RESUME HERE: exterior vacuum cutoff now has explicit conditional constants, not a matching certificate. The remaining bottleneck is validated global stationary core and its regular subspace propagation to R32; no more radius sweeps. Manager should independently audit the scaled derivative and block tail integrals and decide whether to retire this conventional winding model as an arithmetic generator: the trace and angular-order dependence and generic controls are not evidence of RH physics. Do not modify schedules or old evidence.