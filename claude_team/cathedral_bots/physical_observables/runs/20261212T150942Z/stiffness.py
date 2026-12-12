"""Native all-five harmonic quotient on fixed interface moments. No Delta imported."""
import sys,hashlib,itertools
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
src=Path(sys.argv[1]).read_bytes();assert hashlib.sha256(src).hexdigest()=='5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd'
s=src.decode().split('# The same 64 histories')[0];s='\n'.join(x for x in s.splitlines() if not x.startswith(('Delta=','eta=','theta=')));g={};exec(s,g)
inds=np.concatenate([np.arange(x['offset'],x['offset']+x['V']) for x in g['geom'].values()]);K=(g['D']@g['D']+g['Cbridge'])[np.ix_(inds,inds)]
M=g['Plinear'];I=g['Iico'];Z=I.T@M;assert np.linalg.norm(I.T@I-np.eye(8))<1e-11
Kp=np.linalg.pinv(K,rcond=1e-12);W=Kp@Z.T@np.linalg.inv(Z@Kp@Z.T);Keff=W.T@K@W
assert np.linalg.norm(Z@W-np.eye(8))<1e-11
print('quotient effective stiffness eigvals',np.linalg.eigvalsh(Keff))
for name,H in [('dipole',Keff[:3,:3]),('quadrupole',Keff[3:,3:])]:print(name,'fixed other source=0 eigenvalues',np.linalg.eigvalsh(H))
print('dipole-quadrupole mixing singulars',np.linalg.svd(Keff[:3,3:],compute_uv=False))
pts=g['points'];p=pts/np.linalg.norm(pts,axis=1)[:,None]
for name,vec in [('axis D',p@p[0]),('generic D',p@np.array([1,0,0])),('real axis Q',(p@p[0])**2-1/3),('complex circular Q',p[:,0]**2+np.exp(2j*np.pi/3)*p[:,1]**2+np.exp(4j*np.pi/3)*p[:,2]**2)]:
    v=I.T@vec;v=v/np.linalg.norm(v);q=W@v;h=g['C']@M@q;h=h*h
    print(name,'relaxed unit interface stiffness',np.vdot(v,Keff@v).real,'P3/P5 norms',np.linalg.norm(g['P3']@h),np.linalg.norm(g['P5']@h))
    assert np.linalg.norm(g['Ph']@h)<1e-10
# Exact group reasoning: A4 irreducible on D, and D has no hidden nonlinear source.
assert np.linalg.norm(Keff[:3,:3]-np.eye(3)*np.trace(Keff[:3,:3])/3)<1e-11
print('PASS')
