import sys,subprocess
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import solve_ivp
from scipy.special import roots_legendre
src=sys.argv[1]
assert subprocess.check_output(['git','hash-object',src],text=True).strip()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
s=open(src).read().split('# The same 64 histories')[0]
s='\n'.join(l for l in s.splitlines() if not l.startswith(('Delta=','eta=')))
d={};exec(compile(s,src,'exec'),d)
N=d['N'];r=d['r'];pi=np.pi
# Actual exact source-dark face, edge and history complement; vertex dark space must be K-invariant.
K=d['Cbridge'].copy(); vi=[]; ei=[]; fi=[]
for name in d['names']:
 g=d['geom'][name];o=g['offset'];v,e,f=g['V'],g['E'],g['F'];a,b,c=np.arange(o,o+v),np.arange(o+v,o+v+e),np.arange(o+v+e,o+v+e+f)
 vi.extend(a);ei.extend(b);fi.extend(c)
 for idx,M in [(a,g['b1']@g['b1'].T),(b,g['b2']@g['b2'].T),(c,g['b2'].T@g['b2'])]: K[np.ix_(idx,idx)]+=M
V=K[np.ix_(vi,vi)]; F=K[np.ix_(fi,fi)]; E=K[np.ix_(ei,ei)]
# Krylov closure of the eight vertex source directions, its orthogonal complement is exactly dynamically dark.
B=d['Plinear'].T
for k in range(50):
 u,sv,_=np.linalg.svd(np.column_stack([B,V@B]),full_matrices=False);C=u[:,sv>1e-9]
 if C.shape[1]==B.shape[1]:break
 B=C
u,sv,_=np.linalg.svd(B,full_matrices=True); U=u[:,B.shape[1]:]
assert np.linalg.norm(d['Plinear']@U)<1e-10
assert np.linalg.norm(B.T@V@U)<1e-10
h=d['Uh'];P=d['Ph']; w,X=eigh(h@h.T); Y=X[:,w<.5]
assert np.linalg.norm(h.T@Y)<1e-10
assert np.linalg.norm(h.T@d['Hbits']@Y)<1e-10
lam1=np.concatenate([eigh(E,eigvals_only=True),eigh(F,eigvals_only=True),eigh(U.T@V@U,eigvals_only=True)])
lam2=eigh(Y.T@d['Hbits']@Y,eigvals_only=True)
for lam in (lam1,lam2):
 assert min(lam)>-1e-9;lam[abs(lam)<1e-9]=0
print('active vertex dimension',B.shape[1],'dark q1,q2',len(lam1),len(lam2),'flat',sum(lam1==0),sum(lam2==0))
# Hidden face icosahedral block: embedding into full face space.
ico=d['geom']['icosahedron']; f0=sum(d['geom'][n]['F'] for n in d['names'][:-1]);
for j in (3,5):
 p=np.zeros_like(F); p[f0:f0+20,f0:f0+20]=d['P'+str(j)]
 # orientation convention original faces? P_s based on unsigned adjacency; outward faces in native build.
 print('face projector',j,'residual',np.linalg.norm(F@p-j*p))
 assert np.linalg.norm(F@p-j*p)<1e-9

def modes(lam,q,flux):
 t=(2*pi*np.arange(N)-q*flux)/N
 w=np.sqrt(lam[:,None]+2*r*r*(1-np.cos(t)))
 # d(w^2)/dPhi and second derivative
 f=-2*r*r*q/N*np.sin(t); g=2*r*r*(q/N)**2*np.cos(t)
 return w,f/(2*w),g/(2*w)-f*f/(4*w**3),g/(2*w)

def metrics(flux,nu):
 energy=curvature=dia=chi=inertia=metric=0.
 for lam,q in [(lam1,1),(lam2,2)]:
  w,wp,wpp,dd=modes(lam,q,flux);gap=2*w
  energy+=w.sum();curvature+=wpp.sum();dia+=np.broadcast_to(dd,w.shape).sum();chi+=(2*gap*wp**2/(gap**2+nu**2)).sum();inertia+=(2*wp**2/(gap*(gap**2+nu**2))).sum();metric+=(wp**2/(4*w*w)).sum()
 return np.array([energy,curvature,dia,chi,inertia,metric])
