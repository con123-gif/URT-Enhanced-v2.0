# P-U42 — angular wave response during dynamical screening — 2026-12-03
P1/G1 OPEN. Manager handoff. Continue U40 (3861a614c786c2084f6b3344d94e47cea031a26b) and independent U41 replay (f8eac0c0878cb4c8d44bf9f875f03eefee3ce7f8). Read root AGENTS, leading state/log/protocol/continuity, board M49 tail, U40, U41 replay. U42.md not found; historical archive search incomplete. Latest separate Cathedral summary PASS at 0bd973d run 47179363299, not validation of this experiment. No edits to prior results, board, workflows or schedules. No gate closure.

Hypothesis: causal reciprocal screening might drive angular amplification despite a positive stationary Hessian. Same dimensionless triplet/singlet action as U40: V=(h²-1)²/4+k(h²-1)s²/2+b s⁴/4+d s⁶/6, b>k², d>=0. Background u=r*h,w=r*s evolves by U40 wave equations. Perturbations q=(radial triplet,poloidal triplet,singlet), with radial r weighting, angular momentum j, L=j(j+1), satisfy q_tt=-H_j(t)q. H_j=-I d²/dr² + [[(L+2)/r²+a+2h²,-2sqrt(L)/r²,2khs],[-2sqrt(L)/r²,L/r²+a,0],[2khs,0,L/r²+c]], a=h²-1+ks², c=k(h²-1)+3bs²+5ds⁴. Fixed wall and origin q=0. Exact quadratic energy identity dE2/dt=1/2 <q,dH_j/dt q>, E2=(||q_t||²+<q,H_j q>)/2, valid for nonstationary background too. Perturbation energy is not separately conserved; the work is background-to-mode exchange at linearized level, not demonstrated full nonlinear depletion. Direct falsifiable prediction: prepare a weak dipole/quadrupole pulse during growth; measure background-induced transfer and residual local response versus frozen or decoupled controls. No imposed arithmetic data.

Actual local NumPy/SciPy velocity Verlet: two completed t=0 injections (R128,256, dx=.2, dt=.05, T360); attempted fine run timed out after two receipts. Early seeds mostly left core before screening, so changed protocol to injection at t75 and T160, R96. First delayed batch hit strict uncoupled equality assertion because a finite scalar seed still self-interacted at k=0; excluded that batch and reran with exactly zero scalar background for k=0 and dt dividing 75 and 1. Five final configurations (60 independent linear perturbation evolutions: three backgrounds x two angular sectors x two seed polarizations each); all assertions passed. Initial vector seed uses lower orbital eigenvector ratio sqrt((j+1)/j); scalar seed r^(j+1) Gaussian. Norm uses dimensionless H1+velocity, not physical energy. Late window 115..160, local r<=16. Refined baseline j1 scalar local peak .09772 vs .00196 frozen saddle and .11386 frozen condensate; global peak .83234 vs .79909 and .85286, all below initial unit norm. Max absolute background work .007258 vs E2init .138064 (~5.26%); this is absolute peak of signed cumulative work, not net positive transfer. j2 scalar late local .06664 vs .00009 and .08. No evidence of large transient gain in these prepared pulses. Persistent local scalar response comparable to ordinary frozen screened scattering, not a distinctive instability. Max energy ledger deviation .000357 over final batch; refined .0000886. Max full background absolute energy deviation 5.08e-7. At k=0 all three trajectories exactly agree; sextic response alters work. Stronger coupling randomized seed case is already near condensate at injection, work small; cannot compare matched screening phase across materials. In t=0 experiments late local j1 scalar .96303 (R128) vs .00006 (R256); frozen saddle .92444 vs .00001, consistent with ordinary cavity return not unique nonlinear amplification. No Floquet exponent, optimized perturbation, toroidal evolution, backreaction, continuum guarantee, direct interacting RH/golden spirals or empirical identification. Chose action (inherited), radial wall, seed shapes, injection timing, material values, grid and observation norm. Random control is a seeded smooth pulse perturbation with selected material values, not a randomized ensemble. No new fundamental physics or general falsification; no notification. Finite model numerical evidence only.

Reproduction: save as u42.py and OPENBLAS_NUM_THREADS=1 python u42.py. Final delayed code as executed (formatting only):
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.sparse import diags,bmat
from scipy.sparse.linalg import spsolve
from scipy.optimize import minimize

