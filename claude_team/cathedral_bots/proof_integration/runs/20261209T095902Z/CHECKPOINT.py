"""
Native-step neutral Ritz vacuum and positive filtering — manager reproduction requested.
Run 20261209T095902Z. CONDITIONAL, no physical gate closure or RH work.
Provenance: AGENTS a45bff80c17a9ffcfe344ffd61366806e726226d; Claude STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00; leading RESEARCH_STATE 3e308e61b16e9b270f3ad036d564d14143ebaafd. Read prior integration 090119Z, manager 090802Z, hidden_selector 094231Z, independent_audit 094333Z, source_interactions 091748Z reports; manager certificate; public sibling independent audit bda69337ef5a03fa3c80a7b3a1e194f5cb6d384d. Seven-package provenance inherited from prior integration, not fresh exhaustive replay. Original NOV7 blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348, path research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py. Only geometry prefix executed, excluding Delta and eta. No measured values, targets or fitted physical coefficients.

Use manager's conditional active Euclidean single-link transfer T=M exp(Laplacian/(2r^2)) M with M=exp(-U/2), U=(x*Kx+y*Hy)/2-Re(y*h)+||h||^2/4; h_s=P_s(Rx)^2; H=18P3+16P5. Divide T by free maximal eigenvalue. Native time interpretation, stripped equal unit gains and omission of entropy feedback are hypotheses, NOT original full action. All 8 source-active bands (28 source-visible complex modal directions) and both history quartets. Decoupled spectators not assumed gauge; full vacuum still open. Manager proved trace class, strict positivity, simple neutral top eigenfunction under these assumptions. Free Mehler complex variance c=1/(r^2 sinh E), E=2 asinh(sqrt(lambda)/(2r)); adjacent correlation exp(-E). Does not select physical clock inertia.

Construct 15 neutral polynomials times free Gaussian: constant, eight band radial quadratics, two history radial quadratics, two cubic triplets Re(y_s*h_s), two fourth Wick-chaos portal polynomials. For covariance C of X=Rx and A=C elementwise squared, hvar_s=2 Tr(P_s A); triplet variance d_s hvar_s/2. Radial variance equals rank after unit-variance complex normalization. Wick quartic Q_s=(||h_s||^2-4 X*(P_s elementwise C)X+2 Tr(P_s A))/4. Four cross pairings give Gram V_st=Tr(P_s A P_t A)/4. Whiten two-by-two Gram. Different chaos degrees orthogonal; independent radial sectors and disjoint history triplets orthogonal. Thus exact trial norm sum a_i^2 in ideal arithmetic, not sample-fitted Gram. Free-reference number operator expectation N_s=2 a_rad,s^2+a_trip,s^2, not thermal odds.

For T^k use stationary free Gaussian chain of k+1 endpoints with endpoint weights 1/2 and interior weights 1. Interaction exponent sum w_j[Re(y_j*h_j)-||h_j||^2/4]. Complete square in each history quartet: mean shift mu_i=d_s/2 sum_j u_s^|i-j| w_j h_j; logW=-sum_j w_j||h_j||^2/4+d_s/4 sum_ij w_i w_j u_s^|i-j| Re(h_i*h_j). Nonpositive log weights by Schur bound d_s(1+u_s)/(1-u_s)=2/H_s (1/9,1/8), both below one. Endpoint polynomials evaluated on shifted histories with unchanged covariance. Exact finite integrals evaluated by Monte Carlo. Ordinary symmetric Ritz eigenproblem with exact Gram; freeze coefficients then holdout. Residual squared ||Tpsi-Rpsi||^2=<T^2>-R^2. Not small enough to identify vacuum.

Distinct positive repair psi+=T psi0 / sqrt(M2), M_k=<psi0,T^k psi0>. Strictly positive neutral state; Rayleigh M3/M2 >= M1 by log-convex spectral moments (strict unless initial eigenstate). Repeated normalized filtering converges to unique top eigenfunction by compact positivity and nonzero overlap. Middle of three-time chain gives coordinate squared norms in psi+. Central link of four-time chain, J=r^2 sum q Im(z_i* z_{i+1}), D=r^2 sum q^2 Re(z_i* z_{i+1}), charges 1,2. For neutral endpoints a one-link twist removable by rotation of all subsequent coordinates, so <J>=0 and <D>=<J^2> exactly. NOT external Wilson pole or finite closed-ring response. Current measured using modal coordinates, not portal projections.

Two independent training seeds each 262144 draws; separate holdouts; 131072 Gram checks. Independent Ritz overlap .9999064. Positive filtering improves energy beyond polynomial candidate. All assertions passed locally; not interval-certified, no independent manager approval or CI. Monte Carlo block SEs approximate, eigenvalue degeneracy grouping rounds 9 decimal places, no full zero-portal replay (exact Gram and previous manager Mehler control). No target comparison. Polynomial trial may change sign, positive filter distinct. Source-dependent virtual number and coordinate variance not same observable. No physical clock, local Gauss law, full spectator vacuum, or absolute charge derived. Next: sequential positive transfer filtering, certified spectral gap, midpoint number insertion, derive local compact electric action and physical link inertia. Do not combine source_interactions mass Gram or hidden_selector pump without matching Hilbert spaces. No protected source changes.
Reproduce: git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py
OPENBLAS_NUM_THREADS=1 python -u CHECKPOINT.py nov7.py
Python NumPy SciPy.

Exact local stdout:
active bands [np.float64(2.0), np.float64(2.380853306), np.float64(4.0), np.float64(6.0), np.float64(6.302083262), np.float64(7.407563052), np.float64(8.437364426), np.float64(9.0)] ranks [5, 3, 3, 5, 3, 3, 3, 3]
quartic Gram [[0.9152957805541412, 1.4983661397151472e-05], [1.4983661397146498e-05, 0.01762397190552554]] triplet variance [0.37338370770127915, 0.057471670656763424] dimension 15
free Gram max error 0.013936258659104528
train 1101 Ritz 0.2514129572662864 Gaussian 0.2060903085064542 coefficients [0.9038340748752421, -0.19017746836826244, -0.30868001370010334, -0.052225026325071096, -0.07445381918439029, 0.0038782630982796343, -0.0012448568976257475, -0.006388116532822985, -0.009973916264046789, 0.009605211686588767, -0.000788830193716678, 0.1614553408959999, 0.07495688138088918, -0.10401053751738171, 0.024657800681765648]
free history quantum counts [0.026252347286931897, 0.00561977857249773] conditional P5 0.17632267760498546
holdout 1101 rayleigh,se 0.25266819810898533 0.000463605132043729 energy shift 1.3756781209088873 gain,se 0.04615761916920058 0.0002401948330466754 T2,se 0.07078969153765557 0.0002634127805163104 residual squared,SE 0.0069484732020141105 0.0003525220465030967
train 1102 Ritz 0.2523473170787856 Gaussian 0.20634451782150787 coefficients [0.902721354185095, -0.1899045036038821, -0.3081616919104558, -0.06035370889556498, -0.07261789659196727, -0.002791329175666654, 0.0009181965172299655, -0.006480721016133302, -0.005862837793341952, 0.009866376644874652, 0.003103560070342942, 0.16529245596503916, 0.07892792306185303, -0.10438724567463743, 0.02260495475189747]
independent training overlap 0.9999064165858668
free history quantum counts [0.027516286775151468, 0.006248881209078246] conditional P5 0.18506886185185975
holdout 1102 rayleigh,se 0.2512500810877012 0.000558648369455553 energy shift 1.3813064968717845 gain,se 0.04537587293616011 0.00029205197736326713 T2,se 0.07090183306983638 0.0002272688483660989 residual squared,SE 0.007775229823259955 0.0003611860338237109
ALL ASSERTIONS PASSED; stochastic validation only, no interval certification
positive filter 1401 M1 M2 M3 (np.float64(0.20607776475454076), np.float64(0.00031482048259357057)) (np.float64(0.05797045184365353), np.float64(0.00015331141086492964)) (np.float64(0.016315041138224164), np.float64(5.561941799488028e-05)) rayleigh,se 0.28143719117846233 0.0012142977500435369 energy shift 1.267845978221549 coordinate norms [0.3972615124900329, 0.43443087584365825] coordinate P5 fraction 0.5223456195313358 current mean,SE -5.8332395479497197e-05 9.582181414737383e-05 diamagnetic,JJ 2.3470218526448736 2.3400480371518233 Ward raw,SE 0.00011377808665953191 0.0002598796155901207
positive filter 1402 M1 M2 M3 (np.float64(0.20574547067548177), np.float64(0.0003348250182865107)) (np.float64(0.057712248994474344), np.float64(0.00013945971571002942)) (np.float64(0.01638353030228631), np.float64(5.907198737347616e-05)) rayleigh,se 0.28388306794030765 0.001232178588169575 energy shift 1.2591928582106238 coordinate norms [0.39949624389848865, 0.4347682232493851] coordinate P5 fraction 0.5211395670916453 current mean,SE -4.841574819494571e-05 0.00010695652188287638 diamagnetic,JJ 2.34986579441485 2.331788096394302 Ward raw,SE 0.00029617651331522446 0.0002121368152738752
POSITIVE FILTER ASSERTIONS PASSED
"""
import sys,hashlib
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
raw=Path(sys.argv[1]).read_bytes(); assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
g={};exec('\n'.join(x for x in raw.decode().split('def hidden_source')[0].splitlines() if not x.startswith(('Delta=','eta='))),g)
r=g['r'];K=g['Cbridge'].copy();idx=[]
for a in g['geom'].values():
 o,V,E,F=[a[k] for k in ('offset','V','E','F')];b1,b2=a['b1'],a['b2'];idx.extend(range(o,o+V));K[o:o+V,o:o+V]+=b1@b1.T;K[o+V:o+V+E,o+V:o+V+E]+=b2@b2.T;K[o+V+E:o+V+E+F,o+V+E:o+V+E+F]+=b2.T@b2
