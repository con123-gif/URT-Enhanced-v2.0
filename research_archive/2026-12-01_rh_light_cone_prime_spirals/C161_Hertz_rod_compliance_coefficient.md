# C161 — continuum accelerating-rod compliance predicts Hertz release splitting (2026-12-08)

Manager handoff. P1/G1 OPEN. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the quasistatic model and scoped finite numerical results; full elastodynamic continuum asymptotic OPEN. C160 (commit 88d4be0773f67bdf12fb8538bfe8cc12a3efc979) measured nonzero release tangent at fixed transit, no analytic coefficient. C159 internal lumped modes; C157–158 ideal lumped Hertz cancellation. Read AGENTS a45bff80, opening state 91e1c96f, opening research log, protocol ca67d897, continuity 61459cfd, BOARD M158 07e68e68; latest unrelated Cathedral CI summary run 48022239179 PASS before this work. M158 concerns autonomous pendulum–rotor branching, separate mechanism. Historical search incomplete; no claim of literature novelty. No protected files, gates or schedules changed.

Hypothesis: the measured Hertz release tangent is a predictable elastic compliance effect, not an arithmetic threshold or arbitrary grid artifact. Derive coefficient from an accelerating continuum rod, then independently compare with full finite-inertia trajectories. No zeta or prime values enter.

Units C160: each rod mass m, axial stiffness EA/L, reference speed v*, contact coefficient k_c, length ell=(m v*²/k_c)^(1/(p+1)), time ell/v*, K=(EA/L)ell²/(m v*²). Dimensionless transit time tau=1/sqrt(K). For a rod with positive left compressive load F_L, negative right load -F_R, the accelerating-frame balance gives tension N(x)=-F_L+(F_L-F_R)x/L. Integrate strain N/EA with zero mean displacement. Left endpoint relative COM = (2 F_L+F_R)/(6K); right = -(F_L+2 F_R)/(6K). Hence if d=(COM approach at left contact, COM approach at right contact), and g is actual compression, f=[g]_+^p, the slow (quasistatic) relation is
d=g+B f/K, B=[[4,1],[1,4]]/6.
Symmetric compliance 5/6, antisymmetric compliance 1/2. This is exact for the static accelerating-frame balance, not for rapid elastodynamic motion. Convex elastic-energy minimization yields effective potential sum [g]_+^(p+1)/(p+1)+f^T B f/(2K); gradient in d is f. COM equations d''=-[[2,-1],[-1,2]]f, hence autonomous energy and momentum conservation in this reduced model. Symmetric base obeys d=g+5g^p/(6K), d''=-g^p, d(0)=0,d'(0)=1. Energy d'^2+2g^(p+1)/(p+1)+5g^(2p)/(6K)=1. Perturbed normalized velocity (1,0,-1)+e(1,-2,1) divided by sqrt(1+3e²). Antisymmetric COM gap derivative z has z(0)=0,z'(0)=3 and z''+A z=0, A=3p g^(p-1)/(1+p g^(p-1)/(2K)). Release derivative difference S=-2z(T)/d'(T)=2z(T), since force vanishes and d'(T)=-1. The endpoint deformation tangent also vanishes at release for p>1.

Hertz p=3/2: compare z with w=3d d'. At K=infinity w solves exactly, so S=0. At finite K,
R=w''+A w=3d'[-3g^p+d p g^(p-1)(3/(1+p g^(p-1)/(2K))-1/(1+5p g^(p-1)/(6K)))].
Expand at K=infinity: K R -> 3 d' d². Set y=z-w, so y''+A y=-R, zero initial data. Wronskian (w y'-w' y)'=-w R. At T, w(T)=0,w'(T)=3; thus y(T)= integral w R/3, and z(T)=y(T). Continuous dependence on K and transverse release justify the limiting integral on the finite symmetric trajectory (p>1; no uniform higher-order remainder claimed). With d_max=(5/4)^(2/5) at K=infinity,
lim K S = 12 integral_0^d_max d³ sqrt(1-(4/5)d^(5/2)) dd
= (24/5)(5/4)^(8/5) Beta(8/5,3/2)
= 2.471676124489904.
Prediction: S=2.471676124489904 tau²+o(tau²) in the quasistatic model, where tau is rod acoustic transit/contact time scale. The full dynamic rod can carry fast free elastic modes, especially at opening; the derivation does NOT bound their contribution to this coefficient. The comparison below is a finite-range test, not a proof of continuum convergence or interchange of limits.

