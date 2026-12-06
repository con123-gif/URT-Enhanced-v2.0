# P-G116 — Reciprocal exterior threshold response and local backreaction
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact finite-dimensional resolvent identity and executed finite-model comparison; native infinite-plane threshold limit OPEN. P1/G1 OPEN. Manager handoff M116+. No fundamental-discovery notification.

Preflight: AGENTS, RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL, BOARD live M116 (Prime Geometry open traction), PG97/108/110/113/114/115 read; PG115 exact preceding commit 195d2285716b1214c7a70cfee7258f2a6f2c945b. Latest CI summary 2026-12-06T14:17:15Z run 47657444256, ce92c73, predates this calculation; all Cathedral gates open. Historical complete transcripts and exhaustive archive not recovered. Separate RH project only; no board, previous files, schedules, physical gates or protected workflows changed.

## Exact reciprocal discriminator

PG115's prescribed outgoing vacuum fields do not determine the actual feedback on the interior. In the PG108 finite reciprocal quadratic model, use dimensionless w=sqrt(1+k^2), m=N=3 and fixed outer radius R*=384. Let A=K-w²M-E D E^T, D the symmetric outgoing traction, and Ac the same operator with all material coefficients outside radius c made vacuum, on the SAME grid with the SAME outer boundary. Both matrices are complex symmetric, not Hermitian. V=A-Ac=K-Kc-w²(M-Mc) is real symmetric and supported in the changed exterior element blocks. The three compact force columns F are unchanged because their support is inside c. If both inverses exist, X=A^-1 F, Y=Ac^-1 F. Then X-Y=-Ac^-1 V X, so the exact reciprocal local response identity is

G-Gc = -Y^T V X,   G=F^T X, Gc=F^T Y.

No complex conjugation on Y in this bilinear identity. A useful bound is ||G-Gc|| <= ||P Y|| ||P V P|| ||P X||, where P selects the exterior element support, using compatible operator norms. This does not bound the normalized remote massive amplitude by the same small number. Its extraction amplifies the outer field by k^-3/H_3(kR*) or by R*³ at threshold. For the scalar component L=(-16 i/pi)k^-3 A_h (m=3), its outward flux is exactly (pi/128) k^6 |L|², with common harmonic time-average prefactor not included; near w=1 this is (pi/16)(w-1)^3 |L|². The coefficient pi/16 |L(k)|² at nonzero k below is a diagnostic, NOT flux itself.

Physical prediction: at fixed sample and source, change only texture beyond a calibrated radius, compare complex local source response G and far outgoing scalar conversion separately. For the same outer radius and mesh, weak change in local response may coexist with an order-one fractional change in threshold-normalized remote conversion. This is not evidence for a new conservation law: flux still obeys the exact optical balance. Test using vacuum, scalar-only power/random pin controls and physically truncated texture. A small local response variation alone cannot certify the full threshold radiation amplitude.

## Executed receipt

Local Python/NumPy/SciPy, OPENBLAS_NUM_THREADS=1. One PG97 background BVP on [-13,log(1536)] per script, N=m=3, lambda=.7. PG108 regularized two-point quadrature and leading core traction, hybrid log/linear radial grid, PG110 three compact mass-normalized forcing profiles. First script: 20 configurations x 6 k =120 sparse solves/360 source RHS, k=0,.0001,.001,.005,.02,.1; 30 two-channel PG115 tail evaluations, 240 weighted quadratures. Full reciprocal equations solved up to each cutoff; PG115 correction beyond cutoff still one-way. Second script: 18 same-grid full/cut pairs, 36 sparse solves/108 RHS; dx=.025,.0125; c=24,48,96; k=0,.005,.1. Both scripts completed, all optical and bilinear-identity assertions passed. Maximum first-script optical discrepancy 1.039895997e-12; maximum second-script normalized bilinear identity residual 1.176947190e-12. No fitting.

Native R=24,48,96,192,384 at dx=.025, third source threshold pi/16|L|² raw / PG115 corrected:
24 31.22063818 / 22.29306554
48 8.74095447 / 22.28409328
96 30.58893597 / 22.28862714
192 14.58803257 / 22.28054612
384 29.42152167 / 22.28047929
Fine dx=.0125 at R24,96,384 corrected: 22.30368448,22.29726706,22.29526255.

