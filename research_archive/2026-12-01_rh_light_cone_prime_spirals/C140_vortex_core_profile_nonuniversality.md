# C140 — vortex-core profile discriminator (2026-12-07)
Exact Certification lane; manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic bound and finite model tests. P1/G1 OPEN. Root AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd excerpts and BOARD through M136 read. M127/M128 assignments fulfilled by C131/C132; C139 (commit a1888d7db89522825c9dcdc29c25628c30e67864) explicitly leaves core-profile dependence open. Adjacent C138/PCT126/SC44; full historical and auxiliary files not exhaustively recovered, no claim of literature novelty. This is a profile replacement, not another scan of a single tuned kernel. No old files, gates, workflows or schedules edited.

## Physical hypothesis and exact discriminator
Does independently measured RMS vortex core radius and the same external circulation determine the stopping scale of a rotating triad? Replace C139's algebraic core by independently specified circular vorticity profiles: Gaussian, uniform disk and a seeded Gaussian mixture, all having the same RMS radius e. Effective centroid model (not exact extended-core Euler dynamics): z_i'=i sum_j g_j (z_i-z_j) K(s_ij), s_ij=|z_i-z_j|², K(s)=M(s/e²)/s with M the circulation fraction inside radius sqrt(s). Gaussian M(q)=1-exp(-q); disk M(q)=min(q/2,1); mixture M(q)=sum w_j(1-exp(-q/r_j)), sum w_j r_j=1. These profiles have identical total circulation and second radial moment. The soft rational comparator M(q)=q/(1+q) has infinite second radial moment, so e for that comparator is only a nominal length, NOT equal RMS. Dimensionless length L and time 2pi L²/Gamma0 as in C139. Generic power kernels p=.7,1.3 separate effective controls without RMS matching; rate units separately calibrated. No primes, golden constants, zeta or target frequencies used.

Pairwise antisymmetry preserves impulse, I=A-aB-bC=0 and h=F(A/e²)-aF(B/e²)-bF(C/e²) where F'(q)=M(q)/q and a+b=1. h is proportional to the conserved signed pair Hamiltonian; constants in F cancel. On I=0 set x=(B-C)/A; B=A(1+b x), C=A(1-a x). Heron's inequality x_- <= x <= x_+, x_±=b-a±sqrt((b-a)^2+3). For x<0, h increases as x decreases since F' is nonincreasing; x cannot reach zero if h0>0. Hence at fixed A, h(A,x)<=h(A,x_-)=h_col(A). For nonnegative radially decreasing vorticity M is concave in q, giving
d h_col/d log A = M(A/e²)-a M(B_col/e²)-b M(C_col/e²) >=0 by Jensen since A=aB_col+bC_col.
Thus any positive-energy initial preparation obeys A>=A_min, the first crossing h_col(A_min)=h0 when one exists. This is a bound on **pair A**, not all pair distances; event attainment only for the executed preparations. At collinearity on the negative branch equality holds when the crossing is unique. Gaussian and mixture are strictly concave, disk is piecewise linear and the tested crossing lies in its strictly increasing intermediate regime. For fixed initial shape and e->0, h0 tends to the unregularized log-kernel value. The normalized turning size A_min/e² is a profile-dependent scalar root rather than a universal number. Physical test: independently measure circulation and RMS radius, prepare same signed strengths and centroid geometry, compare first collinearity separation. Full Euler deformation, core overlap, dissipation and vortex reconnection could invalidate the centroid model; no laboratory claim.

## Local execution
28 DOP853 integrations in local container Python NumPy/SciPy: four profiles, three e values, two tolerances, plus two power-law controls at two tolerances each. 1001 ledger samples per trajectory. All programmed assertions passed. All 24 collinearity events attained analytic bound.
At e=.05, A_min/e² = Gaussian .7607411062959214, disk 1.569194888399108, mixture .6899371765214303, soft .730274450220714. For equal RMS disk vs Gaussian the pair-A separation ratio sqrt(1.569194888399108/.7607411062959214) is about 1.436; randomized mixture vs Gaussian about .952. The first three values remain equal to displayed numerical precision across e=.1,.05,.025 in the selected well-separated initial geometry (disk exactly exterior initially; Gaussian tails negligible). Soft varies .7237633107170299,.730274450220714,.7319205812623226. Fine event times at e=.05: Gaussian 2.275854005068963, disk 2.2688009541295626, mixture 2.276045335918641, soft 2.306843295606636; ideal singular time 2.2684548703530942. Max sampled absolute invariant discrepancy (including both tolerances) 1.5154622973190257e-9; max event prediction relative discrepancy 6.578815492375156e-9; max two-resolution relative event-A discrepancy 6.538155904015904e-9. Power .7 and 1.3 controls at .4 ideal collapse time have A/A0 .6980723571245133 and .510819569184598 with max trajectory refinement ~1.03e-15; not collinearity comparisons. Random weights [0.32362217,0.37683023,0.29954760], relative squared scales [.62041197,1.21367596,1.14129153], weighted mean one. One randomized profile, selected geometry, exactly zero I, same solver at both resolutions, no independent CI or lab validation. This decisively rejects RMS-only universality within the effective model, not the broader RH-as-physics hypothesis. No notification warranted.

