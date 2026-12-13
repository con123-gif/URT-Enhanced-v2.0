# R1 20261213T161408Z — all-winding completion and scope corrections
Main report commit 422e2687b96712ffb64e3df9c8df12d6bd196726. The first full all-winding factorization timed out after winding1, a second version after winding2. Replaced symbolic algebraic factorization with exact Q(sqrt(-3)) DomainMatrix characteristic polynomials scaled by i sqrt(3), factored over Q; replaced expensive quartet basis with exact spectral polynomial. Final complete replay exited successfully. The monic nonbacktracking characteristic polynomial denominator in REPORT.md is 3^15 (14348907), not 3^19. The standalone forward chain N has a uniform stationary marginal but is nonreversible; the full reciprocal graph and its reversal-symmetric mixture are reversible. This distinction is essential for interpreting a direction-sensitive path statistic. No native preference for N versus N^T is derived.

## Actual full 600-cell lift (all six windings)
Right C6 shifts preserve oriented link families. Define D_m, F_m, B_m from the exact exponents of the doubled disjoint edges, single forward edges and single backward edges; B_m=F_m†. A_m=D_m+F_m+B_m Hermitian and S_m=F_m−B_m anti-Hermitian commute (exact field check). These are internal Hopf windings, not the native 24 time ring. At m=0, S0=−W on eight hidden modes and zero elsewhere. Write eigenvalue of S_m=i sqrt(3) x. Exact monic characteristic polynomials:
- m0: x^12 (x^2−5)^4; rank8.
- m1: x^4 (x^2−3x+1)^2 (3x^2+3x−5)^6/729; rank16.
- m2: (x−2)^4 (x^2+x−1)^8; rank20.
- m3: (x−1)^4 (x+1)^4 (3x^2−8)^6/729; rank20.
- m4: (x+2)^4 (x^2−x−1)^8; rank20.
- m5: x^4 (x^2+3x+1)^2 (3x^2−3x−5)^6/729; rank16.
Thus the oriented full-edge skew has rank100 on 120 vertices, whereas the tetrahedral projector commutator has support only in the neutral eight. Conflating these two operators outside m0 is incorrect. In m2 and m4 the ordinary A5 quartet is the entire radial adjacency eigenvalue −3 eigenspace (dimension4, not two copies), with exact projector −A_m(A_m²−4 A_m−16I)/15. It satisfies S_m Π= ±2 i sqrt(3) Π (sign reversed under conjugation). Thus charge-two Hopf winding carries a scalar chirality phase on a quartet, not the neutral W mixing two quartets. Cannot simply insert the native temporal charge2 H64 exchange into this fiber. The original model's native 24-clock independent from this candidate geometry; no identification by matching integer labels. Exact construction preserved all charged sectors; no physical population, coupling, spontaneous orientation or time is established.

## Reproduce
Python3 with SymPy, NetworkX, NumPy. `OPENBLAS_NUM_THREADS=1 python -u replay.py > output.reproduced.txt`; `diff -u output.txt output.reproduced.txt`. Both early partial attempts archived; final script and output checksum in SHA256SUMS. All final exact assertions passed. No experimental values, Delta or chosen target used. Original sources remain unmodified. This is a geometric/operator result, not a physical breakthrough.
