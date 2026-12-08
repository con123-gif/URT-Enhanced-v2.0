# P-G159 — Stationary winding tail envelope from native flux and scalar comparison
2026-12-08. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the asymptotic conditional theorem; OPEN for a certified finite-radius infinite BVP and global mixed-mode exclusion. P1/G1 OPEN. Manager handoff, no user notification.

Preflight: read AGENTS, continuity, research state and protocol opening sections, live BOARD through M159 (geometry open traction), PRIME_GEOMETRY PG49/50, PG158 exact commit 92c01bda93e8e71deb53d58355a9f25028138570 and full note. Current conversation supplies PG149–158 summaries. Full historical auxiliary records and prior transcripts, unrelated Cathedral log/registry/CI not recovered. PG158 stable-line estimate required an assumed r^-N and r^(-2N-2) envelope; this run derives it for any smooth stationary solution converging to vacuum, with explicit bounds conditional on exterior sup data. No literature novelty claim, no arithmetic inputs.

## Exact result
Use PG49 units and native stationary equations, x=log r, v=f_x, b=a_x, e=exp(-2a), k=lambda N²/r², P=e+k sin² f. Directly differentiate P v using the native equations:
(P v)_x=(e N²+k v²) sin f cos f;
(-d²/dr²-r^-1 d/dr+1)a=e(v²+N² sin² f)/r².
Assume lambda>=0, integer N>=1 and a smooth real solution on [R,infinity) with f,a->0. Unless f is identically zero, there is an eventual definite sign: in the region |f|<pi/2, a zero with nonzero derivative forces the flux P v to move away from zero on that side, so the solution cannot return to zero at infinity. Zero with zero derivative implies f identically zero by ODE uniqueness. Reflect f if necessary. For positive f<pi/2, (P v)_x>0; the flux must be negative and its limit zero, since P is bounded and tends to 1 and otherwise f cannot converge. Thus f decreases and v<0. For any sufficiently large R let F=f(R)<pi/2, A0>=sup_{r>=R}|a|. These are mathematical assumptions or independent measurements, NOT certified by a finite BVP. Let e0=exp(2A0), kR=lambda N²/R², Pmax=e0+kR sin² F. Set w=-Pv>0. Along the monotone profile use f as coordinate. The flux identity yields
d(w²)/df = 2 P e N² sin f cos f + 2(k/P) w² sin f cos f, w(0)=0.
Integrate the lower inequality Pe>=e0^-2 and upper inequality Pe<=Pmax e0, k/P<=kR e0, with an integrating factor (or Gronwall):
N² e0^-2 sin² f <= w² <= N² Pmax e0 sin² f exp(kR e0 sin² f).
Consequently m f<=-v<=V f, where
m=N sin(F)/(F e0 Pmax)>0,
V=N e0 sqrt(Pmax e0) exp(kR e0 sin² F/2).
Then f<=F z^m, |v|<=V F z^m with z=R/r. Scalar source is <= e0(V²+N²)F²/R² z^q, q=2m+2. For R>q, comparison with +/-B z^q gives
|a|<=B z^q, B=max(|a(R)|, e0(V²+N²)F²/[R²(1-q²/R²)]).
Indeed L z^q=(1-q²/r²)z^q; both boundaries of comparison (R and infinity) hold, and a positive interior maximum of a subsolution of L is impossible. No derivative assumption on a is needed.

Upgrade to the exact N exponent: apply the same flux bounds starting at arbitrary r>=R, with e0_local=exp(2B z^q), F_local=f(r), k_local=kR z². Put K=kR e0 F², L0=-log(1-F²/6). From sin f/f>=1-f²/6 and -log(1-F² z^(2m)/6)<=L0 z^(2m) (convexity in z^(2m)), and log(1+u)<=u, the local lower and upper bounds on the rate imply
|log((-v)/(N f))| <= (4B+K) z^q + L0 z^(2m).
In detail the upper log rate is bounded by 4B z^q + (1/2)log(1+k_local sin² f/e0_local)+(1/2)k_local e0_local sin² f; the lower rate follows from 1/e0_local², 1/(1+k_local sin² f/e0_local) and sin f/f. Here the original e0 bounds e0_local only if B z^q<=A0. Use the tighter local bound min(A0,B z^q) in e0_local, which still gives the displayed inequality. Thus |(-v)/f-N|<=N exp(4B+K+L0)[(4B+K)z^q+L0 z^(2m)]. Integration in x yields
|log(f/F)+N log(r/R)|<=J,
J=N exp(4B+K+L0)[(4B+K)/q+L0/(2m)].
The integral converges absolutely, so r^N f approaches a strictly positive finite limit. Also |v|<=V F exp(J) z^N. Reapply scalar comparison with q2=2N+2, R>q2 and
B2=max(|a(R)|, e0(V²+N²)F² exp(2J)/[R²(1-q2²/R²)]).
Then |a|<=B2 z^q2. This proves the exact exponents assumed in PG158, with constants F158=max(1,V) F exp(J) R^N and Abar158=B2 R^q2. Since f,a->0, sufficiently large R always satisfies the small-angle and radius restrictions for a nontrivial decaying solution. It does not construct that solution or certify at which finite R the hypotheses hold. The zero f branch has scalar homogeneous decay and can be bounded directly by the same scalar comparison with zero source. No gap-uniform exterior bound near w=0 or 1; PG158 modal basis is singular there. No physical conservation law beyond native stationary equations and the already established symmetric dynamic form asserted.

