"""Energy-resolved conservative radiation in prior conditional 3D lead."""
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import simpson
from numpy.fft import rfftn,irfftn
r=np.pi/np.e;g=r*r;w=np.sqrt(6);caplower=3.721467085985673
c1=1/(2-2**(1/3));coeffs=[c1,1-2*c1,c1]
def run(L,dt,a,kind,delta,T=10.):
 center=L//2;at=(center,)*3;n=int(round(T/dt));times=np.arange(n+1)*dt
 q=np.zeros((L,)*3);v=q.copy();q[at]=delta
 k=6+2*g*(1-np.cos(delta));A=a*w
 x=np.array([A if kind=='S' else A*np.sqrt(k/(k+6)),0.]);p=np.array([0.,0. if kind=='S' else w*x[0]])
 lam=2-2*np.cos(2*np.pi*np.arange(L)/L);freq=np.sqrt(lam[:,None,None]+lam[None,:,None]+lam[None,None,:L//2+1]);flows=[]
 for c in coeffs:
  h=c*dt;flows.append((h,np.cos(h*freq),h*np.sinc(h*freq/np.pi),-freq*np.sin(h*freq),np.cos(w*h),np.sin(w*h)))
 def kick(h):
  p[:]-=h*2*g*(1-np.cos(q[at]))*x;v[at]-=h*(x@x)*np.sin(q[at])
 def step():
  nonlocal q,v,x,p
  for h,C,S,D,cc,ss in flows:
   kick(h/2);x,p=cc*x+ss/w*p,cc*p-w*ss*x
   Q=rfftn(q);V=rfftn(v);q=irfftn(C*Q+S*V,s=q.shape,axes=(0,1,2));v=irfftn(D*Q+C*V,s=q.shape,axes=(0,1,2));kick(h/2)
 coords=np.indices(q.shape)-center;rad=np.max(abs(coords),axis=0);masks=[rad>j for j in [2,4,6]]
 edges=[[(axis,np.logical_xor(mask,np.roll(mask,-1,axis)),np.roll(mask,-1,axis).astype(int)-mask.astype(int)) for axis in range(3)] for mask in masks]
 def diag():
  core=(p@p+(6+2*g*(1-np.cos(q[at])))*(x@x))/2
  e=g/2*v*v;flows=[]
  for axis in range(3):
   b=g/4*(q-np.roll(q,-1,axis))**2;e+=b+np.roll(b,1,axis)
  for ee in edges:
   flows.append(sum(np.sum(g/2*(q-np.roll(q,-1,axis))[mask]*(v+np.roll(v,-1,axis))[mask]*sign[mask]) for axis,mask,sign in ee))
  return np.array([core,e.sum(),q[at],x[0]*p[1]-x[1]*p[0],*[e[mask].sum() for mask in masks],*flows])
 y=[diag()]
 for _ in range(n):step();y.append(diag())
 y=np.array(y);Etot=y[:,:2].sum(1);E0=Etot[0];J=abs(y[0,3]);excess=E0-w*J
 def f(d):return g/2*caplower*d*d+J*(np.sqrt(6+2*g*(1-np.cos(d)))-w)
 E=lam[:,None,None]+lam[None,:,None]+lam[None,None,:];capfinite=1/np.sum(1/E[E>1e-12])*L**3
 pred=brentq(lambda d:f(d)-excess,0,np.pi) if f(np.pi)>excess else np.nan
 out=y[-1,4:7]-y[0,4:7];flux=simpson(y[:,7:10],x=times,axis=0);scale=max(y[0,1],1e-30)
 print('L dt a kind delta',L,dt,a,kind,delta,'late rms/d0',np.sqrt(np.mean(y[-n//5:,2]**2))/delta,'peak/d0',max(abs(y[:,2]))/delta,'energy error/initial lead',max(abs(Etot-E0))/scale,'J error',max(abs(y[:,3]-y[0,3])),'outside/initial lead',np.round(out/scale,9).tolist(),'flux error/initial lead',np.round((out-flux)/scale,9).tolist(),'infinite bound',pred,'finite capacity',capfinite,'mean final',q.mean(),flush=True)
 assert max(abs(Etot-E0))/scale<.01
 assert max(abs(out-flux))/scale<.005
 return np.array([np.sqrt(np.mean(y[-n//5:,2]**2))/delta,*out/scale])
for a in [1.,1.5]:
 for kind in ['S','C']:
  for delta in [.001,.5]:
   old=run(25,.05,a,kind,delta);new=run(25,.025,a,kind,delta);print('refinement',np.round(new-old,9).tolist(),flush=True)
for kind in ['S','C']:run(33,.025,1.5,kind,.5)
print('ALL ASSERTIONS PASSED')
