# A1/A2 — Physical holonomy quotient and conservative radiation threshold
20261209T162109Z. Conditional extension; no gate closure. Manager / Exact Certification review only; RH paused.

## Provenance and scope
Native NOV7 geometry blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348, research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py, recovered from Dec9 excitation replay and hash checked. Execute geometry prefix only, omit Delta and eta. Prior A2 142835Z and 152440Z private checkpoints, seven Dec8 principal reports, Dec9 replay README/contact report, original STATE/RESEARCH_STATE and relevant registry/programme excerpts and manager allocation 133500Z consulted. Manager latest 161309Z commit b190eb1bebc2ec10a73ed5998d8a3219501aee41 and J1 155741Z e593637c1e7b65a0f44e68762d95a1e011a9d1b4 full reports read; S2 160514Z bce0bc0bf904e02c128f5443623cba2679b148da header reviewed. Dec9 PDF not reread in this run. No independent laboratory test. Previous native pair-continuum Gram certification is still outstanding; this is a different local clock reservoir, not a proof of the previous recapture result. No fitted or target inputs. Inherit r=pi/e, 24 links, canonical Lorentzian time and equal unit kinetic coefficient from prior conditional A2. The latter two are extra assumptions. Here add a spatial nearest-neighbour chain of otherwise empty compact holonomies; unit relative spring strength is an explicit additional choice, not present in NOV7. No identification with Maxwell or Q161 gauge charge.

## Quotient inertia (A1)
For temporal link angles theta_j and independent positive link metric weights w_j, the kinetic cost is min over gradient shifts of sum w_j (dot theta_j)^2/2 at fixed total holonomy velocity dot Phi=sum dot theta_j. The cycle incidence image is exactly the zero-sum subspace. Lagrange multipliers or Cauchy-Schwarz yield horizontal velocities dot theta_j=dot Phi/[w_j sum_l(1/w_l)], hence I_Phi=1/sum_l(1/w_l). Equivalently introduce a temporal compensator and eliminate its algebraic equation in the pure link kinetic term. This does not assert that coupled matter Gauss constraints are solved. With the proposed q circle metric w_j=r², I_Phi=r²/N. In per-link coordinate d=Phi/N, I_d=N r². The unit choice yields I_Phi=0.05565440446061448. Gauge covariance alone does not choose this metric, scale, N, physical units, phase, 80/81 or 3/20. Weighted controls verify the exact harmonic-mean formula. In particular the prior per-clock-site rotor metric r² is consistent with the quotient after dividing total energy by N; do not replace per-link phase by total holonomy in the torque law.

## Autonomous conservative extension (A2)
Let ring 0 have two orthogonal real dark directions in native K=6 eigenspace killed by R (rank 3 numerically reconstructed; previous exact cube direction and sibling dark-space result). With coordinates x in R², p=xdot, no hidden source, a single winding k, and per-link displacement d_j from a flat spatial phase chart, take energy per clock site
 E=(|p|²+[6+2g(1-cos d_0)]|x|²)/2 + g sum_j dot d_j²/2 + (g/N²) sum_j [1-cos(N(d_{j+1}-d_j))], g=r².
Spatial link potential is the lowest cosine of the difference of total holonomies, with equal inertias and unit linearized wave speed in lattice units; its coefficient is an extension, not deduced. No drive, no friction, no resets. Varying gives xddot=-(6+2g(1-cos d_0))x and dddot_j=j_j-j_(j-1)-1_(j=0)|x|² sin d_0, where j_j=sin(N(d_(j+1)-d_j))/N and exterior bond flux zero. Energy and dark-plane angular momentum L=x1 p2-x2 p1 are exactly conserved; original U(1) charge zero on real field. The spatial term transports energy to a reservoir, not destruction of energy. Matter winding held fixed; large unwrapped d in nonlinear tests is not a fully compact gauge-invariant multiwinding matter theory. Golden phase not a selected fixed point. No waiting law because no jump process was introduced.

