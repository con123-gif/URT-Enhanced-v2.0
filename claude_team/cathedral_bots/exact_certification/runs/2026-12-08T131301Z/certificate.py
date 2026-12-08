"""
Exact certification: native NOV7 common mass regulator selects trivial holonomy.
2026-12-08T131301Z. Scoped theorem, local execution; independent review pending.

Provenance:
Original NOV7 research_archive/2026-11-07_joint_interacting_native/
cathedral_constructed_joint_dynamics_2026_11_07.py
Git blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348, verified by executable.
Ledger blobs STATE.md dd68baf057d534da9f1b36a4f01bb2ca747f2c00 and
docs/RESEARCH_STATE.md 91e1c96fdf5cc470174397d83fde377bc05685fd.
Reviewed seven Dec 8 base packages and sibling recent redteam, energy exchange,
proof integration, hidden selector and native computation checkpoints.
Extends the prior divergent Haar/Lebesgue integral result.
No measured or target inputs in new theorem; original gain is exposed symbolically.

1. Exact kernel and lack of translation gauge.
Local K is vertex b1 b1^T, edge b2 b2^T, face b2^T b2 plus Cbridge
(NOT full D^2 edge block). All summands are PSD. Each connected spherical
complex has rank b1=V-1, rank b2=F-1. Edge kernel dimensions 3,7,5,19,11,
sum 45. The five vertex and five face constant vectors lie in their
respective local Laplacian kernels; Ctop restricts to 5I-J on each constant
space, leaving exactly one global combination each. Cbulk annihilates
constants (vertex and normalized face-center first moments vanish).
No additional kernels by PSD intersection. Hence dim ker K=47.
Plinear=Iico Eglobal^T annihilates every solid's constant vertex vector:
degree-one moments sum to zero, degree-two traceless moments sum to zero
by isotropy of the second moment under Platonic rotations. Other 46
flat geometry directions have no vertex source. History Walsh spectrum
2k(6-k) has two null modes, k=0,6, orthogonal to Uh by intertwining.
Thus 47 charge-1 and 2 charge-2 complex flat channels are EXACTLY
decoupled from the nonlinear action. Only their clock energy remains.
At generic holonomy Phi, neither charge clock Laplacian has a kernel,
so translations along the spatially flat channels are not symmetries of
the full action at fixed clock. At Phi=pi only the two history parallel
zero modes survive; at Phi=0 both sets have parallel zero modes.
Deleting all these channels for all holonomies is a carrier restriction,
not merely division by a translation gauge volume at generic clock.

2. Common regulator theorem.
Assume Haar link clock measure, complex Lebesgue field measure, fixed
positive common inverse action scale. Choose regulator eps>0 on all
49 flat channels, replacing L_q by L_q+eps I, then take eps down to zero.
This regulator and measure are explicit hypotheses, NOT a derived
physical choice. The rest of action can have any finite real source gain
and positive entropy inverse scale with strictly positive normalized
reference weights. Completing the square in history leaves positive
quartic coefficients >=2/9 and (7/32) times gain squared, using sourced
history eigenvalues 18 and 16. Positive-history eigenvalues >=10.
Entropy free energy is nonnegative for nonnegative costs and normalized
reference weights. Remaining geometric block has strictly positive local
gap. Thus integrating positive-history Gaussians first gives remaining
integral R(Phi)>0, finite and continuous: determinant is uniformly
bounded and remaining integrand is dominated by an integrable positive-gap
Gaussian; dominated convergence applies. On the compact holonomy circle
R is bounded above and below by positive constants. Gauge covariance
allows continuous local link-angle representatives. Same result applies
if all modes receive a common mass regulator and the remaining integral
converges uniformly, by the same domination argument.

For N=24, det(L_q+eps I)=2 cosh(N acosh(1+eps/2))-2 cos(q Phi).
Gauge all phases to boundary twist. Eigenvalues are
2+eps-2 cos((2 pi m+q Phi)/N). Product is the monic Chebyshev
polynomial 2[T_N((2+eps)/2)-cos(q Phi)], including repeated-root cases
by continuity. Let d=2 cosh(N acosh(1+eps/2))-2, h=sqrt(d)~N sqrt(eps).
Each complex channel gives inverse determinant, not inverse sqrt.
The exact holonomy weight, modulo Phi-independent constants, is
W_h(Phi)=R(Phi)(h^2+4 sin^2(Phi/2))^(-47)
                    (h^2+4 sin^2(Phi))^(-2).

Let U0, Upi be circle neighborhoods of radius pi/2 about 0 and pi.
Change variables Phi=h t at zero and Phi=pi+h t at pi:
h^97 integral_U0 W_h -> R(0) A,
A=integral_R (1+t^2)^(-47)(1+4t^2)^(-2) dt.
h^3 integral_Upi W_h -> R(pi) B, B=4^(-47) pi/4.
Domination uses sin(|x|)>=2|x|/pi on |x|<=pi/2; nonsingular first
factor on Upi bounded by 2^(-47). The rescaled integrands extended
by zero have integrable bounds on the real line. Therefore mass ratio
Upi/U0 ~ R(pi) B/(R(0) A) * h^94 = order eps^47. Normalized clock
measures converge weakly to a point mass at trivial holonomy; signed
angle Phi/h converges in law to A^-1(1+t^2)^(-47)(1+4t^2)^(-2).
Any continuous holonomy observable converges to its value at zero.
Nontrivial golden holonomy is NOT selected by this regulator removal.
Unregulated integral diverges at zero (order |Phi|^-98) and pi
(order |Phi-pi|^-4).

3. Limits, negative results, next step.
Only a particular mass-regulated standard measure, not all regulators,
physical quotients, Lorentzian dynamics or non-equilibrium drives.
No complete historical novelty audit, independent CI, Lean verification
or laboratory test. No physical gate closed. The underlying clock
generator and physical quotient/reference measure remain to be derived.
No target rail or charge backsolving. Q161 unit-charge mismatch unchanged.
RH archive untouched. The numerical test is a scalar R=1 control, NOT
full R evaluation or interval enclosure. Early pi asymptotic estimates
have large finite-boundary tails; smaller h resolves these without
relaxing assertions. Analytic theorem independent of quadrature.

Reproduce:
OPENBLAS_NUM_THREADS=1 python certificate.py /path/to/original_NOV7.py
Python 3, NumPy, SciPy, SymPy, mpmath, git. Only original definitions
prefix is executed; no frozen entropy evaluation. Original source
hash checked. Exact native incidence ranks, all 64 Walsh eigenvectors,
two rational determinant checks; native geometry gap and source checks
are numerical controls of analytic symmetry arguments.

Actual final local stdout:
exact edge nullities [3, 7, 5, 19, 11] charge-1 nullity 47 charge-2 nullity 2
smallest positive geometry stiffness 0.7639320225
exact 24-cycle determinant checks: 2/2
scaled origin mass coefficient 0.2413200352141232
scaled pi mass coefficient 3.96524739927444e-29
h 0.1 origin ratio 1.00001644849 pi ratio 386172976.483 pi/origin mass 6.34529247696e-114
h 0.01 origin ratio 1.00000016447 pi ratio 487035.83846 pi/origin mass 8.00272249446e-211
h 0.0001 origin ratio 1.00000000002 pi ratio 1.48818038636 pi/origin mass 2.44530190016e-404
h 0.000001 origin ratio 1.0 pi ratio 1.00000048817 pi/origin mass 1.6431496587e-592
h 0.00000001 origin ratio 1.0 pi ratio 1.0 pi/origin mass 1.64314885656e-780
PASS: exact native ranks, Walsh spectrum, determinant recurrence and regulator control
"""
import sys, subprocess
from pathlib import Path
import sympy as S
import mpmath as mp
import numpy as np

