"""Neutral two-sign paired orientation and split-source metastability
20261209T090004Z physical_observables. CONDITIONAL MODEL. Manager independent reproduction requested. No physical gate closure.

Provenance and coordination: Claude STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00, leading RESEARCH_STATE 3e308e61b16e9b270f3ad036d564d14143ebaafd, AGENTS a45bff80c17a9ffcfe344ffd61366806e726226d, compute acceleration 4107762f38fb4e83a1fdc84644a709bf345456b4 and engine 51e3ca728bbfd74a780cf919895fe35b60abc38e read. All seven named Dec8 packages materialized, report openings examined; actual NOV7 original source recovered, hash verified below. Prior private title search returned no results. Own prior 075734Z ee16371b8e4814fb1e0712ef57dcb6f87c286aa1, 005308Z 5c10ebcf0416ae50cfbd5d0ed1aa0a4a23b017ee, manager 081615Z 2f36dbc250692b4f7c2cfb36988b9a21436933a2 and energy 085104Z 68bd03ca31ae13beff2539662831bc9a33dab887 reviewed. Full engine status, CI/queue and historical audit not performed. User scope prohibits original file/registry changes. No RH work, experimental inputs, fitted values or frozen numerical targets.

Construction: Use actual 50-vertex K=(D^2+Cbridge)_v and B=C Plinear, P3/P5, H=18P3+16P5, and native 24 clock. Exclude constant spectator (B annihilates it), restrict to 49 nonconstant vertex directions; other cochain and history dark spectators omitted. Introduce independent opposite-charge complex fields x,y with equal fixed norm sqrt(rho), conjugate clock windings n=9,-9. New neutral two-sign model, not derived particle-antiparticle sector of NOV7. Their square has charge +2,-2,0 components u=(Bx)^2, v=(By)^2, w=2(Bx)(By), respectively. Binomial coefficient 2 is algebraic. Assume all channels have the same stripped unit oscillator gain and bare contact 1/4 as the unweighted native portal. Neutral oscillator copy new; charged gains, physical time and local gauge dressing not derived. Completing the square in each hidden oscillator (quadratic H+clock, coupling -Re b^*h) gives exact A=P[1/4 I - (1/2) H_clock^(-1)]P^*, neutral A0 similarly with H. Both PSD. Static Gauss proxy: d=|x|^2-|y|^2, sum d=0, E_G=min ||e||^2/2 subject to K^(1/2)e=d = d^T K^+ d/2. K as divergence Gram and unit electric energy new hypotheses, not native compact v61 Wilson action; B is nonlocal, no local gauge completion supplied. No physical charge normalization inferred. In normalized coordinates ||x||=||y||=1, density rho, excess energy per rho^2:
F=[x^*(K-2I)x+y^*(K-2I)y]/(2rho)+u^*Au+v^*Av+w^*A0w+E_G.
Common clock-one kinetic constant subtracted. Every term nonnegative on active space (conditional on prior lowest-eigenvalue proof). Known complex A4 character dark line with x=y realizes zero, so other branches not global minima. Exact common A4, not assumed A5: twelve signed cyclic rotations permute all original coordinate sets; harmonic-moment whitening equivariant for orthogonal representation, so K,B,P,density Gram and F intertwine. Energy degeneracy on symmetry orbit exact given definitions; orbit cardinalities measured numerically modulo phases.

Constructive results: 240 multistart minimizations on lowest five complex directions, controls omit neutral portal or Gauss proxy. Full model groups 5,43,32 starts, two positive-energy orientational minima with split source singulars. Continue to all 49 active vertex modes at rho=.01,.1,1. Analytic directional Hessian checked against FD and symmetry; remove two radial and two phase directions. Nine positive numerical quotient Hessians. At rho=.1 branch 1 source singulars/rho=(.1334544833,.1332934602,.1331810533), orbit 4, normalized energy excess .0005332919803227375, minH .05630766833286835. Branch 2=(.0005509494,.0003235645,.0002351718), orbit 6, normalized excess .0005707064190965674, minH .05411010858756957. Both signs equal local charge numerically. Q161 source diagnostic Y(f)=L^*diag(C^T f)L' for u,v,w. Three distinct eigenvalues of Y^*Y on metastable branches; candidate rank-one projectors, NOT fermion propagator poles. Opposite species have same spectrum (orientations coincide up to phase), neutral doubles; no actual species-dependent masses. Density changes splits drastically. Exact orbit sizes, existence and Hessian signs not interval certified; residuals alone insufficient, especially tiny gaps at rho=1. Source parity leakage .042926853... prevents replacing native low quintet with ideal icosahedral fiveplet (exploratory ideal 6-axis polynomial roots do not all lift).

Reduced canonical evolution qdot=-i grad F preserves F and both norms exactly by two independent global phase symmetries, with an independent time parameter and instantaneous mediator. An exact strict constrained minimum modulo phases is locally Lyapunov stable via invariant energy levels. Three perturbed 40-unit DOP853 trajectories at rho=1, max norm drift 5.78e-15, energy drift 2.46e-14, projective excursion 2.09e-4. No physical time or attraction, no tested stability against other clock modes, omitted spectators, dynamical mediators or continuum. No state occupation selection. Initial exploratory full.py dimension helper shadowed variable, corrected; final certificate passed twice, exact stdout byte-identical locally. No independent CI/manager replay yet.

NEXT: manager independently reproduce and interval Newton on quotient branches 1/2 at rho=.1 using analytic Hessian below. Add all 24 clock sidebands, dynamical neutral mediator and compact conserved local electric field instead of instantaneous K proxy. Derive occupation/trapping from original dynamics without prescribed density or basin; measure barrier and lifetimes. Derive actual Q96 chiral species coupling only with common charge-normalized action. Physical EM and hidden-transfer gaps remain open. No notification-qualified discovery.

REPRODUCE:
git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py
OPENBLAS_NUM_THREADS=1 python -u certificate.py nov7.py
Python NumPy SciPy mpmath. Source path:
research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py.
Private exact replay separately saved. Local executed stdout:
source 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 clock n and squared charge-two cost 9 0.01022872513785791 active [2.         2.         2.         2.         2.         2.38085331]
native source odd dipole leakage 0.04292685302135622
controls neutral,Gauss 1 1 energy, count, residual, min quotient Hessian [(1.0693846160946469e-15, 5, 7.883248916422765e-10, 0.048510924596897334), (0.0007520725857411487, 43, 2.6959415930799566e-10, 0.05582275572644756), (0.0009298167901293736, 32, 5.611137815425032e-10, 0.053729212977621565)]
controls neutral,Gauss 1 0 energy, count, residual, min quotient Hessian [(1.06817042748105e-15, 9, 3.674489680288806e-10, 0.048510924627741626), (0.00075207258574115, 42, 5.407123318003393e-10, 0.04363635408085194), (0.0009298167901293726, 29, 4.163142959377796e-10, 0.05220932763753607)]
controls neutral,Gauss 0 1 energy, count, residual, min quotient Hessian [(1.0702522720591401e-15, 15, 4.0453635743538053e-10, 0.0485109238877854), (0.00025070274112633066, 33, 3.2117593399835284e-10, 0.04463907687786758), (0.00030995360589623414, 19, 2.765006732876525e-10, 0.053448947676197865), (0.0038291915177827225, 13, 8.785152660153519e-11, 0.006881975071652245)]
rho,branch 0.01 0 E excess/rho^2 1.068039630677571e-13 res 1.157348387945402e-09 minH 0.04849595599983655 high fraction 3.105932671044841e-31 orbit 1 spread 3.615435294570011e-18 projector residual 8.451679172292274e-16 squared gaps [5.664758245815804e-11, 4.2978533926207874e-11, 5.314473860984492e-11] diagnostics ([array([0.1427277435, 0.1427277433, 0.142727743 ]), array([0.1427277434, 0.1427277433, 0.142727743 ]), array([0.2854554867, 0.2854554864, 0.2854554863])], np.float64(1.5846015107814594e-09), np.float64(1.0000000000000002), np.float64(2.219361355589375e-09))
rho,branch 0.01 1 E excess/rho^2 0.0007225340617098793 res 2.0187068163272e-07 minH 0.055900638236805744 high fraction 7.445594909561575e-07 orbit 4 spread 2.541382902732092e-13 projector residual 9.454607782935326e-16 squared gaps [3.4274535158852065e-05, 3.4274538020857837e-05, 0.00013709814635944062] diagnostics ([array([0.1335996951, 0.1332219989, 0.1330932998]), array([0.1335996951, 0.1332219989, 0.1330932998]), array([0.2671993902, 0.2664439978, 0.2661865997])], np.float64(3.004343885621265e-10), np.float64(0.9999999999999998), np.float64(3.923235340407487e-12))
rho,branch 0.01 2 E excess/rho^2 0.0008748142475441121 res 1.0692013543740709e-07 minH 0.053807095497106903 high fraction 1.3572922521490689e-06 orbit 6 spread 1.1441969333808588e-12 projector residual 9.080244084107956e-16 squared gaps [1.7680900787119142e-07, 1.7680899851034412e-07, 7.072360127631268e-07] diagnostics ([array([0.00082709  , 0.0005311941, 0.0003245893]), array([0.00082709  , 0.0005311941, 0.0003245893]), array([0.0016541799, 0.0010623883, 0.0006491786])], np.float64(1.0216693890980802e-10), np.float64(0.9999999999999999), np.float64(0.9999999999999999))
rho,branch 0.1 0 E excess/rho^2 1.0684218235217789e-14 res 1.157481080969077e-09 minH 0.04836430206711118 high fraction 3.105932671044841e-31 orbit 1 spread 3.6145639919777975e-18 projector residual 8.451679172292274e-16 squared gaps [5.664758245815804e-11, 4.2978533926207874e-11, 5.314473860984492e-11] diagnostics ([array([0.1427277435, 0.1427277433, 0.142727743 ]), array([0.1427277434, 0.1427277433, 0.142727743 ]), array([0.2854554867, 0.2854554864, 0.2854554863])], np.float64(1.5846015107814594e-09), np.float64(1.0000000000000002), np.float64(2.219361355589375e-09))
rho,branch 0.1 1 E excess/rho^2 0.0005332919803227375 res 6.823781488617803e-09 minH 0.05630766833286835 high fraction 4.078942435473199e-05 orbit 4 spread 2.5392773821131254e-14 projector residual 8.708317136927302e-16 squared gaps [2.995357761399406e-05, 2.9953578256768087e-05, 0.00011981431174151735] diagnostics ([array([0.1334544833, 0.1332934602, 0.1331810533]), array([0.1334544833, 0.1332934602, 0.1331810533]), array([0.2669089665, 0.2665869204, 0.2663621066])], np.float64(1.0082368153161491e-10), np.float64(0.9999999999999997), np.float64(2.7982170558956855e-12))
rho,branch 0.1 2 E excess/rho^2 0.0005707064190965674 res 6.176475995434146e-09 minH 0.05411010858756957 high fraction 5.783716050514083e-05 orbit 6 spread 1.1451874604856416e-13 projector residual 1.2669405914031222e-15 squared gaps [4.938817679580117e-08, 4.9388181638573335e-08, 1.9755271686880828e-07] diagnostics ([array([0.0005509494, 0.0003235645, 0.0002351718]), array([0.0005509494, 0.0003235645, 0.0002351718]), array([0.0011018989, 0.0006471289, 0.0004703436])], np.float64(1.4152211331868714e-10), np.float64(0.9999999999999998), np.float64(0.9999999999999998))
rho,branch 1.0 0 E excess/rho^2 1.072243751963858e-15 res 1.157494390904918e-09 minH 0.04717572109933787 high fraction 3.105932671044841e-31 orbit 1 spread 3.6144768617183e-18 projector residual 8.451679172292274e-16 squared gaps [5.664758245815804e-11, 4.2978533926207874e-11, 5.314473860984492e-11] diagnostics ([array([0.1427277435, 0.1427277433, 0.142727743 ]), array([0.1427277434, 0.1427277433, 0.142727743 ]), array([0.2854554867, 0.2854554864, 0.2854554863])], np.float64(1.5846015107814594e-09), np.float64(1.0000000000000002), np.float64(2.219361355589375e-09))
Hamiltonian branch 0 norm drift 3.3306690738754696e-15 energy drift 2.3862434058357597e-14 max projective excursion 0.0002084973120025015
rho,branch 1.0 1 E excess/rho^2 0.00014677734274448786 res 1.7285898332746583e-09 minH 0.055683098015758783 high fraction 0.0003102103962508792 orbit 4 spread 2.5350544146512943e-15 projector residual 4.940626621847392e-16 squared gaps [5.3702276591252596e-06, 5.37022738723858e-06, 2.14809100927138e-05] diagnostics ([array([0.133402528 , 0.1333823986, 0.1333620746]), array([0.133402528 , 0.1333823986, 0.1333620746]), array([0.266805056 , 0.2667647971, 0.2667241492])], np.float64(9.541060043783002e-12), np.float64(1.0), np.float64(1.2545704564935253e-11))
Hamiltonian branch 1 norm drift 5.773159728050814e-15 energy drift 2.4571463570419172e-14 max projective excursion 0.00020067571814036191
rho,branch 1.0 2 E excess/rho^2 0.00012741434042158305 res 6.390967953556898e-10 minH 0.053080222143217934 high fraction 0.00028844567549759874 orbit 6 spread 1.1461805896756383e-14 projector residual 1.093904436269677e-15 squared gaps [5.621261437959047e-10, 5.62126149829504e-10, 2.248504587227415e-09] diagnostics ([array([1.2654358424e-04, 6.5533187464e-05, 6.1093964640e-05]), array([1.2654357926e-04, 6.5533185084e-05, 6.1093962037e-05]), array([0.0002530872, 0.0001310664, 0.0001221879])], np.float64(6.114571422249344e-12), np.float64(0.9999999999999999), np.float64(0.9999999999999999))
Hamiltonian branch 2 norm drift 4.440892098500626e-15 energy drift 2.0992647724316083e-14 max projective excursion 0.0002006156329524145
ALL ASSERTIONS PASSED
"""
import numpy as np, hashlib, sys
from pathlib import Path
from itertools import product
from scipy.linalg import eigh, null_space
from scipy.optimize import minimize
from scipy.integrate import solve_ivp
p=Path(sys.argv[1]);raw=p.read_bytes();sha=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest();assert sha=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
s={};exec('\n'.join(l for l in raw.decode().split('# For any 50-component complex vertex scalar')[0].splitlines() if not l.startswith(('Delta=','eta='))),s)
assert 'Delta' not in s and 'eta' not in s
ids=np.concatenate([np.arange(g['offset'],g['offset']+g['V']) for g in s['geom'].values()]);K=(s['D']@s['D']+s['Cbridge'])[np.ix_(ids,ids)];ev,U=eigh(K);assert abs(ev[0])<1e-12 and np.max(abs(ev[1:6]-2))<1e-12
B0=s['C']@s['Plinear'];assert np.linalg.norm(B0@U[:,0])<1e-12
P=np.column_stack([eigh(s[p])[1][:,-4:] for p in ('P3','P5')]);H=np.array([18]*4+[16]*4);L=s['whiten'](s['points']);Lp=s['whiten'](np.where(abs(s['points'])>1.1,np.sign(s['points'])*(1-s['phi']),s['points']))
Ki=(U[:,1:]/ev[1:])@U[:,1:].T;N=s['N'];r=s['r'];theta=s['theta'];n=np.argmin(1-np.cos(theta-2*np.pi*np.arange(N)/N));d=2*np.pi*n/N-theta;c2=2*r*r*(1-np.cos(2*d));A=P@np.diag(.25-.5/(H+c2))@P.T;A0=P@np.diag(.25-.5/H)@P.T
print('source',sha,'clock n and squared charge-two cost',n,c2,'active',ev[1:7]);print('native source odd dipole leakage',np.linalg.norm(s['Iico'][:,:3].T@s['Plinear']@U[:,1:6]))
np.set_printoptions(precision=10)
pack=lambda x:np.r_[x.real.ravel(),x.imag.ravel()]
def setup(dim,density):
 global V,B,a,ix,kin,rho
 a=dim;V=U[:,1:a+1];B=B0@V;kin=ev[1:a+1]-2;rho=density
 ix=[np.r_[np.arange(a),np.arange(2*a,3*a)],np.r_[np.arange(a,2*a),np.arange(3*a,4*a)]]