## Exact linear radiation solution
At d=0, x=A(cos(sqrt(6)t),sin(sqrt(6)t))/sqrt(2) is a prepared solution, constant norm squared kappa=A²/2. Linearization of phase decouples from the matter variation (derivative cos d zero). In an infinite half-line j>=0, phase acceleration = -H d, with H00=1+kappa, Hjj=2 (j>=1), offdiag=-1. This nonnegative bounded self-adjoint operator describes a wave reservoir with finite band omega∈[0,2]; a lattice has no exact sharp causal front. For complex z off [0,4], the uniform tail resolvent satisfies m=1/(z-2-m), taking the branch m~1/z. Thus core R(z)=1/(z-1-kappa-m(z)). The spectral measure in lambda=omega² has density sqrt(lambda(4-lambda))/(2pi[kappa²+(1-kappa)lambda]), 0<lambda<4. The only possible atom for kappa>=0 has decaying eigenvector u_j=C a^j; boundary and interior equations give a=1/(1-kappa). It exists exactly when kappa>2; lambda_b=kappa²/(kappa-1), core mass w=1-1/(kappa-1)². At kappa=0 or 2 the threshold solution is not square summable. The algebraic resolvent gives no singular continuous part (analytic away from finite branch points and poles, finite density on open band; any remaining singular measure supported on the two endpoints must be atomic, excluded by recurrence).
For local initial displacement d0 with zero velocities, d_0(t)/d0 is the cosine transform of that spectral measure. On changing variables lambda=4sin²(q/2), density dq=2sin²q/[pi(kappa²+(1-kappa)lambda)]. Riemann-Lebesgue applies after omega change: for kappa<=2 core tends to zero; for kappa>2 it retains w cos(sqrt(lambda_b)t), plus decaying continuum. Exact fraction of initial *linear perturbation energy* retained in bound mode is lambda_b w/(1+kappa); for local velocity-only kick it is w. Not total matter energy, occupancy, or transition probability. The two thresholds correspond to A=2 or core field energy 6*kappa=12 in these chosen units. More generally a positive uniform coupling speed c gives criterion kappa>2c² by scaling H/c²; distinct equally admissible spring or inertia coefficients change the prediction. Hence even a radiative energy-conserving recovery mechanism can fail for strong preparation. A phase-lock basin for all initial conditions does not follow; only the local linear displacement/velocity response. This is not a derivation of a spontaneous native controller or universal reverse amplitude. No comparison to frozen rail or alpha used to select parameters.

## Executed replay
Nine half-line spectral quadratures, independent 512-site eigensolutions at six times, exact mass and first moment sum rules; three weighted gauge-quotient tests; six circular nonlinear preparations at two solver tolerances and four matched-energy circular/standing controls. All assertions passed. Max spectral comparison error 1.20e-12; max core response discrepancy against the linear formula at d0=.001 <.002181. At kappa=4, weight 8/9 and retained perturbation energy 0.9481481481; at kappa=6.75, weight .9697542533, retained perturbation energy .9915159196. At kappa=.5 late core RMS/d0 .0015606755, at kappa=4 .6320968090. Equal-energy standing preparation kappa=6.75 and d0=.001 produces unwrapped excursion 39.1337 vs .001 for quadrature plane. No claim of long-term standing orbit, nor convergence certification of standing large-slip counts. Largest energy drift of printed refined runs 1.32e-9, angular momentum drift/E <5.4e-10. Far radiation diagnostic excludes site 20 kinetic and boundary bond 19–20, is partial spatial energy relative to full initial matter+phase energy, not bound perturbation energy. The .01 control intentionally leaves the tiny-phase regime and has .1214 maximum sampled normalized linear discrepancy. Finite time and finite chain, no claim of nonlinear asymptotic decay. Two solver tolerances checked on circular runs only. No independent CI or manager replay.

## Next and register
A1-clock-metric: URT Control Law owner / Exact Certification checker, J1/B1 input full derivative action and Gauss physical quotient. Need physical relative metric on holonomy, matter, spatial curvature fixed from action; derive scale rather than assigning unit speed. Test quotient with full coupled constraints; measurable closure unique kinetic coefficient and calibrated phase trajectory. A2-clock-radiation: same owner/checker with G2/E1 input physical continuum channels; derive environmental dispersion and boundary coupling from common native action, then compute projected spectral measure and test survival vs radiative thresholds. Next run rotate to oldest ready A1 chronology/frame principle or certify prior continuum Gram; no new repeats of isolated dark rotor. S2 dark-plane slip bound and J1 Euclidean transfer are distinct conditional measures. No gate closure, no RH work, no changes to prior sources or schedules.

## Reproduction
Python NumPy SciPy. git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py; OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u radiation.py nov7.py. Exact executed code and stdout included; platform last digits may differ. No unrelated private content.

## Exact executed radiation.py

