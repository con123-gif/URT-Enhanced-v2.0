"""Conditional canonical neutral two-charge completion; no target/experimental data."""
import numpy as np, hashlib, sys
from pathlib import Path
from scipy.linalg import eigh
from scipy.integrate import solve_ivp
from scipy.optimize import root
raw=Path(sys.argv[1]).read_bytes(); assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
ns={};exec('\n'.join(l for l in raw.decode().split('# All 4096 codewords')[0].splitlines() if not l.startswith(('Delta=','eta='))),ns)
P3,P5,U,H=map(ns.get,['P3','P5','Uh','Hbits']); R=ns['C']@ns['Plinear']; pts=ns['points']; faces=ns['faces'];r=ns['r'];th=ns['theta'];N=ns['N']
W=np.zeros((20,20));cen=np.array([pts[f].sum(axis=0) for f in faces])
for i in range(20):
 for j in range(i+1,20):
  common=set(faces[i])&set(faces[j])
  if len(common)==1: W[i,j]=np.sign(pts[next(iter(common))]@np.cross(cen[i],cen[j])); W[j,i]=-W[i,j]
J=W/np.sqrt(15); C2=(15*np.eye(64)-H)*(U@J@U.T); assert np.linalg.norm(C2@U-U@J/2)<1e-12
F=np.column_stack([eigh(P3)[1][:,-4:],eigh(P5)[1][:,-4:]]);O=F.T@(1j*J/2)@F
D=ns['D'];idx=[i for g in ns['geom'].values() for i in range(g['offset'],g['offset']+g['V'])];k,V=eigh((D@D+ns['Cbridge'])[np.ix_(idx,idx)]);V=V[:,1:];K=np.diag(k[1:]);R=R@V;I49=np.eye(49);I8=np.eye(8);Hh=np.diag([18]*4+[16]*4)
G0=np.flatnonzero(abs(np.diag(K)-2)<1e-8);assert len(G0)==5
m=9;c=lambda k,q:2*r*r*(1-np.cos(2*np.pi*k/N-q*th));mu=np.sqrt(2+c(m,1));Kc=K+c(m,1)*I49;Dc=Hh+c(2*m,2)*I8
pack=lambda u:np.r_[u.real,u.imag];unpack=lambda x:x[:57]+1j*x[57:]

def valgrad(x,Q):
 u=unpack(x);z,y=u[:49],u[49:];t=R@z;h=F.T@(t*t);B=2*F.T@(t[:,None]*R);I=np.vdot(z,z).real+4*np.vdot(y,y).real;om=Q/I
 E=.5*np.vdot(z,Kc@z).real+.5*np.vdot(y,Dc@y).real-np.vdot(y,h).real+.25*np.vdot(h,h).real+Q*Q/(2*I)
 G=np.r_[Kc@z+B.conj().T@(.5*h-y)-om**2*z,Dc@y-h-4*om**2*y];return E,pack(G)

def hess(x,Q):
 u=unpack(x);z,y=u[:49],u[49:];h=F.T@(R@z)**2;B=2*F.T@((R@z)[:,None]*R);I=np.vdot(z,z).real+4*np.vdot(y,y).real;om=Q/I
 C=np.zeros((57,57),complex);C[:49,:49]=2*R.T@((F@(.5*h-y))[:,None]*R)
 def block(l):
  X=K+(c(m+l,1)-om**2)*I49;A=Hh+(c(2*m+l,2)-4*om**2)*I8
  return np.block([[X+B.conj().T@B/2,-B.conj().T],[-B,A]])
 A=block(0);w=pack(np.r_[z,4*y]);L=np.block([[(A+C).real,-(A-C).imag],[(A+C).imag,(A-C).real]])+4*om**2/I*np.outer(w,w)
 e0=np.linalg.eigvalsh(L); e1=min(np.linalg.eigvalsh(np.block([[block(l),C],[C.conj(),block(-l).conj()]]))[0] for l in range(1,13))
 return L,e0,e1,om

def refine(x,Q):
 u=unpack(x);t=pack(1j*np.r_[u[:49],2*u[49:]]);t/=np.linalg.norm(t)
 rt=root(lambda y:valgrad(y,Q)[1]+t*(t@(y-x)),x,tol=1e-11);res=np.linalg.norm(valgrad(rt.x,Q)[1]);assert res<1e-9,res
 return rt.x

def obs(x):
 u=unpack(x);y=u[49:];n=np.vdot(y,y).real
 return np.sqrt(n),np.vdot(y[4:],y[4:]).real/n,np.vdot(y,O@y).real/n
