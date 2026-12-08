"""Q124 coherent detailed-balance transfer + native signed current, no fitted input.
Usage: OPENBLAS_NUM_THREADS=1 python -u certificate.py ROOT
ROOT: checkout of newtons-cathedral, or final_selection/charged_native from the native charge archive.
"""
import sys, pathlib, numpy as np, networkx as nx, hashlib, math
from collections import Counter
from math import lcm
from fractions import Fraction
from scipy.linalg import eigh
root=pathlib.Path(sys.argv[1]).resolve(); archive=root/'research_archive'
p=archive/'2026-11-15_q125_native_hidden_charged_join/Q125_NATIVE_WEDGE_CHARGED_COUPLING.py'
p101=archive/'2026-11-14_q101_moving_arf/MOVING_ARF_DERIVATION.py'
p124=archive/'2026-11-14_q124_charged_barrier_extension/Q124_NATIVE_CHARGED_BARRIER.py'
for src in [p,p101,p124]:print(src.name,hashlib.sha256(src.read_bytes()).hexdigest())
s=p101.read_text();old={};exec(s.split('# Exact enumeration:')[0],old)
exec(s[s.index('# Exact native hidden face geometry.'):s.index('# All-five geometry:')],old)
exec(s[s.index('# Exact Iico Iico^T'):s.index('Pl=sp.simplify(P3v+P5v)')+len('Pl=sp.simplify(P3v+P5v)')],old)
charge={};exec(p124.read_text().split('W=words@xyz')[0],charge)
# Original Q125 exact signed wedge formula and original Q124 contact graph.
raw=p.read_text();d={'old':old,'charge':charge,'math':math,'np':np,'sp':old['sp'],'lcm':lcm,'Counter':Counter,'Fraction':Fraction};exec(raw[raw.index('V=old["v"]'):raw.index('# Q124 U96 links')],d)
n=len(d['masks']);assert n==444
masks=np.array(d['masks']); assert len(d['links'])==1032
axis=np.asarray(charge['Wcoef'],float);axis=axis[:,:,0]+float(charge['phi'])*axis[:,:,1];axis=axis[masks];axis/=np.linalg.norm(axis,axis=1)[:,None]
sigma=np.asarray([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]]);S=np.einsum('xi,ijk->xjk',axis,sigma);u=np.linalg.eigh(S)[1][:,:,1]
G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from((i,j) for i,j,b in d['links']);print('Full graph components',sorted(map(len,nx.connected_components(G))))
idx=np.array([(i,j) for i,j,b in d['links']]);i,j=idx.T
J=np.array([float(a)+math.sqrt(5)*float(b) for a,b in d['jfield'].values()]);assert list(d['jfield'])==list(map(tuple,idx))
U=np.einsum('ij,ij->i',u[i].conj(),u[j])*np.sqrt(2/(1+np.einsum('ij,ij->i',axis[i],axis[j])))
assert np.max(abs(abs(U)-1))<1e-12
# A nontrivial holonomy excludes parallel sections on any connected component containing it.
conn=dict(zip(map(tuple,idx),U));defphase=lambda a,b:conn[a,b] if a<b else conn[b,a].conjugate()
for cc in nx.connected_components(G):
 cycles=nx.cycle_basis(G.subgraph(cc));h=[np.prod([defphase(a,b) for a,b in zip(c,c[1:]+c[:1])]) for c in cycles];k=np.argmax(abs(np.asarray(h)-1));print('Cycle witness',len(cc),len(cycles),[int(masks[x]) for x in cycles[k]],h[k]);assert abs(h[k]-1)>1e-3
Hs=[]
for z in [np.ones(len(i)),U]:
 H=np.zeros((n,n),complex);H[i,j]=1j*J*z;H[j,i]=H[i,j].conj();Hs.append(H)
print('Original chiral nullities',*[sum(abs(eigh(H,eigvals_only=True))<1e-8) for H in Hs])
E=np.asarray(charge['H'])[masks]
E=np.asarray(charge['H'])[masks]
G0=nx.Graph();G0.add_nodes_from(range(n));G0.add_edges_from((int(x),int(y)) for x,y,w in zip(i,j,J) if abs(w)>1e-12)
components=list(map(lambda c:np.array(sorted(c)),nx.connected_components(G0)))
print('Wedge connected component sizes',Counter(map(len,components)))
print('max local H^2',max(np.sum(abs(Hs[0])**2,axis=1)), 'cosine lower bound',1-max(np.sum(abs(Hs[0])**2,axis=1))/(2*13**2))