w,U=eigh(K);B=g['C']@g['Plinear'];roots=[];bands=[]
for a in np.unique(np.round(w,9)):
 X=B@U[idx,:][:,abs(w-a)<1e-8];M=X@X.T
 if np.trace(M)>1e-9:
  v,V=eigh(M);roots.append(V[:,v>1e-10]*np.sqrt(v[v>1e-10]));bands.append(a)
P=np.array([g['P3'],g['P5']]);Q=[eigh(p)[1][:,-4:] for p in P];assert max(np.linalg.norm(q@q.T-p) for q,p in zip(Q,P))<1e-10
assert np.linalg.norm(sum(R@R.T for R in roots)-B@B.T)<1e-10

def params(lam):
 e=2*np.arcsinh(np.sqrt(lam)/(2*r));return 1/(r*r*np.sinh(e)),np.exp(-e)
c,t=params(np.array(bands));d,u=params(np.array([18.,16.]));C=sum(cj*R@R.T for cj,R in zip(c,roots));A=C*C
hvar=np.array([2*np.sum(p*A) for p in P]);V4=np.array([[np.trace(p@A@q@A)/4 for q in P] for p in P]);v4,U4=eigh(V4);assert v4.min()>0;W4=(U4/np.sqrt(v4))@U4.T
nv=len(roots);D=1+nv+2+2+2;inds=np.cumsum([1,nv,2,2,2]);print('active bands',bands,'ranks',[R.shape[1] for R in roots]);print('quartic Gram',V4.tolist(),'triplet variance',(d*hvar/2).tolist(),'dimension',D)
# All features are neutral orthonormal polynomials in the free Gaussian.
def features(z,y):
 X=sum(zj@R.T for zj,R in zip(z,roots));h=[(X*X)@q for q in Q];n=len(X);f=[np.ones(n)]
 f.extend([(np.sum(abs(zj)**2,axis=1)/cj-R.shape[1])/np.sqrt(R.shape[1]) for zj,cj,R in zip(z,c,roots)])
 f.extend([(np.sum(abs(yj)**2,axis=1)/dj-4)/2 for yj,dj in zip(y,d)])
 f.extend([np.sum((yj.conj()*hj).real,axis=1)/np.sqrt(dj*hjvar/2) for yj,hj,dj,hjvar in zip(y,h,d,hvar)])
 ww=[]
 for p,hj in zip(P,h):
  quad=np.einsum('bi,ij,bj->b',X.conj(),p*C,X,optimize=True).real
  ww.append((np.sum(abs(hj)**2,axis=1)-4*quad+2*np.sum(p*A))/4)
 f.extend((np.array(ww).T@W4).T)
 return np.array(f).T,h

