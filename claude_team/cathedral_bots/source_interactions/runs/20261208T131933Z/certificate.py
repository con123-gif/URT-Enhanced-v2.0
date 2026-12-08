"""
Cathedral source interactions — left Hopf line mass-square cyclic rank obstruction
2026-12-08 13:19:33 UTC. Scoped locally executed theorem; independent review pending.
No RH work, fitted constants, Delta insertion, or physical gate closure.

PRIOR WORK / PROVENANCE
Q101 moving all-five source F e_x=P_h (C Pl s_x)^2, U_h isometric into
H64. Q125 nonzero 720 edge currents (among 1032 links), Q161 positive Hopf
eigenlines and 444 left + 444 right masses. Previous source_interactions
121600Z checkpoint: exact R cyclic rank 56 and A5 multiplicity obstruction.
This run tests the L source with a natural gauge-covariant spin extension.
Q125 git blob c50e208fe38c0ba031929a1f0e7d27697b29a667, SHA256
3809bcf86f0cecaacbec3e75807801910f259d221be187105eabc426e10fd943.
Q101 MOVING_ARF_DERIVATION.py; Q124 Q124_NATIVE_CHARGED_BARRIER.py;
Q161 Q161_THERMODYNAMIC_PHOTON_NATIVE_CERT.py, all under native archive.
State ledger blobs dd68baf057d534da9f1b36a4f01bb2ca747f2c00 and
91e1c96fdf5cc470174397d83fde377bc05685fd; relevant sections read.
AGENTS.md a45bff80c17a9ffcfe344ffd61366806e726226d.
Read sibling manager 130815Z and proof_integration 130214Z reports; spectral
normalization runs directory returned 404. Seven December 8 source packages
recovered; relevant report sections inspected, not every historical check rerun.
Prior private checkpoint recovered from mounted attachment after Library search
returned no matches. This is not an exhaustive history or CI review.

THEOREM 1 (conditional source extension).
Let L_x be the positive eigenline of native S_x=n_x.sigma, a physical
subspace of C^2. The candidate source B: direct_sum L_x -> H_h tensor C^2
is B(v)=sum_x F_x tensor v_x. This is the linear extension of the native
hidden chart tensored with the spin identity, restricted to the line bundle.
This construction is gauge-frame covariant: replacing u_x by e^{i theta_x}u_x
changes B columns and H by matching diagonal unitaries. U_h tensor I is
isometric, so the same moments are obtained on H64 tensor C^2. We do not
claim the original action uniquely selects this extension.

In a unit spin frame u_x, H_L,xy=i J_xy <u_x,U_xy u_y>, with
U_xy=(I+S_x S_y)/sqrt(2(1+n_x.n_y)); on eigenlines this matrix element
equals sqrt(2/(1+n_x.n_y)) <u_x,u_y>. These are the Q161 operators,
without using its frozen mass scale. Set A=H_L^2. The 11 blocks
T_j(2A/512-I) B*, j=0,...,10 span a subset of its cyclic space. Their
rank is at least 136, rigorously certified by the integer check below.
512 is merely a nonzero polynomial rescaling, not a physical parameter.
At any nonzero common hopping scale the cyclic space is unchanged.

If a 128-dimensional self-adjoint operator A' and B' had exactly the
same B(zI+A)^-1B* for all z>0, expansion at infinity implies equality
of all B A^j B* moments. Equality of inner products then defines an
isometry between the cyclic spans. The source span has dimension >=136
so H64 tensor C^2 cannot be such a realization, even without imposing
any rotational symmetry. A nonlocal kernel or additional carrier remains
possible. Numerical eigenspace and block-Krylov diagnostics independently
suggest rank 136 for A, 256 for H_L (not certified upper bounds). Earlier
R exact rank is 56; the direct-sum accessible square ranks are >=192
when retaining the two chirality-resolved source observables, not a claim
about arbitrary combined source observables. This is a new obstruction,
not a derivation of the physical measure or an absolute coupling.

THEOREM 2 (exact full mass degeneracy, independent of the chosen B).
Global 13-spin reversal r is a permutation of allowed states preserving
the native J, sending n_x to -n_x, and preserving U since S_x,S_y both
change sign. The spin antiunitary Theta=i*sigma_y conjugation sends
L_x to L_rx, commutes with SU(2) transport, squares to -1. Define
T on the bundle by (Tv)_rx=Theta v_x. Then T^2=-I and T H_L=-H_L T
(the factor i changes sign). Let C_x=(-1)^(number of negative outer
spins). Every nonzero current is an outer flip (centre currents vanish),
so C H_L=-H_L C; C commutes with T because reversal flips 12 outer spins.
Consequently CT is antiunitary, squares to -I and commutes with H_L.
Kramers degeneracy: a vector and CT of it are orthogonal eigenvectors.
C maps positive eigenvalues to negatives. Each nonzero squared mass
therefore has multiplicity divisible by four; zero multiplicity is also
divisible by four because total dimension is 444. For R, use the exact
global spin reversal equivalence of the two disconnected centre blocks
and outer-parity anticommutation, hence the same divisibility. This is
a spectral grouping, not a physical quotient, and no 64-fold action
division is implied. Charged Gaussian determinants still carry all
multiplicities absent an independently derived constraint or measure.
In particular trace/64 is not the ordinary trace of a finite collection
of unit-charge modes with the same mass response: total residue 888/64
is not integral (already at large z). This assertion is restricted to
that trace interpretation; fractional effective actions may be defined
by other physical premises, not selected here.

CERTIFICATE
Every interval operation uses exact integers at scale S=10^50, rounding
outward. Reconstruct axes from original Q124 Wcoef, source from original
Q125 pairs and rational Ph. Choose explicit unit spin frames from exact
axes, no float eigenvectors. For each complex entry the sum of real and
imaginary endpoint errors bounds its L1 error. H row norm <64. Sparse
fixed-point multiplication error e_out <=64 e_in +
ceil(deg*e_H*max_approx_entry/S)+2 in integer units. The Chebyshev
recurrence propagates these bounds. Float pivoted QR and inverse only
propose a 136-square minor and approximate inverse; exact integer
arithmetic checks that ||V M_exact-I||_infty <1 with complex L1 norm.
By the Neumann series M_exact is invertible. Thus no floating tolerance
is used in the rank conclusion. The exact certificate re-runs with a
different proposed minor provided the final inequality passes.

Executed on the native source, local sandbox:
scale=10^50; max_degree=4; H_entry_error_units=213; B_entry_error_units=13;
W_error_units=38747446384104191;
H_row_bound=3520608061105784969560780088775087600914905505024132 / 10^50;
minor_size=136;
certified_total_residual_numerator=
930675260894728470408544274251867158424666368731151837628866911994792020587303032848350445568
denominator=10^100; decimal residual=9.306752608947284e-08.
The script emits the exact selected rows, columns and bounds as JSON.
The original native import also executes the original Ward tests.
Earlier numerical diagnostic, separate code: rank B=16, ranks H_L=256,
H_L^2=136, H_R=56, H_R^2=56; Krylov dimensions
16,32,48,64,76,88,100,112,124,136; orthogonality residual 8.9044e-15.
The rank certificate was independently rerun for 129 and then 136.
A later numerical-only rerun timed out; prior numerical output retained.
No CI or independent reviewer has yet checked this work.

REPRODUCE
From a checkout of newtons-cathedral with original files intact:
OPENBLAS_NUM_THREADS=1 python certificate.py /path/to/repo
Alternatively point to the extracted native source package root.
Dependencies: numpy, scipy, sympy and original Q125 imports.
This code is the executed exact_rank.py (same arithmetic; docstring expanded).
Next gap: derive the actual charge-sensitive path measure/constraint from
the primitive action or retain all complementary determinant factors;
derive gauge-covariant memory, rather than declare 64 a physical divisor.
"""
import sys,runpy,math,json,hashlib
from pathlib import Path
import numpy as np
from scipy.linalg import qr
SCALE=10**50
class I:
    def __init__(self,a,b=None,raw=False):
        self.a=a if raw else a*SCALE; self.b=(a if b is None else b) if raw else (a if b is None else b)*SCALE
    def __add__(x,y):
        y=y if isinstance(y,I) else I(y); return I(x.a+y.a,x.b+y.b,True)
    __radd__=__add__
    def __neg__(x):return I(-x.b,-x.a,True)
    def __sub__(x,y):return x+-y
    def __mul__(x,y):
        y=y if isinstance(y,I) else I(y); p=[a*b for a in (x.a,x.b) for b in (y.a,y.b)];return I(min(p)//SCALE,-(-max(p)//SCALE),True)
    __rmul__=__mul__
    def __truediv__(x,y):
        y=y if isinstance(y,I) else I(y); assert y.a>0
        p=[(a*SCALE,b) for a in (x.a,x.b) for b in (y.a,y.b)];return I(min(a//b for a,b in p),max(-(-a//b) for a,b in p),True)
    def sqrt(x):
        assert x.a>=0;return I(math.isqrt(x.a*SCALE),math.isqrt(x.b*SCALE)+1,True)
    def mid(x):return (x.a+x.b)//2
    def err(x):return max(x.mid()-x.a,x.b-x.mid())
def za(z,w):return (z[0]+w[0],z[1]+w[1])
def zm(z,w):return (z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
def zc(z):return (z[0],-z[1])
def zs(z,x):return (z[0]*x,z[1]*x)
zero=(I(0),I(0)); sqrt5=I(5).sqrt(); phi=(I(1)+sqrt5)/2
base=Path(sys.argv[1]).resolve(); root=base/'research_archive' if (base/'research_archive').is_dir() else base/'final_selection/charged_native/research_archive'
path=root/'2026-11-15_q125_native_hidden_charged_join/Q125_NATIVE_WEDGE_CHARGED_COUPLING.py'
d=runpy.run_path(str(path)); n=444; masks=d['masks']; Ph=d['old']['Ph']; D=d['D']; wcoef=d['charge']['Wcoef'];
# exact axes and normalized positive-eigenline spinors, no floating eigenvectors.
axes=[]; spin=[]
for m in masks:
    w=[I(int(a))+int(b)*phi for a,b in wcoef[m]]; r=sum(t*t for t in w).sqrt(); x,y,z=w
    axes.append([t/r for t in w])
    # near z=0 either chart works; positive r+z required.
    if z.mid()>=0: a,b=(r+z,I(0)),(x,y); den=(2*r*(r+z)).sqrt()
    else: a,b=(x,-y),(r-z,I(0));den=(2*r*(r-z)).sqrt()
    spin.append([(a[0]/den,a[1]/den),(b[0]/den,b[1]/den)])
# F exact from Q125 rational pairs
F=[]
for f in range(20):
    row=[]
    for x in range(n):
        q=I(0)
        for j in range(20):
            c=Ph[f,j]; q=q+(I(int(c.p))/int(c.q))*(I(d['fa'][x][j])+d['fb'][x][j]*sqrt5)
        row.append(q/D**2)
    F.append(row)
# A=H, stored as sparse integer real/imag midpoint rows. Verify row bound.
rows=[[] for _ in range(n)]; eh=0; hmax=0
for (i,j),(a,b) in d['jfield'].items():
    if a==0 and b==0:continue
    c=I(a.numerator)/a.denominator+(I(b.numerator)/b.denominator)*sqrt5
    dot=sum(x*y for x,y in zip(axes[i],axes[j])); f=(I(2)/(I(1)+dot)).sqrt()
    z=zero
    for v,w in zip(spin[i],spin[j]):z=za(z,zm(zc(v),w))
    z=zs(z,f*c); re,im=-z[1],z[0]; hmax=max(hmax,abs(re.a),abs(re.b),abs(im.a),abs(im.b));eh=max(eh,re.err()+im.err());
    rows[i].append((j,re.mid(),im.mid()));rows[j].append((i,re.mid(),-im.mid()))
rowmax=max(sum(abs(a)+abs(b)+eh for j,a,b in row) for row in rows); assert rowmax<64*SCALE
# B* (n x 40) in fixed point. Componentwise complex L1 error <= eb/SCALE.
R=np.empty((n,40),object); J=np.empty_like(R); eb=0
for x in range(n):
    for f in range(20):
        for a in range(2):
            re,im=zs(zc(spin[x][a]),F[f][x]); k=2*f+a;R[x,k]=re.mid();J[x,k]=im.mid();eb=max(eb,re.err()+im.err())
# exact sparse products. For max component complex L1 norm, output error
# <=64*e_in + max_degree*eh*max_approx_input + 2 units (floor each part).
deg=max(map(len,rows))
def bound(r,j):return max(abs(a)+abs(b) for a,b in zip(r.flat,j.flat))
def mul(r,j,e):
    o=np.zeros_like(r);p=np.zeros_like(j)
    for i,row in enumerate(rows):
        for k,a,b in row:
            o[i]+=a*r[k]-b*j[k];p[i]+=a*j[k]+b*r[k]
    er=64*e+(deg*eh*bound(r,j)+SCALE-1)//SCALE+2
    return o//SCALE,p//SCALE,er
# T_j(2H²/512-I) B*, exact recurrence; every error bound integer units.
def op(r,j,e):
    a,b,x=mul(*mul(r,j,e));return a//256-r,b//256-j,(x+255)//256+e+2
r,j,e=R,J,eb; a,b,x=op(r,j,e); br=[r,a];bi=[j,b];errs=[e,x]
for k in range(2,11):
    c,f,y=op(a,b,x);c,f,y=2*c-r,2*f-j,2*y+e
    r,j,e,a,b,x=a,b,x,c,f,y;br.append(a);bi.append(b);errs.append(x)
R=np.column_stack(br);J=np.column_stack(bi); err=max(errs)
# QR chooses an arbitrary 136-minor. Verification below is integer-only.
W=np.array(R/SCALE,float)+1j*np.array(J/SCALE,float)
_,_,pc=qr(W,pivoting=True,mode='economic');cols=pc[:136];_,_,pr=qr(W[:,cols].T,pivoting=True,mode='economic');rr=pr[:136]
M= W[np.ix_(rr,cols)];V=np.linalg.inv(M); # candidate inverse (not proof)
vr=np.array([[int(float(z.real)*SCALE) for z in row] for row in V],object);vi=np.array([[int(float(z.imag)*SCALE) for z in row] for row in V],object)
mr=R[np.ix_(rr,cols)];mi=J[np.ix_(rr,cols)]; dr=vr@mr-vi@mi-np.eye(136,dtype=object)*SCALE**2;di=vr@mi+vi@mr
res=max(sum(abs(a)+abs(b) for a,b in zip(r,j)) for r,j in zip(dr,di));vn=max(sum(abs(a)+abs(b) for a,b in zip(r,j)) for r,j in zip(vr,vi));total=res+136*vn*err
assert total<SCALE**2, (total,SCALE**2)
out={'source_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'scale':str(SCALE),'max_degree':deg,'H_entry_error_units':str(eh),'B_entry_error_units':str(eb),'W_error_units':str(err),'H_row_bound':str(rowmax),'inverse_residual_bound_numerator':str(res),'inverse_row_norm_numerator':str(vn),'certified_total_residual_numerator':str(total),'denominator':str(SCALE**2),'certified_residual_decimal':float(total/SCALE**2),'minor_size':136,'rows':rr.tolist(),'columns':cols.tolist()}
print(json.dumps(out,indent=2));Path(__file__).with_name('exact_rank_results.json').write_text(json.dumps(out,indent=2))
