"""Manager candidate: native eligible-edge covariant kinetic gapping.
Reproduce: OPENBLAS_NUM_THREADS=1 python -u certificate.py ROOT
ROOT: repository checkout newtons-cathedral or extracted native charged archive.
Requires numpy scipy sympy networkx. All 888 moving modes retained.
New hypothesis: mass-square A=H_ch^2+B*B, with canonical unit lattice
coefficients, B psi on each original eligible edge = psi_i-U_ij psi_j.
This is the norm-square of the direct sum (H_ch psi,B psi), covariant
under local charge frame changes by Q_i U_ij=U_ij Q_j. It is not an
already-derived physical fermion action or relative kinetic scale.
No measured inputs, Delta, targets, fitted divisors or state deletion.
Exact gap: connected full graph. R ker B constants; mask 459 has
J1=8+8 sqrt(5)/5. L cycle 459,463,975,971: four ordered triples of
unnormalized axes all have determinant 8(sqrt(5)-1). Imaginary part
of trace of four positive spin projectors is the sum of normalized
triples /8 >0, hence nonreal holonomy and no parallel section.
Thus A>0 in both sectors. Controls: H^2, B*B, H^2+diag(E-min E).
Physical scale, action derivation, curved vacuum and continuum open.
Previous source checkpoints 121600Z,131933Z,141659Z and seven
requested native archives inspected. STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00,
RESEARCH_STATE 3e308e61b16e9b270f3ad036d564d14143ebaafd.
Sibling report path attempts returned 404; coordination incomplete.
Only local execution; independent manager reproduction required.
Next: derive gradient from native history/clock action and canonical
relative normalization; compare reversible conductance weights and
nonflat gauge vacuum. No promotion or notification requested.
"""
import sys, pathlib, math, hashlib, ast
import numpy as np, networkx as nx
from collections import Counter
from fractions import Fraction
from math import lcm
from itertools import product, combinations
from scipy.linalg import null_space
root=pathlib.Path(sys.argv[1]); ar=root/'research_archive'
p101=ar/'2026-11-14_q101_moving_arf/MOVING_ARF_DERIVATION.py'
p124=ar/'2026-11-14_q124_charged_barrier_extension/Q124_NATIVE_CHARGED_BARRIER.py'
p125=ar/'2026-11-15_q125_native_hidden_charged_join/Q125_NATIVE_WEDGE_CHARGED_COUPLING.py'
vpath=ar/'2026-10-17_original_oct08_source/canonical_sources/Cathedral/Newton_Cathedral_Full_v61.py'
for p in [p101,p124,p125,vpath]: print(p.name,hashlib.sha256(p.read_bytes()).hexdigest())
s=p101.read_text(); old={};exec(s.split('# Exact enumeration:')[0],old)
exec(s[s.index('# Exact native hidden face geometry.'):s.index('# All-five geometry:')],old)
exec(s[s.index('# Exact Iico Iico^T'):s.index('Pl=sp.simplify(P3v+P5v)')+len('Pl=sp.simplify(P3v+P5v)')],old)
charge={};exec(p124.read_text().split('Y=np.diag')[0],charge)
s=p125.read_text();d={'old':old,'charge':charge,'math':math,'np':np,'sp':old['sp'],'lcm':lcm,'Counter':Counter,'Fraction':Fraction};exec(s[s.index('V=old["v"]'):s.index('# Q124 U96 links')],d)
N=444; axis=charge['axis'][d['masks']];S=charge['S'];u=np.linalg.eigh(S)[1][:,:,1]
G=nx.Graph();G.add_nodes_from(range(N));G.add_edges_from((i,j) for i,j,_ in d['links']);print('eligible components',sorted(map(len,nx.connected_components(G))))
assert nx.is_connected(G)
row=[[Fraction(0),Fraction(0)] for i in range(N)]
for (i,j),(a,b) in d['jfield'].items():
 row[i][0]+=a;row[i][1]+=b;row[j][0]-=a;row[j][1]-=b
