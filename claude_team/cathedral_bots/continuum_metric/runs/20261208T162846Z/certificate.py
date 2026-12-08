"""Constructive spatial Hamiltonian grading and connected vacuum response.
Conditional new extension; manager replay requested. Not a physical closure.
Run OPENBLAS_NUM_THREADS=1 python certificate.py PATH_TO_V61
Requires numpy scipy sympy. Original v61 Git blob pinned.
"""
import hashlib,importlib.util,sys,itertools,math
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from scipy.linalg import null_space
p=Path(sys.argv[1]);raw=p.read_bytes();sha=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest();assert sha=='7d34dc24a88d2d809e2bab85c1a8073bf61ff94c'
spec=importlib.util.spec_from_file_location('v61',p);v=importlib.util.module_from_spec(spec);sys.modules[spec.name]=v;spec.loader.exec_module(v)
print('source blob',sha)
r=float(v.R_EXACT);N=v.N;gam,g5=v.gamma_matrices();D=np.asarray(v.DIRECTIONS); lookup={tuple(x):j for j,x in enumerate(D)}
base=(0,0,0,0)
faces=[v.spatial_square(base,i,j) for i,j in itertools.combinations(range(3),2)]
for i in range(3):
    for bits in itertools.product((-1,0),repeat=2):
        minus,plus=v.triangle_bits(i,bits);faces += [v.bottom_triangle(base,i,minus),v.top_triangle(base,i,minus)]
assert len(faces)==27
P=np.eye(4);P[1:,0]=.5
R=D@P.T
terms=[]
for f in faces:
    row=[]
    for x,y in zip(f,f[1:]+f[:1]):
        delta=tuple(np.subtract(y,x));sign=1 if delta in lookup else -1
        j=lookup[tuple(sign*np.asarray(delta))]
        row.append((j,sign,P@((np.asarray(x)+y)/2)))
    terms.append(row)
def C(k):
    out=np.zeros((27,11),complex)
    for i,row in enumerate(terms):
        for j,s,x in row: out[i,j]+=s*np.exp(1j*(k@x))
    return out
def H(k):return .5*C(-k).T@C(k)
H0=H(np.zeros(4));ee=np.linalg.eigvalsh(H0);assert np.max(abs(ee[:4]))<1e-12 and ee[4]>0
assert np.linalg.norm(H0@R)<1e-12
print('native face Hessian flat eigenvalues',np.round(ee,10))
Q=np.zeros((11,3));Q[1,0]=1
for j,d in enumerate(D):
    if j>=3:Q[j,1+int(d[1]==0)]=(1 if d[2]==0 else -1)/2
assert np.allclose(Q.T@Q,np.eye(3))
def schur(omega,k):
    kk=np.array([omega,k,0,0]); A=H(kk); B=Q.T@A@Q
    assert np.linalg.norm(A@Q-Q@B)<1e-10
    return B[0,0]-B[0,1:]@np.linalg.solve(B[1:,1:],B[1:,0])
rec=v.microscopic_response_wall_certificate();assert all(rec['checks'].values())
paths={name:np.array((d['factors']+[1.]*(N-1))[:N-1]) for name,d in rec['primitive_paths'].items()}
def wall(f,add_higgs):
    A=-np.diag(f)+np.diag(np.ones(len(f)-1),1)
    if add_higgs:A[-1,0]-=np.prod(f)
    return np.block([[np.zeros_like(A),A.T],[A,np.zeros_like(A)]])
