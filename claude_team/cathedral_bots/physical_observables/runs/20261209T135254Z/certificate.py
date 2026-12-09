#!/usr/bin/env python3
"""M1: exact common source-zero variety of native NOV7 fixed-charge quintet.
M2: preregistered phase-resolved conditional clock/readout control.
Run OPENBLAS_NUM_THREADS=1 python certificate.py nov7.py
"""
import sys,hashlib,itertools
from pathlib import Path
import numpy as np
import sympy as S
from scipy.linalg import eigvalsh
raw=Path(sys.argv[1]).read_bytes(); blob=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest();assert blob=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348';print('NOV7 blob',blob)
s={};exec('\n'.join(l for l in raw.decode().split('# For any 50-component complex vertex scalar')[0].splitlines() if not l.startswith(('Delta=','eta='))),s);assert 'Delta' not in s
phi=(1+S.sqrt(5))/2; signs=list(itertools.product((-1,1),repeat=2)); signs3=list(itertools.product((-1,1),repeat=3))
verts={'tetrahedron':[(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)],'cube':signs3,'octahedron':[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)],'dodecahedron':signs3+[(0,a/phi,b*phi) for a,b in signs]+[(a/phi,b*phi,0) for a,b in signs]+[(a*phi,0,b/phi) for a,b in signs],'icosahedron':[(0,a,b*phi) for a,b in signs]+[(a,b*phi,0) for a,b in signs]+[(a*phi,0,b) for a,b in signs]}
def harm(p):
 x,y,z=map(S.sympify,p); n=S.simplify(x*x+y*y+z*z); x,y,z=[t/S.sqrt(n) for t in (x,y,z)];return [x,y,z,(x*x-y*y)/S.sqrt(2),(x*x+y*y-2*z*z)/S.sqrt(6),S.sqrt(2)*x*y,S.sqrt(2)*x*z,S.sqrt(2)*y*z]
H={};grams={}
for name,v in verts.items():
 assert np.max(abs(np.array(v,float)-s['verts'][name]))<1e-12
 H[name]=S.Matrix([harm(p) for p in v]).applyfunc(S.simplify);grams[name]=(H[name].T*H[name]).applyfunc(S.simplify)
G=sum(grams.values(),S.zeros(8)); exp=S.diag(*([S.Rational(50,3)]*3+[S.Rational(94,15)]*2+[S.Rational(104,15)]*3));
for i,j in ((0,7),(1,6),(2,5)):exp[i,j]=exp[j,i]=4*S.sqrt(6)/9
assert G==exp;assert grams['icosahedron']==S.diag(*([4]*3+[S.Rational(8,5)]*5));print('exact all-five Gram diagonal',list(G.diagonal()),'mixed',G[0,7])
# Full stiffness lower bound on mean-free vertex sector. Laplacians come from original boundary matrices.
lam=S.symbols('l'); ds=[]; dd=S.Matrix([[x*x-z*z,y*y-z*z,y*z,z*x,x*y] for x,y,z in verts['dodecahedron']]).applyfunc(S.simplify)
for name in verts:
 g=s['geom'][name];L=S.Matrix((g['b1']@g['b1'].T).astype(int));D=H[name][:,:3]; d=S.simplify((D.T*L*D).trace()/(D.T*D).trace());assert (L*D-d*D).applyfunc(S.simplify)==S.zeros(len(verts[name]),3);ds.append(d);print('lap',name,S.factor(L.charpoly(lam).as_expr()))
 if name=='dodecahedron': assert (L*dd-2*dd).applyfunc(S.simplify)==S.zeros(20,5) and dd.rank()==5
