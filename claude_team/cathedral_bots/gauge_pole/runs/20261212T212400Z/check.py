"""Full all-link spectral Hessian and charge-one closed-loop probes.
Run after search.py: OPENBLAS_NUM_THREADS=1 python -u check.py ROOT seed.
"""
from search import *
seed=int(sys.argv[2]);th=np.load(f'candidate_{seed}.npz')['theta'];full,m,w=(tuple(np.load('masses_cache.npz')[k] for k in ('full','m','w')) if pathlib.Path('masses_cache.npz').exists() else native(sys.argv[1]));val,grad,cache=evaluate(th,m,w,True)
start=time.monotonic();H=np.column_stack([hv(np.eye(E)[:,i],cache) for i in range(E)])
print('H elapsed',time.monotonic()-start,'sym defect',np.max(abs(H-H.T)),'gauge defect',np.linalg.norm(H@inc),flush=True)
H=(H+H.T)/2;K=Q.T@H@Q;ev,U=eigh(K);print('all quotient',len(ev),'min10',ev[:10],'max',ev[-1],'negative',sum(ev<-1e-9),'nearzero',sum(abs(ev)<=1e-9),'gradient',np.linalg.norm(grad),'action',val*norm,flush=True)
np.savez(f'hess_{seed}.npz',theta=th,eig=ev,H=H,grad=grad)
# Exact closed charge-one source (theta variable carries minimal q=1/3, hence factor 3).
lookup={(i,tuple(d)):11*i+a for i in range(V) for a,d in enumerate(D)}
probes=[];j=np.zeros(E);j[0]=3;j[11*dest[0]]=3;probes.append(('spatial pair',j))
j=np.zeros(E);a=lookup[(0,(1,0,0,0))];b=lookup[(0,(1,-1,0,0))];j[a]=-3;j[b]=3;j[11*dest[b]]=3;probes.append(('temporal triangle',j))
j=np.zeros(E);i=0
for t in range(shape[0]):
 a=lookup[(i,(1,0,0,0))];j[a]=3;i=dest[a]
assert i==0;probes.append(('temporal winding',j))
for name,j in probes:
 assert np.linalg.norm(inc.T@j)<1e-12
 p=U.T@Q.T@j;print(name,'phase',j@th,'overlap negative',np.linalg.norm(p[ev<0]),'Gaussian inverse',np.sum(p*p/ev)/norm if ev[0]>0 else None,flush=True)
# all Ward columns, not just 3, and directional derivatives at random non-gauge directions
rng=np.random.default_rng(1)
for _ in range(3):
 v=rng.normal(size=E);v/=np.linalg.norm(v);eps=1e-5
 fd=(evaluate(th+eps*v,m,w)[1]-evaluate(th-eps*v,m,w)[1])/(2*eps)
 print('FD norm',np.linalg.norm(H@v-fd),flush=True)
