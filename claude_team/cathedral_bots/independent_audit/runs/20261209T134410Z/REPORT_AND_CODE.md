# D2/N1 independent audit: NOV7 finite compact ladder
Run 20261209T134410Z. Conditional only. Manager replay requested; no gate closure.

Provenance: OPEN_PROBLEMS.md blob 684fe61c3156e679f01bcf4f026477f2d08875a2; PROGRAMME, registry, STATE, RESEARCH_STATE read in relevant opening sections. Prior audit bda69337ef5a03fa3c80a7b3a1e194f5cb6d384d; private checkpoint title search did not return relevant ZIP. Sibling spectral commit 61c78c10601a71bcce8663ca2c4308bd2483acb6 (full report/code), continuum c95131a7e02bc09a204d299a2d68176a4cb562a8 (opening), manager 2cb4adfe95afb811c1f15f66c7da2729b52961f6 (bundle metadata only), new allocation 167a492d216c47b4404bbcefe23e7618a31d0ab1. Manager assigned N1 independent review to this lane; independent implementation plus new variance reduction, not a copy of sibling code. All seven Dec8 packages materialized and report openings inspected; original NOV7 script blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 verified. Dec9 excitation replay README read; report PDF not fully read. No new empirical observation. No RH or original source edits.

## Reproduction and classification
Rebuild 49 positive vertex modes and rank-8 face source using geometry prefix, excluding Delta/eta assignments. Incidence B_q has each edge row e_u - exp(-i q A)e_v, L_q=b B_q^* B_q, b=(pi/e)^2. Original P3/P5 history masses 18,16. For graph eigenpair (lambda_p,v_p), face reduced covariance C_p=2 sum_a d_a d_a^T/(m_a+lambda_p); full covariance C_ij=sum_p v_ip conjugate(v_jp) F C_p F^T. Direct ungrouped Wick contraction R^k_ij=2 tr(P_k (C_ij elementwise squared)) using circular complex Gaussian measure. Exact Gaussian elimination gives V=sum_k [||h_k||^2/4-h_k^* K2_k^-1 h_k/2] >= 7||h||^2/32 since K2>=16. Free flux weight det(K1)^-1 det(K2)^-1 with hidden8 multiplicities. First derivative of W at tau=0 is -Cov(W,V) by dominated convergence (V>=0, finite Gaussian moments). Independent 1,2,3-cell W and slopes agree within 4e-14 with sibling for final grids, hidden8 only; positive62 spectators not replayed. No measured inputs or desired targets used in choosing operator. This is a conditional extension with zero-mode exclusion, ladder and unit portal assumed, not original Q161 response. Common measure unresolved.

## New finite-portal estimator
Write rank-d standard circular complex Gaussian z=sqrt(t) u, direction uniform on complex sphere and independent t~Gamma(d,1). At each fixed flux field=K z, V=t^2 a(u), a>=0. Radial integral f_tau(a)=int_0^infty t^(d-1) exp(-t-tau*a*t^2) dt/Gamma(d). Exact conditional expectation E exp(-tau V)=E_u f_tau(a). Generalized Laguerre quadrature after x=beta*t with beta=(1+sqrt(1+8*tau*a*(d-1)))/2 centers near the saddle; beta is numerical quadrature scale, not physical coefficient. For iid Gaussian samples conditional estimator has no greater variance by total variance; not a variance theorem for scrambled Sobol QMC. Common random numbers across flux. Exact Wick mean fixes E a=mean(V)/(d(d+1)); subtract f'_tau(Ea)*(a-Ea), zero-mean control variate. The derivative is a one-dimensional radial integral. No tuning to W; flux ratio itself need not be unbiased. Jensen f_tau(Ea) lower bounds marginal only, not Wilson ratio. Radial order 20/40 checked at first flux only, not certified globally. Four independently scrambled directions and raw/radial comparison, plus 12-angle/4096-point replay. Corrected four-seed two-cell W2 at tau=1 = 0.005645964686387, replicate spread 0.001085149459405, raw spread 0.002779744715965. At .25 corrected W2=.008573374601441, spread .000193850018604. Direction of suppression agrees with sibling; finite precision not resolved, not physical screening, not a photon pole or alpha. One initial invocation timed out before completing 3-cell 16-grid; optimized contractions and smaller finite grid completed all final assertions. No independent CI or 3+1D integration.

