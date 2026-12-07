# P-Z138 — 2026-12-07 — geometry optimization versus perfect wave matching

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped variational/scattering result; P1/G1 OPEN. Manager audit requested via this separate lane note. Preflight: AGENTS a45bff80, continuity 61459cfd, protocol ca67d897, opening research state 91e1c96f and log 4fccb595, BOARD 7eb93135 through M146, ZERO_EXCLUSION 9dcabf1b, exact P-Z137 commit faaa0d8e1e9d2ca976a1e79169d8588a4b85e72c. Recovered conversation summaries on December 1 echo, geometry, scattering and Dec 6 I103 prescribed branching; no complete transcripts or all auxiliary records. Earlier P-Z137 fixed lengths while optimizing areas. I103 prescribed topology, so does not address the geometry optimization here. Latest Cathedral summary 7bff68dc PASS for 7f5d41b unrelated to this experiment. No old gate, schedule, manager board, workflow or previous evidence modified.

## Exact result

In the scalar elastic/transport design family of P-Z137, let F_e be positive descendant load on edge e, and minimize J=sum L_e(C_m F_e²/A_e^m+lambda A_e), with m>0, C_m and lambda positive and dimensionally appropriate. Eliminating A gives A_e=(m C_m/lambda)^(1/(m+1)) F_e^alpha, alpha=2/(m+1); optimized cost equals (1+1/m)lambda sum L_e A_e. Take now freely movable internal vertices in Euclidean space and fixed root and leaves. Common scalar wave speed and characteristic impedance proportional to area are independent ideal-model assumptions. This is a quasistatic design objective, not a derivation of vector rod junction mechanics or time evolution.

For elastic compliance m=1, alpha=1, cost is proportional to sum_e F_e L_e = sum_l F_l sum_(e on path l) L_e >= sum_l F_l |x_l-x_root|, by the triangle inequality. The direct star attains the lower bound; it can be represented in any fixed tree topology allowing zero-length internal edges. Equality forces every positive-load path to be monotone straight along its root-to-leaf ray. If descendant leaves have distinct rays, any edge shared by them must have zero length. Thus the exact material cost that generates perfect scalar impedance matching in P-Z137 cannot also select nondegenerate branching geometry from free vertex locations with these boundary conditions. Collinear leaves can share lengths but leave placement undetermined. If zero-length edges are forbidden the infimum may not be attained. This argument applies to all finite rooted trees, not just the numerical fork.

For m<1, alpha>1, F_e^alpha >= sum_(l below e) F_l^alpha, strict on any shared positive edge. Direct star is again optimal. For m>1, alpha<1, joining paths may reduce cost. Consider one movable junction and three terminals, root 0 and children 1,2. Normalize total load to 1; child fractions f,1-f. Let weights w0=1, w1=f^alpha,w2=(1-f)^alpha. At an interior optimum of convex weighted length J*=sum_i w_i |x-x_i|, stationarity sum_i w_i u_i=0, where u_i points from junction to terminal i. For a noncollinear triple of terminals the weighted length is strictly convex (equality in each triangle inequality along a candidate segment would require all terminals collinear), hence optimum unique. Interior force balance requires w0²=w1²+w2²+2w1w2 cos Theta, Theta the child angle. At a terminal k the exact convex subgradient criterion is |sum_(i != k) w_i (x_k-x_i)/|x_k-x_i||<=w_k. At m>1 the three weights satisfy strict triangle inequalities, but boundary locations can still cause terminal collapse; do not infer interior solution universally.

Attach a scalar acoustic/transmission-line junction to the resulting geometry with Z_i proportional to w_i, common node field and conserved conjugate flux; the normalized real lossless scattering matrix is S=2 v v^T/(v^T v)-I, v_i=sqrt(Z_i). This can be verified by continuity and signed flux balance; S^T S=I because the rank-one term is twice an orthogonal projector. For root incidence r=(Z0-Z1-Z2)/(Z0+Z1+Z2). Reflection power R=r². This uses ideal semi-infinite child lines or matched terminations; it is NOT a 3D vector rod scattering law. For an interior optimized fork, define b=w1/(w1+w2). Then

 c = sqrt(1-4 b(1-b) sin²(Theta/2)),  R=((1-c)/(1+c))².

Equal loads give c=cos(Theta/2) and R=tan^4(Theta/4). Therefore any noncollinear interior optimized fork has strictly positive reflection in this ideal scalar model; perfectly matched optimum is geometrically degenerate. Equal child loads, m=2: Theta=74.93462242 degrees, R=.0132280665265. m=3: Theta=90 degrees, R=.0294372515229. No arithmetic data, golden ratio, fitted constant or RH enters. This is a scoped incompatibility of two design goals, not a universal impossibility of reflectionless branching in other media or other energy functionals. The m>1 objective is a surrogate design cost, not ordinary elastic compliance; wave dynamics assumed identical after design. No arithmetic transfer-tail estimate is paid.

## Executed receipt

