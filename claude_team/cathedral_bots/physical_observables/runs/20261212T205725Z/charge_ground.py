"""Exact charged classical bound for NOV7 geometry with explicit canonical time.
Run: python charge_ground.py pinned_nov7.py
No hidden rail or measured inputs. Model extension: fixed uniform clock links,
unit canonical kinetic energy, equal stripped portal, no entropy feedback.
"""
import sys,hashlib
from pathlib import Path
import sympy as S
import numpy as np
from scipy.linalg import eigh
path=Path(sys.argv[1]);data=path.read_bytes();assert hashlib.sha256(data).hexdigest()=='5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd'
code=data.decode().split('# The same 64 histories')[0];code='\n'.join(l for l in code.splitlines() if not l.startswith(('Delta=','eta=','r=','theta=')));n={};exec(code,n)
x=S.symbols('x');q=S.sqrt(5); K=n['Cbridge'].copy();vid=[];eid=[];fid=[];lowest_edge=None
expected={'tetrahedron':4,'cube':2,'octahedron':4,'dodecahedron':3-q,'icosahedron':5-q}
for name,g in n['geom'].items():
    o=g['offset'];v,e,f=g['V'],g['E'],g['F'];a=S.Matrix(g['b1'].astype(int));b=S.Matrix(g['b2'].astype(int));L0=a*a.T;L2=b.T*b;L1=b*b.T
    print(name,'vertex polynomial',S.factor(L0.charpoly(x).as_expr()),'face polynomial',S.factor(L2.charpoly(x).as_expr()))
    print(' edge null rank',e-b.rank(),'face null rank',f-b.rank());assert b.rank()==f-1
    # On each solid, normalized vertex/face dipoles are exact eigenvectors (algebraic geometric identity).
    # Certify stiffness eigenvalue multiplicities with exact graph char polynomials and numerical direct moment check.
    ell=expected[name]; w0=S.Poly(L0.charpoly(x).as_expr(),x,extension=q);w2=S.Poly(L2.charpoly(x).as_expr(),x,extension=q)
    p0=S.div(w0,S.Poly(x*(x-ell)**3,x,extension=q));assert p0[1].is_zero
    dual={'tetrahedron':'tetrahedron','cube':'octahedron','octahedron':'cube','dodecahedron':'icosahedron','icosahedron':'dodecahedron'}[name];ell2=expected[dual];p2=S.div(w2,S.Poly(x*(x-ell2)**3,x,extension=q));assert p2[1].is_zero
    # Every factor of the remaining polynomial has all real roots >=2: graph spectrum,
    # use exact derivative-free isolation of rational original polynomial's real algebraic roots.
    roots0=S.polys.polytools.real_roots(L0.charpoly(x).as_expr());roots2=S.polys.polytools.real_roots(L2.charpoly(x).as_expr())
    for roots,ev in ((roots0,ell),(roots2,ell2)):
        roots=list(roots);roots.remove(S.S.Zero)
        for i in range(3):
            j=next(j for j,r in enumerate(roots) if S.simplify(r-ev)==0);roots.pop(j)
        assert all((r-2).is_nonnegative for r in roots)
    phi=(1+q)/2; vals_exact=[S.S.Zero,S.S.One,-S.S.One,phi,-phi,1/phi,-1/phi]
    X=S.Matrix([[min(vals_exact,key=lambda a:abs(float(a)-val)) for val in row] for row in g['points']]);assert np.max(abs(np.array(X,float)-g['points']))<1e-12
    X2=S.Matrix([[sum(X[j,i] for j in face) for i in range(3)] for face in g['faces']]);assert (L0*X-ell*X).applyfunc(S.simplify)==S.zeros(v,3);assert (L2*X2-ell2*X2).applyfunc(S.simplify)==S.zeros(f,3)
    assert np.max(abs(np.array(L0,float)@g['Pdip']-float(ell)*g['Pdip']))<1e-12
    assert np.max(abs(np.array(L2,float)@g['Fdip']-float(ell2)*g['Fdip']))<1e-12
    K[o:o+v,o:o+v]+=np.array(L0,float);K[o+v:o+v+e,o+v:o+v+e]+=np.array(L1,float);K[o+v+e:o+v+e+f,o+v+e:o+v+e+f]+=np.array(L2,float)
    vid+=list(range(o,o+v));eid+=list(range(o+v,o+v+e));fid+=list(range(o+v+e,o+v+e+f))
    pos=[r for r in roots2 if r>0]; mn=min(pos)
    if lowest_edge is None or mn<lowest_edge:lowest_edge=mn
print('exact lowest positive curl eigenvalue',lowest_edge,'multiplicity',3);assert S.simplify(lowest_edge-(3-q))==0
ell=list(map(S.sympify,expected.values()));crit=S.simplify(sum(1/(e+3) for e in ell));print('M-2I rank-one positivity sum',crit,crit.evalf(15));assert (1-crit).is_positive
for label,ids in [('vertex',vid),('edge',eid),('face',fid)]:
    lam=np.linalg.eigvalsh(K[np.ix_(ids,ids)]);print(label,'null',sum(abs(lam)<1e-9),'positive minimum',min(lam[lam>1e-9]),'min multiplicity',sum(abs(lam-min(lam[lam>1e-9]))<1e-9))
