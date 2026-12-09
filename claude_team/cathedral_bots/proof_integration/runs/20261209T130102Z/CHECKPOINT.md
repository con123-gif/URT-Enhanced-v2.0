# Conditional interacting transfer: neutral spectral gap and response control
20261209T130102Z — proof integration; manager independent reproduction requested. No gate promotion, no RH work.

## Provenance and continuity
Read AGENTS.md (a45bff80c17a9ffcfe344ffd61366806e726226d), claude_team/STATE.md (dd68baf057d534da9f1b36a4f01bb2ca747f2c00), opening docs/RESEARCH_STATE.md (3e308e61b16e9b270f3ad036d564d14143ebaafd). All seven named Dec8 packages materialized; principal report openings read, including final_two; original NOV7 code extracted. Source Git blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348: research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py. Script verifies blob and executes geometry prefix only, stripping Delta and eta. Previous integration checkpoint 20261209T120312Z (blob dea5bfb3b2242cc709e590b9c0d866c8ff11caaf) supplies conditional transfer, weak-gain susceptibility and failed gap comparison. Read sibling geometric_transfer 20261209T123256Z (ee918991b4fdb53537e920a292cb22a3c0b6225f), full clock branch and sideband instability; distinct classical axial extension. Manager 20261209T120921Z bundle header read (018145a8d387cf5cae8c07026f90bdae47cd03a6), not executed. Private title search for worker archives yielded no matches; broad search recovered older reconciliation, not latest checkpoint; recent 50-item listing had no matching worker names. Previous three individual CHECKPOINT.txt paths 404; latest bundled checkpoint read. Full historical replay not done. Physical identifications remain open.

## 1. Stronger neutral-sector gap
Continue prior conditional T_g = exp(-U_g/2) exp(Laplacian/(2 r^2)) exp(-U_g/2), complex bright vertex x (28 coordinates in eight bands), y=(y3,y5) two complex quartets, h=g P(Rx)^2, U_g=x*Kx/2+y*Hy/2-Re(y*h)+||h||^2/4, H=18P3+16P5, r=pi/e. P means both projected hidden components. Equal gains, external Laplacian and unit step are still hypotheses; open neutral chain and no spectators or gauge field. g=1 benchmark; zero gain diagnostic only. No target or measured values. Let U_-=x*Kx/2+y*(H-2I)y/2, T_- its Gaussian transfer. Exactly U_g-U_-=||y-h/2||^2, hence T_g=D T_- D, D=exp(-||y-h/2||^2/2). Nonzero spectra (including multiplicity) of T_g and S=T_-^(1/2) D^2 T_-^(1/2) agree by the AB/BA identity for compact products, also on the total-charge-zero subspace because every factor preserves U(1) (vertex charge 1, history charge 2). Transfer positivity improving; ground vector neutral and conjugation-even.

Write lambda_- for Gaussian top. Let E(k)=2 asinh(sqrt(k)/(2r)), t=max exp(-E(k)), u=max exp(-E(H-2)). Free normalized ground history covariance complex d_s=1/(r^2 sinh E(H_s-2)). For every x, integrate D^2 against that history Gaussian: product_s(1+d_s)^(-4) exp[-sum_s ||h_s/2||^2/(1+d_s)] <= c=product_s(1+d_s)^(-4). Let P0 project onto history vacuum and P1=1-P0. On total neutral subspace excluding the full free ground, P0 requires at least two vertex quanta, so norm T_- restricted <= lambda_- t^2. P1 requires either >=2 history quanta, or one history plus >=2 vertex quanta, hence <=lambda_- b where b=max(u^2,u t^2). For neutral f orthogonal to free ground, write f=f0+f1. Then ||D T_-^(1/2)f|| <= sqrt(lambda_- c t^2)||f0|| + sqrt(lambda_- b)||f1|| <= sqrt(lambda_-(c t^2+b))||f||. First inequality follows from conditional Gaussian integral and D<=1; second Cauchy-Schwarz. By minmax this bounds the SECOND neutral eigenvalue of S and T_g. Similarly neutral top <= lambda_-(c+b), dropping vertex excitation requirement. Stronger than prior conjugation-odd-only comparison and uniform in g. Does not bound charged sectors.

