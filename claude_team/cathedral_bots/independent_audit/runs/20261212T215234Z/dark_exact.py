# Exact projective dark-locus certificate, independently built from ico incidence.
import sys,pathlib,hashlib,sympy as sp
from itertools import product, permutations
p=pathlib.Path(sys.argv[1]);assert hashlib.sha256(p.read_bytes()).hexdigest()=='5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd'
ns={}; src=p.read_text().split('# D6 -> H3 signed conjugate rates')[0];exec('\n'.join(x for x in src.splitlines() if not x.startswith(('Delta=','eta=','r=','theta='))),ns)
C=sp.Matrix(ns['C'].astype(int)); pairs=ns['pairs']; Pplus=sp.zeros(12,6); Pminus=sp.zeros(12,6)
for k,(a,b) in enumerate(pairs):Pplus[a,k]=Pplus[b,k]=1;Pminus[a,k]=1;Pminus[b,k]=-1
Ce=C*Pplus; Co=C*Pminus; assert Ce.rank()==Co.rank()==6
ant={a:b for a,b in pairs}|{b:a for a,b in pairs}; faces=ns['faces']; keep=[i for i,f in enumerate(faces) if i<next(j for j,g in enumerate(faces) if set(g)=={ant[v] for v in f})]
Ce=Ce[keep,:];Co=Co[keep,:]; print('axis pairs',pairs,'Ce',Ce.tolist(),'Co',Co.tolist())
x=sp.symbols('x0:5'); X=sp.Matrix([*x,-sum(x)]); L=Ce*X; eq=[sp.expand(v.dot(L.multiply_elementwise(L))) for v in Ce.T.nullspace()]
for j in range(1,5):
 sub={**{x[i]:0 for i in range(j)},x[j]:1}; yy=x[j+1:]; ff=[f.subs(sub) for f in eq]
 assert (list(sp.groebner(ff,*yy))==[1]) if yy else any(f!=0 for f in ff)
print('charts 1..4 empty')
gb=sp.groebner([f.subs(x[0],1) for f in eq],*x[1:],order='lex'); lm=[p.LM(order=gb.order).exponents for p in gb.polys]; print('leading monomials',lm)
# Since pure powers occur in LM ideal, enumerate its complement; dimension bounds number of distinct roots.
bounds=[min(m[i] for m in lm if m[i]>0 and sum(m)==m[i]) for i in range(4)]
standard=[v for v in product(*(range(n) for n in bounds)) if not any(all(a>=b for a,b in zip(v,m)) for m in lm)];print('standard monomials',standard);assert len(standard)==16
# Six real lines: one -5 and five +1; ten complex lines: each of 1,w,w² twice.
w=(-1+sp.sqrt(3)*sp.I)/2
simp=lambda z:sp.simplify(sp.expand_complex(z))
cands=[]
for i in range(6):
 v=[sp.S.One]*6;v[i]=-5;cands.append(sp.Matrix([sp.Rational(a,v[0]) for a in v]))
for seq in sorted(set(permutations((0,0,1,1,2,2)))):
 if seq[0]!=0:continue
 v=sp.Matrix([simp(w**k) for k in seq]); z=dict(zip(x,v[:5]));
 if all(simp(f.subs(z))==0 for f in eq):cands.append(v)
assert len(cands)==16 and len({tuple(v) for v in cands})==16
assert all(all(simp(f.subs(dict(zip(x,v[:5]))))==0 for f in eq) for v in cands)
print('exact roots', [list(v) for v in cands]); print('six real, ten complex, complete by quotient dimension')
phi=(1+sp.sqrt(5))/2
pts=sp.Matrix([[0,a,b*phi] for a in (-1,1) for b in (-1,1)]+[[a,b*phi,0] for a in (-1,1) for b in (-1,1)]+[[a*phi,0,b] for a in (-1,1) for b in (-1,1)])
U=sp.Matrix([list(pts.row(a)) for a,b in pairs]);Ld=Co*U
odd=sp.Matrix.vstack(*(f.T for f in Co.T.nullspace()))
# Exact field-based rank checks, avoid ambiguous zero tests of radicals.
F=sp.QQ.algebraic_field(sp.sqrt(5),sp.sqrt(3)*sp.I)
from sympy.polys.matrices import DomainMatrix
# Dipole square belongs to even linear face image for all three dipole coordinates.
for i in range(3):
 for j in range(i,3):
  vals=Ld[:,i].multiply_elementwise(Ld[:,j])
  assert all(F.from_sympy(v.dot(vals))==F.zero for v in Ce.T.nullspace())
print('exact pure dipole square dark for all complex dipoles')
for k,v in enumerate(cands):
 M=odd*sp.diag(*(Ce*v))*Ld
 dm=DomainMatrix.from_Matrix(M).convert_to(F); rank=dm.rank()
 if k<6:
  a=next(i for i in range(6) if sum(v[j]==v[i] for j in range(6))==1)
  assert rank==2 and all(F.from_sympy(t)==F.zero for t in M*U.row(a).T)
 else: assert rank==3
print('real lines mixed dipole kernel axis, all complex lines kernel zero')
# At critical ordering test complex dipole (1,i,1) and mixed-null quadrupole in axis values.
F=sp.QQ.algebraic_field(sp.sqrt(5),sp.I)
d=sp.Matrix([1,sp.I,1]); M=odd*sp.diag(*(Ld*d))*Ce
M=M.col_join(sp.ones(1,6)); dm=DomainMatrix.from_Matrix(M).convert_to(F);assert dm.rank()==5
q=dm.nullspace().to_Matrix().T;assert q.shape==(6,1)
# Normalize a nonzero coordinate to one in the exact field.
q=q.applyfunc(lambda z:F.to_sympy(F.from_sympy(z)/F.from_sympy(q[0])))
assert all(F.from_sympy(t)==F.zero for t in M*q)
# q coordinates in orthonormal ico basis: off-diagonal q_{yz},q_{xz},q_{xy} proportional to sum axis x_i times yz,xz,xy; all have same positive normalization.
v=sp.Matrix([sum(q[k]*U[k,j]*U[k,l] for k in range(6)) for j,l in [(1,2),(0,2),(0,1)]])
cross=F.to_sympy(F.from_sympy((d.conjugate().T*v)[0])); assert F.from_sympy(cross)!=F.zero
print('critical d',list(d),'q axis values',list(q),'unscaled Hermitian cross',cross)
print('PASS exact dark-locus classification and complex mixed-null witness')
