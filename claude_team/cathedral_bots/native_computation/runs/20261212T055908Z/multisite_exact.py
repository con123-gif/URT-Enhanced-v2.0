# Conditional 24-site dark-plane extension of S2; no lab interpretation.
import numpy as np
from scipy.integrate import solve_ivp
from math import pi,e
c=(pi/e)**2;N=24
lap=lambda a:2*a-np.roll(a,1,axis=0)-np.roll(a,-1,axis=0)
def unpack(w):return w[:2*N].reshape(N,2),w[2*N:4*N].reshape(N,2),w[4*N:5*N],w[5*N:]
def ledger(w,clock):
 x,v,d,b=unpack(w);E=.5*(np.sum(v*v)+c*(b@b)+np.sum((6+2*c*(1-np.cos(d)))[:,None]*x*x)+c*np.sum((x-np.roll(x,1,axis=0))**2))+clock*c*np.sum(1-np.cos(d-np.roll(d,1)));L=np.sum(x[:,0]*v[:,1]-x[:,1]*v[:,0]);return E,L

def rhs(t,w,clock):
 x,v,d,b=unpack(w);f=-(6+2*c*(1-np.cos(d)))[:,None]*x-c*lap(x);db=-np.sin(d)*np.sum(x*x,axis=1)-clock*(np.sin(d-np.roll(d,1))+np.sin(d-np.roll(d,-1)));return np.r_[v.ravel(),f.ravel(),b,db]
for clock in [0,1]:
 for impulse in [5,6,8]:
  x=np.zeros((N,2));v=x.copy();x[1:,0]=2;v[1:,1]=2*np.sqrt(6);d=np.zeros(N);b=d.copy();b[0]=impulse;w=np.r_[x.ravel(),v.ravel(),d,b];E,L=ledger(w,clock);assert E/L<np.sqrt(6+4*c)
  times=np.linspace(0,2,2001);sol=solve_ivp(lambda t,w:rhs(t,w,clock),(0,2),w,t_eval=times,method='DOP853',rtol=1e-11,atol=1e-12);assert sol.success
  check=solve_ivp(lambda t,w:rhs(t,w,clock),(0,2),w,t_eval=times,method='RK45',rtol=1e-10,atol=1e-12);assert check.success
  en,ell=np.array([ledger(z,clock) for z in sol.y.T]).T;ph=np.max(abs(sol.y[4*N:5*N]),axis=1);assert max(abs(en-E))/E<1e-8 and max(abs(ell-L))/L<1e-8
  print('clock',clock,'impulse',impulse,'E/L',E/L,'threshold',np.sqrt(6+4*c),'max phase0',ph[0],'slip',ph[0]>=pi,'energy err',max(abs(en-E))/E,'L err',max(abs(ell-L))/L,'method diff',np.max(abs(check.y-sol.y)))
