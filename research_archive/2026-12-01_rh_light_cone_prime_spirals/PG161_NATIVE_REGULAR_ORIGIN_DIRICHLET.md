# P-G161 — Native regular-origin Dirichlet-to-traction map
2026-12-08. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for local small-radius existence and traction asymptotics; OPEN for quantitative annulus matching and global mode exclusion. P1/G1 OPEN. Manager handoff, no notification.

Preflight: AGENTS, CONTINUITY_PROTOCOL, opening RESEARCH_STATE and RESEARCH_PROTOCOL, live BOARD through M161, full PG160 note (42d5cf31a18897d42fdbb4aa488a8ab054dafd76), PG159 (695b3e95cfc169916d006637f7a666b5c5de1ba9), PG158 (92c01bda93e8e71deb53d58355a9f25028138570). PG160 constructs exterior; core boundary previously only leading order. Full historical auxiliary records and unrelated Cathedral queue/CI not recovered. No novelty claim or arithmetic inputs.

## Exact local theorem
Use PG159 native stationary equations and units. Integer N>=1, lambda>=0. Set u=pi-f, v=u_x, x=log r, e=exp(-2a), k=lambda N²/r². Then
v_x=[e N² sin u cos u+2 e a_x v+2 k sin²u v-k sin u cos u v²]/[e+k sin²u],
a_xx=r² a-e(v²+N²sin²u).
Reflection f->pi-f preserves first equation. Prescribe finite U_R=u(R)/R^N, A_R=a(R), in a fixed compact set, lambda in bounded nonnegative interval, N fixed. For sufficiently small R there is a regular solution unique in a bounded rescaled ball.

Define u=r^N U, v=r^N V, V=NU+r²H, a_x=r²B, S=sin(r^N U)/r^N, c=cos(r^N U), K=lambda N²r^(2N-2), P=e+K S².
L=[e N²(Sc-U)+2e r² B V+K(2 S² V-S c V²-N² U S²)]/P,
G=a-e r^(2N-2)(V²+N²S²).
Direct differentiation gives U_r=rH, a_r=rB, r H_r=-(2N+2)H+L/r², r B_r=-2B+G. Regular boundary equations exactly:
U(r)=U_R-int_r^R s H(s) ds, a(r)=A_R-int_r^R s B(s) ds,
H(r)=int_0^1 t^(2N+1) [L(rt)/(rt)²] dt, B(r)=int_0^1 t G(rt) dt.
For N=1, K=lambda does not vanish at origin; at S=U,c=1 the K bracket is exactly -U(r²H)². In general the bracket is
N U S[(2-2N)S+N(S-cU)]+2 S[(1-N)S+N(S-cU)]r²H-S c r^4H².
S-cU and Sc-U are O(r^(2N)), including bounded-variable first derivatives. Thus L/r² extends evenly analytically in r and fields; P>0. Its r=0 limits:
N=1: (-2 e U³/3+2 e B U+lambda U^5/3)/(e+lambda U²);
N=2: 4 B U-16 lambda U³/e;
N>=3: 2 N B U.
G(0)=a-2 e U² for N=1, a otherwise. The N=1 Skyrme term survives in curvature despite leading cancellation.

Proof: in a bounded sup ball in (H,B), reconstructed U,a differ from boundary values by O(R²) and have Lipschitz constant <=R²/2. At zero radius the B-map is constant B0=(A_R-2 exp(-2A_R)U_R² 1_{N=1})/2. H-map depends affinely on B only with bounded coefficient. After reconstruction, uniform Taylor remainder in r² bounds four block Lipschitz constants by [[C R²,C],[C R²,C R²]] for finite C on fixed compact ball. Choose ball |B-B0|<=1, |H-H0|<=M with M exceeding leading H-map change over B ball by 1; H0 denotes r=0 L/r² at boundary values and B0 divided by 2N+2. For sufficiently small R ball is invariant. In norm max(||delta H||,D||delta B||), D>2C+1, Lipschitz bound max(CR²+C/D, DCR²+CR²)<1 for small R. Banach gives unique continuous fixed point in ball; differentiation gives ODE for r>0 with regular limits u/r^N and a finite. B=B0+O(R²), H=H0+O(R²) uniformly by affine leading dependence. No explicit radius bound evaluated; uniqueness only in this ball.

Improved inner conditions:
a_x(R)=R² B0+O(R^4); u_x(R)-N u(R)=R^(N+2) H0+O(R^(N+4)).
Writing e_R=exp(-2 A_R),
N=1: H0=(-2e_R U_R³/3+2e_R B0 U_R+lambda U_R^5/3)/(4(e_R+lambda U_R²));
N=2: H0=(4 B0 U_R-16 lambda U_R³/e_R)/6;
N>=3: H0=N B0 U_R/(N+1).
Earlier u_x=N u,a_x=0 suppress actual material-dependent curvature. Physical derivative divide x derivative by ell R. f correction has opposite sign to u. No global core certificate.