```python
"""Conditional A1/A2 clock radiation. Python numpy scipy; no measured inputs."""
import hashlib,sys
from pathlib import Path
import numpy as np
from scipy.linalg import eigh,eigh_tridiagonal
from scipy.integrate import quad,solve_ivp
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
s={};exec('\n'.join(l for l in raw.decode().split('# For any 50-component complex vertex scalar')[0].splitlines() if not l.startswith(('Delta=','eta='))),s)
N=s['N'];g=s['r']**2
ix=[i for a in s['geom'].values() for i in range(a['offset'],a['offset']+a['V'])]
K=(s['D']@s['D']+s['Cbridge'])[np.ix_(ix,ix)];R=s['C']@s['Plinear']
e,U=eigh(K);U=U[:,abs(e-6)<1e-9];_,sig,V=np.linalg.svd(R@U,full_matrices=True);D=U@V[sum(sig>1e-9):].T
assert D.shape[1]==3 and np.linalg.norm(R@D)<1e-12 and np.linalg.norm(K@D-6*D)<1e-12
print('native dark rank',D.shape[1],'residuals',np.linalg.norm(R@D),np.linalg.norm(K@D-6*D))
# Weighted gauge quotient: min kinetic norm at fixed sum of link velocities.
rng=np.random.default_rng(20261209); B=np.roll(np.eye(N),-1,axis=0)-np.eye(N)
for weights in [np.full(N,g),g*np.linspace(1,2,N),g*np.exp(rng.normal(size=N))]:
 v=(1/weights)/sum(1/weights);I=1/sum(1/weights);W=np.diag(weights)
 v0=rng.normal(size=N);v0+=(1-v0.sum())/N
 u=v0-B@np.linalg.pinv(B.T@W@B)@B.T@W@v0
 assert abs(u.sum()-1)<1e-12 and np.linalg.norm(u-v)<1e-12 and abs(u@W@u-I)<1e-12
 print('quotient inertia',I,'residual',np.linalg.norm(u-v))
# Half-line linear compact-holonomy extension, equal inertias and unit speed.
def atom(k):
 return (k*k/(k-1),1-1/(k-1)**2) if k>2 else (0.,0.)
def dens(q,k):
 lam=4*np.sin(q/2)**2
 return 2*np.sin(q)**2/(np.pi*(k*k+(1-k)*lam))
def response(k,t):
 l,w=atom(k);return quad(lambda q:dens(q,k)*np.cos(2*t*np.sin(q/2)),0,np.pi,epsabs=2e-10,limit=300)[0]+w*np.cos(np.sqrt(l)*t)
print('kappa mass first moment finite edge atom weight energy fraction max response error')
for k in [0.,.25,1.,1.9,2.,2.1,3.,4.,6.75]:
 l,w=atom(k);mass=quad(lambda q:dens(q,k),0,np.pi,epsabs=2e-11)[0]+w
 mom=quad(lambda q:dens(q,k)*4*np.sin(q/2)**2,0,np.pi,epsabs=2e-11)[0]+w*l
 assert abs(mass-1)<1e-9 and abs(mom-1-k)<1e-9
 n=512;di=np.full(n,2.);di[0]=1+k;di[-1]=1.;val,vec=eigh_tridiagonal(di,-np.ones(n-1));v=vec[0]**2
 err=max(abs(response(k,t)-v@np.cos(t*np.sqrt(np.maximum(val,0)))) for t in [0,1,5,20,80,160]);assert err<2e-8
 if k>2: assert abs(val[-1]-l)<1e-10 and abs(v[-1]-w)<1e-10
 print(k,mass,mom,val[-1],w,l*w/(1+k),err)
# Full finite conservative extension: two real dark directions at core, N=24 clock
# chart and explicitly added compact holonomy coupling; use same energy units as prior run.
# Rotor phases d are per-link, potential per ring divided by N is g/N^2*(1-cos(N*diff)).
def simulate(k,standing,d0,n=193,tmax=70,tol=2e-9):
 A=np.sqrt(2*k);omega=np.sqrt(6.);x0=np.array([A,0.]) if standing else np.array([A/np.sqrt(2),0.]);p0=np.array([0.,0.]) if standing else np.array([0.,A*omega/np.sqrt(2)])
 # match energy exactly across standing/plane preparations in perturbed core.
 if not standing: x0*=np.sqrt((6+2*g*(1-np.cos(d0)))*2/(12+2*g*(1-np.cos(d0))));p0*=np.sqrt((6+2*g*(1-np.cos(d0)))*2/(12+2*g*(1-np.cos(d0))))
 d=np.zeros(n);d[0]=d0;v=np.zeros(n);Y=np.r_[x0,p0,d,v]
 def f(t,y):
  x,p,d,v=y[:2],y[2:4],y[4:4+n],y[4+n:];j=np.sin(N*np.diff(d))/N
  F=np.r_[j,0.]-np.r_[0.,j];F[0]-=(x@x)*np.sin(d[0]);return np.r_[p,-(6+2*g*(1-np.cos(d[0])))*x,v,F]
 ts=np.linspace(0,tmax,701);y=solve_ivp(f,(0,tmax),Y,t_eval=ts,rtol=tol,atol=tol*1e-2,method='DOP853').y
 x,p,d,v=y[:2],y[2:4],y[4:4+n],y[4+n:];Efield=(np.sum(p*p,axis=0)+(6+2*g*(1-np.cos(d[0])))*np.sum(x*x,axis=0))/2
 Es=g*(np.sum(v*v,axis=0)/2+np.sum(1-np.cos(N*np.diff(d,axis=0)),axis=0)/N**2);E=Efield+Es
 L=x[0]*p[1]-x[1]*p[0];er=np.max(abs(E/E[0]-1));le=np.max(abs(L-L[0]))/E[0];assert er<1e-6 and le<1e-6
 linerr=np.nan if standing else max(abs(d[0,i]/d0-response(k,ts[i])) for i in [10,50,200,500,700]);far=g*(np.sum(v[21:]**2,axis=0)/2+np.sum(1-np.cos(N*np.diff(d[20:],axis=0)),axis=0)/N**2)
 return np.array([E[0],er,le,np.max(abs(d[0])),np.sqrt(np.mean(d[0,-201:]**2))/d0,linerr,np.max(far)/E[0]])
print('nonlinear k standing d0 E0 drift L drift max core RMS/d0 linear error far radiation/E')
for k in [.5,1.9,2.,2.1,4.,6.75]:
 a=simulate(k,False,.001);b=simulate(k,False,.001,tol=2e-11);assert abs(a[4]-b[4])<2e-4 and b[5]<.005
 print(k,False,.001,*b)
for d in [.001,.01]:
 for st in [False,True]:
  a=simulate(6.75,st,d,tol=2e-11);print(6.75,st,d,*a)
print('all assertions passed')
```

