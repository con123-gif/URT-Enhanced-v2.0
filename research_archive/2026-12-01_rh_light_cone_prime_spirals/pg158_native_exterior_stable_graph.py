import numpy as np
from scipy.integrate import solve_bvp,solve_ivp,simpson
from scipy.special import expit
from numpy.linalg import inv,norm

def background(N,lam,R):
 x=np.linspace(-9,np.log(R),1200)
 def fun(x,y):
  f,v,a,b=y;r2=np.exp(2*x);e=np.exp(np.clip(-2*a,-100,100));s=np.sin(f);c=np.cos(f);k=lam*N*N/r2;A=e+k*s*s
  return np.array([v,(e*N*N*s*c+2*e*b*v+2*k*s*s*v-k*s*c*v*v)/A,b,r2*a-e*(v*v+N*N*s*s)])
 def bc(l,r):return np.array([l[1]-N*(l[0]-np.pi),l[3],r[1]+N*r[0],r[2]])
 scale=lam**.25*(N/2)**.5;f=2*np.arctan(np.exp(-N*(x-np.log(scale))));v=-N*np.sin(f);a=.7*expit(-2*(x-np.log(scale)));b=-1.4*expit(2*(x-np.log(scale)))*expit(-2*(x-np.log(scale)))
 sol=solve_bvp(fun,bc,x,np.array([f,v,a,b]),tol=1e-8,max_nodes=30000);assert sol.success
 return lambda r:sol.sol(np.log(r))[:3]

def operator(r,N,lam,w,bg):
 f,v,a=bg(r);e=np.exp(-2*a);s=np.sin(f);c=np.cos(f);k=lam*N*N/r**2
 P=np.diag([e+k*s*s,1.]);Q=np.diag([1/P[0,0],1.]);D=np.array([[2*k*s*c*v,-2*e*v],[0.,0.]])
 K=np.array([[N*N*e*np.cos(2*f)+k*np.cos(2*f)*v*v,-2*e*N*N*s*c],[-2*e*N*N*s*c,r*r+2*e*(v*v+N*N*s*s)]])
 M=np.diag([r*r*e+lam*N*N*s*s,r*r]);I=np.eye(2)
 L=(I-Q)/(2*r)-Q@D/r
 B=(K-w*w*M-I/4-D.T@Q@(D+I/2))/r**2+L/(2*r)
 return np.block([[L,Q],[B,-L.T]])

def modal(w):
 k=np.sqrt(1-w*w)
 return np.array([[1,1,0,0],[0,0,1,1],[1j*w,-1j*w,0,0],[0,0,-k,k]],complex),np.array([1j*w,-1j*w,-k,k])

def run():
 rng=np.random.default_rng(158);Rmax=160.;cases=[]
 for N in (1,2,3):cases.append(('native',N,1.,background(N,1.,Rmax)))
 for N in (1,2,3):
  F=float(rng.uniform(.3,2));phase=float(rng.uniform(0,2*np.pi));lam=float(rng.uniform(.5,1.5))
  cases.append(('power',N,1.,lambda r,N=N,F=F:np.array([F*r**(-N),-N*F*r**(-N),F*r**(-2*N-2)])))
  cases.append(('random',N,lam,lambda r,N=N,F=F,phase=phase:np.array([F*r**(-N)*(1+.1*np.sin(np.log(r)+phase)),F*r**(-N)*(-N*(1+.1*np.sin(np.log(r)+phase))+.1*np.cos(np.log(r)+phase)),F*r**(-2*N-2)])))
 cases.append(('vacuum',1,1.,lambda r:np.zeros(3)))
 count=0;maxref=0.;maxratio=0.;maxopen=0.;maxdelta=0.;maxham=0.;maxid=0.
 for name,N,lam,bg in cases:
  for w in (.3,.6,.85):
   S,diag=modal(w);Si=inv(S);base=np.diag(diag);J=np.block([[np.zeros((2,2)),np.eye(2)],[-np.eye(2),np.zeros((2,2))]])
   def E(r):return Si@operator(r,N,lam,w,bg)@S-base
   for R in (32.,64.):
    grid=np.linspace(R,Rmax,801);delta=simpson([norm(E(r),np.inf) for r in grid],x=grid)
    k=np.sqrt(1-w*w);z0=np.array([0,1,0,-k]);vals=[]
    for method in ('DOP853','RK45'):
     sol=solve_ivp(lambda r,z:operator(r,N,lam,w,bg)@z+k*z,(Rmax,R),z0,method=method,rtol=2e-10,atol=2e-12,max_step=1.,dense_output=True);assert sol.success
     z=Si@sol.y[:,-1];z=z/z[2];vals.append(z)
     assert delta<1 and max(abs(z[[0,1,3]]))<=delta/(1-delta)+1e-8
     raw=Si@sol.sol(grid);amp=(Si@sol.y[:,-1])[2];actual=raw/amp*np.exp(-k*(grid-R));free=np.zeros_like(actual);free[2]=np.exp(-k*(grid-R));err=np.max(abs(actual-free));ratio=err/(delta/(1-delta));maxratio=max(maxratio,ratio)
     assert ratio<=1+1e-7;count+=1
    maxref=max(maxref,np.max(abs(vals[0]-vals[1])));maxopen=max(maxopen,max(abs(vals[0][[0,1]])));maxdelta=max(maxdelta,delta)
    mat=operator(R,N,lam,w,bg);maxham=max(maxham,norm(mat.T@J+J@mat,np.inf));maxid=max(maxid,norm(mat-S@(base+E(R))@Si,np.inf))
   print(name,N,w,'delta',delta,'open',max(abs(vals[0][[0,1]])),flush=True)
 print('SUMMARY',count,maxdelta,maxratio,maxref,maxopen,maxham,maxid);assert maxref<1e-7 and maxham<1e-12 and maxid<1e-12
if __name__=='__main__':run()
