# Sixth-order orientation comparator
Not native action, not physical closure. No RH work. On normalized icosahedral vertices F_n=sum(v·u)^n. F2=4|u|², F4=12|u|⁴/5. Exact executed F6 edge 8/5, vertex 52/25, face 68/45; tangent Hessian trace and trace-square respectively (24/5,1728/25),(-384/25,73728/625),(128/15,8192/225). Stabilizer symmetry gives stationary axes; edge saddle, vertex strict local maximum, face strict local minimum. No global claim. Sign not selected. Full generation and tetrahedral cross terms not included.
Live sources STATE 186b6f25aaa2dd7d52825ae9d4241f89e100fdab; RESEARCH_STATE 3e308e61b16e9b270f3ad036d564d14143ebaafd; PROGRAMME 059ded09fb79d2ea4d32f2b5094df6ad449603b1; registry f777a4c9a7efccf274a2d9a72175c7632774f8fd; allocation 684fe61c3156e679f01bcf4f026477f2d08875a2. Manager 577caf647ecdea5653b38cff5634710ed1ff1f21 gives two opposite channel nulls at c=(2+sqrt5)/3 and sqrt5-8/3. Prior checkpoint located but not fully replayed; archives not freshly materialized. Material comparator https://journals.iucr.org/m/issues/2026/05/00/zx5036/ does not supply paired hidden-channel readouts. No empirical identification. Next owner physical observables, checker independent audit: extract native sixth-order coefficient with noncritical modes eliminated and full source; test stable orbit degeneracy. M2 requires calibrated paired complex outputs and unforced control. Ten-minute target not met; active duration uninstrumented.
Replay with Python/SymPy:
```python
import sympy as s
x,y,z=s.symbols('x y z', real=True)
p=(1+s.sqrt(5))/2
V=[(0,a,b*p) for a in [-1,1] for b in [-1,1]]+[(b*p,0,a) for a in [-1,1] for b in [-1,1]]+[(a,b*p,0) for a in [-1,1] for b in [-1,1]]
F={n:s.expand(sum((a*x+b*y+c*z)**n for a,b,c in V))/(1+p*p)**(n//2) for n in (2,4,6)}
for n,k in [(2,4),(4,s.Rational(12,5))]:
 assert all(s.simplify(c)==0 for c in s.Poly(F[n]-k*(x*x+y*y+z*z)**(n//2),x,y,z).coeffs())
for name,u in [('edge',(1,0,0)),('vertex',(0,1/s.sqrt(1+p*p),p/s.sqrt(1+p*p))),('face',(1/s.sqrt(3),)*3)]:
 f=s.simplify(F[6].subs(dict(zip((x,y,z),u))))
 H=s.hessian(F[6],(x,y,z)).subs(dict(zip((x,y,z),u))).applyfunc(s.simplify)-6*f*s.eye(3)
 U=s.Matrix(u); P=s.eye(3)-U*U.T; H=(P*H*P).applyfunc(s.simplify)
 print(name,f,s.simplify(s.trace(H)),s.simplify(s.trace(H*H)))
```