Manager handoff: N1/D2 scoped acceptance of hidden8 leading derivative. Concrete repair of finite-portal variance tested, not precision closure. Spectral owner: next test 20/40 radial order at all flux points, independent scrambles on fixed 8/16 grids and increasing direction counts; closure target <1% relative numerical error for nonzero W2 across independent methods, then matched conserved charge response in shared v61 measure. Checker Independent Audit, manager review. D1 real spatial exits remain open; ion episodes are not spatial trajectories. No notification under strict gate.

Reproduction: git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py. Extract scripts below into audit.py and control.py. NumPy/SciPy/mpmath. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u audit.py nov7.py; same command with control.py. Last digits platform dependent. Private backup contains original stdout and initial timeout trace.

## audit.py
```python
import ast,hashlib,itertools,sys
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from scipy.special import roots_genlaguerre,gammaln,ndtri,logsumexp
from scipy.stats import qmc
src=Path(sys.argv[1]).read_bytes()
assert hashlib.sha1(b'blob '+str(len(src)).encode()+b'\0'+src).hexdigest()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
t=ast.parse(src.decode().split('# The same 64 histories')[0]); t.body=[n for n in t.body if not (isinstance(n,ast.Assign) and any(isinstance(a,ast.Name) and a.id in ('Delta','eta') for a in n.targets))]; z={}; exec(compile(t,'native prefix','exec'),z)
ix=np.concatenate([np.arange(g['offset'],g['offset']+g['V']) for g in z['geom'].values()]); L=(z['D']@z['D']+z['Cbridge'])[np.ix_(ix,ix)]
m,U=eigh(L); assert abs(m[0])<1e-10 and m[1]>1.99
B=z['C']@z['Plinear']@U[:,1:];m=m[1:];P=[z['P3'],z['P5']];b=z['r']**2
F,s,_=np.linalg.svd(B,full_matrices=False);F=F[:,s>1e-10]; assert F.shape[1]==8
D=F.T@B
print('source rank',len(m),F.shape[1],'b',b,flush=True)
def lap(c,phi,q):
 n=2*(c+1); edges=[(i,i+1,0) for i in range(c)]+[(c+1+i,c+2+i,phi[i]) for i in range(c)]+[(i,c+1+i,0) for i in range(c+1)]
 A=np.zeros((len(edges),n),complex)
 for k,(u,v,a) in enumerate(edges): A[k,u]=1;A[k,v]=-np.exp(-1j*q*a)
 return b*A.conj().T@A

def one(c,p):
 l,V=eigh(lap(c,p,1)); l2,V2=eigh(lap(c,p,2)); n=len(l)
 C=np.einsum('ia,ja,ap->pij',D,D,2/(m[:,None]+l[None,:]),optimize=True)
 cov=np.einsum('ip,pab,jp->iajb',V,C,V.conj(),optimize=True).reshape(n*8,n*8)
 K=np.linalg.cholesky(cov)
 full=np.einsum('fa,iajb,gb->ifjg',F,cov.reshape(n,8,n,8),F,optimize=True)
 R=[2*np.einsum('fg,igjf->ij',p,full**2) for p in P]
 H=[(V2/(l2+e))@V2.conj().T for e in (18,16)]
 mean=sum((np.trace(r)/4-np.trace(h@r)/2).real for h,r in zip(H,R))
 logw=-np.log(m[:,None]+l[None,:]).sum()-4*sum(np.log(l2+e).sum() for e in (18,16))
 assert mean>0
 return logw,mean,K,H

def dirs(d,N,seed):
 g=ndtri(qmc.Sobol(2*d,scramble=True,seed=seed).random_base2(N));g=g[:,:d]+1j*g[:,d:];return g/np.linalg.norm(g,axis=1)[:,None]
def radial(a,d,tau,order):
 x,w=roots_genlaguerre(order,d-1); lw=np.log(w)-gammaln(d)
 beta=(1+np.sqrt(1+8*tau*a*(d-1)))/2
 y=x[None,:]/beta[:,None]
 return np.exp(logsumexp(lw[None,:]+x[None,:]-y-tau*a[:,None]*y*y,axis=1)-d*np.log(beta))
def direction_value(K,H,u):
 n=len(H[0]); field=(u@K.T).reshape(-1,n,8)@F.T
 h=[(field*field)@p for p in P]
 a=sum(.25*np.sum(np.abs(x)**2,axis=(1,2))-.5*np.einsum('sif,ij,sjf->s',x.conj(),HH,x,optimize=True).real for x,HH in zip(h,H))
 assert a.min()>=-1e-12
 return a
def grid(c,N,rep=None,pow2=12):
 ph=2*np.pi*np.array(list(itertools.product(range(N),repeat=c)))/N
 w=[]; v=[]; vals=[]; errors=[]; raw=[]
 d=16*(c+1)
 if rep is not None:u=dirs(d,pow2,rep);rad=np.random.default_rng(rep+105).gamma(d,size=len(u))
 for p in ph:
  lw,mean,K,H=one(c,p);w.append(lw);v.append(mean)
  if rep is not None:
   a=direction_value(K,H,u); errors.append(abs(a.mean()*d*(d+1)-mean))
   va=[]
   for tau in (.25,1.):
    vv=radial(a,d,tau,20);va.append(vv.mean())
    if len(vals)==0:
     v2=radial(a,d,tau,40);assert np.max(abs(vv-v2))<1e-8
   vals.append(va)
   raw.append([np.mean(np.exp(-tau*a*rad**2)) for tau in (.25,1.)])
 w=np.exp(np.array(w)-max(w));w/=w.sum();v=np.array(v);W=np.array([np.cos(ph[:,:k].sum(1)) for k in range(1,c+1)]);m0=W@w;slope=-(W*w)@v+m0*(w@v)
 print('free',c,N,'W',m0,'slope',slope,flush=True)
 if rep is not None:
  def summarize(a):
   return [(float(w@v),(W@(w*v)/(w@v)).tolist()) for v in np.array(a).T]
  print('finite',c,N,rep,pow2,'maxMeanErr',max(errors),'radial',summarize(vals),'raw',summarize(raw),flush=True)
  return np.array([x[1] for x in summarize(vals)]),np.array([x[1] for x in summarize(raw)])
 return m0,slope

if __name__=='__main__':
 np.set_printoptions(precision=15)
 for c in (1,2,3):
  x=grid(c,12);y=grid(c,16);assert max(np.max(abs(a-b)) for a,b in zip(x,y))<2e-7
  ref=[(.11051597865291243,-.09689685452208122),(.01121630637411106,-.01598335294986107),(.0011345718297484499,-.002201807052293776)][c-1]
  assert max(abs(y[0][-1]-ref[0]),abs(y[1][-1]-ref[1]))<2e-7
 for c in (1,2):
  vs=[];rs=[]
  for seed in (19,83,227,991):
   a,b0=grid(c,8,seed,11);vs.append(a);rs.append(b0)
  print('replicate mean',c,np.mean(vs,axis=0),'radial sd',np.std(vs,axis=0,ddof=1),'raw sd',np.std(rs,axis=0,ddof=1),flush=True)
  a,b0=grid(c,12,19,12)
 print('assertions passed',flush=True)
```