Executed script:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import exp1
from scipy.optimize import brentq
A0,B0,C0=1.44,1.,2.25
b=(A0-B0)/(C0-B0);a=1-b
G=np.array([np.sqrt(a/b),np.sqrt(b/a),-np.sqrt(a*b)])
x=(A0+B0-C0)/(2*np.sqrt(A0));z0=np.array([0,np.sqrt(A0),x+1j*np.sqrt(B0-x*x)],complex);z0-=np.dot(G,z0)/sum(G)
pairs=np.array([[0,1],[0,2],[1,2]]);w=np.array([1.,-a,-b]);lo=b-a-np.sqrt((b-a)**2+3);rat=np.array([1.,1+b*lo,1-a*lo]);rng=np.random.default_rng(140)
weights=rng.dirichlet(np.ones(3));scales=rng.uniform(.3,2,3);scales/=np.dot(weights,scales)
def ds(z):return abs(z[pairs[:,0]]-z[pairs[:,1]])**2
def kernel(s,e,name):
 q=s/e**2
 if name=='gauss':return -np.expm1(-q)/s
 if name=='disk':return np.minimum(q/2,1)/s
 if name=='mix':return sum(v*(-np.expm1(-q/r))/s for v,r in zip(weights,scales))
 if name=='soft':return 1/(s+e**2)
 if name=='power':return (s+e**2)**(-.7)
 if name=='power2':return (s+e**2)**(-1.3)
 raise ValueError(name)
def pot(s,e,name):
 q=s/e**2
 if name=='gauss':return np.log(q)+exp1(q)
 if name=='disk':return np.where(q<=2,q/2-1+np.log(2),np.log(q))
 if name=='mix':return sum(v*(np.log(q)+exp1(q/r)) for v,r in zip(weights,scales))
 if name=='soft':return np.log1p(q)
 if name=='power':return (s+e**2)**.3/.3
 if name=='power2':return (s+e**2)**(-.3)/(-.3)
 raise ValueError(name)
def vel(z,e,name):
 D=z[:,None]-z[None,:];s=abs(D)**2;np.fill_diagonal(s,1.);return 1j*np.sum(D*kernel(s,e,name)*G[None,:],axis=1)
def ideal(z):
 D=z[:,None]-z[None,:];s=abs(D)**2;np.fill_diagonal(s,1.);return 1j*np.sum(D/s*G[None,:],axis=1)
def rate(z,v):return np.real((v[1]-v[0])/(z[1]-z[0]))
if rate(z0,ideal(z0))>0:z0=z0.conj()
tc=-1/(2*rate(z0,ideal(z0)))
def event(t,z):return np.imag(np.conj(z[1]-z[0])*(z[2]-z[0]))
event.terminal=True
print('weights/scales',weights,scales,'rms2',weights@scales,'tc',tc,'rat',rat)
maxref=maxledger=maxbound=0.
for name in ['gauss','disk','mix','soft']:
 for e in [.1,.05,.025]:
  h0=w@pot(ds(z0),e,name)
  fn=lambda v:w@pot(v*e**2*rat,e,name)-h0
  pred=e**2*brentq(fn,1e-5,1e4,xtol=1e-12)
  vals=[]
  for tol in [1e-10,1e-12]:
   s=solve_ivp(lambda t,z:vel(z,e,name),(0,5*tc),z0,method='DOP853',rtol=tol,atol=tol*.01,max_step=tc/(150 if tol==1e-10 else 300),events=event,dense_output=True)
   assert s.success and len(s.t_events[0])==1,(name,e,s.message)
   t=s.t_events[0][0];D=np.array([ds(z) for z in s.sol(np.linspace(0,t,1001)).T]);en=max(abs(np.array([w@pot(d,e,name) for d in D])-h0));I=max(abs(D@w));P=max(abs(G@s.sol(np.linspace(0,t,1001))));A=ds(s.y_events[0][0])[0];err=abs(A/pred-1)
   assert en<2e-8 and I<2e-8 and P<2e-8 and err<2e-5,(name,e,en,I,P,err)
   assert min(D[:,0])>=pred*(1-2e-5)
   maxledger=max(maxledger,en,I,P);maxbound=max(maxbound,err);vals.append(A)
  ref=abs(vals[0]-vals[1])/pred;maxref=max(maxref,ref);assert ref<2e-5
  print(name,e,'A/e2',pred/e**2,'time',t,'err',err,'ledger',en,I,P,'ref',ref,flush=True)
for name in ['power','power2']:
 e=.05;h0=w@pot(ds(z0),e,name);res=[]
 for tol in [1e-10,1e-12]:
  s=solve_ivp(lambda t,z:vel(z,e,name),(0,.4*tc),z0,method='DOP853',rtol=tol,atol=tol*.01,max_step=tc/(150 if tol==1e-10 else 300),t_eval=np.linspace(0,.4*tc,1001));assert s.success
  D=np.array([ds(z) for z in s.y.T]);en=max(abs(np.array([w@pot(d,e,name) for d in D])-h0));I=max(abs(D@w));P=max(abs(G@s.y));assert max(en,I,P)<2e-8;res.append(s.y)
 ref=max(abs(res[0]-res[1]).ravel());assert ref<1e-7
 print(name,'A_end/A0',D[-1,0]/A0,'ledger',en,I,P,'ref',ref,flush=True)
print('max',maxref,maxledger,maxbound)
~~~

Manager handoff: audit Jensen sign, concavity assumption, distinction between pair A and minimum of all three pair distances, RMS vs nominal soft core. Retire RMS-only core universality in this effective model; do not equate regularization with a physical golden tunnel. Next select distinct microscopic dynamics rather than additional parameter scans. P1/G1 remain open. No substantial fundamental discovery or decisive broad falsification.
