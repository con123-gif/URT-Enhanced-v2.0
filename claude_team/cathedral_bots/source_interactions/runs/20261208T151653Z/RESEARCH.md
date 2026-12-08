# Candidate: collective gapping by full native contact graph
2026-12-08T151653Z. Manager independent reproduction requested; not promoted. No RH work.

## Construction and proof
Use Q101/Q124/Q125 native 444 allowed contact states, all 1032 eligible one-spin edges, 720 nonzero signed wedge currents J, native shortest SU2 transport U. For the R scalar sector U=1; for L, U is its Hopf eigenline element. Define H_ij=i J_ij U_ij, H_ji=H_ij*, A_ij=U_ij on all eligible edges, D=degree. Define covariant edge gradient (B psi)_ij=psi_i-U_ij psi_j once per edge. B*B=D-A. The proposed **new kinetic hypothesis** is the orthogonal direct-sum map psi -> (H psi,B psi), giving mass-square Z=H^2+B*B. No state removed, all 444 modes per chirality contribute. Unit coefficients express a benchmark in a common dimensionless contact/flip unit, not a derivation of the relative normalization from NOV7 or Q161. Neither measured constants, Delta, nor frozen target values enter.

Exact theorem: if Z psi=0, then H psi=B psi=0. The latter implies psi_i=U_ij psi_j, hence constant magnitude on the connected eligible graph. Consequently (H psi)_i=i psi_i sum_j J_ij. There are exactly 120 nonzero oriented row sums, e.g. vertex 0 has 8+8 sqrt(5)/5. Thus psi_0=0 and connectedness forces psi=0. Both chiralities are strictly gapped, independent of Berry holonomy. This works for ANY strictly positive coefficients multiplying the Gram terms, does NOT select their ratio. All 196 previously found zeros lift. No assertion that original native action contains this extra Gram term. Frame covariance follows by conjugation; tested numerically. Q124 shortest transport preserves each electric eigenspace, so the charge-resolved construction preserves Q and does not remove any Gauss degrees. A conditional Euclidean join K=i h_v61(qA) tensor I + I tensor sqrt(Z) has K* K=h_v61(qA)^2 tensor I+I tensor Z; commuting Hermitian factors prove identity. External vector current is obtained by varying the unchanged Wilson operator; the full trace and seagull are retained. External gauge conjugation gives Ward identities. No claim of Lorentzian time or physical mass units.

Distinct controls: Dirichlet extension of unit 13-flip kinetic form to excluded states with zero boundary values yields Z=H²+13I-A (crossing transport drops out); Z>=7I since max degree 6. Reflecting graph instead gives H²+D-A. These are physically different boundary hypotheses. A separate contact-energy penalty Z=H²+diag(E-Emin) gives 2 numerical R zeros and no L zeros. Wedge-only control uses unit scale, NOT historical frozen k_KMS. At finite shifted quadrature (18,.1), predicted inverse response of full 888 modes is 1952.914897908537, 188.0513025047894, 37.030088026681256, 574.5866818116846 respectively for wedge, reflecting, Dirichlet, contact. These are conditional finite calculations; positivity only at tested quotient momenta, Ward residuals not exact off-grid. No target comparison used to select a model. Next repair: derive the edge-gradient channel as a second-order virtual-excursion/Feshbach limit or exact two-channel Gram map from full NOV7 dynamics and Q124 jump amplitudes, including physical normalization and boundary. Test reflection positivity and clock units then compute nonflat-vacuum response and connected fluctuations. Neither boundary nor equal channel normalization is selected. No physical gate closure, independent CI or manager validation.

## Provenance
Original Q101/Q124/Q125 prefix formulas and v61 gamma/M/R unchanged, SHA256 in output below. Q161 thermodynamic photon source SHA256 fccc08219b0780a0b2185b440224e19c3faab819a247b9047c667b039f386366; current/seagull from previous worker run 141659Z commit fadade7b9c438a01787273771e8ca9393d10b4e5, full weighted 888-mode response. STATE blob dd68baf057d534da9f1b36a4f01bb2ca747f2c00, opening RESEARCH_STATE blob 91e1c96fdf5cc470174397d83fde377bc05685fd, AGENTS blob a45bff80c17a9ffcfe344ffd61366806e726226d read. Seven named Dec8 packages materialized; report openings and final_two exchange/charge details read. Prior three worker archives examined; latest report and code read; Library search did not surface ZIPs but attached copies available. Sibling GitHub proof_integration/runs/20261208T150341Z/REPORT.md blob a2cb0f0ef0f0caf870ca190c97b21881773dd3bb and energy_exchange/runs/20261208T145418Z/REPORT.md blob 24b885068c6485d4afd8eca612ffd1d3cd295603 read. Their conditional kinetic/clock identifications are not imported as proofs. Historical reconciliation incomplete. Original sources, schedules and RH archives unchanged. First shell launch timed out at 1s; rerun and final exact row sum witness run completed exit 0.