crit=S.simplify(1-sum(1/(a+3) for a in ds));assert crit>0; print('dipole criterion',crit)
# Verify portal structure exactly before eliminating the quintet ideal.
# Dodecahedral quadrupole input has no dipole projection; full Gram whitening
# gives identical nonzero dipole/offdiag ratios in three 2x2 mixed blocks.
Hd=H['dodecahedron']; Td=(Hd.T*dd).applyfunc(S.simplify);assert Td[:3,:]==S.zeros(3,5);assert Td[3:5,2:]==S.zeros(2,3) and Td[5:,:2]==S.zeros(3,2);assert Td[3:5,:2].det()!=0
assert Td[5:,:][:,2:]==Td[7,2]*S.Matrix([[0,0,1],[0,1,0],[1,0,0]]) and Td[7,2]!=0
B=G.extract([0,7],[0,7]); t=S.sqrt(B.det()); M=(S.sqrt(B.trace()+2*t)*(B+t*S.eye(2)).inv()).applyfunc(S.simplify);assert (M*B*M-S.eye(2)).applyfunc(S.simplify)==S.zeros(2); assert M[0,1]!=0 and M[1,1]>0
c=S.simplify(M[0,1]/M[1,1]*S.sqrt(S.Rational(8,5))/2*S.sqrt(1+phi**2)/S.sqrt(2));print('nonzero dipole/offdiag ratio',float(c))
v=np.zeros((50,5));g=s['geom']['dodecahedron'];v[g['v_offset']:g['v_offset']+20]=np.array(dd,float)
pts=verts['icosahedron'];basis=S.Matrix([[x*x-z*z,y*y-z*z,y*z,z*x,x*y,x,y,z] for x,y,z in pts]);bn=np.array(basis,float); portal=s['Plinear']@v; mm=np.linalg.lstsq(bn,portal,rcond=None)[0];assert np.linalg.norm(bn@mm-portal)<1e-12 and np.linalg.matrix_rank(mm[:5])==5;assert np.max(abs(mm[5:]-float(c)*mm[2:5]))<1e-12;print('portal residual',np.linalg.norm(bn@mm-portal),'dipole link residual',np.max(abs(mm[5:]-float(c)*mm[2:5])))
# Exact face incidence and antipodal map. Check all 20 exact triangular cliques.
C=S.Matrix(s['C'].astype(int)); triangles=[]
for i,j,k in itertools.combinations(range(12),3):
 if all(S.simplify(sum((a-b)**2 for a,b in zip(pts[x],pts[y]))-4)==0 for x,y in ((i,j),(i,k),(j,k))):triangles.append((i,j,k))
assert set(triangles)=={tuple(j for j in range(12) if C[i,j]) for i in range(20)}
Lface=S.Matrix(s['Lface'].astype(int));Ph=S.eye(20)-C*(C.T*C).inv()*C.T;P3ex=Ph*(5*S.eye(20)-Lface)/2;P5ex=Ph*(Lface-3*S.eye(20))/2;opp=[next(j for j,q in enumerate(pts) if all(S.simplify(a+b)==0 for a,b in zip(p,q))) for p in pts];faces=[tuple(j for j in range(12) if C[i,j]) for i in range(20)];fp=[faces.index(tuple(sorted(opp[j] for j in f))) for f in faces];J=S.eye(20)[:,fp];assert J*P3ex==-P3ex and J*P5ex==P5ex and P3ex.rank()==P5ex.rank()==4 and P3ex+P5ex==Ph
null=C.T.nullspace();a,b,u,vv,w=S.symbols('a b u v w');vs=(a,b,u,vv,w)
q=S.Matrix([a*(x*x-z*z)+b*(y*y-z*z)+u*y*z+vv*z*x+w*x*y for x,y,z in pts]);d=S.Matrix([u*x+vv*y+w*z for x,y,z in pts]);D=C*d;Q=C*q
assert all(S.expand(l.dot(D.multiply_elementwise(D)))==0 for l in null)
# DQ odd and QQ even under antipodal face exchange; no interference between sectors.
polys=[S.expand(l.dot(X)) for X in (D.multiply_elementwise(Q),Q.multiply_elementwise(Q)) for l in null]
for j,t in enumerate(vs):
 rem=vs[j+1:];f=[S.expand(p.subs(dict([(z,0) for z in vs[:j]]+[(t,1)]))) for p in polys]
 if rem:
  gb=list(S.groebner(f,*rem,extension=S.sqrt(5))); expected=[b*b+b+1,u,vv,w] if j==0 else [S.Integer(1)];assert gb==expected;print('projective chart',t,gb)
 else:assert any(z!=0 for z in f);print('projective chart',t,'empty by nonzero constant')
