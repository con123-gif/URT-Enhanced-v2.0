# Core replay from independently executed 13 Dec 2026 audit.
# Save pinned original source as native.py (see REPORT.md).
# Python 3, numpy, scipy, sympy, mpmath.
import ast, pathlib, numpy as np, sympy as sp
from scipy.linalg import eigh
from scipy.optimize import minimize
from hashlib import sha256
from itertools import product
p=pathlib.Path('native.py')
assert sha256(p.read_bytes()).hexdigest()=='5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd'
body=[]
for node in ast.parse(p.read_text()).body:
    if isinstance(node,ast.FunctionDef) and node.name=='entropy_response': break
    if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id in ('Delta','eta') for t in node.targets): continue
    body.append(node)
s={}; exec(compile(ast.Module(body=body,type_ignores=[]),'native.py','exec'),s)
ids=np.concatenate([np.arange(g['offset'],g['offset']+g['V']) for g in s['geom'].values()])
K=(s['D']@s['D']+s['Cbridge'])[np.ix_(ids,ids)]
E=s['Eglobal']; T=s['C']@s['Iico']; F=T@E.T
P3,P5=s['P3'],s['P5']; A=s['Aico']; r,theta=s['r'],s['theta']
N=24; m=9
k=r*r*(2-2*np.cos(theta-2*np.pi*m/N)); k2=r*r*(2-2*np.cos(2*theta-4*np.pi*m/N))
L=K+k*np.eye(50); R=np.linalg.solve(L,E); S=np.linalg.inv(E.T@R); V=R@S
P=(.25-.5/(18+k2))*P3+(.25-.5/(16+k2))*P5
def solve(H,B,P,norm,starts):
    n=len(H); rng=np.random.default_rng(20261213)
    def eg(u):
        x=u[:n]+1j*u[n:]; x=x*norm/np.linalg.norm(x)
        a=B@x; h=a*a; g=H@x+4*B.T@(a.conj()*(P@h))
        f=(.5*np.vdot(x,H@x)+np.vdot(h,P@h)).real
        g=(g-x*np.vdot(x,g).real/norm**2)*norm/np.linalg.norm(u)
        return f,np.r_[g.real,g.imag]
    out=[minimize(eg,rng.normal(size=2*n),jac=True,method='BFGS',options={'gtol':2e-11,'maxiter':1600}) for _ in range(starts)]
    best=min(out,key=lambda u:u.fun)
    x=best.x[:n]+1j*best.x[n:]; x*=norm/np.linalg.norm(x)
    a=B@x; g=H@x+4*B.T@(a.conj()*(P@(a*a))); lam=np.vdot(x,g).real/norm**2
    print('opt',n,norm,best.fun,np.linalg.norm(g-lam*x),sum(abs(o.fun-best.fun)<1e-9 for o in out),starts)
    return x,lam
def current(v,H):
    assert np.max(abs(H-H.conj().T))<1e-10
    J=-np.imag(v.conj()[:,None]*H*v[None,:])
    assert np.max(abs(J+J.T))<1e-10
    return J
def sampler(J,belt):
    W=np.maximum(J,0); W[W<1e-11]=0; d=W.sum(1)
    Q=np.divide(W,d[:,None],out=np.zeros_like(W),where=d[:,None]>0)
    Q[d==0,d==0]=1
    pi=np.linalg.lstsq(np.vstack((Q.T-np.eye(len(J)),np.ones((1,len(J))))),np.r_[np.zeros(len(J)),1],rcond=None)[0]
    sub=Q[np.ix_(belt,belt)]
    print('sampler',len(J),'div',np.max(abs(J.sum(1))),'belt',pi[belt].sum(),'survival',(np.linalg.matrix_power(sub,6)@np.ones(6)).mean(),'forward',Q[belt,np.roll(belt,-1)],'reverse',Q[belt,np.roll(belt,1)],'leak',1-sub.sum(1))
    if np.max(abs(J.sum(1)))<1e-8:
        Qrev=np.divide(W.T,d[:,None],out=np.zeros_like(W),where=d[:,None]>0)
        prev=np.divide(Q.T*d[None,:],d[:,None],out=np.zeros_like(Q),where=d[:,None]>0)
        print('reversal',np.max(abs(Qrev-prev)), 'stationary',np.max(abs(d@Q-d)))
x,lam=solve(S,T,P,1,24)
v=V@x; a=F@v; h=a*a
Hnl=4*F.T@(a.conj()[:,None]*P*a[None,:])@F; H=L+Hnl; Hc=H-lam*E@E.T
print('lambda',lam,'norm',np.linalg.norm(v),'stationary',np.linalg.norm(Hc@v),'P5 fraction',np.linalg.norm(P5@h/(16+k2))**2/(np.linalg.norm(P3@h/(18+k2))**2+np.linalg.norm(P5@h/(16+k2))**2))
vi=v[-12:]; pts=s['points']; scores=[]
for axis in [np.array([1,*ab],float) for ab in product((-1,1),repeat=2)]:
    n=axis/np.sqrt(3); Cx=np.array([[0,-n[2],n[1]],[n[2],0,-n[0]],[-n[1],n[0],0]])
    rot=-.5*np.eye(3)+1.5*np.outer(n,n)+np.sqrt(3)/2*Cx
    perm=np.argmin(np.linalg.norm((pts@rot.T)[:,None,:]-pts[None,:,:],axis=2),axis=1)
    scores.append((min(np.linalg.norm(vi[perm]-w*vi) for w in np.exp(2j*np.pi*np.arange(3)/3)),axis))