def unpack(q):return q[:2*a].reshape(2,a)+1j*q[2*a:].reshape(2,a)
def fg(q,neutral=1,gauss=1):
 z=unpack(q);x,y=z;f=B@x;g=B@y;u=f*f;v=g*g;w=2*f*g;X=V@x;Y=V@y;d=abs(X)**2-abs(Y)**2;b=Ki@d
 E=np.vdot(u,A@u).real+np.vdot(v,A@v).real+neutral*np.vdot(w,A0@w).real+gauss*d@b/2+np.sum(kin*abs(z)**2)/(2*rho)
 gx=4*B.T@(f.conj()*(A@u))+neutral*4*B.T@(g.conj()*(A0@w))+gauss*2*V.T@(b*X)+kin*x/rho
 gy=4*B.T@(g.conj()*(A@v))+neutral*4*B.T@(f.conj()*(A0@w))-gauss*2*V.T@(b*Y)+kin*y/rho
 return E,pack(np.array([gx,gy]))
def hv(q,t,neutral=1,gauss=1):
 x,y=unpack(q);dx,dy=unpack(t);f,g=B@x,B@y;df,dg=B@dx,B@dy;X,Y=V@x,V@y;dX,dY=V@dx,V@dy;w=2*f*g;dw=2*(df*g+f*dg);b=Ki@(abs(X)**2-abs(Y)**2);db=2*Ki@np.real(X.conj()*dX-Y.conj()*dY)
 gx=4*B.T@(df.conj()*(A@(f*f))+f.conj()*(A@(2*f*df)))+neutral*4*B.T@(dg.conj()*(A0@w)+g.conj()*(A0@dw))+gauss*2*V.T@(db*X+b*dX)+kin*dx/rho
 gy=4*B.T@(dg.conj()*(A@(g*g))+g.conj()*(A@(2*g*dg)))+neutral*4*B.T@(df.conj()*(A0@w)+f.conj()*(A0@dw))-gauss*2*V.T@(db*Y+b*dY)+kin*dy/rho
 return pack(np.array([gx,gy]))
