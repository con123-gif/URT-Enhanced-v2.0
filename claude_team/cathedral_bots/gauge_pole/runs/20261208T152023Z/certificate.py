#!/usr/bin/env python3
"""Q161 compact uniform minimization, full nonuniform Fourier stability.

Manager: please independently reproduce; no user notification or gate claim.
Run: OPENBLAS_NUM_THREADS=1 python certificate.py REPO_ROOT
Dependencies numpy scipy sympy + original source dependencies. No experiment
or frozen target input. kappa=1/200 is the previous interval endpoint,
an unselected control (not a physical parameter determination).
This is the native graded determinant alone, no independently selected
bare gauge term, not the full interacting compact Haar ensemble.

Provenance:
AGENTS.md; claude_team/STATE.md; docs/RESEARCH_STATE.md, Q161 original
nonzero flux, NS4 curved vacuum, thermodynamic photon. Previous gauge pole
run 20261208T141900Z; sibling physical_observables run 20261208T125917Z
blob d019ab12dd5b70b7b3cb219cd5e644db93e98b3c; research_manager/README.md
blob 3c038ca5470100c6bd7d779422298d86fd355e2d. All seven specified Dec 8
package reports consulted, original Q125/v61 imported from the final
native-charge archive. Library prior worker search returned no matching
checkpoint; earlier GitHub worker certificate recovered. Source hashes
Q125 3809bcf86f0cecaacbec3e75807801910f259d221be187105eabc426e10fd943
v61 e6bd037ffd706150dd9fe8eeeca8908a7c1a88c71a21f589b7eb05ce93128d75.

Derivation: translation invariant A has h_q(p)=gamma5 D_W(p+qA)
where the argument denotes link phases D p+q A, not a 4-vector shift.
Clifford algebra gives h_q^2=E^2 I_4 for each p. Thus the action per
primitive cell is -2 sum_{q>0} c_q mean_p sum_m log(E_q^2+m),
with c=(6,18,18), q=(1,2/3,1/3), m=kappa^2 times native squared masses.
The code differentiates this scalar exactly. The full space of uniform
compact links is searched, not a fixed flux ansatz. The period of A is
6pi because the minimum registry charge is 1/3. The phase of
(A_j-A_ref-D_j,spatial dot A_spatial)/3 is a minimal-charge closed
Wilson loop (possibly multiple spatial legs). Different values certify
gauge inequivalence; the dedup heuristic does not separate all torons.
Uniform stationarity implies full stationarity by translation symmetry.
Full Fourier Hessian uses native resolvent and seagull, not a geometric
proxy: Tr(G_y J G_x J^dagger-G_x W), real paired charges, weights per
original Q161. Finite-difference uniform gradient verifies its zero
momentum block. Ward null projected explicitly at nonzero momentum.
For static k=(0,kx,0,0) the charge-one link source j=e_3 is transverse;
it is the Fourier component of a conserved straight temporal line.
For a pair of closed time-winding lines at separation R, the Gaussian
quadratic response is the corresponding sum of |1-exp(ikx R)|^2 times
the projected covariance (with the standard Fourier and Nt factors).
The reported khat^2 C is a finite-momentum proxy, not a measured or
derived physical pole residue; no limit or continuum metric selected.

Captured local outputs, from extract.py and certificate_v1.py:
native spectrum 888 196 108799.20496127623
source hashes as above.
NS2 objective from 8 starts:
-38749.05927728 -100133.26551412 -100133.26551412 -98642.32518183
-100155.57244552 -98645.88486087 -98645.9106405 -100012.31240985
NS4:
-84876.12906217 -83602.73002187 -83602.73002187 -86642.48490798
-86145.43619769 -87056.35804797 -86749.56814105 -86459.47411935

Six audited candidates (NS, action, gradient norm, minimum physical Hessian,
negative mode count, max normalized Ward residual, static khat^2 C):
2 -100155.57244551866 3.27195136041086e-05 .0651244868022896 0 1.3571343959675914e-16 [.025914222938230962]
2 -100133.2655141167 2.4181942797020057e-11 .033135933232287584 0 1.0713427758656066e-16 [.026355044296096534]
2 -100133.2655141167 1.634479974543974e-12 .03313593323071373 0 1.9194805094861377e-16 [.02635504429609653]
4 -87056.3580479658 8.786370249712924e-07 .01768509047301207 0 6.316912314146843e-16 [.009959665704404706,.015334117176699028]
4 -86749.56814104889 1.0658080945626689e-05 .2847412558411886 0 3.433364344484581e-16 [.011760985737698283,.017624607889408724]
4 -86642.48490798182 7.1456398039709305e-06 1.2307041302587303 0 4.2352115957465307e-16 [.011906475810127153,.017831931382690312]
NS4 best A/pi:
[-2.6225068,-2.6225068,2.6224935,2.09300701,-.53141273,-1.28003309,2.09296964,-1.28003309,2.09296964,-1.16600309,-1.28008367]
NS4 best loop angles:
[0,-.00201716,.00466328,-.00005305,.00466328,-.00005305,-2.62220748,.00459639]
Original archived Astar is lower-action than flat NS2, but new multistart
finds a still lower stationary candidate. NS4 multistart finds three
positive Hessian candidates below both flat and archived Astar. This is
a constructive numerical extension, not a rigorous enclosure of a
stationary point, global minimization, or first discovery of nonflat
vacua (Nov17 archive already established some). The finite toron
stiffness, conditional kappa, finite-mode dispersion, competing vacua
and uncomputed compact fluctuations prevent an alpha inference.
No bare curvature or 64 factor introduced. A second extended run
reproduced NS2/4 then timed out during NS6 complete Fourier census:
NS6 objective candidates -86683.16790117 (flat), -84351.14193055
(Astar, conjugate), -86368.85905292, -85933.02635448, -85936.26883514
(from NS4 seeds). No NS6 stability assertion. Next: use vectorized
spectral momentum batches and spatially nonuniform continuation of
NS6 saddle; compare branch energies at fixed aspect and extrapolate
small k static covariance, then evaluate compact connected Wilson
correlations. Independent review/CI pending. No RH work.
"""
import numpy as np
from scipy.optimize import minimize
from scipy.linalg import null_space,eigh
from itertools import product
import sys,runpy,math,hashlib
from pathlib import Path
root=Path(sys.argv[1]); source=next(root.rglob('Q125_NATIVE_WEDGE_CHARGED_COUPLING.py'))
d=runpy.run_path(str(source)); S=np.asarray(d['S']); axis=d['axis']; eig=np.array([np.linalg.eigh(x)[1][:,1] for x in S]); HR=np.zeros((444,444),complex); HL=HR.copy()
for i,j,_ in d['links']:
 a,b=d['jfield'][i,j]; w=float(a)+math.sqrt(5)*float(b); u=(np.eye(2)+S[i]@S[j])/math.sqrt(2*(1+axis[i]@axis[j])); HR[i,j]=1j*w; HL[i,j]=1j*w*np.vdot(eig[i],u@eig[j]); HR[j,i]=HR[i,j].conjugate(); HL[j,i]=HL[i,j].conjugate()
