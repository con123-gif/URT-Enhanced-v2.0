"""V1: exact common A4 check and outward interval scalar certification.
Run: python cert.py. Prior independent interval covariance certificate is an
explicit input, not rerun by this script (see REPORT.md).
"""
from itertools import product, combinations
import sympy as s
from mpmath import iv
iv.dps=40
I=iv.mpf
# Exact coordinates copied from the pinned NOV7 coordinate convention.
p=(1+s.sqrt(5))/2; q=s.simplify(1/p)
signs=(-1,1); pairs=list(product(signs,repeat=2))
V=[[(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)],list(product(signs,repeat=3)),[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)],list(product(signs,repeat=3))+[(0,a*q,b*p) for a,b in pairs]+[(a*q,b*p,0) for a,b in pairs]+[(b*p,0,a*q) for a,b in pairs],[(0,a,b*p) for a,b in pairs]+[(a,b*p,0) for a,b in pairs]+[(b*p,0,a) for a,b in pairs]]
V=[[tuple(s.expand(t) for t in v) for v in vs] for vs in V]
R=[lambda x,y,z:(x,-y,-z),lambda x,y,z:(-x,y,-z),lambda x,y,z:(y,z,x)]
for rot in R:
    for vs in V:
        perm=[vs.index(tuple(s.expand(t) for t in rot(*v))) for v in vs]
        assert sorted(perm)==list(range(len(vs)))
# Exact ico adjacency by squared distance 4, exact triangular face incidence.
vs=V[-1]; edges={(i,j) for i,j in combinations(range(12),2) if s.simplify(sum((a-b)**2 for a,b in zip(vs[i],vs[j])))==4}
assert len(edges)==30
faces=[t for t in combinations(range(12),3) if all(e in edges for e in combinations(t,2))]; assert len(faces)==20
C=s.Matrix([[int(j in f) for j in range(12)] for f in faces]); Ph=s.eye(20)-C*(C.T*C).inv()*C.T
LF=3*s.eye(20)-s.Matrix([[int(len(set(f)&set(g))==2) for g in faces] for f in faces]); P3=Ph*(5*s.eye(20)-LF)/2; P5=Ph*(LF-3*s.eye(20))/2
assert P3**2==P3 and P5**2==P5 and P3*P5==s.zeros(20) and P3.trace()==P5.trace()==4
for rot in R:
    vp=[vs.index(tuple(s.expand(t) for t in rot(*v))) for v in vs]
    fp=[faces.index(tuple(sorted(vp[i] for i in f))) for f in faces]
    assert C.extract(fp,vp)==C and P3.extract(fp,fp)==P3 and P5.extract(fp,fp)==P5
x,y,z=s.symbols('x y z'); c=s.symbols('c:8'); h=sum(a*b for a,b in zip(c,[x,y,z,x*x-y*y,x*x+y*y-2*z*z,x*y,x*z,y*z])); eq=[]
for rot in R:
    eq+=s.Poly(h-h.subs(dict(zip((x,y,z),rot(x,y,z))),simultaneous=True),x,y,z).coeffs()
assert s.linear_eq_to_matrix(eq,c)[0].rank()==8
print('exact A4 generators preserve all five coordinate sets, ico incidence and hidden projectors; harmonic fixed space = 0')
# B is the previous independently certified bare Wick upper. It bounds the
# same vertex covariance, unchanged by the hidden comparator softening.
B=I('2.181161680605'); r=iv.pi/iv.e
b=lambda k:iv.sqrt(k*(r*r+k/4))
e=lambda k:2*iv.ln(iv.sqrt(k)/(2*r)+iv.sqrt(1+k/(4*r*r)))
b14,b16=b(I(14)),b(I(16))
p0=(b14/(1+b14))**4*(b16/(1+b16))**4
m=B*b16/(1+b16); assert m<I('1.97')
print('p0 enclosure',p0,'comparator mean upper',m)
# Jensen on proper complex Gaussian radial norm Gamma(8,1). Uniform bound m<=1.97.
fun=lambda u:u**7*iv.exp(-u-I('1.97')*u*u/72)/5040
h=I(1)/128; old=fun(I(0)); low=I(0)
for j in range(1,4097):
    new=fun(j*h); low+=min(old.a,new.a)*h; old=new
alow=p0.a*low.a
print('radial integral lower',low.a,'comparator vacuum ratio lower',alow.a)
a=I('0.10374'); p=I('0.419014'); d=I('0.3143'); t=I('0.0311')
assert alow>a and p0<p and iv.exp(-e(I('1.999')))<d and iv.exp(-e(I(14)))<d*d and d**3<t
# Charge-one sharper weighted covariance via positive part of Gamma(2,1)/2.
# For s0=27/20, E[(X-s0)+]=(s0+1)exp(-2s0), largest for multiplicity 2.
s0=I(27)/20; tail=(s0+1)*iv.exp(-2*s0)
J=s0*a+p*tail; B1=d*J/a; rho=I('0.89'); lam=rho*a; k=t/(lam-t)
assert J<1 and k<1
upper=B1*(1+k*(1-J)); assert upper<rho
print('charge one endpoint J, B1, k, Schur upper',J,B1,k,upper)
# Neutral min-max on orthogonal complement of comparator vacuum, and charge 2.
# Low weighted-occupation two block norm <= p0*d^2; complement <= d^4.
ratio2=(p*d*d+d**4)/a; ratio3=d**3/a
assert ratio2<I('0.5') and ratio3<I('0.31')
print('neutral subleading and |q|=2 upper ratio',ratio2,'|q|>=3 upper ratio',ratio3)
# New compressed-low-block route: charge one weighted degrees 1 and 3
# together are affine in one hidden chirality, so T_low <= p I.
# Within it, Q has D<=d^3<=t; T_low^2<=p*T_low.
# The Schur polynomial increases on [0,p*d], and J is clipped at p.
rho_low=I('0.70'); k2=t/(rho_low*a-p*t)
assert J<p and k2*p<1
upper_low=B1*(1+k2*(p-J)); assert upper_low<rho_low
full=rho_low+d**5/a; assert full<I('0.73')
print('charge one compressed endpoint k, Schur upper',k2,upper_low,'full ratio',full)
assert -iv.ln(I('0.73'))>I('0.314')
print('full logarithmic gap > 0.314; 24-step connected-correlation factor <',iv.exp(-24*I('0.314')).b)
# Finite synthetic quadrature-independent sanity test of pointwise Gaussian compression.
# The theorem is analytic; this is not the proof or empirical data.
import numpy as np
rng=np.random.default_rng(20261212); mx=0.
bb=np.array([float((b14.a+b14.b).mid)/2]*4+[float((b16.a+b16.b).mid)/2]*4)
for scale in (0.,.01,.1,1.,10.):
    for _ in range(100):
        c=scale*(rng.normal(size=8)+1j*rng.normal(size=8)); X=np.sum(bb/(bb+1)*abs(c)**2)
        mu=np.sqrt(bb)*c/(bb+1); u=np.r_[1,mu]; M=np.outer(u,u.conj()); M[1:,1:]+=np.diag(bb/(bb+1))
        v=np.linalg.eigvalsh(M*np.exp(-X))[-1]; mx=max(mx,v); assert v<=1+1e-12
print('synthetic Gaussian compression sanity max',mx)
