"""M2: exact I_h selection and prospective coherent diffraction instrument.
Run python check.py [path/to/native/nov7.py]; needs sympy, numpy (scipy for optional replay).
No observed frequencies or target couplings enter any calculation.
"""
import sys, hashlib
from pathlib import Path
from itertools import product, combinations
import sympy as s
import numpy as np
r=s.sqrt(5); phi=(1+r)/2; c=s.symbols('c',real=True)
v=[s.Matrix(p) for a,b in product((-1,1),repeat=2) for p in [(0,a,b*phi),(a,b*phi,0),(a*phi,0,b)]]
A=s.Matrix(12,12,lambda i,j:int(s.expand((v[i]-v[j]).dot(v[i]-v[j]))==4))
faces=[f for f in combinations(range(12),3) if all(A[i,j] for i,j in combinations(f,2))]
C=s.Matrix(20,12,lambda i,j:int(j in faces[i])); L=3*s.eye(20)-(C*C.T).applyfunc(lambda x:int(x==2))
P=s.eye(20)-C*(C.T*C).inv()*C.T; P3=P*(5*s.eye(20)-L)/2; P5=P*(L-3*s.eye(20))/2
J=s.Matrix(20,20,lambda i,j:int({tuple(-v[k]) for k in faces[i]}=={tuple(v[k]) for k in faces[j]}))
assert J*P3==-P3 and J*P5==P5
assert P3*P3==P3 and P5*P5==P5 and P3.trace()==P5.trace()==4
D=C*s.Matrix([x for x,y,z in v]); Y=C*s.Matrix([y*z for x,y,z in v]); Q=C*s.Matrix([x*x-y*y+c*(x*x+y*y-2*z*z) for x,y,z in v])
ca=(2+r)/3; cb=r-s.Rational(8,3)
def mixed(p,a):return (2*p*a.multiply_elementwise(Q)).applyfunc(s.simplify)
w3,w5=mixed(P3,D),mixed(P5,Y)
assert mixed(P5,D)==mixed(P3,Y)==s.zeros(20,1)
assert all(s.simplify(t)==0 for t in w3.subs(c,cb)) and all(s.simplify(t)==0 for t in w5.subs(c,ca))
assert any(s.simplify(t)!=0 for t in w3.subs(c,ca)) and any(s.simplify(t)!=0 for t in w5.subs(c,cb))
for w,root in [(w3,cb),(w5,ca)]:
    z=s.factor(s.expand(w.dot(w)),extension=r)
    print('root',root,'norm squared',z)
    assert all(s.simplify(t)==0 for t in w-(c-root)*w.diff(c))
# A5 characters in order identity, 2, 3, 5a, 5b.
chi3=[3,-1,0,phi,1-phi]; chi5=[5,1,-1,0,0]; chi4=[4,0,1,-1,-1]
classes=[1,15,20,12,12]; square=[0,0,2,4,3]
sym5=[s.Rational(x*x+chi5[j],2) for x,j in zip(chi5,square)]
anti5=[s.Rational(x*x-chi5[j],2) for x,j in zip(chi5,square)]
inner=lambda x: s.simplify(sum(n*a*b for n,a,b in zip(classes,x,chi4))/60)
print('G multiplicities in 3x5, Sym^2(5), wedge^2(5):',inner([a*b for a,b in zip(chi3,chi5)]),inner(sym5),inner(anti5))
assert inner([a*b for a,b in zip(chi3,chi5)])==inner(sym5)==inner(anti5)==1
# Q tensor Frobenius normalization, independent of material-specific common scale.
for root,active in [(cb,ca),(ca,cb)]:
    slope=s.sqrt((2+6*active**2)/(2+6*root**2))/abs(active-root)
    print('normalized null slope (fraction of active amplitude per unit c):',float(slope))
    for eps in [s.Rational(1,1000),-s.Rational(1,1000),s.Rational(1,100),-s.Rational(1,100)]:
        ratio=abs(eps/(active-root))*s.sqrt((2+6*active**2)/(2+6*(root+eps)**2))
        print('  shape error',float(eps),'leakage ratio',float(ratio))