err,axis=min(scores,key=lambda z:z[0]); belt=np.argsort(abs(pts@axis))[:6]
belt=belt[np.argsort(np.angle(vi[belt]))]
print('axis',axis,'belt',belt,'phase increments',np.angle(vi[np.roll(belt,-1)]/vi[belt],deg=True))
Jico=current(vi,-A); sampler(Jico,belt)
Jfull=current(v,H); Jbal=current(v,Hc)
print('divergence norm',np.linalg.norm(Jfull.sum(1)),np.linalg.norm(Jbal.sum(1)))
sampler(Jbal,38+belt)
edges=np.argwhere(np.triu(A,1)); D=np.zeros((12,len(edges))); z=[]
for t,(i,j) in enumerate(edges): D[i,t]=1;D[j,t]=-1;z.append(Jico[i,j])
z=np.array(z); z2=z-D.T@np.linalg.pinv(D@D.T)@D@z
Jproj=np.zeros((12,12));Jproj[edges[:,0],edges[:,1]]=z2;Jproj-=Jproj.T
print('cycle projection correction',np.linalg.norm(z-z2)/np.linalg.norm(z)); sampler(Jproj,belt)
print('continuity residual',np.max(abs(2*np.real(v.conj()*(-1j*H@v))+2*Jfull.sum(1))))
vals,U=eigh(K)
print('K low',vals[:7], 'constant portal',np.linalg.norm(F@U[:,0]))
Uq=U[:,1:]; vq,lq=solve(Uq.T@L@Uq,F@Uq,P,np.linalg.norm(v),12)
b=F@(Uq@vq); print('quotient powers',np.linalg.norm(P3@(b*b))**2,np.linalg.norm(P5@(b*b))**2)
# Exact local characteristic polynomials and bridge positivity.
t=sp.symbols('t'); phi=(1+sp.sqrt(5))/2
for name in s['names']:
    g=s['geom'][name]; Lg=sp.Matrix(np.rint(g['b1']@g['b1'].T).astype(int))
    print(name,sp.factor(Lg.charpoly(t).as_expr()))
ld=[sp.Integer(4),sp.Integer(2),sp.Integer(4),3-sp.sqrt(5),5-sp.sqrt(5)]
margin=sp.simplify(1-sum(1/(z+3) for z in ld)); print('bridge margin',margin); assert margin>0
C=sp.Matrix(s['C'].astype(int)); Lf=sp.Matrix(s['Lface'].astype(int))
Ph=sp.eye(20)-C*(C.T*C).inv()*C.T
PP=[Ph*(5*sp.eye(20)-Lf)/2,Ph*(Lf-3*sp.eye(20))/2]
p0=sp.Matrix([(0,a,b*phi) for a,b in product((-1,1),repeat=2)]+[(a,b*phi,0) for a,b in product((-1,1),repeat=2)]+[(a*phi,0,b) for a,b in product((-1,1),repeat=2)])
w=sp.symbols('w')
red=lambda z:sp.simplify(sp.rem(sp.expand(z),w*w+w+1,w))
q=sp.Matrix([(p0[i,0]**2+w*p0[i,1]**2+w*w*p0[i,2]**2)/(sp.sqrt(3)*(1+phi**2)) for i in range(12)])
h=C*q; hc=h.subs(w,w*w)
assert all((Pr*h.applyfunc(lambda z:red(z*z))).applyfunc(red)==sp.zeros(20,1) for Pr in PP)
cross=(PP[1]*sp.Matrix([red(2*a*b) for a,b in zip(h,hc)])).applyfunc(red)
raw=sp.simplify((cross.T*cross)[0]); coeff=sp.simplify(raw*(sp.Rational(25,94))**2)
assert coeff==sp.Rational(480,2209)
g=s['geom']['dodecahedron']; p=g['points']; j=g['v_offset']; omega=(-1+1j*np.sqrt(3))/2
vd=np.zeros(50,complex); vd[j:j+20]=p[:,0]**2+omega*p[:,1]**2+omega**2*p[:,2]**2; vd/=np.linalg.norm(vd)
print('dark',np.linalg.norm(K@vd-2*vd),np.linalg.norm(F@vd),np.linalg.norm(P3@(F@vd)**2),np.linalg.norm(P5@(F@vd)**2),'coefficient',coeff)
assert np.linalg.norm(K@vd-2*vd)<1e-12
assert np.linalg.norm(P3@(F@vd)**2)+np.linalg.norm(P5@(F@vd)**2)<1e-12
rng=np.random.default_rng(72); err=0;e3=0
for _ in range(100):
    a,b=rng.normal(size=2)+1j*rng.normal(size=2)
    f=(F@(a*vd+b*vd.conj()))**2
    e3=max(e3,np.linalg.norm(P3@f)); err=max(err,abs(np.linalg.norm(P5@f)**2-float(coeff)*abs(a*b)**2))
print('mixed check',err,e3); assert err<1e-10