print('exact common zero variety: two conjugate projective rays only (both gains nonzero)')
# Numerical null rays and phase-fixed static generation readout.
roots=[complex(-.5,np.sqrt(3)/2),complex(-.5,-np.sqrt(3)/2)];P3=s['P3'];P5=s['P5'];F=s['C']@s['Plinear'];
for z in roots:
 x=np.linalg.lstsq(mm[:5],np.array([1,z,0,0,0]),rcond=None)[0]; # input coefficients in dodecahedron quintet
 # construct normalized dodecahedron state in original 50-space
 V=np.zeros((50,5));g=s['geom']['dodecahedron'];V[g['v_offset']:g['v_offset']+20]=np.array(dd,float); X=V@x;X/=np.linalg.norm(X);h=(F@X)**2;assert np.linalg.norm(P3@h)+np.linalg.norm(P5@h)<1e-12;print('ray hidden residual',np.linalg.norm(P3@h)+np.linalg.norm(P5@h)); L=s['whiten'](s['points']);Lp=s['whiten'](np.where(abs(s['points'])>1.1,np.sign(s['points'])*(1-s['phi']),s['points']));Y=L.T@np.diag(s['C'].T@h)@Lp;sv=np.linalg.svd(Y,compute_uv=False);assert np.ptp(sv)<1e-12;print('unit-charge local generation singulars',sv.tolist())
# M2: transfer discrimination using measured complex projected response per calibrated source bin.
# Equal gains used only to simulate, not to derive g3/g5. For each channel,
# normalization by DC bin removes unknown gain, and native clock gives exact curve.
N=s['N'];r=s['r'];theta=s['theta'];k=2*np.pi*np.arange(N)/N;ell=r*r*(2-2*np.cos(k-2*theta));Four=np.exp(1j*np.arange(N)[:,None]*k[None,:])/np.sqrt(N)
for mu,P in ((18,P3),(16,P5)):
 A=mu*np.eye(N)+(Four*ell)@Four.conj().T;T=mu+ell[0]; ratios=T/(mu+ell);assert max(abs(np.diag(Four.conj().T@np.linalg.inv(A)@Four)*T-ratios))<1e-12
 print('M2 channel',mu,'normalized k=0,9,18,23',ratios[[0,9,18,23]].tolist(),'min,max',min(ratios),max(ratios),'instantaneous null=1')
# Four-sign phase cycle suppresses linear feedthrough and isolates DQ; even cycle minus D-only & zero isolates QQ.
ptsN=np.array(pts,float);xx,yy,zz=ptsN.T;d=s['C']@xx;q=s['C']@(xx*yy+yy*zz+zz*xx);D=d[None,:]*np.exp(1j*k[2]*np.arange(N)[:,None]);Q=q[None,:]*np.exp(1j*k[5]*np.arange(N)[:,None]);
responses={};
for sd,sq in itertools.product((-1,0,1),repeat=2):
 h=(sd*D+sq*Q)**2;responses[sd,sq]=np.linalg.solve(18*np.eye(N)+(Four*ell)@Four.conj().T,h@P3)+np.linalg.solve(16*np.eye(N)+(Four*ell)@Four.conj().T,h@P5)
mixed=sum(sd*sq*responses[sd,sq] for sd,sq in itertools.product((-1,1),repeat=2))/4;even=sum(responses[sd,sq] for sd,sq in itertools.product((-1,1),repeat=2))/4-(responses[1,0]+responses[-1,0])/2
print('M2 phase cycle leakage',np.linalg.norm(mixed@P5),np.linalg.norm(even@P3),'mixed/even norms',np.linalg.norm(mixed),np.linalg.norm(even));assert min(np.linalg.norm(mixed),np.linalg.norm(even))>1e-4 and np.linalg.norm(mixed@P5)+np.linalg.norm(even@P3)<1e-12
print('PASS (conditional model, no physical identification)')
