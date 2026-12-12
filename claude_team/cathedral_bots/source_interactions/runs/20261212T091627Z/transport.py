"""Rooted connection-harmonic dressing on manager's 190 graph.
Explicit variational extension, not primitive or a physical Gate B closure.
Usage: python transport.py PATH_TO_NOV7
"""
import sys, pathlib, hashlib
import numpy as np
import scipy.linalg as la
import sympy as sp
import networkx as nx
src=pathlib.Path(sys.argv[1]); print('NOV7 SHA256',hashlib.sha256(src.read_bytes()).hexdigest())
raw=src.read_text().split('# The same 64 histories')[0]
raw='\n'.join(l for l in raw.splitlines() if not l.startswith(('Delta=','eta=','theta=')))
a={};exec(compile(raw,str(src),'exec'),a)
# Same 364 manager edges: native incidence plus explicitly declared intersolid tree.
G=np.asarray(a['D']); n=len(G); edges=[(i,j) for i,j in zip(*np.where(np.triu(G!=0,1)))]; roots=[a['geom'][s]['offset'] for s in a['names']]
edges+=list(zip(roots,roots[1:])); assert len(edges)==364
B=np.zeros((len(edges),n));
for k,(i,j) in enumerate(edges): B[k,i]=1;B[k,j]=-1
assert np.linalg.matrix_rank(B)==189
verts=[i for name in a['names'] for i in range(a['geom'][name]['offset'],a['geom'][name]['offset']+a['geom'][name]['V'])]
X=a['C']@a['Plinear']; P=a['Ph']; U=a['Uh']
# Independent floating check only, exact support proof is in support.py.
for key in ['P3','P5']:
    norms=[np.linalg.norm(a[key]@(X[:,i]*X[:,j])) for i in range(50) for j in range(i,50)]
    print(key,'numerical support',sum(x>1e-10 for x in norms),'min norm',min(norms))
# Connection energy uses transport exp(i A_ij) from j to i. Geometric signs
# are not included: a zero connection must have constant section.
def lap(A):
    L=np.diag(np.sum(abs(B),axis=0)).astype(complex)
    for k,(i,j) in enumerate(edges):L[i,j]=-np.exp(1j*A[k]);L[j,i]=L[i,j].conjugate()
    return L

def section(A,root):
    ids=np.delete(np.arange(n),root); L=lap(A); h=np.ones(n,complex)
    h[ids]=la.solve(L[np.ix_(ids,ids)],-L[ids,root],assume_a='pos')
    assert np.linalg.norm((L@h)[ids])<1e-10
    return h

def src_h(A,z,root):
    h=section(A,root); return U@((X@(h[verts].conj()*z))**2)

zero=np.zeros(len(edges)); rng=np.random.default_rng(1212); A=rng.normal(size=len(edges))/5; lam=rng.normal(size=n); z=rng.normal(size=50)+1j*rng.normal(size=50)
for root in [roots[0],roots[-1]]:
    h=section(A,root); hp=section(A+B@lam,root)
    err=np.linalg.norm(hp-np.exp(1j*(lam-lam[root]))*h)
    base=src_h(A,z,root); trans=src_h(A+B@lam,np.exp(1j*lam[verts])*z,root)
    print('root',root,'section covariance',err,'source covariance',np.linalg.norm(trans-np.exp(2j*lam[root])*base),'moduli min/max',abs(h).min(),abs(h).max(),'energy',np.vdot(h,lap(A)@h).real)
    assert err<1e-10 and np.linalg.norm(trans-np.exp(2j*lam[root])*base)<1e-9
    assert np.allclose(section(zero,root),1)
    assert np.allclose(src_h(zero,z,root),U@(X@z)**2)
    # Derivative of the minimized harmonic energy: stationarity removes dh.
    J=np.array([2*np.imag(h[i].conjugate()*np.exp(1j*A[k])*h[j]) for k,(i,j) in enumerate(edges)])
    assert np.linalg.norm(B.T@J)<1e-10
    d=rng.normal(size=len(edges)); eps=1e-5
    def energy(v):
        w=section(v,root);return np.vdot(w,lap(v)@w).real
    fd=(energy(A+eps*d)-energy(A-eps*d))/(2*eps)
    print('conserved harmonic-energy current divergence',np.linalg.norm(B.T@J),'derivative residual',abs(fd-J@d))
    assert abs(fd-J@d)<1e-6
    # Source-specific link Ward: derivative of Re <y,hsrc> cancels matter phase variation.
    y=rng.normal(size=64)+1j*rng.normal(size=64)
    def f(A,z,y):return float(np.vdot(y,src_h(A,z,root)).real)
    # analytic implicit differentiation for each edge; one adjoint solve.
    ids=np.delete(np.arange(n),root); L=lap(A); Lin=L[np.ix_(ids,ids)]
    b=X@(h[verts].conj()*z); v=2*b*np.conjugate(U.T@y)
    # d f= Re sum_i c_i conj(dh_i), c= z*(X.T@v)
    c=np.zeros(n,complex); c[verts]=z*(X.T@v)
    # Re c*conj(dh)=Re c^* dh.
    w=np.zeros(n,complex); w[ids]=la.solve(Lin,c[ids],assume_a='pos')
    J2=np.zeros(len(edges))
    for k,(i,j) in enumerate(edges):
        dl=-1j*np.exp(1j*A[k]);J2[k]=-np.real(w[i].conjugate()*dl*h[j]+w[j].conjugate()*dl.conjugate()*h[i])
    fd=(f(A+eps*d,z,y)-f(A-eps*d,z,y))/(2*eps)
    # vertex infinitesimal charge: d z_i= i lam_i z_i; y transforms charge 2 at root.
    Q=np.zeros(n);Q[verts]=np.real(1j*h[verts].conj()*z*(X.T@v));Q[root]+=np.real(-2j*np.vdot(y,base))
    print('source current derivative residual',abs(fd-J2@d),'source Ward residual',np.linalg.norm(B.T@J2+Q),'net source',sum(Q))
    assert abs(fd-J2@d)<1e-6 and np.linalg.norm(B.T@J2+Q)<1e-9
# Root ambiguity at curved connection: compare gauge invariant source norms.
print('root choice source norms',[(r,float(np.linalg.norm(src_h(A,z,r)))) for r in roots])
# Exact sign flux witness: all edges incident to first root except intersolid tree,
# enumerate sign choices for native tetra graph (3 incident incidence edges).
r=roots[0]; inc=[k for k,(i,j) in enumerate(edges) if r in (i,j) and k<360]; assert len(inc)==3
for k in inc:
    ang=zero.copy();ang[k]=np.pi; h=section(ang,r)
    print('sign flip edge',edges[k],'tetra section',np.round(h[:14].real,10).tolist(),'min abs',min(abs(h)))
# exact Dirichlet at one flipped native tetra link: solve 13x13, all other solids flat via tree.
L=lap(zero); k=inc[0]; i,j=edges[k];L[i,j]=L[j,i]=1
# remove intersolid contribution at tetra root only; other blocks attach there.
T=sp.Matrix(L[:14,:14].real.astype(int));T[0,0]-=1
h=sp.Matrix([1,*list(T[1:,1:].inv()*(-T[1:,0]))]); print('exact tetra sign section',list(h));assert T[1:,:]*h==sp.zeros(13,1)
print('exact sign root energy',(h.T*T*h)[0]); assert (h.T*T*h)[0]>0
print('PASS: conditional harmonic dressing; source not isometric, root not selected')