def chain(rng,n,m,var,corr,rank):
 def noise():return (rng.normal(size=(n,rank))+1j*rng.normal(size=(n,rank)))*np.sqrt(var/2)
 x=[noise()]
 for j in range(1,m):x.append(corr*x[-1]+np.sqrt(1-corr**2)*noise())
 return x

def sample(seed,blocks,m):
 rng=np.random.default_rng(seed);out=[]
 for b in range(blocks):
  n=2048;z=list(zip(*[chain(rng,n,m,cj,tj,R.shape[1]) for cj,tj,R in zip(c,t,roots)]));y=list(zip(*[chain(rng,n,m,dj,uj,4) for dj,uj in zip(d,u)]));f,h=zip(*[features(zj,yj) for zj,yj in zip(z,y)])
  if m==1: out.append(f[0].T@f[0]/n);continue
  weights=np.ones(m);weights[[0,-1]]=.5;logwt=np.zeros(n);yt=[list(row) for row in y]
  for s in range(2):
   hs=np.array([hj[s] for hj in h]);Rho=u[s]**abs(np.arange(m)[:,None]-np.arange(m)[None,:]);coeff=weights[:,None]*Rho*weights[None,:];logwt-=np.einsum('i,ibk,ibk->b',weights,hs.conj(),hs).real/4;logwt+=d[s]*np.einsum('ij,ibk,jbk->b',coeff,hs.conj(),hs).real/4
   mu=d[s]/2*np.einsum('ij,j,jbk->ibk',Rho,weights,hs)
   for j in range(m):yt[j][s]+=mu[j]
  assert logwt.max()<1e-10
  F=features(z[0],yt[0])[0];L=features(z[-1],yt[-1])[0];M=F.T@(np.exp(logwt)[:,None]*L)/n;out.append((M+M.T)/2)
 return np.array(out)

