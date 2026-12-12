# Reproduce the exact dark ideal and C60 angular embedding using pinned NOV7 geometry.
from pathlib import Path
import hashlib, numpy as np, sympy as s
from itertools import product,combinations
from scipy.linalg import eigh,qr
from scipy.special import eval_legendre
from sympy.polys.matrices import DomainMatrix
p=Path('nov7.py');assert hashlib.sha256(p.read_bytes()).hexdigest()=='5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd'
g={};exec('\n'.join(l for l in p.read_text().split('# For any 50-component complex vertex scalar')[0].splitlines() if not l.startswith(('Delta=','eta='))),g)
C=s.Matrix(g['C'].astype(int));P=s.eye(20)-C*(C.T*C).inv()*C.T;Lf=3*s.eye(20)-s.Matrix(g['face_adj'].astype(int));Pr=[P*(5*s.eye(20)-Lf)/2,P*(Lf-3*s.eye(20))/2]
phi=(1+s.sqrt(5))/2;pts=[s.Matrix([(0,a,b*phi),(a,b*phi,0),(a*phi,0,b)][m]) for m in range(3) for a,b in product((-1,1),repeat=2)]
L=s.Symbol('L',nonzero=True,real=True);vs=s.symbols('x y a b c');x,y,a,b,c=vs
raw=s.Matrix([[u*u-v*v,u*u+v*v-2*w*w,v*w+L*u,u*w+L*v,u*v+L*w] for u,v,w in map(list,pts)]);R=C*raw
pairs=list(combinations(range(5),2));mon=[v*v for v in vs]+[vs[i]*vs[j] for i,j in pairs];T=s.Matrix.hstack(*[R[:,i].multiply_elementwise(R[:,i]) for i in range(5)],*[2*R[:,i].multiply_elementwise(R[:,j]) for i,j in pairs]);field=s.QQ.algebraic_field(s.sqrt(5)).frac_field(L)
polys=[]
for Q in Pr:
 A=(Q*T).applyfunc(s.expand);_,_,ix=qr(np.array(A.subs(L,1),float).T,pivoting=True,mode='economic');rows=A[list(ix[:4]),:];rr,piv=DomainMatrix.from_Matrix(rows).convert_to(field).rref();B=rr.to_Matrix();assert len(piv)==4 and DomainMatrix.from_Matrix(A-A[:,list(piv)]*B).convert_to(field).is_zero_matrix
 print('minor',field.to_sympy(DomainMatrix.from_Matrix(rows[:,list(piv)]).convert_to(field).det()).factor());polys.extend(s.cancel(sum(z*m for z,m in zip(row,mon))) for row in B.tolist())
assert not any(f.has(L) for f in polys);G=s.groebner(polys,a,b,c,x,y,extension=s.sqrt(5),order='grevlex');assert all(G.reduce(z**3)[1]==0 for z in [a,b,c]) and G.reduce(x*x+3*y*y)[1]==0
print('Groebner',list(G))
qscale=s.sqrt(s.Rational(5,8))*s.sqrt(s.Rational(20,47))/(s.sqrt(2)*(phi+2));d=(R[:,:2]*s.Matrix([1,s.I/s.sqrt(3)])*qscale/s.sqrt(2)).applyfunc(s.simplify);f=d.multiply_elementwise(d);assert (P*f).applyfunc(s.simplify)==s.zeros(20,1);norm=s.simplify((f.conjugate().T*f)[0]);anorm=s.simplify((f.conjugate().T*C*C.T*f)[0]);print('dark norm2, vertex norm2, raw pole',norm,anorm,anorm/20)
# Actual original 190 quadratic matrix (not D squared).
K=g['Cbridge'].copy();ids=[]
for d in g['geom'].values():
 o=d['offset'];v,e,h=[d[z] for z in ('V','E','F')];b1,b2=d['b1'],d['b2'];ids.extend(range(o,o+v));K[o:o+v,o:o+v]+=b1@b1.T;K[o+v:o+v+e,o+v:o+v+e]+=b2@b2.T;K[o+v+e:o+v+e+h,o+v+e:o+v+e+h]+=b2.T@b2
