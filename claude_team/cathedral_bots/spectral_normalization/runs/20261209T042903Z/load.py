import sys,runpy,numpy as np, pathlib, hashlib
from scipy.sparse.csgraph import connected_components
from scipy.sparse import csr_matrix
root=pathlib.Path(sys.argv[1]); src=root/'research_archive/2026-11-15_q125_native_hidden_charged_join/Q125_NATIVE_WEDGE_CHARGED_COUPLING.py'
raw=src.read_text().split('# The original 48-site/192-spinor/528-link')[0]; d={'__file__':str(src),'__name__':'native'}; exec(compile(raw,str(src),'exec'),d)
n=444; R=np.zeros((n,n),complex);L=R.copy(); S=d['S'];axis=d['axis'];eig=np.array([np.linalg.eigh(s)[1][:,1] for s in S]);
for i,j,bit in d['links']:
 a,b=d['jfield'][i,j];cur=float(a)+np.sqrt(5)*float(b);U=(np.eye(2)+S[i]@S[j])/np.sqrt(2*(1+axis[i]@axis[j]));z=np.vdot(eig[i],U@eig[j]);R[i,j]=1j*cur;L[i,j]=1j*cur*z;R[j,i]=R[i,j].conjugate();L[j,i]=L[i,j].conjugate()
f=(np.array(d['fa'],float)+np.sqrt(5)*np.array(d['fb'],float))/d['D']**2; P=np.array(d['P3']+d['P5'],float);rv=np.sum((f@P)**2,axis=1)
E=d['charge']['H'][d['masks']];
gs=[]
for beta in (0.,3.):
 g=rv.copy()
 for i,j,bit in d['links']:
  w=1/(13*(1+np.exp(beta*(E[j]-E[i]))));wr=1/13-w;g[i]+=w*(rv[j]-rv[i]);g[j]+=wr*(rv[i]-rv[j]);
 assert np.min(g)>0;gs.append(np.sqrt(g))
print('components',np.unique(np.bincount(connected_components(csr_matrix(abs(R)>1e-10),directed=False)[1]),return_counts=True));print('g min/max',[(min(g),max(g)) for g in gs]);print('source SHA256',hashlib.sha256(src.read_bytes()).hexdigest());np.savez('native.npz',R=R,L=L,gs=gs,rv=rv)
