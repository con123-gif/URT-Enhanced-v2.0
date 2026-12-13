"""Integer coframe reflection/translation check, no mass or numerical coupling.
Verifies the two-step automorphism used in the OS compact-limit theorem.
"""
from itertools import product
D=[(0,1,0,0),(0,0,1,0),(0,0,0,1)]+[(1,*b) for b in product((0,-1),repeat=3)]
def run(nt,L):
 def red(x):
  q,t=divmod(x[0],nt);return (t,*((y+q*nt//2)%L for y in x[1:]))
 def R(x,s):return red((2*s-x[0],*(y+x[0]-s for y in x[1:])))
 def T(x,n=1):return red((x[0]+2*n,*(y-n for y in x[1:])))
 def plus(x,d):return tuple(a+b for a,b in zip(x,d))
 vs=list(product(range(nt),*[range(L)]*3));checked=0
 for x in vs:
  assert R(R(x,0),0)==x and R(R(x,1),1)==x
  assert R(x,1)==T(R(x,0)) and R(T(x),1)==R(x,0)
  assert R(T(x),0)==T(R(x,0),-1)
  assert T(x,nt//2)==x
  if x[0] in (0,nt//2):assert R(x,0)==x
  for d in D:
   y=red(plus(x,d));a,b=R(x,0),R(y,0)
   if d[0]==0:assert red(plus(a,d))==b
   else:assert red(plus(b,(1,*(-v-1 for v in d[1:]))))==a
   assert red(plus(T(x),d))==T(y)
   checked+=1
 print('Nt L vertices directed links exact',nt,L,len(vs),checked)
for nt,L in [(4,2),(6,2),(6,3),(8,4),(10,5)]:run(nt,L)