def meanse(x):return x.mean(),x.std(ddof=1)/np.sqrt(len(x))
G=sample(1100,64,1);gm=G.mean(axis=0);print('free Gram max error',np.max(abs(gm-np.eye(D))));assert np.max(abs(gm-np.eye(D)))<.07
# independent training and validation, exact norm, no estimated Gram inversion
for seed in (1101,1102):
 M=sample(seed,128,2);H=M.mean(axis=0);ev,a=eigh(H);a=a[:,-1];a*=np.sign(a[0]);print('train',seed,'Ritz',ev[-1],'Gaussian',H[0,0],'coefficients',a.tolist());assert abs(a@a-1)<1e-12
 if seed==1101: a0=a.copy()
 else: print('independent training overlap',a@a0);assert a@a0>.90
 # candidate is a finite polynomial times Gaussian, exact number expectation
 ns=2*a[inds[1]:inds[2]]**2+a[inds[2]:inds[3]]**2
 print('free history quantum counts',ns.tolist(),'conditional P5',ns[1]/ns.sum())
 # Holdout for eigenvalue and transfer residual squared. T0 ground eigenvalue divided out.
 Mv=sample(seed+100,128,2);M2=sample(seed+200,128,3)
 v=np.einsum('i,bij,j->b',a,Mv,a);w2=np.einsum('i,bij,j->b',a,M2,a);R,se=meanse(v);S,se2=meanse(w2);res=S-R*R;err=np.sqrt(se2**2+(2*R*se)**2)
 diff,ds=meanse(v-Mv[:,0,0]);print('holdout',seed,'rayleigh,se',R,se,'energy shift',-np.log(R),'gain,se',diff,ds,'T2,se',S,se2,'residual squared,SE',res,err)
 assert diff>5*ds;assert res>-5*err;assert R<1
