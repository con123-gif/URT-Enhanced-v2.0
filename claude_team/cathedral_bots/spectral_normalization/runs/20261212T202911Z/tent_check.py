"""Independent distributional tent derivative vs moving null weight."""
import numpy as np, scipy.linalg as la
from scipy.integrate import quad_vec
from previous import graph
from shapes import line_mom
from numpy.polynomial.legendre import leggauss

def verify(nx,nt,aseed,sseed):
 t,h,w,X,R,O,H,B=graph(nx,nt);xs=np.load(f'shapes_{nx}_{nt}_{sseed}.npy');P=np.load(f'active_{nx}_{nt}_{aseed}.npz')['Ps'].mean(0);M=X.T@P@X+np.trace(O.T@P@O)/92*np.eye(X.shape[1]);v=w[1]*X[1];n=la.norm(v);e=v/n;B0=R@e;mask=abs(B0)>1e-10;b=B0[mask];sub=xs[np.linspace(0,len(xs)-1,50,dtype=int)];p64=line_mom(R,sub,v,*leggauss(64));errs=[];fd=[];rbs=[];total=[]
 for k,x in enumerate(sub):
  a0=x@e;u=x-a0*e;q=u@u;c=(R@u)[mask];left=np.minimum((-1-c)/b,(1-c)/b).max();right=np.maximum((-1-c)/b,(1-c)/b).min();knots=np.unique(np.r_[left,np.clip(-c/b,left,right),right]);knots=np.array([a for j,a in enumerate(knots) if j==0 or a-knots[j-1]>1e-13]);A=u@M@u;D=u@M@e;C=e@M@e
  def f(a):return np.exp(-47*np.log1p(a*a/q))
  def z(a):return A+2*a*D+a*a*C
  def tent(a):return np.maximum(0,1-abs(c+b*a))
  def diff(a,s):
   l=tent(a);return sum(s[i]*np.prod(np.delete(l,i)) for i in range(len(b)))
  def second(a,s):
   l=tent(a);return sum(2*s[i]*s[j]*np.prod(np.delete(l,[i,j])) for i in range(len(b)) for j in range(i))
  Z0=0.;I=np.zeros(4);T2=np.zeros(2);dprev=0.
  for l,r in zip(knots[:-1],knots[1:]):
   s=-b*np.sign(c+b*(l+r)/2);jump=diff(l,s)-dprev;T2+=jump*f(l)*np.array([1,z(l)]);dprev=diff(r,s)
   def integrand(a):
    Q=q+a*a;j=-94*n*a/Q;rr=n*n*(-94/Q+9024*a*a/Q**2);wt=f(a)*np.prod(tent(a));Z=z(a);z1=2*n*(D+C*a)
    return np.array([wt,wt*rr,wt*Z,wt*(2*n*n*C+2*z1*j+Z*rr),second(a,s)*f(a),second(a,s)*f(a)*Z])
   r0=quad_vec(integrand,l,r,epsabs=1e-11,epsrel=1e-10)[0];I+=r0[:4];T2+=r0[4:]
  T2-=dprev*f(knots[-1])*np.array([1,z(knots[-1])]);T2*=n*n/I[0];direct=I[[1,3]]/I[0];errs.append(T2-direct)
  p=p64[k];ez=A+2*D*p[0]+C*p[1];ezr=A*p[4]+2*D*p[5]+C*p[6];cross=-94*n*n*(D*p[2]+C*p[3]);rb=np.array([p[4],2*n*n*C+4*cross+ezr]);rbs.append(rb-direct);total.append([I[2]/I[0],*direct])
 print('V',nx*nt,'50 independent adaptive quadratures: max abs tent-vs-moving',np.max(np.abs(errs),axis=0),'max abs RB-vs-moving',np.max(np.abs(rbs),axis=0));print('relative max',np.max(np.abs(errs),axis=0)/np.maximum(1,np.max(abs(np.array(total)[:,1:]),axis=0)));assert np.max(np.abs(errs))<1e-5
if __name__=='__main__':verify(3,4,121241,121243);verify(4,4,121242,121244)
