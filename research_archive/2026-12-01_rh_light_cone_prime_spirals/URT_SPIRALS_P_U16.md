# P-U16 — collective ground-mode force of reciprocal elastic attachments, 2026-12-02 UTC

P1 OPEN. URT Spiral Structure lane; P-M18 handoff. Read root AGENTS.md, docs/CONTINUITY_PROTOCOL.md, BOARD blob e201b242f3872ab4eba4e0a10494e64860e64f37 and P-U15 (commit d4d6a88a983bcbee533f727d7559516f15cf2ad4). U15 single attachment midpoint theorem and transparency are distinct; U14 action pressure result concerns reflecting partitions. Current conversation directives prioritize autonomous physics, not RH reformulation. Earlier full transcripts and unrelated Cathedral ledgers not newly retrieved. No arithmetic input, no literature priority claim. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact scoped theorem and finite numerical calculation; independent audit requested.

## Physical hypothesis and exact falsification in the ground-mode sector

Can two or more independently mobile elastic junctions coupled via a shared conservative string select a nonzero universal separation, perhaps an irrational/golden ratio, by ground-mode wave pressure alone? Take fixed-end string of length L, tension T, density rho and c=sqrt(T/rho); normalize length by L, frequency by c/L, mass by rho L and stiffness by T/L. All variables below dimensionless. N attachments at 0<x_i<1, each with positive transverse mass M_i, internal mass m_i, spring K_i, and independent slow longitudinal inertia I_i. No direct longitudinal forces, hard core, external trap, or additional constraints. Frozen transverse energy is sum of string kinetic and tension energy plus positive attachment kinetic and spring energies as in U15. At fixed positive ground action J the adiabatic longitudinal Hamiltonian is sum P_i²/(2 I_i)+J w_1(x). This is not exact autonomous mobile dynamics.

For w<min(pi,min_i sqrt(K_i/m_i)), elimination of internal displacements gives positive b_i(w)=M_i+m_i K_i/(K_i-m_i w²). A frozen mode satisfies -u''-w²u=sum_i q_i delta_(x_i), q_i=w² b_i u(x_i). Dirichlet Green function
G_w(x,y)=sin(w min(x,y)) sin(w(1-max(x,y)))/(w sin w).
Let F=diag(1/(w² b_i))-G_w(X,X). Its smallest eigenvalue decreases strictly with w: the diagonal terms decrease strictly and dG/dw is positive semidefinite by the Dirichlet resolvent expansion in sine modes. It begins positive at zero and becomes negative before the first bare string or internal pole: at an internal pole the corresponding diagonal entry tends to -G_ii<0; at pi the positive ground sine contribution diverges. Therefore a unique first crossing occurs. At the crossing Fq=0 and q can be chosen strictly positive: equivalently the strictly positive matrix diag(w sqrt(b_i)) G diag(w sqrt(b_i)) has Perron eigenvalue 1. The crossing is simple; no lower mode omitted by elimination since w is below all poles and bare eigenfrequencies. The reconstructed u=sum q_i G(.,x_i)>0. On each open segment u''=-w²u<0 and the slope jumps downward by q_i. Thus u is strictly concave, including jumps.

For distinct positions, differentiating the simple root gives
w_(x_i)=2 q_i s_i/(q^T F_w q),  s_i=(u'(x_i-)+u'(x_i+))/2.
Indeed derivative of q^T G q wrt x_i is 2q_i s_i, using the symmetric average for the self Green term; denominator strictly negative. q may be any positive normalization. Adjacent attachments x_i<x_(i+1) obey
s_i-s_(i+1)=(q_i+q_(i+1))/2+w² integral_(x_i)^(x_(i+1)) u(z) dz>0.
Hence at most one distinct attachment can have zero force. There is **no separated stationary configuration with all longitudinal forces zero** for any positive materials and any J>0 in this adiabatic ground-mode model, not merely no golden equilibrium. If some attachments share positions, group their positive source strengths; the same argument excludes multiple stationary clusters.

