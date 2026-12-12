"""Conditional canonical real-time continuation of NOV7 vertex response.
Usage: python antiresonance.py /path/to/pinned/nov7.py
No rail, Delta, measurements, fitted damping or frequency scale.
"""
import sys, hashlib
import numpy as np
import sympy as S
import mpmath as mp
from scipy.linalg import eigh
from pathlib import Path
s=S.symbols('s'); q=S.sqrt(5); rt=S.sqrt
b=S.Matrix([rt(S.Rational(v,3)) for v in (4,8,6,20,12)])
q0=rt(S.Rational(8,9)); ell=[4,2,4,3-q,5-q]
d=[s+v+5 for v in ell]
J=S.Matrix(5,5,lambda i,j:S.prod(d[k] for k in range(5) if k not in (i,j)) if i!=j else S.prod(d[k] for k in range(5) if k!=i)-sum(S.prod(d[k] for k in range(5) if k not in (i,jj)) for jj in range(5) if jj!=i))
D=S.expand(S.prod(d)-sum(S.prod(d[k] for k in range(5) if k!=j) for j in range(5)))
F=(s+2)*(s+4)*(s+6); den=S.expand(D*F)
N=S.Matrix([[S.expand((b.T*J*b)[0]*F),S.expand(q0*(b.T*J)[0]*F)],[S.expand(q0*(b.T*J)[0]*F),S.expand(q0*q0*J[0,0]*F+D*(S.Rational(16,9)*(s+2)*(s+6)+S.Rational(8,3)*(s+4)*(s+6)+S.Rational(8,5)*(s+2)*(s+4))) ]])
a=S.Rational(50,3); c=S.Rational(104,15); g=4*rt(6)/9; z=rt(a*c-g*g)
W=S.Matrix([[c+z,-g],[-g,a+z]])
P=(W*N*W).applyfunc(S.expand)
fac=(a+c+2*z)/((a+z)*(c+z)-g*g)**2
# Radical polynomials; certify real-root brackets by outward-rounded interval evaluation.
pol=S.Poly(P[0,1],s); dd=S.Poly(den,s); pd=S.Poly(P[0,0],s); pe=S.Poly(P[1,1],s)
# Simplify exact radical coefficients before discarding identically zero leading terms.
def clean(p):return S.Poly.from_list([S.simplify(v) for v in p.all_coeffs()],s)
pol,dd,pd,pe=map(clean,(pol,dd,pd,pe))
print('degree cross numerator and common denominator',pol.degree(),dd.degree())
mp.iv.dps=60

def iv(x):
    if x.is_Integer:return mp.iv.mpf(int(x))
    if x.is_Rational:return mp.iv.mpf(int(x.p))/int(x.q)
    if x.is_Add:return sum(map(iv,x.args),mp.iv.mpf(0))
    if x.is_Mul:return mp.iv.mpf(1) if not x.args else __import__('functools').reduce(lambda a,b:a*b,map(iv,x.args))
    if x.is_Pow and x.exp.is_Rational:
        return iv(x.base)**(mp.iv.mpf(int(x.exp.p))/int(x.exp.q))
    raise ValueError(str(x))
def sign(x):
    if x==0:return 0
    y=iv(S.expand(x))
    if y.a>0:return 1
    if y.b<0:return -1
    if S.simplify(x)==0:return 0
    raise ArithmeticError(('uncertified',x,y))
# Locate rational brackets numerically, then certify four sign crossings and residual quadratic discriminant.
roots=np.roots([float(x.evalf(25)) for x in pol.all_coeffs()]); print('cross roots s',np.sort(roots))
mp.mp.dps=60
br=[]
for r in sorted(v.real for v in roots if abs(v.imag)<1e-9):
    lo=S.Rational(int(np.floor(r*10**7)),10**7); hi=lo+S.Rational(1,10**7)
    sg=(sign(P[0,1].subs(s,lo)),sign(P[0,1].subs(s,hi)))
    assert sg[0]*sg[1]==-1
    br.append((lo,hi));print('root bracket',lo,hi,'signs',sg)
assert all(br[i][1]<br[i+1][0] for i in range(len(br)-1)); assert len(br)==4 and pol.degree()==6
def eval_iv(p,x):
    y=mp.iv.mpf(0)
    for v in p.all_coeffs(): y=y*x+iv(v)
    return y
for l,h in br:
    x=mp.iv.mpf([iv(l).a,iv(h).b]); vals=[eval_iv(p,x) for p in (dd,pd,pe)]
    assert all(v.a>0 or v.b<0 for v in vals),vals
print('all root brackets exclude poles and simultaneous diagonal zeros')
# Vieta gives discriminant of residual quadratic, without using approximate complex roots.
R=[mp.iv.mpf([iv(l).a,iv(h).b]) for l,h in br]
coef=pol.all_coeffs(); e1=-iv(coef[1])/iv(coef[0]); e2=iv(coef[2])/iv(coef[0]); sr=sum(R,mp.iv.mpf(0)); pr=sum((R[i]*R[j] for i in range(4) for j in range(i)),mp.iv.mpf(0)); sr2=e1-sr; pr2=e2-pr-sr*sr2; discr=sr2**2-4*pr2
print('residual quadratic discriminant enclosure',discr);assert discr.b<0
# Four distinct real roots and a conjugate pair exhaust degree six, hence all simple.

