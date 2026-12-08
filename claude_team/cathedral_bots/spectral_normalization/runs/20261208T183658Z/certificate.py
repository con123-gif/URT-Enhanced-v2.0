#!/usr/bin/env python3
"""Q161 compact toron and transverse Gaussian response. Run with prior.py=153301Z.
OPENBLAS_NUM_THREADS=1 python -u certificate.py ROOT
"""
from pathlib import Path
exec(compile(Path(__file__).with_name('prior.py').read_text().split('for kap in [0.,1/200]:')[0],'prior.py','exec'))
from numpy.polynomial.legendre import leggauss
from scipy.special import logsumexp
onsite=(3*r+1-M)*g5; B=P.conj().transpose(0,2,1)
def blocks(z):
 X=onsite+np.einsum('pj,jab->pab',z,P)+np.einsum('pj,jab->pab',z.conj(),B)
 return X,np.einsum('pab,pba->p',X,X).real/4

def setup(nt,n,kap):
 shape=np.array([nt,n,n,n]); ids=np.array(list(np.ndindex(*shape))); V=len(ids); base=2*np.pi*(ids+[.5,0,0,0])/shape@D.T
 mode=np.array([3,1,1,0] if n==2 else [1,1,0,0]); k=2*np.pi*mode/shape; assert abs(k[0]-sum(k[1:])/2)<1e-13
 idx=np.ravel_multi_index(((ids+mode)%shape).T,shape); gv=1-np.exp(-1j*D@k); N=null_space(gv.conj()[None]); assert N.shape==(11,10)
 row=np.zeros(11,complex); loop=[]
 for i in range(3,11):
  j=lookup[tuple(np.r_[1,-1-D[i,1:]])];row[i]+=1/16;row[j]+=np.exp(-1j*D[i]@k)/16
  x=np.zeros(4,int); ex=D[0]; y=D[i]+D[j]; co=np.zeros(11,complex)
  for loc,l,sg in [(x,i,1),(D[i],j,1),(y,0,1),(ex+D[i],j,-1),(ex,i,-1),(x,0,-1)]:co[l]+=sg*np.exp(-1j*k@loc)
  assert abs(co@gv)<1e-12;loop.append(co)
 js=row.conj(); b=N.conj().T@js; assert abs(np.vdot(js,gv))<1e-13
 L=N.conj().T@np.array(loop).conj().T; real=bool(np.all((2*mode)%shape==0)); mult=1 if real else 2
 _,jj=np.unique(np.round(mu*kap*kap,12),return_inverse=True); w=np.bincount(jj); m=np.bincount(jj,weights=mu*kap*kap)/w
 def action(A):
  out=0.
  for q,c in pairs:
   z=np.exp(1j*(base+q*A)); X,E=blocks(z);out-=2*c*np.sum(np.log(E[:,None]+m)*w)
  return out
 def hess(A):
  H=np.zeros((11,11),complex)
  for q,c in pairs:
   z=np.exp(1j*(base+q*A)); zz=z[idx]; X,E=blocks(z); Y=X[idx]; inv=1/(E[:,None]+m); prod=inv*inv[idx]; aa=prod@w; bb=prod@(w*m); gam=inv@w
   J=1j*q*(P[None]*z[:,:,None,None]-B[None]*zz.conj()[:,:,None,None]); W=-q*q*(P[None]*z[:,:,None,None]+B[None]*z.conj()[:,:,None,None]); T=Y[:,None]@J@X[:,None]
   H+=c*(np.einsum('p,pjab,pkab->jk',aa,T,J.conj(),optimize=True)-np.einsum('p,pjab,pkab->jk',bb,J,J.conj(),optimize=True))/V
   H[np.diag_indices(11)]-=c*np.einsum('p,pab,pjba->j',gam,X,W)/V
  assert np.linalg.norm(H@gv)/(np.linalg.norm(H)*np.linalg.norm(gv))<1e-10
  assert np.linalg.norm(H-H.conj().T)<1e-8*np.linalg.norm(H)
  K=N.conj().T@((H+H.conj().T)/2)@N; es=np.linalg.eigvalsh(K)
  if es[0]<=0:return np.r_[es[0],np.full(10,np.nan)]
  pot=np.vdot(b,np.linalg.solve(K,b)).real; loopvar=mult/V*np.sum(L.conj()*np.linalg.solve(K,L),axis=0).real
  return np.r_[es[0],pot,np.log(es).sum(),-np.expm1(-loopvar/2)]
 A0=Astar.copy() if n==2 else D@(3*np.pi/(2*shape)); E0=action(A0); ref=hess(A0);assert ref[0]>0
 print('CASE',nt,n,kap,'base action/V',E0/V,'base min',ref[0],'base pot',ref[1],'base inverse',4*np.pi/(sum(k[1:]**2)*ref[1]),'real',real,'base Wilson losses',ref[3:],flush=True)
 for ax in [0,1]:
  direction=3*D[:,ax]/shape[ax]
  def en(t):return action(A0+t*direction)-E0
  per=max(abs(en(t+2*np.pi)-en(t)) for t in [.1,1.2]);assert per<1e-6
  grid=np.linspace(-np.pi,np.pi,33); vals=np.array([en(t) for t in grid]); mins=[];cuts=list(grid)
  for j0 in range(1,len(grid)-1):
   if vals[j0]<=vals[j0-1] and vals[j0]<=vals[j0+1]:
    opt=minimize_scalar(en,bounds=(grid[j0-1],grid[j0+1]),method='bounded');mins.append((opt.x,opt.fun))
  if vals[0]<=min(vals[1],vals[-2]):mins.append((-np.pi,vals[0]))
  for t,e0 in mins:
   cur=(en(t+.001)+en(t-.001)-2*en(t))/.001**2
   if cur>0:
    for x in [-10,-5,-2,-1,0,1,2,5,10]:
     xx=t+x/np.sqrt(cur)
     if -np.pi<xx<np.pi:cuts.append(xx)
  cuts=np.unique(cuts); mid=(cuts[1:]+cuts[:-1])/2; half=np.diff(cuts)/2
  print('axis',ax,'period error',per,'minima',mins,'energy range',float(vals.min()),float(vals.max()),flush=True)
  for order in [3,6]:
   nodes,ww=leggauss(order); ts=(mid[:,None]+half[:,None]*nodes).ravel(); ws=(half[:,None]*ww).ravel(); ev=np.array([en(t) for t in ts]); lw=np.log(ws)-ev; logz=logsumexp(lw); prob=np.exp(lw-logz)
   take=prob>1e-8; omitted=prob[~take].sum(); tab=np.array([hess(A0+t*direction) for t in ts[take]]); pr=prob[take]; good=tab[:,0]>0; bad=pr[~good].sum(); W=prob@np.exp(3j*ts); var=1-abs(W)**2
   if not np.any(good):print('no stable Gaussian support',flush=True);continue
   pp=pr[good].copy(); pp/=pp.sum(); h=tab[good]; lp=np.log(pp)-mult*h[:,2]/2; pg=np.exp(lp-logsumexp(lp)); gpot=pg@h[:,1]; bpot=pp@h[:,1]; wl=pg@h[:,3:]
   print('quad',order,'nodes',len(ts),'H nodes',int(take.sum()),'omitted',omitted,'unstable mass',bad,'logZ/2pi',logz-np.log(2*np.pi),'relative winding W',W,'connected winding variance',var,'min H',tab[:,0].min(),'bare mixture pot',bpot,'Gaussian joint pot',gpot,'inverse',4*np.pi/(sum(k[1:]**2)*gpot),'individual Wilson losses',wl,flush=True)
   assert 0<=var<=1+1e-12 and np.all((wl>=0)&(wl<=1))
for nt,n in ([(6,2),(8,4)] if "--large" in sys.argv else [(6,2)]):
 for kap in [0.,.005]:setup(nt,n,kap)
print('PASS conditional toron experiment',flush=True)
