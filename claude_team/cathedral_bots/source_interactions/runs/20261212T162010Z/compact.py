import sys, pathlib, math
import numpy as np
import scipy.linalg as la
from scipy.integrate import quad
import sympy as s
p=pathlib.Path(sys.argv[1]); src=p.read_text().split('# D6 -> H3')[0]
src='\n'.join(line for line in src.splitlines() if not line.startswith(('Delta=','eta=','theta=')))
d={};exec(src,d)
K=d['Cbridge'].copy(); dims=[];vid=[]
for g in d['geom'].values():
 o,V,E,F=(g[x] for x in ('offset','V','E','F')); b1,b2=g['b1'],g['b2'];vid+=list(range(o,o+V))
 assert s.polys.matrices.DomainMatrix.from_Matrix(s.Matrix(b1.astype(int))).rank()==V-1 and s.polys.matrices.DomainMatrix.from_Matrix(s.Matrix(b2.astype(int))).rank()==F-1
 dims.append(E-F+1)
 K[o:o+V,o:o+V]+=b1@b1.T
 K[o+V:o+V+E,o+V:o+V+E]+=b2@b2.T
 K[o+V+E:o+V+E+F,o+V+E:o+V+E+F]+=b2.T@b2
H=d['Hbits']; w,U=la.eigh(K); v,V=la.eigh(H); U0=U[:,w<1e-9]; V0=V[:,v<1e-9]
assert sum(dims)==45 and U0.shape==(190,47) and V0.shape==(64,2)
assert s.polys.matrices.DomainMatrix.from_Matrix(s.Matrix(H.astype(int))).rank()==62
print('edge nullities',dims,'nulls',U0.shape[1],V0.shape[1])
print('null source residuals',la.norm(d['Plinear']@U0[vid]),la.norm(d['Uh'].T@V0),'positive gaps',w[47],v[2])
assert la.norm(d['Plinear']@U0[vid])<1e-12 and la.norm(d['Uh'].T@V0)<1e-12
# Independent exact integral by partial fractions in t=x^2.
t=s.symbols('t');
def intpi(R):
 ans=0
 for term in s.Add.make_args(s.apart(R,t)):
  n,de=s.fraction(term); co,fac=s.factor_list(de); assert len(fac)==1 and not n.has(t)
  f,k=fac[0]; a=f.coeff(t); b=f.subs(t,0); assert b==1 and a in (1,4)
  ans+=n/co/s.sqrt(a)*s.binomial(2*k-2,k-1)/4**(k-1)
 return s.factor(ans)
base=1/((1+t)**47*(1+4*t)**2)
I0=intpi(base); I2=intpi(t*base); V2=intpi(base*(4/(1+4*t)-96*t/(1+4*t)**2))/I0
print('I0/pi=',I0,'I2/I0=',I2/I0,'a^2 var L_history=',V2)
print('decimal',float(I0),float(I2/I0),float(V2))
assert I0>0 and I2>0 and V2>0
# Use *all* 254 scalar modes in free diagnostic, no projection of nulls.
# Positive modes have smooth holonomy factors; quartic active sector not simulated here.
N=24;k=d['r']**2
wp=w[47:];vp=v[2:]
def calc(mu):
 a=N*2*np.arcsinh(np.sqrt(mu/(4*k)))
 da=2*np.sinh(a/2)**2
 pos=[(1,np.cosh(N*2*np.arcsinh(np.sqrt(wp/(4*k))))-1),(2,np.cosh(N*2*np.arcsinh(np.sqrt(vp/(4*k))))-1)]
 def logwt(x):
  th=a*x
  f= -47*np.log1p(2*np.sin(th/2)**2/da)-2*np.log1p(2*np.sin(th)**2/da)
  for q,dp in pos:f-=np.log1p(2*np.sin(q*th/2)**2/dp).sum()
  return f
 def f(x):return np.exp(logwt(x))
 def vf(x):
  th=a*x;D=da+2*np.sin(th)**2
  return a*a*(2*np.cos(2*th)/D-6*np.sin(2*th)**2/D**2)
 # Evenness; split domain to prevent missing narrow support.
 upper=np.pi/a; cuts=sorted(set([0,min(1,upper),min(10,upper),upper]))
 integ=lambda g:2*sum(quad(lambda x:f(x)*g(x),l,r,epsabs=1e-12,epsrel=1e-11,limit=200)[0] for l,r in zip(cuts,cuts[1:]) if r>l)
 z=integ(lambda x:1); m=integ(lambda x:2*np.sin(a*x/2)**2/a**2)/z; h=integ(vf)/z
 print('mu',mu,'a',a,'scaled_Z',z,'scaled_1-cos',m,'scaled_var',h)
 return z,m,h
for mu in [1e-2,1e-3,1e-4,1e-5,1e-6,1e-8,1e-10]: z,m,h=calc(mu)
assert abs(z-float(s.pi*I0))<1e-5 and abs(m-float(I2/I0/2))<1e-5 and abs(h-float(V2))<1e-5
# Canonical complex oscillator charge conjugation: independent finite Fock check.
# z=(a+b^dagger)/sqrt(2w) up to real-coordinate convention; q charge sign chosen [Q,z]=q z.
# Q=q(N_b-N_a). Use truncated ladder, exact commutator even at top.
Ddim=5; a=np.diag(np.sqrt(np.arange(1,Ddim)),1); I=np.eye(Ddim)
Z=np.kron(a,I)+np.kron(I,a.T); Q=np.kron(I,np.diag(np.arange(Ddim)))-np.kron(np.diag(np.arange(Ddim)),I)
assert la.norm(Q@Z-Z@Q-Z)<1e-12
# two unit-charge coordinates and one double-charge history, local neutral portal.
Z1=np.kron(Z,np.eye(Ddim**2)); Y=np.kron(np.eye(Ddim**2),Z); Qt=np.kron(Q,np.eye(Ddim**2))+2*np.kron(np.eye(Ddim**2),Q)
P=Y.T@Z1@Z1; Hportal=P+P.T
assert la.norm(Qt@Hportal-Hportal@Qt)<1e-12
S=np.eye(Ddim**2).reshape(Ddim,Ddim,Ddim**2).swapaxes(0,1).reshape(Ddim**2,Ddim**2); C=np.kron(S,S)
assert la.norm(C@Qt@C.T+Qt)<1e-12 and la.norm(C@Hportal@C.T-Hportal)<1e-12
print('Fock diagnostic portal charge and conjugation PASS; neutral dim',np.count_nonzero(np.diag(Qt)==0))
