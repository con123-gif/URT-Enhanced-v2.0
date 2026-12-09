"""
Independent audit: history-gradient Gram on exact stationary toron, finite-volume checks.
Run 20261209T094333Z. CONDITIONAL; manager reproduction requested; no gate closure.
Provenance: Claude STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00; RESEARCH_STATE 3e308e61b16e9b270f3ad036d564d14143ebaafd (opening 100 lines), AGENTS a45bff80c17a9ffcfe344ffd61366806e726226d. All seven Dec8 packages materialized and report openings read; original Q161 extracted from hidden_exchange_and_native_charge package, original Q101/Q124/Q125/v61 executed. Prior private audit 054613Z read. Sibling commits b514c2dadabd14ad3bbd78dcb2e6180508d107b2 (triangle covariance and gradient Gram), e235e04293e6632a2e37d0b91253155c22cb1a95 (stationary toron), 0aeb37606d71276b7974201b6fe32228281fdb1a (capture), manager 812b3452cb57f80070fa956ef176d55ae246ed4c (interacting transfer). Shared BOARD path returned 404; no live manager approval. Follow spectral worker request for full Fourier stability of combined extension; no duplication of triangle integral. No original files changed, no RH work. No target, fitted coefficient, determinant divisor or measured input; native source includes historical parameters and conditional results but only source geometry/operators and fixed v61 r,M used here, not frozen Delta.

Construction: on actual 444 history vertices, all 1032 eligible edges have unitary scalar transport w_R=1 and w_L from Q124 Hopf eigenline overlap. Wedge H_ch has entry i J_xy w_xy on the 720 nonzero edges. Independently form incidence B_h psi=psi_x-w_xy psi_y, L=B_h^*B_h, and compare squared masses from H_ch^2, L alone, H_ch^2+L, and zero. The incidence-only hypothesis is a separate covariant positive kinetic mechanism; the combined one is sibling's proposed extension with unit relative coefficient. Unit coefficient and identification as fermion squared mass are NOT native derivations. No mode removed; tiny negative eigenvalues (<1e-9) treated as roundoff. All 888 values retained, no compression or fit. Eigenvalue gaps reproduced: combined .28678585 and 2.72218293; incidence alone has a neutral constant zero, charged gap .805474874. Source spectrum comparison exact only up to numerical eigensolver.

Use antiperiodic temporal n^4 grid, exact toron A=D(3 pi/(2n))(0,1,1,1). Independently verify cancellation: for charges 1,1/3 the momenta shifted by q a are opposite mod reciprocal grid because 4a/3 lies on that grid. Their multiplicity times charge is equal, 6=18/3. The 2/3 shift is self-opposite. The real even symbol under simultaneous p,A inversion has odd first derivative, so all eleven uniform derivatives cancel; by translation all link derivatives vanish. Applicable to arbitrary fixed nonnegative squared masses, no hidden gain needed. This is locally flat, not curved or global minimum.
For X=gamma5 times original Wilson symbol, X^2=E I. Derive log determinant derivative from R=(X-i mu)/(E+mu^2). For Fourier link perturbation k, J=i q (F exp(iu)-B exp(-i(u+Dk))) with gamma5 absorbed; seagull W=-q^2(F exp(iu)+B exp(-iu)). Hessian of real negative log determinant per site is paired-charge trace tr(R(p+k) J R(p) J*) minus tr(R(p) W). Real action symmetrization yields X(p+k) J X(p) term and -mu^2 J term; odd imaginary terms cancel in real paired Fourier Hessian. Use matrix products then all-mass scalar sums; project out exact Ward g=1-exp(-iDk). Schur lift C=diag(g/(iDk))D, limit 1 at zero arguments. Schur complements only reported at three tested modes. Positive auxiliary blocks there. In direct uniform check differentiate scalar -2 sum log(E+m) for physical coframe direction D[:,1], and independently use symmetric log1p differences. This checks normalization directly without dividing charge count. Finite toron curvature is not physical photon mass: thermodynamic translation of momentum grid to Haar integral eliminates all flat toron dependence for gapped continuous integrand. Finite n residual is not subtraction-free pole determination.

Executed results (NumPy/SciPy local; source certificates printed original PASS; not independent CI):
Q161 SHA256 fccc08219b0780a0b2185b440224e19c3faab819a247b9047c667b039f386366
wedge gaps [-2.05263055e-13 -2.20664863e-13] max [402.13002067 393.7993854 ]
incidence gaps [-8.68384645e-15  8.05474874e-01] max [10.14263977  9.63737106]
combined gaps [0.28678585 2.72218293] max [408.13002067 399.31695905]
N 4 combined gradient 1.5054609885810798e-13
ward 1.799991539760316e-15
wedge modes 9 min 0.11338360771773637 negative 0 zeros 0
incidence modes 9 min 0.006524175883086509 negative 0 zeros 0
combined modes 9 min 0.0002758664347831674 negative 0 zeros 0
zero modes 9 min 0.5135348593883293 negative 0 zeros 0
(0, 0, 0, 0) Kyy and auxiliary min [[89.45082915734287, 44.27295367458699], [77.44911310173191, 45.4493909993305], [15.636157581089442, 9.480349966834224], [392.74526358033904, 192.602426546208]]
(1, 0, 0, 0) Kyy and auxiliary min [[114.50243023960593, 44.30301562249041], [93.56978156848606, 45.45402962665897], [18.596602827401625, 9.480896176648022], [504.2127019290924, 192.73849010603686]]
(0, 1, 0, 0) Kyy and auxiliary min [[229.85015498945495, 51.56622861781813], [187.2098845611024, 51.748412325801134], [37.100668694450775, 10.731658314442516], [1012.5251069014671, 224.67969414188735]]
Zt [12.52580054  8.06033423  1.48022262 55.73371917] Zs [ 70.19966292  54.88038573  10.73225556 309.88992166] ratio [5.6044053  6.80869852 7.25043341 5.56018737]
N 6 combined gradient 5.188639783158912e-13 (subsequent nonuniform blocks interrupted)
uniform N 4 curv [371.9853586895884, 291.08943631899007, 56.75845920594008, 1642.9941800075514] FD [371.98541996232757, 291.0895407581995, 56.75849016085253, 1642.9944058698666] max abs diff 0.0002258623151192296
uniform N 6 curv [71.24603243846249, 23.197840181545445, 3.3973842872721614, 321.51178486336653] FD [71.24605983077065, 23.19788614676381, 3.3973979256865974, 321.5118860866746] max abs diff 0.00010122330809281266
uniform N 8 curv [13.957460163407124, 2.0124102457107687, 0.22672618150179435, 63.19502283282047] FD [13.957518354179715, 2.0125085745256173, 0.22675525651327644, 63.19523798303827] max abs diff 0.00021515021779805465

Interpretation: all 91 sampled physical directions per candidate positive at n=4 (11 zero-momentum + eight 10-dimensional blocks), not all 256 blocks. Combined suppresses response substantially relative to same-unit wedge and incidence separately but anisotropy worsens in this finite diagnostic. No physical alpha. Direct coframe curvature falls strongly with volume; fixed local toron should not be called physical confinement. Full 256-block attempts timed out twice; reduced nine-block calculation completed, n6 follow-on timed out after gradient. No tolerance relaxed. Uniform calculation completed all assertions. No independent CI or full archive audit. No full-stability or continuum statement. Manager/spectral handoff: verify remaining blocks using exact degeneracy compression or orbit reduction, derive relative unit history scale in native transfer and include spatially varying history modes, then calculate unit Wilson observable. No notification threshold met.

Reproduce: run this file with ROOT pointing to original checkout or extracted final_selection/charged_native, OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u CHECKPOINT.py ROOT ; --uniform executes independent direct scalar checks; --six extends momentum checks (may be slow). Code below combines two locally executed scripts by selecting entry point.
"""
import numpy as np,runpy,sys,hashlib
from pathlib import Path
from itertools import product
from scipy.linalg import null_space
root=Path(sys.argv[1]);src=root/'research_archive/2026-11-17_q161_thermodynamic_photon/Q161_THERMODYNAMIC_PHOTON_NATIVE_CERT.py';print('Q161 SHA256',hashlib.sha256(src.read_bytes()).hexdigest(),flush=True)
d=runpy.run_path(str(root/'research_archive/2026-11-15_q125_native_hidden_charged_join/Q125_NATIVE_WEDGE_CHARGED_COUPLING.py'))
v=d['v61'];S=np.asarray(d['S']);axis=np.asarray(d['axis']);u=np.linalg.eigh(S)[1][:,:,1];H0=np.zeros((2,444,444),complex);L=H0.copy()
for i,j,_ in d['links']:
 a,b=d['jfield'][i,j];c=float(a)+np.sqrt(5)*float(b);z=np.vdot(u[i],(np.eye(2)+S[i]@S[j])@u[j])/np.sqrt(2*(1+axis[i]@axis[j]));assert abs(abs(z)-1)<1e-10
 for t,w in enumerate([1,z]):
  H0[t,i,j]=1j*c*w;H0[t,j,i]=H0[t,i,j].conj();L[t,i,i]+=1;L[t,j,j]+=1;L[t,i,j]-=w;L[t,j,i]-=w.conjugate()