At fixed k, compare full vector of three complex scalar lifts to corrected R384 coarse reference. R24 raw relative error at k=0,.005,.1: .31382682,.31358004,.22620972; corrected .000284555,.000285213,.000338440. Across all 24 native smaller-R/frequency comparisons corrected error <=.000339; coarse/fine R384 corrected error <=.000419. Corrected third source R384 diagnostic B(k) for k=0,.0001,.001,.005,.02,.1: 22.28047929,22.28047822,22.28037297,22.27782122,22.23794818,21.19094641. Power/random pins R24 corrected complex error vs corresponding R384 <.000497 at k=0,.005,.1; vacuum error <.000034. These are finite samples, not a uniform convergence theorem.

Critical caution: comparing outgoing massless A,B from different radii on the coarse grid gives phase differences as high as .038 relative; refining R384 changes A,B by .0295 to .0299. Vacuum propagation dispersion thus prevents certified massless amplitude convergence. On the SAME outer radius/grid the direct reciprocal cut experiment avoids this error. At dx=.0125, k=0:
c=24: relative Frobenius local G change 2.4590841e-5; outgoing massless A,B change 3.7737839e-5; normalized scalar L change .28391277.
c=48: 2.3720010e-7; 4.5144878e-7; .27858895.
c=96: 2.6454237e-9; 3.2118220e-9; .13727528.
At k=.1, c=24: 5.0241686e-5; 8.4376691e-5; .22617325.
c=48: 1.8871655e-6; 2.9836999e-6; .03972265.
c=96: 1.1009593e-7; 1.4540727e-7; .00041888435.
Coarse same-grid local changes at threshold 2.4593626e-5,2.3714413e-7,2.6475067e-9; fine confirms separation. At k=0 scalar L is a threshold lift, not actual propagating power (zero at k=0). Near-threshold positive k=.005 the same-grid c24 fine local change 2.4630417e-5, scalar lift change .28843114. Thus the separation is also present in an open radiation channel. No universal arithmetic signature; ordinary outgoing-wave coupling accounts for the observed separation.

## Reproduction delta

Executed scripts reconstructed PG97 background and assembly plus PG108 regularized form, PG110 profiles and PG113 response. In background use R=768 (outer BVP at 2R=1536), inner=-12, shared for each script. In PG108 form use Q0,M0 from vacuum branch, then in nonvacuum form apply cut mask after adding pin: Q=np.where(exp(x)>cut,Q0,Q); M similarly, only when cut is not None. No physical pin change inside c. In assemble return x,emb(K,D,0),M, full matrices. The following is the response and tail implementation, transcribed from executed script; combined multi-note extraction not independently replayed.

~~~python
import numpy as np
from scipy.special import jv,hankel1,hankel1e,h1vp
from scipy.integrate import quad
from scipy.sparse.linalg import splu
N=m=3;lam=.7;inner=-12
U=np.array([[1,1,0],[1,-1,0],[0,0,np.sqrt(2)]])/np.sqrt(2)
def solve(x,K,M,k):
 R=np.exp(x[-1]);w=np.sqrt(1+k*k);z=w*R;hs=np.array([hankel1(l,z) for l in [6,0]])
 ds=[z*h1vp(l,z)/h for l,h in zip([6,0],hs)]
 if k==0:d=-3+0j;factor=R**3
 else:
  h=hankel1(3,k*R);d=complex((k*R*h1vp(3,k*R)/h).real,2/(np.pi*abs(h)**2));factor=-16j/np.pi/k**3/h
 ds=np.array([*ds,d]);F=M@profiles(x,M);A=emb(K-w*w*M,-U@np.diag(ds)@U.T,K.shape[0]-3)
 X=splu(A).solve(F.astype(complex));Y=U.T@X[-3:];G=F.T@X;rad=Y.conj().T@np.diag(ds.imag)@Y
 err=np.linalg.norm(G.imag-rad.real)/max(np.linalg.norm(rad.real),1e-30);assert err<1e-7
 return X,Y[2]*factor,Y[:2]/hs[:,None],G,err
