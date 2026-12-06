# P-G113 — Massive threshold channel law and nonconverged native coefficient
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact matched finite-interior channel law and numerical tests. Native continuum amplitude OPEN; P1/G1 OPEN. Manager handoff M113+. No fundamental-discovery notification.

Preflight: root AGENTS a45bff80; state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd; BOARD live blob 73f331ab (M113, open traction). CI summary 13cee29c run 47641804036 at 11:24:47 UTC predates this result, all physical gates open. Exact PG97 528b4f0a1a4c7e5711825f8d203960e7be556122, PG108 717f91afb6a7d2aa891b26c5a8fc439cdf0221f6, PG110 db394a012a315f6b92192c6769a3bf28bad542db, PG111 86ce7acfded684099e7bdc6c0e5782d57e9e9b53, PG112 c37729cefb1c1b225dcd5fb200c107232ccf1ba6 inspected. PG112 specifically leaves massive threshold unmeasured. Prior full transcripts and exhaustive archive not retrieved. No old gates, workflows, queues, schedules or peer files modified.

## Exact scoped physical prediction
Use the PG108 coupled angular Hessian with vacuum exterior matching at radius R. Dimensionless radius r/ell and angular frequency w=omega ell/c, gap w=1. For positive integer angular order m, exterior scalar radial wave satisfies Bessel equation with z=R sqrt(w²-1). Retarded logarithmic traction d_m=z H_m^(1)'(z)/H_m^(1)(z). Wronskian J_m Y_m'-J_m' Y_m=2/(pi z) gives Im d_m=2/(pi |H_m^(1)(z)|²) exactly. As z decreases to zero, H_m~ -i 2^m (m-1)!/(pi z^m), d_m tends to -m, and
Im d_m ~ 2 pi z^(2m)/(2^(2m) ((m-1)!)²).
No subtraction of nearly real complex numbers is needed. Massless orders m+N, |m-N| remain open and complex at w=1. Let A=K-w²M-E U diag(d) U^T E^T, X=A^-1 F, Y=U^T E^T X, where F is real, E injects the three outer nodes and U is PG108's channel rotation. If A(1) with massive traction -m is invertible, continuity of inverse implies for any fixed compact real source F_j,
Q_mj(w) = Im d_m |Y_mj|²,
lim_(delta down to 0) Q_mj(1+delta)/delta^m = B_j = 2 pi R^(2m) |Y_mj(1)|²/[2^m ((m-1)!)²].
This is one positive channel contribution to diagonal Im(F^T X), not a total spectral shift or physical retained energy. Frequency-domain outward time-averaged power for harmonic forcing is proportional to w Q_mj (with normalization determined by forcing); w approaches a nonzero gap and leaves exponent unchanged. If the overlap vanishes, the leading coefficient is zero; a threshold pole invalidates this simple prediction. Invertibility at real threshold is not assumed for all systems: only the numerical threshold solve is tested here, no certified inverse bound. The law is exact at fixed matched finite interior under the stated nonsingularity hypothesis; extrapolating radius or interchanging w->1 and R->infinity is not justified.

Conditional frequency-filtered sine response: for a smooth cutoff supported near w=1 and equal to one at the threshold, if the channel density is B_j delta^m + remainder whose (m+1)th derivative is integrable with all lower endpoint derivatives through order m zero, repeated integration by parts yields (2/pi) B_j m! t^(-m-1) sin(t+(m+1)pi/2) plus o(t^(-m-1)). This is the separately channel-resolved spectral contribution, not the full local free decay. Open massless channels can themselves acquire threshold nonanalyticities via Re d_m (integer-order logarithms), and massless and other pole contributions need not be small. No time-domain exponent claimed measured. Physical test: excite one compact source at frequencies progressively approaching the scalar mass gap from above and measure outgoing scalar-channel flux independently of massless flux; vary angular harmonic m at fixed gap. Ordinary cylindrical geometry predicts integer-order onset m, hence not universal half power. To test full native noncompact model, independently calibrate exterior medium and ensure coefficient stability as matching radius increases.

