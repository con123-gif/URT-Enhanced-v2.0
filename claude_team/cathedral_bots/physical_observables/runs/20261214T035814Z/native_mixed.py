import sys, pathlib, hashlib
import numpy as np
p=pathlib.Path(sys.argv[1]); raw=p.read_bytes();print('source sha256',hashlib.sha256(raw).hexdigest());src=raw.decode().split('# The same 64 histories')[0];src='\n'.join(l for l in src.splitlines() if not l.startswith(('Delta=','eta='))); ns={};exec(src,ns)
C,PL,P3,P5,Eraw,Eglobal,geom=map(ns.get,['C','Plinear','P3','P5','Eraw','Eglobal','geom']);phi=ns['phi']; V=ns['verts']; U=ns['unitrows']; F=C@PL
D=np.zeros(50);Q=np.zeros((50,2))
for name,sgn in [('tetrahedron',1),('octahedron',-1)]:
 g=geom[name];o=g['v_offset'];D[o:o+g['V']]=sgn*g['Pdip'][:,0]
g=geom['dodecahedron'];o=g['v_offset'];x,y,z=U(g['points']).T;Q[o:o+g['V']]=np.column_stack((x*x-y*y,x*x+y*y-2*z*z))
D/=np.linalg.norm(D)
pts=ns['points'];faces=ns['faces'];fp=np.array([pts[f].mean(0) for f in faces]);inv=np.array([np.argmin(np.linalg.norm(fp+f,axis=1)) for f in fp]);assert np.max(np.linalg.norm(fp[inv]+fp,axis=1))<1e-10
assert np.linalg.norm(P3[:,inv]+P3)<1e-10 and np.linalg.norm(P5[:,inv]-P5)<1e-10
fd=F@D;do=(fd-fd[inv])/2;de=(fd+fd[inv])/2
print('D face odd/even norms',np.linalg.norm(do),np.linalg.norm(de));print('D collective normalized coefficients',Eglobal.T@D)
for c in ((2+np.sqrt(5))/3,np.sqrt(5)-8/3):
 q=Q@np.array([1,c]);q/=np.linalg.norm(q);fq=F@q;qo=(fq-fq[inv])/2;qe=(fq+fq[inv])/2
 print('c',c,'Q face odd/even norms',np.linalg.norm(qo),np.linalg.norm(qe))
 mix=((fd+fq)**2-(-fd+fq)**2)/2
 parts=[2*do*qe,2*de*qo,2*do*qo,2*de*qe]
 print('mixed channels',*[np.linalg.norm(P@mix) for P in (P3,P5)])
 print('P3 term norms',*[np.linalg.norm(P3@v) for v in parts]);print('P5 term norms',*[np.linalg.norm(P5@v) for v in parts])
 print('reconstruction error',np.linalg.norm(P3@mix-P3@(parts[0]+parts[1])),np.linalg.norm(P5@mix-P5@(parts[2]+parts[3])))
 print('pure parity projected DQ',np.linalg.norm(P3@(2*do*qe)),np.linalg.norm(P5@(2*do*qe)))
 print('P5 even pilot D_e Q_e amplitude, half Q',np.linalg.norm(P5@parts[3]),np.linalg.norm(P5@parts[3]/2))
