from orientation import *
import sympy as s
from scipy.linalg import null_space
q=s.sqrt(5);j=s.sqrt(3)*s.I
a=(23+11*q-(q+1)*j)/(2*(-3*q-6+(2+q)*j)); b=2*(6+3*q+j)/((q+3)*(1+j))
F=s.QQ.algebraic_field(q,j); aa=F.from_sympy(a); bb=F.from_sympy(b); ac=F.from_sympy(s.conjugate(a));bc=F.from_sympy(s.conjugate(b));k2=F.to_sympy(F(2)/(aa*ac)); H=F.to_sympy(F.from_sympy((48*q+112)/(6*q+18)**2)*(F.one-bb/aa)*(F.one-bc/ac));c=s.simplify(7*H/32)
assert H>0
print('k norm squared',k2,'H',H,'c',c,flush=True)
pts=g['ico']['points'];w=np.exp(2j*np.pi/3);xx,yy,zz=pts.T
D=xx+w*yy+w*w*zz;O=yy*zz+w*xx*zz+w*w*xx*yy;U=xx*xx+w*yy*yy+w*w*zz*zz
V=I.T@np.stack([y/np.linalg.norm(y) for y in (D,O,U)],axis=1);print('orthogonality',np.linalg.norm(V.conj().T@V-np.eye(3)))
k=complex(s.N(-s.sqrt(2)/a));print('normalized k',k)
assert np.linalg.norm(P3@((R@V@np.array([1,1,k]))**2))<1e-12
assert abs(np.linalg.norm(P5@((R@V@np.array([0,1,k]))**2))**2-float(H))<1e-12
for label,K in [('A',KA),('B',KB)]:
 K3=V.conj().T@K@V; print(label,'K3',K3)
 b0=abs(K3[0,1]); d=K3[0,0].real; amp=(b0/(4*float(c)))**(1/3); coef=.75*b0*amp; print('predicted',amp,coef,flush=True)
 for r in [10,30,100,300,1000]:
  eps=r**(-2/3); phase=-K3[1,0]/b0
  def zfrom(y):
   o=eps*(y[0]+1j*y[1]);u=k*o+eps**2*(y[2]+1j*y[3]); v=np.array([1,o,u]);return V@v/np.linalg.norm(v)
  def fun(y):return (obj(pack(zfrom(y)),K,r)[0]-d/2)/eps
  opt=minimize(fun,[amp*phase.real,amp*phase.imag,0,0],method='BFGS',options={'gtol':1e-8});z=zfrom(opt.x);qv=V.conj().T@z
  print(r,'scaled deficit',-fun(opt.x),'scaled o',abs(qv[1])/eps,'relative null',abs(qv[2]-k*qv[1])/abs(qv[1]),'success',opt.success,flush=True)
print('stable scaled functional check')
nD=float(30+6*s.sqrt(5));nO=float(18+6*s.sqrt(5));aN=complex(s.N(a))/np.sqrt(2);bN=complex(s.N(b))/np.sqrt(2)
C3=2/9*float((7776+3456*s.sqrt(5))/5)/(nD*nO); C5=7/32*float(112+48*s.sqrt(5))/nO**2
for label,K in [('A',KA),('B',KB)]:
 K3=V.conj().T@K@V; d=K3[0,0].real; b0=-K3[0,1].real; ko=K3[1,1].real-d;ke=K3[2,2].real-d; amp=(b0/(4*float(c)))**(1/3)
 for r in [10,30,100,300,1000,10000,1000000]:
  eps=r**(-2/3)
  def stable(y):
   x=y[0]+1j*y[1];t=y[2]+1j*y[3];u=k*x+eps*t;den=1+eps**2*(abs(x)**2+abs(u)**2)
   return (.5*eps*(ko*abs(x)**2+ke*abs(u)**2)-b0*x.real)/den+(C3*abs(aN*t)**2+C5*abs(x*x+bN*x*u)**2)/den**2
  opt=minimize(stable,[amp,0,0,0],method='BFGS',options={'gtol':1e-8}); x=opt.x[0]+1j*opt.x[1];t=opt.x[2]+1j*opt.x[3]
  z=V@np.array([1,eps*x,eps*(k*x+eps*t)]);z/=np.linalg.norm(z)
  if r<=100: assert abs((obj(pack(z),K,r)[0]-d/2)/eps-stable(opt.x))<1e-10
  print(label,r,'deficit',-opt.fun,'scaled amp',abs(x),'scaled residual',abs(t),'gradient norm',np.linalg.norm(opt.jac),flush=True)
