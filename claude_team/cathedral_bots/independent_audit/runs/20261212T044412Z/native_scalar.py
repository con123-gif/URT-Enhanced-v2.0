import ast,sys,hashlib
from pathlib import Path
import numpy as np
raw=Path(sys.argv[1]).read_bytes();assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
tree=ast.parse(raw.decode().split('# For any 50-component complex vertex scalar')[0]);tree.body=[n for n in tree.body if not(isinstance(n,ast.Assign) and any(isinstance(a,ast.Name) and a.id in ('Delta','eta') for a in n.targets))]; ns={};exec(compile(tree,'native geometry','exec'),ns)
ix=np.concatenate([np.arange(g['offset'],g['offset']+g['V']) for g in ns['geom'].values()]);K=(ns['D']@ns['D']+ns['Cbridge'])[np.ix_(ix,ix)];R=ns['C']@ns['Plinear'];P=ns['P3']+ns['P5']; k,U=np.linalg.eigh(K);keep=k>1e-10;Q=R@U[:,keep]; print('positive modes',keep.sum(),'minimum',k[keep].min(),'portal rank',np.linalg.matrix_rank(Q,tol=1e-10),'null coupling',np.linalg.norm(R@U[:,~keep]));assert k[keep].min()>1.999 and np.linalg.matrix_rank(Q,tol=1e-10)==8
for r in [23/20,np.pi/np.e]:
    b=np.sqrt(k[keep]*(r*r+k[keep]/4));D=(Q/b)@Q.T;bare=np.sum(P*D*D)/2;print('r',r,'bare quartic',bare);assert bare<2.21
    m=sum((1-1/np.sqrt(mu*(r*r+mu/4)))*np.sum(ns[name]*D*D)/2 for mu,name in [(18,'P3'),(16,'P5')]);print('effective m',m);assert m<2
