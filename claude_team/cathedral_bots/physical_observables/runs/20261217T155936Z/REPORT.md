# M2 readout audit
Source: manager report 577caf647ecdea5653b38cff5634710ed1ff1f21, 20261209T135223Z. Fixed native amplitudes (0.085864,0), (0,0.187493) at c=(2+sqrt(5))/3 and sqrt(5)-8/3. For general complex linear instrument R, outputs are its columns times the surviving amplitudes; detector null requires off-diagonal calibration. Dipole reversal alone retains linear dipole background; four-shot parity projection isolates bilinear response through degree two. Higher odd-odd terms survive, so weak-drive scaling is required.
Executed SymPy replay:
```python
import sympy as s
a,b,c,d,x,y=s.symbols('a b c d x y', real=True)
R=s.Matrix([[a,b],[c,d]])
A=s.Matrix([x,0]); B=s.Matrix([0,y])
print(R*A,R*B,s.det(s.Matrix.hstack(R*A,R*B)))
u,v=s.symbols('u v'); k=s.symbols('k0:6')
f=k[0]+k[1]*u+k[2]*v+k[3]*u*u+k[4]*u*v+k[5]*v*v
D=lambda f:(f-f.subs(u,-u))/2
print(s.expand(D(f)))
print(s.expand((D(f)-D(f).subs(v,-v))/2))
print(s.expand(D(f).subs(v,v/2)-D(f)/2))
```
Exact outputs: (a*x,c*x), (b*y,d*y), x*y*(a*d-b*c); k1*u+k4*u*v; k4*u*v; k1*u/2.
Experimental candidate https://pmc.ncbi.nlm.nih.gov/articles/PMC13545267/ double THz pump optical probe FePS3; phase control https://pure.mpg.de/pubman/item/item_2486444_12/component/file_2486624/PhysRevLett.119.127402.pdf. Neither identifies Cathedral channels. No measured paired test. Manager ticket M2-readout: owner physical observables, checker Independent Audit; obtain independently calibrated complex transfer matrix, four signed traces at both shapes and half quadrupole amplitude, covariance and pump-off baseline. Closure: calibrated nulls and surviving fixed amplitudes/sign/scaling within propagated uncertainty in independently defined units. Forced response not spontaneous preparation. M1 remains open. STATE and RESEARCH_STATE read; private packages/latest checkpoint not inspected; ten-minute target not achieved, duration not measured. No RH work, no target fitting, no independent manager validation.