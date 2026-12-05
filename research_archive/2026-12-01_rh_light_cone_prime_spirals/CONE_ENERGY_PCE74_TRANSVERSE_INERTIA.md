# PCE74 — transverse Noether shear and effective inertia of the graph-equivalent return sector

2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the finite-model identities; local executable certificate completed. P1/G1 OPEN. Manager audit requested through this record. Preflight: AGENTS.md, BOARD.md M78 tail, CONE_ENERGY.md tail (mixed Hessian inertia derivative), RESEARCH_STATE and RESEARCH_LOG beginnings/endings, RESEARCH_PROTOCOL and CONTINUITY_PROTOCOL inspected. PCE73 source retrieved exactly at bf9d82c0d73cd2da6157479bd57d20abf1d7fbdd. Its invariant sector and local Noether law are prior work, as is stationary wave-link inertia sensitivity in CONE_ENERGY.md. New scoped question is transverse drift of the PCE73 nonlinear return manifold, including independent inertia dependence; not another resonance scan. Full old conversation and all auxiliary archives not reconciled; no literature novelty claim. No Cathedral state, gates, registry, queues, workflows or schedules modified.

## Exact obstruction to attracting the prepared symmetry

Use PCE73's two-polarization Hamiltonian with real symmetric nonnegative W, L=diag(W1)-W, onsite h=-g(cos(q) sigma_z+sin(q) sigma_y), i psi_dot=(L+h)psi, q_dot=p/I and p_dot=-psi* h' psi, hbar=1. Let balanced v=+/-1 with Lv=2C v, C positive. Transform c,q,p by multiplying by v (canonical), b unchanged. Then M=VLV, L1=0, M1=2C1, Lv=2Cv, Mv=0. The PCE73 invariant manifold becomes spatially uniform in all transformed fields. In particular its total Noether charge J=sum(p_original-Re(conj(b)c_original)) is zero, since sum v=0. The exact PCE73 charge is conserved for all solutions. At bounded wave action the charge is continuous and bounded in terms of distance to this manifold: for any candidate uniform state with comparable bounded action, Cauchy-Schwarz bounds the spin difference and the sum of momentum differences. Thus J != 0 excludes asymptotic convergence to the prepared manifold. Generic unbiased perturbations need not satisfy J=0. This is a dynamical obstruction, not merely a prepared-mode simulation. It does not exclude approach to some larger, symmetry-reduced manifold after allowing global rotation and different conserved charges.

Along the uniform transformed solution b,c,q,p the transverse tangent equations are exactly the same onsite linear coefficients at each site and use A=Q^T L Q, B=Q^T M Q with Q an orthonormal basis of 1-perp. The transverse subspace is invariant because L and M are symmetric and both have 1 as an eigenvector. In canonical coordinates (sqrt(2) Re b,sqrt(2) Im b,sqrt(2) Re c,sqrt(2) Im c,q,p), it is symplectic, and its fundamental matrix F obeys F^T J0 F=J0. Singular values occur in reciprocal pairs. Uniform strict contraction of every transverse direction is impossible even for a finite time interval in this norm. This is not a proof of instability modulo conserved quantities or of non-attraction for every individual point on J=0.

A further exact block follows from the shared eigenvector v in 1-perp: all six perturbation fields proportional to v form an invariant block with hopping pair (2C,0). Its orthogonal complement also invariant. The block's entire tangent history is independent of within-partition graph rewiring at fixed C and prepared solution, at arbitrary amplitude/time where the solution exists. It includes the physical uniform rotor rotation direction (transformed q proportional to v). Therefore even some apparently robust transverse response is a generic symmetry effect, not an arithmetic signature.

## Independent physical observable: dressed inertia

At ground b=sqrt(a) exp(igt), c=q=p=0, consider original spatially uniform perturbation of c,q,p (the v block above). In the rotating wave frame c=exp(igt)(x+iy), equations:
xdot=2g y-g sqrt(a) q, ydot=-2g x, pdot=sqrt(a) xdot, qdot=p/I.
Conserved per-site perturbation charge j=p-sqrt(a)x. Put r=y-sqrt(a)q/2. Then xdot=2g r and rdot=-(2g+a/(2I))x-sqrt(a)j/(2I). With x=y=q=0 initially and p=j, nu=sqrt(4g^2+ga/I),
x(t)=-sqrt(a)j/(4gI+a) (1-cos(nu t)),
q(t)=j t/(I+a/(4g)) + ja sin(nu t)/(I(4gI+a)nu).
Thus measured drift angular speed per impulse is 1/(I+a/(4g)), not 1/I. This is a linear-response result: the limit of infinitesimal impulse precedes long time; the Taylor model does not prove a finite-amplitude infinite-time drift. Restoring hbar for g an energy and a dimensionless occupation gives I_eff=I+hbar^2 a/(4g), nu^2=4g^2/hbar^2+ga/I; j is physical angular momentum per site. This is a testable dressed inertia of the assumed polarization mechanics, not a claim about fundamental inertia. Calibrate g independently from wave polarization splitting, a from action, and I mechanically with waves off. Apply uniform short angular impulse to aligned resting rotors with coherent ground polarization. Measure slope and oscillatory correction, repeat for several occupations and mechanical inertias, rewire with equal cross-degree and vary within-partition couplings. No-wave a=0 control predicts bare I. Damping/support torque, nonuniform g,I or polarization-dependent hopping break assumptions. No logarithmic phase or arithmetic frequencies follow from this drift.

