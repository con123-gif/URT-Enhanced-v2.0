# P-G127 — Angular threshold tail moment with derivative removal

2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for conditional tail estimate and one-way finite-annulus numerical test. P1/G1 OPEN. Manager handoff; no fundamental discovery or notification.

Preflight: AGENTS a45bff80; current RESEARCH_STATE 91e1c96f, RESEARCH_LOG 4fccb595, RESEARCH_PROTOCOL ca67d897, CONTINUITY_PROTOCOL 61459cfc leading sections; BOARD 33edf684 tail M127; PG126 exact commit d671295285df8b6fef0548ee690c17c4624b1086 (three-channel traction and finite-radius coefficient), PG120 exact 75baa877dc17381bebea92ca0e3bea7637cbd283 (conditional background asymptotics). CI summary 47724122987 at 4a460c5 predates this run. Full historical conversations and exhaustive archive not recovered. No edits to board, other lanes, old project, workflows, gates or schedule.

## Conditional analytic result: a stronger bound on the actual angular source moment

Use PG126's actual angular Q,M, x=log r, dimensionless r=r_phys/ell, omega=omega_phys ell/c, q²=omega²-1, N integer >=2, m integer >=1. g,j are tangent perturbations, h screened scalar. The scalar Euler-Lagrange equation (vary h in Q-omega² M) is exactly

-h_xx+(m²-q² r²)h = F,
F=2e[v g_x+N² sin(f)cos(f)g+N m sin(f)j]-V h,
V=2e[v²+N² sin²(f)]+r² p_pin, e=exp(-2a).

Native p_pin=0. PG126's extra scalar Hessian pin is p_pin=.12 p(r). No additional mixing terms with h from the quartic spatial term or mass form. Assume a decaying infinite background with PG120 hypotheses, so f,v,v_x=O(r^-N), a,b=a_x bounded, e bounded; these follow conditionally from its native ODE, not from the finite BVP alone. Assume also that the actual scattering solution obeys |g|+|j|+|h| <= C r^-1/2 uniformly for q in [0,q0]. This last scattering envelope is NOT established, and its constant may depend on the incident state. No derivative bound on g is required here. If a pin is used, assume |p_pin|<=C r^-s.