# Prospective complex coherent diffraction: ideal truncated icosahedron,
# NOT material eigenvectors or an actual experimental detector. Radius unit.
xyz=np.array(v,dtype=float).reshape(12,3); X=np.array([2*xyz[i]+xyz[j] for i in range(12) for j in range(12) if A[i,j]])
X/=np.linalg.norm(X[0]); assert len(X)==60
opp=np.argmin(np.linalg.norm(X[:,None]+X[None,:],axis=2),axis=1)
assert np.max(np.linalg.norm(X+X[opp],axis=1))<1e-15 and len(set(opp))==60
rng=np.random.default_rng(20261209)
K=rng.normal(size=(600,3)); K/=np.linalg.norm(K,axis=1)[:,None]; K*=rng.uniform(1,12,size=(600,1))
F=np.exp(1j*K@X.T); F0=F.sum(axis=1); M=(1j*F[:,:,None]*K[:,None,:]).reshape(len(K),180)
E=np.zeros((180,90)); O=E.copy(); j=0
for i,k in enumerate(opp):
    if i<k:
        for d in range(3):
            E[3*i+d,j]=1/np.sqrt(2); E[3*k+d,j]=-1/np.sqrt(2)
            O[3*i+d,j]=1/np.sqrt(2); O[3*k+d,j]=1/np.sqrt(2); j+=1
assert j==90 and np.linalg.norm(E.T@O)<1e-14
I=2*np.real(F0.conj()[:,None]*M); B=np.r_[M.real,M.imag]
print('maximum even imaginary, odd real, odd intensity derivatives:',np.max(abs((M@E).imag)),np.max(abs((M@O).real)),np.max(abs(I@O)))
for label,H in [('complex',B),('intensity',I),('even real', (M@E).real),('odd imaginary',(M@O).imag)]:
    sig=np.linalg.svd(H,compute_uv=False); rank=int(sum(sig>sig[0]*1e-10)); print(label,'rank',rank,'retained condition',sig[0]/sig[rank-1]); assert rank== (180 if label=='complex' else 90)
# Check exact parity under finite displacement, rather than just Jacobian.
u=(O@rng.normal(size=90)).reshape(60,3)*.003
Ip=abs(np.exp(1j*K@(X+u).T).sum(axis=1))**2
Im=abs(np.exp(1j*K@(X-u).T).sum(axis=1))**2
print('odd displacement intensity reversal relative difference',np.linalg.norm(Ip-Im)/np.linalg.norm(Ip)); assert np.allclose(Ip,Im,rtol=1e-11,atol=1e-10)
if len(sys.argv)>1:
    p=Path(sys.argv[1]); assert hashlib.sha256(p.read_bytes()).hexdigest()=='5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd'
    m={};exec(compile(p.read_text().split('rng=np.random.default_rng')[0],str(p),'exec'),m)
    d=np.zeros(50); G=m['geom']
    for name,sign in [('tetrahedron',1),('octahedron',-1)]:
        g=G[name];i=g['v_offset'];d[i:i+g['V']]=sign*g['Pdip'][:,0]/np.sqrt(2)
    coeff=m['Eglobal'].T@d;print('native launch x and yz whitened coefficients',coeff[0],coeff[7]);assert np.linalg.norm(np.delete(coeff,[0,7]))<1e-12
    for a in [ca,cb]:
        g=G['dodecahedron'];x,y,z=g['points'].T;q=np.zeros(50);i=g['v_offset'];q[i:i+g['V']]=x*x-y*y+float(a)*(x*x+y*y-2*z*z);q/=np.linalg.norm(q)
        S=(np.array(m['hidden_source'](d+q))-np.array(m['hidden_source'](-d+q)))/2
        norms=np.linalg.norm(S,axis=1);print('native shape',float(a),'P3,P5',norms);assert norms[1 if a==ca else 0]<1e-12
print('PASS (symmetry-level protocol and synthetic instrument only)')