def W(z):return 1-z*z/16+z**4/640 if abs(z)<1e-5 else 48*jv(3,z)/z**3
def dW(z):return -z/8+z**3/160 if abs(z)<1e-5 else -48*jv(4,z)/z**3
def tail(R,k):
 w=np.sqrt(1+k*k);out=[]
 for l in [6,0]:
  bd=W(k*R)*hankel1(l,w*R)/np.sqrt(2)
  def fun(r):return (k*dW(k*r)+(6 if l==6 else 0)/r*W(k*r))*hankel1e(l,w*r)/np.sqrt(2)
  def q(f,weight):return quad(f,R,np.inf,weight=weight,wvar=w,epsabs=2e-10,limlst=200,limit=150)[0]
  out.append(bd+q(lambda r:fun(r).real,'cos')-q(lambda r:fun(r).imag,'sin')+1j*(q(lambda r:fun(r).imag,'cos')+q(lambda r:fun(r).real,'sin')))
 return np.array(out)
# Assemble using signature assemble(sol,R,dx,pin,cut=None) with the changes above.
# First experiment:
sol=background(N,lam,inner,768)
ks=[0,.0001,.001,.005,.02,.1];rs=[24,48,96,192,384]
tails={(R,k):tail(R,k) for R in rs for k in ks};rows={};mx=0
cases=[(R,.025,'none',None) for R in rs]+[(R,.0125,'none',None) for R in [24,96,384]]+[(R,.025,p,None) for p in ['power','random','vac'] for R in [24,96,384]]+[(384,.025,'none',R) for R in [24,48,96]]
for R,dx,pin,cut in cases:
 x,K,M=assemble(sol,R,dx,pin,cut);C=R**3*sol.sol(np.log(R))[0] if pin!='vac' and cut is None else 0
 for k in ks:
  X,L,AB,G,e=solve(x,K,M,k);L2=L+C*tails[R,k]@AB;mx=max(mx,e);rows[R,dx,pin,cut,k]=(L,L2,AB,G)
 print(R,dx,pin,cut,np.pi/16*abs(rows[R,dx,pin,cut,0][0][2])**2,np.pi/16*abs(rows[R,dx,pin,cut,0][1][2])**2)
for k in ks:
 ref=rows[384,.025,'none',None,k]
 for R in rs[:-1]:
  a=rows[R,.025,'none',None,k]
  print(k,R,np.linalg.norm(a[0]-ref[1])/np.linalg.norm(ref[1]),np.linalg.norm(a[1]-ref[1])/np.linalg.norm(ref[1]))
# Second experiment, same grid and matching boundary:
R=384;mx=0
for dx in [.025,.0125]:
 x,K,M=assemble(sol,R,dx,'none')
 for cut in [24,48,96]:
  y,Kc,Mc=assemble(sol,R,dx,'none',cut);assert np.array_equal(x,y)
  for k in [0,.005,.1]:
   X,L,AB,G,e=solve(x,K,M,k);Y,Lc,ABc,Gc,ec=solve(y,Kc,Mc,k)
   V=K-Kc-(1+k*k)*(M-Mc);assert np.max(np.abs((M@profiles(x,M))-(Mc@profiles(x,Mc))))<1e-13
   pred=-Y.T@(V@X);diff=G-Gc;err=np.linalg.norm(diff-pred)/max(np.linalg.norm(G),1e-30);mx=max(mx,err)
   print(dx,cut,k,np.linalg.norm(diff)/np.linalg.norm(G),err,np.linalg.norm(AB-ABc)/np.linalg.norm(AB),np.linalg.norm(L-Lc)/np.linalg.norm(L))
   assert err<1e-9
print(mx)
~~~

Limitations: investigator-selected material coupling, winding, source profiles, frequencies, radii, mesh and tolerance. Pins are material controls not independent random arithmetic models. Finite cutoff, approximate outgoing vacuum matching and near-core regularity; no uniform inverse bound or native two-way infinite exterior theorem. No independent CI replay, laboratory validation, or logarithmic mode spectrum. The numerical comparison is strong model-specific evidence, not a substantial new fundamental discovery or decisive falsification of general RH-as-physics. No notification.

RESUME HERE: manager audit exact reciprocal identity, distinction between local response and normalized outgoing power and factor pi/128. Next derive a two-way exterior DtN map at fixed inner radius with independent tail error bounds (or test on a dispersion-free vacuum Green basis). Avoid further routine radius sweeps. P1/G1 OPEN.
