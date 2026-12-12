"""Conditional Q161 determinant, theta=A/3. No Delta or target.
OPENBLAS_NUM_THREADS=1 python -u search.py ROOT seed maxiter
"""
import numpy as np,pathlib,sys,time
from itertools import product
from scipy.linalg import eigh,null_space
from scipy.optimize import minimize
from scipy.sparse.linalg import eigsh,LinearOperator
r=355508034923519/10**15; M=790940592107124/10**15
shape=(6,2,2,2);sites=np.array(list(product(*map(range,shape))));V=len(sites);N=4*V
D=np.array([(0,1,0,0),(0,0,1,0),(0,0,0,1)]+[(1,*b) for b in product((0,-1),repeat=3)])
I=np.eye(2);p1=np.array([[0,1],[1,0]]);p2=np.array([[0,-1j],[1j,0]]);p3=np.diag([1,-1]);g=[np.kron(p1,I)]+[np.kron(p2,p) for p in [p1,p2,p3]];g5=np.kron(p3,I);I4=np.eye(4)
F=[g5@(g[a+1]-r*I4)/2 for a in range(3)]+[g5@(g[0]-I4)/16]*8
src=np.repeat(np.arange(V),11);dest=np.array([np.ravel_multi_index((x+d)%shape,shape) for x in sites for d in D]);seam=np.array([-1 if x[0]+d[0]>=shape[0] else 1 for x in sites for d in D]);E=len(src)
rows=4*src[:,None,None]+np.arange(4)[None,:,None]+np.zeros((1,1,4),int);cols=4*dest[:,None,None]+np.arange(4)[None,None,:]+np.zeros((1,4,1),int)
base=np.tile(F,(V,1,1))*seam[:,None,None];diag=np.kron(np.eye(V),g5*(3*r+1-M)).astype(complex)
inc=np.zeros((E,V));inc[np.arange(E),src]=-1;inc[np.arange(E),dest]=1
Q=null_space(inc.T);assert Q.shape==(528,481)
charges=((1,18),(2,18),(3,6));norm=888*V

def native(root):
 p=next(pathlib.Path(root).rglob('Q161_THERMODYNAMIC_PHOTON_NATIVE_CERT.py'));env={'__name__':'__main__','__file__':str(p)};exec(compile(p.read_text().split('k_KMS=float')[0],str(p),'exec'),env)
 m=(np.r_[env['er'],env['el']]/256)**2;m[m<1e-26]=0;assert sum(m==0)==196
 tag,ix=np.unique(np.round(m,12),return_inverse=True);w=np.bincount(ix);a=np.bincount(ix,weights=m)/w
 print('masses',len(m),m.sum(),m.max(),len(a),max(abs(m-a[ix])),flush=True);return m,a,w

def mat(block):
 x=np.zeros((N,N),complex);np.add.at(x,(rows,cols),block);np.add.at(x,(cols,rows),block.conj());return x

def evaluate(theta,m,w,cache=False):
 val=0.;grad=np.zeros(E);caches=[]
 for j,c in charges:
  b=base*np.exp(1j*j*theta[:,None,None]);x=diag+mat(b);l,U=eigh(x,check_finite=False,driver='evd');den=l[:,None]**2+m
  if np.min(den)==0:return np.inf,np.zeros(E),[]
  val-=.5*c*np.sum(np.log(den)@w)/norm
  gl=-c*l*((1/den)@w)/norm;G=(U*gl)@U.conj().T;d=1j*j*b
  grad+=2*np.real(np.sum(G[rows,cols].conj()*d,axis=(1,2)))
  if cache:
   inv=1/den;L=-c*((inv*(w*m))@inv.T-(l[:,None]*inv*w)@(l[:,None]*inv).T)/norm
   contact=2*np.real(np.sum(G[rows,cols].conj()*(-j*j*b),axis=(1,2)))
   caches.append((U,L,d,contact,float(min(abs(l)))))
 return val,grad,caches