def run(R,dx,dt,k,b,d=0,seed=0,T=160):
 n=round(R/dx)-1;r=dx*np.arange(1,n+1);off=np.full(n-1,-1/dx**2)
 def D(u,right=0):
  out=2*u.copy();out[...,1:]-=u[...,:-1];out[...,:-1]-=u[...,1:];out[...,-1]-=right;return out/dx**2
 def mat(a):return diags([off,2/dx**2+a,off],[-1,0,1],format='csc')
 def F(x):
  u,w=x;h=u/r;s=w/r;a=h*h-1
  return -np.array([D(u,R)+(2/r**2+a+k*s*s)*u,D(w)+(k*a+b*s*s+d*s**4)*w])
 def E(x,v):
  h,s=x/r;return dx*(.5*np.sum(v*v)+.5*np.sum(np.diff(np.column_stack([np.zeros(2),x,[R,0]]),axis=1)**2)/dx**2+sum(h*h+r*r*((h*h-1)**2/4+k*(h*h-1)*s*s/2+b*s**4/4+d*s**6/6)))
 def H(x):
  h,s=x/r;C=diags(2*k*h*s)
  return bmat([[mat(2/r**2+3*h*h-1+k*s*s),C],[C,mat(k*(h*h-1)+3*b*s*s+5*d*s**4)]],format='csc')
 u=r*r/np.sqrt(r*r+2)
 for _ in range(15):u+=spsolve(mat(2/r**2+3*(u/r)**2-1),F(np.array([u,np.zeros(n)]))[0])
 base=np.array([u,np.zeros(n)]);lam,z=eigh_tridiagonal(2/dx**2+k*((u/r)**2-1),off,select='i',select_range=(0,0));z=z[:,0];z*=np.sign(sum(z));z/=max(abs(z/r));gamma=np.sqrt(max(0,-lam[0]));st=base.copy();zero=np.zeros_like(base)
 if gamma:
  def fg(y):
   x=y.reshape(2,n);return E(x,zero),-dx*F(x).ravel()
  st=minimize(fg,np.array([u,.35*z]).ravel(),jac=True,method='L-BFGS-B',options=dict(gtol=1e-9,ftol=1e-14,maxiter=16000,maxcor=30)).x.reshape(2,n)
  for _ in range(8):st+=spsolve(H(st),F(st).ravel()).reshape(2,n)
 assert np.max(abs(F(st)))<1e-8
 J=np.array([1,1,2,2]);L=(J*(J+1))[None,:,None];ang=1/r**2
 q0=np.zeros((4,3,n));q0[0,2]=r**2*np.exp(-r*r/16);q0[2,2]=r**3*np.exp(-r*r/16)
 for i,j in [(1,1),(3,2)]:
  q0[i,0]=r**j*np.exp(-r*r/16);q0[i,1]=np.sqrt((j+1)/j)*q0[i,0]
 if seed:
  rng=np.random.default_rng(seed);q0*=1+.2*sum(rng.normal()*np.cos(m*r/8)/m for m in range(1,6))
 def norm(q,p,core=False):
  sl=slice(None,round(16/dx)) if core else slice(None)
  grad=np.diff(np.concatenate([np.zeros(q.shape[:-1]+(1,)),q,np.zeros(q.shape[:-1]+(1,))],axis=-1),axis=-1)/dx
  return np.sqrt(dx*(np.sum(q[...,sl]**2+p[...,sl]**2,axis=(-2,-1))+np.sum(grad[...,sl]**2,axis=(-2,-1))))
 q0/=norm(q0,np.zeros_like(q0))[:,None,None];q=np.zeros((3,4,3,n));p=np.zeros_like(q)
 def coeff(x):
  h,s=np.moveaxis(np.stack([x,base,st])/r,1,0);a=h*h-1+k*s*s;c=k*(h*h-1)+3*b*s*s+5*d*s**4
  return h[:,None,:],s[:,None,:],a[:,None,:],c[:,None,:]
 def action(q,C):
  h,s,a,c=C;U,V,W=np.moveaxis(q,2,0);couple=2*k*h*s;cross=-2*np.sqrt(L)*ang
  return D(q)+np.stack([((L+2)*ang+a+2*h*h)*U+cross*V+couple*W,(L*ang+a)*V+cross*U,L*ang*W+c*W+couple*U],axis=2)
 def en(q,p,C):return .5*dx*np.sum(p*p+q*action(q,C),axis=(-2,-1))
 def work(q,C0,C1):
  h,s,a,c=C0;H,S,A,C=C1;U,V,W=np.moveaxis(q,2,0)
  return .5*dx*np.sum((A-a+2*(H*H-h*h))*U*U+(A-a)*V*V+(C-c)*W*W+4*k*(H*S-h*s)*U*W,axis=-1)
 x=base.copy();x[1]=1e-4*z if k else 0;v=zero.copy();v[1]=gamma*x[1];E0=E(x,v);C=coeff(x);E2=en(q,p,C);integ=np.zeros((3,4));a=F(x);f=-action(q,C);rec=[];maxerr=0;maxe=0
 for i in range(round(T/dt)+1):
  if i==round(75/dt):
   q=np.repeat(q0[None],3,axis=0);p=np.zeros_like(q);E2=en(q,p,C);f=-action(q,C)
  if i%round(1/dt)==0 and i>=round(75/dt):
   rec.append((i*dt,norm(q,p),norm(q,p,True),integ.copy()));maxerr=max(maxerr,np.max(abs(en(q,p,C)-E2-integ)));maxe=max(maxe,abs(E(x,v)-E0))
  if i==round(T/dt):break
  v+=dt/2*a;x+=dt*v;a=F(x);v+=dt/2*a;C1=coeff(x)
  p+=dt/2*f;qn=q+dt*p;integ+=work((q+qn)/2,C,C1);q=qn;C=C1;f=-action(q,C);p+=dt/2*f
 times=np.array([z[0] for z in rec]);G=np.array([z[1] for z in rec]);loc=np.array([z[2] for z in rec]);W=np.array([z[3] for z in rec])
 def window(lo,hi):
  m=(times>=lo)&(times<=hi);return np.round(np.max(G[m],axis=0),5).tolist(),np.round(np.max(loc[m],axis=0),5).tolist()
 print(f'R={R} dx={dx} dt={dt} k={k:.5g} b={b:.5g} d={d} seed={seed} gamma={gamma:.8g} E2init={E2.round(6).tolist()} Eerr={maxe:.3g} ledger={maxerr:.3g} workmax={np.max(abs(W),axis=0).round(6).tolist()} early={window(75,115)} late={window(115,T)}',flush=True)
 assert np.isfinite(G).all() and maxerr<.01 and maxe<.001
 if k==0:assert np.max(abs(G[:,0]-G[:,1]))<1e-12
 return G,loc,W