print('ALL ASSERTIONS PASSED; stochastic validation only, no interval certification')
# Distinct positive filtering route: T psi0 remains strictly positive and neutral.
# M_j=<0|T^j|0>, normalized T psi0 has Rayleigh M3/M2.
# For j=2 its middle-coordinate distribution is |T psi0|^2 / M2.
def positive(seed,blocks,m):
 rng=np.random.default_rng(seed);out=[]
 for b in range(blocks):
  n=2048;z=list(zip(*[chain(rng,n,m,cj,tj,R.shape[1]) for cj,tj,R in zip(c,t,roots)]));y=list(zip(*[chain(rng,n,m,dj,uj,4) for dj,uj in zip(d,u)]));X=[sum(zj@R.T for zj,R in zip(zz,roots)) for zz in z];h=[[xx**2@q for q in Q] for xx in X];weights=np.ones(m);weights[[0,-1]]=.5;logwt=np.zeros(n);yt=[list(row) for row in y]
  for s in range(2):
   hs=np.array([hj[s] for hj in h]);Rho=u[s]**abs(np.arange(m)[:,None]-np.arange(m)[None,:]);coeff=weights[:,None]*Rho*weights[None,:];logwt-=np.einsum('i,ibk,ibk->b',weights,hs.conj(),hs).real/4;logwt+=d[s]*np.einsum('ij,ibk,jbk->b',coeff,hs.conj(),hs).real/4
   mu=d[s]/2*np.einsum('ij,j,jbk->ibk',Rho,weights,hs)
   for j in range(m):yt[j][s]+=mu[j]
  assert logwt.max()<1e-10;wt=np.exp(logwt);row=[wt.mean()]
  if m==3:row.extend([(wt*np.sum(abs(yy)**2,axis=1)).mean() for yy in yt[1]])
  if m==4:
   # Central link. Use orthonormal modal coordinates, NOT portal coordinates.
   JJ=np.zeros(n);DD=np.zeros(n)
   for a,b,q in [(a,b,1) for a,b in zip(z[1],z[2])]+[(a,b,2) for a,b in zip(yt[1],yt[2])]:
    cross=np.sum(a.conj()*b,axis=1);JJ+=r*r*q*cross.imag;DD+=r*r*q*q*cross.real
   row.extend([(wt*JJ).mean(),(wt*JJ**2).mean(),(wt*DD).mean()])
  out.append(row)
 return np.array(out)
for seed in [1401,1402]:
 m1=positive(seed,128,2);m2=positive(seed+10,128,3);m3=positive(seed+20,128,4);a,b,c0=[meanse(m[:,0]) for m in [m1,m2,m3]];ratio=c0[0]/b[0];err=ratio*np.hypot(c0[1]/c0[0],b[1]/b[0]);occ=m2.mean(axis=0)[1:]/b[0];ward,wardse=meanse(m3[:,3]-m3[:,2]);j,jse=meanse(m3[:,1]);print('positive filter',seed,'M1 M2 M3',a,b,c0,'rayleigh,se',ratio,err,'energy shift',-np.log(ratio),'coordinate norms',occ.tolist(),'coordinate P5 fraction',occ[1]/occ.sum(),'current mean,SE',j,jse,'diamagnetic,JJ',m3.mean(axis=0)[3]/c0[0],m3.mean(axis=0)[2]/c0[0],'Ward raw,SE',ward,wardse)
 assert ratio>a[0]+5*np.hypot(err,a[1]);assert abs(ward)<5*wardse;assert abs(j)<5*jse
print('POSITIVE FILTER ASSERTIONS PASSED')