print('all cross zeros negative' ,all(h<0 for l,h in br))
# Numeric exact-expression cross-check against source eigensystem and physical channel geometry.
path=Path(sys.argv[1]); data=path.read_bytes(); assert hashlib.sha256(data).hexdigest()=='5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd'
code=data.decode().split('# The same 64 histories')[0]
code='\n'.join(l for l in code.splitlines() if not l.startswith(('Delta=','eta=','r=','theta=')))
ns={};exec(code,ns)
ids=np.concatenate([np.arange(v['offset'],v['offset']+v['V']) for v in ns['geom'].values()]); K=(ns['D']@ns['D']+ns['Cbridge'])[np.ix_(ids,ids)]; E=ns['Eglobal']; R=ns['C']@ns['Iico']; P3,P5=ns['P3'],ns['P5']; H=ns['Hbits']; U=ns['Uh']
lam,V=eigh(K); Wv=V.T@E
# Spectators are irrelevant; remove only constant zero and exact decoupled poles by projected resolvent sum.
def response(x):return (Wv.T/(lam+x))@Wv
fun=S.lambdify(s,fac*P/den,'numpy'); err=0
for x in [-10.1,-8.7,-6.5,-5.1,-3.1,-2.1,-.5,.1,1,5]:
    err=max(err,np.max(abs(response(x)[np.ix_([0,7],[0,7])]-fun(x))))
print('full dense response max abs error',err);assert err<1e-9
print('active stiffnesses',[(round(float(v),12),round(float(np.sum(Wv[abs(lam-v)<1e-8]**2)),12)) for v in np.unique(np.round(lam,9)) if np.sum(Wv[abs(lam-v)<1e-8]**2)>1e-9])
# E drive at a separate frequency: fixed, off-pole; changes overall mixed signal only.
# For real time canonical unit kinetic, s=-omega^2 at zero winding. The mixed sum-frequency hidden response has t=-(omega_D+omega_E)^2.
# Choose omega_E=1 as a dimensionless diagnostic, not inferred physics.
ratio0=float(((3+q)**2/24)/(S.Rational(5,4)+41*q/100));print('face coefficient ratio',ratio0)
for l,h in br:
    x0=float((l+h)/2); x=mp.findroot(lambda v: sum(mp.mpf(str(c.evalf(55)))*v**(pol.degree()-i) for i,c in enumerate(pol.all_coeffs())),(mp.mpf(str(l.evalf(50))),mp.mpf(str(h.evalf(50)))))
    x=float(x); A=response(x); om=np.sqrt(-x); t=-(om+1)**2
    # Susceptibility ratios with/without hidden dynamics at the exact ideal null, and slope under small common Rayleigh damping i eta omega.
    deriv=sum(Wv[:,0]*Wv[:,7]/(lam+x)**2)*-1
    gain=abs((18+t)/(16+t))**2
    coef=ratio0*gain*abs(om*deriv/A[0,0])**2
    print('zero s,omega,dd,qq,t,dA_dq/ds, leading mixed power ratio /eta^2:',*[f'{v:.12g}' for v in (x,om,A[0,0],A[7,7],t,deriv,coef)])
    assert abs(A[0,7])<1e-8
    # direct complex two-tone source with a diagnostic small damping (unit kinetic), actual history resolvent.
    for eta in (1e-5,1e-4):
        ad=response(x+1j*eta*om)[:,0]; ae=response(-1+1j*eta)[:,3]; mixed=2*(R@ad)*(R@ae); yy=np.linalg.solve(H+(t+1j*eta*(om+1))*np.eye(64),U@mixed)
        rr=np.linalg.norm(U@P5@U.T@yy)**2/np.linalg.norm(U@P3@U.T@yy)**2
        print(' eta',eta,'ratio/eta^2',rr/eta**2,'relative asymptotic discrepancy',abs(rr/eta**2/coef-1))
        assert abs(rr/eta**2/coef-1)<.01
# Exact two shape settings using actual rational face projectors and golden vertex coordinates.
phi=(1+q)/2; vr=[S.S.Zero,S.S.One,-S.S.One,phi,-phi]
X=S.Matrix([[min(vr,key=lambda t:abs(float(t)-v)) for v in row] for row in ns['ico']['points']]);assert np.max(abs(np.array(X,float)-ns['ico']['points']))<1e-12
M0=S.Matrix([[x,y,z,(x*x-y*y)/rt(2),(x*x+y*y-2*z*z)/rt(6),rt(2)*x*y,rt(2)*x*z,rt(2)*y*z] for x,y,z in X.tolist()]);G0=(M0.T*M0).applyfunc(S.simplify);assert G0==S.diag(*list(G0.diagonal()));I0=M0*S.diag(*[1/rt(v) for v in G0.diagonal()]);C0=S.Matrix(ns['C'].astype(int));R0=(C0*I0).applyfunc(S.simplify);L0=S.Matrix(ns['Lface'].astype(int));P0=S.eye(20)-C0*(C0.T*C0).inv()*C0.T;P30=P0*(5*S.eye(20)-L0)/2;P50=P0*(L0-3*S.eye(20))/2
for c0 in ((2+q)/3,q-S.Rational(8,3)):
    vq=(R0[:,3]+rt(3)*c0*R0[:,4]).applyfunc(S.simplify);v3=(P30*(2*R0[:,0].multiply_elementwise(vq))).applyfunc(S.simplify);v5=(P50*(2*R0[:,7].multiply_elementwise(vq))).applyfunc(S.simplify);w3=S.simplify(v3.dot(v3)/(1+3*c0*c0));w5=S.simplify(v5.dot(v5)/(1+3*c0*c0));print('exact shape c, odd power, even power',c0,w3,w5)
    if c0==(2+q)/3:assert S.simplify(w3-(3+6*q/5))==0 and w5==0
    else:assert w3==0 and w5==S.Rational(5,4)
print('PASS: all four simple conditional real-time cross antiresonances; exact no pole or simultaneous diagonal zero; complex two-tone damping replay')
