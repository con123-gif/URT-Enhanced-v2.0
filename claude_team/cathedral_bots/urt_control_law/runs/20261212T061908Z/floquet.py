"""Outgoing sideband probe for prior conditional cubic-lead standing orbit.
No Delta, fitted parameters or experimental data. Dimensionless canonical time.
"""
import numpy as np
from scipy.optimize import root
from math import sqrt
Om=2*sqrt(6)
class Green:
 def __init__(self,N):
  t=2*np.pi*np.arange(N)/N
  self.w=6-2*np.cos(t)[:,None]-2*np.cos(t)[None,:]
 def __call__(self,z):
  w=self.w+z
  return np.mean(1/(np.sqrt(w-2+0j)*np.sqrt(w+2+0j)))
 def d(self,s,n,b):return 1/self((s+1j*n*Om)**2)+b
 def tail(self,s,n,end,b,c):
  val=self.d(s,end,b)
  for m in range(end-np.sign(end-n),n-np.sign(end-n),-int(np.sign(end-n))):val=self.d(s,m,b)-c*c/val
  return val
 def eff(self,s,b,M=4):
  c=b/2
  return self.d(s,0,b)-c*c/self.tail(s,1,M,b,c),self.d(s,-1,b)-c*c/self.tail(s,-2,-M-1,b,c)
 def F(self,s,b,M=4):
  p,q=self.eff(s,b,M);return (p*q-(b/2)**2)/(1+b*b)
def solve(g,b,start,M):
 def f(x):
  z=g.F(complex(*x),b,M);return [z.real,z.imag]
 sol=root(f,[start.real,start.imag],tol=1e-10);s=complex(*sol.x)
 if abs(g.F(s,b,M))<1e-7 and s.real>1e-6 and 0<=s.imag<=Om/2+1e-7:return s
 return None
if __name__=='__main__':
 g=Green(64)
 for a in [.5,1,1.5,2]:
  b=3*a*a;found=[]
  for x in [.01,.08,.3,.8]:
   for y in np.linspace(.05,Om/2,19):
    s=solve(g,b,x+1j*y,4)
    if s is not None and all(abs(s-t)>1e-4 for t in found):found.append(s)
  print('a',a,'coarse candidates',found,flush=True)
  for s in found:
   for N,M in [(128,4),(256,4),(384,6),(512,8)]:
    h=Green(N);v=solve(h,b,s,M)
    if v is None:print(' lost',N,M,flush=True);break
    s=v;print(' refined',N,M,s,'residual',abs(h.F(s,b,M)),flush=True)
