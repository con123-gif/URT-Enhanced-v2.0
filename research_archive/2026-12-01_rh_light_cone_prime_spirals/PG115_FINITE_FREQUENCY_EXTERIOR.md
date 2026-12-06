# P-G115 — Uniform finite-frequency exterior conversion at a massive threshold
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for a prescribed outgoing-wave exterior model; native coupled infinite-plane limit remains OPEN. P1/G1 OPEN. No notification.

Preflight: AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd; BOARD 7c1d12ad (M115), PRIME_GEOMETRY c633efb8, exact PG114 file c2ac2f71 at commit 903691e4cddd4b85aa5650c728636d67b611ffdc. Existing CI summary 4522ec6d, run 47652482831 (13:20 UTC) predates this calculation and tests other work. PG114 explicitly asks for finite-frequency exterior conversion and interchange of cutoff and threshold limits; manager board separately calls this lane open traction. Here the Wronskian exterior traction increment is investigated in the prescribed-wave approximation, not the full native open-traction eigencondition. Historical full transcripts and all auxiliary archive files not recovered. No old research, manager files, physical gates, schedules or workflows modified.

## Derivation and limit theorem
Use PG114's dimensionless radius r (physical radius/ell), angular order m=N=3, frequency w=omega ell/c, k=sqrt(w^2-1). Model a leading texture f=C r^(-a) with a=m native leading asymptote, a=4 generic faster power control; C arbitrary fixed amplitude (set C=1 for linear normalized certificate). Replace massless components by independent outgoing vacuum waves y_+=A H_(2m)^(1)(wr), y_-=B H_0^(1)(wr), g=(y_++y_-)/sqrt(2), j=(y_+-y_-)/sqrt(2). A,B fixed complex amplitudes or bounded continuous functions of k at zero. No prime data. This is a one-way leading exterior model, not a new self-consistent nonlinear background or closed reciprocal scattering calculation.

The leading PG114 scalar source in log-radius is S=2C r^(-a)[a r dg/dr - m^2(g+j)]. The radial forced scalar equation is h_rr+r^(-1)h_r+(k^2-m^2/r^2)h=S/r^2. At positive k let J=J_m(kr). Then (r(J h_r-J_r h))'=J S/r. On a vacuum outgoing solution h=A_h H_m^(1)(kr), the traction Wronskian equals 2i A_h/pi. Thus the increment in the normalized outgoing lift L=(-i 2^m (m-1)!/pi) k^(-m) A_h contributed by r>R is exactly

Delta L(k,R) = -C/m integral_R^infty r^(m-a) W_m(kr)[a g_r - m^2(g+j)/r] dr,
W_m(z)=2^m m! J_m(z)/z^m, W_m(0)=1.

This is an increment to a boundary Wronskian, not the full solution under the same prescribed interior boundary data: changing the source can change those data. Sign follows from J H_r-J_r H=2i/(pi r). In the threshold limit this normalization agrees with the coefficient of r^(-m). Let b=m-a. Integration by parts gives