Independent vacuum check: for h-only source p(r) normalized in r dr, vacuum Im G=pi/2 [integral r p(r) J_m(kr) dr]^2 from regular/outgoing Green kernel i pi J_m(kr_<) H_m^(1)(kr_>)/2. Expanding J_m gives B_vac = pi [integral r^(m+1)p(r)dr]^2/[2^(m+1)(m!)²] independently of matching radius. This provides a separate continuum normalization test.

## Executed local receipt
Container NumPy/SciPy, OPENBLAS_NUM_THREADS=1. Same background N=3 lambda=.7, inner=-12, PG108 regularized form/hybrid grid, PG110 three compact unit-mass velocity/readout profiles. Native m=3; vacuum m=1,2,3 to vary angular order without changing gap. 15 completed configurations, each one threshold and six above-threshold solves at delta=1e-3,1e-4,1e-5,1e-6,1e-7,1e-8: 105 sparse complex solves, 315 source RHS, plus three independent vacuum quadrature coefficients (six scalar quadratures). All per-solve optical assertions <1e-7 and last-ratio assertions <.001 passed. Maximum relative optical discrepancy 1.029e-12. No fits to data; coefficient calculated at threshold, then tested at independent frequencies.

Rows R,dx,pin,m; coefficient B for third h-source; ratio Q/(B delta^m) at delta=1e-3 and 1e-8:
24,.025,none,3: 31.22063820; .97225882,.999999695
24,.0125,none,3: 31.28059274; .97220287,.999999695
24,.00625,none,3: 31.29559486; .97218891,.999999695
36,.0125,none,3: 15.33564349; 1.04339755,1.000000409
36,.00625,none,3: 15.34874959; 1.04326108,1.000000408
48,.0125,none,3: 8.767285694; 1.31760128,1.000003302
72,.0125,none,3: 15.41150242; 1.15426470,1.000001316
96,.0125,none,3: 30.51439783; .77692785,.999995818
24,.0125,power,3: 30.99899172; .97204939,.999999693
24,.0125,random,3: 30.97299990; .97204919,.999999693
24,.0125,vac,3: 91.43563156; .99780394,.999999960
36,.0125,vac,3: 91.43556955; .99780411,.999999960
72,.0125,vac,3: 91.43553234; .99780437,.999999960
24,.0125,vac,1: 70.08946454; .99366026,.999999930
24,.0125,vac,2: 117.64396250; .99625111,.999999950

Vacuum continuum quadrature B for m=1,2,3: 70.07781724336742,117.62151911167334,91.41568910964077; discrepancy <.022% for the finite samples. Native coefficient is nearly mesh stable at fixed R but varies by factor >3.5 across the tested radii, nonmonotonically. Vacuum coefficient stays within about 1.1e-6 relative across R=24,36,72 at dx=.0125. Thus the native amplitude is NOT a demonstrated infinite-plane coefficient. This is a substantive matching-radius obstruction, not evidence of anomalous arithmetic physics. Relative agreement within fixed R of the threshold formula does not establish uniform continuum expansion. Tiny channel powers (e.g. 3.12806e-23 at delta=1e-8 for native R24) were computed directly as nonnegative flux, not by subtracting O(1) total Im G. At R24 dx=.0125 native B for g/j/h sources 207.87591638,123.76578013,31.28059274. Vacuum g/j coefficients are zero analytically and tiny nonzero from roundoff; do not interpret numerical tiny values physically.

