# Executed output and publication audit
All three final local scripts exited successfully. Exact output below (minor row/column order and basis signs can vary with numerical pivot/eigenvector implementation). Public code/report readback verified. Private unique backup saved successfully; no private identifiers published. No independent manager validation.

## dark_flavor.py
```
native harmonic eig residual 4.3008801494662514e-16
++ hidden norms 2.714201341884371e-16 3.472024166145731e-16 channel norms [0.247211702949 0.             0.            ]
++ channel singulars [[0.142727743245 0.142727743245 0.142727743245]
 [0.             0.             0.            ]
 [0.             0.             0.            ]]
-- hidden norms 2.714201341884371e-16 3.472024166145731e-16 channel norms [0.247211702949 0.             0.            ]
-- channel singulars [[0.142727743245 0.142727743245 0.142727743245]
 [0.             0.             0.            ]
 [0.             0.             0.            ]]
+- hidden norms 6.773378523125061e-16 0.23307342872560283 channel norms [0.             0.             0.285455486489]
+- channel singulars [[0.             0.             0.            ]
 [0.             0.             0.            ]
 [0.164807801966 0.164807801966 0.164807801966]]
exact Q(sqrt5,sqrt3,i) dark certificates: both signs PASS
V4 character diagonal per channel [[ 0.101839883158-0.099999234447j -0.137521818969-0.03819630871j  -0.035681935811-0.138195543157j]
 [-0.            -0.j             -0.            -0.j              0.            +0.j            ]
 [ 0.            +0.j              0.            -0.j             -0.            -0.j            ]]
V4 character diagonal per channel [[ 0.101839883158+0.099999234447j -0.137521818969+0.03819630871j  -0.035681935811+0.138195543157j]
 [-0.            +0.j             -0.            +0.j              0.            -0.j            ]
 [ 0.            -0.j              0.            +0.j             -0.            +0.j            ]]
V4 character diagonal per channel [[ 0.            +0.j -0.            +0.j -0.            +0.j]
 [-0.            +0.j  0.            +0.j -0.            +0.j]
 [ 0.164807801966+0.j  0.164807801966+0.j -0.164807801966-0.j]]
100 arbitrary complex coherent mixtures: maximum left Gram commutator / offdiag / P3 1.5133039773112701e-16 9.13930792165409e-16 8.195364813842792e-16
branch residue scalar (raw S map) 0.020371208691715752
N 2 normalized final overlap (0.4661636728030172+0.18080771598248097j) residue eigenvalues [0.007318965634 0.013352263921 0.04044239652 ]
N 3 normalized final overlap 0j residue eigenvalues [0.020371208692 0.020371208692 0.020371208692]
N 4 normalized final overlap 0j residue eigenvalues [0.020371208692 0.020371208692 0.020371208692]
N 5 normalized final overlap 0j residue eigenvalues [0.020371208692 0.020371208692 0.020371208692]
N 94 normalized final overlap 0j residue eigenvalues [0.020371208692 0.020371208692 0.020371208692]
N 96 normalized final overlap 0j residue eigenvalues [0.020371208692 0.020371208692 0.020371208692]
PASS: no independent generation residues in tested dark carrier
exact diagonal complex harmonic norms squared {'tetrahedron': 0, 'cube': 0, 'octahedron': 6, 'dodecahedron': 8, 'icosahedron': 24/5}
exact portal scale squared 25/282 projected vertex five power 900/2209 mixed hidden five power 120/2209
exact per-generation raw residue ++ 45/2209 mixed +-  60/2209 ratio 4/3
rank-one exists only with imposed coefficient example Y45/Y5 sqrt(3)/4 singulars [0.214091614867 0.             0.            ] P5 power 0.05432322317790874
PASS exact powers and conditional bright rank-one contrast
```

## sidebands.py
```
lambda_D/Q 8.999999999999996 2 omega +/- 4.414213562373095 1.5857864376269044 self lines 5.999999999999999 2.8284271247461903
demod matrix condition 1.460864769041923
shape 1.4120226591665965 sideband norms 0.042931833537435536 5.60638416866318e-17 null leakage amplitude / unit dc 0.024020689074358594 relative slope 0.5595076449137241 shape error for 1% leakage (linear) 0.017872856771317214
Q factor 1 plus/minus channel norms [[np.float64(0.042931833537435536), np.float64(5.454603781650209e-17)], [np.float64(0.04293183353743555), np.float64(5.688931847518424e-17)]]
Q factor 0.5 plus/minus channel norms [[np.float64(0.021465916768717765), np.float64(2.8373490066890006e-17)], [np.float64(0.021465916768717775), np.float64(2.782140729585455e-17)]]
dc -0.01 null norm 0.00024167252127425327 exact leakage error 5.544568419556796e-17
dc 0.01 null norm 0.00023875746901653877 exact leakage error 5.590233627506118e-17
shape -0.4305986891668767 sideband norms 5.934459600556375e-17 0.09374637542724994 null leakage amplitude / unit dc 0.04934876213926543 relative slope 0.526407148162881 shape error for 1% leakage (linear) 0.01899670252370091
Q factor 1 plus/minus channel norms [[np.float64(6.001350390846566e-17), np.float64(0.09374637542724994)], [np.float64(5.594693322779681e-17), np.float64(0.0937463754272499)]]
Q factor 0.5 plus/minus channel norms [[np.float64(3.4398609978910814e-17), np.float64(0.04687318771362498)], [np.float64(3.024826908942123e-17), np.float64(0.04687318771362494)]]
dc -0.01 null norm 0.0004893952281788679 exact leakage error 5.2372445109617515e-17
dc 0.01 null norm 0.0004975868760906073 exact leakage error 5.5469368904010826e-17
PASS: conditional fixed-coordinate sideband and shape-tolerance prediction
```

