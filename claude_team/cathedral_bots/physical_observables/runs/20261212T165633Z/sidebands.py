"""M2 fixed-launch frequency demodulation and shape tolerance; diagnostic real harmonic time.
Run OPENBLAS_NUM_THREADS=1 python sidebands.py /path/to/pinned/nov7.py
"""
import sys,hashlib
from pathlib import Path
import numpy as np
src=Path(sys.argv[1]).read_bytes();assert hashlib.sha256(src).hexdigest()=='5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd'
p=src.decode().split('# The same 64 histories')[0];g={};exec('\n'.join(l for l in p.splitlines() if not l.startswith(('Delta=','eta=','theta='))),g)
C=g['C'];R=C@g['Plinear'];Ps=[g['P3'],g['P5']]
idx=np.concatenate([np.arange(d['offset'],d['offset']+d['V']) for d in g['geom'].values()]);K=(g['D']@g['D']+g['Cbridge'])[np.ix_(idx,idx)]
D=np.zeros(50)
for key,sign in [('tetrahedron',1),('octahedron',-1)]:
 d=g['geom'][key];a=d['points'][:,0];D[d['v_offset']:d['v_offset']+d['V']]=sign*a/np.linalg.norm(a)/np.sqrt(2)
d=g['geom']['dodecahedron'];x,y,z=d['points'].T;A=np.zeros(50);B=A.copy();sl=slice(d['v_offset'],d['v_offset']+d['V']);A[sl]=x*x-y*y;B[sl]=x*x+y*y-2*z*z
lD=D@K@D;wD=np.sqrt(lD);wQ=np.sqrt(2);print('lambda_D/Q',lD,2,'omega +/-',wD+wQ,wD-wQ,'self lines',2*wD,2*wQ)
assert np.linalg.norm(K@D-lD*D)<1e-11
assert np.linalg.norm(K@A-2*A)+np.linalg.norm(K@B-2*B)<1e-11
# Known frequencies, no inferred model parameters.
t=np.linspace(0,16,1025);freqs=[wD+wQ,wD-wQ,2*wD,2*wQ];X=np.column_stack([np.ones_like(t)]+[f(v*t) for v in freqs for f in (np.cos,np.sin)])
print('demod matrix condition',np.linalg.cond(X))
for c,null in [((2+np.sqrt(5))/3,1),(np.sqrt(5)-8/3,0)]:
 u=A+c*B;Q=u/np.linalg.norm(u);dQ=(B-Q*(Q@B))/np.linalg.norm(u)
 zD=R@D;zQ=R@Q;zQprime=R@dQ
 target=[P@(zD*zQ) for P in Ps];slope=[P@(zD*zQprime) for P in Ps]
 s=np.linalg.norm(target[1-null]);k=np.linalg.norm(slope[null]);print('shape',c,'sideband norms',*[np.linalg.norm(x) for x in target],'null leakage amplitude / unit dc',k,'relative slope',k/s,'shape error for 1% leakage (linear)',.01*s/k)
 assert np.linalg.norm(target[null])<1e-12
 for a in [1,.5]:
    hplus=(np.cos(wD*t)[:,None]*zD+a*np.cos(wQ*t)[:,None]*zQ)**2
    hminus=(-np.cos(wD*t)[:,None]*zD+a*np.cos(wQ*t)[:,None]*zQ)**2
    diff=(hplus-hminus)/2
    coef=np.linalg.lstsq(X,diff,rcond=None)[0]
    assert np.linalg.norm(coef[1]-a*zD*zQ)<1e-11 and np.linalg.norm(coef[3]-a*zD*zQ)<1e-11
    assert np.linalg.norm(coef[[0,2,4,5,6,7,8]])<1e-11
    print('Q factor',a,'plus/minus channel norms',[[np.linalg.norm(P@coef[i]) for P in Ps] for i in [1,3]])
 for eps in [-.01,.01]:
    up=A+(c+eps)*B;out=Ps[null]@(zD*(R@(up/np.linalg.norm(up))));pred=eps*(Ps[null]@(zD*(R@B)))/np.linalg.norm(up)
    assert np.linalg.norm(out-pred)<1e-12
    print('dc',eps,'null norm',np.linalg.norm(out),'exact leakage error',np.linalg.norm(out-pred))
print('PASS: conditional fixed-coordinate sideband and shape-tolerance prediction')
