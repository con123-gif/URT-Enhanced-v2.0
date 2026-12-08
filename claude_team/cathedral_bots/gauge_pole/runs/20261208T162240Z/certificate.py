#!/usr/bin/env python3
"""Q161 continuation of nonflat compact vacuum toward bulk.
Manager reproduction requested; numerical candidate only, no gate closure.
Run: OPENBLAS_NUM_THREADS=1 python certificate.py REPO_ROOT
REPO_ROOT contains original Q161/Q125/v61 sources. numpy scipy sympy
and native source dependencies required. No fitted or measured constants.

Continuity: previous gauge_pole 20261208T152023Z/certificate.py blob
9f6beae824850b5b3557452b36166ce2aa3648b3 found stable finite-volume
uniform flux candidates. Here the continuous BZ functional is invariant
under A -> A + D a, by p -> p + q a for each charge separately.
Set first four phases to zero, leaving seven compact flux angles.
This is exact for continuous BZ, NOT for finite volume; the midpoint
quadrature approximates the continuous functional. Uniform action is
-2 sum_q c_q integral sum_m log(E_q^2+m), where Clifford E^2 equals
(3r+1-M-r sum cos spatial - mean cos temporal)^2 + sum sin^2 spatial
+ (mean sin temporal)^2. All 888 original mass modes enter. kappa=1/200
is a previous unselected control, not a dynamically selected parameter.
No Delta in the calculations; source setup KMS scale replaced before
import in this second attempt. No bare curvature or charge rescaling.
Nonflat seed from prior NS4 best, converted to quotient. Physical static
Wilson current corrected from prior coordinate-temporal proxy:
k=(s/2,s,0,0); complementary temporal links sum to (2,-1,-1,-1).
The average of all 8 two-link Wilson paths divided by length 2 gives
row j*, and row*g=0 exactly by telescoping. Hessian uses original
paired-charge expression at nonflat A, projected onto gauge quotient.
This is a finite Gaussian proxy, not a connected compact ensemble.

Captured second attempt local output (timed out after third probe):
mass moment 108799.20496127623
search 0.005 -86324.62511753094 6.31054922715472e-05 [-4.40000e-04  1.07000e-03 -0.00000e+00  1.07000e-03 -0.00000e+00 -2.64688e+00  1.07000e-03]
search 0.005 -86849.34549341426 2.068028745978721e-13 [0. 0. 0. 0. 0. 0. 0.]
refined 0.005 -86834.07672440671 grad 2.031395387290291e-13 flat -86834.07672440671 minflux 22.61725475987964 x/pi [0. 0. 0. 0. 0. 0. 0.]
refined 0.005 -86305.62736783529 grad 2.299733620799827e-05 flat -86834.07672440671 minflux 14.06137081294978 x/pi [-4.80517080e-04 1.17819378e-03 -1.43067852e-10 1.17819378e-03 -1.43067287e-10 -2.63927923e+00 1.17821408e-03]
dense 0.005 -86305.19337918295 -86833.76536616744
probe 0.005 8 1.5707963267948966 min 81.44224614841814 ward 4.476589529396591e-16 k²C 0.0020582330489540396 inverse 6105.416789777619
probe 0.005 12 1.0471975511965976 min 51.53426480079019 ward 5.717142055352181e-16 k²C 0.0018191027237394186 inverse 6908.004946816445
probe 0.005 12 0.3 min 7.352042448800142 ward 0.002672443343207772 k²C 0.0015098256964657943 inverse 8323.060498820878

First attempt used kappa=0 as comparison and six seeds (flat, archived
Astar, prior NS4, three fixed-seed random controls). All 6 n8 action values:
-86771.40421777623,-84206.9862907159,-86245.36776491645,
-85448.39369466926,-86245.36677453978,-85945.57453573571.
Flat remains lowest after refinement: n12 -86756.02479291253,
minflux 22.67667351429398, n16 -86755.70943525035.
Off-grid kappa=0 probes (n,step,min eig,Ward,k^2 C,inverse):
8,.3,7.785343386735964,.0695073427107294,.0014369099418850848,8745.412811239463
12,.3,7.681477175996267,.0018477980556585159,.001456339328631717,8628.738074501996
12,.15,1.9476873348786456,.0033312106209202395,.0014419905727041317,8714.599701434765
First attempt timed out during .005 search. Original setup KMS scale
was loaded during that import but masses were overwritten before
all calculated objectives and probes. Full first-attempt code/logs
preserved in private checkpoint, not asserted as completed execution.

Interpretation: nonflat branch persists as local uniform flux candidate
in denser quadrature, but higher action than flat, unlike finite small
volume ordering. Positive uniform flux Hessian and three positive
static blocks do NOT certify full bulk transverse stability. At off-grid
k the Ward residual is appreciable; no precision residue claim.
No global minimization or exact existence proof. No physical alpha
inferred. Next: commensurate finite-size scaling of both branches,
complete transverse census, connected compact Wilson correlators by
importance sampling on full original action. kappa selection remains open.

Provenance: original Q161_THERMODYNAMIC_PHOTON_NATIVE_CERT.py
blob 7878722468aa965d675f50757bbbe6df1870f255; Q125 source SHA256
3809bcf86f0cecaacbec3e75807801910f259d221be187105eabc426e10fd943;
v61 SHA256 e6bd037ffd706150dd9fe8eeeca8908a7c1a88c71a21f589b7eb05ce93128d75.
Native imports Q101/Q124/Q125 reported their source checks; Q125 mass
moment and zero count checked. STATE.md dd68baf057d534da9f1b36a4f01bb2ca747f2c00;
docs/RESEARCH_STATE.md 91e1c96fdf5cc470174397d83fde377bc05685fd;
AGENTS.md a45bff80c17a9ffcfe344ffd61366806e726226d;
sibling physical_observables 20261208T155632Z/certificate.py
6db710642617757d3e08bbbcd5424c4697c35f93. Integration latest certificate
path 404. Seven December 8 package report headers inspected;
final native-charge report and original Q161 source read. Prior Library
checkpoint title search no match; recovered prior GitHub record.
No RH work, no independent manager review or CI, no source changes.
"""
import sys, numpy as np
from pathlib import Path
from scipy.optimize import minimize
from scipy.linalg import null_space
src=next(Path(sys.argv[1]).rglob('Q161_THERMODYNAMIC_PHOTON_NATIVE_CERT.py'))
raw=src.read_text().split('# Full original 888 vs 43 weighted resolution')[0]
raw=raw.replace('k=2*np.pi*np.array(mode)/np.array([nt,ns,ns,ns])','k=np.asarray(mode,float)')
raw=raw.replace('uu=momenta[pos:pos+4096]@D.T','uu=momenta[pos:pos+4096]@D.T+q*A-(D@k)[None,:]/2')
raw=raw.replace('assert ward<1e-10,(mode,ward)','pass')
raw=raw.replace('k_KMS=float(v.DELTA)/(1.0+float(v.DELTA)**2)','k_KMS=1/200')
ns={'__file__':str(src),'A':np.zeros(11)};exec(compile(raw,str(src),'exec'),ns)
D=ns['D'];r=ns['r'];M=ns['M'];pairs=ns['pairs'];mu=np.r_[ns['er'],ns['el']]**2
assert len(mu)==888 and sum(mu<1e-12)==196
print('mass moment',sum(mu),flush=True)
def grid(n):return 2*np.pi*(np.array(list(np.ndindex(n,n,n,n)))+.5)/n@D.T

