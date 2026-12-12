from pathlib import Path
exec(Path(__file__).with_name('bounds_exact.py').read_text().split('for name,verts')[0])
for name,verts,ell,dist,expected in zip(['tetra','cube','octa','dodeca','ico'],vs,ls,ds,[(s.Rational(8,9),4),(s.Rational(16,9),4),(0,0),(s.Rational(8,3),2),(s.Rational(8,5),6)]):
    V=s.Matrix(verts); n=len(verts); rad=s.simplify(sum(a*a for a in verts[0])); A=s.zeros(n)
    for i,j in product(range(n),repeat=2): A[i,j]=int(s.simplify(sum((V[i,k]-V[j,k])**2 for k in range(3))-dist)==0)
    L=s.diag(*[sum(A[i,j] for j in range(n)) for i in range(n)])-A
    q=s.Matrix([s.sqrt(2)*V[i,1]*V[i,2]/rad for i in range(n)]); norm=s.simplify(q.dot(q)); ev=s.simplify(q.dot(L*q)/norm) if norm else 0
    res=s.simplify((L*q-ev*q).dot(L*q-ev*q)); assert (norm,ev)==expected and res==0
    print(name,'norm2',norm,'eigen',ev,'res',res)