w,U=eigh(K);Z=U[:,abs(w)<1e-10];assert Z.shape[1]==47 and np.linalg.norm(g['C']@g['Plinear']@Z[ids])<1e-12
ell=lambda q:2*g['r']**2*(1-np.cos(2*np.pi*np.arange(24)/24-q*g['theta']));e1,e2=map(ell,[1,2]);print('full nullity, clock minima',Z.shape[1],np.argmin(e1),np.argmin(e2),min(e1),min(e2)/2)
# 60 directed-edge shell; exact one-row norm + numerical full isometry and readout.
face=[sum((pts[i] for i in f),s.zeros(3,1)) for f in g['faces']];shell=[2*pts[i]+pts[j] for i in range(12) for j in range(12) if g['Aico'][i,j]];R2=s.expand(9*phi+10);F2=s.expand(9*phi+6);D=s.expand(R2*F2);r=np.array([list(p) for p in shell],float)/np.sqrt(float(R2));n=np.array([list(p) for p in face],float)/np.sqrt(float(F2));qs=np.array([v for v in product(range(-2,3),repeat=3) if v!=(0,0,0)],float);F0=np.exp(1j*qs@r.T).sum(axis=1);U=[]
for l,Q in zip([3,4],Pr):
 t=s.Symbol('t');coeff=s.Poly((2*l+1)*s.legendre(l,t),t);ks=[]
 for f in face:
  dot=s.expand(shell[0].dot(f));ks.append(s.simplify(s.radsimp(sum(v*dot**k[0]/D**(k[0]//2) for k,v in coeff.terms()))))
 row=(s.Matrix(1,20,ks)*Q).applyfunc(s.simplify);a=s.simplify((row*row.T)[0]/(D if l%2 else 1)*15*s.Rational(9,280));print('l',l,'angular Gram',a);w,V=eigh(np.array(Q,float));M=(2*l+1)*eval_legendre(l,r@n.T)@V[:,w>.5]/np.sqrt(280/9*float(a));assert np.linalg.norm(M.T@M-np.eye(4))<1e-10;u=r[:,:,None]*M[:,None,:];U.append(u);A=1j*np.einsum('qi,nij,qn->qj',qs,u,np.exp(1j*qs@r.T));print('complex singular values',np.linalg.svd(A,compute_uv=False),'intensity rank',np.linalg.matrix_rank(2*np.real(F0.conj()[:,None]*A),tol=1e-9))
z=np.array([1,-2,3,-4.]);z/=np.linalg.norm(z);odd=U[0]@z;even=U[1]@z
for a in [.001,.03,.1]:
 plus=np.exp(1j*qs@(r+a*(even+odd)).T).sum(axis=1);minus=np.exp(1j*qs@(r+a*(even-odd)).T).sum(axis=1);print('amplitude',a,'intensity difference',np.max(abs(abs(plus)**2-abs(minus)**2)),'complex contrast',np.linalg.norm((plus-minus)/2));assert np.max(abs(abs(plus)**2-abs(minus)**2))<1e-10
print('PASS compact replay')
# Tangent Gram from exact raw kernel; physical normalization of the dodeca band.
G=s.Matrix([[s.Rational(50,3),4*s.sqrt(6)/9],[4*s.sqrt(6)/9,s.Rational(104,15)]]);det=s.sqrt(G.det());B=s.sqrt(s.trace(G)+2*det)*(G+det*s.eye(2)).inv();lam=s.simplify(B[0,1]/B[1,1]*s.sqrt(phi+2)/s.sqrt(5));off=s.sqrt(5)*B[1,1]*s.sqrt(s.Rational(8,3))/(2*(phi+2));d0=R[:,:2]*s.Matrix([1,s.I/s.sqrt(3)])/s.sqrt(2)
print('lambda',float(lam))
for Q in Pr:
 for w,scale in [(s.conjugate(d0),4*qscale**4),(R[:,2],4*qscale**2*off**2)]:
  j=(Q*d0.multiply_elementwise(w)).applyfunc(s.expand);p=s.Poly(s.expand(sum(z*s.conjugate(z) for z in j)),L);v=sum(s.simplify(z)*L**k[0] for k,z in p.terms());print('tangent raw',v,'normalized',float((scale*v.subs(L,lam)).evalf()))
# Fixed two-shape half-difference control, no apparatus calibration assumed.
F=g['C']@g['Plinear'];geom=g['geom'];dip=np.zeros(50)
for name,sgn in [('tetrahedron',1),('octahedron',-1)]:
 d=geom[name];dip[d['v_offset']:d['v_offset']+d['V']]=sgn*d['Pdip'][:,0]/np.sqrt(2)
d=geom['dodecahedron'];x,y,z=g['unitrows'](d['points']).T
for c in [(2+np.sqrt(5))/3,np.sqrt(5)-8/3]:
 v=x*x-y*y+c*(x*x+y*y-2*z*z);q=np.zeros(50);q[d['v_offset']:d['v_offset']+d['V']]=v/np.linalg.norm(v);h=[(Q@((F@(dip+q))**2)-Q@((F@(-dip+q))**2))/2 for Q in [g['P3'],g['P5']]];print('shape',c,'paired norms',*[np.linalg.norm(z) for z in h])
print('PASS tangent and pair control')