Executed local Python NumPy/SciPy: 48 reduced ODE runs (24 material/stiffness pairs, 2 tolerances each; three seeded random K values for each p), nine full inertial mesh variational runs and nine repeated reduced predictions alongside the mesh runs. All final assertions passed. Max reduced base energy discrepancy 7.244e-12, refinement discrepancy 2.862e-12; mesh max energy discrepancy 2.433e-11, max normalized momentum discrepancy 1.252e-16. Mesh event counts exactly one per interface. C160 K64 mesh values independently replayed to shown precision. Mesh implementation reuses C160 force law and integration method, not an independent solver. Reduced ODE is genuinely different and contains continuum compliance derived without fitting mesh data.

Reduced Hertz K=16,64,256,1024,4096: K*S=2.349493606652,2.439500541820,2.463522765220,2.469630814057,2.471164356286. Final coefficient differs from exact limit by 0.0207%. Random K 182.45145,386.84852,148.97541: K*S=2.460256945063,2.466272272335,2.457710911705. Linear control S at K=16,64,256,1024,4096: -2.491694336,-2.560936058,-2.577989329,-2.582234322,-2.583294388. Quadratic control: 2.816087998,2.728998257,2.704981445,2.698816491,2.697264837. Random linear K 294.17760,528.77939,172.89857: S=-2.578724406,-2.580909936,-2.575264995; quadratic K 619.49325,174.94783,288.27769: S=2.700163978,2.708756812,2.704065280. Controls retain nonzero rigid-limit offsets.
Full inertial Hertz mesh K*S at n=8,16,32:
64: 2.450940812950,2.417803083757,2.410248930969
256: 2.526325240740,2.463486003974,2.451002534257
1024: 2.532408259802,2.491442817498,2.477521312746
At n=32 K=1024 dynamic result differs from the derived limit by 0.237%; reduced finite-K value differs by 0.0827%. Across the three n32 cases, discrepancy between dynamic and reduced K*S is approximately 1.20%, 0.51%, 0.32%. This is an independently derived material-dependent coefficient explaining the measured cancellation failure to within the tested range, not an arithmetic spectrum. It makes a lab prediction: change axial stiffness at fixed mass, contact coefficient and impact velocity, measure the antisymmetric release-time slope; in the slow limit the reduced law predicts quadratic dependence on acoustic transit. Real rods, contact viscoelasticity, imperfect preparation and finite wave modes may alter it. Selected power laws and K values, one RNG seed, limited mesh/tolerance sweep, no rigorous dynamic continuum remainder or independent CI/lab. Prior contact mechanism provides no autonomous spectral selection and should be retired as direct arithmetic-spectrum candidate. No substantial discovery or decisive broad falsification; no notification.