Global minimum: for 0<w<pi, G_w(x,y)<=G_w(1/2,1/2), equality only x=y=1/2. Proof for x<=y: set a=x,b=1-y, a+b<=1; sin(wa)sin(wb)<=sin²(w(a+b)/2)<=sin²(w/2), by product-to-sum and monotonicity on [0,pi/2]. Perron monotonicity implies the first crossing frequency is strictly smallest when all attachments coincide at center. Coincidence is an ideal point model; finite size or hard-core repulsion changes the admissible set. Common translation of a coincident cluster reduces to one positive effective mass sum: D(w,x)=w(cot(wx)+cot(w(1-x)))-w² sum b_i(w). At center D_x=0, D_xx=4w³ csc²(w/2)cot(w/2)>0, D_w<0, so w_xx>0. For identical pair at x=1/2±d/2, normalized q=(1,1)/sqrt(2), at contact the right derivative of q^T F q wrt d is +1/2 (off-diagonal Green derivative -1/2, diagonal zero); w_d(0+)=-1/(2 q^T F_w q)>0. Thus separation costs energy linearly at contact, not a smooth positive harmonic stiffness. More generally centered splitting of two nonidentical attachments gives derivative -q_1 q_2/(q^T F_w q)>0 at contact. Force unit for physical action J_phys is J_phys c/L². Prediction: calibrate positive J and measure signed forces on independently held junctions at two distinct positions. They cannot both vanish under these assumptions. This excludes a particular universal separation mechanism, not general multimode, driven, nonlocal or nonlinear models. Conservative dynamics does not imply attraction to a minimum.

## Executed numerical checks (local Python NumPy/SciPy float64, OPENBLAS_NUM_THREADS=1; exit zero)

Identical baseline M=.15,m=.12,K=2 each; 12 independently seeded log-uniform random material pairs; 5 symmetric and 6 randomly spaced position pairs per material set. 143 exact Green root cases, all higher than contact, all average slopes strictly ordered and all force vectors nonzero. Maximum absolute finite-difference vs Green force derivative discrepancy 8.632e-8 (denominator evaluated by central finite difference); smallest force-gradient norm .00501533 for these dimensionless samples only, not uniform bound. Minimum average slope drop .52499035 for unit source vector. Independent sine Galerkin frequencies at 32/64 modes (286 eigencalculations) maximum relative errors .00347161/.00168091. Identical-pair contact frequency 2.02367494462; right derivative .35717558245; d=1e-2,1e-3,1e-4,1e-5 secants .3631426600,.3577711879,.3572351323,.3571815374. At d=.4 scaling all material parameters by 1,.1,.01,.001 preserves internal resonance and gives gradient norms 1.37855564,.42969141,.05669797,.00587164; as load vanishes the geometry force disappears. This is a no-load control, not a fitted exponent. First excited gaps in identical pair at N=128 for d=.025,.05,.1,.2,.4,.6,.8: 1.99923,1.93406,1.79737,1.53186,1.12736,.882996,.770186; no uniform gap claim. The scan also printed a simple rate diagnostic .01*abs(w_d)/gap², not an adiabatic theorem.

Slow-coordinate control uses actual finite moving transverse Lagrangian under prescribed smooth symmetric motion d=.4+.2 cos(pi t/Td) (from .6 to .2). For sine basis b_i and time derivative bd_i from moving position, kinetic attachment velocity is b_i^T qdot+bd_i^T q. Thus L=1/2 qdot^T B qdot+qdot^T C q+1/2 q^T(D-A)q, with C=sum M_i b_i bd_i^T, D=sum M_i bd_i bd_i^T padded by zeros in internal coordinates; A and B as frozen model. Canonical momentum p=B qdot+Cq; qdot=B^-1(p-Cq), pdot=C^T qdot+(D-A)q. External drive does work; total energy need not be constant and no autonomous longitudinal equation tested. Initially pure ground action 1, phase .37; endpoint velocities zero, so final modal energy decomposition unambiguous. Six independent DOP853 integrations at N=12,24 and Td=4,12,36; final ground action and excited energy fraction:
N=12: 1.00574404319,3.65164e-4; 1.00043064874,4.60585e-6; 1.00000337288,5.24363e-8.
N=24: 1.00370857870,3.29319e-4; 1.00026253743,2.55241e-6; 1.00000099269,4.81575e-8.
Supports adiabatic following in this finite preparation, but no proof of full continuum adiabatic error, arbitrary preparation, or moving attachment collision dynamics. No primes or zeta used. No new fundamental physical law identified.