## 2. Ground lower and convergence
Let lambda_f be original free top with H (not H-2). lambda_-/lambda_f=exp[-4 sum_s(E(H_s-2)-E(H_s))]. Reuse one-step Gaussian Rayleigh/Jensen: trial vertex stiffness k'_b (variational vector only), history free H. Rank n_b, c'_b=1/(r² sinh E(k'_b)), t'_b=exp(-E(k'_b)), d0,u0 same functions for H. M_b=R_b R_b^T; W_sbc=tr[P_s(M_b elementwise M_c)] nonnegative by PSD Schur product; Q_s=2g² sum W c'_b c'_c, X_s=2g² sum W c'_b c'_c t'_b t'_c. Exact Jensen lower log(lambda0/lambda_f) >= -sum n_b(E(k'_b)-E(k_b)) + .5 sum n_b(k'_b-k_b)c'_b - sum Q_s/4 + sum d0_s(Q_s+u0_s X_s)/8. Derivation: Gaussian two-site measure from trial, ratio of free eigenvalues and residual quadratic perturbation; integrate y exactly, then Wick mean of source norm and cross correlation; Jensen. With fixed k'=k+1 (choice of trial, not dynamics), estimated B2=.11762460017, B0=1.01847871517, L=.18979991097 in units lambda_f, second/top ratio <= B2/L≈.61972948. Variational optimization gives .54248124; not needed. Unmodified free test already estimated ratio .93280802. Analytical inequalities with numerical evaluation of native geometry, not interval-certified digits. Prior comparison >1 repaired without changing model.

Free normalized trial phi_f has Rayleigh >= R0=.12609732964 lambda_f; expanding in neutral eigenvectors yields overlap probability p >=(R0-B2)/(B0-B2)≈.0094052. For normalized T_g^m phi_f, positivity selects phase and distance to ground <=sqrt((1-p)/p) (B2/L)^m, since orthogonal component ratio obeys this bound and normalization reduces distance. Estimated norm error at m=16 .0048585; at m=32 ~2.3e-6. Hilbert norm convergence, not directly unbounded angular/field moments. Bounded A has difference at most 2||A|| times this distance. Need derivative or moment-weighted norm for unbounded response.

## 3. Executed interacting path and response
sample.py independently implements prior conditional history integration and two-cut estimator, single-site exact prior-conditional Gaussian MH, 64 walkers, 240 sweeps, 80 burn, 4-sweep spacing. Cache checked against full recomputation every 40 sweeps. Depth 8 and 16, same seed; free zero-gain control different seed. Depth 16 K0=.199498744 ±.00276816, K1=.000384011 ±.00008833 (asymmetric cuts), K2=.000002894 ±.00000603 (unresolved). Between-walker SE estimates, not mixing proofs or certified errors. Conditional history mean at central site mu_s=d0_s/2 sum_j w_j u0_s^|j-i| h_sj; excess norm E||mu_s||² gives .00818477 and .00181392. Free variance 4d0_s per quartet is separate; neither excess nor total variance actual hidden quantum population. Excess ratio ~.1814. No Wilson coupling identification.

New spectral estimate: stationary K_l=<Q psi,(T/lambda0)^l Q psi>, Q=2(L3+L5), positive spectral measure with support [0,rho], K0 mass and mu=K1/K0. Static candidate I=2 int 1/(-log x) dnu. Since 1/(-log x)=int_0^infinity x^t dt, concavity for t in [0,1] and support bound for t>=1 give I <= 2K0(1-mu)/(-log mu)+2K1/(-log rho). Also x(-log x)<=1/e implies I>=2e K1. Depth16 sampled moments as plug-ins only give [.00209,.06529], not certified bounds on exact I. Only K0,K1 and spectral support needed. Not a clock inertia law or EM pole. Need controlled weighted convergence and deterministic moment errors. No independent review or CI.

## Next repair
Manager: independently reproduce Gaussian comparison/minmax and Jensen. Use exact algebraic bright spectral projectors or interval enclosures for eight bands and W, then weighted derivative bounds on L T to propagate finite-depth error to K0/K1. Try deterministic polynomial quadrature or certified truncation. Restore native clock windings and spectator confinement, independently derive kinetic term, then couple actual conserved Q161 gauge response. No physical gate closed. No original source or RH files changed.

## Reproduction
Save the two code blocks as probe.py and sample.py in a fresh directory. From repo root extract git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py in that directory. Run OPENBLAS_NUM_THREADS=1 python -u sample.py with NumPy/SciPy. Exact stdout below.

### probe.py
```python
import numpy as np, hashlib
from pathlib import Path
from scipy.linalg import eigh
raw=Path('nov7.py').read_bytes();assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
ns={};exec('\n'.join(l for l in raw.decode().split('# All 4096 codewords')[0].splitlines() if not l.startswith(('Delta=','eta='))),ns)
idx=np.concatenate([np.arange(ns['geom'][n]['offset'],ns['geom'][n]['offset']+ns['geom'][n]['V']) for n in ns['names']]);K=(ns['D']@ns['D']+ns['Cbridge'])[np.ix_(idx,idx)]; k,V=eigh(K);R=ns['C']@ns['Plinear']@V
kr=[];rr=[]
for val in np.unique(np.round(k,9)):
 inds=np.where(abs(k-val)<1e-8)[0];a,s,b=np.linalg.svd(R[:,inds],full_matrices=False);good=s>1e-10
 for j in np.where(good)[0]:kr.append(k[inds].mean());rr.append(a[:,j]*s[j])
k=np.array(kr);R=np.array(rr).T;r=ns['r'];print('bands',np.unique(np.round(k,9),return_counts=True));E=lambda l:2*np.arcsinh(np.sqrt(l)/(2*r));t=np.exp(-E(k));u=np.exp(-E(np.array([16,14])));d=1/(r*r*np.sinh(E(np.array([16,14]))));c=np.prod((1+d)**-4);v=max(t);w=max(u);print('t,u,d,c',v,u,d,c);print('old factor',v*v,'new',c*v*v+max(v*v*w,w*w),'relative',(c*v*v+max(v*v*w,w*w))/(v*v))
from scipy.optimize import minimize
vals,inds=np.unique(np.round(k,9),return_inverse=True);ranks=np.bincount(inds);vals=np.array([k[inds==i].mean() for i in range(len(vals))]);M=np.array([R[:,inds==i]@R[:,inds==i].T for i in range(len(vals))]);P=np.array([ns['P3'],ns['P5']]);W=np.einsum('sij,bij,cij->sbc',P,M,M);assert W.min()>-1e-12
H=np.array([18.,16.]);d0=1/(r*r*np.sinh(E(H)));u0=np.exp(-E(H)); logratio_minus_free=-4*np.sum(E(H-2)-E(H))
def lower(kp,g=1.):
 c0=1/(r*r*np.sinh(E(kp)));t0=np.exp(-E(kp));Q=2*g*g*np.einsum('sbc,b,c->s',W,c0,c0);X=2*g*g*np.einsum('sbc,b,c->s',W,c0*t0,c0*t0)
 return -np.dot(ranks,E(kp)-E(vals))+.5*np.dot(ranks,(kp-vals)*c0)-sum(Q)/4+np.dot(d0,Q+u0*X)/8
for label,kp in [('unmodified',vals),('shift 1',vals+1),('shift 2',vals+2)]:
 lo=lower(kp);old=np.exp(logratio_minus_free-lo)*v*v;new=np.exp(logratio_minus_free-lo)*(c*v*v+max(v*v*w,w*w));print(label,'lower',lo,'old/new rho',old,new)
res=minimize(lambda a:-lower(np.exp(a)),np.log(vals),method='BFGS',options={'gtol':1e-10});kp=np.exp(res.x);lo=lower(kp);new=np.exp(logratio_minus_free-lo)*(c*v*v+max(v*v*w,w*w));print('optimized',kp,lo,'rho',new,'Egap',-np.log(new))
B2=np.exp(logratio_minus_free)*(c*v*v+max(v*v*w,w*w));B0=np.exp(logratio_minus_free)*(c+max(v*v*w,w*w));L=np.exp(lower(vals+1));R0=np.exp(lower(vals));p=(R0-B2)/(B0-B2);rho=B2/L
print('absolute bounds rel free: lambda2 <=',B2,'lambda0 <=',B0,'lambda0 >=',L,'free Rayleigh >=',R0,'overlap probability >=',p,'rho <=',rho)
assert 0<p<1 and rho<1
for m in [4,8,16]:print('normalized free iterate distance upper',m,np.sqrt((1-p)/p)*rho**m)
```

### sample.py
```python
# Execute probe in same directory; all source parameters inherited.
exec(open('probe.py').read())
from scipy.linalg import eigh
Evec=np.array([eigh(p)[1][:,-4:] for p in P])
cv=1/(r*r*np.sinh(E(k)));tv=np.exp(-E(k))
# Evec components sector, face, quartet. h maps vertex to 2 quartets.
def hfun(z):return np.einsum('sfc,wf->wsc',Evec,(z@R.T)**2)
def sample(depth,seed,g=1):
 rng=np.random.default_rng(seed);nw=64;m=2*depth+1;wgt=np.ones(m);wgt[[0,-1]]=.5
 A=u0[:,None,None]**abs(np.arange(m)[None,:,None]-np.arange(m)[None,None,:]);B=A*wgt[None,:,None]*wgt[None,None,:]*d0[:,None,None]/4
 def cn():return (rng.normal(size=(nw,len(k)))+1j*rng.normal(size=(nw,len(k))))/np.sqrt(2)
 z=np.empty((nw,m,len(k)),complex);z[:,0]=cn()*np.sqrt(cv)
 for j in range(1,m):z[:,j]=tv*z[:,j-1]+cn()*np.sqrt(cv*(1-tv*tv))
 h=np.stack([g*hfun(z[:,j]) for j in range(m)],axis=1);cache=np.einsum('sij,wjsc->wisc',B,h)
 def calc(i,j):
  a=np.zeros(m);b=np.zeros(m);cc=np.zeros(m);a[:i]=wgt[:i];cc[j+1:]=wgt[j+1:];a[i]=wgt[i]/2;cc[j]=wgt[j]/2
  if i!=j:b[i]=wgt[i]/2;b[i+1:j]=wgt[i+1:j];b[j]=wgt[j]/2
  def cross(l,rr):return d0[None,:]/2*np.einsum('i,j,sij,wisc,wjsc->ws',l,rr,A,h.conj(),h,optimize=True)
  AB,BC,AC=cross(a,b),cross(b,cc),cross(a,cc)
  # Q=2(L3+L5), per-sample estimator.
  return 4*(AC.real.sum(1)-(AB+AC).imag.sum(1)*(BC+AC).imag.sum(1))
 acc=0;stats=[]
 for it in range(240):
  for j in rng.permutation(m):
   if j==0:mean=tv*z[:,1];var=cv*(1-tv*tv)
   elif j==m-1:mean=tv*z[:,m-2];var=cv*(1-tv*tv)
   else:mean=tv/(1+tv*tv)*(z[:,j-1]+z[:,j+1]);var=cv*(1-tv*tv)/(1+tv*tv)
   zz=mean+cn()*np.sqrt(var);hh=g*hfun(zz);diff=hh-h[:,j];diag=B[:,j,j]
   change=-(wgt[j]/4)*np.sum(abs(hh)**2-abs(h[:,j])**2,axis=(1,2))+2*np.real(np.sum(diff.conj()*cache[:,j],axis=(1,2)))+np.sum(diag[None,:,None]*abs(diff)**2,axis=(1,2))
   ok=np.log(rng.random(nw))<change;acc+=ok.sum();dd=diff*ok[:,None,None];z[ok,j]=zz[ok];h[:,j]+=dd;cache+=B[:, :,j].T[None,:,:,None]*dd[:,None,:,:]
  if it%40==0:assert np.max(abs(cache-np.einsum('sij,wjsc->wisc',B,h)))<1e-10
  if it>=80 and it%4==0:
   # Exact conditional history mean at center; bare covariance 4*d per quartet.
   mu=d0[None,:,None]/2*np.einsum('j,sj,wjsc->wsc',wgt,A[:,depth],h);ex=np.sum(abs(mu)**2,axis=2)
   stats.append(np.column_stack([calc(depth,depth),calc(depth-1,depth),calc(depth-1,depth+1),ex]))
 s=np.array(stats).mean(0);avg=s.mean(0);se=s.std(0,ddof=1)/np.sqrt(nw)
 print('depth seed gain',depth,seed,g,'accept',acc/(240*nw*m),'K0 K1 K2 excess3 excess5',avg,'walker SE',se,flush=True)
 return avg,se
for dep in (8,16):sample(dep,20261209)
sample(8,20261210,0.)
print('FINAL ASSERTIONS PASSED')
```

### Exact stdout
```
bands (array([2.        , 2.38085331, 4.        , 6.        , 6.30208326,
       7.40756305, 8.43736443, 9.        ]), array([5, 3, 3, 5, 3, 3, 3, 3]))
t,u,d,c 0.3141507579839861 [0.07190738 0.08064054] [0.10822911 0.12153631] 0.41901390397230076
old factor 0.09869069874191301 new 0.04931124647069873 relative 0.49965444666323666
unmodified lower -2.0707012127567146 old/new rho 1.8669062678964035 0.9328080182579056
shift 1 lower -1.6617848618814615 old/new rho 1.2403161511963563 0.6197294802134907
shift 2 lower -1.9760973752695057 old/new rho 1.6983867351119277 0.8486064843525312
optimized [2.70411761 4.62246038 4.45227678 6.64539338 6.30775698 7.43596744
 8.52273171 9.12221587] -1.5286553093311128 rho 0.5424812420965327 Egap 0.611601770945898
absolute bounds rel free: lambda2 <= 0.11762460016973045 lambda0 <= 1.0184787151728456 lambda0 >= 0.18979991096955706 free Rayleigh >= 0.12609732964067344 overlap probability >= 0.009405218147794875 rho <= 0.619729480213491
normalized free iterate distance upper 4 1.5138129098683464
normalized free iterate distance upper 8 0.22329594056137902
normalized free iterate distance upper 16 0.004858453766320747
depth seed gain 8 20261209 1 accept 0.5789828431372549 K0 K1 K2 excess3 excess5 [1.98610458e-01 4.50530125e-04 1.14636912e-05 8.12618510e-03
 1.82826166e-03] walker SE [2.77623358e-03 7.29350854e-05 5.02150551e-06 1.22950350e-04
 3.75865393e-05]
depth seed gain 16 20261209 1 accept 0.5721413352272727 K0 K1 K2 excess3 excess5 [1.99498744e-01 3.84011053e-04 2.89389700e-06 8.18477061e-03
 1.81392435e-03] walker SE [2.76816164e-03 8.83306952e-05 6.02789452e-06 1.19061805e-04
 4.03594695e-05]
depth seed gain 8 20261210 0.0 accept 1.0 K0 K1 K2 excess3 excess5 [0. 0. 0. 0. 0.] walker SE [0. 0. 0. 0. 0.]
FINAL ASSERTIONS PASSED
```
