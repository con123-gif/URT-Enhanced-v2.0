# Conditional NOV7 ladder: deterministic connected Wilson response and finite portal
Manager independent replay requested. Not independently reviewed, no physical gate closure. No RH work. No experimental inputs, Delta, target insertion, fit or determinant divisor.
Provenance: original NOV7 blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 recovered from Dec8 original-action package and verified by Git blob hash. Execute only geometry prefix with Delta/eta assignments removed. STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00, RESEARCH_STATE 3e308e61b16e9b270f3ad036d564d14143ebaafd, AGENTS a45bff80c17a9ffcfe344ffd61366806e726226d read. Seven specified private archives materialized and report openings inspected; not all certificates rerun. Private search did not return latest worker ZIP; read prior public spectral 5e55349b886bf266a53d930f28e7c103b3e17ce6 and a484b3c072056e33c25df3aab752793f8eeaf488, sibling gauge-pole d6a6d0f31f007f9c197ae3b38c2e20ce8a759607 (stable local flux saddle, global mixing unresolved). No derived common measure with Q161, no independent CI.
Construction: open two-row ladder, c=1,2,3 cells, every edge b=(pi/e)^2. Charges 1 and 2; tree gauge gives compact Haar phi, charge-one boundary W=exp(i sum phi). Retain 49 positive vertex modes of (D^2+Cbridge)|vertices, and either 8 hidden or 62 positive history modes (12 at 10,30 at 16,20 at 18), 54 spectators only in determinant. No bare curvature. Zero-mode exclusion, ladder geometry, equal unit portal are conditional choices, not physical derivations. This is not original v61/Q161 determinant.
Let K1=L+covariant graph Laplacian, K2=H+covariant graph Laplacian, h=(P3(Bx)^2,P5(Bx)^2), B=C Plinear U. Action x*K1*x/2+y*K2*y/2-g Re(y*h)+g^2||h||^2/4. Exact Gaussian elimination gives V=||h||^2/4-h*K2^-1*h/2 >=7||h||^2/32 >=0 since K2>=16 on coupled subspace. L>=2 proves finite positive partition for tau=g^2>=0. Unit gain hypothesis tau=1; free tau=0; .01,.25 numerical sensitivity. Conditional Gaussian covariance 2 K1^-1, complex circular Wick yields E[h_i h_j*] = twice projected elementwise square of face-source covariance. Group 49 eigenvalues into 12 groups, compare ungrouped Wick and gauge invariance. For bounded O, right derivative at zero=-Cov_0(O,V) by dominated convergence; integrate x conditional to obtain -Cov_phi(O,E[V|phi]). Free compact flux marginal proportional to det(K1)^-1 det(K2)^-1 with native multiplicities. Physical s cos Phi source susceptibility Var(cos Phi)=(1+Re W2)/2-(Re W1)^2. Adjacent connected susceptibility and derivatives same covariance. This is not gauge-shift Hessian or a photon pole.
Executed 18 quadrature configurations (1-3 cells, 8/12/16 angle nodes, two history counts), convergence assertion absolute 2e-7. Three-cell hidden8 W1=.07482261253775249, W2=.00765650959046639, W3=.0011345718297484499, respective derivatives -.05269971407475488, -.009745555996259675, -.002201807052293776. Adjacent covariance .0019147745478909888 derivative -.002423174303851712. Positive62 W3=.0011377856902276516 derivative -.002208299463656526. Exact leading nonlinear source perturbation suppresses charge-one coherence on these loops, even with spectator integration. Diagonal cos susceptibility increases; not an absolute Coulomb coupling or established screening. No area/perimeter inference from 3 cells. Floating point quadrature, not certified error bounds.
Second route: exact rank8 marginal face-source covariance, Sobol integration of full finite portal exp(-tau V), 4096 samples per flux, two grids/seeds, c=1,2. Two-cell W2 at .25 = .008739085016728054/.008610533324992741 vs .01121630637 free; at 1 = .0082189319902947/.003782545122623696, not quantitatively resolved. One-cell at 1=.08052600178414633/.06846104674932126 vs .11051597865; two-cell first loop .052973492978047904/.0536721844789472 vs .07672396569. Direction consistent, no certified integration error. Grid and seed changed together. Small-tau slopes qualitatively agree with Wick; all assertions passed. No physical alpha, no continuum, no derived stable joint saddle, no independent review. Next: tilted positive proposal/bridge to control finite portal variance; derive common NOV7/Q161 measure and matched conserved charge-one Wilson current in 3+1D. Do not equate suppression of W with dielectric screening. Manager independently reproduce both scripts, do not notify user pending qualifying closure.
Reproduction: git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py. Extract code blocks named certificate.py and finite.py to separate files; install NumPy SciPy mpmath. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u certificate.py nov7.py; same command with finite.py. Exact final-grid and finite stdout below; all intermediate grids in private checkpoint, reproduced by script. Last digits platform dependent. No original research files modified.

