# P-U127 — independent radial matter–mediator normal modes
2026-12-07. Manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped discrete spectral results; P1/G1 OPEN. Prior work: U126 594f901 exact static dilation stiffness and formal k³ prediction, U125 b1999ab static nonexistence above balance; U112 1118383 is a distinct two-envelope Gaussian variational orbit, not full single-envelope causal radial spectrum. Checked live U126 blob 2688aa9a, AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD e7e2607e, summary 126cc3b2 (PASS for unrelated 1364183). Targeted commit searches P-U127 and localized oscillation returned no matches; incomplete search/history. Independent RH physics lane, no native Cathedral claim; no gates, schedules or protected files changed.

Physical hypothesis: localizing attraction creates a soft breathing mode, and a finite-speed mediator changes its frequency; test whether a distinguished logarithmic hierarchy emerges. Same U126 dimensionless equations i psi_t=-Delta psi/2+(g rho-u)psi, u_tt=c²(Delta u-u+rho). Screening length and matter time units fixed as before, g,c,m,k selected, no prime/zeta/golden values input. Matter propagation is nonrelativistic. Linearize around stationary f(r)e^(im theta-i mu t), mu=-k²/2. Put x=kr, tau=k²t/2, f=k Q/sqrt(2(1-g)), u=k² V/(2(1-g)). Define L=-Delta_m+1+(g Q²-V)/(1-g), H=1-k² Delta_0, A=L+2g Q²/(1-g), C=4c²/k⁴. Scaled real/imag perturbations a,b and mediator v obey a'=Lb, b'=-Aa+Qv/(1-g), v''=-C(Hv-2Qa). Stationary LQ=0. Remove phase mode by projecting onto Q-perp; on nodeless radial discrete branch L is positive there (checked). Put a=L^(1/2)y, z=scaled omega². Then below mediator pole, the symmetric Schur eigenproblem is
[L^(1/2) A L^(1/2) - 2/(1-g) L^(1/2) Q (H-z/C)^(-1) Q L^(1/2)] y=z y.
Q in products is the multiplication operator, projected as needed. Equivalently full symmetric second-order operator has diagonal blocks L^(1/2) A L^(1/2), C H and offdiagonal -sqrt(2C/(1-g)) L^(1/2)Q. Thus if static Schur complement is positive, the full radial finite-c squared frequency operator is positive. This is a discrete radial linearized energy/stability statement, not angular or nonlinear stability. Monotone Schur term makes lowest root decrease with decreasing c while below pole. Physical frequency = k² sqrt(z)/2; restore units by multiplying hbar/(ma²) where a is screening length. No absolute energy threshold from this.

Executed 21 independent finite-volume stationary Newton solves (12 baseline, 3 domain/grid repeats, 6 same-domain refinement) and 48 finite-speed roots (36+6+6). Spatial matrix symmetric with radial sqrt(x) weight, Dirichlet outer face, zero flux origin. Independently solved local cubic BVP for asymptotic coefficient and used as Newton seed; stationary discrete residual checked, phase null removed; all positive static minima. No nonlinear time trajectories. Max stationary infinity residual 1.846e-10, largest reported root equation residual 2.54e-8 (high-grid cancellation). Baseline n=400 dx=.045 significantly underestimates softest mode, so use n=800,1600 same R=18 and explicitly label extrapolation (not rigorous error enclosure). Table: m=g=0, c=1, scaled omega:
k | n800 | n1600 | Richardson on squared omega | leading prediction | extrapolated physical omega
.0125 | .06278530143 | .07243142350 | .07537296 | .07562364289 | 5.88851268e-6
.025 | .14342325980 | .14780557090 | .14923775 | .15124728578 | 4.66367960e-5
.05 | .28469358336 | .28675043507 | .28743278 | .30249457156 | 3.59290977e-4
Assumed second-order grid error; squared-frequency extrapolation gives ratio to leading prediction .996685, .986714, .950208 and adjacent physical log slopes 2.98549, 2.94561. Supports U126 cubic scaling in this model, not proof of asymptotic coefficient; finest raw k=.0125 is still 4.22% below prediction. At m=g=0,k=.1,R18 n400, c=1,.1,.005: scaled omega .50309262,.50050552,.21117824. R22 n800 gives .50607021,.21257483 for c=1,.005; slow/fast ratios .419760 and .420050. This is a concrete tunable physical prediction. The c=.005 results at k=.1 also depend on finite box and low mediator continuum, root remains below pole. At k=.025 n400 c=1, g=.5,m=0 mode .19305431, m=1,g=0 .04878748, versus .12421027 baseline; these coarse comparison values have not been refined. Normalized density-amplitude overlap with fixed-norm dilation is .98724 or larger across 48 modes, approaching unity near threshold. Static variational estimate is an upper-bound candidate only in continuum and exact appropriate metric; discrete stiffness uses continuum identity and not claimed as rigorous bound.

