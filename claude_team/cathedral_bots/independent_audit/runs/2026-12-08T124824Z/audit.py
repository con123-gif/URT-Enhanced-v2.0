"""Independent audit, 2026-12-08T124824Z. Scoped theorem, local verification; external CI/review pending.

RESULT: The unquotiented NOV7 full_action does not define a normalizable positive
Gibbs measure with complex Lebesgue field measures and Haar clock integration.
Assume positive common inverse action scale b, or any smooth clock density
bounded below near the relevant holonomies. This is not a claim about a
separately justified quotient or a fixed nonsingular clock.

Proof:
The five native solid edge terms are ||b2.T a||^2/2. From b1 b2=0,
rank b1=V-1 and rank b2=F-1, there are exactly 45 spatial edge
null directions (3+7+5+19+11). The native Cbridge has no edge rows;
the nonlinear source and entropy depend only on vertices. Each such
complex direction therefore has kernel r^2 L_1 on the 24-clock.
Hbits has two Walsh zero modes (constant and parity), since the
Walsh eigenvalue of weight k is 2k(6-k). The native M(P3+P5)
source is exactly orthogonal to them, so they have only r^2 L_2.
These 47 complex channels split orthogonally from the other fields.
No use of the frozen rail, measured target, or fitted constants.

For total link holonomy Phi, the shift-minus-phase matrix D_q has
only two determinant permutations, giving det L_q = |det D_q|^2
= |1-exp(i*q*Phi)|^2. Thus complex Gaussian integration gives
(2*pi/(b*r^2))^24 / det L_q per channel. Their product contains
W(Phi) = [4 sin^2(Phi/2)]^(-45) [4 sin^2(Phi)]^(-2)
times a Phi-independent positive constant.
Haar product measure pushes forward to uniform Phi. On a compact
ball of all remaining variables the action is bounded above uniformly
in clock angles, giving a strictly positive lower bound on its
integrated weight. Tonelli proves divergence: W behaves as
|Phi|^(-94) at zero and |Phi-pi|^(-4) at pi. Other null modes
can only strengthen this result. Even removing all edge gradients
does not cure the history divergence. Defined clock phase gauge
fixing does not remove radial amplitudes or the invariant holonomy.

The source explicitly defines history_logdet_without_zero: it removes
both spatial Hbits zero branches for ALL clock phases. At generic
holonomy their clock energies are positive. Their omitted determinant
term is 2 log(4 sin^2 Phi)+2*24 log(r^2), gauge invariant but not
holonomy independent. This is a restriction of the carrier, not a
constant normalization of the unquotiented full_action. A justified
quotient, fixed clock, regulator, or clock measure vanishing sufficiently
fast could change the conclusion; none is excluded by this proof.

Independent manager review: AGREE within scope. Conditional face
quartets have jI+r^2 L_1, invariant under independent constant U(4)
rotations. The bounds (3/5)B3 <= B5 <=
((3+4*r^2)/(5+4*r^2))B3 follow eigenvalue-wise. The trace
formula follows by geometric Poisson series, retaining harmonics
multiples of 24. The manager correctly assumes a positive normalizable
measure; our result shows that the unquotiented Haar/Lebesgue
candidate fails this premise. No quantum number population inferred.

Source provenance: unchanged cathedral_constructed_joint_dynamics_2026_11_07.py
from Cathedral_original_action_selective_transfer_2026-12-08.zip,
byte-identical to native_nov7.py inside sibling package
claude_team/cathedral_bots/research_manager/checkpoints/
Cathedral_worker_manager_20261208T121212Z.zip.
SHA256 5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd.
Branch newtons-cathedral: claude_team/STATE.md blob dd68baf057d534da9f1b36a4f01bb2ca747f2c00;
docs/RESEARCH_STATE.md blob 91e1c96fdf5cc470174397d83fde377bc05685fd (leading records);
AGENTS.md and bot README inspected. Read prior redteam, manager,
hidden_selector, spectral_normalization, exact_certification,
geometric_transfer and source_interactions checkpoint reports.
Not all base packages rematerialized this run; previous audit inspected
all seven. Full Wilson and scattering computations not rerun. Sibling
root read; entropy_dynamics/runs lookup returned 404. Initial symbolic
test timed out, replaced with exact Walsh and two-permutation checks;
final run exited 0. Unrelated spreadsheet warmup warning on stderr.
No RH changes, no gate closed, no external CI. Next gap: derive actual
physical gauge quotient and reference measure, retain every
holonomy-dependent determinant contribution unless physically removed,
then derive clock/hidden observables without inserting target odds.

Reproduce: extract native_nov7.py from the manager checkpoint and run
OPENBLAS_NUM_THREADS=1 python audit.py native_nov7.py
with Python, numpy, scipy, sympy, mpmath.

Actual final stdout:
NOV7 SHA256 5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd
exact edge flat dimensions [3, 7, 5, 19, 11] sum 45
history nullity 2; both source-orthogonal
12 full-action null-sector second differences max relative error 1.08e-15
exact 24-site det D = w^24-1
clock density log slope at 0 -93.99999999999999981010474
clock density log slope at pi -3.999999999999999487641085
28 direct manager covariance comparisons max absolute error 6.792e-72
PASS (scoped audit; no physical gate closed)
"""
import sys, pathlib, hashlib
import numpy as np
import sympy as sp
import mpmath as mp
source=pathlib.Path(sys.argv[1]).read_bytes()
print("NOV7 SHA256",hashlib.sha256(source).hexdigest())
# Execute original geometry and full_action, not subsequent experiments or selector diagnostics.
ns={"__name__":"audit_original"}
exec(compile(source.decode().split("# The KMS state is a clean internal reference")[0],sys.argv[1],"exec"),ns)
g=ns["geom"]; n=ns["N"]; H=ns["Hbits"]; U=ns["Uh"]; B=ns["Cbridge"]; r=ns["r"]
V=[]
for name in ns["names"]:
    x=g[name]; b1=sp.Matrix(x["b1"].astype(int)); b2=sp.Matrix(x["b2"].astype(int))
    assert b1*b2==sp.zeros(x["V"],x["F"])
    assert b1.rank()==x["V"]-1
    assert b2.rank()==x["F"]-1
    assert x["E"]-b2.rank()==b1.rank()
    o=x["offset"]+x["V"]
    assert np.count_nonzero(B[o:o+x["E"],:])==0
    V.append(b1.rank())