## certificate.py
```python
#!/usr/bin/env python3
import sys,ast,hashlib,itertools,json
import numpy as np
from pathlib import Path
from scipy.linalg import eigh
src=Path(sys.argv[1]).read_bytes(); assert hashlib.sha1(b'blob '+str(len(src)).encode()+b'\0'+src).hexdigest()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
s=src.decode().split('# The same 64 histories')[0]; t=ast.parse(s)
t.body=[n for n in t.body if not (isinstance(n,ast.Assign) and any(isinstance(a,ast.Name) and a.id in ('Delta','eta') for a in n.targets))]
z={};exec(compile(t,'native prefix','exec'),z)
idx=np.concatenate([np.arange(g['offset'],g['offset']+g['V']) for g in z['geom'].values()]); L=(z['D']@z['D']+z['Cbridge'])[np.ix_(idx,idx)]
e,U=eigh(L);assert abs(e[0])<1e-10 and e[1]>1.99
E=e[1:]; U=U[:,1:]; B=z['C']@z['Plinear']@U; Ps=[z['P3'],z['P5']]; b=z['r']**2
groups=[]
for i,v in enumerate(E):
 if not groups or abs(v-E[groups[-1][0]])>1e-10: groups.append([i])
 else: groups[-1].append(i)
m=np.array([np.mean(E[g]) for g in groups]); mult=np.array([len(g) for g in groups]); Q=np.array([B[:,g]@B[:,g].T for g in groups]);
assert max(max(abs(E[g]-v)) for g,v in zip(groups,m))<1e-10
T=np.array([np.einsum('ij,aij,bij->ab',P,Q,Q) for P in Ps]);print('native source blob verified; masses/multiplicities',list(zip(m.tolist(),mult.tolist())), 'b',b,'portal norm',np.linalg.norm(T),flush=True)
def graph(c):
 n=2*(c+1); edges=[(i,i+1,-1) for i in range(c)]+[(c+1+i,c+2+i,i) for i in range(c)]+[(i,c+1+i,-1) for i in range(c+1)]; return n,edges
def lap(c,phi,q,alpha=None):
 n,edges=graph(c); batch=len(phi); A=np.zeros((batch,n,n),complex)
 for u,v,j in edges:
  a=phi[:,j] if j>=0 else np.zeros(batch)
  if alpha is not None:a=a+alpha[v]-alpha[u]
  w=np.exp(1j*q*a);A[:,u,u]+=b;A[:,v,v]+=b;A[:,v,u]-=b*w;A[:,u,v]-=b*w.conj()
 return A
def evaluate(c,phi,alpha=None):
 a=lap(c,phi,1,alpha);d=lap(c,phi,2,alpha);n=a.shape[1]; I=np.eye(n)
 g=np.array([np.linalg.inv(a+x*I) for x in m]);h=np.array([np.linalg.inv(d+x*I) for x in (18.,16.)]);
 logx=-sum(w*np.linalg.slogdet(a+x*I)[1] for x,w in zip(m,mult));ld={x:np.linalg.slogdet(d+x*I)[1] for x in (10.,16.,18.)}
 log8=logx-4*(ld[16.]+ld[18.]);log62=logx-12*ld[10.]-30*ld[16.]-20*ld[18.]
 R=8*np.einsum('kab,aFij,bFij->kFij',T,g,g,optimize=True)
 quart=.25*np.trace(R,axis1=-2,axis2=-1).real.sum(axis=0)
 exchange=.5*np.einsum('kFij,kFji->F',h,R).real
 V=quart-exchange
 assert np.min(V)>0 and np.all(exchange>=-1e-11)
 assert np.max(abs(R-R.conj().transpose(0,1,3,2)))<1e-10
 return log8,log62,V,quart,exchange
c=2;phi=np.array([[.73,-1.19]]);n,_=graph(c);a=lap(c,phi,1)[0];d=lap(c,phi,2)[0];I=np.eye(n)
G=np.array([np.linalg.inv(a+x*I) for x in E]); direct=np.zeros((2,n,n),complex)
for i,j in itertools.product(range(n),repeat=2):
 C=2*(B*G[:,i,j])@B.T
 for k,P in enumerate(Ps):direct[k,i,j]=2*np.trace(P@(C*C)@P)
ref=.25*np.trace(direct,axis1=-2,axis2=-1).real.sum()-.5*sum(np.trace(np.linalg.inv(d+x*I)@R).real for x,R in zip((18.,16.),direct))
a0=evaluate(c,phi);assert abs(ref-a0[2][0])<1e-10
rng=np.random.default_rng(709);a1=evaluate(c,phi,rng.normal(size=n));assert max(np.max(abs(i-j)) for i,j in zip(a0,a1))<1e-9
print('direct Wick and local gauge checks passed; V',ref,flush=True)
def integrate(c,N):
 ph=2*np.pi*np.array(list(itertools.product(range(N),repeat=c)))/N
 arrays=[[] for _ in range(5)]
 for i in range(0,len(ph),128):
  for a,v in zip(arrays,evaluate(c,ph[i:i+128])):a.extend(v)
 log8,log62,V,quart,exc=map(np.asarray,arrays); row=[]
 for name,lw in [('hidden8',log8),('positive62',log62)]:
  w=np.exp(lw-lw.max());w/=w.sum()
  def ex(x):return float(w@x)
  v=ex(V); rec={'cells':c,'grid':N,'history':name,'mean_V':v,'mean_quartic':ex(quart),'mean_exchange':ex(exc)}
  for k in range(1,c+1):
   angle=ph[:,:k].sum(axis=1); W=np.cos(angle); W2=np.cos(2*angle)
   m1=ex(W); m2=ex(W2);d1=-ex((W-m1)*(V-v));d2=-ex((W2-m2)*(V-v));
   rec['loop'+str(k)]=[m1,d1,(1+m2)/2-m1*m1,.5*d2-2*m1*d1]
  if c>=2:
   w1=np.cos(ph[:,0]);w2=np.cos(ph[:,1]);m1=ex(w1);m2=ex(w2);f=ex(w1*w2);p1=-ex((w1-m1)*(V-v));p2=-ex((w2-m2)*(V-v));p12=-ex((w1*w2-f)*(V-v));rec['adjacent']=[f-m1*m2,p12-p1*m2-p2*m1]
  print(json.dumps(rec),flush=True);row.append(rec)
 return row
allrows={}
for c in (1,2,3):
 for N in (8,12,16):allrows[c,N]=integrate(c,N)
 for j in range(2):
  for k in range(1,c+1):
   a=np.array(allrows[c,12][j]['loop'+str(k)]);bb=np.array(allrows[c,16][j]['loop'+str(k)]);assert np.max(abs(a-bb))<2e-7,(c,k,a,bb)
print('all assertions passed',flush=True)
```

