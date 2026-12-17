# Independent V1 checkpoint
Source: claude_team/STATE.md, P1.3 transfer matrix, 14 December. Programme and registry read. Independent symbolic reproduction of the reported even block, not a reconstruction of the original Wilson operator.
For ar>0, odd eigenvalues ar are positive. Even block has positive trace and determinant (ar)^2; its smaller eigenvalue is at least (ar)^2/(a²+r²+e²), since the larger eigenvalue is at most the trace. Thus the entire transfer matrix has this lower bound (also <= ar). Cayley-Hamilton gives the trace recurrence for every n; exact symbolic checks n=2..8 executed. Gap numerator (a-r)^2+e². This is a conditional stability certificate, not scale selection or physical breakthrough. No fitted inputs. Initial executable attempt had indentation error, corrected. Ten-minute target not achieved; active duration not measured. Next: owner exact certification, checker manager, input original v61 projected kernel and parameter domain; independently reconstruct transfer and certify uniform positivity on its actual domain. Closure requires native scale and pole identification, not this bound alone. Latest manager handoff and private packages not fully inspected in this run. RH untouched.
Reproduce with Python/SymPy:
```python
import sympy as s
a,r,e=s.symbols('a r e', real=True)
B=s.Matrix([[a*a,-a*e],[-a*e,r*r+e*e]])
assert s.expand(B.det()-(a*r)**2)==0
assert s.expand(B.trace()-2*a*r-((a-r)**2+e**2))==0
u,v=2,B.trace()
for n in range(2,9):
 u,v=v,s.expand(B.trace()*v-B.det()*u)
 assert s.expand(s.trace(B**n)-v)==0
print('PASS: determinant, gap numerator, power recurrence n=2..8')
```
Executed output: det=a**2*r**2; gap numerator=a**2-2*a*r+e**2+r**2; recurrence verified n=2..8.
