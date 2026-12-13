"""Bare DEC transverse eigenmode, massive scalar loop and massless cut.
Formal order e^2, g=0; no physical fermion identification."""
from link_response import *
from numpy.polynomial.legendre import leggauss
U=np.zeros((11,3));U[1,0]=1
for i,d in enumerate(phys[3:],3):U[i,1+(d[1]>0)]=d[2]
def root(p):
 def H(E):return bare(np.array([1j*E,p,0,0]))
 E=brentq(lambda E:np.linalg.det(U.T@H(E)@U).real,.5*p,1.5*p,xtol=1e-14)
 _,_,vh=np.linalg.svd(U.T@H(E)@U);a=vh[-1].conj();a=U@(a/a[0]);der=a@((H(E+1e-5)-H(E-1e-5))/(2e-5))@a
 assert abs(der.imag)<1e-8 and der.real<0
 return E,a,der.real
def spatial(m,k):
 A=m+2+1.5*np.sum(1-np.cos(k),axis=-1);B=2*np.prod(np.cos(k/2),axis=-1);D=np.sqrt((A-B)*(A+B));r=B/(A+D)
 return A,B,D,r
def bubble(m,k,p,theta,a):
 shift=np.array([p/2,0,0]);_,_,D1,r1=spatial(m,k-shift);_,_,D2,r2=spatial(m,k+shift)
 u=r1*r2;z=np.exp(-1j*theta);den1=1-u*z;den2=1-u/z
 S={0:(1/den1+1/den2-1)/(D1*D2)}
 for l in (1,2):
  for sign in (-1,1):
   zz=z**sign;num=r2**l*zz**(l/2)/(1-u*zz)+r1**l*zz**(-l/2)/(1-u/zz)
   for j in range(1,l):num+=r1**j*r2**(l-j)*zz**(l/2-j)
   S[sign*l]=num/(D1*D2)
 phase=k@phys[:,1:].T; c0=np.sin(phase[:,:3])@(2*weights[:3]*a[:3]);cp=np.exp(1j*phase[:,3:])@(weights[3:]*a[3:]/1j);cm=-np.exp(-1j*phase[:,3:])@(weights[3:]*a[3:]/1j)
 val=c0*c0*S[0]+2*cp*cm*S[0]+cp*cp*S[2]+cm*cm*S[-2]+2*c0*(cp*S[1]+cm*S[-1])
 return val
def contact(m,k,a):
 _,_,D,r=spatial(m,k);phase=k@phys[:,1:].T
 return ((np.cos(phase[:,:3])@(2*weights[:3]*a[:3]**2))+(np.cos(phase[:,3:])@(2*weights[3:]*a[3:]**2))*r)/D
for theta in (.31, .7j):
 k=np.array([[.23,-.48,.37]]);p=.4;a=phys[:,2].astype(complex);tt=2*np.pi*np.arange(8192)/8192;K=np.c_[tt,np.repeat(k,len(tt),axis=0)];sh=np.array([theta/2,p/2,0,0]);V=np.sin(K@phys.T)@(2*weights*a)
 def Q(x):return 2*(1-np.cos(x@phys.T))@weights
 direct=np.mean(V*V/((2+Q(K-sh))*(2+Q(K+sh))));exact=bubble(2,k,p,theta,a)[0]
 print('time convolution crosscheck',theta,exact,direct,abs(exact-direct));assert abs(exact-direct)<1e-12
for N in (8,16,32,64,96):
 p=2*np.pi/N;E,a,der=root(p);v=2*np.pi*(np.arange(N)+.5)/N-np.pi;G=0j;null_eps=0j
 for x in v:
  k=np.stack(np.broadcast_arrays(x,v[:,None],v[None,:]),axis=-1).reshape(-1,3);mid=k+np.array([p/2,0,0])
  for m,ww in zip(mass,wt):
   if m:G+=ww*np.sum(contact(m,k,a)-bubble(m,mid,p,1j*E,a))
 G/=N**3;shift=-G/der
 print('gapped on-shell',N,'bare E',E,'kernel',G,'deltaE/e²',shift,'delta slope squared',2*E*shift.real/p**2,flush=True)
 assert abs(G.imag)<1e-9
def cut(p,n):
 E,a,der=root(p);sx=np.array([p/2,0,0])
 def energy(k):return eval_band(0,k)[3]
 def axis(x):return float(energy(np.array([x-p/2,0,0]))+energy(np.array([x+p/2,0,0]))-E)
 assert axis(0)>0 and axis(p/2)<0 and axis(p)>0
 xa=brentq(axis,0,p/2,xtol=1e-15);xb=brentq(axis,p/2,p,xtol=1e-15)
 g,wg=leggauss(n);xx=xa+(g+1)*(xb-xa)/2;ph=(g+1)*np.pi;X,P=np.meshgrid(xx,ph,indexing='ij');X=X.ravel();P=P.ravel();W=(wg[:,None]*wg[None,:]).ravel()*(xb-xa)/2*np.pi
 C=np.cos(P);S=np.sin(P)
 def k(r):return np.stack([X,r*C,r*S],axis=-1)
 lo=np.zeros_like(X);hi=np.full_like(X,p)
 for _ in range(60):
  r=(lo+hi)/2;mid=k(r);below=energy(mid-sx)+energy(mid+sx)<E;lo=np.where(below,r,lo);hi=np.where(below,hi,r)
 r=(lo+hi)/2;mid=k(r);k1=mid-sx;k2=mid+sx;A1,B1,D1,E1,r1=eval_band(0,k1);A2,B2,D2,E2,r2=eval_band(0,k2)
 def radial(A,D,k):return np.sum((1.5*np.sin(k[:,1:])+.5*A[:,None]*np.tan(k[:,1:]/2))*np.stack([C,S],axis=1),axis=1)/D
 J=radial(A1,D1,k1)+radial(A2,D2,k2);kt=-.5j*(E1-E2);K=np.c_[kt,mid];V=np.sin(K@phys.T)@(2*weights*a)
 assert np.max(abs(V.imag))<1e-10 and J.min()>0
 rho=2*np.sum(W*r*V.real**2/(D1*D2*J))/(2*np.pi)**3
 width=2*np.pi*55*rho/(-der)
 return width,xa,xb,r.max(),np.max(abs(E1+E2-E))
for N in (8,16,32,64,128):
 p=2*np.pi/N
 for n in (16,32,64):
  wi,xa,xb,rmax,err=cut(p,n)
  print('massless pair cut',N,n,'width/e²',wi,'width/p³',wi/p**3,'x interval/p',xa/p,xb/p,'transverse max/p²',rmax/p**2,'root error',err,flush=True)