## Reproduction delta (extraction package not separately rerun)
Reuse PG97 background and assembly polarization loops with PG108 regularized form (same pins), hybrid grid, unsliced full matrices, inner regularity embedding and U/emb. Return x,K,M (including endpoints). Use PG110 profiles. The exact executed threshold experiment core:
~~~python
import numpy as np
from scipy.special import hankel1,h1vp
from scipy.sparse.linalg import splu
from math import factorial
def run(R,dx,pin,m):
 N=3;lam=.7;inner=-12
 sol=background(N,lam,inner,R);x,K,M=assemble(sol,N,lam,m,R,dx,inner,pin);F=M@profiles(x,M)
 def response(w):
  z=w*R;ds=[z*h1vp(l,z)/hankel1(l,z) for l in [m+N,abs(m-N)]]
  k=R*np.sqrt(max(0,(w-1)*(w+1)))
  if k==0:ds.append(complex(-m))
  else:
   h=hankel1(m,k);ds.append(complex((k*h1vp(m,k)/h).real,2/(np.pi*abs(h)**2)))
  ds=np.array(ds);A=emb(K-w*w*M,-U@np.diag(ds)@U.T,K.shape[0]-3)
  X=splu(A.tocsc()).solve(F.astype(complex));Y=U.T@X[-3:];G=F.T@X
  rad=Y.conj().T@np.diag(ds.imag)@Y
  err=np.linalg.norm(G.imag-rad.real)/max(np.linalg.norm(rad.real),1e-30)
  assert err<1e-7
  return Y,ds,err
 Y,ds,err=response(1.);coef=2*np.pi*R**(2*m)/(2**m*factorial(m-1)**2)*np.abs(Y[2])**2
 assert coef[2]>0
 print('CASE',R,dx,pin,m,'coef',coef.tolist(),flush=True)
 errmax=err;rows=[]
 for delta in [1e-3,1e-4,1e-5,1e-6,1e-7,1e-8]:
  Y,d,err=response(1+delta);errmax=max(errmax,err)
  val=d[2].imag*np.abs(Y[2])**2
  ratio=val[2]/(delta**m*coef[2]);rows.append((delta,ratio,val[2]))
 assert abs(rows[-1][1]-1)<.001
 print('ROWS',rows,'max optical error',errmax,flush=True)
 return coef[2],errmax
for c in [(24,.025,'none',3),(24,.0125,'none',3),(36,.0125,'none',3),(24,.0125,'power',3),(24,.0125,'random',3),(24,.0125,'vac',3),(24,.0125,'vac',1),(24,.0125,'vac',2),(24,.00625,'none',3),(36,.00625,'none',3),(48,.0125,'none',3),(72,.0125,'none',3),(96,.0125,'none',3),(36,.0125,'vac',3),(72,.0125,'vac',3)]:run(*c)
from scipy.integrate import quad
from math import pi
for m in [1,2,3]:
 p=lambda r:max(0,1-((r-3.5)/1.8)**2)**4
 norm=quad(lambda r:r*p(r)**2,1.7,5.3,epsabs=1e-12)[0]
 a=quad(lambda r:r**(m+1)*p(r),1.7,5.3,epsabs=1e-12)[0]/norm**.5
 print(m, pi*a*a/(2**(m+1)*factorial(m)**2))
~~~

The executed standalone used exact PG108 form, PG97 assembly with full matrix shape and PG108 inner embedding; the extracted multi-note package was not rerun separately. No CI replay or laboratory experiment. Investigator-selected lambda, angular sector, source profiles, pins, radii and frequencies; no zeta or measured values. Floating point; no interval certification or independent time-domain experiment. Power/random are scalar pin controls, not random arithmetic spectra.

RESUME HERE: manager may audit Wronskian coefficient and vacuum normalization. Do not declare a native t^-4 tail or fundamental law. Next isolate noncompact massless-to-massive coupling at threshold: compute exterior correction to the threshold lift (or integrate the coupled exterior with a converged tail model), test whether the observed nonmonotone R-dependence is due to truncating the long-range background. Compare vacuum, compactly truncated texture and full background at the same independently calibrated source. No further fixed-R exponent sweeps. P1/G1 open. Preserve prior evidence.