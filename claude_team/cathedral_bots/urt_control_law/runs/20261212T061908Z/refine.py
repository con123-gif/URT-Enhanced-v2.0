"""Independent grid/sideband refinements. See certify.py for interval first-pole test."""
import numpy as np
from scipy.optimize import root
from math import sqrt,asinh
Om=2*sqrt(6)
class Fast:
 def __init__(self,N):
  self.N=N;self.c={n:2*np.cos(2*np.pi*np.arange(n)/n) for n in {N,48}}
 def G(self,z):
  N=48 if z.real>0 or z.real<-12 else self.N
  t=self.c[N];total=0j
  for i in range(0,N,64):
   w=6+z-t[i:i+64,None]-t[None,:]
   total+=np.sum(1/(np.sqrt(w-2+0j)*np.sqrt(w+2+0j)))
  return total/N**2
 def eff(self,s,b,M):
  c=b/2
  def d(n):return 1/self.G((s+1j*n*Om)**2)+b
  def tail(ns):
   v=d(ns[-1])
   for n in ns[-2::-1]:v=d(n)-c*c/v
   return v
  return d(0)-c*c/tail(list(range(1,M+1))),d(-1)-c*c/tail(list(range(-2,-M-2,-1)))
 def F(self,s,b,M):
  p,q=self.eff(s,b,M);return (p*q-(b/2)**2)/(1+b*b)
 def solve(self,s,b,M):
  def f(x):
   z=self.F(complex(*x),b,M);return [z.real,z.imag]
  sol=root(f,[s.real,s.imag],tol=1e-11);v=complex(*sol.x)
  assert abs(self.F(v,b,M))<1e-8
  return v
def finite_green(z,N):
 t=2*np.cos(2*np.pi*np.arange(N)/N)
 return sum(np.sum(1/(6+z-u-t[:,None]-t[None,:])) for u in t)/N**3
def tail_bound(s,b,M,R,sign):
 c=b/2
 def lower(n):
  w=abs(s.imag+n*Om)-R;x=abs(s.real)+R
  return w*w-x*x-12-b
 ns=list(range(1,M+2)) if sign==1 else list(range(-2,-M-3,-1))
 B=lower(ns[-1])-c;assert B>=c
 err=c*c/B
 for n in ns[-2::-1]:
  B=lower(n)-c*c/B;assert B>0
  err=c*c*err/B**2
 return err
def trap_bound(z,N):
 dist=max(abs(z.imag),z.real,-12-z.real)
 h=asinh(.4*dist) if dist==abs(z.imag) else np.arccosh(1+.4*dist)
 return 20/dist*np.exp(-N*h)/(-np.expm1(-N*h))
if __name__=='__main__':
 for a,s0 in [(1.5,.016209290978360893+1.2957955006368864j),(2.,.011141444612613344+.7528460777069954j)]:
  b=3*a*a;s=s0
  for N,M in [(512,4),(1024,4),(2048,6),(4096,8)]:
   g=Fast(N);s=g.solve(s,b,M);p,q=g.eff(s,b,M);G=g.G(s*s)
   print('a,N,M,s,F,G,D',a,N,M,s,g.F(s,b,M),G,p,q,flush=True)
   print('analytic quadrature G0 bound',trap_bound(s*s,N),'outer G bounds',max(trap_bound((s+1j*n*Om)**2,48) for n in range(-M-1,M+1) if n!=0),'tail effective diagonal bounds',tail_bound(s,b,M,1e-5,1),tail_bound(s,b,M,1e-5,-1),flush=True)
  h=1e-6;print('Fprime', (g.F(s+h,b,8)-g.F(s-h,b,8))/(2*h),flush=True)
  for N in [16,32,64,128]:print('independent finite 3D G',N,finite_green(s*s,N),flush=True)