Local Python/NumPy/SciPy, 60 independent convex fork configurations (3 load profiles x 5 terminal angle layouts x 4 material exponents). Two objective solution methods per case: subgradient endpoint test or BFGS interior, versus derivative-free Nelder-Mead. For both m=.5 and m=1 all 15 configurations collapsed to root. For each m=2,3, 9 interiors and 6 root optima. No child endpoint optima in this sample. Across all 60 maximum objective disagreement 1.503464019947387e-12; among 18 interiors max force balance residual 2.1655823724149294e-08 and angle cosine error 2.7491001641788415e-08. All 60 three-port scattering matrices checked for orthogonality and reflection identity, max orthogonality residual 2.2818316142071583e-16. All assertions passed. The numerical solver success flag is not used as proof; checked analytic gradient residual and independent objective instead. Exact convex arguments establish global result independently of numerical accuracy. Selected dimensions, exponents, load profiles, seed and terminals are controls, not physically derived universal constants. No laboratory validation or independent CI. Geometry units arbitrary fixed reference length; loads normalized by total, reflection dimensionless; actual angle may be altered by finite junctions, bending, prestress or a different impedance law.

Executed replay:
~~~python
import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(138)
maxgap=maxbal=maxscatter=0.; counts={}; maxangleerr=0.
for profile in ['uniform','power','random']:
 for j,ang in enumerate([.15,.35,.65,1.,1.35]):
  f=.5 if profile=='uniform' else (j+2)**-1/(1+(j+2)**-1) if profile=='power' else rng.uniform(.2,.8)
  a=np.array([[0.,0.],[np.cos(ang),np.sin(ang)],[1.4*np.cos(ang),-1.4*np.sin(ang)]])
  for m in [.5,1.,2.,3.]:
   alpha=2/(m+1);w=np.array([1.,f**alpha,(1-f)**alpha])
   def fun(x):return w@np.linalg.norm(x-a,axis=1)
   endpoint=None
   for k in range(3):
    mask=np.arange(3)!=k;d=a[k]-a[mask];v=np.sum(w[mask,None]*d/np.linalg.norm(d,axis=1)[:,None],axis=0)
    if np.linalg.norm(v)<=w[k]+1e-13:endpoint=k;break
   if endpoint is not None:x=a[endpoint].copy();key=f'endpoint{endpoint}'
   else:
    def grad(x):
     d=x-a;return np.sum(w[:,None]*d/np.linalg.norm(d,axis=1)[:,None],axis=0)
    z=minimize(fun,a.mean(axis=0),jac=grad,method='BFGS',options={'gtol':1e-11});x=z.x;key='interior'
    bal=np.linalg.norm(grad(x));maxbal=max(maxbal,bal);assert bal<2e-7
    d=a-x;d/=np.linalg.norm(d,axis=1)[:,None];cos=np.dot(d[1],d[2]);pred=(w[0]**2-w[1]**2-w[2]**2)/(2*w[1]*w[2]);maxangleerr=max(maxangleerr,abs(cos-pred));assert abs(cos-pred)<1e-6
    c=np.sqrt(w[1]**2+w[2]**2+2*w[1]*w[2]*cos)/(w[1]+w[2]);rgeom=(c-1)/(c+1);r=(w[0]-w[1]-w[2])/sum(w);assert abs(r-rgeom)<1e-6
   z=minimize(fun,a.mean(axis=0),method='Nelder-Mead',options={'xatol':1e-11,'fatol':1e-13,'maxiter':3000});gap=abs(z.fun-fun(x));maxgap=max(maxgap,gap);assert gap<1e-7
   if m<=1:assert endpoint==0
   v=np.sqrt(w);S=2*np.outer(v,v)/(v@v)-np.eye(3);err=np.max(abs(S.T@S-np.eye(3)));maxscatter=max(maxscatter,err);assert err<1e-14
   R=S[0,0]**2;assert abs(R-((w[0]-w[1]-w[2])/sum(w))**2)<1e-14
   counts[(m,key)]=counts.get((m,key),0)+1
   if key=='interior': print(profile,j,m,'branch',x,'cost gain',fun(a[0])-fun(x),'R',R,'angle deg',np.degrees(np.arccos(np.clip(cos,-1,1))))
print('counts',counts,'max objective gap',maxgap,'force residual',maxbal,'angle cos error',maxangleerr,'scattering unitarity residual',maxscatter)
~~~

Physical discriminator: use a weighted-tension planar junction (separate design stage), then build corresponding scalar transmission channels with independently measured impedances proportional to those tensions; terminate child channels in matched loads, measure incident/reflected pulse power, and compare to measured child angle. Independently vary tension ratios or choose a non-optimal geometry with identical impedances (same R, angle no longer constrained). This separates geometry optimization from scattering. The angle relation is a joint design prediction, not a wave law for arbitrarily bent rods. Need calibrate actual material energy and verify no added reactive elements or higher transverse modes. No fundamental discovery or decisive broad falsification and no routine notification.

RESUME HERE: the elastic material optimum cannot generate a nondegenerate tree without further spatial constraints or nonlocal material terms; the concave cost can generate branching but breaks exact matching. Next distinct attempt: reciprocal geometry with an independently measured bending or junction energy, test whether it can reconcile matching with nondegenerate lengths and whether delays are selected rather than boundary-imposed. Alternatively consider continuum wave transport through self-generated domains, not further surrogate-exponent sweeps. P1/G1 remain open; manager audit requested.