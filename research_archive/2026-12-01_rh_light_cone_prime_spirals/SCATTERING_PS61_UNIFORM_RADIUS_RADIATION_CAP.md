# PS61 — 2026-12-04 — uniform nonlinear radius and radiation cap

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped analytic inequality and executed finite model; arithmetic generation, nonlinear scattering and material realization OPEN. Manager independent audit requested. Read current AGENTS.md, docs/CONTINUITY_PROTOCOL.md, BOARD.md (latest retrieved M67), SCATTERING.md (tail), PS59 and PS60 (source commit 3fa11d1f8fce4216225f4e8459650afaacc8fea3). Dedicated AGENTS.md returned 404. Current chat PS51–60 supplied continuity; unrelated Cathedral state/CI and full historical conversations not exhaustively recovered. No protected or old records changed. This is the uniform-in-time extension of PS60, not another equivalent RH criterion.

## Exact upper crossing exclusion using both phase charges

Same autonomous two complex chains, mediator and positive-square lab Hamiltonian as PS59–60. In rotating coordinates f2-f1=Omega>0 choose **f1<0<f2**, |fj|<wj; let m=min(-f1,f2)>0, Q=sqrt(D1 D2)/g, where Dj is the positive surface load of the entire guide (for a finite guide use its actual finite load). K=H-f1 C1-f2 C2. Let r=|q|, p=dot q, vj=dot Uj, C1=L1-Lq, C2=L2+Lq, S=C2-C1. The exact kinetic-plus-potential inequality of PS59 gives

  B(r)=K+Omega² (r-Q)_+²/2,
  |p|²+sum_j ||vj||² <= 2 B(r).

B(r) is nonnegative on accessible configurations. No linearization or prescribed frequency: the rotations are a coordinate change. Lab phase charges satisfy Lq=Omega r²+Im(conj(q)p), Lj=fj||Uj||²+Im <Uj,vj>. Completing a square yields

  L2 >= -||v2||²/(4 f2),
  -L1 >= -||v1||²/(4 |f1|).

Thus the conserved S=2Lq+L2-L1 obeys the exact inequality

  S >= F(r)=2 Omega r²-2 r sqrt(2 B(r))-B(r)/(2m).   (PS61)

We used separate upper bounds on mediator and guide kinetic energies, so not sharp. For any R>r(0) with B(R)>=0 and F(R)>S, continuity prohibits reaching R at any time of existence. If B(R)<0 it is also inaccessible. This is a sufficient barrier, not a statement about the sign of F' globally. The positive lab Hamiltonian bounds chain positions and velocities, plus mediator radius via its completed square, and the lattice evolution is locally Lipschitz on the finite-energy Hilbert space; hence global existence for the bounded positive springs assumed in PS59. The bound holds even with infinitely many radiative sites.

Consider r(0)=Q+d, d>0, p(0)=0, a single first-guide displacement seed of size o(d) with zero rotating velocity and all other fields zero. Then K=o(d²) >=0 and S=2Omega(Q+d)²+O(seed²). At the proposed barrier R=Q+c d, c>2 fixed,

  sqrt(2B(R))=Omega c d+o(d),
  F(R)-S=2 Omega Q (c-2)d+o(d)>0

for sufficiently small d. In particular c=3 works near onset. This does not assume a particular orbit, linear growth rate or nonlinear saturation. Together with PS59 lower crossing condition (which may require a stronger seed scaling; PS61 alone needs only o(d)), it bounds the radius from above for all time. In numerical tests use seed=0.1 (d/Q)^2 and check strict margin directly rather than relying on an unquantified asymptotic.

Combine with PS60's cut load Q_L<=Q:

  sum E_Rj(t) <= [K+Omega²(R-Q_L)_+²/2]/min_j(1-|fj|/wj), all t.

This is a time-uniform O(d²) bound on net remote energy for cuts chosen sufficiently deep that Q-Q_L=O(d). For fixed cut L the extra offset Q-Q_L must be retained, so the asymptotic d² scaling need not hold at fixed L. The limiting load is attained as L tends to infinity; no need to assume outgoing packets to establish the inequality. If asymptotically escaping energy exists, its amount is bounded by the limit of the same caps. No existence of an outgoing decomposition, convergence, or bound on repeated emission/reabsorption established. This closes the specific PS60 missing uniform upper radius cap in the weak-seed near-onset regime. It also constrains the scale of the near field: completing the same quartic square for z=|ab| gives z <= Omega²(r-Q)_+/g + Omega sqrt(2B)/g. Dropping nonnegative terms in K then yields sum <Uj,(Lopj-fj²)Uj> <= 2K+2gr z = O(d), hence sum ||Uj||²=O(d) for fixed positive onsite gaps. Different scalings of near-field amplitude and remote energy are genuine conservation consequences, not evidence of arithmetic.

