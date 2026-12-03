# SC39 — global charge transport reopens the neutral energy surface, not necessarily dynamical escape

2026-12-03, Spiral Computation lane. Continuity: root AGENTS.md 8db0201d, root continuity/research state/protocol excerpts, BOARD through P-M36, SPIRAL_COMPUTATION.md b5cf0ec0 tail, SC38 at a01ae42d3781896409ba82132050ab16c143e38c. Earlier full transcripts, independent specialist auxiliary notes, old queue/registry/CI not recovered in this run. User supersedes old tasks; manager requests autonomous broadband transfer. SC38's local-charge theorem is starting point, not a replay. This is a new Hamiltonian extension, not a change to prior results. Related literature on classical quartic escape channels and quantum transverse confinement: https://arxiv.org/abs/2510.09910 (abstract only, not used as proof); no claim of priority.

## Model and exact result

Use the SC38 nondimensional classical ring, now add positive nearest-neighbor planar hopping V2 = kappa z*Lz/2, kappa>0. H = sum_i (|p_i|²/2 + r_i²/2 + |z_i|⁴/4 + u_i²|z_i|²/2) + c² u^T L u/2 + V2. Complex z_i means two real coordinates, p_i their velocities and momenta. Unit inertias and quartic/mixed coefficients are investigator-selected, not fit. L=D^TD for a connected periodic ring, c>0. No prime or zeta inputs. Autonomous Hamiltonian, exact energy conservation. Equations z''=-(|z|²+u²)z-kappa Lz, u''=-c²Lu-|z|²u. Angular charge J_i=Im(conj(z_i)p_i) satisfies J_i'=I_i-I_(i-1), I_i=kappa Im(conj(z_i)z_(i+1)). Total J conserved; independent local rotations no longer symmetries, individual charges no longer constants.

Set U=mean(u), v=u-U1, G=L^+, d=max_i G_ii, Q=|J|. Then for any state, H >= sum |u_i| |J_i| + c² v^T L v/2 >= Q min_i |u_i| + c² v^T L v/2. Pick an index i attaining the minimum. Since |u_i| >= |U|+sgn(U)v_i, completing the square on 1-perp gives
H >= Q |U| - Q² d/(2c²).
If U=0 the bound is trivial. Thus any nonzero conserved TOTAL charge sector has bounded U, hence bounded v, z, p, r by the same positive energy terms as SC38. Sharp asymptotic minimum for fixed J and U: choose i attaining d and v=-sgn(U) Q G e_i/c². At large |U|, all u_i have sign U; put z and tangential p only at site i with |z_i|²=Q/|u_i|, Im(conj(z_i)p_i)=J. Receiver velocities zero. The trial energy equals the lower bound plus kappa degree_i Q/(2|u_i|)+Q²/(4u_i²). Hence E_min(U;J)=Q|U|-Q² d/(2c²)+O(1/|U|) for fixed nonzero J. This is an exact leading slope and intercept, not the exact next coefficient. With independently fixed local charges as in SC38 the slope was sum |J_i|, not |sum J_i|. These are different constrained minimizations, not contradictory.

For J=0 the energy surface is noncompact. Flat orbit z=p=0, u=U1, r=R1 is exact; U grows linearly if R>0. Moreover there are nonzero opposing LOCAL charges at arbitrarily large U and fixed energy: choose z at two sites real sqrt(q)/U, tangential p=+i sqrt(q), -i sqrt(q) for q>0 fixed; u=U1. J_i=+q/U,-q/U. Energy without receiver momenta =2q+O(U^-2). For any E>2q and sufficiently large U add uniform r to achieve E exactly. Thus neutral counterrotating states exist arbitrarily far out on the energy surface, unlike fixed nonzero local charges. Their instantaneous local charge shrinks with U; this is NOT evidence of a trajectory traveling there from a fixed compact preparation. At all large U any finite-energy state satisfies sum |J_i| <= E/min_i |u_i|, so escaping trajectories must discharge local counterrotation to O(1/|U|).

## Stronger dynamical discriminator: uniform receiver escape obstruction