source=Path(sys.argv[1])
assert subprocess.check_output(['git','hash-object',str(source)],text=True).strip()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
ns={}
exec(source.read_text().split('# The KMS state')[0],ns)
counts=[]
for name in ns['names']:
    g=ns['geom'][name]
    b1=S.Matrix(g['b1'].astype(int)); b2=S.Matrix(g['b2'].astype(int))
    assert b1*b2==S.zeros(b1.rows,b2.cols)
    assert b1.rank()==g['V']-1 and b2.rank()==g['F']-1
    counts.append(b2.rows-b2.rank())
L5=5*S.eye(5)-S.ones(5)
assert L5.rank()==4 and L5*S.ones(5,1)==S.zeros(5,1)
assert counts==[3,7,5,19,11]
H=S.Matrix(ns['Hbits'].astype(int))
for w in range(64):
    v=S.Matrix([(-1)**((w&s).bit_count()) for s in range(64)])
    k=w.bit_count()
    assert H*v==2*k*(6-k)*v
# Numerical independent checks of exact symmetry arguments in report.
K=ns['Cbridge'].copy()
for name in ns['names']:
    g=ns['geom'][name]; o=g['offset']; V,E,F=g['V'],g['E'],g['F']; b1,b2=g['b1'],g['b2']
    K[o:o+V,o:o+V]+=b1@b1.T
    K[o+V:o+V+E,o+V:o+V+E]+=b2@b2.T
    K[o+V+E:o+V+E+F,o+V+E:o+V+E+F]+=b2.T@b2
    P=ns['Plinear'][:,g['v_offset']:g['v_offset']+V]
    assert np.linalg.norm(P@np.ones(V))<1e-12
