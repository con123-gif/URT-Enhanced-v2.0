# P-G160 — Construct the infinite stationary exterior from finite Dirichlet data
2026-12-08. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the sufficient analytic exterior existence and uniqueness-in-ball theorem below. OPEN for certification of the full core and mixed-mode exclusion. P1/G1 OPEN. Manager handoff only.

Preflight: AGENTS a45bff80, continuity 61459cfd, opening sections of RESEARCH_STATE and RESEARCH_PROTOCOL, live BOARD through M160 (geometry open traction), PG159 exact commit 695b3e95cfc169916d006637f7a666b5c5de1ba9 and PG158 exact commit 92c01bda93e8e71deb53d58355a9f25028138570, including native coefficients. PG159 assumed an existing infinite stationary tail; here we construct it for prescribed finite-radius Dirichlet data, with explicit small-data constants. Prior run summaries recovered in conversation; full historical auxiliary records, unrelated Cathedral queue/registry/CI not retrieved. No novelty claim. No prime or zeta inputs.

## Exterior fixed point (exact sufficient theorem)
Use PG159 native flux and scalar equations. Let x=log(r/R), q=2N+2, N>=1 integer, lambda>=0, R>q, f(R)=F>0, a(R)=aR. All lengths and derivatives use the native dimensionless units. Define v=f_x, e=exp(-2a), k=lambda N²/r², P=e+k sin²f, g=P v. The native equations are
f_x=g/P, g_x=(e N²+k g²/P²)sin f cos f, L_r a=e[(g/P)²+N² sin²f]/r², L_r=-d²/dr²-r^-1 d/dr+1.
Choose A>0 and write f=F u, g=N F w, a=A z. Put d=exp(-Nx), b=exp(-qx), k0=lambda N²/R², C=exp(2A), B=C-1+4k0 F², D=2AC+4k0 F², B0=N² F²/R², G=1-q²/R²>0. Work in the closed ball |u|,|w|<=2d, |z|<=b of continuous functions, with max of the three weighted sup norms as metric. This ball is complete. Let
H=max(2 C B, 2(C-1)+(16/3) C F²+8 k0 F² C²),
J=max(C B+2 C² D, C-1+4 A C+8 C F²+k0 F²(12 C²+16 C³ D)),
S0=4 C(C²+1) B0,
S1=B0 [C(4 C²+8 C³ D+4)+8 A C(C²+1)].
If H<1, max(|aR|,S0/G)<A and max(J,S1/(AG))<1, there exists a unique solution in this ball satisfying both Dirichlet data and decay at infinity.

Proof: solve u_x=Nw+h1, w_x=Nu+h2 with fixed u(0)=1 and weighted decay, treating nonlinear forcing at the input to the map:
h1=Nw(P^-1-1);
h2=N[e sin(2Fu)/(2F)-u+k F² w² P^-2 sin(2Fu)/(2F)].
On the ball P>=1/C, |P-1|<=B b. For two inputs at metric distance delta, |delta P|<=D b delta, |delta(P^-1)|<=C²D b delta. The bounds use |u|<=2d, |sin y|<=|y|, and |exp(-2Az)-1|<=(C-1)b by convexity. The derivative of sin²(Fu) is at most 4F²d. For h2 use |sin(2Fu)/(2F)-u|<=(2/3)F²|u|³, and |e cos(2Fu)-1|<=(C-1)b+8CF²d². Derivatives in z are bounded by 2AC times the relevant sine factor. The nonlinear product w² P^-2 sin(2Fu)/(2F) has difference bounded by (12C²+16C³D)d³ delta (dropping b<=1 in the reciprocal-square term). Consequently each |h_i|<=NH d³, |delta h_i|<=NJ d³ delta. These estimates do not require a derivative of the unknown scalar profile.

In the variables Y=(u+w)/2, Z=(u-w)/2 and h±=(h1±h2)/2 the unique decaying linear solution is
Y(x)=-int_x^infinity exp[-N(t-x)] h+(t) dt,
Z(x)=d(x)[1-Y(0)]+int_0^x exp[-N(x-t)] h-(t) dt.
Then u=Y+Z, w=Y-Z. The weighted norm of the forcing response is bounded by NH[1/(4N)+1/(4N)+1/(2N)]=H, including the boundary correction. The analogous difference norm is <=J delta. The free solution is (d,-d). Thus the wave block stays in its radius-2 ball.

