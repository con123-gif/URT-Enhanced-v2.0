import itertools as it
import sympy as s
import numpy as np
from scipy.linalg import null_space
Q=s.Rational
pairs=list(it.combinations(range(4),2)); D=[(0,*[int(j==i) for j in range(3)]) for i in range(3)]+[(1,*b) for b in it.product((0,-1),repeat=3)]
D=np.array(D); ix={tuple(d):i for i,d in enumerate(D)}; zero=np.zeros(4,int)
# Exact v61 face paths, link start, link index, orientation.
faces=[]; vertices=[]
for i,j in it.combinations(range(3),2):
 faces.append([(zero,i,1),(D[i],j,1),(D[j],i,-1),(zero,j,-1)])
 vertices.append([zero,D[i],D[i]+D[j],D[j]])
for i in range(3):
 for b in it.product((0,-1),repeat=2):
  a=list(b);a.insert(i,-1);m=ix[(1,*a)];a[i]=0;p=ix[(1,*a)]
  faces.extend([[(zero,i,1),(D[i],m,1),(zero,p,-1)],[(zero,p,1),(D[m],i,-1),(zero,m,-1)]])
  vertices.extend([[zero,D[i],D[p]],[zero,D[p],D[m]]])
L=s.eye(4);L[1:,0]=s.Matrix([Q(1,2)]*3)
def wedge(u,v):return s.Matrix([u[i]*v[j]-u[j]*v[i] for i,j in pairs])
F=s.Matrix.vstack(*[sum((wedge(L*s.Matrix(a),L*s.Matrix(b))/2 for a,b in zip(v,v[1:]+v[:1])),s.zeros(6,1)).T for v in vertices])
C0=s.zeros(27,11)
for row,face in enumerate(faces):
 for x,j,sg in face:C0[row,j]+=sg
W0=s.eye(27)/2
assert F.T*W0*F==s.eye(6) and F.T*W0*C0==s.zeros(6,11) and C0.rank()==7
# All arbitrary diagonal face weights: exact span in symmetric curvature space.
coords=list(it.combinations_with_replacement(range(6),2))
A=s.Matrix([[F[k,i]*F[k,j] for k in range(27)] for i,j in coords])
assert all(A[coords.index((i,j)),:]==s.zeros(1,27) for i,j in [(0,1),(0,2),(1,2)])
print('face frame rank',F.rank(),'optical rank',C0.rank(),'diagonal Hodge span',A.rank())
# Metric density derivative at Euclidean g=I: tr(h)/2 I - induced h on 2-forms.
def induced(h):return s.Matrix(6,6,lambda a,b:sum([h[pairs[a][0],pairs[b][0]]*int(pairs[a][1]==pairs[b][1]),h[pairs[a][1],pairs[b][1]]*int(pairs[a][0]==pairs[b][0]),-h[pairs[a][0],pairs[b][1]]*int(pairs[a][1]==pairs[b][0]),-h[pairs[a][1],pairs[b][0]]*int(pairs[a][0]==pairs[b][1])]))
H=[];labels=[]
for i,j in it.combinations_with_replacement(range(4),2):
 h=s.zeros(4);h[i,j]=h[j,i]=1;M=s.trace(h)*s.eye(6)/2-induced(h);H.append(s.Matrix([M[a,b] for a,b in coords]));labels.append((i,j))
J=s.Matrix.hstack(*H);print('metric derivative rank',J.rank(),'diagonal-representable rank',A.rank()+J.rank()-A.row_join(J).rank())
print('single metric variations represented',[(ij,A.row_join(v).rank()==A.rank()) for ij,v in zip(labels,H)])
# Exact orthogonal anisotropic DEC. All quantities per coordinate-cell volume.
t,x,y,z=s.symbols('tau x y z',positive=True); l=[t,x,y,z]
R=s.diag(*[l[i]*l[j] for i,j in pairs]);Fphys=F*R
w=[]
for i,j in it.combinations(range(1,4),2):w.append((1-(l[i]**2+l[j]**2)/(4*t*t))/(l[i]**2*l[j]**2))
for i in range(1,4):w.extend([1/(2*l[i]**2*t*t)]*8)
assert (Fphys.T*s.diag(*w)*Fphys-s.eye(6)).applyfunc(s.simplify)==s.zeros(6)
print('anisotropic orthogonal DEC identity exact')
# Hodge completion on existing faces, in physical reference coordinates.
f=np.array(F,float);c0=np.array(C0,float);P=f@f.T/2;assert np.linalg.norm(P@P-P)<1e-12
N=null_space(D.T);assert N.shape==(11,7)
def hodge(g):
 v=np.linalg.inv(g);return np.sqrt(np.linalg.det(g))*np.array([[v[i,k]*v[j,l]-v[i,l]*v[j,k] for k,l in pairs] for i,j in pairs])
def metric(g):return (np.eye(27)-P+f@hodge(g)@f.T/2)/2
# C uses midpoint link phase (equivalent to original start-link phases).
Lnum=np.array(L,float); dp=D@Lnum.T
def kernel(k,g,even):
 C=np.zeros((27,11),complex)
 for a,face in enumerate(faces):
  for x,j,sg in face:C[a,j]+=sg*np.exp(1j*k@(Lnum@x+dp[j]/2))
 E=dp*np.sinc((dp@k)/(2*np.pi))[:,None]
 gauge=2j*np.sin(dp@k/2)
 assert np.linalg.norm(C@gauge)<1e-12 and np.linalg.norm(E@(1j*k)-gauge)<1e-12
 W=metric(g);H=C.conj().T@W@C;H=H.real if even else H;N=null_space(E.conj().T);O=N.conj().T@H@N;cross=N.conj().T@H@E
 K=E.T@H@E-cross.conj().T@np.linalg.solve(O,cross)
 B=np.array([[k[i]*int(j==a)-k[j]*int(i==a) for a in range(4)] for i,j in pairs]);T=B.T@hodge(g)@B
 return np.linalg.norm(K-T)/np.linalg.norm(T),np.linalg.eigvalsh(O)[0],np.linalg.norm(K@k)/np.linalg.norm(T)/np.linalg.norm(k)
# Test full SPD perturbations, shear TT and arbitrary orientations, not chosen to match data.
gs=[np.eye(4),np.diag([1.2,.9,1.1,1.3]),np.array([[1.,0,0,0],[0,1.,.2,0],[0,.2,1.,0],[0,0,0,1.]]),np.array([[1.,.12,-.08,0],[.12,1.,.15,.03],[-.08,.15,1.,-.09],[0,.03,-.09,1.]])]
for gi,g in enumerate(gs):
 W=metric(g);G=hodge(g);assert np.linalg.norm(f.T@W@f-G)<2e-15 and np.linalg.norm(W@c0-c0/2)<2e-15
 assert abs(np.linalg.eigvalsh(W)[0]-.5*min(1,np.linalg.eigvalsh(G)[0]))<2e-15
 for even in (False,True):
  for n in (16,32,64,128):
   rows=[kernel(np.linalg.solve(Lnum.T,2*np.pi*np.array(k)/n),g,even) for k in [(1,0,0,0),(0,1,0,0),(0,1,1,0),(1,1,1,1),(1,2,-1,1)]]
   mx=max(x[0] for x in rows);mn=min(x[1] for x in rows);wa=max(x[2] for x in rows)
   assert mn>0 and wa<1e-10
   if n!=16:assert mx<old/(3 if even else 1.7)
   old=mx
   print('g',gi,'even',int(even),'N',n,'max affine error %.10e optical min %.10e Ward %.3e'%(mx,mn,wa))
print('ALL ASSERTIONS PASSED')
