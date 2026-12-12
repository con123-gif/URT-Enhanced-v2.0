"""Escape negative toron using complete compact temporal winding, then reoptimize all links."""
from search import *
from scipy.optimize import minimize_scalar
seed=int(sys.argv[2]);root=sys.argv[1];th=np.load(f'candidate_{seed}.npz')['theta'];full,m,w=native(root)
np.savez('masses_cache.npz',full=full,m=m,w=w)
tdir=np.tile(D[:,0],V)/shape[0]
f=lambda a:evaluate(th+a*tdir,m,w)[0]
xs=np.linspace(-np.pi,np.pi,25);ys=np.array([f(x) for x in xs]);print('toron scan action',ys*norm,flush=True);i=ys.argmin();x=xs[i];opt=minimize_scalar(f,bounds=(x-np.pi/12,x+np.pi/12),method='bounded',options={'xatol':1e-9});t=th+opt.x*tdir
print('toron min angle',opt.x,'action',opt.fun*norm,'grad',np.linalg.norm(evaluate(t,m,w)[1]),flush=True)
np.savez('candidate_0.npz',theta=t)
# Newton step in full quotient using the previous Hessian only as preconditioner is not needed;
# calculate actual post-escape local stability directly using check.py.