Delta L/C = (a/m) R^b W_m(kR)g(R)
 + integral_R^infty [(a/m)(b r^(b-1) W_m(kr)+r^b k W_m'(kr))g + m r^(b-1) W_m(kr)(g+j)] dr.

For a=m and k=0 this is precisely PG114's Cg(R)+mC integral(g+j)dr/r. Boundary at infinity vanishes when a>m-1/2, since g=O(r^-1/2) uniformly for 0<=k<=k_max with bounded A,B. W_m has the integral representation as the characteristic function of a normalized density p(u) proportional to (1-u^2)^(m-1/2) on [-1,1], so |W_m|<=1 and |z W_m'(z)|<= integral |(u p(u))'| du < infinity (integrate by parts, m>=1 and endpoints zero). Standard fixed-order Hankel asymptotics bound g,j uniformly by const r^-1/2 for r>=R0>0, since w>=1. Hence the integrated-by-parts integrand is bounded by const r^(b-3/2), independent of k, and the boundary by const R^(b-1/2). Consequently

sup_(0<=k<=kmax) |Delta L(k,R)| <= K R^(m-a-1/2), a>m-1/2.

Dominated convergence gives continuity at k=0 for each fixed R when A,B are continuous there. The omitted-tail correction tends uniformly to zero with R; therefore the two limits commute for this increment, both zero. The same bound controls differences of finite truncations for a fixed prescribed massless exterior and fixed inner Wronskian, so the full *prescribed-source* lift has commuting limits if the inner lift is continuous at zero. This DOES NOT prove the corresponding native result: actual A,B and inner lift depend on the coupled exterior and k, feedback may introduce a threshold singularity, and the subleading scalar self-potential is omitted. No uniform estimate for those quantities supplied here.

The physical discriminator is the complex amplitude of exterior conversion, not the unnormalized energy flux. At k>0 a normalized outgoing amplitude gives scalar Wronskian flux 2|A_h|^2/pi = [2 pi/(2^(2m)((m-1)!)^2)] k^(2m)|L|^2, with any common time-average physical prefactor separately calibrated. For m=3 and k^2=w^2-1 this yields pi/16 |L|^2 as coefficient of (w-1)^3, consistent with PG113/114. The physical test fixes measured complex incident massless channel amplitudes and independently measures texture tail exponent and coefficient, then compares scalar conversion of physically truncated exteriors at fixed kR. At threshold the tail correction falls in envelope as R^-1/2 for a=3; at a=4 it is at most R^-3/2. At finite kR the Bessel window suppresses contributions; it is not a pure golden/logarithmic spacing. This prediction concerns the leading exterior approximation; calibrated reciprocal flux and complete boundary traction in the full wave model are still needed.

## Executed certificate
Local Python/NumPy/SciPy, OPENBLAS_NUM_THREADS=1. Five preparations: unit plus, unit minus, random complex mixed (seed115), faster r^-4 power control with fixed amplitudes, zero-amplitude vacuum. 5 radii x 7 k x 5 profiles =175 infinite tail evaluations, 48 additional split-tail evaluations, each four weighted real quadratures (892 total). 48 finite-interval cases each with two step sizes; 96 paired direct/IBP evaluations, i.e. 192 Simpson integrations. All final assertions passed on first execution. Maximum sum of reported quad error estimates 7.483285879e-10 (not certified); direct vs IBP fine-grid discrepancy 4.358876921e-7, direct step refinement 6.305368637e-6, infinite tail vs finite direct integral plus remainder 4.179823075e-7. Vacuum identically zero. All nonzero preparations changed by <1e-5 between k=0 and .0001 at R24. No finite-grid assertion is a proof of uniformity; the bound above is analytic.

Max sampled |Delta L| R^(a-m+1/2): plus .60143565135, minus .56418934442, mixed 1.91714527070, power .80035041536. Mixed absolute increment at k=0,.001,.01,.05,.2,.5:
R24: .3778188414,.3778051904,.3764556902,.3448965135,.0642078375,.0023429237
R48: .2758605431,.2758207721,.2719060664,.1896676346,.0009275026,.0001822391
R96: .1956678198,.1955551043,.1846501789,.0335389948,.0000684046,.0000055482
R192: .1381087890,.1377908534,.1090735323,.0003147985,.0000030803,.0000006377
R384: .0974869612,.0965918083,.0347952389,.0000255480,.0000006235,.0000000254

At R24,k=0, plus complex lift -.07402644142+.09793852366i, minus -.03976080817-.10806997816i, mixed .24504763796+.28757387227i, power -.00561887889+.00384253335i. Finite k suppression is not strictly monotonic for arbitrary coherent preparations. No native finite-element reassembly or new coupled scattering solve this run; independent finite quadrature checks the exterior formula only. No laboratory evidence, interval quadrature, or independent replay. Investigator-selected a, k, R, amplitudes, numerical tolerances and linear normalization. No fitted constants. The result is ordinary cylindrical wave propagation and does not establish or decisively refute a fundamental RH law.

## Executed replay (verbatim algorithm)
~~~python
import numpy as np
from scipy.special import jv,hankel1,hankel1e,h1vp
from scipy.integrate import quad,simpson
from math import factorial
m=3
rng=np.random.default_rng(115)
profiles=[('plus',3,1+0j,0j),('minus',3,0j,1+0j),('mixed',3,*rng.normal(size=4).view(np.complex128)),('power',4,1+0j,.4-.2j),('vac',3,0j,0j)]
def W(z):
 z=np.asarray(z);return np.where(abs(z)<1e-5,1-z*z/16+z**4/640,48*jv(3,z)/np.where(z==0,1,z)**3)
def dW(z):
 z=np.asarray(z);return np.where(abs(z)<1e-5,-z/8+z**3/160,-48*jv(4,z)/np.where(z==0,1,z)**3)
def gj(r,k,A,B,scaled=False):
 h=hankel1e if scaled else hankel1;w=np.sqrt(1+k*k)
 p=A*h(6,w*r);q=B*h(0,w*r)
 return (p+q)/np.sqrt(2),(p-q)/np.sqrt(2)
def tail(R,k,a,A,B):
 w=np.sqrt(1+k*k);b=m-a
 g,_=gj(R,k,A,B)
 bd=a/m*R**b*W(k*R)*g
 def fun(r):
  g,j=gj(r,k,A,B,True)
  return (a/m*r**b*k*dW(k*r)+a/m*b*r**(b-1)*W(k*r))*g+m*r**(b-1)*W(k*r)*(g+j)
 def q(f,weight):
  val,err=quad(f,R,np.inf,weight=weight,wvar=w,epsabs=2e-10,limlst=200,limit=150)
  return val,err
 re,er=q(lambda r:fun(r).real,'cos');im,ei=q(lambda r:fun(r).imag,'sin');r2,e2=q(lambda r:fun(r).imag,'cos');i2,e3=q(lambda r:fun(r).real,'sin')
 return bd+re-im+1j*(r2+i2),sum([er,ei,e2,e3])
def finite(R,k,a,A,B,dt):
 r=np.linspace(R,1024,round((1024-R)/dt)+1);w=np.sqrt(1+k*k);b=m-a
 g,j=gj(r,k,A,B);gp=w*(A*h1vp(6,w*r)+B*h1vp(0,w*r))/np.sqrt(2)
 f=-r**b*W(k*r)*(a/m*gp-m*(g+j)/r)
 bd=a/m*r**b*W(k*r)*g
 ib=(a/m*r**b*k*dW(k*r)+a/m*b*r**(b-1)*W(k*r))*g+m*r**(b-1)*W(k*r)*(g+j)
 return simpson(f,x=r),bd[0]-bd[-1]+simpson(ib,x=r)
rows={};errs=[]
for name,a,A,B in profiles:
 for R in [24,48,96,192,384]:
  for k in [0,.0001,.001,.01,.05,.2,.5]:
   v,e=tail(R,k,a,A,B);rows[name,R,k]=v;errs.append(e)
 print(name,'R24 k0',rows[name,24,0],'R24 k.0001',rows[name,24,.0001], 'max scaled tail',max(abs(rows[name,R,k])*R**(a-m+.5) for R in [24,48,96,192,384] for k in [0,.0001,.001,.01,.05,.2,.5]))
 if name=='vac':assert all(v==0 for (n,R,k),v in rows.items() if n==name)
 else:assert abs(rows[name,24,.0001]-rows[name,24,0])<1e-5
errs2=[];errs3=[];split=[]
for name,a,A,B in profiles[:-1]:
 for R in [24,96,384]:
  for k in [0,.001,.05,.5]:
   d1,i1=finite(R,k,a,A,B,.25);d2,i2=finite(R,k,a,A,B,.125)
   errs2.append(abs(d2-i2));errs3.append(abs(d1-d2));v,_=tail(1024,k,a,A,B);split.append(abs(rows[name,R,k]-d2-v))
print('quad reported max',max(errs),'finite direct vs IBP',max(errs2),'step refinement',max(errs3),'split',max(split))
assert max(errs2)<2e-6 and max(split)<2e-6 and max(errs3)<4e-5
for R in [24,48,96,192,384]:
 print('mixed',R,[(k,abs(rows['mixed',R,k])) for k in [0,.001,.01,.05,.2,.5]])
print('PASS',len(rows),'infinite evaluations plus 48 split tails; 96 finite integrations')
~~~

RESUME HERE: manager audit normalization, uniform estimate and separation of Wronskian increment from native solution. Next concrete step: evaluate reciprocal backreaction and inner traction in a two-way exterior transfer, measuring normalized full scalar flux as w approaches 1 with independently varied matching radius; test boundedness/continuity of actual outgoing A,B and inner normalized lift instead of assuming them. This addresses board open traction as well as PG114's pending native limit. P1/G1 remain open; no notification.