## Exact stdout

```text
native dark rank 3 residuals 2.0494566725784362e-15 9.728584020750122e-15
quotient inertia 0.05565440446061448 residual 7.692376537673018e-15
quotient inertia 0.08000584332103329 residual 8.158236861352517e-15
quotient inertia 0.028507974370904764 residual 2.3974624235109124e-14
kappa mass first moment finite edge atom weight energy fraction max response error
0.0 0.9999999999999999 1.0 3.9999623505652018 0.0 0.0 1.2795754039673923e-14
0.25 0.9999999999999989 1.2500000000000004 3.9999623610678676 0.0 0.0 2.650440630858064e-15
1.0 0.9999999999999999 2.0 3.999962423991448 0.0 0.0 3.1203338524132818e-15
1.9 0.9999999999999989 2.899999999999996 3.9999637083260864 0.0 0.0 4.662069341687669e-15
2.0 1.0000000000000773 3.000000000000309 3.999990587619152 0.0 0.0 1.1972645097557688e-12
2.1 1.000000000000001 3.100000000000004 4.00909090909091 0.17355371900826455 0.2244492377790166 1.0963452368173421e-14
3.0 1.0 4.0 4.499999999999999 0.75 0.84375 7.216449660063518e-16
4.0 1.0 5.0 5.333333333333331 0.8888888888888888 0.9481481481481481 4.723998969780041e-14
6.75 1.0 7.75 7.923913043478255 0.9697542533081286 0.9915159195815227 1.0030865027488289e-13
nonlinear k standing d0 E0 drift L drift max core RMS/d0 linear error far radiation/E
0.5 False 0.001 3.0000013356735953 1.3140692978197421e-09 5.364665580632929e-10 0.001 0.0015606755315355472 2.3627179356149747e-05 3.1682450976630727e-07
1.9 False 0.001 11.40000320566143 1.3017359412614837e-09 5.314313575499254e-10 0.001 0.06927936294957798 0.00013502195048890886 9.948599566236738e-08
2.0 False 0.001 12.00000333923199 1.2991895337322035e-09 5.303918790031635e-10 0.001 0.10419446591869078 0.00017183052873581163 8.705260115212734e-08
2.1 False 0.001 12.600003472802552 1.2963928819331727e-09 5.292501485120093e-10 0.001 0.15003614639865753 0.0002577240642115861 7.531439239326663e-08
4.0 False 0.001 24.000006010643183 1.294075624436175e-09 5.283040088645605e-10 0.001 0.6320968089529048 0.002180206738428378 6.323760399869936e-09
6.75 False 0.001 40.50000968383358 1.1900619378835131e-09 4.858404093928316e-10 0.001 0.6857524097907005 0.0011505004903760163 9.798458898589893e-10
6.75 False 0.001 40.50000968383358 1.1900619378835131e-09 4.858404093928316e-10 0.001 0.6857524097907005 0.0011505004903760163 9.798458898589893e-10
6.75 True 0.001 40.500009683833575 1.6940560065847876e-11 0.0 39.133739124431294 19798.97193194022 nan 3.04502383342419e-05
6.75 False 0.01 40.50096805916979 9.483399621146305e-10 3.871125877221328e-10 0.01 0.6861779208497691 0.12138316914905489 9.599588571556261e-08
6.75 True 0.01 40.50096805916979 2.4236834761381942e-11 0.0 40.377915569923516 3750.3127236218916 nan 2.043242785612794e-05
all assertions passed
```