def norm(q):
 q=q.copy()
 for i in ix:q[i]/=np.linalg.norm(q[i])
 return q
def obj(t,n,g):
 q=norm(t);E,j=fg(q,n,g)
 for i in ix:j[i]=(j[i]-q[i]*(q[i]@j[i]))/np.linalg.norm(t[i])
 return E,j
def hess(q,n,g):
 J=np.column_stack([hv(q,v,n,g) for v in np.eye(len(q))]);assert np.linalg.norm(J-J.T)<1e-9;J=(J+J.T)/2;j=fg(q,n,g)[1];con=[]
 for i in ix:
  t=np.zeros(len(q));t[i]=q[i];con.append(t);J[i,i]-=q[i]@j[i]
  t=np.zeros(len(q));t[i]=pack(1j*unpack(q))[i];con.append(t)
 T=null_space(np.array(con));return eigh(T.T@J@T,eigvals_only=True)
def source(f):return L.T@np.diag(s['C'].T@f)@Lp
def matrices(q):
 x,y=unpack(q);f,g=B@x,B@y;return [source(f*f),source(g*g),source(2*f*g)]
def diag(q):
 x,y=unpack(q);return [np.linalg.svd(M,compute_uv=False) for M in matrices(q)],np.linalg.norm(abs(V@x)**2-abs(V@y)**2),abs(np.vdot(x,y)),abs(x@y)