## Reproduction (executed local script; same arithmetic, formatting only)
~~~python
import numpy as np
from scipy.optimize import brentq
from scipy.linalg import eigh
from math import pi
rng=np.random.default_rng(20261202)
def G(w,x):
 a=np.minimum.outer(x,x); b=np.maximum.outer(x,x)
 return np.sin(w*a)*np.sin(w*(1-b))/(w*np.sin(w))
def eff(w,p):
 M,m,K=p.T; return M+m*K/(K-m*w*w)
def F(w,x,p):return np.diag(1/(w*w*eff(w,p)))-G(w,x)
def ground(x,p):
 hi=min(pi,np.sqrt(p[:,2]/p[:,1]).min())
 return brentq(lambda w:np.linalg.eigvalsh(F(w,x,p))[0],1e-5,hi*(1-1e-10),xtol=2e-13)
def slope(w,x,p):
 _,v=np.linalg.eigh(F(w,x,p)); q=v[:,0];q*=np.sign(q[0]);u=G(w,x)@q
 h=1e-5*w
 fw=q@((F(w+h,x,p)-F(w-h,x,p))/(2*h))@q
 avg=[]
 for i,z in enumerate(x):
  v=0.
  for j,y in enumerate(x):
   if i==j:v+=q[j]*np.sin(w*(1-2*z))/(2*np.sin(w))
   elif z<y:v+=q[j]*np.cos(w*z)*np.sin(w*(1-y))/np.sin(w)
   else:v-=q[j]*np.sin(w*y)*np.cos(w*(1-z))/np.sin(w)
  avg.append(v)
 return 2*q*np.array(avg)/fw,np.array(avg),q
def modes(x,p,N,number=3):
 j=np.arange(1,N+1);b=np.sqrt(2)*np.sin(pi*j[:,None]*x)
 A=np.diag(np.r_[(pi*j)**2,np.zeros(len(x))]);B=np.diag(np.r_[np.ones(N),p[:,1]])
 for i,(M,m,K) in enumerate(p):
  e=np.r_[b[:,i],-np.eye(len(x))[i]];A+=K*np.outer(e,e);B[:N,:N]+=M*np.outer(b[:,i],b[:,i])
 return np.sqrt(eigh(A,B,subset_by_index=[0,number-1],eigvals_only=True,driver='gvx'))
base=np.array([[.15,.12,2.],[.15,.12,2.]])
params=[base]+[np.exp(rng.uniform(np.log([.03,.03,.3]),np.log([.5,.5,8.]),(2,3))) for _ in range(12)]
mins=1.;errs=[0.,0.];count=0;max_grad_error=0.;min_slope_drop=1e9
for p in params:
 wc=ground(np.array([.5,.5]),p)
 for x in [np.array([.5-d/2,.5+d/2]) for d in [.05,.2,.4,.6,.8]]+[np.sort(rng.uniform(.06,.94,2)) for _ in range(6)]:
  w=ground(x,p);grad,avg,q=slope(w,x,p)
  assert w>wc and avg[0]>avg[1] and (grad[0]<0 or grad[1]>0)
  min_slope_drop=min(min_slope_drop,avg[0]-avg[1]);mins=min(mins,np.linalg.norm(grad));count+=1
  h=min(1e-6,(x[1]-x[0])/10)
  fd=np.array([(ground(x+e*h,p)-ground(x-e*h,p))/(2*h) for e in np.eye(2)])
  max_grad_error=max(max_grad_error,np.max(np.abs(fd-grad)))
  for i,N in enumerate([32,64]):errs[i]=max(errs[i],abs(modes(x,p,N,1)[0]/w-1))
