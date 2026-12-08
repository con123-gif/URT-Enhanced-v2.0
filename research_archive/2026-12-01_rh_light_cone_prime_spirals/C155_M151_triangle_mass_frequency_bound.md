# C155 — independent M151 triangle frequency audit and mass-contrast bound (2026-12-08)

Manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped linear frequency bound; finite numerical evidence only for nonlinear trajectories. P1/G1 OPEN. Preflight AGENTS, continuity, BOARD blob 5e597627cec9835cf4045b40fb47c8002a5b2371 (M151), C154. M151 already derives equal-mass sqrt(2) frequency ratio and numerically varies masses; this extends it to an exact inequality over ALL positive masses, independently verifies the Hessian via finite differences and uses symplectic rather than adaptive integration. Board searched for mass/frequency precedents, including M71's binding work and earlier trap soft-mode sqrt(2), which is a different physical system. Full auxiliary archive, old Cathedral state/log/CI and full historical conversations not exhaustively searched. No external novelty claim.

## Physical hypothesis / prediction

Can a free conservative triangle select a universal resonance ratio despite mass variation? For identical radial pair potentials minimized at r0>0 with common stiffness c>0, equilateral ground state, masses m_i>0, define a_i=1/m_i, S=sum a_i. Bond-length Jacobian G has unit direction at one endpoint and its negative at the other. Linear squared frequencies are three positive eigenvalues of c B, B=G M^(-1) G^T, where M=diag(m1,m1,m2,m2,m3,m3). Translation/rotation supply three zero eigenvalues in Cartesian plane. B_ee=a_i+a_j for bond ij; B_ef=a_i/2 for two bonds meeting at vertex i, from the 60-degree angle. Trace B=2S. The unit equal-bond vector u=(1,1,1)/sqrt(3) has Rayleigh quotient S, so lambda_max>=S. Since the remaining two eigenvalues sum <=S, lambda_min<=S/2. Therefore omega_max/omega_min >= sqrt(2) for arbitrary positive masses. Equality forces lambda_max=S and u to be an eigenvector. Its row sums are 3(a_i+a_j)/2, equal iff all a_i equal. Conversely equal masses give B eigenvalues 3/m,1.5/m,1.5/m. Thus equality iff masses identical. This dimensionless lower bound is an extremal symmetry result, not a frequency selection law in generic systems; no prime or zeta input. Individual frequencies have units sqrt(c/m). Test using three independently weighed masses, equal relaxed bond lengths and independently calibrated common curvature; measure highest and lowest linear internal frequencies under small perturbations. Finite amplitude or unequal bond stiffness is outside theorem. No implication for log time or RH.

## Executed certificate

Local container /tmp/c155.py, NumPy/SciPy. 2000 random positive mass triples (log-uniform m in [exp(-3),exp(3)]), exact edge Gram eigenvalues checked against both inequalities; frequency ratio min/median/max 1.41541182016 / 2.20943684084 / 15.0095858860. Separate 2000 random unequal stiffness controls with equal masses, min/median/max 1.43525685011 / 3.05439634209 / 8.10785612092; no universal bound proved for that control, no claim of violation either. Six physical potential/mass profiles, two modes each, two timestep resolutions = 24 independent full Cartesian velocity-Verlet trajectories. Each ran eight periods with small modal amplitude 1e-4. For three equal-mass generic power-law controls, predicted sqrt(2)=1.41421356237, fine observed 1.41421356554,1.41421355937,1.41421354447. For masses (.7,1.2,1.6),(.8,.8,1.5),(1,2,4), predicted 1.54285951142,1.48473336401,1.70466091811, fine observed 1.54285950644,1.48473328284,1.70466090919. Maximum absolute energy drift 2.828493e-11, mass-weighted finite-difference Hessian relative eigenvalue discrepancy 1.274703e-9, relative extreme frequency ratio discrepancy 5.467253e-8. All assertions passed. Ratio errors cancel common Verlet dispersion because each trajectory uses the same samples per reference period; do not interpret ratio accuracy as individual frequency accuracy (individual tolerance 3e-4). Eigenvector preparations and periods from independent finite-difference Hessian / analytic frequencies respectively; this is a receiver test, not spontaneous excitation. Chosen dimensionless force exponents/mass ranges, finite amplitude/window, one seed, sampled energy drift, no laboratory or independent CI. M151 escape virial not replayed this cycle; scope remains its original one. No arithmetic spectrum or substantial fundamental discovery.

