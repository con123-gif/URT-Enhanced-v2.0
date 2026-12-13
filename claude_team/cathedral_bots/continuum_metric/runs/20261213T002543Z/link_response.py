"""Full 11-link determinant Hessian and Ward verification; scalar DEC action."""
from scalar_photon import *
from itertools import combinations
from scipy.linalg import null_space
from scipy.optimize import brentq
D=np.array([(0,1,0,0),(0,0,1,0),(0,0,0,1)]+[(1,*b) for b in product([0,-1],repeat=3)])
phys=D.astype(float);phys[:,1:]+=phys[:,:1]/2
weights=np.r_[np.full(3,.75),np.full(8,.125)]
lookup={tuple(d):i for i,d in enumerate(D)}; faces=[]; zero=np.zeros(4,int)
for i,j in combinations(range(3),2):
 a,b=D[i],D[j];faces.append([zero,a,a+b,b])
for ax in range(3):
 for other in product([-1,0],repeat=2):
  b=list(other);b.insert(ax,-1);c=b.copy();c[ax]=0;a=D[ax];m=np.array([1,*b]);p=np.array([1,*c]);faces.extend([[zero,a,p],[zero,p,m]])
rows=[]
for f in faces:
 row=[]
 for a,b in zip(f,f[1:]+f[:1]):
  d=tuple(b-a);sgn=1 if d in lookup else -1; j=lookup[tuple(sgn*np.array(d))];mid=(a+b)/2;mid[1:]+=mid[0]/2;row.append((j,sgn,mid))
 rows.append(row)
def curl(p):
 C=np.zeros((27,11),complex)
 for i,row in enumerate(rows):
  for j,s,mid in row:C[i,j]+=s*np.exp(1j*(mid@p))
 return C
def bare(p):return curl(-p).T@curl(p)/2
def embed(p):return phys*np.sinc((phys@p)[:,None]/(2*np.pi))
def kernel(N,p,reg=0):
 v=2*np.pi*(np.arange(N)+.5)/N-np.pi; C=np.zeros(11);M=np.zeros((11,11))
 for a in range(N):
  ks=np.stack(np.broadcast_arrays(v[a],v[:,None,None],v[None,:,None],v[None,None,:]),axis=-1).reshape(-1,4); mid=(ks+p/2)@phys.T;phase=ks@phys.T;cp=np.cos(phase); Q=2*(1-cp)@weights;Qp=2*(1-np.cos(phase+p@phys.T))@weights
  h=mass.copy();h[h==0]=reg;G=1/(Q[:,None]+h);Gp=1/(Qp[:,None]+h);C+=cp.T@(G@wt);V=2*np.sin(mid)*weights;M+=V.T@((G*Gp@wt)[:,None]*V)
 return (np.diag(2*weights*C)-M)/N**4
def schur(H,p):
 E=embed(p);g=2*np.sin(phys@p/2); assert np.linalg.norm(E@p-g)<1e-12
 O=null_space(E.T); A=E.T@H@E;B=E.T@H@O;C=O.T@H@O;return A-B@np.linalg.solve(C,B.T),min(np.linalg.eigvalsh(C))
if __name__=='__main__':
 for N in (8,12,16,24,32,48):
  p0=np.zeros(4);H0=kernel(N,p0);bare0=bare(p0).real;E0=embed(p0);opt=null_space(E0.T); print('N',N,'toron max',np.linalg.norm(E0.T@H0@E0,2),'optical bare min',min(np.linalg.eigvalsh(opt.T@bare0@opt)),'optical scalar min',min(np.linalg.eigvalsh(opt.T@H0@opt)),flush=True)
  vals=[]
  for a in (0,1):
   p=np.eye(4)[a]*(2*np.pi/N);H=kernel(N,p);B=bare(p).real;g=2*np.sin(phys@p/2);E=embed(p);ward=np.linalg.norm(H@g);bw=np.linalg.norm(B@g);assert max(ward,bw)<2e-10
   S0,gap=schur(B,p);S1,_=schur(B+H,p)
   O=null_space(E.T);X=E-O@np.linalg.solve(O.T@B@O,O.T@B@E);dS=X.T@H@X
   y=2;sc=(dS[y,y]-(E0.T@H0@E0)[y,y])/p[a]**2;vals.append(sc)
   print('axis',a,'raw loop',dS[y,y]/p[a]**2,'toron diagnostic subtracted',sc,'bare',S0[y,y]/p[a]**2,'unit e unexpanded',S1[y,y]/p[a]**2,'ward',ward,bw,'min transverse',min(np.linalg.eigvalsh(null_space(g[None,:]).T@(B+H)@null_space(g[None,:]))),'opt gap',gap,flush=True)
  print('Euclidean matched difference',vals[1]-vals[0],flush=True)
 p=2*np.pi/16*np.array([1,1,1,0]);H=kernel(16,p);B=bare(p).real;g=2*np.sin(phys@p/2);print('mixed Ward residual',np.linalg.norm(H@g),np.linalg.norm(B@g));assert np.linalg.norm(H@g)<2e-10
 U=np.zeros((11,3));U[1,0]=1
 for i,d in enumerate(phys[3:],3):U[i,1+(d[1]>0)]=d[2]
 assert np.max(abs(U.T@U-np.eye(3)))<1e-12
 for N in (8,16,32,64,128):
  p=2*np.pi/N
  def det(E):return np.linalg.det(U.T@bare(np.array([1j*E,p,0,0]))@U).real
  E=brentq(det,.5*p,1.5*p,xtol=1e-14)
  def matterE(k):return np.arccosh((2+1.5*(1-np.cos(k)))/(2*np.cos(k/2)))
  threshold=min(matterE(k)+matterE(p-k) for k in np.linspace(0,p,1001))
  print('bare transverse pole N',N,'E',E,'E/p',E/p,'axis pair threshold upper bound',threshold,'excess',E-threshold,flush=True)
