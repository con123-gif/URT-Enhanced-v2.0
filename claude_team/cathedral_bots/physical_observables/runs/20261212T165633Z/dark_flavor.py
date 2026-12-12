"""Native dark-quintet flavor and cat-residue certificate, no fitted values.
Run: OPENBLAS_NUM_THREADS=1 python dark_flavor.py /path/to/pinned/nov7.py
"""
import sys,hashlib,itertools
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
import sympy as s
np.set_printoptions(precision=12,suppress=True,linewidth=160)
src=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(src).hexdigest()=='5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd'
prefix=src.decode().split('# The same 64 histories')[0]
prefix='\n'.join(l for l in prefix.splitlines() if not l.startswith(('Delta=','eta=','theta=')))
g={};exec(prefix,g)
C,P3,P5,Ph=[g[k] for k in ('C','P3','P5','Ph')];R=C@g['Plinear'];pts=g['points'];faces=g['faces']
idx=np.concatenate([np.arange(d['offset'],d['offset']+d['V']) for d in g['geom'].values()]);K=(g['D']@g['D']+g['Cbridge'])[np.ix_(idx,idx)]
d=g['geom']['dodecahedron'];x,y,z=d['points'].T
A=np.zeros(50);B=A.copy();sl=slice(d['v_offset'],d['v_offset']+d['V'])
A[sl]=x*x-y*y; B[sl]=(x*x+y*y-2*z*z)/np.sqrt(3)
A/=np.linalg.norm(A);B/=np.linalg.norm(B)
assert np.linalg.norm(K@A-2*A)+np.linalg.norm(K@B-2*B)<1e-11
assert abs(A@B)<1e-12
q=(A+1j*B)/np.sqrt(2);qm=q.conj();assert abs(np.vdot(q,qm))<1e-12
vals,vec=eigh(C.T@(P3*P5)@C);lo=vec[:,abs(vals-(5-2*np.sqrt(5))/15)<1e-10];hi=vec[:,abs(vals-(5+2*np.sqrt(5))/15)<1e-10]
O=[]
for i,j,k in faces:
    if np.dot(np.cross(pts[j]-pts[i],pts[k]-pts[i]),pts[i])<0:j,k=k,j
    a=np.zeros((12,12))
    for v,w in [(i,j),(j,k),(k,i)]:a[v,w]+=1;a[w,v]-=1
    O.append(a)
T=np.einsum('ia,fij,jb->abf',lo,np.array(O),hi);S=np.einsum('ia,ib->abi',lo,hi)
cent=C@pts/3;W=np.zeros((20,20))
for i,j in itertools.combinations(range(20),2):
    common=set(faces[i])&set(faces[j])
    if len(common)==1:
        v=next(iter(common));W[i,j]=np.sign(np.dot(pts[v],np.cross(cent[i],cent[j])));W[j,i]=-W[i,j]
assert np.linalg.norm(W@W+15*Ph)<1e-10
F=np.stack([S@C.T,T@P3,T@W@P5/np.sqrt(15)])
f=(R@q)**2;fm=f.conj();fc=(R@q)*(R@qm)
Y,Ym,Yc=F@f,F@fm,F@fc
print('native harmonic eig residual',np.linalg.norm(K@q-2*q))
for name,ff,yy in [('++',f,Y),('--',fm,Ym),('+-',fc,Yc)]:
    print(name,'hidden norms',np.linalg.norm(P3@ff),np.linalg.norm(P5@ff),'channel norms',np.linalg.norm(yy,axis=(1,2)))
    print(name,'channel singulars',np.linalg.svd(yy,compute_uv=False))
