"""Independent interval certificate of 1275 monomial supports, exact radical
coordinate reconstruction with rational face projectors from pinned NOV7.
Usage: python support.py PATH_TO_NOV7
"""
import sys,pathlib,itertools
import numpy as np,sympy as sp,mpmath as mp
from itertools import product
src=pathlib.Path(sys.argv[1]);raw=src.read_text().split('# The same 64 histories')[0];raw='\n'.join(l for l in raw.splitlines() if not l.startswith(('Delta=','eta=','theta=')));a={};exec(compile(raw,str(src),'exec'),a)
iv=mp.iv;iv.dps=50; f=(1+iv.sqrt(5))/2; r2=iv.sqrt(2);r6=iv.sqrt(6)
V=[[[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],list(product((-1,1),repeat=3)),[[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]],list(product((-1,1),repeat=3))+[(0,x/f,y*f) for x,y in product((-1,1),repeat=2)]+[(x/f,y*f,0) for x,y in product((-1,1),repeat=2)]+[(x*f,0,y/f) for x,y in product((-1,1),repeat=2)],[(0,x,y*f) for x,y in product((-1,1),repeat=2)]+[(x,y*f,0) for x,y in product((-1,1),repeat=2)]+[(x*f,0,y) for x,y in product((-1,1),repeat=2)]]
E=[]
for group in V:
    for v in group:
        d=iv.sqrt(sum(t*t for t in v));x,y,z=[t/d for t in v]
        E.append([x,y,z,(x*x-y*y)/r2,(x*x+y*y-2*z*z)/r6,r2*x*y,r2*x*z,r2*y*z])
assert len(E)==50
# Independent blockwise inverse square root; exact zeros outside blocks
# follow from sign permutations and tetrahedral third moment. Verify enclosures.
blocks=[[0,7],[1,6],[2,5],[3],[4]]
def whiten(E,blocks):
    G=[[sum(x[i]*x[j] for x in E) for j in range(8)] for i in range(8)]
    for i in range(8):
        for j in range(8):
            if not any(i in b and j in b for b in blocks):assert 0 in G[i][j]
    R=[[iv.mpf(0) for j in range(8)] for i in range(8)]
    for b in blocks:
        i=b[0]; x=G[i][i]
        if len(b)==1:R[i][i]=1/iv.sqrt(x);continue
        j=b[1];z=G[j][j];y=G[i][j];d=iv.sqrt(x*z-y*y);s=iv.sqrt(x+z+2*d);den=(x+d)*(z+d)-y*y
        R[i][i]=s*(z+d)/den;R[j][j]=s*(x+d)/den;R[i][j]=R[j][i]=-s*y/den
    return [[sum(x[k]*R[k][j] for k in range(8)) for j in range(8)] for x in E],G
EG,G=whiten(E,blocks); EI,GI=whiten(E[-12:],[[i] for i in range(8)])
print('Gram diagonals', [str(G[i][i].mid) for i in range(8)])
print('Gram cross pairs',[str(G[i][j].mid) for i,j in [(0,7),(1,6),(2,5)]])
C=sp.Matrix(a['C'].astype(int));L=sp.Matrix(a['Lface'].astype(int));P=sp.eye(20)-C*(C.T*C).inv()*C.T;Ps=[P*(5*sp.eye(20)-L)/2,P*(L-3*sp.eye(20))/2]
CE=[[sum(EI[k][j] for k in range(12) if C[i,k]) for j in range(8)] for i in range(20)]
X=[[sum(CE[i][k]*EG[j][k] for k in range(8)) for j in range(50)] for i in range(20)]
mid=np.array([[float(t.mid) for t in row] for row in X]);print('native chart max error',np.max(abs(mid-a['C']@a['Plinear'])))
for name,P in zip(('P3','P5'),Ps):
    Pn=np.array(P,float); Pi=[[iv.mpf(int(x.p))/int(x.q) for x in list(P.row(i))] for i in range(20)]
    lower=[]
    for i in range(50):
        for j in range(i,50):
            # choose witness component using midpoint; sign certificate uses only intervals.
            k=int(np.argmax(abs(Pn@(mid[:,i]*mid[:,j])))); v=sum(Pi[k][l]*X[l][i]*X[l][j] for l in range(20));assert v.a>0 or v.b<0
            lower.append(float(abs(v).a))
    print(name,'all',len(lower),'monomials certified, minimum lower bound approx',min(lower))
print('PASS')
