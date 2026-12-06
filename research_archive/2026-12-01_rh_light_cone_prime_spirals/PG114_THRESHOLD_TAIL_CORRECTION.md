# P-G114 — Long-range derivative coupling explains threshold matching-radius oscillations
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact scalar identity and executed finite-model correction; native infinite-plane threshold coefficient remains conditional. P1/G1 OPEN. Manager handoff M114+. No fundamental-discovery notification.

Preflight: AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD live 2118fec6 (M114; open traction assigned here), CI summary 18eee368 run 47644880337 12:02:58 UTC predates work; all physical gates open. Recovered exact PG97 528b4f0a1a4c7e5711825f8d203960e7be556122, PG108 717f91afb6a7d2aa891b26c5a8fc439cdf0221f6, PG110 db394a012a315f6b92192c6769a3bf28bad542db and PG113 89bac29119da84735f6edef872bfb6e67954faaa. PG113 left factor >3.5 radius dependence. Historical full transcripts/exhaustive archive not retrieved. No old files, board, queues, workflows, schedules or gates changed.

## Exact threshold lift identity and independently derived exterior correction
Use PG108 form, x=log(r/ell), dimensionless w=omega ell/c, N=m=3, w=1. Primes are not inputs. Let f,v=f',a,b=a', e=exp(-2a), s=sin f,c=cos f. Outside compact forcing support the scalar row of the continuum equation is exactly
 h''-m²h = S = [2e(v²+N²s²)+pin]h -2e(v g'+N²sc g+Nsm j),
with primes here x derivatives and pin the scalar potential in PG108. The scalar mass cancels at w=1. Consequently
 d/dx [r^m(h'-mh)] = r^m S.
For a vacuum-matched solution at R, h'=-mh, so L_R=R^m h(R) is its decaying coefficient in the truncated model. For an actual infinite exterior with the required decay and convergence of the scalar moment, L_infty= -(1/(2m))lim r^m(h'-mh). The exact identity gives the exterior increment -1/(2m) integral_R^infty r^m S dx, if evaluated on the actual infinite-domain solution and its actual boundary derivative (which need not equal the truncated one). This distinction is essential.

For leading texture tail f=C r^(-N), v=-N f, e=1 and m=N, replace exterior massless waves by their outgoing vacuum continuation with boundary values measured in the finite solve. Neglect subleading texture/pin terms and feedback to the interior. Then
 Delta L ~ C g(R) + NC integral_R^infty (g+j) dr/r.
The first term follows by integrating -N C g' exactly with g(infty)=0. In U basis y_+=(g+j)/sqrt(2), order m+N=6, so
 L2 = L_R + C g(R) + NC sqrt(2) y_+(R)/H_6^(1)(R) * integral_R^infty H_6^(1)(r) dr/r.
Set C=R^N f(R) measured independently from the static BVP, not fitted. The Hankel tail integral is absolutely convergent; compute with oscillatory quadrature of exp(-ir) H_6^(1)(r)/r times sin/cos. The leading term can be large even for f tiny because extracting the coefficient multiplies by R^m. For a fixed outgoing amplitude, g(R)=O(R^-1/2), whereas the oscillatory integral correction is O(R^-3/2) by integration by parts using Hankel asymptotics. This is a leading exterior lift approximation, not an exact full coupled Dirichlet-to-Neumann map. The exact identity does not by itself bound the omitted changes in g,j,h or traction. Conditional physical discriminator: independently vary the radius where the texture is physically truncated; near the mass threshold the extrapolated outgoing scalar coefficient of the truncated sample oscillates with the massless boundary phase. Its leading complex correction is proportional to the measured transverse wave g(R) with independently measured tail C. Compare an exterior truly made vacuum at the same cut radius. The boundary response is complex amplitude, not signed stored energy. No arithmetic input or universal decay exponent.

## Executed receipt
Local Python NumPy/SciPy OPENBLAS_NUM_THREADS=1; PG97 BVP, PG108 regularized form, hybrid grid, PG110 compact M-normalized profiles, same PG113 threshold solver. One background BVP on [-13,log(768)] for all R (including controls); no fitted parameters. 28 first-stage sparse threshold solves (9 native coarse radii, 4 fine, 12 scalar pin/vacuum controls, 3 compactly cut textures); 21 repeated threshold solves with full Hankel-tail correction (9+4+8), each three RHS: 49 solves /147 RHS; 84 weighted real quadratures. Max relative optical balance discrepancy 1.047724e-12. All optical assertions and final radius-spread assertions passed. No independent interval quadrature or continuum proof. First-stage C ranged 100.84652638 to 100.84690816 at R24..384.

For third compact h profile report B=pi/16 |L|², B1 from L_R+Cg, B2 from L2. This is PG113's coefficient for truncated model, and a corrected lift proxy for untruncated model, not a measured above-gap flux for the full exterior.
R, dx=.0125, native; B, B1, B2:
24: 31.28059272,25.45023320,22.30368448
36: 15.33564349,23.94965874,22.29854022
48: 8.76728570,22.85136701,22.29633925
72: 15.41150247,21.88651974,22.29588900
96: 30.51439789,21.93008844,22.29726708
144: 27.21003345,22.49027911,22.29670289
192: 14.54674093,22.25805645,22.29523099
288: 21.30826071,22.37273511,22.29738747
384: 29.45174549,22.29313425,22.29525303
max/min across these nine: 3.56787651, 1.16282687, 1.00037916 (0.038% spread in B2). Fine dx=.00625 B2 at R24,48,96,192: 22.30634606,22.29939902,22.29942547,22.29891042. First two profiles at R192 coarse B2 146.49008683,69.59944646; fine 146.48839176,69.60928123. Third source B2 spread power control 1.00093846, random 1.00090064 (raw >3.57 each); R192 corrected 22.06179197,22.04339909 respectively. Vacuum (no correction) third coefficient 91.43563156 at R24 and 91.43552170 at R192; first two analytically decoupled, numerical roundoff only.

Causal localization control: set coefficients to exact PG108 vacuum for quadrature points r>cut (sharp change in quadratic operator, not a new self-consistent static soliton), but solve to fixed outer R192. For cuts 24,48,96 third B=31.27938088,8.76667328,30.51217685 respectively. These closely reproduce the corresponding direct truncated-domain values rather than the extended native R192 value 14.54674093. Therefore changing the material tail, not simply moving the outer boundary through an identical vacuum, reproduces the oscillation. Full tail correction collapses the oscillation in all three preparations without fitting any of them. This is strong evidence for ordinary derivative-coupled massless radiation as the origin of PG113's radius artifact. It does not establish an exact native threshold coefficient or RH-related physics.

## Reproduction delta (consolidated extraction not separately replayed)
Use PG97 background with R=384 once; PG108 form and hybrid FE assembly with unsliced matrix and inner embedding, returning x,K,M (PG113). Modify quadrature ff as below for sharp-cut control; use PG110 profiles. Both local scripts used these operations:
~~~python
# inside assemble, same two-point quadrature and polarization as PG108:
def ff(Y):
 q,mass=form(N,lam,xx,bg,m,Y,pin)
 if cut is not None:
  q0,m0=form(N,lam,xx,bg,m,Y,'vac')
  mask=np.exp(xx)>cut
  q=np.where(mask,q0,q);mass=np.where(mask,m0,mass)
 return q,mass
# after assemble:
import numpy as np
from scipy.special import hankel1,hankel1e,h1vp
from scipy.integrate import quad
from scipy.sparse.linalg import splu
def run(sol,R,dx,pin,cut=None,full=False):
 x,K,M=assemble(sol,3,.7,3,R,dx,-12,pin,cut=cut)
 F=M@profiles(x,M)
 ds=np.array([R*h1vp(l,R)/hankel1(l,R) for l in [6,0]]+[-3])
 A=emb(K-M,-U@np.diag(ds)@U.T,K.shape[0]-3)
 X=splu(A.tocsc()).solve(F.astype(complex));Y=U.T@X[-3:]
 G=F.T@X;rad=Y.conj().T@np.diag(ds.imag)@Y
 err=np.linalg.norm(G.imag-rad.real)/max(np.linalg.norm(rad.real),1e-30)
 assert err<1e-7
 C=R**3*sol.sol(np.log(R))[0];L=R**3*X[-1]
 L1=L+(0 if pin=='vac' or cut else C*X[-3])
 L2=L1.copy()
 if full:
  a=lambda r:hankel1e(6,r)/r
  def q(f,w):return quad(f,R,np.inf,weight=w,wvar=1,epsabs=1e-11,limlst=100)[0]
  integ=q(lambda r:a(r).real,'cos')-q(lambda r:a(r).imag,'sin')+1j*(q(lambda r:a(r).imag,'cos')+q(lambda r:a(r).real,'sin'))
  L2=L1+3*C*np.sqrt(2)*Y[0]/hankel1(6,R)*integ
 print(R,dx,pin,cut,C,L,L1,L2,np.pi/16*abs(L)**2,np.pi/16*abs(L1)**2,np.pi/16*abs(L2)**2,err)
 return L,L1,L2,err
sol=background(3,.7,-12,384)
rs=[24,36,48,72,96,144,192,288,384];rf=[24,48,96,192]
for R in rs:run(sol,R,.0125,'none')
for R in rf:run(sol,R,.00625,'none')
for pin in ['power','random','vac']:
 for R in rf:run(sol,R,.0125,pin)
for cut in [24,48,96]:run(sol,192,.0125,'none',cut)
rows=[run(sol,R,.0125,'none',full=True) for R in rs]
fine=[run(sol,R,.00625,'none',full=True) for R in rf]
for pin in ['power','random']:
 a=[run(sol,R,.0125,pin,full=True) for R in rf]
 for j in range(3):
  b=np.array([np.pi/16*abs(r[j][2])**2 for r in a]);print(pin,j,b.max()/b.min())
assert max(r[-1] for r in rows+fine)<1e-7
b1=np.array([np.pi/16*abs(r[0][2])**2 for r in rows]);b2=np.array([np.pi/16*abs(r[2][2])**2 for r in rows])
assert b1.max()/b1.min()>3 and b2.max()/b2.min()<1.1
~~~
Executed standalone used global N,m,lam,inner and signatures background(R), assemble(sol,R,dx,pin,cut=None), form(x,bg,Y,pin); extraction adapts these to PG97/108 signatures. No new CI registration or replay, no laboratory data. Investigator-selected texture/material parameters, profiles, radii, quadrature tolerance and spread test; no fitted coefficient.

RESUME HERE: manager audit exact scalar moment and leading correction sign. Next independently construct finite-frequency exterior conversion using a scalar Green function with the actual massless outgoing tail, then compare Q/(w-1)^m with B2 as R grows at fixed above-gap frequency and as w approaches gap; test whether the limits commute. Do not treat the corrected threshold proxy as an independently measured massive flux. P1/G1 open. No new fundamental law or decisive falsification of the broader RH hypothesis.