## Executed numerical experiment and controls
Local Python/NumPy/SciPy, OPENBLAS_NUM_THREADS=1. Six native finite BVP backgrounds (N=1,2,3 at lambda=1 and seeded lambda=1.2169587567483546,1.0534815352887488,.9026734836390493 respectively), each solved at outer 128 and 256, tolerances 1e-8 and 2e-9. Sampled R=16,32 to r=64, 300 logarithmic nodes per case. A0=twice sampled max |a| is diagnostic, NOT a certified sup to infinity. 12 comparisons of all five envelope bounds; maximum ratios for f bound, v bound, first scalar bound, logarithmic bound respectively 1,.99999574,1,.79321904; upgraded scalar bound passed. Max outer-cutoff discrepancy in f normalized by f(R) 1.8137696617368593e-5. Controls (prescribed profiles, not stationary solutions): N=1,2,3 times exponents N-.25,N,N+.25 and seeded log-modulated exponent; only N power obeyed the chosen log envelope over this window; all assertions passed. No interval verification, independent numerical replay or CI; solver uses approximate inner and outer conditions, selected material coefficient, finite sample. No lab data. No prime or zeta signal sought by fitting. This is progress on one model-specific exterior assumption, not a fundamental discovery.

Replay (final executed code; comments compressed, same calculations):
~~~python
import numpy as np
from scipy.integrate import solve_bvp
from scipy.special import expit
def background(N,lam,R,tol):
 x=np.linspace(-9,np.log(R),1200)
 def fun(x,y):
  f,v,a,b=y;r2=np.exp(2*x);e=np.exp(np.clip(-2*a,-100,100));s=np.sin(f);c=np.cos(f);k=lam*N*N/r2;A=e+k*s*s
  return np.array([v,(e*N*N*s*c+2*e*b*v+2*k*s*s*v-k*s*c*v*v)/A,b,r2*a-e*(v*v+N*N*s*s)])
 def bc(l,r):return np.array([l[1]-N*(l[0]-np.pi),l[3],r[1]+N*r[0],r[2]])
 scale=lam**.25*(N/2)**.5;f=2*np.arctan(np.exp(-N*(x-np.log(scale))));v=-N*np.sin(f);a=.7*expit(-2*(x-np.log(scale)));b=-1.4*expit(2*(x-np.log(scale)))*expit(-2*(x-np.log(scale)))
 sol=solve_bvp(fun,bc,x,np.array([f,v,a,b]),tol=tol,max_nodes=30000);assert sol.success
 return sol
def bounds(N,lam,R,F,A0,aR):
 e0=np.exp(2*A0);k=lam*N*N/R**2;Pmax=e0+k*np.sin(F)**2
 m=N/e0/Pmax*np.sin(F)/F
 V=N*np.sqrt(Pmax*e0)*e0*np.exp(.5*k*e0*np.sin(F)**2)
 q=2*m+2;assert R>q
 B=max(abs(aR),e0*(V*V+N*N)*F*F/R**2/(1-q*q/R**2))
 K=k*e0*F*F
 L=-np.log1p(-F*F/6)
 C=(4*B+K)/q+L/(2*m)
 J=N*np.exp(4*B+K+L)*C
 return m,V,q,B,J
def run():
 rng=np.random.default_rng(159);maxrat=np.zeros(4);maxref=0
 for N,lam in [(n,1.) for n in (1,2,3)]+[(n,float(rng.uniform(.65,1.35))) for n in (1,2,3)]:
  s1=background(N,lam,128,1e-8);s2=background(N,lam,256,2e-9)
  for R in (16.,32.):
   r=np.geomspace(R,64,300);f,v,a,b=s2.sol(np.log(r));F=f[0];A0=2*max(abs(a));m,V,q,B,J=bounds(N,lam,R,F,A0,a[0]);z=R/r
   rat=np.array([max(f/(F*z**m)),max(abs(v)/(V*f)),max(abs(a)/(B*z**q)),max(abs(np.log(f/F)+N*np.log(r/R)))/J]);maxrat=np.maximum(maxrat,rat)
   B2=max(abs(a[0]),np.exp(2*A0)*(V*V+N*N)*F*F*np.exp(2*J)/R**2/(1-(2*N+2)**2/R**2));assert max(abs(a)/(B2*z**(2*N+2)))<1.00001
   assert max(rat)<1.00001,(N,R,rat)
   u=s1.sol(np.log(r));err=max(abs(u[0]-f)/F);maxref=max(maxref,err)
   print(N,lam,R,'m,V,B,J',m,V,B,J,'rat',rat,'ref',err)
 for N in (1,2,3):
  r=np.geomspace(16,64,300);F=.01;z=16/r;m,V,q,B,J=bounds(N,1,16,F,.001,.0001)
  for d in (-.25,0,.25):
   f=F*z**(N+d);err=max(abs(np.log(f/F)+N*np.log(r/16)))
   assert (err<=J)==(d==0),(N,d,err,J)
  d=float(rng.uniform(.1,.4));f=F*z**(N+d*np.sin(np.log(r/16)));err=max(abs(np.log(f/F)+N*np.log(r/16)));assert err>J
 print('max ratios',maxrat,'max finite background discrepancy',maxref)
if __name__=='__main__':run()
~~~

Physical discriminator: independently calibrate stationary winding profile in a radial medium, measure r^N f and local logarithmic slope at increasing radii, together with scalar response. Nonzero asymptotic r^N f and bounded r^(2N+2) a are required under the stated model, not evidence of an emergent arithmetic label; N is prepared topology. Compare off-power profiles and random controls. Restore r in units ell, scalar gap c/ell; slope is dimensionless. Manager audit: check flux signs, comparison constants and asymptotic upgrade. Next obtain a validated infinite stationary BVP (or a posteriori exterior existence/uniqueness from finite boundary values), then bound core-to-stable-line mismatch using PG158. No change to prior files, protected workflows, gates, board or schedules.