## Reproduction
Save following code as certificate.py. OPENBLAS_NUM_THREADS=1 python -u certificate.py ROOT, where ROOT is the checkout of newtons-cathedral or native charged source archive root. Python, numpy, scipy, sympy, networkx. This is the locally executed code (formatting only). Full original unrelated historical tests not rerun.

```python
import sys, pathlib, numpy as np, networkx as nx, hashlib, math
from collections import Counter
from sympy.polys.matrices import DomainMatrix
from sympy import ZZ, Matrix
from math import lcm
root=pathlib.Path(sys.argv[1]).resolve(); archive=root/'research_archive'
p=archive/'2026-11-15_q125_native_hidden_charged_join/Q125_NATIVE_WEDGE_CHARGED_COUPLING.py'
p101=archive/'2026-11-14_q101_moving_arf/MOVING_ARF_DERIVATION.py'
p124=archive/'2026-11-14_q124_charged_barrier_extension/Q124_NATIVE_CHARGED_BARRIER.py'
for src in [p,p101,p124]:print(src.name,hashlib.sha256(src.read_bytes()).hexdigest())
s=p101.read_text(); old={};exec(s.split('# Exact enumeration:')[0],old)
exec(s[s.index('# Exact native hidden face geometry.'):s.index('# All-five geometry:')],old)
exec(s[s.index('# Exact Iico Iico^T'):s.index('Pl=sp.simplify(P3v+P5v)')+len('Pl=sp.simplify(P3v+P5v)')],old)
charge={};exec(p124.read_text().split('W=words@xyz')[0],charge)
allowed=[]
for x,spins in enumerate(charge['words']):
 E=sum(int(spins[i])*int(spins[j]) for i,j in charge['edges']); m=int(sum(spins))*(1-2*((x>>12)&1))
 lo=100*E+min(161*m,162*m);hi=100*E+max(161*m,162*m)
 assert hi<=-1000 or lo>-1000
 if hi<=-1000:allowed.append(x)
assert allowed==list(charge['allowed'])
raw=p.read_text();d={'old':old,'charge':charge,'math':math,'np':np,'sp':old['sp'],'lcm':lcm,'Counter':Counter,'Fraction':__import__('fractions').Fraction};exec(raw[raw.index('V=old["v"]'):raw.index('# Q124 U96 links')],d)
from scipy.linalg import eigh, null_space
masks=d['masks'];links=d['links'];n=len(masks)
axis=np.asarray(charge['Wcoef'],float);axis=axis[:,:,0]+float(charge['phi'])*axis[:,:,1];axis=axis[masks];axis/=np.linalg.norm(axis,axis=1)[:,None]
sigma=np.asarray([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]]);S=np.einsum('xi,ijk->xjk',axis,sigma);u=np.linalg.eigh(S)[1][:,:,1]
HR=np.zeros((n,n),complex);HL=HR.copy();AR=HR.copy();AL=HR.copy();deg=np.zeros(n,int)
for i,j,bit in links:
 a,b=d['jfield'][i,j];c=float(a)+math.sqrt(5)*float(b)
 z=np.vdot(u[i],u[j])*math.sqrt(2/(1+axis[i]@axis[j]));assert abs(abs(z)-1)<1e-12
 for H,A,t in [(HR,AR,1),(HL,AL,z)]:
  H[i,j]=1j*c*t;H[j,i]=H[i,j].conjugate();A[i,j]=t;A[j,i]=np.conj(t)
 deg[i]+=1;deg[j]+=1
print('allowed degree census',sorted(Counter(deg).items()),'min boundary penalty',13-max(deg))
print('eligible graph components',sorted(map(len,nx.connected_components(nx.from_numpy_array(AR.real)))))
from fractions import Fraction
sums=[(Fraction(0),Fraction(0)) for _ in range(n)]
for (i,j),(a,b) in d['jfield'].items():
 sums[i]=(sums[i][0]+a,sums[i][1]+b);sums[j]=(sums[j][0]-a,sums[j][1]-b)
nonzero=[(i,x) for i,x in enumerate(sums) if x!=(0,0)]
assert nx.is_connected(nx.from_numpy_array(AR.real)) and nonzero
print('exact nonzero row-sum count',len(nonzero),'first witness',nonzero[0],flush=True)
E=np.asarray(charge['H'])[masks];V=np.diag(E-E.min());assert min(V.diagonal())>=0
print('ground degeneracy',sum(V.diagonal()==0),'energy span',V.diagonal().max())
models={}
for name in ['original_wedge_unit','reflecting','dirichlet','contact']:
 ms=[]
 for H,A in [(HR,AR),(HL,AL)]:
  Z=H@H
  if name=='reflecting': Z+=np.diag(deg)-A
  if name=='dirichlet': Z+=13*np.eye(n)-A
  if name=='contact': Z+=V
  w=eigh(Z,eigvals_only=True);assert min(w)>-1e-9
  print(name,'R' if H is HR else 'L','mass2 min/max',w[0],w[-1],'zero',sum(w<1e-8),'trace',w.sum(),flush=True)
  if name=='dirichlet': assert w[0]>=13-max(deg)-1e-9
  if name=='contact':
   ground=np.flatnonzero(V.diagonal()==0); s=np.linalg.svd(H[:,ground],compute_uv=False);print('contact ground restricted H singular min',s[-1],flush=True)
  ms.extend(np.maximum(w,0))
 models[name]=np.asarray(ms)
f=np.exp(1j*np.arange(n)*np.sqrt(2));H=HL;A=AL;Z=H@H+13*np.eye(n)-A
Hp=f[:,None]*H*f.conj()[None,:];Ap=f[:,None]*A*f.conj()[None,:]
err=np.linalg.norm(Hp@Hp+13*np.eye(n)-Ap-f[:,None]*Z*f.conj()[None,:])/np.linalg.norm(Z);assert err<1e-13;print('local frame covariance relative error',err)
import ast
from fractions import Fraction
from itertools import product
vpath=root/'research_archive/2026-10-17_original_oct08_source/canonical_sources/Cathedral/Newton_Cathedral_Full_v61.py'
tree=ast.parse(vpath.read_text());names={'M_EXACT','R_EXACT'}
parts=[x for x in tree.body if (isinstance(x,ast.FunctionDef) and x.name=='gamma_matrices') or (isinstance(x,ast.Assign) and any(isinstance(t,ast.Name) and t.id in names for t in x.targets))]
ns={'np':np,'Fraction':Fraction};exec(compile(ast.Module(body=parts,type_ignores=[]),str(vpath),'exec'),ns)
r=float(ns['R_EXACT']);M=float(ns['M_EXACT']);gams,g5=ns['gamma_matrices']();I4=np.eye(4,dtype=complex)
D=np.array([(0,1,0,0),(0,0,1,0),(0,0,0,1)]+[(1,*b) for b in product((0,-1),repeat=3)])
F=np.array([(gams[a+1]-r*I4)/2 if a<3 else (gams[0]-I4)/16 for a in range(11)])
B=np.array([(-gams[a+1]-r*I4)/2 if a<3 else (-gams[0]-I4)/16 for a in range(11)])
print('V61 SHA256',hashlib.sha256(vpath.read_bytes()).hexdigest())
def response(N,step):
 k=np.array([step/2,step,0,0]);g=1-np.exp(-1j*D@k);Q=null_space(g.conj()[None,:]);row=np.zeros(11,complex);lookup={tuple(v):i for i,v in enumerate(D)}
 for i in range(3,11):
  j=lookup[tuple(np.r_[1,-1-D[i,1:]])];row[i]+=1/16;row[j]+=np.exp(-1j*D[i]@k)/16
 assert abs(row@g)<1e-13
 b=Q.conj().T@row.conj();pp=np.asarray([(np.pi*(2*t+1)/N,*[2*np.pi*j/N for j in v]) for t in range(N) for v in product(range(N),repeat=3)])
 HH={key:np.zeros((11,11),complex) for key in models}
 for pos in range(0,len(pp),2048):
  uu=pp[pos:pos+2048]@D.T-(D@k)[None,:]/2;vv=uu+(D@k)[None,:];eu=np.exp(1j*uu);ev=np.exp(1j*vv);P=len(uu)
  X=(3*r+1-M)*np.broadcast_to(I4,(P,4,4)).copy();Y=X.copy()
  X+=np.einsum('jab,pj->pab',F,eu)+np.einsum('jab,pj->pab',B,eu.conj());Y+=np.einsum('jab,pj->pab',F,ev)+np.einsum('jab,pj->pab',B,ev.conj());X=g5@X;Y=g5@Y
  ex=np.einsum('pab,pba->p',X,X).real/4;ey=np.einsum('pab,pba->p',Y,Y).real/4
  J=1j*np.einsum('ab,pjbc->pjac',g5,F[None,:,:,:]*eu[:,:,None,None]-B[None,:,:,:]*ev.conj()[:,:,None,None]);W=-np.einsum('ab,pjbc->pjac',g5,F[None,:,:,:]*eu[:,:,None,None]+B[None,:,:,:]*eu.conj()[:,:,None,None]);T=np.einsum('pab,pjbc,pcd->pjad',Y,J,X,optimize=True)
  C=np.einsum('pjab,pkab->pjk',T,J.conj());U=np.einsum('pab,pjba->pj',X,W);G=np.einsum('pjab,pkab->pjk',J,J.conj())
  for key,mm in models.items():
   dx=1/(ex[:,None]+mm);dy=1/(ey[:,None]+mm);z=dx*dy
   HH[key]+=np.einsum('p,pjk->jk',z.sum(1),C)-np.einsum('p,pjk->jk',z@mm,G)
   HH[key][np.diag_indices(11)]-=np.einsum('p,pj->j',dx.sum(1),U)
 for key,H in HH.items():
  H*=16/len(pp);H=(H+H.conj().T)/2;K=Q.conj().T@H@Q;e=np.linalg.eigvalsh(K);ward=np.linalg.norm(H@g)/max(np.linalg.norm(H)*np.linalg.norm(g),1e-30)
  inv=4*np.pi/(step**2*np.vdot(b,np.linalg.solve(K,b)).real) if e.min()>0 else None
  print('response',N,step,key,'min/max quotient eigen',e[0],e[-1],'Ward relative',ward,'inverse coupling',inv,flush=True)
for N,step in [(12,.2),(18,.1)]:response(N,step)
print('PASS finite Gram and Ward frame checks; no physical scale identification')
```