setup(5,1.);rng=np.random.default_rng(120909);q=rng.normal(size=20);v=rng.normal(size=20);eps=1e-6
assert abs((fg(q+eps*v)[0]-fg(q-eps*v)[0])/(2*eps)-fg(q)[1]@v)<1e-6
assert np.linalg.norm((fg(q+eps*v)[1]-fg(q-eps*v)[1])/(2*eps)-hv(q,v))<1e-7
for ne,ga in [(1,1),(1,0),(0,1)]:
 sols=[]
 for k in range(80):
  q=rng.normal(size=20);res=minimize(obj,norm(q),args=(ne,ga),jac=True,method='BFGS',options={'gtol':2e-10,'maxiter':600});q=norm(res.x);E,j=obj(q,ne,ga);sols.append((E,q,np.linalg.norm(j)))
 sols.sort(key=lambda z:z[0]);groups=[]
 for v in sols:
  if not groups or abs(v[0]-groups[-1][0][0])>1e-8:groups.append([])
  groups[-1].append(v)
 print('controls neutral,Gauss',ne,ga,'energy, count, residual, min quotient Hessian',[(float(g[0][0]),len(g),float(g[0][2]),float(hess(g[0][1],ne,ga)[0])) for g in groups]);assert max(g[0][2] for g in groups)<1e-7
 if ne and ga:seeds=[unpack(g[0][1])@V.T for g in groups]
