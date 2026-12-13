import sympy as s
from itertools import product,combinations
p=(1+s.sqrt(5))/2; w=(-1+s.sqrt(3)*s.I)/2
v=[(0,a,b*p) for a,b in product((-1,1),repeat=2)]+[(a,b*p,0) for a,b in product((-1,1),repeat=2)]+[(a*p,0,b) for a,b in product((-1,1),repeat=2)]
A=s.Matrix(12,12,lambda i,j:int(s.expand(sum((x-y)**2 for x,y in zip(v[i],v[j])))==4))
f=[f for f in combinations(range(12),3) if all(A[i,j] for i,j in combinations(f,2))];C=s.Matrix(20,12,lambda i,j:int(j in f[i]));L=3*s.eye(20)-(C*C.T).applyfunc(lambda x:int(x==2));P=s.eye(20)-C*(C.T*C).inv()*C.T; P3=P*(5*s.eye(20)-L)/2;P5=P*(L-3*s.eye(20))/2
D,O,U=[s.Matrix([s.expand(q(x,y,z)) for x,y,z in v]) for q in [lambda x,y,z:x+w*y+w**2*z,lambda x,y,z:y*z+w*x*z+w**2*x*y,lambda x,y,z:x*x+w*y*y+w**2*z*z]]
H=lambda P,a,b:(P*s.matrix_multiply_elementwise(C*a,C*b)).applyfunc(s.simplify)
h3o=2*H(P3,D,O);h3u=2*H(P3,D,U);h5oo=H(P5,O,O);h5ou=2*H(P5,O,U);h5uu=H(P5,U,U)
assert H(P3,D,D)==s.zeros(20,1) and H(P3,O,O)==H(P3,O,U)==H(P3,U,U)==s.zeros(20,1)
assert H(P5,D,D)==H(P5,D,O)==H(P5,D,U)==s.zeros(20,1)
for label,base,arrs in [('P3',h3o,[h3o,h3u]),('P5',h5oo,[h5oo,h5ou,h5uu])]:
 i=next(i for i,x in enumerate(base) if x!=0);rat=[s.simplify(x[i]/base[i]) for x in arrs];print(label,'ratios',rat,flush=True)
 for x,r in zip(arrs,rat):assert (x-r*base).applyfunc(s.simplify)==s.zeros(20,1)
 if label=='P3':a=rat[1]
 else:b,c=rat[1:];print('P5 at mixed null nonzero (numerical diagnostic)',complex(s.N(1-b/a+c/a**2)))
 print('base norm²',s.simplify((base.conjugate().T*base)[0]))
print('raw norm²',*[s.simplify((x.conjugate().T*x)[0]) for x in (D,O,U)])
print('P3 zero q U/O',s.simplify(-1/a),complex(s.N(-1/a)))
simp=lambda x:s.simplify(s.expand_complex(x))
print('a',simp(a),'b',simp(b)); nO=s.simplify((O.conjugate().T*O)[0]); nU=s.simplify((U.conjugate().T*U)[0]); k=simp(-s.sqrt(nU/nO)/a)
H=simp((h5oo.conjugate().T*h5oo)[0]/nO**2 * (1-b/a)*s.conjugate(1-b/a)); print('normalized k',k,'|k|²',simp(k*s.conjugate(k)));print('H',H,'c',s.simplify(7*H/32)); assert H>0
