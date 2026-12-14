from pathlib import Path
exec(Path(__file__).with_name('word_projection.py').read_text().split('# Q161 raw')[0])
# X is dodecahedral vertex-edge incidence. A constant modulus complex vector in ker X
# necessarily has the three cubic roots of unity on each incident triple, up to a phase.
# Connectedness propagates the same root set to all edges. Classify modulo global phase.
triangles=[list(t) for t in tri];neighbors=[set(j for t in triangles if i in t for j in t if j!=i) for i in range(30)]
color=[-1]*30;color[0]=0;solutions=[]
def solve():
 un=[i for i in range(30) if color[i]<0]
 if not un:solutions.append(tuple(color));return
 def available(i):return set(range(3))-{color[j] for j in neighbors[i]}
 i=min(un,key=lambda k:(len(available(k)),-sum(color[j]>=0 for j in neighbors[k]),k))
 for c in sorted(available(i)):
  color[i]=c;solve();color[i]=-1
solve();assert len(solutions)==len(set(solutions));assert all(len(set(c[i] for i in t))==3 for c in solutions for t in tri)
def canon(c):return tuple((x-c[0])%3 for x in c)
remaining=set(solutions);orbits=[]
while remaining:
 c=min(remaining);orb={canon(tuple(c[i] for i in p)) for p in perms};assert orb<=remaining;orbits.append((c,len(orb),len([p for p in perms if canon(tuple(c[i] for i in p))==c])));remaining-=orb
print('constant-modulus complex states mod global phase',len(solutions));print('A5 projective orbit sizes',Counter(x[1] for x in orbits));print('stabilizers',Counter(x[2] for x in orbits));print('first coloring',solutions[0]);print('conjugation same orbit count',sum(canon(tuple(-x for x in c)) in {canon(tuple(c[i] for i in p)) for p in perms} for c,_,_ in orbits),'of',len(orbits));
# Exact Q161 source expectation zero follows from group averaging on uniform p (no invariant in 4,5).
# Direct check for actual 3x3 numerical channels, and contrast diagonal norm expectation.
exec(Path(__file__).with_name('word_projection.py').read_text().split('# Q161 raw')[1].split("for label,state in [('single',a/s.sqrt(a.dot(a)))")[0].split('\n',1)[1])
print('uniform source mean HS norms',np.linalg.norm(Ys.mean(axis=0),axis=(1,2)));print('expectation of squared per-word source norm',np.sum(Ys**2,axis=(2,3)).mean(axis=0))