## finite.py
```python
import sys, pathlib
exec(pathlib.Path(__file__).with_name('certificate.py').read_text().split('allrows={}')[0])
from scipy.stats import qmc
from scipy.special import ndtri
F,sv,_=np.linalg.svd(B,full_matrices=False);F=F[:,sv>1e-10]; assert F.shape[1]==8
Qred=F.T@Q@F
print('exact marginal face source rank',F.shape[1],flush=True)
for c in (1,2):
 n,_=graph(c);I=np.eye(n);dof=n*8
 for seed,N in ((192,8),(373,12)):
  Z=ndtri(qmc.Sobol(2*dof,scramble=True,seed=seed).random_base2(12)); Z=(Z[:,:dof]+1j*Z[:,dof:])/np.sqrt(2)
  ph=2*np.pi*np.array(list(itertools.product(range(N),repeat=c)))/N
  l0=[]; out=[]; means=[]; maxerr=0.
  for p in ph:
   a=lap(c,p[None],1)[0];d=lap(c,p[None],2)[0];G=np.array([np.linalg.inv(a+x*I) for x in m]);cov=2*sum(np.kron(g,q) for g,q in zip(G,Qred));chol=np.linalg.cholesky(cov)
   field=(Z@chol.T).reshape(-1,n,8)@F.T;h=[(field*field)@P.T for P in Ps];quart=.25*sum(np.sum(abs(x)**2,axis=(1,2)) for x in h);exchange=.5*sum(np.einsum('sif,ij,sjf->s',x.conj(),np.linalg.inv(d+e*I),x).real for x,e in zip(h,(18,16)))
   V=quart-exchange;assert V.min()>=-1e-10
   l8,l62,ex,_,_=evaluate(c,p[None]);l0.append(l8[0]);means.append(np.mean(V));maxerr=max(maxerr,abs(np.mean(V)-ex[0]));out.append([np.mean(np.exp(-V*tau)) for tau in (.01,.25,1.)])
  w=np.exp(np.array(l0)-max(l0));w/=w.sum(); out=np.array(out); W=np.array([np.cos(ph[:,:k].sum(axis=1)) for k in range(1,c+1)]); means=np.array(means);slope=-(W*w)@means+(W@w)*(w@means)
  rec={'cells':c,'seed':seed,'grid':N,'samples_per_flux':len(Z),'max_conditional_V_error':maxerr,'free':(W@w).tolist(),'sampled_slope':slope.tolist(),'finite':[]}
  for tau,v in zip((.01,.25,1.),out.T):
   ww=w*v;normal=ww.sum();ww/=normal;rec['finite'].append({'tau':tau,'Z_ratio':normal,'W':(W@ww).tolist()})
  print(json.dumps(rec),flush=True)
print('finite reached assertions passed',flush=True)
```

