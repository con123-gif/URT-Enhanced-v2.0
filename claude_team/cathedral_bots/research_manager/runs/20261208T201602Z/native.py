import sys,pathlib,numpy as np,networkx as nx,hashlib,math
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
raw=p.read_text();d={'old':old,'charge':charge,'math':math,'np':np,'sp':old['sp'],'lcm':lcm,'Counter':Counter,'Fraction':Fraction};exec(raw[raw.index('V=old["v"]'):raw.index('# Q124 U96 links')],d)
n=len(d['masks']);assert n==444
masks=np.array(d['masks']); assert len(d['links'])==1032
axis=np.asarray(charge['Wcoef'],float);axis=axis[:,:,0]+float(charge['phi'])*axis[:,:,1];axis=axis[masks];axis/=np.linalg.norm(axis,axis=1)[:,None]
sigma=np.asarray([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]]);S=np.einsum('xi,ijk->xjk',axis,sigma);u=np.linalg.eigh(S)[1][:,:,1]
idx=np.array([(i,j) for i,j,b in d['links']]);i,j=idx.T
J=np.array([float(a)+math.sqrt(5)*float(b) for a,b in d['jfield'].values()]);assert list(d['jfield'])==list(map(tuple,idx))
U=np.einsum('ij,ij->i',u[i].conj(),u[j])*np.sqrt(2/(1+np.einsum('ij,ij->i',axis[i],axis[j])))
assert np.max(abs(abs(U)-1))<1e-12
Hs=[]
for z in [np.ones(len(i)),U]:
 H=np.zeros((n,n),complex);H[i,j]=1j*J*z;H[j,i]=H[i,j].conj();Hs.append(H)
G0=nx.Graph();G0.add_nodes_from(range(n));G0.add_edges_from((int(x),int(y)) for x,y,w in zip(i,j,J) if abs(w)>1e-12)
components=list(map(lambda c:np.array(sorted(c)),nx.connected_components(G0)))
# Use the exact Q101 source numerator (Q125 rational denominator D**2).
fa=np.array(d['fa'],float);fb=np.array(d['fb'],float)
f=(fa+np.sqrt(5)*fb)/d['D']**2
h3=f@np.array(old['P3'],float);h5=f@np.array(old['P5'],float)
assert np.linalg.norm(f-(np.array(charge['words'])[masks]@np.array(old['Pl'],float)@np.array(old['C'],float).T)**2)<1e-10
print('components',Counter(map(len,components)), 'nullities',[sum(abs(eigh(H,eigvals_only=True))<1e-8) for H in Hs]);print('source squared norms P3 P5',np.unique(np.round(np.sum(h3*h3,axis=1),10),return_counts=True),np.unique(np.round(np.sum(h5*h5,axis=1),10),return_counts=True))