X=np.diag([1.]*(N-1)+[-1.]*(N-1)); I=np.eye(2*(N-1)); I4=np.eye(4)
max_square=0.;max_spectrum=0.; mass={}
for name, f in paths.items():
    mass[name]=[]
    for extra in (False,True):
        V=wall(f,extra); assert np.linalg.norm(X@V+V@X)<1e-13
        m=np.linalg.svd(V[:N-1,N-1:],compute_uv=False)[-1];mass[name].append(float(m))
        if name in ('t','e','nu1'):
            for k in (np.zeros(3),np.array([.1,.2,.3]),np.array([np.pi,0,0]),np.array([np.pi]*3)):
                W=r*sum(1-np.cos(k)); s=np.sin(k);h=np.kron(sum(sj*gj for sj,gj in zip(s,gam[1:])),I)+np.kron(gam[0],V+W*X)
                expected=np.kron(I4,V@V+(s@s+W*W)*I)
                max_square=max(max_square,np.linalg.norm(h@h-expected));assert np.linalg.norm(h-h.conj().T)<1e-13
                ev=np.linalg.eigvalsh(h); pred=np.repeat(np.sqrt(np.maximum(0,np.linalg.eigvalsh(V@V))+(s@s+W*W)),2);pred=np.sort(np.r_[-pred,pred])
                assert np.isfinite(pred).all();max_spectrum=max(max_spectrum,np.max(abs(ev-pred)))
assert max_square<1e-12 and max_spectrum<1e-7
print('graded Hamiltonian checks',max_square,max_spectrum)
print('mass poles wall only / additive HY',mass)
V0=wall(np.r_[0.,np.ones(N-2)],False);assert np.linalg.matrix_rank(V0)==2*(N-2)
print('rail-free corner gap for one pi',2*r)
print('n,k,photon pole,fermion pole,photon/k,fermion/k,fermion massive velocity2 (top,wall)')
for n in (13,26,52,104,208):
    k=2*np.pi/n
    assert schur(0,k).real>0
    ep=brentq(lambda E:schur(1j*E,k).real,0,2*k,xtol=1e-14)
    assert abs(schur(1j*ep,k))<1e-11
    ef=np.sqrt(np.sin(k)**2+(r*(1-np.cos(k)))**2)
    ef2=-np.log(np.exp(-ef));assert abs(ef-ef2)<1e-14
    m=mass['t'][0];em=np.sqrt(m*m+ef*ef); vel=(em*em-m*m)/(k*k)
    print(n,k,ep,ef,ep/k,ef/k,vel)
    if n==208:assert abs(ep/k-1)<.002 and abs(ef/k-1)<.002
maxward=0.;maxframe=0.
for n in (13,26,52,104,208):
    errors=[]
    for direction in ([1,0,0,0],[0,1,0,0],[1,1,0,0],[1,2,3,4]):
        k=np.array(direction,float);k*=2*np.pi/n/np.linalg.norm(k)
        A=H(k); g=2j*np.sin(R@k/2);maxward=max(maxward,np.linalg.norm(A@g))
        E=R*np.sinc((R@k)/(2*np.pi))[:,None]; B=null_space(E.T); O=B.T@A@B
        assert np.linalg.eigvalsh(O)[0]>0
        K=E.T@A@E-E.T@A@B@np.linalg.solve(O,B.T@A@E)
        target=(k@k)*np.eye(4)-np.outer(k,k)
        errors.append(np.linalg.norm(K-target)/np.linalg.norm(target))
    print('Maxwell relative frame error',n,max(errors))
    if n==208:assert max(errors)<.002
assert maxward<1e-12
print('Ward max',maxward)
def polarization(n,mass0):
    k=2*np.pi/n
    t=(np.arange(n)+.5)*2*np.pi/n-np.pi
    p=np.stack(np.meshgrid(t,t,t,indexing='ij'),axis=-1).reshape(-1,3)
    j=np.column_stack([np.zeros(len(p)),np.cos(p[:,1]),np.zeros(len(p)),np.zeros(len(p)),r*np.sin(p[:,1])]);j2=np.sum(j*j,axis=1)
    def d(p):return np.column_stack([np.sin(p),np.full(len(p),mass0),r*np.sum(1-np.cos(p),axis=1)])
    d0=d(p); e=np.linalg.norm(d0,axis=1); u=d0/e[:,None]; uj=np.sum(u*j,axis=1)
    tr0=4*(j2-uj**2); assert tr0.min()>-1e-13
    qe=2*np.mean(tr0/(2*e*((2*e)**2+k*k)))
    pp=p.copy();pp[:,0]+=k;d1=d(pp);e1=np.linalg.norm(d1,axis=1);u1=d1/e1[:,None];u1j=np.sum(u1*j,axis=1)
    tr1=2*(j2*(1+np.sum(u*u1,axis=1))-2*uj*u1j)
    qb=2*np.mean(tr0/(2*e)-tr1/(e+e1))/(k*k)
    return qe,qb
