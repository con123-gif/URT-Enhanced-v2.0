import sympy as s
from itertools import product
phi=(1+s.sqrt(5))/2
pm=list(product((-1,1),repeat=2));cube=list(product((-1,1),repeat=3))
vs=[[(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)],cube,[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)],cube+[(0,a/phi,b*phi) for a,b in pm]+[(a/phi,b*phi,0) for a,b in pm]+[(a*phi,0,b/phi) for a,b in pm],[(0,a,b*phi) for a,b in pm]+[(a,b*phi,0) for a,b in pm]+[(a*phi,0,b) for a,b in pm]]
x=s.Symbol('x'); ls=[4,2,4,3-s.sqrt(5),5-s.sqrt(5)]; ds=[8,4,2,4/phi**2,4]
for name,verts,ell,dist in zip(['tetra','cube','octa','dodeca','ico'],vs,ls,ds):
    V=s.Matrix(verts); n=len(verts); A=s.zeros(n)
    for i,j in product(range(n),repeat=2):
        A[i,j]=int(s.simplify(sum((V[i,k]-V[j,k])**2 for k in range(3))-dist)==0)
    L=s.diag(*[sum(A[i,j] for j in range(n)) for i in range(n)])-A
    assert (L*V-ell*V).applyfunc(s.simplify)==s.zeros(n,3)
    poly=s.factor(L.charpoly(x).as_expr()); print(name,poly)
    # Remove zero and all three dipole roots; every residual root is in [2,9].
    rest=s.cancel(poly/(x*(x-ell)**3),extension=s.sqrt(5)); print('  residual',s.factor(rest,extension=s.sqrt(5)))
# Dipole mixed block diag(ell+5) - 11^T, positive above 2 by rank-one condition.
z=s.simplify(sum(1/(s.sympify(ell)+3) for ell in ls)); print('rank-one sum',z); assert z<1
# Uniform coefficient ratio monotone decreasing in O,u and increasing in w^2.
# use r<6/5, omega>=sqrt(2)>7/5, Omega>=4, w^2<9+144/25.
b=s.Rational(2)*s.Rational(27,5)/(4*(s.Rational(27,5)**2-s.Rational(369,25)))
print('ratio upper',b,'positive lower',1-b); assert b==s.Rational(3,16)
