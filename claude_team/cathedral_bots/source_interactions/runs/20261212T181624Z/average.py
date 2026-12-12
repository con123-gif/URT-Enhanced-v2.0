# Exact polynomial-chaos formula, numerical static geometry covariance, no fit.
import sys,runpy,hashlib,itertools,math
from pathlib import Path
import numpy as np
from scipy.linalg import eigvalsh
from scipy.sparse import coo_matrix
import networkx as nx
z=runpy.run_path(str(Path(__file__).with_name('fluct.py')));globals().update({k:v for k,v in z.items() if not k.startswith('__')})
nov=Path(sys.argv[2]);raw=nov.read_text().split('# Original six-bit')[0];raw='\n'.join(l for l in raw.splitlines() if not l.startswith(('Delta=','eta=','theta=')))
ns={};exec(compile(raw,str(nov),'exec'),ns);print('NOV7 sha256',hashlib.sha256(nov.read_bytes()).hexdigest(),flush=True)
K=ns['D']@ns['D']+ns['Cbridge']; Vidx=[i for g in ns['geom'].values() for i in range(g['offset'],g['offset']+g['V'])];K=K[np.ix_(Vidx,Vidx)]
Plinear=ns['Plinear']; assert np.linalg.norm(Plinear@Plinear.T-np.array(d['Pl'],float))<1e-12
I=ns['Iico']; cov=I.T@Plinear@np.linalg.pinv(K,hermitian=True)@Plinear.T@I; e,U=np.linalg.eigh(cov);assert min(e)>0
print('one-slice projected static covariance eigenvalues',e,flush=True)
B=C@I@(U*np.sqrt(e)); F0=X*X; f1=[2*X*B[:,a] for a in range(8)]; f2=[[np.broadcast_to(B[:,a]*B[:,b],X.shape) for b in range(8)] for a in range(8)]
L=np.array([(jvals(f,F0)+jvals(F0,f))/2 for f in f1]);Q=np.empty((8,8,len(links)));T=np.empty((8,8,8,len(links)))
for a,b in itertools.product(range(8),repeat=2):Q[a,b]=(jvals(f2[a][b],F0)+jvals(F0,f2[a][b])+(jvals(f1[a],f1[b])+jvals(f1[b],f1[a]))/2)/2
for a,b,c in itertools.product(range(8),repeat=3):
 T[a,b,c]=sum(jvals(f2[i][j],f1[k])+jvals(f1[k],f2[i][j]) for i,j,k in [(a,b,c),(a,c,b),(b,c,a)])/6
assert np.max(abs(T-T.transpose(1,0,2,3)))<1e-10
rng=np.random.default_rng(20261212); u=rng.normal(size=8)
assert np.max(abs(base+u@L+np.einsum('a,b,abe->e',u,u,Q)+np.einsum('a,b,c,abce->e',u,u,u,T)-coeff(X,B@u)[0]*0-coeff(X+B@u,np.zeros(20))[0]/2))<1e-9
# All outer-contact support and its bipartite maximum matching: any common source, center flips vanish.
g=nx.Graph();g.add_nodes_from(range(N));g.add_edges_from((i,j) for i,j,k in links if k<12);even=[i for i,m in enumerate(d['masks']) if int(m).bit_count()%2==0]; matching=nx.algorithms.bipartite.maximum_matching(g,top_nodes=even)
print('outer-only graph',g.number_of_edges(),'components',sorted(map(len,nx.connected_components(g))),'matching',len(matching)//2,'nullity floor per chirality',N-len(matching),flush=True)
# Normalized static real Gaussian in one slice or constant across 24 flat-clock slices.
# This is NOT the interacting matter measure, merely a test of two distinct ensembles.
def ms(v,p):
 w=1j*v*p;return coo_matrix((np.r_[w,w.conj()],(np.r_[ii,jj],np.r_[jj,ii])),shape=(N,N)).tocsr()
for n in (1,24):
 l=L/np.sqrt(n);q=Q/n;t=T/n**1.5;c0=base+np.einsum('aae->e',q);c1=l+3*np.einsum('abbe->ae',t)
 seq=[(c0,1)]+[(v,1) for v in c1]+[(q[a,b],2*(1 if a==b else 2)) for a in range(8) for b in range(a,8)]+[(t[a,b,c],6*math.factorial(3)//math.prod(math.factorial([a,b,c].count(k)) for k in set([a,b,c]))) for a in range(8) for b in range(a,8) for c in range(b,8)]
 for tag,p in [('R',np.ones(len(links))),('L',phase)]:
  G=np.zeros((N,N),complex)
  for v,w in seq:
   H=ms(v,p);G+=w*(H@H).toarray()
  es=eigvalsh(G);print('static slices',n,tag,'mean-square min/max',es[0],es[-1],'trace',es.sum(),'inverse traces',[(E,float(np.sum(1/(E+es)))) for E in (.1,1,10)],flush=True)
  assert min(es)>0
# A frozen random background still has protected zero modes; no common zero is NOT a physical gap.
for k in range(3):
 v=coeff(X+B@rng.normal(size=8),np.zeros(20))[0]/2
 print('frozen draw',k,'nonzero edges',sum(abs(v)>1e-9),'zeros R,L',*[sum(abs(eigvalsh(ms(v,p).toarray()))<1e-8) for p in (np.ones(len(links)),phase)],flush=True)