rng=np.random.default_rng(712); Q=mu;bright=[]
for it in range(12):
 z=np.zeros(49,complex);z[G0]=rng.normal(size=5)+1j*rng.normal(size=5);z/=np.linalg.norm(z);y=.02*(rng.normal(size=8)+1j*rng.normal(size=8));x=pack(np.r_[z,y]);
 sol=solve_ivp(lambda t,x:-valgrad(x,Q)[1],(0,1000),x,rtol=2e-7,atol=1e-9);assert sol.success
 x=refine(sol.y[:,-1],Q);hn,p,j=obs(x);print('start',it,'excess',valgrad(x,Q)[0]-mu*Q,'hidden,p5,j',hn,p,j,flush=True)
 if hn>1e-5 and abs(j)>.005:bright.append(x);break
assert bright,'no bright seed';x=bright[0]
# Charge continuation away from unit ground norm. No target comparison.
records=[]
for direction in [-1,1]:
 xx=x.copy()
 for power in np.linspace(0,direction*2,9):
  q=mu*2**power;xx=refine(xx,q)
  L,e0,e1,om=hess(xx,q);hn,p,j=obs(xx);records.append((q,xx.copy(),om));print('branch',power,'Q',q,'hidden,p5,j',hn,p,j,'gap',e0[1],e1,'res',np.linalg.norm(valgrad(xx,q)[1]),flush=True)
  if power==0:
   d=rng.normal(size=114);d/=np.linalg.norm(d);eps=1e-5;assert np.linalg.norm((valgrad(xx+eps*d,q)[1]-valgrad(xx-eps*d,q)[1])/(2*eps)-L@d)<1e-8
# Neutral extension: two independent charge-conjugate copies, same conserved positive global Q each.
# Two preparations: same internal chirality, opposite internal chirality. Fixed holonomy.
q=mu;xx=x;u=unpack(xx);z,y=u[:49],u[49:];L,e0,e1,om=hess(xx,q);assert e0[1]>0 and e1>0
for conjugate in [False,True]:
  zm,ym=(z.conj(),y.conj()) if conjugate else (z,y)
  clock=np.arange(N);zp=np.exp(2j*np.pi*m*clock/N)[:,None]*z;yp=np.exp(4j*np.pi*m*clock/N)[:,None]*y
  zn=np.exp(-2j*np.pi*m*clock/N)[:,None]*zm;yn=np.exp(-4j*np.pi*m*clock/N)[:,None]*ym
  density=om*(np.sum(abs(zp)**2,axis=1)+4*np.sum(abs(yp)**2,axis=1)-np.sum(abs(zn)**2,axis=1)-4*np.sum(abs(yn)**2,axis=1));assert np.max(abs(density))<1e-12
  # derivative of spatial link energy per link in unscaled sum convention
  def link(a,b,s):return -r*r*np.real(np.sum(np.conj(np.roll(a,-1,axis=0))*1j*s*np.exp(1j*s*th)*a,axis=1)+np.sum(np.conj(np.roll(b,-1,axis=0))*2j*s*np.exp(2j*s*th)*b,axis=1))
  links=link(zp,yp,1)+link(zn,yn,-1);assert np.ptp(links)<1e-12
  Yp=yp@F.T@U.T;Yn=yn@F.T@U.T;leak=max(np.linalg.norm(Yp-Yp@U@U.T),np.linalg.norm(Yn-Yn@U@U.T));assert leak<1e-12
  j0=np.vdot(yp,yp@O.T).real+np.vdot(yn,yn@O.T).real;n=np.vdot(yp,yp).real+np.vdot(yn,yn).real
  print('neutral',conjugate,'charge max',np.max(abs(density)),'link variation',np.ptp(links),'holonomy derivative',np.mean(links),'signed sum',j0/n,'leak',leak,flush=True)
# Distinct repair: remove fixed holonomy, let it relax to winding-compatible flat connection.
# At fixed configurations each clock cost is nonnegative and uniquely minimized (mod 2pi) at theta=2pi*m/N for z!=0.
# Continue root at that angle. This is a control, not a substitute for the native golden holonomy.
th0=th;th=2*np.pi*m/N;Kc=K+c(m,1)*I49;Dc=Hh+c(2*m,2)*I8
xf=refine(x,q);hn,p,j=obs(xf);Lf,ef,eg,omf=hess(xf,q);uf=unpack(xf);zf,yf=uf[:49],uf[49:]; curvature=2*r*r*(np.vdot(zf,zf).real+4*np.vdot(yf,yf).real)
assert ef[1]>0 and eg>0 and curvature>0
print('free holonomy flat control','theta',th,'hidden,p5,j',hn,p,j,'gap',ef[1],eg,'res',np.linalg.norm(valgrad(xf,q)[1]),'neutral holonomy curvature',curvature,flush=True)
print('ALL ASSERTIONS PASSED')