w=np.linalg.eigvalsh(K)
assert sum(abs(w)<1e-10)==47 and w[47]>0
print('exact edge nullities',counts,'charge-1 nullity',sum(counts)+2,'charge-2 nullity',2)
print('smallest positive geometry stiffness',format(w[47],'.12g'))
# Exact recurrence for determinant at twist +/-1 (two independent constructions).
N=24
x=S.Rational(1,7)
a,b=S.Integer(2),2+x
for _ in range(2,N+1): a,b=b,(2+x)*b-a
for sign in [-1,1]:
    L=(2+x)*S.eye(N)
    for j in range(N-1): L[j,j+1]=L[j+1,j]=-1
    L[N-1,0]=L[0,N-1]=-sign
    assert L.det()==b-2*sign
print('exact 24-cycle determinant checks: 2/2')
# Regulator test on exactly factored flat-channel weight, constant remainder control.
# Split holonomy into fixed neighborhoods |Phi|<pi/2 and |Phi-pi|<pi/2.
mp.mp.dps=100
f=lambda t:(1+t*t)**-47*(1+4*t*t)**-2
A=2*mp.quad(f,[0,1,mp.inf]); B=4**-47*mp.pi/4
print('scaled origin mass coefficient',mp.nstr(A,16))
print('scaled pi mass coefficient',mp.nstr(B,16))
for h0 in ['0.1','0.01','0.0001','0.000001','0.00000001']:
    h=mp.mpf(h0); d=h*h; p=mp.pi
    def orig(t):
        z=h*t
        return (1+4*(mp.sin(z/2)/h)**2)**-47*(1+4*(mp.sin(z)/h)**2)**-2
    def other(t):
        z=h*t
        return (d+4*mp.cos(z/2)**2)**-47*(1+4*(mp.sin(z)/h)**2)**-2
    upper=p/(2*h)
    cuts=[0,1,5]+[mp.mpf(10)**j for j in range(1,12) if 5<mp.mpf(10)**j<upper]+[upper]
    ao=2*mp.quad(orig,cuts); bp=2*mp.quad(other,cuts)
    # pi region includes the finite boundary tail; tends to coefficient B as h->0.
    print('h',h0,'origin ratio',mp.nstr(ao/A,12),'pi ratio',mp.nstr(bp/B,12),'pi/origin mass',mp.nstr(h**94*bp/ao,12))
    assert abs(ao/A-1)<mp.mpf('0.01')
print('PASS: exact native ranks, Walsh spectrum, determinant recurrence and regulator control')