assert np.linalg.norm(Y[1:])+np.linalg.norm(Ym[1:])<1e-11
r=s.sqrt(5);phi=(1+r)/2;rt=s.sqrt(3);w=(-1+s.I*rt)/2
coords=[(0,a,b*phi) for a,b in itertools.product((-1,1),repeat=2)]+[(a,b*phi,0) for a,b in itertools.product((-1,1),repeat=2)]+[(a*phi,0,b) for a,b in itertools.product((-1,1),repeat=2)]
Ce=s.Matrix(C.astype(int).tolist());Le=s.Matrix(g['Lface'].astype(int).tolist());Phe=s.eye(20)-Ce*(Ce.T*Ce).inv()*Ce.T;P3e=Phe*(5*s.eye(20)-Le)/2;P5e=Phe*(Le-3*s.eye(20))/2
for ww in [w,s.conjugate(w)]:
    t=Ce*s.Matrix([s.expand(a*a+ww*b*b+ww**2*c*c) for a,b,c in coords]);t=t.applyfunc(s.simplify)
    ff=t.applyfunc(lambda v:s.expand(v*v));assert (P3e*ff).applyfunc(s.simplify)==s.zeros(20,1);assert (P5e*ff).applyfunc(s.simplify)==s.zeros(20,1)
print('exact Q(sqrt5,sqrt3,i) dark certificates: both signs PASS')
L=[];H=[]
for sign in [(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]:
    p=np.array([np.argmin(np.linalg.norm(pts-v*np.array(sign),axis=1)) for v in pts]);assert np.max(np.linalg.norm(pts[p]-pts*np.array(sign),axis=1))<1e-12
    L.append(lo.T@np.eye(12)[:,p]@lo);H.append(hi.T@np.eye(12)[:,p]@hi)
L=np.array(L);H=np.array(H)
chars=np.array([[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]])
PL=np.einsum('ab,bij->aij',chars,L)/4;PH=np.einsum('ab,bij->aij',chars,H)/4
assert np.max(abs(np.trace(PL,axis1=1,axis2=2)-1))<1e-12;assert np.max(abs(np.trace(PH,axis1=1,axis2=2)-1))<1e-12
UL=np.column_stack([eigh(p)[1][:,-1] for p in PL]);UH=np.column_stack([eigh(p)[1][:,-1] for p in PH]);assert np.linalg.norm(UL.T@UL-np.eye(3))<1e-12
for yy in [Y,Ym,Yc]:
    D=UL.T@yy@UH
    assert np.linalg.norm(D-np.array([np.diag(np.diag(m)) for m in D]))<1e-11
    print('V4 character diagonal per channel',np.diagonal(D,axis1=1,axis2=2))
rng=np.random.default_rng(9);maxcomm=0.;maxdiag=0.;maxh3=0.
for j in range(100):
    ab=rng.normal(size=2)+1j*rng.normal(size=2);ab/=np.linalg.norm(ab);a,b=ab
    ff=(R@(a*q+b*qm))**2;yy=F@ff
    assert np.linalg.norm(yy-a*a*Y-b*b*Ym-2*a*b*Yc)<1e-12
    maxh3=max(maxh3,np.linalg.norm(P3@ff))
    ys=[np.einsum('a,aij->ij',rng.normal(size=3)+1j*rng.normal(size=3),yy) for _ in range(4)]
    grams=[m@m.conj().T for m in ys]
    maxcomm=max(maxcomm,*[np.linalg.norm(m@n-n@m) for m,n in itertools.combinations(grams,2)])
    maxdiag=max(maxdiag,*[np.linalg.norm(UL.T@m@UL-np.diag(np.diag(UL.T@m@UL))) for m in grams])
print('100 arbitrary complex coherent mixtures: maximum left Gram commutator / offdiag / P3',maxcomm,maxdiag,maxh3)
for m in [Y[0],Ym[0]]:
    G=m@m.conj().T;assert np.linalg.norm(G-np.trace(G)/3*np.eye(3))<1e-11
print('branch residue scalar (raw S map)',np.trace(Y[0]@Y[0].conj().T).real/3)
for N in [2,3,4,5,94,96]:
    def annihilate(v,mode,n):
        out=np.zeros(n,complex)
        for k in range(n+1):
            occ=k if mode==0 else n-k
            if occ:out[k-(mode==0)]+=np.sqrt(occ)*v[k]
        return out
    cat=np.zeros(N+1,complex);cat[N]=1/np.sqrt(2);cat[0]=np.exp(1j*.37)/np.sqrt(2)
    p=annihilate(annihilate(cat,0,N),0,N-1);m=annihilate(annihilate(cat,1,N),1,N-1)
    trans=p[:,None,None]*Y[0]+m[:,None,None]*Ym[0]
    residue=np.einsum('kij,klj->il',trans,trans.conj())/(N*(N-1))
    eig=np.linalg.eigvalsh(residue)
    print('N',N,'normalized final overlap',np.vdot(p,m)/(N*(N-1)),'residue eigenvalues',eig)
    if N>=3:assert np.ptp(eig)<1e-11
print('PASS: no independent generation residues in tested dark carrier')
def sph_h(v):
    x,y,z=map(s.sympify,v); return s.simplify((x*x+w*y*y+w*w*z*z)/(x*x+y*y+z*z))
V={
 'tetrahedron':[(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)],
 'cube':list(itertools.product((-1,1),repeat=3)),
 'octahedron':[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)],
 'dodecahedron':list(itertools.product((-1,1),repeat=3))+[(0,a/phi,b*phi) for a,b in itertools.product((-1,1),repeat=2)]+[(a/phi,b*phi,0) for a,b in itertools.product((-1,1),repeat=2)]+[(a*phi,0,b/phi) for a,b in itertools.product((-1,1),repeat=2)],
 'icosahedron':coords}