All terms use unit masses, frequency inverse time, phase charge position²/time; f C and Omega²r² are energies. The proof is independent of any maximizer for Q; the numerical choice of f approximates the previous PS58 optimizer and has the required strict signs. No zeta, primes, golden frequencies, fitted constants, or externally driven phases.

## Executed tests

12 autonomous integrations: uniform, finite-prefix power-law, seeded random spring controls, each at 5%, 2%, 1% radius excess, with 5% spatial/tolerance refinement. Durations 110, 173.925, 245.967 model time units (scaled as sqrt(0.05/rel)). Finite-guide Q_N used in crossing margin; finite-cut Q_L used for radiation cap. Max sampled H,C1,C2,K absolute drift 4.9738e-13; all strict crossing, pointwise charge, remote-energy, conservation and refinement assertions passed. The 5% max absolute near-field norm 1.09225, 1% max .48456. All sampled excess-radius ratios (r-Q)/d <=1.491. 5% uniform/power/random max remote lab energies .002262033/.002004949/.002325946, analytic time-uniform caps .593634755/.591711055/.601578597; 1% max remote energies 6.77089e-9/6.36272e-9/8.05960e-9. Minimum strict F(R)-S margin .446450466 (power 1%). Max cap/d² 15.2377281. The caps are loose, and these finite windows do not support inference of the *actual* radiation exponent. Far-end wave norm at 1% reached ~3.06e-6, unlike the shorter 5% tests (<4e-30); no claim that long runs are reflection-free. Only 5% refinement performed. Model and parameters investigator-selected, no energy-matched alternative material, no CI replay or laboratory test. Analytic infinite-guide statement does not depend on finite numerical tail errors. No independent certification yet.

Executed local /tmp/ps61.py, OPENBLAS_NUM_THREADS=1 python /tmp/ps61.py. Reproduction:

~~~python
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.integrate import solve_ivp
w=np.array([2.,3.]); k=np.array([3.,4.]); Om=1.5; g=2.; M=12; L=24
rand=np.random.default_rng(541204).uniform(.75,1.25,(2,M))
def bonds(name):
 f=np.ones((2,M))
 if name=='power': f[:]=(1+np.arange(M)/5)**(-.4)
 if name=='random': f[:]=rand
 return k[:,None]*f
def load(f,b,finite=False):
 z=w*w-f*f; y=z.copy() if finite else (z+np.sqrt(z*z+4*k*z))/2
 for j in range(b.shape[1]-1,-1,-1): y=z+b[:,j]*y/(b[:,j]+y)
 return y