def hv(v,cache):
 out=np.zeros(E)
 for U,L,d,contact,_ in cache:
  dx=mat(d*v[:,None,None]);dg=U@(L*(U.conj().T@dx@U))@U.conj().T
  out+=contact*v+2*np.real(np.sum(dg[rows,cols].conj()*d,axis=(1,2)))
 return out

def metrics(th):
 sp=[];tr=[];lookup={(i,tuple(d)):11*i+a for i in range(V) for a,d in enumerate(D)}
 for i,x in enumerate(sites):
  for a,d in enumerate(D[:3]):
   k=dest[11*i+a]
   if i<k:sp.append(th[11*i+a]+th[11*k+a])
  for a,d in enumerate(D[3:],3):
   for k in range(3):
    if d[k+1]!=0:continue
    aa=lookup[(i,tuple(d-D[k]))];ii=dest[aa];tr.append(th[aa]+th[11*ii+k]-th[11*i+a])
 return np.mean(np.cos(sp)),np.mean(np.cos(tr)),np.mean(np.sin(tr)**2)

def run(root,seed,maxiter):
 full,m,w=native(root);start=time.monotonic();rng=np.random.default_rng(abs(seed));th=rng.uniform(-np.pi,np.pi,E)
 for i in range(V):
  for a in range(3):
   k=dest[11*i+a]
   if i<k:th[11*k+a]=rng.choice([-1,1])*np.pi/2-th[11*i+a]
 if seed<0:
  # Uniform majority-relative phase from prior report, plus deterministic all-link perturbation.
  a=np.pi*np.array([0,.75,.75,.75]);b=np.pi*np.r_[np.zeros(3),[0,0,0,1.5,0,1.5,1.5,1.5]]
  th=np.tile((D@a+b)/3,V)+rng.uniform(-.01,.01,E)
 if pathlib.Path(f'candidate_{seed}.npz').exists():th=np.load(f'candidate_{seed}.npz')['theta']
 print('seed',seed,'start',evaluate(th,m,w)[0],metrics(th),flush=True)
 def fun(x):
  y,z,_=evaluate(x,m,w);return y,z
 it=[0]
 def cb(x):
  it[0]+=1
  np.savez(f'candidate_{seed}.npz',theta=x)
  if it[0]%25==0:
   y,z,_=evaluate(x,m,w);print('iter',it[0],y,np.linalg.norm(z),flush=True)
 opt=minimize(fun,th,jac=True,method='L-BFGS-B',callback=cb,options={'maxiter':maxiter,'ftol':1e-14,'gtol':1e-8,'maxcor':30})
 t=opt.x;val,grad,cache=evaluate(t,m,w,True);exact,eg,_=evaluate(t,full,np.ones(len(full)))
 v=rng.normal(size=E);v/=np.linalg.norm(v);h=hv(v,cache);eps=1e-5;fd=(fun(t+eps*v)[1]-fun(t-eps*v)[1])/(2*eps)
 ward1=np.linalg.norm(inc.T@grad);ward2=max(np.linalg.norm(hv(inc[:,i],cache)) for i in [0,1,17]);print('end',seed,opt.success,opt.message,opt.nit,val*norm,'full888',exact*norm,'grad',np.linalg.norm(grad),'gap',[c[-1] for c in cache],'loops',metrics(t),'Ward',ward1,ward2,'HVP_FD',np.linalg.norm(h-fd),flush=True)
 np.savez(f'candidate_{seed}.npz',theta=t,grad=grad,action=exact*norm)
 H=LinearOperator((481,481),matvec=lambda v:Q.T@hv(Q@v,cache),dtype=float)
 try:
  lam,vec=eigsh(H,k=3,which='SA',tol=1e-6,maxiter=80);print('min Ritz normalized',lam,'resid',[np.linalg.norm(H@vec[:,i]-lam[i]*vec[:,i]) for i in range(3)],flush=True)
 except Exception as e:print('Ritz failed',str(e),flush=True)
 print('elapsed',time.monotonic()-start,flush=True)
if __name__=='__main__':run(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]))