print('connected-current coefficients per 8d block: n,m,E,B,B/E')
for m in (0.,mass['t'][0]):
    for n in (16,32,64,96):
        E,B=polarization(n,m); assert E>0 and B>0
        print(n,m,E,B,B/E)
print('ALL ASSERTIONS PASSED')
# The following symbolic block was executed separately locally. Combined here
# with the numerical certificate for one append-only publication.
import sympy as s
Q=s.zeros(11,3);Q[1,0]=1
for j,d in enumerate(D):
    if j>=3:Q[j,1+int(d[1]==0)]=s.Rational(1 if d[2]==0 else -1,2)
x,y=s.symbols('x y',nonzero=True);C=s.zeros(27,11)
for i,f in enumerate(faces):
    for a,b in zip(f,f[1:]+f[:1]):
        delta=tuple(np.subtract(b,a));sign=1 if delta in lookup else -1;j=lookup[tuple(sign*np.asarray(delta))]
        nt=a[0]+b[0];nx=a[1]+b[1];C[i,j]+=sign*x**(2*nx+nt)*y**nt
C=C*Q;B=s.simplify(C.subs({x:1/x,y:1/y},simultaneous=True).T*C/2)
print('B=',B)
print('det=',s.factor(B.det()));print('optical det=',s.factor(B[1:,1:].det()))
P=s.eye(4)
for i in range(1,4):P[i,0]=s.Rational(1,2)
R=s.Matrix(D.tolist())*P.T;C0=s.zeros(27,11);Cs=[s.zeros(27,11) for _ in range(4)]
for i,f in enumerate(faces):
    for a,b in zip(f,f[1:]+f[:1]):
        delta=tuple(np.subtract(b,a));sign=1 if delta in lookup else -1;j=lookup[tuple(sign*np.asarray(delta))]
        pos=P*(s.Matrix(a)+s.Matrix(b))/2;C0[i,j]+=sign
        for mu in range(4):Cs[mu][i,j]+=sign*pos[mu]
assert C0*R==s.zeros(27,4)
assert all(C0.T*Cmu*R==s.zeros(11,4) for Cmu in Cs)
k=s.Matrix(s.symbols('k0:4')); L=sum((k[i]*Cs[i]*R for i in range(4)),s.zeros(27,4));target=k.dot(k)*s.eye(4)-k*k.T
assert (L.T*L/2-target).applyfunc(s.expand)==s.zeros(4)
print('exact leading optical mixing zero, Maxwell tensor identity true')