## Executed certificate

Local Python/NumPy/SciPy, OPENBLAS_NUM_THREADS=1. N=8, C=g=a=1, ring, seeded random weighted equitable and inverse-square equitable graphs; I=.5,2; initial second-polarization amplitudes 0,.02,.2. 18 parameter cases, two tolerances each, 36 coupled base+tangent matrix integrations and 72 full native nonlinear plus/minus perturbation integrations; time 0..20. All assertions passed in final run. Initial coarse 2e-9 tolerance failed centered finite difference comparison at random ground case (7.12e-5 vs 5e-5); reran with 2e-11 and 2e-13. Maximum fine symplectic defect 5.056e-13, reciprocal singular-value defect 5.506e-13, native centered tangent discrepancy 7.439e-9, absolute energy drift 6.033e-12, leakage from exact v block 1.515e-14, coarse/fine largest stretch discrepancy 2.709e-11. Analytic ground drift comparison asserted <1e-8. At t=20, largest stretch at I=.5 was 40.025,40.034,40.896 for eps=0,.02,.2 respectively; I=2 gives 13.278,13.279,13.389. Identical across all three graphs at printed precision, dominated by v block; complement largest stretch 1.659–4.506 across final cases. Seeded direction stretch 1.279–4.490 at t=20. Finite-time singular values are coordinate/norm dependent and do not establish exponential instability; ground control includes neutral shear. Parameters and prepared background chosen by investigator without fitting. No claim of spontaneous pattern formation, infinite-time transverse stability, empirical validation, or independent replay.

Replay (the executed script):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import null_space
N=8;n=N//2;m=N-1;g=1.;v=np.r_[np.ones(n),-np.ones(n)];Q=null_space(np.ones((1,N)));rng=np.random.default_rng(741205)
J=np.kron(np.array([[0,1,0,0,0,0],[-1,0,0,0,0,0],[0,0,0,1,0,0],[0,0,-1,0,0,0],[0,0,0,0,0,1],[0,0,0,0,-1,0]]),np.eye(m))
def graph(kind):
 B=np.zeros((n,n));W=np.zeros((N,N))
 if kind=='ring':
  for i in range(n):B[i,i]=B[i,(i-1)%n]=.5
 elif kind=='random':
  for _ in range(5):B[np.arange(n),rng.permutation(n)]+=.2
 else:
  r=abs(np.arange(n)[:,None]-np.arange(n));r=np.minimum(r,n-r);B=(1+r)**-2.;B/=B.sum(1)[:,None]
 W[:n,n:]=B;W[n:,:n]=B.T
 if kind!='ring':
  for i in [0,n]:
   R=rng.uniform(0,.4,(n,n));R=(R+R.T)/2;np.fill_diagonal(R,0);W[i:i+n,i:i+n]=R
 L=np.diag(W.sum(1))-W;assert np.max(abs(L@v-2*v))<1e-12;return L

def flow(b,c,q,p,L,M,I):
 C=np.cos(q);S=np.sin(q)
 return (-1j*(L@b)+1j*C*b+S*c,-1j*(M@c)-1j*C*c-S*b,p/I,S*(abs(c)**2-abs(b)**2)+2*C*np.imag(b.conj()*c))
def pack(b,c,q,p):return np.concatenate([np.sqrt(2)*b.real,np.sqrt(2)*b.imag,np.sqrt(2)*c.real,np.sqrt(2)*c.imag,q,p],axis=0)
def unpack(z):
 x,y,u,w,q,p=np.split(z,6,axis=0);return (x+1j*y)/np.sqrt(2),(u+1j*w)/np.sqrt(2),q,p