For the scalar map solve L_r a=S on [R,infinity) with a(R)=aR, decaying. The source is S=B0 exp(-2x)e[w²/P²+sin²(Fu)/F²]. Direct bounds give |S|<=S0 b and |delta S|<=S1 b delta: use |delta w²|<=4d² delta, |delta(P^-2)|<=2C³D b delta, |delta sin²(Fu)/F²|<=4d² delta, |delta e|<=2AC b delta. The linear scalar inverse is given by the Dirichlet radial Green kernel built from I0,K0 (or finite interval exhaustion); comparison with (R/r)^q, whose L_r image is (1-q²/r²)b>=G b, gives weighted norm at most max(|aR|,S0/G); differences at most S1 delta/G. For existence by exhaustion, solve on [R,T] with zero outer data, compare uniformly, extract a local C² solution using the bounded forcing and local ODE derivative estimates, then use the same maximum principle for uniqueness. The full map thus preserves the ball and has Lipschitz constant max(J,S1/(AG))<1. Banach fixed point yields the asserted solution, with ordinary ODE smoothness by bootstrapping. Uniqueness is only in this ball, not global uniqueness of all stationary textures.

Exact boundary traction enclosure: the formula for Y(0) gives |g(R)/(NF)+1|<=H/2. Green's identity with K0(r) gives a'(R)+aR K1(R)/K0(R)=[int_R^infinity r K0(r) S(r) dr]/[R K0(R)] (prime here means r derivative). Since S>=0 and int_R^infinity r K0(r) dr=R K1(R), this lies between 0 and S0 K1(R)/K0(R). Derivative boundary terms at infinity vanish by scalar equation, decay and Bessel exponential. This yields a genuine nonlinear Dirichlet-to-traction enclosure from the data alone, not an assumed sup envelope. The ball also supplies |f|<=2F R^N r^-N, |v|<=2CNF R^N r^-N and |a|<=A R^q r^-q for PG158. The constants can be checked independently by interval arithmetic if the boundary measurements are enclosed. This does NOT certify that the core matches this exterior, or the infinite-domain global stationary solution; finite BVP estimates are not rigorous core data.

## Executed local experiment
Local NumPy/SciPy, OPENBLAS_NUM_THREADS=1. Three N=1,2,3, lambda=1 native core approximations at outer radius 256, inner exp(-9), with data at R=32. Additionally 9 independent exterior Dirichlet pairs (fixed F, power-scaled F, seeded random F/aR/lambda); for each solve at cutoffs 64,128,256 and tolerance 1e-9,1e-10,1e-11, respectively. 27 exterior solves plus 3 native full-domain approximations and 3 matching exterior replay solves (33 total). All assertions passed. For 9 independent pairs max contraction upper estimate .12510512575852034, max cutoff discrepancy in f/F on [32,64] 2.0516924089631176e-5, max normalized wave traction enclosure usage .05979092771002212, max scalar usage .22231634540777417. For native N=1,2,3 data F=.14134286409205185,.021017525588973806,.0063985497780981735; aR=3.9378621175093555e-5,3.580246420423208e-6,7.69814833243239e-7. Respective contraction bounds .1685912072447531,.11775575276911936,.11765230114854577. Max wave core-to-exterior normalized traction difference at same finite cutoff 7.518419517422106e-11; max scalar relative difference 5.995212557162289e-10. This agreement is a finite consistency check only, not infinite core validation. Prescribed off-power traction controls N±.25 (P=1 approximation) lie outside the wave enclosure for all 9 independent pairs. These are not native stationary solutions. Negative aR allowed in random controls. All material choices independent of arithmetic; no fit. No interval arithmetic, independent solver or lab validation.

Replay (executed in two scripts, combined below):
~~~python
import numpy as np
from scipy.integrate import solve_bvp
from scipy.special import kve,expit
def constants(N,lam,R,F,aR):
 q=2*N+2;assert R>q and F>0
 B0=N*N*F*F/R**2;A=2*abs(aR)+64*B0/(1-q*q/R**2)
 C=np.exp(2*A);k=lam*N*N/R**2
 B=C-1+4*k*F*F;D=2*A*C+4*k*F*F
 H=max(2*C*B,2*(C-1)+16/3*C*F*F+8*k*F*F*C*C)
 L=max(C*B+2*C*C*D,C-1+4*A*C+8*C*F*F+k*F*F*(12*C*C+16*C**3*D))
 S=4*C*(C*C+1)*B0
 SL=B0*(C*(4*C*C+8*C**3*D+4)+8*A*C*(C*C+1))
 gap=1-q*q/R**2
 ball=max(abs(aR),S/gap)/A;lip=max(L,SL/(A*gap))
 assert H<1 and ball<1 and lip<1
 return A,H,ball,lip,S
def exterior(N,lam,R,F,aR,T,tol):
 x=np.linspace(0,np.log(T/R),400)
 def fun(x,y):
  f,g,a,b=y;r=R*np.exp(x);e=np.exp(-2*a);k=lam*N*N/r**2;P=e+k*np.sin(f)**2;v=g/P
  return np.array([v,(e*N*N+k*v*v)*np.sin(f)*np.cos(f),b,r*r*a-e*(v*v+N*N*np.sin(f)**2)])
 def bc(l,h):return [l[0]-F,l[2]-aR,h[1]+N*h[0],h[2]]
 d=np.exp(-N*x);a=aR*np.exp(-(2*N+2)*x)
 sol=solve_bvp(fun,bc,x,np.array([F*d,-N*F*d,a,-(2*N+2)*a]),tol=tol,max_nodes=20000);assert sol.success
 return sol
