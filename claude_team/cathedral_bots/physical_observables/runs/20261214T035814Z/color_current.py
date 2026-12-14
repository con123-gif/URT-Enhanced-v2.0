from pathlib import Path
exec(Path(__file__).with_name('word_projection.py').read_text().split('# Q161 raw')[0])
exec(Path(__file__).with_name('color_dark.py').read_text().split('# X is dodecahedral')[1].split('# Exact Q161 source')[0].split('\n',1)[1])
from collections import Counter
for i,(c,_,_) in enumerate(orbits):
 conj=canon(tuple(-x for x in c));partners=[j for j,(d,_,_) in enumerate(orbits) if conj in {canon(tuple(d[k] for k in p)) for p in perms}];assert len(partners)==1
 st=[p for p in perms if canon(tuple(c[k] for k in p))==c]
 print('orbit',i,'conjugate orbit',partners[0],'phase character histogram',Counter(c[p[0]] for p in st))
 J=s.Matrix(30,30,lambda a,b: A[a,b]*({0:0,1:1,2:-1}[(c[a]-c[b])%3]));assert J.T==-J and J*s.ones(30,1)==s.zeros(30,1)
 print('current signed entries',Counter(J),'triangle ordered circulation counts',Counter(J[a,b]+J[b,d]+J[d,a] for a,b,d in tri),'divergence exactly zero')
 om=(-1+s.I*s.sqrt(3))/2;psi=s.Matrix([s.expand(om**k) for k in c]);assert (A*psi+2*psi).applyfunc(s.simplify)==s.zeros(30,1)
 cc=canon(tuple(-x for x in c)); JJ=s.Matrix(30,30,lambda a,b:A[a,b]*({0:0,1:1,2:-1}[(cc[a]-cc[b])%3]));assert JJ==-J
print('all four orbit reps exact; conjugate Jacobian rank equality because real parts equal, imaginary parts negated after global phase/rotation')