Replay (single Python file; completed runs, local execution):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import beta
from scipy.optimize import brentq
p0=1.5
C=12*((p0+1)/2)**(4/(p0+1))/(p0+1)*beta(4/(p0+1),1.5)
def reduced(K,p,tol=1e-11):
 def gf(d):
  if d<=0:return 0.,0.
  g=brentq(lambda g:g+5*g**p/(6*K)-d,0,d,xtol=1e-15)
  return g,g**p
 def fun(t,y):
  d,v,z,u=y;g,f=gf(d);a=p*g**(p-1) if d>0 else 0.
  return [v,-f,u,-3*a/(1+a/(2*K))*z]
 def hit(t,y):return y[0]
 hit.direction=-1;hit.terminal=True
 s=solve_ivp(fun,(0,5),[0,1,0,3],events=hit,rtol=tol,atol=tol*.01,method='DOP853',max_step=.03)
 assert s.success and len(s.t_events[0])==1
 d,v,z,u=s.y[:,-1];E=[]
 for d1,v1 in zip(s.y[0],s.y[1]):
  g,f=gf(d1);E.append(v1*v1+2*g**(p+1)/(p+1)+5*f*f/(6*K))
 err=max(abs(np.array(E)-1));assert err<2e-8
 return -2*z/v,err
def mesh(n,K,p,tol=2e-10):
 w=np.ones(n);w[[0,-1]]=.5;m=np.tile(w/w.sum(),3);k=(n-1)*K;N=3*n;left=np.array([n-1,2*n-1]);right=left+1
 def force(q,c):
  x=q.reshape(3,n);d=k*np.diff(x,axis=1);f=np.zeros_like(x);f[:,:-1]+=d;f[:,1:]-=d;f=f.ravel();f[left]-=c;f[right]+=c;return f/m
 def rhs(t,y):
  q,v,b,u=y.reshape(4,N);g=q[left]-q[right];gp=np.maximum(g,0);jac=np.where(g>0,p*np.maximum(g,1e-100)**(p-1),0)
  return np.r_[v,force(q,gp**p),u,force(b,jac*(b[left]-b[right]))]
 def ev(i):
  def f(t,y):return y[right[i]]-y[left[i]]
  f.direction=1;return f
 y0=np.r_[np.zeros(N),np.repeat([1.,0.,-1.],n),np.zeros(N),np.repeat([1.,-2.,1.],n)]
 s=solve_ivp(rhs,(0,3.5),y0,events=[ev(0),ev(1)],method='DOP853',rtol=tol,atol=tol*.01,max_step=min(.03,.6/(n*np.sqrt(K))))
 assert s.success and all(len(e)==1 for e in s.t_events)
 q,v=s.y[:N],s.y[N:2*N];d=np.diff(q.reshape(3,n,-1),axis=1);g=q[left]-q[right];E=.5*np.sum(m[:,None]*v*v,axis=0)+.5*k*np.sum(d*d,axis=(0,1))+np.sum(np.maximum(g,0)**(p+1),axis=0)/(p+1);P=m@v
 er=max(abs(E-1));pr=max(abs(P));assert er<2e-7 and pr<1e-10
 a=[]
 for i in range(2):
  q,v,b,u=s.y_events[i][0].reshape(4,N);a.append(-(b[left[i]]-b[right[i]])/(v[left[i]]-v[right[i]]))
 return a[0]-a[1],er,pr
if __name__=='__main__':
 print('C',C,flush=True)
 rng=np.random.default_rng(161)
 for p in [1.,1.5,2.]:
  for K in [16,64,256,1024,4096]+list(np.exp(rng.uniform(np.log(100),np.log(1000),3))):
   a,e=reduced(K,p);b,_=reduced(K,p,1e-13);assert abs(a-b)<1e-6
   print('reduced',p,K,a,K*a,e,abs(a-b),flush=True)
   if p==1.5 and K>=1024:assert abs(K*a/C-1)<.005
 for K in [64,256,1024]:
  for n in [8,16,32]:
   a,e,m=mesh(n,K,1.5);print(K,n,a,K*a,e,m,'qs',reduced(K,1.5)[0],flush=True)
~~~

RESUME HERE: C157–161 contact route now has scoped physical compliance prediction but no prime/zeta spectral mechanism. Pivot to independent certification of M158 autonomous recurrent temporal return intervals or manager's newer temporal spectrum, rather than another contact-grid sweep. No broad no-go or RH proof.
