# M2 instrument identifiability (conditional)
Source: manager report 577caf647ecdea5653b38cff5634710ed1ff1f21 section 3. For fixed dipole and bilinear mixed response, shape nulls a=(2+sqrt5)/3, b=sqrt5-8/3 imply unnormalized rows proportional to (-b,1),(-a,1). Independent gains and normalization preserve nulls. Arbitrary complex instrument mixing H maps the two pure channel launches to its columns. Raw nulls require diagonal H or independently calibrated demixing; calibration from the same null tests is circular.
Replay with Python/SymPy:
```python
import sympy as s
a=(2+s.sqrt(5))/3
b=s.sqrt(5)-s.Rational(8,3)
M=s.Matrix([[-b,1],[-a,1]])
x,y,z,w=s.symbols('x y z w')
print(s.simplify(M.det()))
print(s.simplify(s.Matrix([[x,y],[z,w]])*M*s.Matrix([[1,1],[a,b]])))
```
Executed output: determinant 10/3-2*sqrt(5)/3; matrix [[2*x*(5-sqrt(5))/3,2*y*(-5+sqrt(5))/3],[2*z*(5-sqrt(5))/3,2*w*(-5+sqrt(5))/3]].
Four-sign contrast (Y(d,q)-Y(-d,q)-Y(d,-q)+Y(-d,-q))/4 removes single-drive backgrounds, but higher odd-odd terms survive. Quadrupole halving is a leading bilinear test, not an exact nonlinear theorem.
Candidate measurement: Henstridge et al., Nature Physics 18 457–461 (2022), https://doi.org/10.1038/s41567-022-01512-3, driven LiNbO3 phase-sensitive Raman sign reversal. No independent native hidden-channel identification or paired native shape settings. No empirical Cathedral validation.
Manager ticket M2: owner physical observables, checker independent audit; independently calibrate complex transfer matrix and mode projections, acquire four-sign data at both shapes and half quadrupole amplitude with covariance; closure requires forbidden complex amplitude consistent with zero and surviving amplitude scaling by half in weak-drive limit. Unforced preparation remains separate. No measured targets used. Conditional model only. RH untouched. Full archive review and ten-minute target not completed in this run.