At q=0 define W=r^m; at q>0 define W=2^m m! J_m(qr)/q^m. For fixed m>=1, the Bessel small-argument series and real large-argument asymptotics give |W|+|W_x| <= C_m r^m uniformly in q (for z>=1, J_m=O(z^-1/2), z J'_m=O(z^1/2), each <= C z^m). W_xx=(m²-q²r²)W. The Wronskian B=W h_x-W_x h satisfies B_x=-W F.

The cross derivative cannot safely be treated as an absolute source with no cancellation. Integrate it by parts on [log R,log L]:

int W F dx = [2W e v g]_R^L + int { -2e(W_x v+W v_x-2W b v)g + 2W e[N² sin(f)cos(f)g+Nm sin(f)j] - W V h } dx.

For m<=N the boundary term at infinity is zero and each native remainder is absolutely integrable. The first three integrands and the boundary term are bounded by constants times r^(m-N-1/2); native scalar self term by r^(m-2N-1/2). Therefore the entire signed tail moment is O(R^(m-N-1/2)), uniformly in q, assuming the stated uniform solution bound. For a pin the additional O(R^(m+3/2-s)) term requires s>m+3/2. With PG126's r^-4 pin at N=3,m=2 the pin bound is O(R^-1/2), whereas the native source bound is O(R^-3/2). Without integration by parts, even the usual |g_x|=O(r^1/2) would yield only O(R^(m-N+1/2)) and fail at m=N. The improvement comes from the derivative placement in the physical coupling, not assumed random phases or RH. This also shows conditional moment convergence for angular m=N.

At threshold q=0 set A(r)=r^m(mh-h_x)/(2m). Then A_x=r^m F/(2m) and A_infty exists with |A_infty-A(R)|<=C R^(m-N-1/2) (native). If h has no growing homogeneous component, variation of constants gives h=A_infty r^-m+O(r^(-N-1/2)) under the same bounds: the other homogeneous coefficient is -1/(2m) times the signed integral from infinity of r^-m F with sign chosen by the equation, bounded by integration by parts in exactly the same way. For q>0, an actual outgoing asymptotic h=C_out H_m^(1)(qr) with Wronskian remainder tending to zero would give B_infty=2i(2^m m!)/(pi q^m) C_out, by the Hankel Wronskian. Thus the normalized outgoing coefficient can be extracted from the moment at R with the above tail error, IF that asymptotic and uniform solution envelope hold. No proof that finite vacuum-truncated solutions converge to the same interior solution, no uniform threshold resolvent bound, no actual infinite background existence proof. In particular the tail bound is on the full solution's moment, not a bound on the difference between the PG126 finite-cutoff coefficients.

Physical discriminator: on a calibrated winding texture, measure complex radial tangent and scalar responses (and radial derivative/traction) to a weak angular incident wave near the independently measured scalar gap. Compare the raw scalar source integral against its derivative-removed moment and extract normalized outgoing amplitudes via B; native signed moment changes should be bounded asymptotically by R^-3/2 for N=3,m=2 if the uniform scattering envelope holds. R is in screening-length units; amplitudes are dimensionless perturbations in the native action. Power-law and randomized tail profiles below reproduce cancellation, so it is not an arithmetic signature. No autonomous excitation or lab data.

## Executed experiment and limitations

One native stationary BVP, 5548 mesh nodes, R_wall=128, tol=1e-9. On [8,120] evaluated the actual native tangent-to-scalar source coefficient with prepared unit-amplitude outgoing vacuum Hankel tangent fields in each channel (orders N+m=5, N-m=1; g=H/sqrt2, j=+/-g). This is a one-way source experiment, NOT a self-consistent coupled scattering solve: scalar feedback and self-potential deliberately omitted. Two controls: pure r^-3 background matched at r=8, and smooth log-modulated power with seeded A,B, also matched at r=8; a=b=0 in controls. Zero background control. q=0,.01,.1; 3 radial quadrature spacings .02,.01,.005; 72 cases total incl vacuum, 24 distinct profiles/modes/q. For q>0 certificate uses J_m/q^m (constant 1/(2^m m!) times analytic W); q=0 uses r^m. No q-continuity comparison is made between these differently normalized moments. At finite upper wall retain both boundary terms. All assertions passed in local container Python, NumPy/SciPy, OPENBLAS_NUM_THREADS=1. No fresh CI, independent replay or interval error enclosure. Inputs investigator-selected, no fits. Native q=0 results for R=16,32,64:
- order 5 signed moment magnitudes [6.09014132,1.68798829,.49352911]; raw absolute majorant [109.60159922,58.57432955,23.04747494]; derivative-removed majorant [19.41283709,6.50672999,2.01410316].
- order 1 signed [5.58507876,1.62662419,.46588625]; raw [108.48505340,58.39026664,23.02096321]; derivative-removed [5.59679076,2.14592030,.92648999].
Power control order 5 signed [6.13910448,1.70131763,.49742505], order 1 [5.63000536,1.63946923,.46956397]; randomized order 5 [5.79095540,1.80105344,.55230017], order 1 [5.29598804,1.73456089,.52641491]. Vacuum zero. Maximum relative identity discrepancy 3.529842643812943e-5 over all finite grid cases; all final mesh refinement differences <.001 by assertion (native threshold ~5.50e-6 and 6.26e-6). The reduction in majorant is a finite measurement, not an infinite-radius rate fit.

Executed replay (no external prime or zeta input):
~~~python
import numpy as np
from scipy.integrate import solve_bvp, cumulative_trapezoid
from scipy.special import expit, jv, jvp, hankel1, h1vp
N=3; lam=.7; m=2
x=np.linspace(-9,np.log(128),1000)
def fun(x,y):
 f,v,a,b=y;r2=np.exp(2*x);e=np.exp(-2*a);s=np.sin(f);c=np.cos(f);k=lam*N*N/r2;A=e+k*s*s
 return np.array([v,(e*N*N*s*c+2*e*b*v+2*k*s*s*v-k*s*c*v*v)/A,b,r2*a-e*(v*v+N*N*s*s)])
def bc(l,r):return [l[1]-N*(l[0]-np.pi),l[3],r[1]+N*r[0],r[2]]
u=x-np.log(lam**.25*(N/2)**.5);f=2*np.arctan(np.exp(-N*u));a=.7*expit(-2*u);b=-1.4*expit(2*u)*expit(-2*u)
sol=solve_bvp(fun,bc,x,np.array([f,-N*np.sin(f),a,b]),tol=1e-9,max_nodes=30000);assert sol.success,sol.message
rng=np.random.default_rng(127);A,B=rng.uniform(-.25,.25,2)
print('random',A,B,'nodes',len(sol.x))
maxid=0.; results={}
for dr in [.02,.01,.005]:
 r=np.linspace(8,120,round(112/dr)+1); xx=np.log(r);f,v,a,b=sol.sol(xx);f0=f[0]
 for kind in ['native','power','random','vacuum']:
  if kind=='native':ff,vv,aa,bb=f,v,a,b;vx=fun(xx,np.array([ff,vv,aa,bb]))[1]
  elif kind=='vacuum':ff=vv=aa=bb=vx=np.zeros_like(r)
  else:
   t=xx-xx[0];mod=0*t if kind=='power' else A*np.sin(t)+B*(np.cos(2*t)-1)
   mp=0*t if kind=='power' else A*np.cos(t)-2*B*np.sin(2*t)
   mpp=0*t if kind=='power' else -A*np.sin(t)-4*B*np.cos(2*t)
   ff=f0*np.exp(-N*t+mod);vv=ff*(-N+mp);vx=ff*((-N+mp)**2+mpp);aa=bb=np.zeros_like(r)
  e=np.exp(-2*aa);s=np.sin(ff);c=np.cos(ff)
  for mode in [1,-1]:
   for q in [0.,.01,.1]:
    w=np.sqrt(1+q*q);order=N+mode*m;z=w*r
    g=hankel1(order,z)/np.sqrt(2);j=mode*g;gx=z*h1vp(order,z)/np.sqrt(2)
    if q==0:W=r**m;Wx=m*W
    else:W=jv(m,q*r)/q**m;Wx=q*r*jvp(m,q*r)/q**m
    S=2*e*(vv*gx+N*N*s*c*g+N*s*m*j)
    C=2*W*e*vv*g
    I=W*S; Ip=-2*e*(Wx*vv+W*vx-2*W*bb*vv)*g+2*W*e*(N*N*s*c*g+N*s*m*j)
    def tail(y):return -cumulative_trapezoid((y/r)[::-1],r[::-1],initial=0)[::-1]
    D=tail(I);P=C[-1]-C+tail(Ip);absD=tail(abs(I));absP=abs(C[-1])+abs(C)+tail(abs(Ip))
    err=np.max(abs(D-P))/max(np.max(abs(D)),1e-30);maxid=max(maxid,err);assert err<.0005,(kind,mode,q,dr,err)
    idx=np.round((np.array([16,32,64])-8)/dr).astype(int)
    assert np.all(abs(D[idx])<=absP[idx]+1e-8)
    vals=np.array([D[idx],P[idx],absD[idx],absP[idx]])
    key=(kind,mode,q)
    if dr==.005:
     old=results[key];ref=np.max(abs(vals[0]-old[0]))/max(np.max(abs(vals[0])),1e-30);assert ref<.001
     if q==0:print(kind,mode,'signed',abs(vals[0]),'raw majorant',vals[2].real,'IBP majorant',vals[3].real,'ref',ref)
    results[key]=vals
print('max identity discrepancy',maxid,'cases',len(results),'grid runs',3*len(results))
~~~

RESUME HERE: next prove the actual uniform weighted three-channel exterior scattering envelope using a vacuum Green integral contraction (including the q=0 scalar and derivative coupling). Avoid another finite radius sweep. Check existence, matching invertibility and incident-normalization assumptions separately. No fundamental law or autonomous arithmetic spectrum; P1/G1 remain open.