w=next(i for i,r in enumerate(row) if any(r));print('right exact witness',d['masks'][w],row[w])
sp=old['sp'];p=(1+sp.sqrt(5))/2;ms=[459,463,975,971];idx={m:i for i,m in enumerate(d['masks'])};assert all(G.has_edge(idx[i],idx[j]) for i,j in zip(ms,ms[1:]+ms[:1]))
v=[sp.Matrix([int(a)+p*int(b) for a,b in charge['Wcoef'][i]]) for i in ms]
dets=[sp.simplify(sp.det(sp.Matrix.hstack(*[v[i] for i in c]))) for c in combinations(range(4),3)]
print('ordered triple determinants',dets);assert all(x.is_nonnegative for x in dets) and any(x.is_positive for x in dets)
V=charge['H'][d['masks']];V=V-V.min(); spectra={k:[] for k in ['wedge','incidence','combined','contact']}
for chir in ['R','L']:
 H=np.zeros((N,N),complex);B=np.zeros((1032,N),complex); maxward=0.
 for e,(i,j,bit) in enumerate(d['links']):
  U=(np.eye(2)+S[i]@S[j])/math.sqrt(2*(1+axis[i]@axis[j]));z=1 if chir=='R' else np.vdot(u[i],U@u[j]);maxward=max(maxward,abs(abs(z)-1));B[e,i]=1;B[e,j]=-z
  a,b=d['jfield'][i,j];H[i,j]=1j*(float(a)+math.sqrt(5)*float(b))*z;H[j,i]=H[i,j].conjugate()
 assert maxward<1e-12; L=B.conj().T@B; HH=H@H
 phase=np.exp(1j*np.arange(N)*.17);B2=B*phase.conj();assert np.max(abs(B2.conj().T@B2-phase[:,None]*L*phase.conj()[None,:]))<1e-12
 x=np.cos(np.arange(N)) + 1j*np.sin(np.arange(N)*.31);assert abs(np.vdot(x,L@x).real-np.linalg.norm(B@x)**2)<1e-9
 for k,A in [('wedge',HH),('incidence',L),('combined',HH+L),('contact',HH+np.diag(V))]:
  vals=np.linalg.eigvalsh(A);assert vals.min()>-1e-10;vals=np.maximum(vals,0);spectra[k].extend(vals);pos=vals[vals>1e-8];print(chir,k,'zero',sum(vals<1e-8),'gap',pos.min(),'max',vals.max(),'trace',vals.sum())
tree=ast.parse(vpath.read_text());names={'M_EXACT','R_EXACT'};parts=[x for x in tree.body if (isinstance(x,ast.FunctionDef) and x.name=='gamma_matrices') or (isinstance(x,ast.Assign) and any(isinstance(t,ast.Name) and t.id in names for t in x.targets))];ns={'np':np,'Fraction':Fraction};exec(compile(ast.Module(body=parts,type_ignores=[]),str(vpath),'exec'),ns)
r=float(ns['R_EXACT']);M=float(ns['M_EXACT']);gams,g5=ns['gamma_matrices']();I4=np.eye(4,dtype=complex)
D=np.array([(0,1,0,0),(0,0,1,0),(0,0,0,1)]+[(1,*b) for b in product((0,-1),repeat=3)])
F=np.array([(gams[a+1]-r*I4)/2 if a<3 else (gams[0]-I4)/16 for a in range(11)])
B=np.array([(-gams[a+1]-r*I4)/2 if a<3 else (-gams[0]-I4)/16 for a in range(11)])
def blocks(n,k):
 pp=np.asarray([(np.pi*(2*t+1)/n,*[2*np.pi*j/n for j in b]) for t in range(n) for b in product(range(n),repeat=3)])
 out={key:np.zeros((11,11),complex) for key in spectra}
 for pos in range(0,len(pp),1024):
  uu=pp[pos:pos+1024]@D.T-(D@k)[None,:]/2;vv=uu+(D@k)[None,:];eu=np.exp(1j*uu);ev=np.exp(1j*vv);P=len(uu)
  X=g5@((3*r+1-M)*I4+np.einsum('jab,pj->pab',F,eu)+np.einsum('jab,pj->pab',B,eu.conj()));Y=g5@((3*r+1-M)*I4+np.einsum('jab,pj->pab',F,ev)+np.einsum('jab,pj->pab',B,ev.conj()))
  ex=np.einsum('pab,pba->p',X,X).real/4;ey=np.einsum('pab,pba->p',Y,Y).real/4
  J=1j*np.einsum('ab,pjbc->pjac',g5,F[None,:,:,:]*eu[:,:,None,None]-B[None,:,:,:]*ev.conj()[:,:,None,None]);W=-np.einsum('ab,pjbc->pjac',g5,F[None,:,:,:]*eu[:,:,None,None]+B[None,:,:,:]*eu.conj()[:,:,None,None])
  T=np.einsum('pab,pjbc,pcd->pjad',Y,J,X,optimize=True);C=np.einsum('pjab,pkab->pjk',T,J.conj());Q=np.einsum('pjab,pkab->pjk',J,J.conj());U=np.einsum('pab,pjba->pj',X,W)
  for key,mm in spectra.items():
   mm=np.asarray(mm);assert len(mm)==888;dx=ex[:,None]+mm;dy=ey[:,None]+mm;z=1/(dx*dy)
   out[key]+=np.einsum('p,pjk->jk',z.sum(1),C)-np.einsum('p,pjk->jk',z@mm,Q);out[key][np.diag_indices(11)]-=np.einsum('p,pj->j',(1/dx).sum(1),U)
 return {key:(A+A.conj().T)*8/len(pp) for key,A in out.items()}
