#!/usr/bin/env python3
"""Conditional coherent clock completion, source_interactions 20261209T071657Z.
Manager replay requested. No physical gate closure.
Run OPENBLAS_NUM_THREADS=1 python -u certificate.py ROOT.
ROOT is original newtons-cathedral checkout; dependencies numpy scipy sympy networkx.
Reconstructs original Q101/Q124/Q125 prefixes as in predecessor b0dc341934e4334b02d64223223d7c1fe7c40.
No measured values, Delta, fitted parameters or arbitrary determinant divisor.
"""
import base64
exec(base64.b64decode("aW1wb3J0IHN5cyxwYXRobGliLG51bXB5IGFzIG5wLG5ldHdvcmt4IGFzIG54LGhhc2hsaWIsbWF0aApmcm9tIGNvbGxlY3Rpb25zIGltcG9ydCBDb3VudGVyCmZyb20gbWF0aCBpbXBvcnQgbGNtCmZyb20gZnJhY3Rpb25zIGltcG9ydCBGcmFjdGlvbgpmcm9tIHNjaXB5LmxpbmFsZyBpbXBvcnQgZWlnaApyb290PXBhdGhsaWIuUGF0aChzeXMuYXJndlsxXSkucmVzb2x2ZSgpOyBhcmNoaXZlPXJvb3QvJ3Jlc2VhcmNoX2FyY2hpdmUnCnA9YXJjaGl2ZS8nMjAyNi0xMS0xNV9xMTI1X25hdGl2ZV9oaWRkZW5fY2hhcmdlZF9qb2luL1ExMjVfTkFUSVZFX1dFREdFX0NIQVJHRURfQ09VUExJTkcucHknCnAxMDE9YXJjaGl2ZS8nMjAyNi0xMS0xNF9xMTAxX21vdmluZ19hcmYvTU9WSU5HX0FSRl9ERVJJVkFUSU9OLnB5JwpwMTI0PWFyY2hpdmUvJzIwMjYtMTEtMTRfcTEyNF9jaGFyZ2VkX2JhcnJpZXJfZXh0ZW5zaW9uL1ExMjRfTkFUSVZFX0NIQVJHRURfQkFSUklFUi5weScKZm9yIHNyYyBpbiBbcCxwMTAxLHAxMjRdOnByaW50KHNyYy5uYW1lLGhhc2hsaWIuc2hhMjU2KHNyYy5yZWFkX2J5dGVzKCkpLmhleGRpZ2VzdCgpKQpzPXAxMDEucmVhZF90ZXh0KCk7b2xkPXt9O2V4ZWMocy5zcGxpdCgnIyBFeGFjdCBlbnVtZXJhdGlvbjonKVswXSxvbGQpCmV4ZWMoc1tzLmluZGV4KCcjIEV4YWN0IG5hdGl2ZSBoaWRkZW4gZmFjZSBnZW9tZXRyeS4nKTpzLmluZGV4KCcjIEFsbC1maXZlIGdlb21ldHJ5OicpXSxvbGQpCmV4ZWMoc1tzLmluZGV4KCcjIEV4YWN0IElpY28gSWljb15UJyk6cy5pbmRleCgnUGw9c3Auc2ltcGxpZnkoUDN2K1A1diknKStsZW4oJ1BsPXNwLnNpbXBsaWZ5KFAzditQNXYpJyldLG9sZCkKY2hhcmdlPXt9O2V4ZWMocDEyNC5yZWFkX3RleHQoKS5zcGxpdCgnVz13b3Jkc0B4eXonKVswXSxjaGFyZ2UpCnJhdz1wLnJlYWRfdGV4dCgpO2Q9eydvbGQnOm9sZCwnY2hhcmdlJzpjaGFyZ2UsJ21hdGgnOm1hdGgsJ25wJzpucCwnc3AnOm9sZFsnc3AnXSwnbGNtJzpsY20sJ0NvdW50ZXInOkNvdW50ZXIsJ0ZyYWN0aW9uJzpGcmFjdGlvbn07ZXhlYyhyYXdbcmF3LmluZGV4KCdWPW9sZFsidiJdJyk6cmF3LmluZGV4KCcjIFExMjQgVTk2IGxpbmtzJyldLGQpCm49bGVuKGRbJ21hc2tzJ10pO2Fzc2VydCBuPT00NDQKbWFza3M9bnAuYXJyYXkoZFsnbWFza3MnXSk7IGFzc2VydCBsZW4oZFsnbGlua3MnXSk9PTEwMzIKYXhpcz1ucC5hc2FycmF5KGNoYXJnZVsnV2NvZWYnXSxmbG9hdCk7YXhpcz1heGlzWzosOiwwXStmbG9hdChjaGFyZ2VbJ3BoaSddKSpheGlzWzosOiwxXTtheGlzPWF4aXNbbWFza3NdO2F4aXMvPW5wLmxpbmFsZy5ub3JtKGF4aXMsYXhpcz0xKVs6LE5vbmVdCnNpZ21hPW5wLmFzYXJyYXkoW1tbMCwxXSxbMSwwXV0sW1swLC0xal0sWzFqLDBdXSxbWzEsMF0sWzAsLTFdXV0pO1M9bnAuZWluc3VtKCd4aSxpamstPnhqaycsYXhpcyxzaWdtYSk7dT1ucC5saW5hbGcuZWlnaChTKVsxXVs6LDosMV0KaWR4PW5wLmFycmF5KFsoaSxqKSBmb3IgaSxqLGIgaW4gZFsnbGlua3MnXV0pO2ksaj1pZHguVApKPW5wLmFycmF5KFtmbG9hdChhKSttYXRoLnNxcnQoNSkqZmxvYXQoYikgZm9yIGEsYiBpbiBkWydqZmllbGQnXS52YWx1ZXMoKV0pO2Fzc2VydCBsaXN0KGRbJ2pmaWVsZCddKT09bGlzdChtYXAodHVwbGUsaWR4KSkKVT1ucC5laW5zdW0oJ2lqLGlqLT5pJyx1W2ldLmNvbmooKSx1W2pdKSpucC5zcXJ0KDIvKDErbnAuZWluc3VtKCdpaixpai0+aScsYXhpc1tpXSxheGlzW2pdKSkpCmFzc2VydCBucC5tYXgoYWJzKGFicyhVKS0xKSk8MWUtMTIKSHM9W10KZm9yIHogaW4gW25wLm9uZXMobGVuKGkpKSxVXToKIEg9bnAuemVyb3MoKG4sbiksY29tcGxleCk7SFtpLGpdPTFqKkoqejtIW2osaV09SFtpLGpdLmNvbmooKTtIcy5hcHBlbmQoSCkKRzA9bnguR3JhcGgoKTtHMC5hZGRfbm9kZXNfZnJvbShyYW5nZShuKSk7RzAuYWRkX2VkZ2VzX2Zyb20oKGludCh4KSxpbnQoeSkpIGZvciB4LHksdyBpbiB6aXAoaSxqLEopIGlmIGFicyh3KT4xZS0xMikKY29tcG9uZW50cz1saXN0KG1hcChsYW1iZGEgYzpucC5hcnJheShzb3J0ZWQoYykpLG54LmNvbm5lY3RlZF9jb21wb25lbnRzKEcwKSkpCmZhPW5wLmFycmF5KGRbJ2ZhJ10sZmxvYXQpO2ZiPW5wLmFycmF5KGRbJ2ZiJ10sZmxvYXQpCmY9KGZhK25wLnNxcnQoNSkqZmIpL2RbJ0QnXSoqMgpoMz1mQG5wLmFycmF5KG9sZFsnUDMnXSxmbG9hdCk7aDU9ZkBucC5hcnJheShvbGRbJ1A1J10sZmxvYXQpCmFzc2VydCBucC5saW5hbGcubm9ybShmLShucC5hcnJheShjaGFyZ2VbJ3dvcmRzJ10pW21hc2tzXUBucC5hcnJheShvbGRbJ1BsJ10sZmxvYXQpQG5wLmFycmF5KG9sZFsnQyddLGZsb2F0KS5UKSoqMik8MWUtMTAKcHJpbnQoJ2NvbXBvbmVudHMnLENvdW50ZXIobWFwKGxlbixjb21wb25lbnRzKSksICdudWxsaXRpZXMnLFtzdW0oYWJzKGVpZ2goSCxlaWd2YWxzX29ubHk9VHJ1ZSkpPDFlLTgpIGZvciBIIGluIEhzXSk7cHJpbnQoJ3NvdXJjZSBzcXVhcmVkIG5vcm1zIFAzIFA1JyxucC51bmlxdWUobnAucm91bmQobnAuc3VtKGgzKmgzLGF4aXM9MSksMTApLHJldHVybl9jb3VudHM9VHJ1ZSksbnAudW5pcXVlKG5wLnJvdW5kKG5wLnN1bShoNSpoNSxheGlzPTEpLDEwKSxyZXR1cm5fY291bnRzPVRydWUpKQo="))
from scipy.special import expit
from scipy.sparse import coo_matrix,vstack
from scipy.linalg import null_space
from itertools import product
import importlib.util
E=np.asarray(charge['H'])[masks]
I=np.eye(n); results={}
for beta in (0.,3.):
 p=expit(-beta*(E[j]-E[i]))/13; q=expit(beta*(E[j]-E[i]))/13
 out=np.bincount(i,p,minlength=n)+np.bincount(j,q,minlength=n); stay=1-out
 assert min(stay)>0
 e=len(i); a=np.arange(e); rr=np.r_[np.arange(n),n+a,n+e+a]; cc=np.r_[np.arange(n),i,j]; vv=np.sqrt(np.r_[stay,p,q])
 A=coo_matrix((vv,(rr,cc)),shape=(n+2*e,n)).tocsr()
 assert np.max(abs((A.T@A).toarray()-I))<1e-14
 for name,z in [('R',np.ones(e)),('L',U)]:
  H=np.zeros((n,n),complex); H[i,j]=1j*J*z; H[j,i]=H[i,j].conj(); h=H@H
  rows=np.r_[np.arange(n),n+a,n+e+a]; cols=np.r_[np.arange(n),n+e+a,n+a]; vals=np.r_[np.ones(n),z,z.conj()]
  S0=coo_matrix((vals,(rows,cols)),shape=(n+2*e,n+2*e)).tocsr(); P=(A.T@S0@A).toarray()
  assert np.max(abs(P-P.conj().T))<1e-14
  ev,V=eigh(I+h); W=(V/np.sqrt(ev))@V.conj().T
  B=vstack([A,H]).tocsr()@W; SB=np.vstack([S0@B[:n+2*e],-B[n+2*e:]])
  D=B.conj().T@SB; DD=W@(P-h)@W
  assert np.linalg.norm(B.conj().T@B-I,ord=2)<1e-11 and np.linalg.norm(D-DD,ord=2)<1e-11
  lam,X=eigh(D); assert lam[0]>-1 and lam[-1]<1
  def Sfun(x):return np.concatenate([S0@x[:n+2*e],-x[n+2*e:]],axis=0)
  def step(x):return Sfun(2*B@(B.conj().T@x)-x)
  chosen=np.array([0,n//2,n-1]); x=X[:,chosen]; y=B@x; yy=SB@x; la=lam[chosen]
  assert np.linalg.norm(step(y)-yy)<1e-11 and np.linalg.norm(step(yy)-(2*yy*la-y))<1e-11
  for sign in (-1,1):
   phase=np.exp(1j*sign*np.arccos(la)); vec=y-yy*phase; assert np.linalg.norm(step(vec)-vec*phase)<1e-10
  xx=y.copy(); mx=0.
  for t in range(33):
   mx=max(mx,np.linalg.norm(B.conj().T@xx-x*np.cos(t*np.arccos(la)))); xx=step(xx)
  assert mx<1e-9
  m2=2*(1-lam); freq=np.arccos(lam)
  print(beta,name,'phase range',freq.min(),freq.max(),'lattice mass2 range',m2.min(),m2.max(),'trace mass2',m2.sum(),'recurrence residual',mx,flush=True)
  results.setdefault(beta,[]).append((m2,freq**2,np.linalg.eigvalsh(h)))
print('ALL coin assertions passed')
vsrc=archive/'2026-10-17_original_oct08_source/canonical_sources/Cathedral/Newton_Cathedral_Full_v61.py'; p161=archive/'2026-11-17_q161_thermodynamic_photon/Q161_THERMODYNAMIC_PHOTON_NATIVE_CERT.py'
for pth in [vsrc,p161]:print(pth.name,hashlib.sha256(pth.read_bytes()).hexdigest())
spec=importlib.util.spec_from_file_location('v61',vsrc);v=importlib.util.module_from_spec(spec);sys.modules[spec.name]=v;spec.loader.exec_module(v)
D=np.array(v.DIRECTIONS,int);I4=np.eye(4,dtype=complex);gams,g5=v.gamma_matrices();r=float(v.R_EXACT);M=float(v.M_EXACT)
F=np.array([(gams[a+1]-r*I4)/2 if a<3 else (gams[0]-I4)/16 for a in range(11)])
B=np.array([(-gams[a+1]-r*I4)/2 if a<3 else (-gams[0]-I4)/16 for a in range(11)])
s=p161.read_text();pairs=[(1.,16)];exec(s[s.index('def H_original('):s.index('def K4_original(')])
for N in (8,12):
 mode=(0,1,-1,0);k=2*np.pi*np.array(mode)/N;g=1-np.exp(-1j*D@k);src=np.zeros(11,complex)
 for a in range(3,11):
  b=int(np.flatnonzero(np.all(D==np.r_[1,-1-D[a,1:]],axis=1))[0]);src[a]+=1/16;src[b]+=np.exp(-1j*D[a]@k)/16
 src=src.conj();assert abs(np.vdot(src,g))<1e-13;Q=null_space(g.conj()[None,:]); b=Q.conj().T@src
 for beta,vals in results.items():
  vals=np.array(vals)
  for idx,label in enumerate(['lattice','phase','wedge-control']):
   masses=np.maximum(0,vals[:,idx,:].ravel());weights=np.ones(888)
   HH,ward=H_original(N,N,mode,True);K=Q.conj().T@HH@Q;lo=eigh(K,eigvals_only=True)[0];assert lo>0
   val=4*np.pi/(np.dot(k,k)*np.vdot(b,np.linalg.solve(K,b)).real)
   print('grid',N,'beta',beta,label,'min Hess',lo,'Ward',ward,'inverse diagnostic',val,flush=True)
print('ALL response assertions passed')

REPORT=r"""
# Coherent clock completion of native transport-wedge residual

Conditional construction, local execution, manager replay requested. No physical gate closure.
Continuity: AGENTS.md a45bff80c17a9ffcfe344ffd61366806e726226d, Claude STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00, leading RESEARCH_STATE 3e308e61b16e9b270f3ad036d564d14143ebaafd; materialized all seven Dec8 packages and inspected report openings and Q101/Q124/Q125/Q161 source. Library search for checkpoints returned no hits; mounted prior runs 121600Z/131933Z/141659Z and immediate predecessor b0dc341934e4334b02d64223223d7c1fe6be7c40 read. Manager d68cfe411703d7a0c69581adbe44c0cb55dfaafc and spectral 5843eec845f83e066876836ff5d93afd1eae23dd headers read (encoded reports not decoded); integration 3a5dcb9df743f4bc9523a67c3ff75c024c150846 phase tangent proof inspected. Distinct models not combined. Historical review incomplete. Source SHA256s below. This combined public script embeds predecessor native reconstruction rather than the locally executed separate native.py/coin.py/response.py; the local split scripts and exact stdout are privately archived. Combined public script not separately executed here.

Q124 reversible native transition p_xy=1/[13(1+exp(beta(E_y-E_x)))], p_xx=1-sum_y p_xy. beta=0 and archived beta=3 controls, not selected temperature. A maps u to directed edge records and self records by (Au)_xy=sqrt(p_xy)u_x. A*A=I. S0 Hermitian unitary reverses records with native parallel transport U_xy, self records fixed. P=A*S0 A is exactly the gauge-covariant symmetrized reversible transfer; L=I-P. Q125 H is signed Hermitian wedge iJ_xy U_xy.
Graph isometry B=(A,H)^T (I+H^2)^(-1/2), S'=diag(S0,-I), coin U=S'(2BB*-I). NEW hypothesis: negative wedge record parity, equal direct-sum metric; no physical time or primitive metric derived. Unitary norm preservation and charge sector invariance exact. Local frame rephasing conjugates H,P and D, edge records transform with source history. All coefficients in this particular construction follow from reflection and isometry, not targets.

D=B*S'B=W(P-H^2)W, W=(I+H^2)^(-1/2).
I-D=W(L+2H^2)W, I+D=W(2I-L)W.
Predecessor exact joint-kernel argument: full graph connected; ker L vector parallel after division by sqrt(Gibbs weight). At mask 711 four nonzero signed weights to equal-energy neighbors sum -8-8sqrt(5)/5, so H cannot annihilate a nonzero parallel vector. Thus I-D>0 every finite beta. I+D>0 because max degree<=6, probabilities<=1/13, Gershgorin L<=12/13 I. All d in (-1,1). No removal of 444 moving modes per chirality.
On span{Bv,S'Bv} with Dv=dv, U Bv=S'Bv and U S'Bv=2d S'Bv-Bv. Eigenphases exp(±i arccos d). Full unitary also contains complementary record modes unobserved by B; not proven physically absent. Active paired phase space has 888 dimensions per chirality, not 444 independent first-order charged modes. Charge measure not derived.

Compressed response G_t=B*U^t B=T_t(D), G_0=I, G_1=D, G_(t+1)=2D G_t-G_(t-1). Exact generating function B*(I-zU)^(-1)B=(I-zD)(I-2zD+z^2 I)^(-1), |z|<1. This is a lossless second-order time recurrence derived for a specific coin. Lattice squared-frequency operator 2(I-D), continuous principal logarithm on active pairs arccos(D)^2; differ at high phases. Stability not thermal attraction. Positive parity alternative S''=diag(S0,+I) gives D'=W(P+H^2)W, I-D'=WLW, retaining R flat kernel. Native geometry does not select sign. Derive negative wedge-record parity and metric from NOV7 Hamiltonian/symplectic form, not assume it.

Four full 444-mode spectral calculations, 33-time unitary trajectory checks on three selected eigenvectors per case and both phase eigenvectors, local split code executed. Max residual 7.43e-12. Next, conditional insertion of either lattice or principal-phase squared frequencies into native Q161 graded Gaussian action using 888 mass classes with charge-square factor16, full multiplicity retained. Not the derived determinant of doubled coin. Equal time units and class counting are assumptions. Compare native wedge H^2 control. All 12 finite-grid gauge quotient Hessians positive, Ward <=6.86e-15. Two interpretations produce distinct response. No continuum claim.

Exact local split-script stdout:
Q125_NATIVE_WEDGE_CHARGED_COUPLING.py 3809bcf86f0cecaacbec3e75807801910f259d221be187105eabc426e10fd943
MOVING_ARF_DERIVATION.py cd8b0fc2e70f9305142839c0fe098f80de1452b75383fac21c7c8aa6d6323831
Q124_NATIVE_CHARGED_BARRIER.py 8877d2bfe9ee7a3a72967b921fdbf47b75ceea59ce4ff74702b430610afd2298
0.0 R phase range 0.14918962301893562 3.047870204049174 lattice mass2 range 0.022216291045786152 3.991222530307807 trace mass2 1349.7779364531884 recurrence residual 1.1480259454379658e-12
0.0 L phase range 0.46698358854183813 3.046446389987599 lattice mass2 range 0.21413935713184085 3.9909540159116546 trace mass2 1437.675335020475 recurrence residual 4.293159361082237e-12
3.0 R phase range 0.05028828437105537 3.0518365671327667 lattice mass2 range 0.002528378640441309 3.9919492519612696 trace mass2 1351.8580359229743 recurrence residual 7.428516285592871e-12
3.0 L phase range 0.45505933467959503 3.0500786013448784 lattice mass2 range 0.20353009751643625 3.9916310214136095 trace mass2 1441.1688225020516 recurrence residual 6.810540323938759e-12
ALL coin assertions passed
Newton_Cathedral_Full_v61.py e6bd037ffd706150dd9fe8eeeca8908a7c1a88c71a21f589b7eb05ce93128d75
Q161_THERMODYNAMIC_PHOTON_NATIVE_CERT.py fccc08219b0780a0b2185b440224e19c3faab819a247b9047c667b039f386366
grid 8 beta 0.0 lattice min Hess 20.696237816020552 Ward 3.0584270893573766e-15 inverse diagnostic 1823.673747282954
grid 8 beta 0.0 phase min Hess 15.739836030971418 Ward 7.298644979684109e-16 inverse diagnostic 1386.8900691935157
grid 8 beta 0.0 wedge-control min Hess 20.44983323605092 Ward 1.5812897956279488e-15 inverse diagnostic 1801.6111595492978
grid 8 beta 3.0 lattice min Hess 20.542112112393937 Ward 7.7646658468059495e-16 inverse diagnostic 1810.093283469011
grid 8 beta 3.0 phase min Hess 15.566844775984368 Ward 6.853674730552777e-15 inverse diagnostic 1371.6474113795275
grid 8 beta 3.0 wedge-control min Hess 20.44983323605092 Ward 1.5812897956279488e-15 inverse diagnostic 1801.6111595492978
grid 12 beta 0.0 lattice min Hess 9.767485750287713 Ward 5.991235389256931e-16 inverse diagnostic 1853.7853341922987
grid 12 beta 0.0 phase min Hess 7.46368584941638 Ward 3.434119057879854e-15 inverse diagnostic 1416.540310203226
grid 12 beta 0.0 wedge-control min Hess 9.874454192178225 Ward 1.447495698653335e-15 inverse diagnostic 1874.0554493563554
grid 12 beta 3.0 lattice min Hess 9.695063485168669 Ward 2.6413087643959157e-15 inverse diagnostic 1840.040145457831
grid 12 beta 3.0 phase min Hess 7.382415454035291 Ward 5.3738981533273076e-15 inverse diagnostic 1401.1158114523219
grid 12 beta 3.0 wedge-control min Hess 9.874454192178225 Ward 1.447495698653335e-15 inverse diagnostic 1874.0554493563554
ALL response assertions passed

Next repair: derive coin parity from actual NOV7 charge-two portal and symplectic embedding; compare full doubled reflection determinant with projected recurrence determinant via explicit Schur complement including field-dependent Jacobian. Count auxiliary charge modes rather than assume cancellation. Manager independent review required. No RH, original sources or schedule changes.
"""
print(REPORT)