def run():
 rng=np.random.default_rng(160);maxlip=maxerr=maxslope=maxscalar=0.;count=0
 for N in (1,2,3):
  for mode in ('fixed','power','random'):
   R=32.;lam=1. if mode!='random' else float(rng.uniform(.5,1.5))
   F=.04 if mode=='fixed' else (.1*(16/R)**N if mode=='power' else float(rng.uniform(.01,.08)))
   aR=N*N*F*F/R**2*(2 if mode!='random' else float(rng.uniform(-2,4)))
   A,H,ball,lip,S=constants(N,lam,R,F,aR);maxlip=max(lip,maxlip)
   sols=[exterior(N,lam,R,F,aR,R*m,tol) for m,tol in [(2,1e-9),(4,1e-10),(8,1e-11)]];count+=len(sols)
   x=np.linspace(0,np.log(2),200);ref=sols[-1].sol(x)
   err=max(np.max(np.abs(s.sol(x)-ref),axis=1)[0]/F for s in sols[:-1]);maxerr=max(maxerr,err)
   f,g,a,b=ref[:,0];w=g/(N*F);ratio=abs(w+1)/(H/2);maxslope=max(maxslope,ratio)
   kquot=kve(1,R)/kve(0,R);rat=abs(b/R+aR*kquot)/(S*kquot);maxscalar=max(maxscalar,rat)
   assert ratio<1.01 and rat<1.01 and err<.003
   z=np.linspace(0,np.log(4),400);f,g,a,b=sols[-1].sol(z)
   assert max(abs(f)*np.exp(N*z)/F)<2 and max(abs(g)*np.exp(N*z)/(N*F))<2 and max(abs(a)*np.exp((2*N+2)*z)/A)<1
   print(N,mode,F,aR,A,H,ball,lip,err,ratio,rat)
   for shift in [-.25,.25]:assert abs(shift)/N>H/2
 print('SUMMARY',count,maxlip,maxerr,maxslope,maxscalar)
 for N in (1,2,3):
  lam=1.;R=32.;T=256.;x=np.linspace(-9,np.log(T),1200)
  def fun(x,y):
   f,v,a,b=y;r2=np.exp(2*x);e=np.exp(np.clip(-2*a,-100,100));s=np.sin(f);c=np.cos(f);k=lam*N*N/r2;P=e+k*s*s
   return np.array([v,(e*N*N*s*c+2*e*b*v+2*k*s*s*v-k*s*c*v*v)/P,b,r2*a-e*(v*v+N*N*s*s)])
  def bc(l,r):return [l[1]-N*(l[0]-np.pi),l[3],r[1]+N*r[0],r[2]]
  scale=lam**.25*(N/2)**.5;t=x-np.log(scale);f=2*np.arctan(np.exp(-N*t));v=-N*np.sin(f);a=.7*expit(-2*t);b=-1.4*expit(2*t)*expit(-2*t)
  sol=solve_bvp(fun,bc,x,np.array([f,v,a,b]),tol=2e-9,max_nodes=30000);assert sol.success
  F,v,aR,b=sol.sol(np.log(R));A,H,ball,lip,S=constants(N,lam,R,F,aR);e=np.exp(-2*aR);P=e+lam*N*N/R**2*np.sin(F)**2;w=P*v/(N*F);kquot=kve(1,R)/kve(0,R);rs=abs(w+1)/(H/2);ra=abs(b/R+aR*kquot)/(S*kquot);assert rs<1 and ra<1
  ext=exterior(N,lam,R,F,aR,T,1e-11);g=ext.y[1,0];be=ext.y[3,0];err=abs(g-P*v)/(N*F);erra=abs(be-b)/max(abs(b),1e-30)
  print(N,F,aR,A,lip,rs,ra,err,erra);assert err<1e-4 and erra<1e-3
if __name__=='__main__':run()
~~~

Physical discriminator: prescribe small winding and scalar displacement at a radius of a calibrated radial medium; measure conjugate tractions. Outside the proved small-data enclosure, a stationary vacuum-decaying solution within the specified weighted ball is excluded. Check units using radius ell and traction in PG49 normalization; g is conjugate to x derivative and scalar physical derivative has factor ell^-1. This is a model-specific prediction, not RH evidence or a discovery of primes. Next: implement an a posteriori enclosure of the core-to-exterior nonlinear matching (two free regular core parameters, two matching conditions), or tighten exterior traction via explicit fixed point iterates and interval integration, then address PG158 mode mismatch. Manager audit: verify Lipschitz constants and scalar inverse construction. No changes to existing files, gates, protected workflows, board or schedules.
