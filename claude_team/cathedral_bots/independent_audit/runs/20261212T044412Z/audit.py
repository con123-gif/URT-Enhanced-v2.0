import sympy as s
import numpy as np
from scipy.integrate import quad
x,y,z,t=s.symbols('x y z t',real=True)
r=s.symbols('r',positive=True,real=True)
I=s.I; R=x*x+y*y+z*z; den=R-(t-I)**2
A=(R-t*t-1+2*I*z)/den; B=2*(x-I*y)/den
xyz=(x,y,z)
F=s.Matrix([s.diff(A,j) for j in xyz]).cross(s.Matrix([s.diff(B,j) for j in xyz]))
F0=F.subs(t,0).applyfunc(s.factor)
E=F0.applyfunc(s.re); H=F0.applyfunc(s.im)
u=s.factor((E.dot(E)+H.dot(H))/2); p=E.cross(H).applyfunc(s.factor)
print('Hopfion u(0)=',u,'Pz density=',p[2]); assert s.simplify(u-16/(1+R)**4)==0
assert s.simplify(F0.dot(F0))==0
pz=s.factor(p[2]*(1+R)**5)
print('Pz numerator with denominator power 5:',pz)
def angular(poly):
    out=0
    for (a,b,c),v in s.Poly(s.expand(poly),x,y,z).terms():
        if any(k%2 for k in (a,b,c)): continue
        out+=v*r**(a+b+c)*s.prod(s.factorial2(k-1) for k in (a,b,c))/s.factorial2(a+b+c+1)
    return s.factor(out)
def moment(k,m):return s.simplify(s.gamma(s.Rational(k+1,2))*s.gamma(m-s.Rational(k+1,2))/(2*s.gamma(m)))
U=64*s.pi*moment(2,4); J=64*s.pi*moment(4,4)
pnum=angular(pz); Pz=4*s.pi*sum(c*moment(k[0]+2,5) for k,c in s.Poly(pnum,r).terms())
print('U Pz second moment',U,s.simplify(Pz),J,'mass fraction',s.simplify(s.sqrt(1-(Pz/U)**2)))
assert U==2*s.pi**2 and s.simplify(Pz+U/2)==0 and J==U
f=s.Function('f')(r); a=s.diff(f,r); b=s.sin(f)/r
L2=16*s.pi/3*r*r*(a*a+2*b*b)
L4=32*s.pi/3*r*r*(b**4+2*a*a*b*b)
f0=2*s.atan(r)
def residual(L):return s.factor(s.trigsimp((s.diff(L,f)-s.diff(s.diff(L,a),r)).subs(f,f0).doit()).expand(trig=True))
res=s.simplify(s.trigsimp(residual(L2)+residual(L4)).expand(trig=True));res=s.factor(res)
print('radial Euler residual:',res)
print('E2 and E4 at unit scale:',16*s.pi**2,16*s.pi**2)
assert res != 0
eta=r**3/(1+r*r)**3
F0n=s.lambdify(r,f0,'numpy'); F0pn=s.lambdify(r,s.diff(f0,r),'numpy'); en=s.lambdify(r,eta,'numpy'); ep=s.lambdify(r,s.diff(eta,r),'numpy')
def energy(e):
    def func(r):
        f=F0n(r)+e*en(r); a=F0pn(r)+e*ep(r); b=np.sin(f)/r
        return 16*np.pi/3*r*r*(a*a+2*b*b)+32*np.pi/3*r*r*(b**4+2*a*a*b*b)
    return quad(func,0,np.inf,epsabs=1e-10,epsrel=1e-12)[0]
first=quad(s.lambdify(r,res*eta,'numpy'),0,np.inf,epsabs=1e-11)[0]
print('directional derivative',first)
for e in [-.01,-.001,0,.001,.01]:print('profile perturbation',e,energy(e))
assert abs(energy(0)-32*np.pi**2)<1e-8
assert min(energy(.01),energy(-.01))<energy(0)
assert abs((energy(1e-4)-energy(-1e-4))/2e-4-first)<1e-7
rng=np.random.default_rng(20261212); err=0
for _ in range(1000):
    v=rng.normal(size=(3,2))+1j*rng.normal(size=(3,2));v/=np.linalg.norm(v,axis=1)[:,None]
    n=np.c_[2*(v[:,0].conj()*v[:,1]).real,2*(v[:,0].conj()*v[:,1]).imag,abs(v[:,0])**2-abs(v[:,1])**2]
    G=v.conj()@v.T; W=G[0,1]*G[1,2]*G[2,0]
    e=sum(1-abs(G[i,j])**2 for i,j in [(0,1),(1,2),(2,0)])
    err=max(err,abs(1-W.real-e/2),abs(W.imag-np.linalg.det(n)/4))
print('triangle exact identity max residual',err);assert err<1e-12
for h in [0.1,0.05,0.025,0.0125]:
    v=np.array([[1,0],[np.cos(h/2),np.sin(h/2)],[np.cos(h/2),1j*np.sin(h/2)]],complex)
    G=v.conj()@v.T; W=G[0,1]*G[1,2]*G[2,0]
    print('h',h,'raw/h^2',(1-W.real)/h**2,'phase/h^4',(1-(W/abs(W)).real)/h**4)
print('all checks passed')
print('exact first variation',s.integrate(res*eta,(r,0,s.oo)))
def parts(e):
    def ab(r):
        f=F0n(r)+e*en(r); return F0pn(r)+e*ep(r),np.sin(f)/r
    def p2(r):
        a,b=ab(r);return 16*np.pi/3*r*r*(a*a+2*b*b)
    def p4(r):
        a,b=ab(r);return 32*np.pi/3*r*r*(b**4+2*a*a*b*b)
    return quad(p2,0,np.inf,epsabs=1e-10)[0],quad(p4,0,np.inf,epsabs=1e-10)[0]
for e in [-.1,-.5,-1.]:
    c,d=parts(e);Rstar=np.sqrt(d/c);Emin=2*np.sqrt(c*d)
    print('scale-relaxed shape',e,'E2',c,'E4',d,'Rstar',Rstar,'Emin',Emin)
    assert Emin<energy(0)