Hvec={key:s.Matrix([sph_h(v) for v in vs]) for key,vs in V.items()}
norms={key:s.simplify((v.conjugate().T*v)[0]) for key,v in Hvec.items()}
print('exact diagonal complex harmonic norms squared',norms)
assert all(v.is_real for v in norms.values())
scale=s.simplify(norms['dodecahedron']/(sum(norms.values())*norms['icosahedron']))
t=(Ce*Hvec['icosahedron']).applyfunc(s.simplify)
fex=(scale*t.applyfunc(lambda x:s.expand(x*x))).applyfunc(s.simplify)
fcx=(scale*t.multiply_elementwise(t.conjugate())).applyfunc(s.simplify)
assert (P5e*fex).applyfunc(s.simplify)==s.zeros(20,1)
J=s.zeros(12)
for i,j in g['pairs']:J[i,j]=J[j,i]=1
Pvertex5=(s.eye(12)+J)/2-s.ones(12)/12
ve=(Pvertex5*Ce.T*fex).applyfunc(s.simplify)
he=(P5e*fcx).applyfunc(s.simplify)
vsq=s.simplify((ve.conjugate().T*ve)[0]);hsq=s.simplify((he.T*he)[0]); ysq=s.simplify(vsq/20);csq=s.simplify(hsq/2)
print('exact portal scale squared',scale,'projected vertex five power',vsq,'mixed hidden five power',hsq)
print('exact per-generation raw residue ++',ysq,'mixed +- ',csq,'ratio',s.simplify(csq/ysq))
assert abs(float(ysq)-np.trace(Y[0]@Y[0].conj().T).real/3)<1e-12
assert abs(float(csq)-np.trace(Yc[2]@Yc[2].conj().T).real/3)<1e-12
dp=np.diag(UL.T@Y[0]@UH).copy();dc=np.diag(UL.T@Yc[2]@UH)
ph=np.exp(-.5j*np.angle(dp[0]/dc[0])); dp*=ph**2
assert np.max(abs(np.sort_complex(np.round(dp/dc/abs(dp[0]/dc[0]),10))-np.sort_complex(np.round(np.array([1,np.exp(2j*np.pi/3),np.exp(-2j*np.pi/3)]),10))))<1e-9
qbright=(ph*q+ph.conjugate()*qm)/np.sqrt(2);yb=F@((R@qbright)**2)
gain=s.sqrt(ysq/csq)/2
Yrank=yb[0]+float(gain)*yb[2];sv=np.linalg.svd(Yrank,compute_uv=False)
print('rank-one exists only with imposed coefficient example Y45/Y5',gain,'singulars',sv,'P5 power',np.linalg.norm(P5@((R@qbright)**2))**2)
assert sv[1]<1e-12 and sv[0]>1e-4
print('PASS exact powers and conditional bright rank-one contrast')