## pair_kernel.py
```
full quintet pair H rank 8 null 7
dark flavor singulars [0.394708032404 0.394708032404 0.263471622826 0.263471622826 0.263471622826 0.             0.            ]
all pair flavor singulars [0.394708032404 0.394708032404 0.375053278913 0.375053278913 0.375053278913 0.             0.             0.             0.            ]
S(e_i) ranks 1
vertex 0 dark rank-one reconstruction residual 2.0694394894325048e-16 normalized singulars [0.298662324372 0.             0.            ] hidden norm 2.1716426622535927e-16
vertex 1 dark rank-one reconstruction residual 2.3273757686693183e-16 normalized singulars [0.298662324372 0.             0.            ] hidden norm 2.787442498475602e-16
vertex 2 dark rank-one reconstruction residual 2.755536028751335e-16 normalized singulars [0.298662324372 0.             0.            ] hidden norm 2.6985429001908777e-16
vertex 3 dark rank-one reconstruction residual 1.8926088464250128e-16 normalized singulars [0.298662324372 0.             0.            ] hidden norm 2.2380213680175206e-16
vertex 4 dark rank-one reconstruction residual 1.1686269552886162e-15 normalized singulars [0.298662324372 0.             0.            ] hidden norm 2.715508364479186e-16
vertex 5 dark rank-one reconstruction residual 1.2757815025815916e-15 normalized singulars [0.298662324372 0.             0.            ] hidden norm 3.8833317293529267e-16
vertex 6 dark rank-one reconstruction residual 1.358721332017497e-15 normalized singulars [0.298662324372 0.             0.            ] hidden norm 3.813644209818812e-16
vertex 7 dark rank-one reconstruction residual 1.1737811269423354e-15 normalized singulars [0.298662324372 0.             0.            ] hidden norm 2.4752531494307664e-16
vertex 8 dark rank-one reconstruction residual 1.0245624022909795e-15 normalized singulars [0.298662324372 0.             0.            ] hidden norm 3.033369243573111e-16
vertex 9 dark rank-one reconstruction residual 1.0117885277452412e-15 normalized singulars [0.298662324372 0.             0.            ] hidden norm 3.029779498301662e-16
vertex 10 dark rank-one reconstruction residual 1.0081251117389559e-15 normalized singulars [0.298662324372 0.             0.            ] hidden norm 3.033369243573111e-16
vertex 11 dark rank-one reconstruction residual 1.02436265847359e-15 normalized singulars [0.298662324372 0.             0.            ] hidden norm 3.029779498301662e-16
mixed pair energy 0.020371208691715725 45/2209 0.020371208691715707 orthogonal leakage 0.015165473650791754 kernel overlap 7.826124180888044e-27
PASS
exact raw offdiagonal mixing tau -10*sqrt(15*sqrt(5) + 75)/1103 + 4*sqrt(579)*sqrt(15*sqrt(5) + 75)/16545 -0.033846305413493996
rational certified tau enclosure -0.03384630541349401 -0.03384630541349396
certified minor rows [24 28 29 25 14 20  0 12 16 10  7 19  4] cols [ 5  1  0  7  6  4 11 10 13  8  2  3  9] inverse perturbation bound 8.920020488686933e-13
exact rank H, G, combined 8 5 13; image 5; common kernel 2
PASS exact full dark pair flavor surjectivity
```

## Separate exact Gram check
```python
import sympy as s,itertools
r=s.sqrt(5);p=(1+r)/2
V={ 'tetrahedron':[(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)], 'cube':list(itertools.product((-1,1),repeat=3)), 'octahedron':[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)], 'dodecahedron':list(itertools.product((-1,1),repeat=3))+[(0,a/p,b*p) for a,b in itertools.product((-1,1),repeat=2)]+[(a/p,b*p,0) for a,b in itertools.product((-1,1),repeat=2)]+[(a*p,0,b/p) for a,b in itertools.product((-1,1),repeat=2)], 'icosahedron':[(0,a,b*p) for a,b in itertools.product((-1,1),repeat=2)]+[(a,b*p,0) for a,b in itertools.product((-1,1),repeat=2)]+[(a*p,0,b) for a,b in itertools.product((-1,1),repeat=2)]}
def gram(vs):
 arr=[]
 for x,y,z in vs:
  n=s.sqrt(x*x+y*y+z*z);arr.append([x/n,s.sqrt(2)*y*z/n**2])
 a=s.Matrix(arr);return (a.T*a).applyfunc(s.simplify)
G=gram(sum(V.values(),[]));I=gram(V['icosahedron']);print(G,I)
a,b,d=G[0,0],G[0,1],G[1,1];tau=s.simplify(-b/(a+s.sqrt(G.det()))*s.sqrt(I[1,1]/I[0,0])*s.sqrt(1+p*p)/s.sqrt(2));print(tau,s.N(tau,16),s.minpoly(tau))
```
Executed:
```
Matrix([[50/3, 4*sqrt(6)/9], [4*sqrt(6)/9, 104/15]]) Matrix([[4, 0], [0, 8/5]])
-10*sqrt(15*sqrt(5) + 75)/1103 + 4*sqrt(579)*sqrt(15*sqrt(5) + 75)/16545 -0.03384630541349400 37003436472025*_x**8 - 1288145609200*_x**6 + 10136404160*_x**4 - 13552640*_x**2 + 4096
```

Report commit d2c1e434e5ff51fda2d79ad8381c2d3cdc8550d6 verified. Earlier pure-quadrupole shortcut rejected and algebraic-number-field timeout retained in report. All results conditional on finite native-model source and pair-contact construction; no physical notification.
