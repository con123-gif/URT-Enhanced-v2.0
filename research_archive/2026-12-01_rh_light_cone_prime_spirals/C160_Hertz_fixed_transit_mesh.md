# C160 — fixed-transit elastic chain refinement of contact release (2026-12-08)

Manager handoff; P1/G1 OPEN. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the specified finite model only. Continuation of C159 (blob 853a9ec14e9db703d47eb313b96a15326fb9bb8c), which demonstrated a nonzero Hertz release-time tangent for two half-masses per body. Read AGENTS, opening state/log/protocol/continuity sections, and manager BOARD tail (blob b9bce383270fc5021ca2447a03361988eefc5ef4). M157 is on central-force dwell scaling, distinct from this lane. No alteration of old notes, schedules, gates, or workflows. Historical novelty search incomplete; no claim of novel fundamental physics.

Hypothesis: nonzero release-time derivative is due to finite elastic transit time, rather than a two-lump discretization artifact. Each of three equal rods of length L and mass m is discretized into n nodes, spacing L/(n-1); axial spring stiffness k=(n-1) EA/L, endpoint half mass and other nodes equal mass m/(n-1). Thus total mass, static end-to-end stiffness EA/L and continuum sound speed c=sqrt(EA L/m) are fixed as n varies. In dimensionless C159 units, K=EA/L in units mv*^2/ell^2, ell=(mv*^2/k_contact)^(1/(p+1)), time ell/v*. Transit time L/c=sqrt(m/(EA/L)) becomes 1/sqrt(K) in these units. Internal forces linear, contact force [g]_+^p where g is end compression, positive incident COM speed profile (1,0,-1)+e(1,-2,1) normalized by sqrt(1+3e^2). Total energy 1, momentum 0. No external drive, arithmetic frequency or fitted zeta information. Exact finite Hamiltonian H=sum m_i v_i^2/2 + (n-1)K sum internal extension^2/2 + sum [g]_+^(p+1)/(p+1). Opposite pair forces conserve momentum. Symmetry yields simultaneous release for e=0, but the release-time derivative is not forced to vanish. Integrate tangent M b''=-Hessian(V)b, event derivative t_i'=- (b_left-b_right)/(v_left-v_right) at transverse opening. Benchmark prediction: measure derivative of release-time difference with respect to incident antisymmetric velocity at fixed rod mass, calibrated axial stiffness, contact coefficient and impact energy. Vary transit time independently.

Executed local Python NumPy/SciPy: 25 base variational runs (three Hertz stiffnesses plus linear/quadratic controls, n=2,4,8,16,32), 32 additional completed runs (Hertz three stiffnesses and linear control: tighter time tolerance, n=64, uniform-mass alternative at n=32, two centered differences), 6 random-stiffness runs n=8,16. A fifth refinement group (quadratic) hit the wall-clock cap before completing; excluded from claims; quadratic base grid sweep completed. No assertion failure in completed groups; energy drift <2e-7, momentum <1e-10 per completed run by assertions, not an exact aggregate maximum; initial 25 max energy drift 2.28e-11. All listed base events unique. All completed extra refinement assertions passed. C159 n=2 values reproduced to <5e-11.

Results (K; n=2,4,8,16,32,64; uniform32; tight32; centered differences h=.005,.0025):
- Hertz 4: 1.15258576081, .482787605875, .419608698285, .423510688120, .424055252013, .424993189484; .457827374159; .424055251496; .423844271944,.424002521558.
- Hertz 16: .363612757751,.173648789403,.143450787614,.140744467256,.140196190425,.140089355805; .155270867452; .140196190364; .139903974594,.140123152812.
- Hertz 64: .088654851581,.044406174429,.038295950202,.037778173184,.037660139546,.037641793529; .040328617881; .037660139552; .037339844933,.037580082887.
- Linear 16: -2.480450107451,-2.482494855812,-2.453625475299,-2.476741213672,-2.467679100225,-2.464078150424; -2.442714907027; -2.467679096888; -2.467878844137,-2.467732392891.
- Quadratic 16: 3.098807124135,2.837553261069,2.798199238368,2.796072998755,2.795966163984 (n<=32 only).
- Random K 18.6150770564,20.5309764472,10.7394815185: n8/16 .132643872853/.133832904907, .122481187480/.117254568921, .214487480181/.207378566266.

Hertz 32->64 relative changes <0.23%; all three remain positive, alternative mass assignment positive. Max completed tighter tolerance change <3.4e-9, max h=.0025 FD vs tangent <8.1e-5. K*slope at n64 =1.69997,2.24143,2.40907, unlike C159 two-lump values; no rigorous asymptotic. Hence evidence against exact Hertz cancellation for finite elastic transit survives refinement at fixed physical stiffness, not proof of continuum convergence or of a universal threshold. The linear and quadratic controls differ strongly; no persistent spectral frequencies or arithmetic spectrum measured. Selected homogeneous 1D rods, idealized interface force, independently selected stiffnesses, one seed, finite grids and times, numerical tolerances and post-inspection assertion margins, no interval enclosure or independent solver/CI/lab. No broad RH falsification.

