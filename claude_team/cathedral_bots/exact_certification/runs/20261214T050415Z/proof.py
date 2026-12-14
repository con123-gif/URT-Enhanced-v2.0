# Requires previous public word.py (V040913Z) adjacent.
import pathlib
exec(pathlib.Path(__file__).with_name('word.py').read_text().split('# ground/ex numerator')[0])
from sympy.polys.matrices import DomainMatrix
FQ=s.QQ.algebraic_field(rt)
dm=lambda M:DomainMatrix.from_Matrix(M).convert_to(FQ).to_dense()
D=2*60**4
j0=5*J0//D;j1=5*J1//D
assert np.all(j0*D==5*J0) and np.all(j1*D==5*J1)
levels=[[],[],[]]
for j,idx in enumerate(ids):
 e,m=map(int,(energy[idx],mag[idx])); ll=[l for l in range(3) if simp(e-phi*m+6+4*phi-l*(rt-1))==0];assert len(ll)==1;levels[ll[0]].append(j)
assert list(map(len,levels))==[30,120,72]
b0,b1=[j[np.ix_(*levels[:2])] for j in (j0,j1)]
c0,c1=[j[np.ix_(*levels[1:])] for j in (j0,j1)]
def field(a,b):return (s.Matrix(a.tolist())+rt*s.Matrix(b.tolist()))/25
A0,A1=b0.T@b0+5*b1.T@b1,b0.T@b1+b1.T@b0
D0,D1=c0@c0.T+5*c1@c1.T,c0@c1.T+c1@c0.T
B=(s.Matrix(b0.tolist())+rt*s.Matrix(b1.tolist()))/5
K=field(b0@b0.T+5*b1@b1.T,b0@b1.T+b1@b0.T)
AA,DD=dm(field(A0,A1)),dm(field(D0,D1));BB=dm(B)
adj=s.eye(30)*4-5*K/64
G=nx.from_numpy_array(np.array(adj,dtype=int));tris=[t for t in nx.enumerate_all_cliques(G) if len(t)==3]
X=s.Matrix([[int(i in t) for i in range(30)] for t in tris]);assert X.T*X==2*s.eye(30)+adj
P=s.eye(30)-X.T*(X*X.T).inv(method='DM')*X
N=(BB*DD*BB.transpose()).to_Matrix();PN=(P*N*P).applyfunc(simp)
lo,hi=s.Rational(86016,25),s.Rational(90112,25)
assert (PN-lo*P)*(PN-hi*P)==s.zeros(30)
Pp=(PN-lo*P)/(hi-lo);Pm=P-Pp
assert Pp*Pp==Pp and Pm*Pm==Pm and s.trace(Pp)==s.trace(Pm)==5
VG=nx.Graph();VG.add_nodes_from(range(12));VG.add_edges_from(edges)
verts=[tuple((int(simp(x).coeff(rt,0)*2),int(simp(x).coeff(rt,1)*2)) for x in v.row(i)) for i in range(12)]
base=list(faces[0]);det0=sg(v[base,:].det());assert det0
rot=[]
for a0 in nx.algorithms.isomorphism.GraphMatcher(VG,VG).isomorphisms_iter():
 p=tuple(a0[i] for i in range(12))
 if sg(v[[p[i] for i in base],:].det())==det0:rot.append(p)
assert len(rot)==60
iden=tuple(range(12));prod=lambda p,q:tuple(p[q[i]] for i in range(12))
def order(p):
 q=p;n=1
 while q!=iden:q=prod(q,p);n+=1
 return n
assert co.Counter(map(order,rot))=={1:1,2:15,3:20,5:24}
p=next(p for p in rot if order(p)==5);C5=[iden]
for _ in range(4):C5.append(prod(C5[-1],p))
A4=[tuple(verts.index(tuple(tuple(sign[h]*x for x in u[(h+k)%3]) for h in range(3))) for u in verts) for k in range(3) for sign in it.product([1,-1],repeat=3) if np.prod(sign)==1]
assert len(set(A4))==12 and all(p in rot for p in A4)
invert=tuple(verts.index(tuple(tuple(-x for x in a0) for a0 in u)) for u in verts)
lookup={tuple(w):i for i,w in enumerate(words)}
def act(p,lev):
 pos={j:i for i,j in enumerate(lev)};pinv=np.argsort(p)
 return [pos[lookup[tuple(words[j,pinv])]] for j in lev]