Power-law control: local cubic scale-neutral limit; observed single radial soft mode follows ordinary cubic power rather than geometric frequency ladder. Higher static eigenvalues depend strongly on box: at k=.05 n400 R18, higher scaled frequencies 1.044843,1.182379,1.402249,1.696407,2.059629; R22 n800 gives 1.027217,1.112809,1.252510,1.442586,1.680085. Free box radial modes have 1+(j_0n/R)^2, ordinary algebraic dispersion; potential shifts levels. These higher modes are not evidence of a box-independent hierarchy. Exploratory random spacing null: five static higher modes at k=.025 R18 n1600, fixed endpoints, three sorted uniform interior levels, seed127, 10000 samples. RMS deviation from equally spaced log frequencies .030956 versus random median .093045, 2.61% null draws closer. This is NOT a valid discovery p-value: post-selected five levels and arbitrary uniform null; ordinary box scattering explains structured nonrandom levels, and they shift with R. No direct spiral or golden tunnel test in this radial lane. No autonomous arithmetic spectrum, fundamental physical law or RH proof. No independent CI/lab validation; known class of PDEs, scientific priority unassessed. No angular instability spectrum yet. Manager should audit prior to promotion.

## Executed source (u127.py)
~~~python
import numpy as np
from scipy.linalg import eigh,eigh_tridiagonal
from scipy.integrate import solve_bvp,simpson
from scipy.optimize import brentq
from scipy.sparse import diags,bmat
from scipy.sparse.linalg import spsolve

def lap(n,R,m):
 d=R/n;x=(np.arange(n)+.5)*d;f=np.arange(n+1)*d
 a=(f[:-1]+f[1:])/(x*d*d)+m*m/x**2;a[-1]+=f[-1]/(x[-1]*d*d)
 return x,a,-f[1:-1]/(d*d*np.sqrt(x[:-1]*x[1:]))

