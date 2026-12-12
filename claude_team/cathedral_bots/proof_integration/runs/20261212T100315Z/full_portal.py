"""Full 50-input quartic recurrence by independence of the five declared solid subtrees."""
import replay as r
import numpy as np
from itertools import combinations_with_replacement
from math import factorial
groups=[r.verts[r.g['geom'][s]['v_offset']:r.g['geom'][s]['v_offset']+r.g['geom'][s]['V']] for s in r.g['names']]
ancestors=[]
for group in groups:
 a=set(group)-{0};stack=list(a)
 while stack:
  i=stack.pop()
  for j,*_ in r.parents[i]:
   if j and j not in a:a.add(j);stack.append(j)
 ancestors.append(a)
assert all(not a&b for i,a in enumerate(ancestors) for b in ancestors[:i])
z=(np.cos(np.arange(190)*np.sqrt(2))+1j*np.sin(np.arange(190)*np.sqrt(3)));z/=np.linalg.norm(z);v=z[r.verts]
for scale in [0.,.1,1.]:
 A=scale*np.sin(np.arange(len(r.links))*np.sqrt(2));key,shared,ind,steps=r.moments(A)
 for law,fun in [('tree',lambda k:shared(key(k))),('independent',ind)]:
  combined=np.zeros((3,3,20,20),complex);combined[0,0]=1
  for solid,group in enumerate(groups):
   ids=[r.verts.index(i) for i in group];w=r.X[:,ids]*v[ids];tuples=[list(combinations_with_replacement(range(len(group)),p)) for p in range(3)]
   coeff=[]
   for p in range(3):
    coeff.append(np.array([np.prod(w[:,t],axis=1)*(2 if p==2 and t[0]!=t[1] else 1)/factorial(p) for t in tuples[p]]).T)
   local=np.empty_like(combined)
   for p in range(3):
    for q in range(3):
     M=np.array([[fun(tuple((group[i],1) for i in t)+tuple((group[j],-1) for j in u)) for u in tuples[q]] for t in tuples[p]])
     local[p,q]=coeff[p]@M@coeff[q].conj().T
   nxt=np.zeros_like(combined)
   for p in range(3):
    for q in range(3):
     nxt[p,q]=sum(combined[i,j]*local[p-i,q-j] for i in range(p+1) for j in range(q+1))
   combined=nxt
  h=2*combined[2,0][:,0];G=4*combined[2,2];assert np.max(abs(G-G.conj().T))<1e-11;assert np.linalg.eigvalsh(G-np.outer(h,h.conj())).min()>-1e-11
  means=[P@h for P in r.P];power=[np.trace(P@G).real for P in r.P];mu=[np.vdot(x,x).real for x in means]
  if scale==0:
   f=(r.X@v)**2;assert np.linalg.norm(f-h)<1e-12;assert np.linalg.norm(G-np.outer(f,f.conj()))<1e-12
  a=np.array([1,2j,3,-1j,2],complex);a/=np.linalg.norm(a);b=np.array([a[k]*a[l]*(1 if k==l else np.sqrt(2)) for k,l in r.bp]);M=[np.outer(x,b.conj()) for x in means];GG=[p*np.outer(b,b.conj()) for p in power]
  print('scale',scale,law,'full portal mu',mu,'power',power,'coord',r.clock(M,GG,.7,3,'frozen'),'refresh',r.clock(M,GG,.7,3,'refresh'))
  if scale==1 and law=='tree':
   rng=np.random.default_rng(20261212);n=32000;qs=np.ones((n,190),complex)
   for i in r.order[1:]:
    st=steps[i];opt=rng.choice(len(st),n,p=[p for j,p,u in st])
    for k,(j,p,u) in enumerate(st):
     mask=opt==k;qs[mask,i]=qs[mask,j]*u
   f=((qs[:,r.verts]*v)@r.X.T)**2
   for j,P in enumerate(r.P):
    obs=np.sum(abs(f@P.T)**2,axis=1);se=obs.std(ddof=1)/np.sqrt(n);print('MC full',j,obs.mean(),se,'exact',power[j]);assert abs(obs.mean()-power[j])<6*se