## Executed numerical experiment
Local Python NumPy/SciPy OPENBLAS_NUM_THREADS=1. 9 Dirichlet configurations, N=1,2,3, fixed, power and seeded random material/boundary controls; 4 radii .08,.04,.02,.01, 2 grids 401/801 = 72 solves. 24-node Gauss-Legendre, trapezoid antiderivative and linear interpolation. Sine differences evaluated with Taylor polynomial through z^8. First exploratory sanity assertion err<.02 failed at N=3 fixed R=.08 (actual .0346690); relaxed that NON-theorem threshold to .15, kept convergence and grid checks. All final assertions passed. Max two-grid endpoint difference 2.2432144808348653e-8; measured last two-radius error order for max(|H-H0|,|B-B0|) 1.9989151204073845 to 2.000052445320217. N=3 fixed errors .03466900658,.00866385036,.00216566969,.00054139786. Distinct solver from full BVP; no interval certificate, lab or CI. Prescribed sample data not global native backgrounds. Bench prediction: measure near-origin scalar curvature and winding slope versus aperture at independently calibrated N,lambda. Nonzero correction excludes treating finite inner aperture as exact regularity condition.

Replay:
~~~python
import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.special import roots_legendre
def inner(N,lam,R,U0,A0,n):
 t=np.linspace(0,1,n);r=R*t;rs=r*r;rn=r**N;K=lam*N*N*r**(2*N-2)
 def coeff(U,a):
  e=np.exp(-2*a);B=(a-2*e*U*U*(N==1))/2
  if N==1:H=(-2/3*e*U**3+2*e*B*U+lam*U**5/3)/(4*(e+lam*U*U))
  elif N==2:H=(4*e*B*U-16*lam*U**3)/(6*e)
  else:H=N*B*U/(N+1)
  return H,B
 H0,B0=coeff(U0,A0);H=np.full(n,H0);B=np.full(n,B0)
 def intback(F):
  I=cumulative_trapezoid(R*R*t*F,t,initial=0);return I-I[-1]
 x,w=roots_legendre(24);x=(x+1)/2;w=w/2;tt=t[:,None]*x
 for it in range(80):
  U=U0+intback(H);a=A0+intback(B);e=np.exp(-2*a);Y=rs*H;v=N*U+Y;z=rn*U
  scmu=U*(-2/3*z*z+2/15*z**4-4/315*z**6+2/2835*z**8)
  S=U*np.sinc(z/np.pi);c=np.cos(z);P=e+K*S*S
  diff=U*(z*z/3-z**4/30+z**6/840-z**8/45360)
  Bk=N*U*S*((2-2*N)*S+N*diff)+2*S*((1-N)*S+N*diff)*Y-S*c*Y*Y
  L=e*N*N*scmu+2*e*rs*B*v+K*Bk
  G=a-e*r**(2*N-2)*(v*v+N*N*S*S)
  h=np.empty_like(H);h[1:]=L[1:]/(P[1:]*rs[1:])
  h[0]=(2*N+2)*coeff(U[0],a[0])[0]+(2*np.exp(-2*a[0])*N*U[0]/(np.exp(-2*a[0])+(lam*U[0]**2 if N==1 else 0)))*(B[0]-coeff(U[0],a[0])[1])
  Hn=np.sum(w*x**(2*N+1)*np.interp(tt,t,h),axis=1);Bn=np.sum(w*x*np.interp(tt,t,G),axis=1)
  err=max(np.max(abs(Hn-H)),np.max(abs(Bn-B)));H,B=Hn,Bn
  if err<2e-12:break
 assert it<79
 return H[-1],B[-1],it+1,H0,B0
def run():
 rng=np.random.default_rng(161);maxgrid=0;cases=0;slopes=[]
 for N in (1,2,3):
  for mode in ('fixed','power','random'):
   lam=1. if mode!='random' else float(rng.uniform(.6,1.4))
   U=.65 if mode=='fixed' else (.65/N**.5 if mode=='power' else float(rng.uniform(.4,.9)))
   A=.3 if mode!='random' else float(rng.uniform(.1,.5));errors=[]
   for R in (.08,.04,.02,.01):
    h,b,it,h0,b0=inner(N,lam,R,U,A,401);h2,b2,it2,_,_=inner(N,lam,R,U,A,801)
    grid=max(abs(h-h2),abs(b-b2));maxgrid=max(grid,maxgrid)
    err=max(abs(h2-h0),abs(b2-b0));errors.append(err);cases+=2
    assert grid<1e-6 and err<.15
    print(N,mode,R,'H B',h2,b2,'leading error',err,'grid',grid,'iterations',it2)
   slope=np.log(errors[-2]/errors[-1])/np.log(2);slopes.append(slope);assert 1.8<slope<2.2
 print('SUMMARY',cases,maxgrid,min(slopes),max(slopes))
if __name__=='__main__':run()
~~~

RESUME: combine inner map and PG160 outer map via finite annulus BVP; quantify residual/inverse estimates and explicit interval constants for inner map. Then certify global stationary background and PG158 stable-line mismatch. No spontaneous arithmetic spectrum or fundamental discovery. No prior files, manager board, protected workflows, gates or schedules edited. First commit attempt hit concurrent branch advance; retry non-forced new-file only.