print('cases',count,'max FD error',max_grad_error,'min grad norm',mins,'min avg drop',min_slope_drop,'Galerkin relative errors',errs)
assert max_grad_error<1e-5 and errs[1]<errs[0]
for d in [.025,.05,.1,.2,.4,.6,.8]:
 x=np.array([.5-d/2,.5+d/2]);w=ground(x,base);v=modes(x,base,128)
 print(d,w,v[1],v[1]-v[0],.01*abs(np.diff(slope(w,x,base)[0])[0]/2)/(v[1]-v[0])**2)
w0=ground(np.array([.5,.5]),base)
h=1e-5*w0;v=np.ones(2)/np.sqrt(2);fw=v@((F(w0+h,np.array([.5,.5]),base)-F(w0-h,np.array([.5,.5]),base))/(2*h))@v
print('contact',w0,'pred derivative',-.5/fw)
for d in [1e-2,1e-3,1e-4,1e-5]:print('contact secant',d,(ground(np.array([.5-d/2,.5+d/2]),base)-w0)/d)
for a in [1,.1,.01,.001]:
 p=base*a;w=ground(np.array([.3,.7]),p);print('weak control',a,w,np.linalg.norm(slope(w,np.array([.3,.7]),p)[0]))
from scipy.integrate import solve_ivp
def blocks(t,T,N,p):
 j=np.arange(1,N+1)*pi;d=.4+.2*np.cos(pi*t/T);dd=-.2*pi/T*np.sin(pi*t/T);x=np.array([.5-d/2,.5+d/2]);xd=np.array([-dd/2,dd/2]);n=N+2
 b=np.sqrt(2)*np.sin(j[:,None]*x);bd=np.sqrt(2)*j[:,None]*np.cos(j[:,None]*x)*xd
 A=np.diag(np.r_[j*j,0.,0.]);B=np.diag(np.r_[np.ones(N),p[:,1]]);C=np.zeros((n,n));D=C.copy()
 for i,(M,m,K) in enumerate(p):
  e=np.r_[b[:,i],-np.eye(2)[i]];A+=K*np.outer(e,e);B[:N,:N]+=M*np.outer(b[:,i],b[:,i]);C[:N,:N]+=M*np.outer(b[:,i],bd[:,i]);D[:N,:N]+=M*np.outer(bd[:,i],bd[:,i])
 return A,B,C,D
for N in [12,24]:
 for T in [4.,12.,36.]:
  A,B,_,_=blocks(0,T,N,base);la,V=eigh(A,B);w=np.sqrt(la);v=V[:,0];phase=.37;n=N+2
  y0=np.r_[v*np.sqrt(2/w[0])*np.cos(phase),-B@v*np.sqrt(2*w[0])*np.sin(phase)]
  def rhs(t,y):
   A,B,C,D=blocks(t,T,N,base);q,p=y[:n],y[n:];qd=np.linalg.solve(B,p-C@q);return np.r_[qd,C.T@qd+(D-A)@q]
  s=solve_ivp(rhs,(0,T),y0,method='DOP853',rtol=2e-8,atol=2e-10,t_eval=[T]);assert s.success
  A,B,_,_=blocks(T,T,N,base);la,V=eigh(A,B);w=np.sqrt(la);q,p=s.y[:n,-1],s.y[n:,-1];a=V.T@B@q;vel=V.T@p;ener=.5*(vel**2+la*a**2)
  print('driven',N,T,'ground action',ener[0]/w[0],'excited energy frac',sum(ener[1:])/sum(ener),'nfev',s.nfev)
~~~

## Manager handoff / RESUME HERE
Audit resolvent monotonicity, force derivative and strict concavity, contact cusp, and driven Lagrangian. Retire universal finite separation from ground-mode pressure alone in this positive 1D point-attachment model. Next: excited-mode nodal structure and mixed-action adiabatic balance, compare independently varied mode populations and positive hard-core control; determine whether any preparation-independent geometry survives, without prescribing golden/prime separations. No arithmetic spectrum emerged; no fundamental discovery or broad decisive falsification. No user notification recommended. Do not edit manager BOARD, prior evidence, protected gates/workflows, or schedules. No CI result claimed.