## control.py
```python
# Additional directional control variate, independent of fitted measurements.
from audit import *
np.set_printoptions(precision=15)
# Derivative is -tau E[t^2 exp(-tau a t^2)] with t~Gamma(d,1)
def tangent(a,d,tau):
 x,w=roots_genlaguerre(40,d-1); beta=(1+np.sqrt(1+8*tau*a*(d-1)))/2; y=x/beta
 w=np.exp(np.log(w)-gammaln(d)+x-y-tau*a*y*y-d*np.log(beta))
 return -tau*np.dot(w,y*y)
for c in (1,2):
 d=16*(c+1);N=8;ph=2*np.pi*np.array(list(itertools.product(range(N),repeat=c)))/N
 dat=[one(c,p) for p in ph];w=np.exp(np.array([x[0] for x in dat])-max(x[0] for x in dat));w/=w.sum();W=np.array([np.cos(ph[:,:k].sum(1)) for k in range(1,c+1)])
 vals=[];vcs=[]
 for seed in (19,83,227,991):
  u=dirs(d,11,seed);row=[];cor=[]
  for lw,mean,K,H in dat:
   a=direction_value(K,H,u);a0=mean/(d*(d+1));v=[];cv=[]
   for tau in (.25,1.):
    q=radial(a,d,tau,20);v.append(q.mean());cv.append(q.mean()-tangent(a0,d,tau)*(a.mean()-a0))
   row.append(v);cor.append(cv)
  def summarize(a):
   return np.array([W@(w*v)/(w@v) for v in np.array(a).T])
  vals.append(summarize(row));vcs.append(summarize(cor))
 print('c',c,'radial sd',np.std(vals,axis=0,ddof=1),'corrected sd',np.std(vcs,axis=0,ddof=1),'corrected mean',np.mean(vcs,axis=0),flush=True)
 assert np.all(np.isfinite(vcs))
print('control completed',flush=True)
```