def run(m,g,k,R,n,cs):
 x,d,o=lap(n,R,m);_,d0,o0=lap(n,R,0);dx=R/n;w=np.sqrt(x);T=diags([o,d,o],[-1,0,1],format='csc');H=diags([k*k*o0,1+k*k*d0,k*k*o0],[-1,0,1],format='csc')
 X=np.linspace(0,R,501);h=2.3*np.exp(-X*X/2) if m==0 else .65*np.exp(-X*X/10)
 def fun(x,y):return np.vstack([y[1],(1-x**(2*m)*y[0]**2)*y[0]])
 b=solve_bvp(fun,lambda a,b:np.array([a[1],b[0]]),X,np.vstack([h,np.gradient(h,X)]),S=np.diag([0.,-2*m-1.]),tol=1e-9,max_nodes=20000);assert b.success
 q0=X**m*b.sol(X)[0];qp=X**m*b.sol(X)[1]+(m*X**(m-1)*b.sol(X)[0] if m else 0)
 def I(y):return 2*np.pi*simpson(X*y,x=X)
 M0=I(q0*q0)/(2*(1-g));R0sq=I(X*X*q0*q0)/I(q0*q0);S0=I((2*q0*qp)**2)/(1-g)**2
 q=x**m*b.sol(x)[0];Q=q*w;V=spsolve(H,w*q*q)
 for j in range(30):
  q=Q/w;v=V/w;F=np.r_[T@Q+(1+(g*q*q-v)/(1-g))*Q,H@V-w*q*q];err=np.max(np.abs(F))
  if err<2e-10:break
  J=bmat([[T+diags(1+(3*g*q*q-v)/(1-g)),diags(-q/(1-g))],[diags(-2*q),H]],format='csc');delta=spsolve(J,-F);Q+=delta[:n];V+=delta[n:]
 assert err<2e-9 and np.linalg.norm(Q)>1 and q.min()>-1e-8,(err,q.min())
 q=Q/w;v=V/w;l,E=eigh_tridiagonal(d+1+(g*q*q-v)/(1-g),o);assert abs(l[0])<2e-8 and l[1]>0;assert abs(E[:,0]@Q/np.linalg.norm(Q))>1-1e-10
 l=l[1:];E=E[:,1:];D=np.sqrt(l);B=(E.T*(2*g*q*q/(1-g)))@E;B*=D[:,None]*D[None,:];B.flat[::n]+=l*l
 hval,U=eigh_tridiagonal(1+k*k*d0,k*k*o0);K=(D[:,None]*E.T*q)@U
 def eig(z,C,nev=1,vec=False):
  A=B-(K*(2/(1-g)/(hval-z/C)))@K.T
  return eigh(A,subset_by_index=[0,nev-1],eigvals_only=not vec,driver='evr')
 stat=eig(0,1,6);assert stat[0]>0,(m,g,k,stat)
 mass=np.pi*dx/(1-g)*np.dot(Q,Q);r2=np.dot(Q*x,Q*x)/np.dot(Q,Q)/k**2;wv=spsolve(H,V);stiff=2*np.pi*dx*k*k/(1-g)**2*np.dot(V,V-wv);var=2/k**2*np.sqrt(stiff/(mass*r2));pred=2*k*np.sqrt(S0/(M0*R0sq))
 print('state',m,g,k,R,n,'res',err,'static',np.sqrt(stat),'var',var,'asym',pred,flush=True)
 for c in cs:
  C=4*c*c/k**4;hi=min(stat[0]*1.00001,C*hval[0]*.99999);f=lambda z:eig(z,C)[0]-z
  if f(hi)>0:print('no root below pole',c,flush=True);continue
  z=brentq(f,0,hi,xtol=2e-10);ev,vec=eig(z,C,1,True);a=E@(D*vec[:,0]);scale=Q+w*x*np.gradient(q,dx);scale-=Q*(Q@scale)/(Q@Q);overlap=abs(a@scale)/np.linalg.norm(a)/np.linalg.norm(scale);print('mode',c,np.sqrt(z),'ratio',np.sqrt(z)/pred,'overlap',overlap,'res',abs(ev[0]-z),flush=True)
 return np.sqrt(stat[0]),pred
if __name__=='__main__':
 for m,g in [(0,0),(0,.5),(1,0)]:
  for k in [.025,.05,.075,.1]:run(m,g,k,18,400,[1,.1,.005])
 for k in [.025,.05,.1]:run(0,0,k,22,800,[1,.005])
~~~
Replay: OPENBLAS_NUM_THREADS=1 python u127.py. Additional refinement command (executed separately):
~~~python
from u127 import run
for k in [.0125,.025,.05]:
 for n in [800,1600]:run(0,0,k,18,n,[1])
~~~
Postprocessing (executed; printed frequencies rounded):
~~~python
import numpy as np
k=np.array([.0125,.025,.05]);a=np.array([.06278530143,.143423259804,.284693583359]);b=np.array([.072431423505,.147805570902,.286750435074]);e=np.sqrt((4*b*b-a*a)/3);p=6.04989143524*k
print(e,e/p,e*k*k/2,np.diff(np.log(e*k*k/2))/np.log(2))
rng=np.random.default_rng(127);obs=np.array([1.04453852,1.18146332,1.40078857,1.69459761,2.056992]);target=np.linspace(np.log(obs[0]),np.log(obs[-1]),5);err=lambda x:np.sqrt(np.mean((np.log(x)-target)**2,axis=-1));null=np.column_stack([np.full(10000,obs[0]),np.sort(rng.uniform(obs[0],obs[-1],(10000,3)),axis=1),np.full(10000,obs[-1])]);print(err(obs),np.median(err(null)),np.mean(err(null)<=err(obs)))
~~~
RESUME HERE: investigate non-axisymmetric angular perturbations around independent m=1 equilibrium with finite mediator speed, separating genuine angular instabilities from radial breathing and box modes. If no autonomous geometric selection, stop repeating radial refinements and test interacting localized vortices with independently prepared equilibria and matched orbital angular momentum. No notification threshold met.
