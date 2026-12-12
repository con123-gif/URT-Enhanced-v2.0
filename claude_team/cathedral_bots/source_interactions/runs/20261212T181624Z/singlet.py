# Exact compact SU(3) x U(1) neutral Fock singlets, conditional on registry and CAR.
from itertools import combinations
from math import comb
# integer electromagnetic charges 3q; fundamental weights in simple-coroot coordinates.
w=[(1,0),(-1,1),(0,-1)]
def check(n,k):
 labels=[]; ix={}
 for f in range(n):
  for p in (1,-1):
   for s,q in [('e',-3),('u',2),('d',-1)]:
    for c in range(1 if s=='e' else 3):
     i=len(labels); ix[f,p,s,c]=i; labels.append((f,p,s,c,p*q,(0,0) if s=='e' else tuple(p*x for x in w[c])))
 dom=[a for a in combinations(range(len(labels)),k) if sum(labels[i][4] for i in a)==0 and all(sum(labels[i][5][j] for i in a)==0 for j in (0,1))]
 # Common kernels of raising E12,E23 on weight-zero: exactly SU3-invariant in a unitary finite rep.
 # Integer Gaussian elimination mod p gives lower rank; explicit invariants give matching upper rank.
 rows={}
 for col,a in enumerate(dom):
  for r in (0,1):
   for j,i in enumerate(a):
    f,p,s,c,_,_=labels[i]
    if s=='e' or c!=(r+1 if p==1 else r):continue
    to=ix[f,p,s,r if p==1 else r+1]
    if to in a:continue
    b=list(a); b[j]=to; sign=p*(-1)**sum((b[t]>b[u]) for t in range(k) for u in range(t+1,k)); key=(r,tuple(sorted(b)))
    row=rows.setdefault(key,{});row[col]=row.get(col,0)+sign
 piv={};P=1009
 for row in rows.values():
  row={i:v%P for i,v in row.items() if v%P}
  while row:
   i=min(row); v=row[i]
   if i not in piv:piv[i]={j:x*pow(v,-1,P)%P for j,x in row.items()};break
   for j,x in piv[i].items():
    val=(row.get(j,0)-v*x)%P
    if val:row[j]=val
    elif j in row:del row[j]
 null=len(dom)-len(piv); expected=3*n*n if k==2 else n*n*(n+1)+2*n**3
 assert null==expected
 print('n,k,weight-zero dim,modular rank,singlets',n,k,len(dom),len(piv),null)
for n in (1,2,3):
 for k in (2,3):check(n,k)
for n in (3*112,3*84,3*196):print('native n',n,'EM+colour pairs',3*n*n,'charged-only neutral cubic',n*n*(n+1)+2*n**3)