Replay (completed subset, Python; OPENBLAS_NUM_THREADS=1 recommended):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
S=np.array([1.,0.,-1.]); A=np.array([1.,-2.,1.]); rng=np.random.default_rng(160)
def run(n,K,p,e=0,tangent=False,tol=2e-10,mass_rule='trapezoid'):
 w=np.ones(n); w[[0,-1]]=.5 if mass_rule=='trapezoid' else 1.; m=np.tile(w/w.sum(),3); k=(n-1)*K
 N=3*n; left=np.array([n-1,2*n-1]); right=left+1
 def force(q,c):
  x=q.reshape(3,n); d=k*np.diff(x,axis=1); f=np.zeros_like(x); f[:,:-1]+=d; f[:,1:]-=d; f=f.ravel(); f[left]-=c; f[right]+=c; return f/m
 def rhs(t,z):
  q,v=z[:2*N].reshape(2,N); g=q[left]-q[right]; gp=np.maximum(g,0); f=force(q,gp**p)
  if not tangent:return np.r_[v,f]
  b,u=z[2*N:].reshape(2,N); dg=b[left]-b[right]; jac=p*np.where(g>0,np.maximum(g,1e-100)**(p-1),0)
  return np.r_[v,f,u,force(b,jac*dg)]
 def event(i):
  def f(t,z):return z[right[i]]-z[left[i]]
  f.direction=1; return f
 z=np.r_[np.zeros(N),np.repeat((S+e*A)/np.sqrt(1+3*e*e),n)]
 if tangent:z=np.r_[z,np.zeros(N),np.repeat(A,n)]
 sol=solve_ivp(rhs,(0,5),z,events=[event(0),event(1)],method='DOP853',rtol=tol,atol=tol*.01,max_step=min(.04,.6/(n*np.sqrt(K))))
 assert sol.success and all(len(x)>=1 for x in sol.t_events)
 q,v=sol.y[:N],sol.y[N:2*N]; d=np.diff(q.reshape(3,n,-1),axis=1); g=q[left]-q[right]
 E=.5*np.sum(m[:,None]*v*v,axis=0)+.5*k*np.sum(d*d,axis=(0,1))+np.sum(np.maximum(g,0)**(p+1),axis=0)/(p+1); P=m@v
 er=max(abs(E-1)); pr=max(abs(P)); assert er<2e-7 and pr<1e-10
 assert np.all(g[:,-1]<0)
 if tangent:
  a=[]
  for i in range(2):
   z=sol.y_events[i][0]; q,v,b,u=z.reshape(4,N); speed=v[left[i]]-v[right[i]]; assert speed<-.05; a.append(-(b[left[i]]-b[right[i]])/speed)
  result=a[0]-a[1]
 else:result=sol.t_events[0][0]-sol.t_events[1][0]
 return result,er,pr,tuple(map(len,sol.t_events))
if __name__=='__main__':
 for p in [1.5,1.,2.]:
  for K in ([4.,16.,64.] if p==1.5 else [16.]):
   for n in [2,4,8,16,32]:
    print(p,K,n,run(n,K,p,tangent=True),flush=True)
 for p,K,n in [(1.5,4.,32),(1.5,16.,32),(1.5,64.,32),(1.,16.,32)]:
  a=run(n,K,p,tangent=True); b=run(n,K,p,tangent=True,tol=2e-12); c=run(n,K,p,tangent=True,mass_rule='uniform'); d=run(n*2,K,p,tangent=True)
  fd=[]
  for h in [.005,.0025]:
   z=run(n,K,p,e=h); y=run(n,K,p,e=-h)
   fd.append((z[0]-y[0])/(2*h)); assert abs(z[0]+y[0])<1e-8
   assert z[3]==y[3]==(1,1)
  for item in [a,b,c,d]:assert item[3]==(1,1)
  assert abs(fd[-1]-a[0])<.002 and abs(a[0]-b[0])<1e-5
  if p==1.5:assert min(a[0],c[0],d[0])>.02 and abs(d[0]/a[0]-1)<.01
  print('refine',p,K,a,d,c,b,fd,flush=True)
 for K in np.exp(rng.uniform(np.log(4),np.log(64),3)):
  a=run(8,K,1.5,tangent=True);b=run(16,K,1.5,tangent=True);assert a[0]>0 and b[0]>0 and a[3]==b[3]==(1,1);print(K,a,b,flush=True)
~~~

RESUME HERE: finite transit defeats exact lumped cancellation within tested meshes. Next derive a continuum rod boundary impedance correction independently (not another grid sweep), or terminate this contact mechanism as an arithmetic-spectrum candidate unless manager supplies a measurable autonomous spectral hypothesis. No substantial discovery meeting notification bar.