def gapped(flux):
    energy=curv=M=minimum=0.
    minimum=np.inf
    for lam,q in [(lam1,1),(lam2,2)]:
        idx=np.ones((len(lam),N),bool);idx[lam==0,0]=False
        # manually avoid division by zero for omitted modes
        t=(2*pi*np.arange(N)-q*flux)/N
        a=lam[:,None]+4*r*r*np.sin(t/2)**2;a[~idx]=1.
        w=np.sqrt(a);f=-2*r*r*q/N*np.sin(t);g=2*r*r*(q/N)**2*np.cos(t)
        wp=f/(2*w);wpp=g/(2*w)-f*f/(4*w**3)
        energy+=w[idx].sum();curv+=wpp[idx].sum();M+=(wp**2/(4*w**3))[idx].sum();minimum=min(minimum,w[idx].min())
    return energy,curv,M,minimum
print('gapped origin E, curvature, inertia, minimum w',gapped(0))
from scipy.sparse import diags,kron,eye,coo_matrix
from scipy.sparse.linalg import eigsh,splu,cg
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import minimize

def group(lam):
 a=[]
 for v in sorted(lam):
  if a and abs(v-a[-1][0])<1e-8:a[-1][1]+=1
  else:a.append([v,1])
 return a

def influence(path,dt,wind):
 n=len(path);total=0.;ix=np.arange(N)
 for lam,q in [(lam1,1),(lam2,2)]:
  for v,m in group(lam):
   ang=(2*pi*ix[None,:]-q*np.array(path)[:,None])/N
   w=np.sqrt(v+4*r*r*np.sin(ang/2)**2);z=w*dt
   a=np.full_like(w,1/dt);b=a.copy();mask=z>1e-7
   a[mask]=w[mask]/np.tanh(z[mask]);b[mask]=w[mask]/np.sinh(z[mask])
   rows=[];cols=[];data=[]
   for t in range(n):
    i=t*N+ix;j=(t+1)*N+ix if t<n-1 else (ix-q*wind)%N
    rows.extend([i,j,i,j]);cols.extend([i,j,j,i]);data.extend([a[t],a[t],-b[t],-b[t]])
   Q=coo_matrix((np.concatenate(data),(np.concatenate(rows),np.concatenate(cols))),shape=(n*N,n*N)).tocsc()
   lu=splu(Q);ld=np.log(abs(lu.U.diagonal())).sum()
   total+=m*(ld-np.log(b).sum())
 return total
for n in [3,6]:
 dt=.4;f=.71
 exact=sum(np.sum(2*np.log(2*np.sinh(n*dt*modes(lam,q,f)[0]/2))) for lam,q in [(lam1,1),(lam2,2)])
 got=influence([f]*n,dt,0)
 print('constant trace',n,got,exact,got-exact);assert abs(got-exact)<1e-7
for n in [8,16,32,64]:
 dt=8/n;t=(np.arange(n)+.5)/n
 for wind in [0,1]:
  path=.71+(2*pi*t if wind else .5*np.sin(2*pi*t))
  val=influence(path,dt,wind);shift=influence(path+2*pi,dt,wind)
  assert abs(val-shift)<1e-6,(val,shift)
  baseline=influence([.71]*n,dt,0)
  print('path',n,'wind',wind,'action difference',val-baseline,'gauge residual',val-shift)
E0,C0,M0,gap0=gapped(0)
def radial(k,d,a):
 n=np.arange(k);off=np.sqrt((n[:-1]+1)*(n[:-1]+d/2))/a
 R=diags([off,(2*n+d/2)/a,off],[-1,0,1],format='csr')
 T=diags(a*(2*n+d/2),format='csr')-a*a*R/2
 return R,T
