import numpy as np, sys, subprocess,itertools
from pathlib import Path
from scipy.linalg import eigh
from scipy.sparse import coo_matrix,diags,csr_matrix
from scipy.sparse.linalg import eigsh,expm_multiply
from collections import defaultdict
raw=Path(sys.argv[1]); assert subprocess.check_output(['git','hash-object',str(raw)],text=True).strip()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
s={};exec('\n'.join(l for l in raw.read_text().split('# For any 50-component complex vertex scalar')[0].splitlines() if not l.startswith(('Delta=','eta='))),s);assert 'Delta' not in s
idx=[i for g in s['geom'].values() for i in range(g['offset'],g['offset']+g['V'])];K=(s['D']@s['D']+s['Cbridge'])[np.ix_(idx,idx)];w,U=eigh(K);N=s['N'];m=int(np.argmin(2-2*np.cos(s['theta']-2*np.pi*np.arange(N)/N)));k=2*m%N
Q=np.column_stack([eigh(s[p])[1][:,-4:] for p in ['P3','P5']]);R0=s['C']@s['Iico']@s['Eglobal'].T;groups=[]
for i,x in enumerate(w):
 if not groups or abs(x-w[groups[-1][0]])>1e-8:groups.append([i])
 else:groups[-1].append(i)
active=[g for g in groups if np.linalg.norm(R0@U[:,g])>1e-9];M=np.sqrt(np.repeat([18.,16.],4)+s['r']**2*(2-2*np.cos(2*s['theta']-2*np.pi*k/N)))
print('windings',m,k,'masses',M.tolist(),'active dims',[len(g) for g in active],flush=True)
def half(n,cap):
 for j in range(cap+1):
  for inds in itertools.combinations_with_replacement(range(n),j):yield tuple(inds.count(i) for i in range(n))
def basis(n,cap):
 d=defaultdict(list)
 for a in half(n,cap):
  for h in half(8,cap//2):
   q=sum(a)+2*sum(h)
   if q<=cap:d[q].append((a,h))
 return [a+b+h+j for ls in d.values() for a,h in ls for b,j in ls]
def op(x,i,delta):
 f=np.sqrt(x[i]+(delta>0))
 if not f:return None,0.
 y=list(x);y[i]+=delta;return tuple(y),f

def run(nb,t,cap):
 ix=sum(active[:nb],[]);n=len(ix);E=s['Eraw'].copy();E[:4]*=t;R=s['C']@s['Iico']@s['whiten'](E).T;X=R@U[:,ix];omega=np.sqrt(w[ix]+s['r']**2*(2-2*np.cos(s['theta']-2*np.pi*m/N)));T=np.einsum('fa,fi,fj->aij',Q,X,X)/(2*np.sqrt(N)*np.sqrt(omega[:,None]*omega[None,:]));states=basis(n,cap);d=len(states);occ=np.array(states);energies=occ@np.r_[omega,omega,M,M];H=diags(energies,format='csr');print('case',nb,t,cap,'dim',d,flush=True)
 for a in range(8):
  rows={};br=[];bc=[];bv=[];lr=[];lc=[];lv=[]
  def add(y,j,v,rr,cc,vv):
   if abs(v)>1e-14:rr.append(rows.setdefault(y,len(rows)));cc.append(j);vv.append(v)
  terms=[(i,j,T[a,i,j]) for i in range(n) for j in range(n) if abs(T[a,i,j])>1e-14]
  for col,x in enumerate(states):
   for i,j,v in terms:
    for u,du,z,dz in [(i,-1,j,-1),(i,-1,n+j,1),(n+i,1,j,-1),(n+i,1,n+j,1)]:
     y,f=op(x,u,du)
     if f:
      y,g=op(y,z,dz)
      if g:add(y,col,v*f*g,br,bc,bv)
   for i,delta in [(2*n+a,-1),(2*n+8+a,1)]:
    y,f=op(x,i,delta)
    if f:add(y,col,f/np.sqrt(M[a]),lr,lc,lv)
  B=coo_matrix((bv,(br,bc)),shape=(len(rows),d)).tocsr();L=coo_matrix((lv,(lr,lc)),shape=(len(rows),d)).tocsr();C=L.T@B;H+=B.T@B-C-C.T
 assert np.max(abs((H-H.T).data),initial=0)<1e-12
 q=occ[:,:n].sum(1)-occ[:,n:2*n].sum(1)+2*(occ[:,2*n:2*n+8].sum(1)-occ[:,2*n+8:].sum(1));assert np.max(abs(q))==0
 h3=occ[:,2*n:2*n+4].sum(1)+occ[:,2*n+8:2*n+12].sum(1);h5=occ[:,2*n+4:2*n+8].sum(1)+occ[:,2*n+12:].sum(1);nv=occ[:,:2*n].sum(1);pair=h3+h5==2;apair=(nv==2)&(h3+h5==0);zero=np.where(occ.sum(1)==0)[0][0]
 if cap>=2:
  p5=np.where((h5==2)&pair&(nv==0))[0];p3=np.where((h3==2)&pair&(nv==0))[0];A=H[apair,:][:,p5];assert np.linalg.norm(A.data)<1e-12;mid=~pair & ~apair
  W=H[apair,:][:,mid]@H[mid,:][:,p5];W3=H[apair,:][:,mid]@H[mid,:][:,p3];print('second order norms P5 P3',np.linalg.norm(W.data),np.linalg.norm(W3.data),'ranks',np.linalg.matrix_rank(W.toarray()),np.linalg.matrix_rank(W3.toarray()),flush=True)
 ev,vec=eigsh(H,k=2,which='SA',tol=1e-10);i=np.argmin(ev);p=abs(vec[:,i])**2;res=np.linalg.norm(H@vec[:,i]-ev[i]*vec[:,i]);assert res<1e-8;print('ground',ev[i],'occupations',p@h3,p@h5,p@nv,'residual',res,flush=True)
 if cap==2:
  for label,src,WW in [('P3',p3,W3),('P5',p5,W)]:
   ini=np.eye(d)[:,src]; coef=np.linalg.norm(WW.data)**2/(4*len(src))
   z=expm_multiply(-1j*.001*H,ini,traceA=-1j*.001*H.diagonal().sum()); num=np.sum(abs(z[apair])**2)/(len(src)*.001**4)
   assert abs(num/coef-1)<.001
   print('short-time coefficient',label,coef,num,'relative error',abs(num/coef-1),flush=True)
  init=np.eye(d)[:,np.r_[p3,p5,zero]];e0=np.sum(init*(H@init),axis=0);y=expm_multiply(-1j*H,init,start=0,stop=8,num=17,traceA=-1j*H.diagonal().sum());prob=abs(y)**2;norm=np.max(abs(prob.sum(1)-1));err=max(np.max(abs(np.sum(z.conj()*(H@z),axis=0).real-e0)) for z in y);assert norm<1e-9 and err<1e-8
  for label,sl in [('P3',slice(0,16)),('P5',slice(16,32)),('vac',slice(32,33))]:
   v=prob[:,:,sl].mean(2);a3=v@h3;a5=v@h5;a=v@apair;print('dynamics',label,'mean h3,h5',a3.mean(),a5.mean(),'max atom pair',a.max(),'final odds',a5[-1]/max(a3[-1],1e-30),flush=True)
  print('energy,norm residual',err,norm,flush=True)
for t in [0.,1.]:run(2,t,2)
for cap in [1,2,3]:run(1,1.,cap)
print('PASS',flush=True)
