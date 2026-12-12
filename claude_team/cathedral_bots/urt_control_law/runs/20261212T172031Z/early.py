import sys
from control import *
M=effects(True);s=setup(4,M);z=s[0];x=z[:,vi]@R.T;f=x*x;h=f@U
G=calc(s,M)[1][0];z2=-G/2;x2=z2[:,vi]@R.T;h2=(2*x*x2)@U
h0=h[0];a4=(h2[0]-(H+1+2*r*r)*h0/2)/12
raw2=np.imag(np.conj(h0@U.T)*f[0]);projected2=np.imag(np.conj(h0@U.T)*(h0@U.T))
print('raw leading face coefficients',raw2,'norm',np.linalg.norm(raw2),'sum',sum(raw2),'projected',np.linalg.norm(projected2))
for dr in [False,True]:
 M=effects(dr);det8=np.imag(np.einsum('fi,fi->f',np.conj(M@h0),M@a4))/20
 print('detector Taylor t^8',dr,det8,'norm',np.linalg.norm(det8))
 for t in [.4,.2,.1,.05]:
  s=setup(4,M);dt=t/100
  for k in range(100):step(s,M,dt)
  _,_,_,jf,jd=calc(s,M)
  print(t,'face coefficient error',np.linalg.norm(jf[0]/t**2-raw2),'det coefficient error',np.linalg.norm(jd[0]/t**8-det8),'det coeff norm',np.linalg.norm(jd[0]/t**8))
import sympy as sp
p=(1+sp.sqrt(5))/2
coords=[(0,a,b*p) for a,b in product((-1,1),repeat=2)]+[(a,b*p,0) for a,b in product((-1,1),repeat=2)]+[(a*p,0,b) for a,b in product((-1,1),repeat=2)]
unit=sp.Matrix(coords)/sp.sqrt(1+p*p)
v1=unit[:,0]/2
v2=sp.Matrix([(unit[i,0]**2-unit[i,1]**2) for i in range(12)])/sp.sqrt(sp.Rational(16,5))
CC=sp.Matrix(C.astype(int));PP=sp.eye(20)-CC*(CC.T*CC).inv()*CC.T
X=CC*(v2+sp.I*v1)/sp.sqrt(2);FF=X.applyfunc(lambda a:sp.simplify(sp.expand_complex(a*a)));HH=PP*FF
j=sp.Matrix([sp.simplify(sp.im(sp.conjugate(HH[i])*FF[i])) for i in range(20)])
print('symbolic j',list(j));print('symbolic squared norm',sp.simplify((j.T*j)[0]),'sum',sp.simplify(sum(j)))
assert np.max(abs(np.array(j.evalf(),float).ravel()-raw2))<1e-12
fp=np.argmin(np.linalg.norm(np.array([points[a].mean(axis=0) for a in faces])[:,None]+np.array([points[a].mean(axis=0) for a in faces])[None,:],axis=2),axis=1)
assert all(sp.simplify(j[i]+j[int(fp[i])])==0 for i in range(20))
