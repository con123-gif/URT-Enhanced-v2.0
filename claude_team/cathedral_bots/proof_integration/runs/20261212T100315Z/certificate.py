"""Conditional exact parent-tree interpolation witness and finite Gibbs-route diagnostic.
Run python certificate.py nov7.py after replay.py. No fitted or target parameters.
"""
import replay as r
import sympy as sp
import numpy as np
import itertools,math
from scipy.special import logsumexp
L=sp.Matrix((r.geo['b1']@r.geo['b1'].T).astype(int)); V=sp.Matrix.hstack(*(L-2*sp.eye(20)).nullspace())
rows=[3,5,6,9,13];sel=[r.sites[i] for i in rows];assert V[rows,:].det()==-1
assert all(r.dist[i]==7 and len(r.parents[i])==3 for i in sel)
assert (107 in [j for j,*_ in r.parents[r.sites[7]]] and 77 in [j for j,*_ in r.parents[107]])
fixed={i:r.parents[i][0] for i in r.order[1:] if i not in sel}
for i,j in [(r.sites[7],107),(107,77)]:fixed[i]=next(p for p in r.parents[i] if p[0]==j)
anc=set(r.sites);stack=list(anc)
while stack:
 i=stack.pop()
 for j,*_ in r.parents[i]:
  if j not in anc:anc.add(j);stack.append(j)
prob=sp.prod(sp.Rational(r.counts[j],r.counts[i]) for i,(j,*_) in fixed.items() if i in anc)
print('exact rows',rows,'det',V[rows,:].det(),'event probability',prob,'float',float(prob))
F=(r.P[0]+r.P[1])@r.F; print('chosen support min',min(np.linalg.norm(F[:,r.pairs.index((i,j))]) for i,j in itertools.combinations_with_replacement(rows,2)))
for scale in [.1,1.]:
 A=scale*np.sin(np.arange(len(r.links))*np.sqrt(2));phase=np.exp(1j*A);Gs=np.zeros((15,15),complex);maps=[];ps=[];qvalues=[]
 for opt in itertools.product(range(3),repeat=5):
  ch=dict(fixed);ch.update({i:r.parents[i][k] for i,k in zip(sel,opt)});q=np.ones(190,complex);p=1.
  for i in r.order[1:]:
   j,l,sgn=ch[i];q[i]=q[j]*phase[l]**sgn
   if i in sel:p*=r.counts[j]/r.counts[i]
  qp=np.array([q[r.sites[i]]*q[r.sites[j]] for i,j in r.pairs]);M=(F*qp)@r.B;Gs+=p*M.conj().T@M;maps.append([(P@r.F*qp)@r.B for P in r.P]);ps.append(p);qvalues.append(q[sel])
 ps=np.array(ps);assert abs(ps.sum()-1)<1e-14
 eig=np.linalg.eigvalsh(Gs);qs=np.array(qvalues);vander=[]
 for i in range(5):
  v=np.unique(qs[:,i]);assert len(v)==3;vander.append(np.linalg.svd(np.stack([np.ones(3),v,v*v],1),compute_uv=False)[-1])
 wmin=np.linalg.svd(r.W[rows,:],compute_uv=False)[-1];fmin=min(np.linalg.norm(F[:,r.pairs.index((i,j))]) for i,j in itertools.combinations_with_replacement(rows,2));lb=ps.min()*np.prod(vander)**2*fmin**2*wmin**4/2
 print('scale',scale,'conditional Gram minimum',eig[0],'Vandermonde bound',lb,'unconditional bound',lb*float(prob));assert eig[0]>lb>0
 a=np.array([1,2j,3,-1j,2],complex);a/=np.linalg.norm(a);b=np.array([a[k]*a[l]*(1 if k==l else np.sqrt(2)) for k,l in r.bp]);pows=np.array([[np.linalg.norm(M@b)**2 for M in pair] for pair in maps]);N=r.N;R=r.R
 def calc(psi):
  ang=(2*psi-2*np.pi*6)/N;A=np.array([18.,16.])+R*(2-2*np.cos(ang));Ap=R*4*np.sin(ang)/N;App=R*8*np.cos(ang)/N**2
  E=N*pows@(1/4-1/(2*A));J=N/2*pows@(Ap/A**2);H=N/2*pows@(App/A**2-2*Ap**2/A**3)
  lnw=np.log(ps)-E;z=logsumexp(lnw);w=np.exp(lnw-z);p=(w@pows)/A**2
  return np.array([-z,w@J,w@H-np.dot(w,(J-w@J)**2),p[1]/p.sum(),ps@E,ps@J,ps@H,np.sum(w*np.log(w/ps)),np.dot(w,(J-w@J)**2)])
 z=calc(.7);h=1e-4;zp=calc(.7+h);zm=calc(.7-h);assert abs((zp[0]-zm[0])/(2*h)-z[1])<1e-10;assert abs((zp[1]-zm[1])/(2*h)-z[2])<1e-10
 print('annealed vs prior F J H frac E J H KL VarJ',z)
