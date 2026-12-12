"""Local Newton polish and full compact temporal toron integration, fixed transverse B."""
from search import *
from scipy.special import logsumexp
full,m,w=(np.load('masses_cache.npz')[k] for k in ('full','m','w'))
th=np.load('candidate_0.npz')['theta'];H=np.load('hess_0.npz')['H'];K=Q.T@H@Q
for it in range(3):
 val,grad,ca=evaluate(th,m,w,True);v=-Q@np.linalg.solve(K,Q.T@grad);print('Newton',it,val*norm,np.linalg.norm(grad),np.linalg.norm(v),flush=True);th+=v
val,grad,ca=evaluate(th,m,w,True);print('polished',val*norm,np.linalg.norm(grad), 'full888',evaluate(th,full,np.ones(len(full)))[0]*norm,flush=True);np.savez('candidate_polished.npz',theta=th)
tdir=np.tile(D[:,0],V)/shape[0];j=np.zeros(E);i=0;a0=np.where(np.all(D==(1,0,0,0),axis=1))[0][0]
for t in range(shape[0]):a=11*i+a0;j[a]=3;i=dest[a]
assert i==0 and abs(j@tdir-3)<1e-12 and np.linalg.norm(inc.T@j)<1e-12
for n in (32,64,128):
 x=2*np.pi*np.arange(n)/n;y=[];d=[];h=[]
 for a in x:
  v,g,c=evaluate(th+a*tdir,m,w,True);y.append((v-val)*norm);d.append((g@tdir)*norm);h.append((tdir@hv(tdir,c))*norm)
 y=np.array(y);d=np.array(d);h=np.array(h);logz=logsumexp(-y)-np.log(n);p=np.exp(-y-logsumexp(-y));phase=np.exp(1j*(j@th+3*x));z=p@phase
 print('fibre',n,'span',y.max()-y.min(),'logZ/ref',logz,'meanJ',p@d,'contact',p@h,'variance',p@(d-p@d)**2,'Ward',(p@h)-(p@(d-p@d)**2),'Wilson',z,'connected',1-abs(z)**2,'loop Ward',p@(phase*d)-3j*z,flush=True)
