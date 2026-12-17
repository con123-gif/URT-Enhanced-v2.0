# V1 transfer susceptibility certificate
Source: claude_team/STATE.md, s1.v61_ptie_transfer_matrix, 14 Dec. Flat p=0 one-copy P-tie only. Set x=a²,y=r_t², e=e0, ar_t>0. Even transfer determinant xy, trace x+y+e²; odd eigenvalues ar_t. For x>y, characteristic polynomial (z-x)(z-y-e²)-xe² gives largest eigenvalue x+x e²/(x-y)+O(e⁴). Interchanging x,y gives log spectral radius curvature 2/|x-y| at e=0. At x=y, discriminant e²(e²+4x), so log spectral radius has cusp |e|/sqrt(x)+O(|e|³), not finite quadratic response. This is a transfer observable, not a physical susceptibility without source and clock normalization. No fit or target. Manager checker: reproduce via explicit eigenvalues, then test whether native source maps into e0 and fixes a,r_t. Closure: normalized physical source and nondegenerate stable vacuum. 
Replay: python with sympy:
```python
import sympy as s
a,r,e,z=s.symbols('a r e z', real=True)
T=s.Matrix([[a*a,-a*e],[-a*e,r*r+e*e]])
assert s.expand(T.det()-a*a*r*r)==0
assert s.expand((T-a*r*s.eye(2)).det()+a*r*((a-r)**2+e**2))==0
x,y=s.symbols('x y', positive=True)
c=s.symbols('c')
p=s.expand((z-x)*(z-y-e**2)-x*e**2)
assert s.simplify(s.solve(s.expand(p.subs(z,x+c*e**2)).coeff(e,2),c)[0]-x/(x-y))==0
print(s.factor(T.det()),s.factor((T-a*r*s.eye(2)).det()),x/(x-y),2/(x-y),s.factor(((x+y+e**2)**2-4*x*y).subs(y,x)))
```
Executed outputs: a**2*r**2; -a*r*(a**2 - 2*a*r + e**2 + r**2); x/(x-y); 2/(x-y); e**2*(e**2+4*x). Initial structural equality assertion failed, corrected by polynomial expansion. Latest lane checkpoint not located in title search; private packages not fully read; manager handoff not refreshed beyond initial allocation. Short run, ten minutes not achieved; elapsed active time not measured. No independent manager validation. RH untouched.