mu=np.r_[eigh(HR,eigvals_only=True),eigh(HL,eigvals_only=True)]**2
assert len(mu)==888 and sum(mu<1e-12)==196 and abs(sum(mu)-4*(16896+4608*np.sqrt(5)))<1e-7
v=d['v61']; g,g5=v.gamma_matrices(); D=np.asarray(v.DIRECTIONS); r=float(v.R_EXACT); M=float(v.M_EXACT); I=np.eye(4)
print('native spectrum',len(mu),sum(mu<1e-12),sum(mu))
print('source hashes',hashlib.sha256(source.read_bytes()).hexdigest(),hashlib.sha256(next(root.rglob('Newton_Cathedral_Full_v61.py')).read_bytes()).hexdigest())
F=np.array([(g[j+1]-r*I)/2 if j<3 else (g[0]-I)/16 for j in range(11)]); B=np.array([(-g[j+1]-r*I)/2 if j<3 else (-g[0]-I)/16 for j in range(11)])
pairs=[(1.,6),(2/3,18),(1/3,18)]
Astar=np.pi*np.array([.75,.75,.75,-.25,.5,.5,1.25,.5,1.25,1.25,2.]); rng=np.random.default_rng(20261208)
def calc(n,kappa,starts,seeds=(),limit=3,complete=True):
 shape=np.array([6,n,n,n]); ids=np.array(list(np.ndindex(*shape))); V=len(ids); p=2*np.pi*(ids+[.5,0,0,0])/shape; base=p@D.T
 tag,ix=np.unique(np.round(mu*kappa*kappa,12),return_inverse=True); w=np.bincount(ix); m=np.bincount(ix,weights=mu*kappa*kappa)/w
 assert max(abs(mu*kappa*kappa-m[ix]))<1e-12
 def obj(A):
  out=0.; grad=np.zeros(11)
  for q,c in pairs:
   t=base+q*A; co=np.cos(t); si=np.sin(t); S=3*r+1-M-r*co[:,:3].sum(1)-co[:,3:].mean(1); T=si[:,3:].mean(1); E=S*S+(si[:,:3]**2).sum(1)+T*T
   den=E[:,None]+m; out-=2*c*np.sum(np.log(den)*w)/V
   dE=np.c_[2*S[:,None]*r*si[:,:3]+2*si[:,:3]*co[:,:3],(2*S[:,None]*si[:,3:]+2*T[:,None]*co[:,3:])/8]
   grad-=2*c*q*((1/den)@w)@dE/V
  return out,grad
 a=rng.uniform(-np.pi,np.pi,11); u=rng.normal(size=11); u/=np.linalg.norm(u); e=1e-5; fd=(obj(a+e*u)[0]-obj(a-e*u)[0])/(2*e); assert abs(fd-obj(a)[1]@u)<.005
 assert abs(obj(a+6*np.pi*np.eye(11)[0])[0]-obj(a)[0])<1e-7
 solutions=[]
 for a in [np.zeros(11),Astar,-Astar,*seeds,*[rng.uniform(-3*np.pi,3*np.pi,11) for _ in range(starts)]]:
  res=minimize(lambda a:(obj(a)[0]/1e4,obj(a)[1]/1e4),a,jac=True,method='BFGS',options={'gtol':1e-10,'maxiter':350}); A=(res.x+3*np.pi)%(6*np.pi)-3*np.pi; val,grad=obj(A); solutions.append((val,A,np.linalg.norm(grad))); print('start',n,kappa,round(val,8),'grad',np.linalg.norm(grad),flush=True)
 solutions.sort(key=lambda x:x[0]); candidates=[]
 def hol(A):return np.exp(1j*(A[3:]-A[3]-D[3:,1:]@A[:3])/3)
 for val,A,grad in solutions:
  if grad>0.03:continue
  if any(abs(val-v)<1e-4 and np.linalg.norm(hol(A)-hol(a))<1e-5 for v,a,_ in candidates):continue
  candidates.append((val,A,grad))
 def hess(A,mode):
  H=np.zeros((11,11),complex); idx=np.ravel_multi_index(((ids+mode)%shape).T,shape)
  for q,c in pairs:
   eu=np.exp(1j*(base+q*A)); ev=eu[idx]; X=g5@((3*r+1-M)*I+np.einsum('pj,jab->pab',eu,F)+np.einsum('pj,jab->pab',eu.conj(),B)); E=np.einsum('pab,pba->p',X,X).real/4; assert np.max(abs(X@X-E[:,None,None]*I))<1e-11
   Y=X[idx]; inv=1/(E[:,None]+m); a=(inv*inv[idx])@w; b=(inv*inv[idx])@(w*m); J=1j*q*g5@(F[None]*eu[:,:,None,None]-B[None]*ev.conj()[:,:,None,None]); W=-q*q*g5@(F[None]*eu[:,:,None,None]+B[None]*eu.conj()[:,:,None,None]); T=Y[:,None]@J@X[:,None]
   H+=c*(np.einsum('p,pjab,pkab->jk',a,T,J.conj(),optimize=True)-np.einsum('p,pjab,pkab->jk',b,J,J.conj(),optimize=True))/V; H[np.diag_indices(11)]-=c*np.einsum('p,pab,pjba->j',inv@w,X,W)/V
  assert np.max(abs(H-H.conj().T))<1e-6
  return (H+H.conj().T)/2
 for val,A,grad in candidates[:limit]:
  H0=hess(A,np.zeros(4,int)); eps=1e-5; u=rng.normal(size=11); u/=np.linalg.norm(u); fd=(obj(A+eps*u)[1]-obj(A-eps*u)[1])/(2*eps); assert np.linalg.norm(fd-H0.real@u)<1e-3
  worst=np.min(np.linalg.eigvalsh(H0)); neg=int(sum(np.linalg.eigvalsh(H0)<-1e-6)); ward=0.; pole=[]
  for mode in ids[1:]:
   if not complete and not (mode[0]==0 and mode[2]==mode[3]==0):continue
   other=(-mode)%shape
   if tuple(mode)>tuple(other):continue
   H=hess(A,mode); k=2*np.pi*mode/shape; gv=1-np.exp(-1j*D@k); N=null_space(gv.conj()[None]); ward=max(ward,np.linalg.norm(H@gv)/(max(1,np.linalg.norm(H))*np.linalg.norm(gv))); ev=np.linalg.eigvalsh(N.conj().T@H@N); worst=min(worst,min(ev)); neg+=int(sum(ev<-1e-6))*(1 if np.array_equal(other,mode) else 2)
   if mode[0]==0 and mode[2]==mode[3]==0 and mode[1]>0 and min(ev)>1e-6:
    j=np.eye(11)[3]; assert abs(np.vdot(gv,j))<1e-12; cov=np.vdot(N.conj().T@j,np.linalg.solve(N.conj().T@H@N,N.conj().T@j)).real
    pole.append((int(mode[1]),cov,4*np.sin(k[1]/2)**2*cov))
  assert ward<1e-10
  print('CANDIDATE',n,kappa,'complete',complete,'action',val,'grad',grad,'min',worst,'neg',neg,'ward',ward,'A/pi',np.round(A/np.pi,8).tolist(),'minimal charge loops',np.round(np.angle(hol(A)),8).tolist(),'static [mode,C,khat²C]',pole,flush=True)
 return candidates
if __name__=='__main__':
 a=calc(2,1/200,5); b=calc(4,1/200,5)
 if '--extended' in sys.argv:
  c=calc(6,1/200,0,seeds=[x[1] for x in b[:3]],limit=1)
  calc(8,1/200,0,seeds=[c[0][1]],limit=1,complete=False)