for n,step in [(12,.1),(16,.05)]:
 k=np.array([step/2,step,0,0]);g=1-np.exp(-1j*D@k);Z=null_space(g.conj()[None,:]);row=np.zeros(11,complex);lookup={tuple(d):i for i,d in enumerate(D)}
 for i in range(3,11):
  j=lookup[tuple(np.r_[1,-1-D[i,1:]])];row[i]+=1/16;row[j]+=np.exp(-1j*D[i]@k)/16
 assert abs(row@g)<1e-13;b=Z.conj().T@row.conj()
 for key,A in blocks(n,k).items():
  A=Z.conj().T@A@Z;ev=np.linalg.eigvalsh(A);response=4*np.pi/(step**2*np.vdot(b,np.linalg.solve(A,b)).real) if ev.min()>0 else float('nan');print(n,step,key,'min',ev.min(),'inverse response',response,flush=True)
print('PASS (finite candidate diagnostics; no physical identification)')
# Outputs from separately executed identical numerical kernel and exact gap script:
# MOVING_ARF_DERIVATION.py cd8b0fc2e70f9305142839c0fe098f80de1452b75383fac21c7c8aa6d6323831
# Q124_NATIVE_CHARGED_BARRIER.py 8877d2bfe9ee7a3a72967b921fdbf47b75ceea59ce4ff74702b430610afd2298
# Q125_NATIVE_WEDGE_CHARGED_COUPLING.py 3809bcf86f0cecaacbec3e75807801910f259d221be187105eabc426e10fd943
# Newton_Cathedral_Full_v61.py e6bd037ffd706150dd9fe8eeeca8908a7c1a88c71a21f589b7eb05ce93128d75
# eligible components [444]
# right exact witness 459 [Fraction(8, 1), Fraction(8, 5)]
# ordered triple determinants [-8 + 8*sqrt(5), -8 + 8*sqrt(5), -8 + 8*sqrt(5), -8 + 8*sqrt(5)]
# R wedge zero 112 gap 8.195522576711493 max 402.1300206719845 trace 54399.60248063807
# R incidence zero 1 gap 0.2573205961799649 max 10.14263976841498 trace 2064.0
# R combined zero 0 gap 0.2867858486821377 max 408.13002067198363 trace 56463.602480638074
# R contact zero 2 gap 1.2360679774996253 max 404.6021566269841 trace 55052.24637275797
# L wedge zero 84 gap 5.574269177189589 max 393.79938539894704 trace 54399.60248063807
# L incidence zero 0 gap 0.8054748743287696 max 9.63737105650649 trace 2064.0
# L combined zero 0 gap 2.7221829342915846 max 399.316959053722 trace 56463.60248063807
# L contact zero 0 gap 1.2360679774996057 max 396.1907653838073 trace 55052.246372757945
# 12 0.1 wedge min 0.19435120086234503 inverse response 1955.0530291059683
# 12 0.1 incidence min 0.1027857321616175 inverse response 1033.9609743587393
# 12 0.1 combined min 0.01869439904552644 inverse response 188.0541067876115
# 12 0.1 contact min 0.05712271348339554 inverse response 574.6192126980375
# 16 0.05 wedge min 0.04861275877710146 inverse response 1955.14049360488
# 16 0.05 incidence min 0.02571930977189159 inverse response 1034.3964273488793
# 16 0.05 combined min 0.004677357622021417 inverse response 188.11710176373956
# 16 0.05 contact min 0.014294482504678633 inverse response 574.9050719005793
# PASS