Replay (executed local script):
~~~python
import numpy as np
from scipy.linalg import eigh
rng=np.random.default_rng(155)
q=np.array([[0.,0.],[1.,0.],[.5,np.sqrt(3)/2]])
edges=[(0,1),(1,2),(2,0)]
G=np.zeros((3,6))
for row,(i,j) in enumerate(edges):
 d=q[i]-q[j];G[row,2*i:2*i+2]=d;G[row,2*j:2*j+2]=-d
def accel(x,m,p,k):
 d=x[:,None,:]-x[None,:,:];r2=np.sum(d*d,axis=2);np.fill_diagonal(r2,np.inf)
 return np.sum(d*(r2**(-1-k/2)-r2**(-1-p/2))[:,:,None],axis=1)/m[:,None]
def energy(x,v,m,p,k):
 r=np.array([np.linalg.norm(x[i]-x[j]) for i,j in edges]);return np.sum(m[:,None]*v*v)/2+np.sum(-r**(-p)/p+r**(-k)/k)
def eigen(m,p,k):
 M=np.repeat(m,2);D=G/np.sqrt(M);lam=np.linalg.eigvalsh(D@D.T)*(k-p)
 h=1e-5;J=np.column_stack([(-(accel(q+(h*np.eye(6)[j]).reshape(3,2),m,p,k)-accel(q-(h*np.eye(6)[j]).reshape(3,2),m,p,k))/(2*h)).ravel()*np.sqrt(M)/np.sqrt(M[j]) for j in range(6)])
 l,V=eigh((J+J.T)/2);err=np.max(abs(l[-3:]-lam))/lam[-1];assert err<1e-7 and max(abs(l[:3]))/lam[-1]<1e-7
 return lam,V[:,-3:],err
masses=np.exp(rng.uniform(-3,3,(2000,3)));rat=[]
for m in masses:
 D=G/np.sqrt(np.repeat(m,2));l=np.linalg.eigvalsh(D@D.T);S=np.sum(1/m);assert l[2]>=S-1e-12 and l[0]<=S/2+1e-12;rat.append(np.sqrt(l[2]/l[0]))
print('random ratios min median max',np.min(rat),np.median(rat),np.max(rat))
rat2=[]
for c in np.exp(rng.uniform(-2,2,(2000,3))):
 D=np.sqrt(c)[:,None]*G;l=np.linalg.eigvalsh(D@D.T);rat2.append(np.sqrt(l[2]/l[0]))
print('unequal stiffness equal mass control min median max',np.min(rat2),np.median(rat2),np.max(rat2))
def run(m,p,k,idx,nstep):
 lam,V,fd=eigen(m,p,k);w=np.sqrt(lam[idx]);vec=V[:,idx].reshape(3,2)/np.sqrt(m[:,None]);x=q+1e-4*vec;v=np.zeros_like(x);a=accel(x,m,p,k);dt=2*np.pi/w/nstep;T=8*nstep;E=energy(x,v,m,p,k);err=0.;cross=[];prev=np.sum((x-q)*vec*m[:,None])
 for j in range(T):
  v+=.5*dt*a;x+=dt*v;a=accel(x,m,p,k);v+=.5*dt*a
  y=np.sum((x-q)*vec*m[:,None])
  if prev>0>=y:cross.append(dt*(j+prev/(prev-y)))
  prev=y
  if j%20==0:err=max(err,abs(energy(x,v,m,p,k)-E))
 assert len(cross)>=7 and err<1e-9
 obs=2*np.pi/np.mean(np.diff(cross));assert abs(obs/w-1)<3e-4
 return obs,err,fd
profiles=[(np.ones(3),.5,3),(np.ones(3),1,4),(np.ones(3),1.5,6),(np.array([.7,1.2,1.6]),1,4),(np.array([.8,.8,1.5]),1.5,6),(np.array([1.,2.,4.]),.5,3)]
maxe=maxf=maxr=0.
for m,p,k in profiles:
 lam,_,_=eigen(m,p,k);r=np.sqrt(lam[-1]/lam[0]);rows=[]
 for n in [160,320]:
  lo=run(m,p,k,0,n);hi=run(m,p,k,2,n);o=hi[0]/lo[0];maxe=max(maxe,lo[1],hi[1]);maxf=max(maxf,lo[2],hi[2]);maxr=max(maxr,abs(o/r-1));rows.append(o)
 assert abs(rows[1]/rows[0]-1)<2e-4
 print('profile',m,p,k,'exact',r,'observed',rows)
print('max abs energy drift',maxe,'max fd relative error',maxf,'max ratio relative error',maxr)
~~~

RESUME HERE: Manager audit mass inequality and equality characterization; do not infer universal physical arithmetic from symmetry. M151 equilibrium corroborated, escape not re-audited. Manager clustered channel remains separate. Prior results, peer files, schedules, physical gates and protected workflows untouched. No notification.
