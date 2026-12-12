import numpy as np
from scipy.optimize import differential_evolution, minimize
from itertools import product
from fractions import Fraction
import sympy as sp
import sys, pathlib, ast, hashlib
p=pathlib.Path(sys.argv[1]); txt=p.read_text(); tree=ast.parse(txt)
for n in tree.body:
 if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id in ('R_EXACT','M_EXACT') for t in n.targets):
  exec(compile(ast.Module(body=[n],type_ignores=[]),str(p),'exec'))
r=float(R_EXACT); M=float(M_EXACT); s0=1-M
D=np.array([(0,1,0,0),(0,0,1,0),(0,0,0,1)]+[(1,*b) for b in product((0,-1),repeat=3)])
A=np.array([3*np.pi/4]*3+[-np.pi/4+3*np.pi/4*(-sum(b)) for b in product((0,-1),repeat=3)])
print('v61 SHA256',hashlib.sha256(p.read_bytes()).hexdigest(),'r,M',R_EXACT,M_EXACT)
def compact(x,q,m2,flux=True):
 s=s0+r*np.sum(1-np.cos(x)); S=np.sum(np.sin(x)**2)
 B=np.prod(np.cos((x-(3*np.pi*q/2 if flux else 0))/2))
 return s,S,B
def objective(x,q,m2,flux=True):
 s,S,B=compact(x,q,m2,flux); h=abs(B)
 if h<1e-15:return 1e20
 return (s*s+h*h+S+m2)/(2*s*h)
def energy(x,q,m2,flux=True):return np.arccosh(max(1.,objective(x,q,m2,flux)))
def raw(p,q,flux):
 z=D@p+q*(A if flux else np.zeros(11)); sc=1-M+r*np.sum(1-np.cos(z[:3]))-np.mean(np.cos(z[3:])); t=np.mean(np.sin(z[3:])); return sc**2+t*t+np.sum(np.sin(z[:3])**2)
rg=np.random.default_rng(77); worst=0
for flux in (False,True):
 for q in (0,1/3,2/3,1):
  for p4 in rg.uniform(-np.pi,np.pi,(500,4)):
   x=p4[1:]+(q*A[:3] if flux else 0); shift=3*np.pi*q/2 if flux else 0
   omega=p4[0]-(q*np.pi/4 if flux else 0)-np.sum(x-shift)/2
   s,S,B=compact(x,q,0,flux)
   worst=max(worst,abs(raw(p4,q,flux)-(s*s+B*B+S-2*s*B*np.cos(omega))))
assert worst<1e-12
print('raw Bloch checks 4000 max error',worst)
for flux in (False,True):
 for m2 in (0,0.1,1):
  for q in (0,1/3,2/3,1) if flux else (0,):
   sol=differential_evolution(lambda x:objective(x,q,m2,flux),[(-np.pi,np.pi)]*3,seed=23,tol=1e-12,polish=True)
   x=sol.x; e=energy(x,q,m2,flux); s,S,B=compact(x,q,m2,flux)
   residue=1/(2*s*abs(B)*np.sinh(e))
   print('flux',flux,'q',q,'m2',m2,'x',np.round(x,8),'E',e,'residue',residue)
   if flux and q==2/3:
    sm=s0+6*r; exact=np.arccosh((sm*sm+1+m2)/(2*sm)); assert abs(exact-e)<1e-9
sm,rr,mm,zz=sp.symbols('s r m z',positive=True)
C=(sm**2+1+mm)/(2*sm)
C2=sp.simplify(sp.diff(((sm-rr*zz/2)**2+(1-zz/8)**2+zz+mm)/(2*(sm-rr*zz/2)*(1-zz/8)),zz).subs(zz,0))
print('q2/3 cosh(E) u_i^2 coefficient',C2)
for m2 in (0,0.1,1):
 smax=s0+6*r; e=np.arccosh((smax*smax+1+m2)/(2*smax)); c2=float(C2.subs({sm:smax,rr:r,mm:m2})); curvature=2*c2/np.sinh(e)
 print('q2/3 exact E Hessian diagonal',m2,curvature,'E times curvature',e*curvature)
 u=1e-4; center=np.full(3,np.pi); d=np.array([u,0,0]); obs=(energy(center+d,2/3,m2)+energy(center-d,2/3,m2)-2*e)/u**2
 assert abs(obs-curvature)<1e-6
for q,x in [(0,np.zeros(3)),(1/3,np.array([-.03,-.03,-.03])),(2/3,np.full(3,np.pi))]:
 s,S,B=compact(x,q,0); h=abs(B); E=energy(x,q,0); w=np.arange(4096)*2*np.pi/4096
 f=1/(s*s+B*B+S-2*s*B*np.cos(w)); sign=np.sign(B); residue=1/(2*s*h*np.sinh(E)); err=max(abs(np.mean(f*np.exp(1j*n*w))-residue*sign**n*np.exp(-abs(n)*E)) for n in range(-12,13))
 print('time decay check',q,'error',err); assert err<1e-12
