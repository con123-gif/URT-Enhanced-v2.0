"""
Native Q125 chiral graph index and charged source-dark zero modes, 2026-12-08.
Local finite exact result; independent CI/red-team review pending.
Reproduce: OPENBLAS_NUM_THREADS=1 python -u certificate.py ROOT
ROOT is original repo checkout or final_selection/charged_native from native charge archive.
Dependencies: NumPy, SciPy, NetworkX, SymPy.

Proof and scope:
The native 444-state nonzero-current graph has two components of even/odd outer-spin
parity sizes (90,120), plus 24 isolated even vertices. Each Hermitian hopping
operator with this support anticommutes with outer-spin parity. Its off-diagonal
block has rank <= min(n_even,n_odd), giving 30 zero modes per large component,
24 from isolates, hence at least 84 per chirality for arbitrary edge weights
and phases preserving support. The source columns of all 24 isolates vanish
exactly over Q(sqrt(5)). For R, each 90x120 block is (A+sqrt(5) B)/5.
Restriction of scalars to Q gives [A,5B;B,A], rank 166 by exact integer-domain
matrix rank. Thus rank over Q(sqrt(5)) is 83, Hermitian rank 166 per large
component, R nullity 112. This is 28 more than the graph-protected count.
L nullity is >=84 exactly, with equality numerically; an exact upper bound
for L is not certified. R source rank <=8 and the conditional L source B=F
tensor local unit Hopf eigenline has rank <=16. Rank-nullity on their kernels
gives >=104 R and >=68 L source-dark zero modes. At least 196 zero modes and
172 dark zero modes altogether. These are genuine invariant subspaces, not
numerical tolerance conclusions. The 168 structural zero modes survive
arbitrary changes of native hopping weights/phases retaining support;
diagonal masses or new edges are not covered.

In original Q161 each moving mode carries the same chiral sum q^2=16
(three generations and conjugates). Its zero-mass Wilson factor is independent
of common mass gain, including kappa=0. Integrating out an internally dark mode
does not erase the charged determinant. The conditional source readout does
not prove any gauge redundancy. The second calculation reproduces the Q161
bubble/seagull finite-grid quotient from sibling spectral normalization
133506Z, restricting to the mass-zero terms only, without Delta. For a PSD
remainder Hessian, K_full >= K_zero on the quotient and therefore the
conserved-source inverse compliance is at least that of K_zero. This is
conditional: no global PSD theorem for all mass gains/backgrounds, no continuum
enclosure or interacting physical coupling claim. The isolated subaction alone
has finite-grid inverse response far above the historical Pure number 137.035999178,
used only as an after-the-fact comparison. The index is independent of the
common mass gain; the remaining charged response may not be positive at all gains.
No division by 64, no experimental input.

Actual local outputs (two modules run separately; consolidated here):
Q125_NATIVE_WEDGE_CHARGED_COUPLING.py 3809bcf86f0cecaacbec3e75807801910f259d221be187105eabc426e10fd943
MOVING_ARF_DERIVATION.py cd8b0fc2e70f9305142839c0fe098f80de1452b75383fac21c7c8aa6d6323831
Q124_NATIVE_CHARGED_BARRIER.py 8877d2bfe9ee7a3a72967b921fdbf47b75ceea59ce4ff74702b430610afd2298
Components (even,odd,matching size): [((1, 0, 0), 24), ((90, 120, 90), 2)]
Graph-protected nullity per chirality: 84
R exact rational lift ranks: [166, 166] R exact nullity: 112
Isolated source columns identically zero: 24
L numerical zero count: 84 nonzero gap: 2.3609890252158414
Exact charged mass-square zero count lower bound: 196
Exact source-dark zero count lower bound: 172
PASS
SOURCE_SHA256 fccc08219b0780a0b2185b440224e19c3faab819a247b9047c667b039f386366 V61_SHA256 e6bd037ffd706150dd9fe8eeeca8908a7c1a88c71a21f589b7eb05ce93128d75
grid 20 step 0.1 min eigenvalue per moving mode 0.0009763130446496231 alpha inverse per moving mode 9.821106156424259 168 structural 1649.9458342792755 172 dark 1689.2302589049725 196 native 1924.9368066591546
grid 24 step 0.05 min eigenvalue per moving mode 0.00024445991422216237 alpha inverse per moving mode 9.831852570855093 168 structural 1651.7512319036555 172 dark 1691.078642187076 196 native 1927.0431038875981

Provenance: original sources named below, exact SHA256 above. STATE blob
dd68baf057d534da9f1b36a4f01bb2ca747f2c00, leading RESEARCH_STATE blob
91e1c96fdf5cc470174397d83fde377bc05685fd, AGENTS a45bff80c17a9ffcfe344ffd61366806e726226d.
Prior source runs 121600Z and 131933Z (latter 916226c61d20988c15c3f1f3996664c9118c7397);
sibling spectral normalization 133506Z, proof integration 135855Z, exact certification
141038Z examined. Original seven December 8 audit package reports consulted.
Not exhaustive historical audit. First complete-source prefix probe agreed with
graph and R ranks; optimized final script executes only relevant native formulas,
not full all-five geometry or Ward tests. A larger stacked-rank rerun timed out;
replaced by rigorous rank-nullity lower bound, not claimed exact 172 count.
Massless quotient and L spectral check use ordinary floating point. No CI run.
Next: derive physical constraint or diagonal mass term independently, not from
desired coupling. Exact left upper nullity certificate and positivity of
remaining mass-class response beyond tested domain are open. No physical gate closed.
"""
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
G=nx.Graph();G.add_nodes_from(range(444));G.add_edges_from((i,j) for (i,j),(a,b) in d['jfield'].items() if a or b);masks=d['masks'];par=[int(x&4095).bit_count()%2 for x in masks]
assert all(par[i]!=par[j] for i,j in G.edges)
cs=[];ranks=[]
for c in nx.connected_components(G):
 a=sorted(i for i in c if par[i]==0); b=sorted(i for i in c if par[i]==1);m=nx.bipartite.maximum_matching(G.subgraph(c),top_nodes=a);cs.append((len(a),len(b),len(m)//2))
 if not b:continue
 ii={i:k for k,i in enumerate(a)};jj={i:k for k,i in enumerate(b)}; A=np.zeros((len(a),len(b)),dtype=np.int64);B=A.copy()
 for (i,j),(v,w) in d['jfield'].items():
  if i in ii and j in jj:A[ii[i],jj[j]]=int(5*v);B[ii[i],jj[j]]=int(5*w)
  elif j in ii and i in jj:A[ii[j],jj[i]]=-int(5*v);B[ii[j],jj[i]]=-int(5*w)
 lift=np.block([[A,5*B],[B,A]])
 rank=DomainMatrix.from_Matrix(Matrix(lift.tolist())).convert_to(ZZ).rank();ranks.append(rank)
print('Components (even,odd,matching size):',sorted(Counter(cs).items()))
assert Counter(cs)=={(1,0,0):24,(90,120,90):2};assert ranks==[166,166]
print('Graph-protected nullity per chirality:',sum(abs(a-b) for a,b,m in cs))
print('R exact rational lift ranks:',ranks,'R exact nullity:',444-sum(ranks))
iso=[i for i in G if G.degree(i)==0];Ph=old['Ph'];pd=lcm(*(int(x.q) for x in Ph));PN=np.array(Ph*pd,dtype=np.int64);fa=PN@np.array(d['fa'],dtype=np.int64).T;fb=PN@np.array(d['fb'],dtype=np.int64).T
assert not np.any(fa[:,iso]) and not np.any(fb[:,iso]);print('Isolated source columns identically zero:',len(iso))
axis=np.asarray(charge['Wcoef'],float);axis=axis[:,:,0]+float(charge['phi'])*axis[:,:,1];axis=axis[masks];axis/=np.linalg.norm(axis,axis=1)[:,None]
sigma=np.asarray([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]]);S=np.einsum('xi,ijk->xjk',axis,sigma);u=np.linalg.eigh(S)[1][:,:,1]
H=np.zeros((444,444),complex)
for (i,j),(a,b) in d['jfield'].items():
 c=float(a)+math.sqrt(5)*float(b)
 if not c:continue
 z=np.vdot(u[i],u[j])*math.sqrt(2/(1+axis[i]@axis[j]));assert abs(abs(z)-1)<1e-12
 H[i,j]=1j*c*z;H[j,i]=H[i,j].conjugate()
vals=np.linalg.eigvalsh(H);nzero=int(sum(abs(vals)<1e-8));print('L numerical zero count:',nzero,'nonzero gap:',min(abs(vals[abs(vals)>1e-8])))
assert nzero==84
print('Exact charged mass-square zero count lower bound:',112+84)
print('Exact source-dark zero count lower bound:',(112-8)+(84-16))
print('PASS')

# Massless gauge diagnostic, adapted from sibling spectral normalization certificate.
import ast
from fractions import Fraction
from itertools import product
from scipy.linalg import null_space
src=root/'research_archive/2026-11-17_q161_thermodynamic_photon/Q161_THERMODYNAMIC_PHOTON_NATIVE_CERT.py'
vpath=root/'research_archive/2026-10-17_original_oct08_source/canonical_sources/Cathedral/Newton_Cathedral_Full_v61.py'
tree=ast.parse(vpath.read_text()); names={'M_EXACT','R_EXACT'}
parts=[x for x in tree.body if (isinstance(x,ast.FunctionDef) and x.name=='gamma_matrices') or (isinstance(x,ast.Assign) and any(isinstance(t,ast.Name) and t.id in names for t in x.targets))]
ns={'np':np,'Fraction':Fraction};exec(compile(ast.Module(body=parts,type_ignores=[]),str(vpath),'exec'),ns)
r=float(ns['R_EXACT']);M=float(ns['M_EXACT']);gams,g5=ns['gamma_matrices']();I4=np.eye(4,dtype=complex)
D=np.array([(0,1,0,0),(0,0,1,0),(0,0,0,1)]+[(1,*b) for b in product((0,-1),repeat=3)])
F=np.array([(gams[a+1]-r*I4)/2 if a<3 else (gams[0]-I4)/16 for a in range(11)])
B=np.array([(-gams[a+1]-r*I4)/2 if a<3 else (-gams[0]-I4)/16 for a in range(11)])
print('SOURCE_SHA256',hashlib.sha256(src.read_bytes()).hexdigest(), 'V61_SHA256',hashlib.sha256(vpath.read_bytes()).hexdigest(),flush=True)
def blocks(n,k,mm,poly=False):
    pp=np.asarray([(np.pi*(2*t+1)/n,*[2*np.pi*j/n for j in b]) for t in range(n) for b in product(range(n),repeat=3)])
    H=np.zeros((len(mm),11,11),complex)
    for pos in range(0,len(pp),4096):
        uu=pp[pos:pos+4096]@D.T-(D@k)[None,:]/2; vv=uu+(D@k)[None,:]
        eu=np.exp(1j*uu);ev=np.exp(1j*vv);P=len(uu)
        X=(3*r+1-M)*np.broadcast_to(I4,(P,4,4)).copy();Y=X.copy()
        X+=np.einsum('jab,pj->pab',F,eu)+np.einsum('jab,pj->pab',B,eu.conj())
        Y+=np.einsum('jab,pj->pab',F,ev)+np.einsum('jab,pj->pab',B,ev.conj())
        X=g5@X;Y=g5@Y
        ex=np.einsum('pab,pba->p',X,X).real/4;ey=np.einsum('pab,pba->p',Y,Y).real/4
        J=1j*np.einsum('ab,pjbc->pjac',g5,F[None,:,:,:]*eu[:,:,None,None]-B[None,:,:,:]*ev.conj()[:,:,None,None])
        W=-np.einsum('ab,pjbc->pjac',g5,F[None,:,:,:]*eu[:,:,None,None]+B[None,:,:,:]*eu.conj()[:,:,None,None])
        T=np.einsum('pab,pjbc,pcd->pjad',Y,J,X,optimize=True)
        C=np.einsum('pjab,pkab->pjk',T,J.conj()).reshape(P,121)
        V=np.einsum('pjab,pkab->pjk',J,J.conj()).reshape(P,121)
        U=np.einsum('pab,pjba->pj',X,W)
        if poly:
            assert min(ex.min(),ey.min())>=.25
            ell=np.arange(len(mm));ax=1/(ex+.18);ay=1/(ey+.18)
            gx=ax[:,None]*(-.18*ax[:,None])**ell
            gy=ay[:,None]*(-.18*ay[:,None])**ell
            z=np.zeros_like(gx)
            for l in ell: z[:,l]=np.sum(gx[:,:l+1]*gy[:,l::-1],axis=1)
            mz=.18*(z+np.column_stack((np.zeros(P),z[:,:-1])))
            H+=((z.T@C)-(mz.T@V)).reshape(-1,11,11)
            H[:,np.arange(11),np.arange(11)]-=gx.T@U
        else:
            dx=ex[:,None]+mm;dy=ey[:,None]+mm;z=1/(dx*dy)
            H+=((z.T@C)-(z.T@V)*mm[:,None]).reshape(-1,11,11)
            H[:,np.arange(11),np.arange(11)]-=(1/dx).T@U
    H*=16/len(pp);return (H+H.conj().transpose(0,2,1))/2
for n,step in [(20,.1),(24,.05)]:
 k=np.array([step/2,step,0,0]);g=1-np.exp(-1j*D@k);N=null_space(g.conj()[None,:]);row=np.zeros(11,complex);lookup={tuple(d):i for i,d in enumerate(D)}
 for i in range(3,11):
  j=lookup[tuple(np.r_[1,-1-D[i,1:]])];row[i]+=1/16;row[j]+=np.exp(-1j*D[i]@k)/16
 assert abs(row@g)<1e-13
 b=N.conj().T@row.conj();A=N.conj().T@blocks(n,k,np.array([0.]))[0]@N; eig=np.linalg.eigvalsh(A); assert eig.min()>0
 response=4*np.pi/(step**2*np.vdot(b,np.linalg.solve(A,b)).real)
 print('grid',n,'step',step,'min eigenvalue per moving mode',eig.min(),'alpha inverse per moving mode',response,'168 structural',168*response,'172 dark',172*response,'196 native',196*response,flush=True)