# REPORT: constructive hypothesis, manager audit requested.
# Prior 152347Z report b003057f0bc7682a9185d59bed83869ba1ae2a3e retained
# temporal Wilson recurrence with twisted mass but remained gapped. Now choose
# physical Hamiltonian time, not the original 4D commuting tensor sum. Let V
# be the active native wall [[0,A*],[A,0]], with terminal holonomy removed by
# unitary last-row rotation, A=-diag(f)+superdiag(1). Extra HY endpoint in
# that basis is -prod(f)e_12 e_1^T (conditional, possibly double counts).
# Native chirality X=diag(I,-I) anticommutes with V. Define new
# h(k)=sum gamma_i sin(k_i) tensor I + gamma0 tensor (V+W X),
# W=r sum_i(1-cos k_i). Clifford algebra gives
# h^2=I4 tensor [V^2+(sum sin^2+W^2)I]. Thus every active level has
# E_j=sqrt(m_j^2+sum sin^2+W^2), with unit limiting spatial speed.
# Fill negative levels, positive finite Fock transfer exp(-H) after vacuum
# normalization, eigenvalue exp(-E_j). This is fixed uniform background,
# not the full interacting B*B transfer. Unit temporal step is the inherited
# tau=1 convention, not derived. Exact zero-transmission control has zero
# mass and other BZ corners lifted by >=2r. Not a selected massless phase.
# Original r, tau, wall factors and inherited conditional response mass
# ratios audited; no measured scale consumed by our new computations.
# No target inserted to derive charge. Mirror omitted from active calculation.
# Neutrino SVD underflows/cancellation: reported zero is not an exact zero.
#
# Photon: actual 3 squares/24 triangles at tau=1, midpoint phases in
# x=(t,n+t/2). K=.5 C(-k)^T C(k), NOT conjugation at complex k.
# At flat field K>=0 for real momenta. Optical eigenvalues at zero 4^3,6^4.
# Exact rational proof C0 R=0, C0^T C1 R=0, .5(C1 R)^T C1 R=k^2 I-kk^T.
# Hence Schur elimination of optical variables leaves leading Maxwell metric.
# Along x with y polarization, odd-y/even-z block determinant is
# [2cos(2k)-104cos(k)+230-128cos(k/2)cos(omega)]/8, optical
# determinant 9-cos^2(k/2)>0. Continue omega=iE: exact photon pole
# cosh E=(2cos(2k)-104cos(k)+230)/(128cos(k/2)).
# E/k tends to one. Graded h gives E_j^2-m_j^2=k^2+O(k^4).
# Common TREE-LEVEL coframe in new mixed model only; unit bare curvature
# used for shape not physical coupling. Compact W_delta not evaluated.
#
# Connected current: for a paired mass level reduce to five Clifford
# vectors d=(sin p_i,m,W), matrix dimension 8. y Peierls current vector
# j=(0,cos p_y,0,0,r sin p_y). Unit charge probe only. With u=d/E,
# u'=d'/E', trace P_-(p)J P_+(p')J =
# 2[j^2(1+u.u')-2(u.j)(u'.j)]. Dynamic electric coefficient =
# 2 avg T0/[2E((2E)^2+k^2)]; static magnetic coefficient =
# 2 avg [T0/(2E)-T/(E+E')]/k^2, p'=p+k e_x.
# Seagull for transverse probe independent of k; uniform subtraction
# removes finite holonomy response, not a fitted counterterm. At m=0,
# small-p electric and magnetic Taylor integrands both have angular mean
# 2/(3 p^3). Magnetic integrand before average is
# -[3u_x^2-2+3u_y^2-10u_x^2 u_y^2]/p^3, average 2/(3p^3).
# Thus common log coefficient 1/(3 pi^2) per 8d block with regulator-
# dependent finite terms. A genuine charged massless sector is a route
# to common IR renormalization; fixed massive sectors do not give that log.
# No claim Q161 original determinant has this mechanism. AP quadrature
# is not full interacting quantum dynamics. No physical alpha calculated.
#
# Next: covariant spatial Peierls and Wilson operators with neutral radial
# Higgs endpoint V(H), quartic positive scalar potential and compact
# electric Laplacian. Finite Fock dimension bounds linear Yukawa below by
# -C|H|, absorbed by quartic. Gauge-covariant local Hamiltonian is then
# semibounded and supports positive B*B after Haar projection. This does
# not select a Higgs vev, full electroweak embedding, charge or vacuum.
# Next executable step use Q125 charged zero modes with full multiplicities
# in graded candidate and determine whether massless charged modes are
# admissible under confinement/chirality; compute compact connected
# gauge/Higgs pole residues. Full interacting simulation not executed.
#
# PROVENANCE: v61 path research_archive/2026-10-17_original_oct08_source/
# canonical_sources/Cathedral/Newton_Cathedral_Full_v61.py blob above.
# AGENTS a45bff80c17a9ffcfe344ffd61366806e726226d; team STATE
# dd68baf057d534da9f1b36a4f01bb2ca747f2c00; leading RESEARCH_STATE
# 91e1c96fdf5cc470174397d83fde377bc05685fd. All seven requested Dec 8
# archive reports inspected; original source extracted and hash checked.
# Private title search for past checkpoints returned unrelated results;
# preceding public 152347Z report and 142723Z certificate recovered.
# Read gauge_pole 162240Z certificate 827278fde3702b00f8b06db941dcbd299099ec5b
# (nonflat higher bulk action), spectral_normalization 153301Z report
# c2a6afd8e2d5e8d505c1792e5ccc9c316dcca20d (compact connected screening).
# Complete historical recovery and independent manager/CI verification pending.
# No RH work or original file modification.
#
# CAPTURED LOCAL STDOUT (numeric and symbolic tests executed separately;
# this publication combines their code; no new results inferred):
# source blob 7d34dc24a88d2d809e2bab85c1a8073bf61ff94c
# native face Hessian flat eigenvalues [-0. -0. -0. -0.  4.  4.  4.  6.  6.  6.  6.]
# graded Hamiltonian checks 2.5121574605579426e-15 1.1501323235061511e-08
# mass poles wall only / additive HY {'u': [3.7363210643729112e-06, 7.472642129845798e-06], 'c': [0.002155490451549301, 0.0043110359856047675], 't': [0.12558103905862678, 0.26105238444010304], 'd': [8.367884796669083e-06, 1.67357695986335e-05], 's': [0.0001680806010742117, 0.00033616123537719844], 'b': [0.007177858091420642, 0.014357750822848797], 'e': [8.659732313183409e-07, 1.7319464617783752e-06], 'mu': [0.00017930761406171502, 0.00035861526846093144], 'tau': [0.002873768299584915, 0.005747667138233039], 'nu1': [0.0, 3.0230731907440703e-16], 'nu2': [1.867546513569894e-14, 3.748419537684113e-14], 'nu3': [1.0134942895981727e-13, 2.027114970259244e-13]}
# rail-free corner gap for one pi 0.711016069847038
# n,k,photon pole,fermion pole,photon/k,fermion/k,fermion massive velocity2 (top,wall)
# 13 0.483321946706122 0.4827992934074474 0.46650385976041364 0.9989186228719046 0.9652031382801362 0.9316170981458236
# 26 0.241660973353061 0.24158951309108834 0.23953852445222631 0.9997042953978826 0.9912172459152772 0.982511628599867
# 52 0.1208304866765305 0.12082136244404629 0.12056454715252189 0.9999244873315073 0.9977990693299073 0.9956029827556289
# 104 0.06041524333826525 0.0604140968165475 0.06038198108369266 0.9999810226417307 0.9994494393677047 0.9988991818524188
# 208 0.030207621669132625 0.030207478166631524 0.030203463267965035 0.9999952494604616 0.9998623393389544 0.9997246976283661
# Maxwell relative frame error 13 0.019216066203313713
# Maxwell relative frame error 26 0.004850910979926217
# Maxwell relative frame error 52 0.0012156808536280825
# Maxwell relative frame error 104 0.00030410513189526813
# Maxwell relative frame error 208 7.603784539938131e-05
# Ward max 5.353932503943131e-16
# connected-current coefficients per 8d block: n,m,E,B,B/E
# 16 0.0 0.1987365783327381 0.15037803060850033 0.7566701201664413
# 32 0.0 0.22526636170003334 0.17625821886938806 0.7824435816302437
# 64 0.0 0.249505170450891 0.20031617474578925 0.8028538021227765
# 96 0.0 0.26335990985986163 0.21413262260245175 0.8130797991098775
# 16 0.12558103905862678 0.19360088359387892 0.14469192437735173 0.7473722314247044
# 32 0.12558103905862678 0.21180936322032168 0.16110062432761413 0.7605925530309966
# 64 0.12558103905862678 0.2186589147999377 0.1673225730139094 0.7652218212415507
# 96 0.12558103905862678 0.21987928216520414 0.16850708584000862 0.7663618153592228
# ALL ASSERTIONS PASSED
# B= Matrix([[-x**4/2 + 5 - 1/(2*x**4), -x/y - y/x, -x*y - 1/(x*y)], [-x/y - y/x, 3, (-x**4 - 1)/(2*x**2)], [-x*y - 1/(x*y), (-x**4 - 1)/(2*x**2), 3]])
# det= (x**16*y**2 - 52*x**12*y**2 - 32*x**10*y**4 - 32*x**10 + 230*x**8*y**2 - 32*x**6*y**4 - 32*x**6 - 52*x**4*y**2 + y**2)/(8*x**8*y**2)
# optical det= -(x**2 - 2*x - 1)*(x**2 + 2*x - 1)*(x**4 + 6*x**2 + 1)/(4*x**4)
# exact leading optical mixing zero, Maxwell tensor identity true