## Executed stdout
```
source rank 49 8 b 1.3357057070547476
free 1 12 W [0.110515978652908] slope [-0.096896854522078]
free 1 16 W [0.110515978652876] slope [-0.096896854522077]
free 2 12 W [0.076723965693204 0.011216306374116] slope [-0.056355602060312 -0.015983352949862]
free 2 16 W [0.076723965693202 0.011216306374115] slope [-0.056355602060314 -0.015983352949862]
free 3 12 W [0.074822612537716 0.007656509590474 0.001134571829764] slope [-0.052699714074746 -0.009745555996262 -0.002201807052297]
free 3 16 W [0.074822612537719 0.007656509590476 0.001134571829764] slope [-0.052699714074739 -0.009745555996262 -0.002201807052296]
free 1 8 W [0.110515978824922] slope [-0.096896855684187]
finite 1 8 19 11 maxMeanErr 0.04550543079994274 radial [(0.1846844102229772, [0.093370097408773]), (0.00613192377827487, [0.07173621595414527])] raw [(0.18058387204519288, [0.09274421146670656]), (0.005503487311384447, [0.07040195745970712])]
free 1 8 W [0.110515978824922] slope [-0.096896855684187]
finite 1 8 83 11 maxMeanErr 0.046722771661147355 radial [(0.18694852885510438, [0.09652869668347952]), (0.0063135027522118, [0.08653065962423394])] raw [(0.1871819805059643, [0.0966763121481758]), (0.006553078814060768, [0.09092519201836873])]
free 1 8 W [0.110515978824922] slope [-0.096896855684187]
finite 1 8 227 11 maxMeanErr 0.030762192506573527 radial [(0.18680786160509366, [0.09592208048188894]), (0.00632405450184088, [0.07718019994251056])] raw [(0.18591755565584536, [0.096013391644241]), (0.006304333438501857, [0.07898910070084456])]
free 1 8 W [0.110515978824922] slope [-0.096896855684187]
finite 1 8 991 11 maxMeanErr 0.093758582805612 radial [(0.18343367492461451, [0.09553504908344418]), (0.00613011081980858, [0.08163654775411833])] raw [(0.18617763116153035, [0.09570650813360719]), (0.006448538127780276, [0.08255919724035336])]
replicate mean 1 [[0.095338980914396]
 [0.079270905818752]] radial sd [[0.001374818012495]
 [0.006309857090282]] raw sd [[0.001741606472375]
 [0.00850463794421 ]]
free 1 12 W [0.110515978652908] slope [-0.096896854522078]
finite 1 12 19 12 maxMeanErr 0.024821048577542193 radial [(0.1852869007095777, [0.09404082619475465]), (0.006126347609811502, [0.07549476168906889])] raw [(0.18412348805294465, [0.09394053111618862]), (0.005903724248632372, [0.07622125153872687])]
free 2 8 W [0.076723965709535 0.011216306377371] slope [-0.056355602144074 -0.015983352969668]
finite 2 8 19 11 maxMeanErr 0.07781326935907806 radial [(0.10622296431814483, [0.06577520179067924, 0.008562271111191086]), (0.0010205592214538389, [0.049283657228221936, 0.005046333821583239])] raw [(0.10390359887003557, [0.06585396517197242, 0.008598153850318653]), (0.0008983181752566765, [0.05787620662137288, 0.007545761839056542])]
free 2 8 W [0.076723965709535 0.011216306377371] slope [-0.056355602144074 -0.015983352969668]
finite 2 8 83 11 maxMeanErr 0.08961689936634087 radial [(0.10628306535105028, [0.06665119115517851, 0.008187122463250094]), (0.0010189023454102802, [0.05322036948969195, 0.0043920050398362585])] raw [(0.10644144756145463, [0.066599494443082, 0.008034831052894181]), (0.001007172565201699, [0.04962194083551245, 0.0021293269088464096])]
free 2 8 W [0.076723965709535 0.011216306377371] slope [-0.056355602144074 -0.015983352969668]
finite 2 8 227 11 maxMeanErr 0.02497645800331405 radial [(0.10777838695551285, [0.0670806464130053, 0.008756508093760855]), (0.0010591165303870302, [0.0523454555383176, 0.0062169279355343155])] raw [(0.1070114040098357, [0.0668665136601281, 0.008795861574505756]), (0.0009688515703655547, [0.0509132688734445, 0.007504809405726121])]
free 2 8 W [0.076723965709535 0.011216306377371] slope [-0.056355602144074 -0.015983352969668]
finite 2 8 991 11 maxMeanErr 0.03396599295584757 radial [(0.10801693566619741, [0.06751447241541345, 0.008924447334418852]), (0.0010703549637978828, [0.05743774668170016, 0.007168040224969916])] raw [(0.10900732513486591, [0.06763683396635882, 0.008923330648471534]), (0.001037203373268398, [0.052290322040214235, 0.007968414711850693])]
replicate mean 2 [[0.066755377943569 0.008607587250655]
 [0.053071807234483 0.005705826755481]] radial sd [[0.000742433874039 0.000316976297819]
 [0.003364578490534 0.001232930259851]] raw sd [[0.000736005853462 0.000392323019477]
 [0.003634345127604 0.002779744715965]]
free 2 12 W [0.076723965693204 0.011216306374116] slope [-0.056355602060312 -0.015983352949862]
finite 2 12 19 12 maxMeanErr 0.07966118549165202 radial [(0.1062512518393931, [0.06647862235854063, 0.00873530328636379]), (0.0010170972448743988, [0.0524971196837794, 0.005701473830790715])] raw [(0.10566837531174891, [0.066624358367498, 0.008710325505530754]), (0.0009866085256204121, [0.057474403409885584, 0.0058357723654991365])]
assertions passed

source rank 49 8 b 1.3357057070547476
c 1 radial sd [[0.001374818012495]
 [0.006309857090282]] corrected sd [[0.00060570658954 ]
 [0.005483850170348]] corrected mean [[0.094352254290674]
 [0.077479458657284]]
c 2 radial sd [[0.000742433874039 0.000316976297819]
 [0.003364578490534 0.001232930259851]] corrected sd [[0.000541115406274 0.000193850018604]
 [0.003184910461176 0.001085149459405]] corrected mean [[0.066614241022681 0.008573374601441]
 [0.052815376149997 0.005645964686387]]
control completed
```
