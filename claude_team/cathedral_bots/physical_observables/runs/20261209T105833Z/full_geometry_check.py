# Diagnostic: execute only definitions/geometry prefix of exact NOV7 package.
# The frozen rail is defined by source but not used in this geometric evaluation.
import sys, runpy, pathlib, hashlib
import numpy as np
src=pathlib.Path(sys.argv[1]); text=src.read_text(); scope={'__file__':str(src)}
exec(compile(text.split('rng=np.random.default_rng(20261107)')[0],str(src),'exec'),scope)
# Reconstruct the original Q101 discrete ground words in NOV7 vertex ordering.
from itertools import product
p=scope['points']; C=scope['C']; E=scope['Eglobal']; I=scope['Iico']; edges=scope['ico']['b1']; pairs=[tuple(np.flatnonzero(edges[:,k])) for k in range(edges.shape[1])]; words=np.array(list(product((-1,1),repeat=12))); M=words.sum(1); cost=sum(words[:,i]*words[:,j] for i,j in pairs)-scope['phi']*abs(M); g=words[(abs(cost-cost.min())<1e-10)&(M==4)]; assert len(g)==30
V=g@I@E.T; N=scope['N']; theta=scope['theta']; t=np.full(N,theta); r=scope['r']; k=2*np.pi*np.arange(N)/N; m=int(np.argmin(2-2*np.cos(k-theta))); phase=np.exp(1j*k[m]*np.arange(N)); vals=[]
for x in V:
 z=np.zeros((N,190),complex)
 for name in scope['names']:
  d=scope['geom'][name]; o=d['offset']; nv=d['V']; q=d['v_offset']; z[:,o:o+nv]=phase[:,None]*x[None,q:q+nv]
 vals.append(scope['geom_energy'](z,t))
print('NOV7 SHA256',hashlib.sha256(src.read_bytes()).hexdigest()); print('all-five lifted orbit geometric energies min/max/spread',min(vals),max(vals),np.ptp(vals)); print('sorted energies',np.round(sorted(vals),10).tolist()); print('no hidden entropy, Delta or mass targets evaluated')
from scipy.linalg import eigh
P=scope['Iico'][:,:3]@scope['Iico'][:,:3].T # whitening is block diagonal by inversion parity
P=(P+P.T)/2; K=(np.linalg.norm(p[:,None]+p[None,:],axis=2)<1e-10).astype(float); Pp=(np.eye(12)-K)/2-P
B=eigh(P)[1][:,-3:]; D=eigh(Pp)[1][:,-3:]; Pl=I@I.T; f=(g@Pl.T@C.T)**2; yy=np.einsum('vi,xv,vj->xij',B,f@C,D); u,s,vh=np.linalg.svd(yy); res=np.einsum('xik,xjk->xkij',u,u); sel=np.flatnonzero(np.array(vals)<min(vals)+1e-8)
print('lowest lifted configurations',len(sel),'mean residue eigenvalues',np.linalg.eigvalsh(res[sel].mean(0))); print('selected singulars',s[sel[0]]); print('lowest residue distinctness max deviation from I/3',np.max(abs(res[sel].mean(0)-np.eye(3)/3)))