def obj(x,p,m,w):
 A=np.r_[np.zeros(4),x]; value=0.;grad=np.zeros(11)
 for q,c in pairs:
  t=p+q*A; co=np.cos(t);si=np.sin(t);S=3*r+1-M-r*co[:,:3].sum(1)-co[:,3:].mean(1);T=si[:,3:].mean(1);E=S*S+(si[:,:3]**2).sum(1)+T*T
  den=E[:,None]+m;value-=2*c*np.sum(np.log(den)*w)/len(p)
  de=np.c_[2*S[:,None]*r*si[:,:3]+2*si[:,:3]*co[:,:3],(2*S[:,None]*si[:,3:]+2*T[:,None]*co[:,3:])/8]
  grad-=2*c*q*((1/den)@w)@de/len(p)
 return value,grad[4:]
def quotient(A):return A[4:]-D[4:]@np.linalg.solve(D[:4],A[:4])
rng=np.random.default_rng(20261208)
Astar=np.pi*np.array([.75,.75,.75,-.25,.5,.5,1.25,.5,1.25,1.25,2.]);Aprev=np.pi*np.array([-2.6225068,-2.6225068,2.6224935,2.09300701,-.53141273,-1.28003309,2.09296964,-1.28003309,2.09296964,-1.16600309,-1.28008367])
for kappa in (1/200,):
 m0=mu*kappa*kappa;_,ix=np.unique(np.round(m0,12),return_inverse=True);w=np.bincount(ix);m=np.bincount(ix,weights=m0)/w;assert max(abs(m0-m[ix]))<1e-12
 p=grid(8);starts=[quotient(Aprev),np.zeros(7)];solutions=[]
 for a in starts:
  opt=minimize(lambda x:(obj(x,p,m,w)[0]/1e4,obj(x,p,m,w)[1]/1e4),a,jac=True,method='BFGS',options={'gtol':1e-8,'maxiter':120});x=(opt.x+3*np.pi)%(6*np.pi)-3*np.pi;v,g=obj(x,p,m,w);solutions.append((v,x));print('search',kappa,v,np.linalg.norm(g),np.round(x/np.pi,5),flush=True)
 solutions.sort(key=lambda z:z[0]);p=grid(12);refined=[]
 for _,a in solutions:
  opt=minimize(lambda x:(obj(x,p,m,w)[0]/1e4,obj(x,p,m,w)[1]/1e4),a,jac=True,method='BFGS',options={'gtol':1e-8,'maxiter':120});x=(opt.x+3*np.pi)%(6*np.pi)-3*np.pi;v,g=obj(x,p,m,w);refined.append((v,x));eps=1e-5;H=np.column_stack([(obj(x+eps*e,p,m,w)[1]-obj(x-eps*e,p,m,w)[1])/(2*eps) for e in np.eye(7)]);assert np.max(abs(H-H.T))<.01
  print('refined',kappa,v,'grad',np.linalg.norm(g),'flat',obj(np.zeros(7),p,m,w)[0],'minflux',min(np.linalg.eigvalsh(H)),'x/pi',x/np.pi,flush=True)
 refined.sort(key=lambda z:z[0]);x=refined[-1][1];A=np.r_[np.zeros(4),x];p=grid(16);print('dense',kappa,obj(x,p,m,w)[0],obj(np.zeros(7),p,m,w)[0],flush=True)
 ns.update(A=A,masses=m,weights=w);lookup={tuple(d):i for i,d in enumerate(D)}
 for n,step in ((8,4*np.pi/8),(12,4*np.pi/12),(12,.3),(12,.15)):
  k=np.array([step/2,step,0,0]);gv=1-np.exp(-1j*D@k);row=np.zeros(11,complex)
  for i in range(3,11):
   j=lookup[tuple(np.r_[1,-1-D[i,1:]])];row[i]+=1/16;row[j]+=np.exp(-1j*D[i]@k)/16
  assert abs(row@gv)<1e-13
  H,ward=ns['H_original'](n,n,k);
  if abs(step*n/(4*np.pi)-1)<1e-12:assert ward<1e-10
  N=null_space(gv.conj()[None]);K=N.conj().T@H@N;ev=np.linalg.eigvalsh(K);b=N.conj().T@row.conj();C=np.vdot(b,np.linalg.solve(K,b)).real if ev[0]>0 else float('nan');print('probe',kappa,n,step,'min',ev[0],'ward',ward,'k²C',step**2*C,'inverse',4*np.pi/(step**2*C),flush=True)