mm=[];labels=['wedge','incidence','combined','zero']
for label,mat in zip(labels,[H0@H0,L,H0@H0+L]):
 ev=np.linalg.eigvalsh(mat);print(label,'gaps',ev[:,0],'max',ev[:,-1],flush=True);assert ev.min()>-1e-9;mm.append(np.maximum(ev.flatten(),0))
mm.append(np.zeros(888));mm=np.array(mm);D=np.array(v.DIRECTIONS);g,g5=v.gamma_matrices();r=float(v.R_EXACT);M=float(v.M_EXACT);I=np.eye(4);F=g5@np.array([(g[j+1]-r*I)/2 if j<3 else (g[0]-I)/16 for j in range(11)]);B=g5@np.array([(-g[j+1]-r*I)/2 if j<3 else (-g[0]-I)/16 for j in range(11)])
def calc(N,modes):
 grid=np.array(list(product(range(N),repeat=4)));p=2*np.pi*grid/N;p[:,0]+=np.pi/N;A=D@(3*np.pi/(2*N)*np.array([0,1,1,1]));P=len(p);blocks=[];grad=np.zeros(11)
 for q,c in [(1,6),(2/3,18),(1/3,18)]:
  ep=np.exp(1j*(p@D.T+q*A));X=(3*r+1-M)*g5+np.einsum('pj,jab->pab',ep,F)+np.einsum('pj,jab->pab',ep.conj(),B);E=np.einsum('pab,pba->p',X,X).real/4;assert E.min()>0 and np.max(abs(X@X-E[:,None,None]*I))<1e-11
  Y=1j*q*(ep[:,:,None,None]*F-ep.conj()[:,:,None,None]*B);W=-q*q*(ep[:,:,None,None]*F+ep.conj()[:,:,None,None]*B);G=1/(E[None,:,None]+mm[:,None,:]);w=G.sum(2);contact=-c*(w@np.einsum('pab,pjba->pj',X,W).real)/P;grad+=-c*(w[2]@np.einsum('pab,pjba->pj',X,Y).real)/P;blocks.append((q,c,ep,X,G,contact))
 print('N',N,'combined gradient',np.linalg.norm(grad),flush=True);assert np.linalg.norm(grad)<1e-9
 stats=[[] for _ in mm];ward=0.;out={}
 for mode in modes:
  k=2*np.pi*np.array(mode)/N;dk=D@k;idx=np.ravel_multi_index((grid+mode).T%N,(N,)*4);H=np.zeros((len(mm),11,11),complex)
  for q,c,ep,X,G,contact in blocks:
   J=1j*q*(ep[:,:,None,None]*F-ep[idx].conj()[:,:,None,None]*B);T=X[idx,None]@J@X[:,None];JJ=J.reshape(P,11,16);TT=T.reshape(P,11,16);z=G*G[:,idx,:];a=z.sum(2);b=(z*mm[:,None,:]).sum(2);H+=c*np.array([(TT.transpose(1,0,2)*aa[None,:,None]).reshape(11,-1)@JJ.transpose(1,0,2).reshape(11,-1).conj().T-(JJ.transpose(1,0,2)*bb[None,:,None]).reshape(11,-1)@JJ.transpose(1,0,2).reshape(11,-1).conj().T for aa,bb in zip(a,b)])/P;H[:,np.arange(11),np.arange(11)]+=contact
  H=(H+H.conj().transpose(0,2,1))/2;gg=1-np.exp(-1j*dk);Q=np.eye(11) if not any(mode) else null_space(gg.conj()[None,:])
  if any(mode):ward=max(ward,max(np.linalg.norm(h@gg)/(max(1,np.linalg.norm(h))*np.linalg.norm(gg)) for h in H))
  for j,h in enumerate(H):stats[j].append(np.linalg.eigvalsh(Q.conj().T@h@Q))
  if tuple(mode) in [(0,0,0,0),(1,0,0,0),(0,1,0,0)]:
   f=np.ones(11,complex);nz=abs(dk)>1e-12;f[nz]=gg[nz]/(1j*dk[nz]);C=f[:,None]*D;U=null_space(C.conj().T);res=[]
   for h in H:
    hh=U.conj().T@h@U;cross=U.conj().T@h@C;K=C.conj().T@h@C-cross.conj().T@np.linalg.solve(hh,cross);res.append((float(K[2,2].real),float(np.linalg.eigvalsh(hh).min())))
   out[tuple(mode)]=np.array(res)
 assert ward<1e-10,ward;print('ward',ward,flush=True)
 for lab,st in zip(labels,stats):
  av=np.concatenate(st);print(lab,'modes',len(st),'min',av.min(),'negative',sum(av< -1e-8),'zeros',sum(abs(av)<=1e-8),flush=True)
 for mode,vals in out.items():print(mode,'Kyy and auxiliary min',vals.tolist(),flush=True)
 z=(out[(1,0,0,0)][:,0]-out[(0,0,0,0)][:,0])/(4*np.sin(np.pi/N)**2);s=(out[(0,1,0,0)][:,0]-out[(0,0,0,0)][:,0])/(4*np.sin(np.pi/N)**2);print('Zt',z,'Zs',s,'ratio',s/z,flush=True)