Conditional exact theorem, independent of total charge: on any invariant solution with u_i=U(t) for all i, the only trajectories with U(t) tending to positive or negative infinity are flat transverse states z=p=0. Uniform initial receiver is NOT sufficient for invariance; one needs equal |z_i|² at each time. For example on an even ring z_i=x+i(-1)^i y with real x,y and same pattern for p, and uniform u,r, is an invariant neutral sector. This is an analytical symmetry subcase, not the broadband experiment below.

Proof for positive escape; symmetry u->-u handles negative. Put e=|p|²/2+U²|z|²/2+V2+V4, V4=sum |z_i|⁴/4, w=Re(z*p). For any such solution H=e+N U'^2/2, e'=U U' |z|², U''=-U |z|²/N and w'=2e-2U²|z|²-4V2-6V4. If U tends to infinity then eventually U>0, U''<=0, U'>=0 and U' bounded (negative derivative would force return). Choose late enough U that |U'|/(2U²)<=1/2. Define the corrected action A=e/U+U'w/(2U²). Exact differentiation gives
A'=-(U'/U²)(2V2+3V4)+(U''/(2U²)-U'^2/U³)w.
Since |w|<=e/U, V2<=kappa lambda_max(L)e/U², V4<=e²/U⁴<=E e/U⁴, we have A>=(e/U)/2 and A' >= -2 b(t) A, with
b(t)=2 kappa lambda_max(L) U'/U³ + 3 E U'/U⁵ + |U''|/(2U²)+ U'^2/U³.
All terms integrable to infinity: first two by monotone substitution; third by finite total variation of U' and U bounded below; fourth by bounded U' times integrable U'/U³. For e(t0)>0 Gronwall yields A(t)>=A(t0)exp(-2 integral b)>0 uniformly forever. But A<=3E/(2U)->0, contradiction. If e(t0)=0 then z=p=0 and uniqueness gives flat orbit. Thus no escape tending to infinity with any nonzero transverse preparation in this uniform-receiver subspace, despite the noncompact neutral energy surface and ability of local charge to flow. No statement about arbitrarily large recurring excursions, nonuniform receivers, or full gauge fields. This is a concrete conservation-plus-dynamics distinction, not an arithmetic selection law. 

## Executed broadband experiment

Local Python/NumPy, 16 cells, 55 distinct preparations, 3 integrations each (40 at dt=.004 and 4 at dt=.004,.002), actual autonomous Verlet integration. Six amplitude/phase preparations x three sign patterns x three hopping coefficients plus flat escape control. Same receiver preparation, total energy 24, and initial |J_i|=.045 for every excited case; phase-scrambled golden phases have identical amplitude envelope. Randomized signed charge permutations preserve total J; other controls use aligned, power-law, non-golden, and one seeded random envelope/phase. Radial kinetic energy adjusted to match total energy, so initial radial versus hopping energy partition is not matched. Seed and arbitrary nondimensional couplings are investigator choices. All excited initial data have broadband inhomogeneity, not a two-mode mixing calculation. Link continuity checked independently at all initial sites (880 values). 

Results: max sampled relative energy drift 1.0671380475428076e-05; max total charge drift 5.473399511402022e-14; kappa=0 max local charge drift 1.899869150889799e-14 versus kappa>0 max local change 2.26470826035106; no sampled violation of global-charge energy bound. Early 4-time maximum-displacement and nonuniform-receiver-energy maxima changed by at most [1.39613135e-04,3.20160614e-05] on timestep halving. No claim of chaotic late-time trajectory convergence. 36 charged sharp trial checks and 18 neutral noncompactness witnesses passed separately. All 54 excited runs turned their initial collective outward velocity within sampled 2.604 time units (sample interval .04), whereas exact flat control reached U=69.9820323 at t=40. At kappa=1 neutral, golden max U=2.14545231, nonuniform receiver peak energy fraction=.22703250; phase-scrambled golden max U=2.11151517, receiver fraction=.40590658; randomized charge arrangement with same phase/amplitude gave U=2.13218341 and .22160420. Non-golden neutral max U=2.08568748, receiver fraction=.32773979; random envelope/phase neutral 1.99832449 and .37318568. No arithmetic-specific enhancement; finite matched-energy sample not a statistical ensemble. Finite return not proof of global confinement. All exact statements above are analytic; independent audit and actual physical validation pending.

Executed reproducible source (Python 3/NumPy):
~~~python
import numpy as np
N=16; c=1.; j0=.045; E0=1.5*N
phi=(1+np.sqrt(5))/2
idx=np.arange(N); rng=np.random.default_rng(391)
base_r=rng.normal(size=N); base_r-=base_r.mean(); base_r*=.12/np.sqrt(np.mean(base_r**2)); base_r+=1.
base_u=.7+.08*np.cos(2*np.pi*idx/N)+.04*np.sin(6*np.pi*idx/N)
base_v=rng.normal(size=N); base_v/=np.linalg.norm(base_v)
random_phase=rng.uniform(0,2*np.pi,N); random_a=rng.uniform(.7,1.3,N)
random_sign=rng.permutation(np.tile([1,-1],N//2))
patterns={'gold':(phi**(-idx/(N-1)),2*np.pi*idx/phi**2),'nongold':(1.7**(-idx/(N-1)),2*np.pi*idx/1.7**2),'power':((1+idx/N)**(-1),2*np.pi*idx/3),'random':(random_a,random_phase),'scrambled':(phi**(-idx/(N-1)),rng.permutation(2*np.pi*idx/phi**2)),'aligned':(phi**(-idx/(N-1)),np.zeros(N))}
def lap(x):return 2*x-np.roll(x,1,axis=1)-np.roll(x,-1,axis=1)
def diff(x):return np.roll(x,-1,axis=1)-x
def energy(z,p,u,r,k):return np.sum(.5*abs(p)**2+.5*r*r+.25*abs(z)**4+.5*u*u*abs(z)**2+.5*c*c*diff(u)**2+.5*k[:,None]*abs(diff(z))**2,axis=1)
def force(z,u,k):return -(abs(z)**2+u*u)*z-k[:,None]*lap(z),-c*c*lap(u)-abs(z)**2*u
labels=[]; Z=[]; P=[]; U=[]; R=[]; K=[]
for k in [0.,.3,1.]:
 for name,(a,theta) in patterns.items():
  a=.45*a/np.sqrt(np.mean(a*a)); z=a*np.exp(1j*theta)
  for signname,s in [('neutral',np.tile([1,-1],N//2)),('scrambled_charge',random_sign),('charged',np.ones(N))]:
   p=1j*s*j0/a*np.exp(1j*theta);u=base_u.copy();r=base_r.copy()
   avail=E0-energy(z[None,:],p[None,:],u[None,:],r[None,:],np.array([k]))[0]
   assert avail>0
   p+=np.sqrt(2*avail)*base_v*np.exp(1j*theta)
   labels.append((k,name,signname));Z.append(z);P.append(p);U.append(u);R.append(r);K.append(k)
labels.append((1.,'flat','neutral'));Z.append(np.zeros(N,complex));P.append(np.zeros(N,complex));U.append(np.full(N,.7));R.append(np.full(N,np.sqrt(2*E0/N)));K.append(1.)
Z,P,U,R,K=map(np.array,(Z,P,U,R,K)); jinit=np.imag(Z.conj()*P);total=jinit.sum(axis=1)
f,_=force(Z,U,K); jdot=np.imag(Z.conj()*f); current=K[:,None]*np.imag(Z.conj()*np.roll(Z,-1,axis=1)); assert np.max(abs(jdot-current+np.roll(current,1,axis=1)))<1e-13
D=2*np.eye(N)-np.roll(np.eye(N),1,axis=1)-np.roll(np.eye(N),-1,axis=1); dmax=np.diag(np.linalg.pinv(D)).max(); C=total**2*dmax/(2*c*c)
def run(dt,T):
 z,p,u,r=[x.copy() for x in (Z,P,U,R)]; h0=energy(z,p,u,r,K); assert np.max(abs(h0-E0))<1e-12
 M=len(K); ed=np.zeros(M); jd=ed.copy(); local=ed.copy(); bound=ed.copy(); meanmax=abs(u.mean(axis=1)); maxnon=ed.copy(); first=np.full(M,np.nan); jr=ed.copy(); last=u.mean(axis=1).copy(); prev=r.mean(axis=1).copy()
 for it in range(round(T/dt)):
  f,g=force(z,u,K); p+=dt/2*f;r+=dt/2*g;z+=dt*p;u+=dt*r;f,g=force(z,u,K);p+=dt/2*f;r+=dt/2*g
  if it%10==0 or it==round(T/dt)-1:
   jj=np.imag(z.conj()*p); e=energy(z,p,u,r,K); m=u.mean(axis=1); vv=r.mean(axis=1)
   ed=np.maximum(ed,abs(e-h0)/h0);jd=np.maximum(jd,abs(jj.sum(axis=1)-total));local=np.maximum(local,np.max(abs(jj-jinit),axis=1));bound=np.maximum(bound,abs(total)*abs(m)-C-e);meanmax=np.maximum(meanmax,abs(m)); maxnon=np.maximum(maxnon,(np.sum((r-vv[:,None])**2+c*c*diff(u)**2,axis=1)/2)/h0)
   hit=np.isnan(first)&(prev>0)&(vv<=0);first[hit]=(it+1)*dt;prev=vv;last=m
 assert max(ed)<.001 and max(jd)<1e-10 and max(bound)<1e-10
 assert max(local[K==0])<1e-10 and max(local[K>0])>.02
 assert abs(last[-1]-(.7+np.sqrt(2*E0/N)*T))<1e-8
 return np.array([ed,jd,local,bound,meanmax,maxnon,first,last]).T
a=run(.004,40); b=run(.004,4); d=run(.002,4)
assert np.max(abs(b[:,4:6]-d[:,4:6]))<.01
print('n',len(labels),'energy',a[:,0].max(),'charge',a[:,1].max(),'local0',a[K==0,2].max(),'local_transport',a[K>0,2].max(),'bound',a[:,3].max(),'refine',np.max(abs(b[:,4:6]-d[:,4:6]),axis=0))
print('k,pattern,sign,maxU,maxlocaldelta,maxnon,firstturn,finalU')
for l,row in zip(labels,a):print(*l,*[round(x,8) for x in row[[4,2,5,6,7]]],sep=',')
~~~

Separate executed energy witness script:
~~~python
import numpy as np
for N in (4,8,16):
 L=2*np.eye(N)-np.roll(np.eye(N),1,axis=1)-np.roll(np.eye(N),-1,axis=1); G=np.linalg.pinv(L); d=np.diag(G); i=d.argmax()
 for k in (.3,1.):
  for J in (.5,2.):
   for U in (10.,100.,1000.):
    u=U-J*G[:,i]; z=np.zeros(N,complex);p=z.copy(); z[i]=np.sqrt(J/u[i]);p[i]=1j*J/z[i];
    E=.5*np.sum(abs(p)**2+u*u*abs(z)**2)+.25*np.sum(abs(z)**4)+.5*u@L@u+.5*k*np.sum(abs(np.roll(z,-1)-z)**2)
    B=J*U-J*J*d[i]/2;err=k*J/u[i]+J**2/(4*u[i]**2)
    assert abs(E-B-err)<1e-7 and E>=B
  for U in (10.,100.,1000.):
   q=.25; z=np.zeros(N,complex);p=z.copy();z[:2]=np.sqrt(q)/U;p[:2]=1j*np.sqrt(q)*np.array([1,-1]);u=np.full(N,U)
   E=.5*np.sum(abs(p)**2+u*u*abs(z)**2)+.25*np.sum(abs(z)**4)+.5*k*np.sum(abs(np.roll(z,-1)-z)**2)
   assert E<1 and abs(np.imag(z.conj()*p).sum())<1e-14
print('36 charged sharp trial checks; 18 neutral noncompactness witnesses passed')
~~~

## Manager handoff / resume here

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact scoped inequalities and uniform-receiver theorem; independent audit requested, finite local numerical receipts only, P1/G1 open. Physical discriminator: prepare same E and local angular magnitudes with local charge transport disabled/enabled; separately measure charge currents, collective displacement and receiver inhomogeneity. A noncompact neutral energy surface does not predict escape of a transverse-excited uniform receiver; the corrected action obstruction is independent of golden preparations. Do not label this a new fundamental law. Next: examine whether nonuniform receiver dynamics can invalidate the corrected-action confinement argument, using exact energy exchange and bounded gradients; or obtain a direct counterexample with converged trajectory, not another amplitude sweep. Distinguish asymptotic escape from finite excursions. No other lane files, protected workflows, gates, schedules or old research changed. No notification warranted.