print("exact edge flat dimensions",V,"sum",sum(V))
assert sum(V)==45
ones=np.ones(64,dtype=int)
par=np.array([(-1)**i.bit_count() for i in range(64)])
Hi=sp.Matrix(H.astype(int))
W=np.array([[(-1)**((i&j).bit_count()) for j in range(64)] for i in range(64)],dtype=int)
assert np.array_equal(W@W.T,64*np.eye(64,dtype=int))
energies=np.array([2*j.bit_count()*(6-j.bit_count()) for j in range(64)])
assert np.array_equal(H.astype(int)@W,W*energies)
assert np.count_nonzero(energies==0)==2
C=sp.Matrix(ns["C"].astype(int)); M=sp.Matrix(ns["M"].astype(int)); L=sp.Matrix(ns["Lface"].astype(int))
Ph=sp.eye(20)-C*(C.T*C).inv()*C.T
P3=Ph*(5*sp.eye(20)-L)/2; P5=Ph*(L-3*sp.eye(20))/2
assert Hi*M*P3==18*M*P3 and Hi*M*P5==16*M*P5
assert Ph*M.T*sp.Matrix(np.stack((ones,par),axis=1))==sp.zeros(20,2)
print("history nullity 2; both source-orthogonal")
rng=np.random.default_rng(841)
maxerr=0.
for _ in range(12):
    theta=rng.uniform(-np.pi,np.pi,n)
    z=(rng.normal(size=(n,190))+1j*rng.normal(size=(n,190)))*.01
    y=(rng.normal(size=(n,64))+1j*rng.normal(size=(n,64)))*.01
    dz=np.zeros_like(z)
    for x in g.values():
        o=x["offset"]+x["V"]
        dz[:,o:o+x["E"]]=rng.normal(size=(n,x["V"]))@x["b1"]
    dy=rng.normal(size=(n,2))@np.stack((ones,par))
    act=ns["full_action"]
    v=act(z+dz,y+dy,theta)+act(z-dz,y-dy,theta)-2*act(z,y,theta)
    L1=ns["clock_laplacian"](theta,1); L2=ns["clock_laplacian"](theta,2)
    target=r*r*(np.vdot(dz,L1@dz)+np.vdot(dy,L2@dy)).real
    err=abs(v-target)/max(1,abs(target));maxerr=max(maxerr,err)
    assert err<1e-11
print("12 full-action null-sector second differences max relative error",format(maxerr,".3g"))
w=sp.symbols("w"); D=sp.zeros(n)
for j in range(n):
    D[(j+1)%n,j]=1; D[j,j]=-w
for value in [-2,-1,0,1,2]:
    assert D.subs(w,value).det()==value**n-1
# Only identity and full cyclic shift permutations survive: w^24-1.
print("exact 24-site det D = w^24-1")
mp.mp.dps=70
for center,expected in [(mp.mpf(0),-94),(mp.pi,-4)]:
    def logweight(x):
        p=center+x
        return -45*mp.log(4*mp.sin(p/2)**2)-2*mp.log(4*mp.sin(p)**2)
    h=mp.mpf("1e-8")
    slope=(logweight(h/10)-logweight(h))/mp.log(mp.mpf(".1"))
    assert abs(slope-expected)<mp.mpf("1e-12")
    print("clock density log slope at", "0" if center==0 else "pi",mp.nstr(slope,25))
rr=mp.pi/mp.e; err=mp.mpf(0)
for phi in [mp.mpf(k)/7 for k in range(14)]:
    for j in [3,5]:
        d=mp.sqrt(j*(j+4*rr**2)); a=(2*rr**2/(j+2*rr**2+d))**24
        formula=(1-a*a)/(d*(1-2*a*mp.cos(phi)+a*a))
        direct=sum(1/(j+rr**2*(2-2*mp.cos((2*mp.pi*k+phi)/24))) for k in range(24))/24
        err=max(err,abs(formula-direct))
assert err<mp.mpf("1e-65")
print("28 direct manager covariance comparisons max absolute error",mp.nstr(err,4))
print("PASS (scoped audit; no physical gate closed)")
