import numpy as np
from pathlib import Path
ns={'__file__':__file__};exec(Path(__file__).with_name('all_windings.py').read_text().split('inds=[next')[0],ns)
Q,bands,T,oms,hs,N=[ns[x] for x in ('Q','bands','T','oms','hs','N')]; g=ns['ns0']['ns']; fc=np.array([g['points'][f].mean(axis=0) for f in g['faces']]); S=np.zeros((8,8))
for shift in range(3):
 for signs in [(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]:
  dst=np.roll(fc,shift,axis=1)*signs; perm=np.linalg.norm(dst[:,None]-fc[None,:],axis=-1).argmin(axis=1);P=np.zeros((20,20));P[perm,np.arange(20)]=1;S+=Q.T@P@Q/12
cross=0.; equiv=0.; ranks=[]; deviation=0.
for i,j in T:
 B=T[i,j].reshape(8,-1); G=B@B.T;cross=max(cross,np.linalg.norm(G[:4,4:]));equiv=max(equiv,np.linalg.norm(G@S-S@G))
 for s in range(2):
  sl=slice(4*s,4*s+4);P=S[sl,sl];R=np.eye(4)-P;M=G[sl,sl]; a=np.trace(P@M);b=np.trace(R@M)/3;deviation=max(deviation,np.linalg.norm(M-a*P-b*R))
assert max(equiv,deviation)<1e-10 and cross>1e-4
print('all active band blocks cross',cross,'A4 commutator',equiv,'singlet/triplet reduction residual',deviation)
for s,i,j,k,l in [(0,1,4,7,11),(1,2,2,9,9)]:
 sl=slice(4*s,4*s+4);P=S[sl,sl];R=np.eye(4)-P;B=T[i,j][sl].reshape(4,-1)/np.sqrt(2*N*hs[s,18]*oms[i,k]*oms[j,l]);G=B@B.T
 print('near-resonant singlet/triplet coupling',s,np.sqrt(np.trace(P@G)),np.sqrt(np.trace(R@G)/3))
print('PASS')