for p in rot+[invert]:
 ix=act(p,levels[1])
 for A in (A0,A1,D0,D1):assert np.array_equal(A[np.ix_(ix,ix)],A)
 ix=act(p,levels[0])
 for Pj in (Pp,Pm):assert Pj[ix,ix]==Pj
 tr=[sum(Pj[ix[i],i] for i in range(30)) for Pj in (Pp,Pm)]
 assert tr==([-5,5] if p==invert else [{1:5,2:1,3:-1,5:0}[order(p)]]*2)
print('exact split and A5 chars: ranks 5,5; inversion -,+',flush=True)
r,z=s.symbols('r z');polys=[];deriv=[]
r0=3*rt/10-s.Rational(1,2);rc=7-3*rt;L=384*(3+rt)/5;z0=s.Rational(192,5)+576*rt/25
for Pj in (Pp,Pm):
 u=Pj[:,next(i for i in range(30) if Pj[i,i])];cols=[BB.transpose()*dm(u)];idx=0
 while idx<len(cols):
  for T in (AA,DD):
   w=T*cols[idx];V=DomainMatrix.hstack(*cols,w)
   if V.rank()>len(cols):cols.append(w)
  idx+=1
  assert len(cols)<=4
 assert len(cols)==4
 V=DomainMatrix.hstack(*cols);rr=V.transpose().rref()[1];VS=V.extract(rr,list(range(4)))
 a=VS.inv()*(AA*V).extract(rr,list(range(4)));d=VS.inv()*(DD*V).extract(rr,list(range(4)))
 assert V*a==AA*V and V*d==DD*V
 p=s.Poly((a.to_Matrix()+r*d.to_Matrix()).charpoly(z).as_expr(),z,r,extension=rt).as_expr();polys.append(p)
 sub={r:r0,z:z0};at=lambda x:simp(x.subs(sub));assert at(p)==0 and at(s.diff(p,z))!=0
 f1=simp(-at(s.diff(p,r))/at(s.diff(p,z)))
 f2=simp(-(at(s.diff(p,r,2))+2*at(s.diff(p,r,z))*f1+at(s.diff(p,z,2))*f1*f1)/at(s.diff(p,z)))
 deriv.append((f1,f2));print('quartic',p,'tangent derivatives',f1,f2,flush=True)
assert deriv[0][0]==deriv[1][0] and sg(deriv[0][1]-deriv[1][1])>0
print('tangent curvature difference',simp(deriv[0][1]-deriv[1][1]),flush=True)
def psdnull(M):
 a=M.to_list();n=0
 while a:
  signs=[sg(FQ.to_sympy(a[i][i])) for i in range(len(a))];assert min(signs)>=0
  if max(signs)==0:assert all(x==FQ.zero for row in a for x in row);return n+len(a)
  k=signs.index(1);J=[i for i in range(len(a)) if i!=k];p=a[k][k]
  a=[[a[i][j]-a[i][k]*a[k][j]/p for j in J] for i in J]
 return n
for label,group in [('C5',C5),('A4',A4)]:
 acts=[act(p,levels[1]) for p in group];iv=act(invert,levels[1]);seen=set();orb=[]
 for i in range(120):
  if i not in seen:o=sorted(set(a[i] for a in acts));orb.append(o);seen.update(o)
 for parity in (1,-1):
  cols=[];seen=set()
  for i,o in enumerate(orb):
   if i in seen:continue
   oo=sorted(iv[j] for j in o);j=orb.index(oo);seen.update([i,j])
   if j==i and parity==-1:continue
   x=np.zeros(120,dtype=np.int64);x[o]=1
   if j!=i:x[oo]=parity
   cols.append(x)
  V=np.array(cols).T;Gram=dm(s.Matrix((V.T@V).tolist()))
  a=dm(field(V.T@A0@V,V.T@A1@V));d=dm(field(V.T@D0@V,V.T@D1@V))
  test=lambda zz,rr:psdnull(Gram*FQ.from_sympy(simp(zz))-a-d*FQ.from_sympy(simp(rr)))
  vals=(psdnull(Gram*FQ.from_sympy(L)-d),test(L*rc,rc),test(z0,r0))
  print(label,parity,'dim',len(cols),'PSD nullities D,rc,r0',vals,flush=True)
  assert vals=={('C5',1):(1,2,1),('C5',-1):(0,0,1),('A4',1):(1,1,0),('A4',-1):(0,0,0)}[label,parity]
print('PASS all-sector exact certificate',flush=True)