## Executed output (final grids and finite portal)
```
native source blob verified; masses/multiplicities [(1.9999999999999976, 5), (2.3808533056453935, 3), (3.0000000000000053, 4), (3.999999999999998, 3), (5.000000000000001, 8), (5.236067977499787, 3), (6.0, 8), (6.302083262050954, 3), (7.236067977499791, 3), (7.407563051786801, 3), (8.437364425517268, 3), (8.999999999999995, 3)] b 1.3357057070547476 portal norm 9.088932624947939
direct Wick and local gauge checks passed; V 10.385857122297532
{"cells": 1, "grid": 16, "history": "hidden8", "mean_V": 7.868252353611518, "mean_quartic": 8.740746250532084, "mean_exchange": 0.8724938969205667, "loop1": [0.11051597865291243, -0.09689685452208122, 0.4911123092097561, 0.015519312230757244]}
{"cells": 1, "grid": 16, "history": "positive62", "mean_V": 7.868312012672893, "mean_quartic": 8.740813403275435, "mean_exchange": 0.8725013906025434, "loop1": [0.1107924570442192, -0.09713397447163405, 0.49231542283644775, 0.015625841278451548]}
{"cells": 2, "grid": 16, "history": "hidden8", "mean_V": 10.265737820130362, "mean_quartic": 11.3840640042964, "mean_exchange": 1.118326184166039, "loop1": [0.07672396569320175, -0.05635560206031187, 0.49574449249007263, 0.006290784272785285], "loop2": [0.01121630637411106, -0.01598335294986107, 0.4999054259678418, 0.00026818977612559565], "adjacent": [0.002803198746317387, -0.003966304035080625]}
{"cells": 2, "grid": 16, "history": "positive62", "mean_V": 10.265778409057265, "mean_quartic": 11.384109670103657, "mean_exchange": 1.1183312610463891, "loop1": [0.07688923476098136, -0.05647722503347624, 0.49679530392020765, 0.006327975419586168], "loop2": [0.011242901196495347, -0.016022959506277544, 0.4999235877520981, 0.0002597885193463606], "adjacent": [0.0028151963492372856, -0.003983001019995886]}
{"cells": 3, "grid": 16, "history": "hidden8", "mean_V": 12.771134282517957, "mean_quartic": 14.14889407153938, "mean_exchange": 1.3777597890214213, "loop1": [0.07482261253775249, -0.05269971407475488, 0.4959550397063474, 0.005740774141608889], "loop2": [0.00765650959046639, -0.009745555996259675, 0.4999561286728914, 0.00011174008091176596], "loop3": [0.0011345718297484499, -0.002201807052293776, 0.4999990120145709, 3.812256417464199e-06], "adjacent": [0.0019147745478909888, -0.002423174303851712]}
{"cells": 3, "grid": 16, "history": "positive62", "mean_V": 12.77117811563555, "mean_quartic": 14.148943398739739, "mean_exchange": 1.3777652831041887, "loop1": [0.07498305968990637, -0.05281215129794933, 0.4970057189055151, 0.005774534460380858], "loop2": [0.007673404004551578, -0.009768256695992593, 0.4999704076416409, 0.0001064494398287965], "loop3": [0.0011377856902276516, -0.002208299463656526, 0.49999925928254657, 3.5648448252192045e-06], "adjacent": [0.0019224098771455271, -0.002432758820790629]}
all assertions passed

finite.py (same initial two source-check lines):
exact marginal face source rank 8
{"cells": 1, "seed": 192, "grid": 8, "samples_per_flux": 4096, "max_conditional_V_error": 0.021715460710654, "free": [0.11051597882494363], "sampled_slope": [-0.09741460334549668], "finite": [{"tau": 0.01, "Z_ratio": 0.9247404665151568, "W": [0.10956482248770069]}, {"tau": 0.25, "Z_ratio": 0.18584913618541174, "W": [0.09557922861125583]}, {"tau": 1.0, "Z_ratio": 0.006329941184881121, "W": [0.08052600178414633]}]}
{"cells": 1, "seed": 373, "grid": 12, "samples_per_flux": 4096, "max_conditional_V_error": 0.006961242318489269, "free": [0.11051597865293093], "sampled_slope": [-0.09601880481644853], "finite": [{"tau": 0.01, "Z_ratio": 0.9249136096131203, "W": [0.10957592932068123]}, {"tau": 0.25, "Z_ratio": 0.186405852942576, "W": [0.09443063372840144]}, {"tau": 1.0, "Z_ratio": 0.006354746726896707, "W": [0.06846104674932126]}]}
{"cells": 2, "seed": 192, "grid": 8, "samples_per_flux": 4096, "max_conditional_V_error": 0.0242445091565191, "free": [0.07672396570951341, 0.011216306377350247], "sampled_slope": [-0.05644961664168058, -0.017950842742819578], "finite": [{"tau": 0.01, "Z_ratio": 0.9031676980594285, "W": [0.07616795374949152, 0.011042027231677156]}, {"tau": 0.25, "Z_ratio": 0.10781569082389428, "W": [0.06632156075172607, 0.008739085016728054]}, {"tau": 1.0, "Z_ratio": 0.0010067284073860578, "W": [0.052973492978047904, 0.0082189319902947]}]}
{"cells": 2, "seed": 373, "grid": 12, "samples_per_flux": 4096, "max_conditional_V_error": 0.07268535571055423, "free": [0.07672396569319828, 0.011216306374099188], "sampled_slope": [-0.055318951488229295, -0.016131329625560464], "finite": [{"tau": 0.01, "Z_ratio": 0.9036032927882408, "W": [0.07617933784096906, 0.011058975509004454]}, {"tau": 0.25, "Z_ratio": 0.10789630808868293, "W": [0.06656675401172385, 0.008610533324992741]}, {"tau": 1.0, "Z_ratio": 0.000957280032007022, "W": [0.0536721844789472, 0.003782545122623696]}]}
finite reached assertions passed
```