## Exact captured stdout (numerical results are floating point, not interval certificates)
```
Q125_NATIVE_WEDGE_CHARGED_COUPLING.py 3809bcf86f0cecaacbec3e75807801910f259d221be187105eabc426e10fd943
MOVING_ARF_DERIVATION.py cd8b0fc2e70f9305142839c0fe098f80de1452b75383fac21c7c8aa6d6323831
Q124_NATIVE_CHARGED_BARRIER.py 8877d2bfe9ee7a3a72967b921fdbf47b75ceea59ce4ff74702b430610afd2298
allowed degree census [(np.int64(3), 120), (np.int64(5), 240), (np.int64(6), 84)] min boundary penalty 7
eligible graph components [444]
exact nonzero row-sum count 120 first witness (0, (Fraction(8, 1), Fraction(8, 5)))
ground degeneracy 60 energy span 2.4721359549995796
original_wedge_unit R mass2 min/max -2.0526305469170418e-13 402.1300206719845 zero 112 trace 54399.60248063807
original_wedge_unit L mass2 min/max -2.02076939371445e-13 393.7993853989466 zero 84 trace 54399.60248063805
reflecting R mass2 min/max 0.2867858486821377 408.13002067198363 zero 0 trace 56463.602480638074
reflecting L mass2 min/max 2.7221829342916215 399.31695905372277 zero 0 trace 56463.602480638074
dirichlet R mass2 min/max 8.123365794825142 416.1300206719838 zero 0 trace 60171.602480638074
dirichlet L mass2 min/max 10.206659523144134 407.40819881677737 zero 0 trace 60171.60248063805
contact R mass2 min/max -5.59198691922635e-14 404.6021566269841 zero 2 trace 55052.24637275797
contact ground restricted H singular min 1.0697218282673672e-15
contact L mass2 min/max 1.2360679774995775 396.19076538380784 zero 0 trace 55052.24637275795
contact ground restricted H singular min 3.5031558047113633
local frame covariance relative error 1.5419775684714742e-16
V61 SHA256 e6bd037ffd706150dd9fe8eeeca8908a7c1a88c71a21f589b7eb05ce93128d75
response 12 0.2 original_wedge_unit min/max quotient eigen 0.7725269526841156 109.74744880880777 Ward relative 0.002801016642460316 inverse coupling 1946.4340307594566
response 12 0.2 reflecting min/max quotient eigen 0.07453355966452785 16.976782334583387 Ward relative 4.979509977429783e-05 inverse coupling 187.79235657812902
response 12 0.2 dirichlet min/max quotient eigen 0.014688249404159654 4.2876517025549665 Ward relative 2.3890213660778163e-07 inverse coupling 37.00804016378659
response 12 0.2 contact min/max quotient eigen 0.2275610781452066 43.47274670085172 Ward relative 0.00021394431184276812 inverse coupling 573.3555638922342
response 18 0.1 original_wedge_unit min/max quotient eigen 0.1941386499189329 102.03787411585307 Ward relative 4.357408149804849e-05 inverse coupling 1952.914897908537
response 18 0.1 reflecting min/max quotient eigen 0.018694120272659764 15.95448358501975 Ward relative 2.3331587050486504e-07 inverse coupling 188.0513025047894
response 18 0.1 dirichlet min/max quotient eigen 0.0036811492930783453 4.284572753666137 Ward relative 2.8093890959358055e-12 inverse coupling 37.030088026681256
response 18 0.1 contact min/max quotient eigen 0.057119479598301895 40.62856780460165 Ward relative 1.2629417472465825e-06 inverse coupling 574.5866818116846
PASS finite Gram and Ward frame checks; no physical scale identification
```