if __name__=='__main__':
 for dx,dt,k,b,d,seed in [(.4,.05,.5,1,0,0),(.2,.025,.5,1,0,0),(.4,.05,0,1,0,0),(.4,.05,.5,1,4,0),(.4,.05,.57,1.4,0,42)]:run(96,dx,dt,k,b,d,seed)
~~~
For initial-injection replay replace both round(75/dt) occurrences by 0, early/late windows by (0,140),(140,T), call run(128,.2,.05,.5,1,T=360) and run(256,.2,.05,.5,1,T=360); equivalent to first completed local code for nonzero k. No fine initial-injection result claimed.

Rounded final receipt, columns dx dt k b d seed, dynamic E2init (4 modes), dynamic workmax, background energy error, ledger error, late local j1 scalar (dynamic/saddle/condensate):
~~~text
.4 .05 .5 1 0 0 [.137971,.155348,.196359,.354744] [.007159,.000151,.006569,.000394] 9.26e-8 .000355 [.09873,.002,.11474]
.2 .025 .5 1 0 0 [.138064,.155162,.196431,.354649] [.007258,.00015,.006674,.000398] 2.32e-8 .0000886 [.09772,.00196,.11386]
.4 .05 0 1 0 0 [.13605,.157484,.192097,.358834] [0,0,0,0] 0 .000355 [.00011,.00011,.00011]
.4 .05 .5 1 4 0 [.144078,.1554,.199669,.354966] [.006903,.000129,.006131,.000252] 8.69e-8 .000355 [.09725,.002,.1079]
.4 .05 .57 1.4 0 42 [.160716,.158293,.217516,.353521] [.000228,.000005,.000251,.00001] 5.08e-7 .000357 [.12893,.0025,.1277]
~~~

RESUME HERE: manager should audit tangent operator, work identity and distinction between local scattering and true amplification. Avoid another radial parameter sweep. Next distinct step: perturb with angular wave packets at matched background growth phase and test maximum gain via adjoint propagator if needed, or move to a freely evolving two-defect/complex phase geometry to test actual spiral coupling. No independent arithmetic spectrum, no physical RH claim.