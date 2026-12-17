# M2 phase readout audit — 2026-12-17
Source: manager 577caf647ecdea5653b38cff5634710ed1ff1f21, report section 3. Fixed shapes a=(2+sqrt(5))/3, b=sqrt(5)-8/3. Predicted mixed P5 null at a and P3 null at b. Separation (10-2sqrt(5))/3. No target fitting.
Detector proof: write complex field E±O with E even and O odd under dipole reversal. Intensity half difference H(R)=[|R+E+O|²-|R+E-O|²]/2=2 Re[(R+E)* O]. Without reference this is not the field half difference; quadrature can hide nonzero O. Four reference phases recover Re O=[H(R)-H(-R)]/(4R), Im O=[H(iR)-H(-iR)]/(4R), R real nonzero. Conjugate fields have identical unreferenced intensity, so spontaneous handedness cannot be established from intensity alone.
Executable reproduction (Python/SymPy):
```python
import sympy as s
x,y,u,v,R=s.symbols('x y u v R',real=True)
E=x+s.I*y; O=u+s.I*v
I=lambda z:s.expand(z*s.conjugate(z))
H=lambda r:s.expand((I(r+E+O)-I(r+E-O))/2)
print(H(0),s.simplify((H(R)-H(-R))/(4*R)),s.simplify((H(s.I*R)-H(-s.I*R))/(4*R)),s.simplify(I(E+O)-I(s.conjugate(E+O))))
```
Executed outputs: 2*u*x + 2*v*y; u; v; 0.
Empirical candidate: Kujala et al. 18 April 2007 https://doi.org/10.1103/PhysRevLett.98.167403 measures reflected/transmitted SH intensities, with magnetic dipole and electric quadrupole contributions mixed. Not sufficient to identify P3/P5 or test the shape null. Lazarenko et al. 16 Oct 2006 https://doi.org/10.1103/PhysRevE.74.045601 separates quadrupole and induced dipole by time gating, but lacks native shape preparation. Neither is a paired test of Cathedral.
Manager ticket M2: owner physical observables, checker independent audit. Need independently calibrated complex detector matrix from the two hidden channels, rank two, and four reference phases at each sign and each fixed shape; test reconstructed forbidden amplitudes against propagated covariance, with drive-off control for spontaneous signal. No empirical closure. M1 remains open; state ledger 14 Dec charged-class obstruction precludes claiming a native bilinear map under its hypotheses. No RH work. Private archives and latest lane checkpoint not yet retrieved; time budget not measured, ten-minute target not certified.