def uniform(N):
 p=2*np.pi*np.array(list(product(range(N),repeat=4)))/N;p[:,0]+=np.pi/N;A=D@(3*np.pi/(2*N)*np.array([0,1,1,1]));b=D[:,1];cur=np.zeros(4);fd=np.zeros(4);eps=1e-4
 for q,c in [(1,6),(2/3,18),(1/3,18)]:
  for pp in np.array_split(p,max(1,len(p)//256)):
   ep=np.exp(1j*(pp@D.T+q*A));X=(3*r+1-M)*g5+np.einsum('pj,jab->pab',ep,F)+np.einsum('pj,jab->pab',ep.conj(),B);Y=np.einsum('pj,jab->pab',1j*q*b*ep,F)-np.einsum('pj,jab->pab',1j*q*b*ep.conj(),B);W=-np.einsum('pj,jab->pab',q*q*b*b*ep,F)-np.einsum('pj,jab->pab',q*q*b*b*ep.conj(),B)
   E=np.einsum('pab,pba->p',X,X).real/4;E1=np.einsum('pab,pba->p',X,Y).real/2;E2=(np.einsum('pab,pba->p',Y,Y)+np.einsum('pab,pba->p',X,W)).real/2
   G=1/(E[None,:,None]+mm[:,None,:]);cur+=-2*c*np.sum(G*E2[None,:,None]-G**2*E1[None,:,None]**2,axis=(1,2))/len(p)
   vals=[]
   for sign in [-1,1]:
    e=ep*np.exp(sign*1j*q*b*eps);xx=(3*r+1-M)*g5+np.einsum('pj,jab->pab',e,F)+np.einsum('pj,jab->pab',e.conj(),B);vals.append(np.einsum('pab,pba->p',xx,xx).real/4-E)
   fd+=-2*c*np.sum(np.log1p(G*vals[0][None,:,None])+np.log1p(G*vals[1][None,:,None]),axis=(1,2))/len(p)/eps**2
 print('uniform N',N,'curv',cur.tolist(),'FD',fd.tolist(),'max abs diff',max(abs(cur-fd)),flush=True);assert max(abs(cur-fd))<.002
if '--uniform' in sys.argv:
 for N in (4,6,8):uniform(N)
else:
 calc(4,[(0,0,0,0),(1,0,0,0),(0,1,0,0),(0,2,2,2),(2,2,2,2),(0,1,1,1),(0,1,2,3),(1,1,1,1),(2,0,0,0)])
 if '--six' in sys.argv:calc(6,[(0,0,0,0),(1,0,0,0),(0,1,0,0),(0,3,3,3),(3,3,3,3),(0,1,1,1)])