def run(name,rel,N,tol=1e-9,seed_mult=.1):
 b=bonds(name); opt=minimize_scalar(lambda x:-np.prod(load(np.array([x,x+Om]),b)),bounds=(-2+1e-10,1.5-1e-10),method='bounded',options={'xatol':1e-13}); f=np.array([opt.x,opt.x+Om]); m=min(-f[0],f[1]); assert m>0
 Q=np.sqrt(np.prod(load(f,b)))/g; d=rel*Q; r0=Q+d; rb=Q+3*d; seed=seed_mult*rel**2; T=110*np.sqrt(.05/rel)
 spr=np.c_[b,np.broadcast_to(k[:,None],(2,N-1-M))]; QN=np.sqrt(np.prod(load(f,spr,True)))/g; QL=np.sqrt(np.prod(load(f,spr[:,:L-1],True)))/g
 eta=1-np.abs(f)/w; u=np.zeros((2,N),complex); u[0,0]=seed; v=np.zeros_like(u); z=np.r_[u.ravel(),v.ravel(),r0+0j,0j]
 def unpack(z):return z[:2*N].reshape(2,N),z[2*N:4*N].reshape(2,N),z[-2],z[-1]
 def rhs(t,z):
  u,v,q,p=unpack(z); a,B=u[:,0]; df=np.diff(u); F=-(w*w-f*f)[:,None]*u-2j*f[:,None]*v
  F[:,:-1]+=spr*df; F[:,1:]-=spr*df
  F[0,0]-=g*q.conjugate()*B+g*g/Om**2*abs(B)**2*a; F[1,0]-=g*q*a+g*g/Om**2*abs(a)**2*B
  return np.r_[v.ravel(),F.ravel(),p,-2j*Om*p-g*a.conjugate()*B]
 def obs(z):
  u,v,q,p=unpack(z); vv=v+1j*f[:,None]*u; pp=p+1j*Om*q
  H=.5*(np.sum(abs(vv)**2+w[:,None]**2*abs(u)**2)+np.sum(spr*abs(np.diff(u))**2)+abs(pp)**2+Om**2*abs(q+g*u[0,0].conjugate()*u[1,0]/Om**2)**2)
  J=np.imag(np.sum(u.conjugate()*vv,axis=1)); Jq=np.imag(q.conjugate()*pp); C=np.array([J[0]-Jq,J[1]+Jq]); K=H-f@C
  ER=.5*(np.sum(abs(vv[:,L:])**2+w[:,None]**2*abs(u[:,L:])**2,axis=1)+np.sum(spr[:,L:]*abs(np.diff(u[:,L:]))**2,axis=1)); JR=np.imag(np.sum(u[:,L:].conjugate()*vv[:,L:],axis=1))
  return np.r_[H,C,K,abs(q),ER,JR,np.linalg.norm(u),np.linalg.norm(u[:,-8:])]
 o0=obs(z); K=o0[3]; S=o0[2]-o0[1]; B=K+.5*Om**2*max(rb-QN,0)**2; margin=2*Om*rb**2-2*rb*np.sqrt(2*B)-B/(2*m)-S; cap=(K+.5*Om**2*max(rb-QL,0)**2)/min(eta)
 assert margin>0
 ts=np.linspace(0,T,601); sol=solve_ivp(rhs,(0,T),z,t_eval=ts,rtol=tol,atol=tol*1e-5,max_step=.18,method='DOP853'); assert sol.success
 o=np.array([obs(a) for a in sol.y.T]); drift=np.max(abs(o[:,:4]-o0[:4])); BB=K+.5*Om**2*np.maximum(o[:,4]-QN,0)**2; lower=2*Om*o[:,4]**2-2*o[:,4]*np.sqrt(2*BB)-BB/(2*m); er=o[:,5:7].sum(axis=1)
 assert drift<1e-7 and np.max(lower-S)<1e-7 and max(o[:,4])<rb and max(er)<=cap+1e-8
 print(name,rel,N,'Q',Q,'f',f,'margin',margin,'radius max relative excess',max(o[:,4]-Q)/d,'wave',max(o[:,9]),'ER',max(er),'cap',cap,'cap/d^2',cap/d**2,'drift',drift,'tail',max(o[:,-1]),flush=True)
 return o
if __name__=='__main__':
 for name in ['base','power','random']:
  for rel in [.05,.02,.01]:
   a=run(name,rel,192)
   if rel==.05:
    b=run(name,rel,256,tol=1e-11); assert np.max(abs(a[:,4:10]-b[:,4:10]))<2e-6
~~~

Physical discriminator: independently calibrate gap frequencies, surface stiffness, g, Omega; prepare circular mediator with radius Q+d and seed smaller than d. Measure H, both phase charges and r. Choose R by strict F(R)>S before observing evolution, then test crossing and remote energy at cuts with separately measured Q_L. A verified violation falsifies this isolated Hamiltonian or identifies missing torque, damping or forcing. This is generic conservation, not arithmetic-specific. No substantial fundamental discovery or decisive broad RH-as-physics falsification.

RESUME HERE: stop extending purely generic mediator inequalities; PS61 completes scoped near-onset net radiation cap. To discriminate arithmetic from generic trapping, derive a native cusp continuum counterpart with physically local self-consistent mediator and independent geometry controls (same spectral gap, distinct taper/topology), or retire this lattice as an arithmetic generator. Test whether its scattering delay spectrum can exhibit a log-length hierarchy without prescribed frequencies or arithmetic indexing. No more equivalent criteria or generic radius bounds. Manager audit requested for charge signs, uniform crossing proof, and cut-depth dependence. P1/G1 OPEN; no user notification.