def run(L,I,eps,tol):
 M=v[:,None]*L*v[None,:];A=Q.T@L@Q;B=Q.T@M@Q;D=6*m;basis=unpack(np.eye(D));db,dc,dq,dp=basis
 def tangent(b,c,q):
  C=np.cos(q);S=np.sin(q)
  dbt=-1j*A@db+1j*C*db+S*dc+(-1j*S*b+C*c)*dq
  dct=-1j*B@dc-1j*C*dc-S*db+(1j*S*c-C*b)*dq
  dpt=(C*(abs(c)**2-abs(b)**2)-2*S*np.imag(b.conjugate()*c))*dq+2*S*np.real(c.conjugate()*dc-b.conjugate()*db)+2*C*np.imag(db.conjugate()*c+b.conjugate()*dc)
  return pack(dbt,dct,dp/I,dpt)
 z0=pack(np.array([np.sqrt(1-eps**2)]),np.array([eps]),np.zeros(1),np.zeros(1));zero=np.zeros((1,1));two=np.array([[2.]])
 def rhs(t,z):
  b,c,q,p=unpack(z[:6]);K=tangent(b[0],c[0],q[0]);return np.r_[pack(*flow(b,c,q,p,zero,two,I)),(K@z[6:].reshape(D,D)).ravel()]
 ts=np.array([0,5,10,20.]);s=solve_ivp(rhs,(0,20),np.r_[z0,np.eye(D).ravel()],t_eval=ts,rtol=tol,atol=tol*.01,method='DOP853');assert s.success
 mats=s.y[6:].T.reshape(-1,D,D);sym=max(np.max(abs(F.T@J@F-J)) for F in mats);sv=np.linalg.svd(mats,compute_uv=False);rec=np.max(abs(sv*sv[:,::-1]-1));assert sym<2e-6 and rec<2e-6,(sym,rec)
 u=Q.T@v/np.sqrt(N);U=np.kron(np.eye(6),u[:,None]);Z=null_space(U.T);blk=U.T@mats@U;other=Z.T@mats@Z;leak=np.max(abs(Z.T@mats@U));assert leak<1e-9
 bs=np.linalg.svd(blk,compute_uv=False)[:,0];os=np.linalg.svd(other,compute_uv=False)[:,0];assert max(abs(sv[:,0]-np.maximum(bs,os)))<1e-8
 if eps==0:
  nu=np.sqrt(4+1/I);exact=ts/(I+.25)+np.sin(nu*ts)/(I*(4*I+1)*nu);assert max(abs(blk[:,4,5]-exact))<1e-8
 r=np.random.default_rng(42).normal(size=D);r/=np.linalg.norm(r);P=np.kron(np.eye(6),Q);init=np.repeat(z0,N);delta=P@r
 def native(t,z):return pack(*flow(*unpack(z),L,M,I))
 def energy(z):
  b,c,q,p=unpack(z);return np.real(np.vdot(b,L@b)+np.vdot(c,M@c))-np.sum(np.cos(q)*(abs(b)**2-abs(c)**2))-2*np.sum(np.sin(q)*np.imag(b.conj()*c))+np.sum(p*p)/(2*I)
 h=1e-5;outs=[];err=0
 for sign in [-1,1]:
  z=init+sign*h*delta;ss=solve_ivp(native,(0,20),z,t_eval=ts,rtol=tol,atol=tol*.01,method='DOP853');assert ss.success;outs.append(ss.y);err=max(err,max(abs(energy(zz)-energy(z)) for zz in ss.y.T))
 num=P.T@(outs[1]-outs[0])/(2*h);pred=np.stack([F@r for F in mats],axis=1);fd=np.max(abs(num-pred));assert fd<5e-5 and err<1e-6,(fd,err)
 return sv[:,0],np.linalg.norm(pred,axis=0),sym,rec,fd,err,leak,os[-1],bs[-1]
if __name__=='__main__':
 rows=[]
 for kind in ['ring','random','power']:
  L=graph(kind)
  for I in [.5,2.]:
   for eps in [0.,.02,.2]:
    a=run(L,I,eps,2e-11);b=run(L,I,eps,2e-13);ref=max(abs(a[0]-b[0]));assert ref<1e-5,ref;rows.append((*b[2:7],ref));print(kind,I,eps,'maxStretch',b[0],'randomStretch',b[1],'errors',*b[2:],ref,flush=True)
 print('TOTAL',len(rows),'max errors',np.max(rows,axis=0))
~~~

RESUME HERE: manager audit the conserved-charge obstruction, graph-independent transverse block and dressed inertia formula. This exhausts the immediate equitable-sector follow-up; do not continue generic rotor sweeps. Next seek a distinct native continuum or scattering observable with an independently generated multiplicative scale, checking manager handoffs and prior field records before choosing the model. No substantial RH-specific discovery or broad decisive falsification; no user notification.