# exact common tetrahedral rotations permute all five original coordinate sets
Rs=[]
for cy in range(3):
 for sig in product([-1,1],repeat=3):
  if np.prod(sig)!=1:continue
  perm=[]
  for g in s['geom'].values():
   pts=g['points'];rot=np.roll(pts,cy,axis=1)*sig;ii=np.argmin(np.linalg.norm(rot[:,None]-pts[None,:],axis=2),axis=1);assert np.max(np.linalg.norm(rot-pts[ii],axis=1))<1e-12;perm.extend(g['v_offset']+ii)
  R=np.eye(50)[perm];assert np.linalg.norm(R.T@K@R-K)<1e-10;Rs.append(R)
def pd(z,w):return np.linalg.norm(np.outer(z,z.conj())-np.outer(w,w.conj()))
for density in [.01,.1,1.]:
 setup(49,density)
 for i,seed in enumerate(seeds):
  q=pack(seed@V);res=minimize(obj,norm(q),args=(1,1),jac=True,method='BFGS',options={'gtol':1e-9,'maxiter':1500});q=norm(res.x);E,j=obj(q,1,1);z=unpack(q);hs=hess(q,1,1);orient=[];ener=[]
  for R in Rs:
   w=z@(V.T@R@V).T;ener.append(fg(pack(w))[0])
   if not any(sum(pd(zz,ww) for zz,ww in zip(w,t))<1e-6 for t in orient):orient.append(w)
  gaps=[];resid=0.
  for M in matrices(q):
   G=M.conj().T@M;e,W=eigh(G);Ps=[np.outer(v,v.conj()) for v in W.T];resid=max(resid,np.linalg.norm(sum(Ps)-np.eye(3)),max(np.linalg.norm(G@p-l*p) for l,p in zip(e,Ps)));gaps.append(float(np.min(np.diff(e))))
  print('rho,branch',rho,i,'E excess/rho^2',E,'res',np.linalg.norm(j),'minH',hs[0],'high fraction',np.sum(abs(z[:,5:])**2)/2,'orbit',len(orient),'spread',np.ptp(ener),'projector residual',resid,'squared gaps',gaps,'diagnostics',diag(q))
  assert np.linalg.norm(j)<1e-6 and hs[0]>0 and np.ptp(ener)<1e-9 and resid<1e-12
  if density==1.:
   pert=norm(q+1e-4*rng.normal(size=len(q))/np.sqrt(len(q)))
   # reduced canonical Hamiltonian flow; two phase symmetries imply norm conservation
   def rhs(t,x):return pack(-1j*unpack(fg(x)[1]))
   out=solve_ivp(rhs,(0,40),pert,method='DOP853',rtol=2e-10,atol=1e-12,t_eval=np.linspace(0,40,161));assert out.success
   nerr=max(abs(np.linalg.norm(t[jj])**2-1) for t in out.y.T for jj in ix);edrift=max(abs(fg(t)[0]-fg(pert)[0]) for t in out.y.T);dist=max(sum(pd(zz,ww) for zz,ww in zip(unpack(t),z)) for t in out.y.T)
   print('Hamiltonian branch',i,'norm drift',nerr,'energy drift',edrift,'max projective excursion',dist);assert nerr<1e-8 and edrift<1e-8 and dist<.01
print('ALL ASSERTIONS PASSED')