# Full original 64 histories, quotient only two fixed zeros as in archived Gaussian integral.
h,U=eigh(n['Hbits']);print('Hbits spectrum',[(k,int(sum(abs(h-k)<1e-9))) for k in (0,10,16,18)]);assert min(h[h>1e-9])>4*float(lowest_edge)
# For any fixed uniform 24-link twist and native diagnostic r=pi/e, smin<=4r^2 sin^2(pi/48).
# Crude exact bound: pi<22/7, e>2, sin x<x, so smin<(22/14)^2*(22/(7*24))^2.
upper=S.Rational(22,14)**2*S.Rational(22,7*24)**2
print('uniform shift rational upper bound',upper,float(upper));assert (10-4*(lowest_edge+upper)).is_positive
print('all-twist hidden gap bound',float(10-4*(lowest_edge+upper)))
# At mu=sqrt(lambda_min+smin), H-mu Q is sum of kinetic squares + positive geometry
# quadratic + history Schur squares + strictly positive bare hidden quartic.
# Test independently on full 190 x24 fields, 64 histories, after quotient, using unit-charge rotating mode.
r=np.pi/np.e; vals,V=eigh(K);hist=U[:,h>1e-9];U3=n['Uh']@n['P3'];U5=n['Uh']@n['P5']; E=n['Eglobal'];R=n['C']@n['Iico']; rng=np.random.default_rng(0)

def calc(theta,remove_spatial_null,Q):
    modes=2*np.pi*np.arange(24)/24; s=2*r*r*(1-np.cos(modes-theta));t=2*r*r*(1-np.cos(modes-2*theta));m=int(np.argmin(s));sel=vals>1e-9 if remove_spatial_null else np.ones(190,bool);lam=max(0,min(vals[sel]));mu=np.sqrt(lam+s[m]);
    if mu<1e-9:return print('trivial twist with spatial nulls: infimum zero, no minimizer')
    z=np.exp(1j*modes[m]*np.arange(24))[:,None]*V[:,np.where(sel)[0][0]][None,:]*np.sqrt(Q/(24*mu));dz=1j*mu*z; y=np.zeros((24,64),complex);dy=y.copy();
    def values(z,dz,y,dy):
        zf=np.fft.fft(z,axis=0,norm='ortho');yf=np.fft.fft(y,axis=0,norm='ortho');b=(R@(E.T@z[:,vid].T)).T**2; b3=b@n['P3'];b5=b@n['P5'];B=b3@n['Uh'].T+b5@n['Uh'].T
        Vg=.5*(np.einsum('ij,jk,ik->',z.conj(),K,z).real+np.sum(s[:,None]*abs(zf)**2));Vh=.5*(np.einsum('ij,jk,ik->',y.conj(),n['Hbits'],y).real+np.sum(t[:,None]*abs(yf)**2));V4=.25*(np.linalg.norm(b3)**2+np.linalg.norm(b5)**2)-np.vdot(y,B).real
        energy=.5*(np.linalg.norm(dz)**2+np.linalg.norm(dy)**2)+Vg+Vh+V4;charge=(np.vdot(z,dz)+2*np.vdot(y,dy)).imag
        return energy,charge,np.linalg.norm(B)
    en,ch,bb=values(z,dz,y,dy);print('twist,remove_null,Q,mu,E-muQ,source',theta,remove_spatial_null,Q,mu,en-mu*ch,bb);assert abs(ch-Q)<1e-9 and abs(en-mu*ch)<1e-9 and bb<1e-10
    # independent random trial of full inequality with both hidden projectors, all modes and independent velocities.
    lo=np.inf
    for k in range(5):
        z=(rng.normal(size=(24,190))+1j*rng.normal(size=(24,190)))*.03; z=z@V[:,sel]@V[:,sel].T;dz=(rng.normal(size=z.shape)+1j*rng.normal(size=z.shape))*.03;dz=dz@V[:,sel]@V[:,sel].T
        y=(rng.normal(size=(24,64))+1j*rng.normal(size=(24,64)))*.03;y=y@hist@hist.T;dy=(rng.normal(size=y.shape)+1j*rng.normal(size=y.shape))*.03;dy=dy@hist@hist.T
        en,ch,_=values(z,dz,y,dy);lo=min(lo,en-mu*ch)
    print(' min random H-muQ',lo);assert lo>0
for theta in (0.,np.pi/7,np.pi/24):
    for rm in (True,False):calc(theta,rm,1.)
print('PASS: conditional global fixed-charge ground has no vertex/hidden source, with or without spatial-null projection at nontrivial twist; no physical mass identification')