for n,k in [(101,3),(151,5),(201,7)]:
 L=2*pi/3;x=np.linspace(-L,L,n+2)[1:-1];dx=x[1]-x[0];U=np.array([gapped(t)[0]-E0 for t in x]);w1=4*r*r*np.sin(x/(2*N))**2;w2=4*r*r*np.sin(x/N)**2
 off=np.full(n-1,-1/(2*M0*dx**2));kin=1/(M0*dx**2)
 def product(loga):
  a,b=np.exp(loga);ev,v=eigh_tridiagonal(kin+U+47*w1/(2*a)+2*w2/(2*b),off,select='i',select_range=(0,0));p=v[:,0]**2
  return ev[0]+(47*a+2*b)/2,np.array([47/2*(a-p@w1/a),b-p@w2/b])
 opt=minimize(product,np.log([.017,.034]),jac=True,method='BFGS',tol=1e-8);a,b=np.exp(opt.x);Ep=opt.fun
 R1,T1=radial(k,94,a);R2,T2=radial(k,4,b);I=eye(k,format='csr');J=eye(k*k,format='csr');R1=kron(R1,I,format='csr');R2=kron(I,R2,format='csr');T=kron(T1,I,format='csr')+kron(I,T2,format='csr')
 H=kron(diags([off,kin+U,off],[-1,0,1],format='csr'),J,format='csr')+kron(eye(n,format='csr'),T,format='csr')+kron(diags(w1/2),R1,format='csr')+kron(diags(w2/2),R2,format='csr')
 E,V=eigsh(H,k=1,which='SA',tol=1e-10,v0=np.ones(H.shape[0]));v=V[:,0];v/=np.linalg.norm(v);A=v.reshape(n,k*k);p=np.sum(A*A,axis=1);res=np.linalg.norm(H@v-E[0]*v)
 assert E[0]<=Ep+1e-8 and res<1e-6
 O=(np.sin(x)[:,None]*A).ravel();O-=v*(v@O)
 vals=[]
 for shift in [1e-6,1e-7]:
  sol,info=cg(H-(E[0]-shift)*eye(H.shape[0],format='csr'),O,rtol=1e-9,maxiter=5000)
  assert info==0;vals.append(2*O@sol)
 assert abs(vals[0]-vals[1])<1e-5
 face=[]
 for j in [3,5]:
  om=np.sqrt(j+4*r*r*np.sin((2*pi*np.arange(N)[None,:]-x[:,None])/(2*N))**2);face.append(4*p@(1/om).sum(axis=1))
 def covariance(R):
  pr=np.sum(A*(A@R),axis=1);return pr.sum(),pr@x**2-pr.sum()*(p@x**2)
 c1=covariance(R1);c2=covariance(R2);purity=np.sum((A.T@A)**2)
 print('joint',n,k,'Ep',Ep,'E',E[0],'rms',np.sqrt(p@x**2),'loop',p@np.cos(x),'sus',vals[-1],'face P5',face[1]/sum(face),'cov',c1,c2,'purity',purity,'res',res)
print('all checks passed')
# Nonzero-Matsubara susceptibility from the exact finite-temperature determinant.
# The force includes a contact and a connected contribution. At nonzero nu,
# diagonal number fluctuations have zero Fourier coefficient.
beta=8.;f=.71;nu=2*pi/beta
analytic=0.;contact=0.;connected=0.
for lam,q in [(lam1,1),(lam2,2)]:
 w,wp,wpp,dd=modes(lam,q,f);coth=1/np.tanh(beta*w/2)
 contact+=np.sum(coth*dd)
 connected+=np.sum(coth*4*w*wp**2/(4*w*w+nu*nu))
analytic=contact-connected
print('nonzero thermal Matsubara K',analytic,'contact',contact,'connected',connected)
for n in [16,32,64,128]:
 dt=beta/n;t=(np.arange(n)+.5)/n;p=np.cos(2*pi*t);eps=.01
 base=influence([f]*n,dt,0)
 # action second derivative = beta/2*K for unit-amplitude cosine; piecewise-constant path causes temporal discretization error.
 fd=2*(influence(f+eps*p,dt,0)+influence(f-eps*p,dt,0)-2*base)/(beta*eps*eps)
 print('thermal kernel n',n,'fd',fd,'analytic',analytic,'error',fd-analytic)
assert abs(fd-analytic)<.01*max(1,abs(analytic))
print('thermal response assertion passed')
