"""Conditional observation laws on native H64 and candidate C10 / native C24.
No target numbers. Python 3, numpy, scipy, sympy. Run with one BLAS thread.
"""
import itertools as it
import numpy as np
import sympy as s
from scipy.linalg import expm
from fractions import Fraction
phi=(1+np.sqrt(5))/2;r=np.pi/np.e;theta=2*np.pi/phi**2
# H64: original NOV7 pair-flip operator, exact distance lump.
words=range(64); masks=[(1<<i)|(1<<j) for i,j in it.combinations(range(6),2)]
A=np.zeros((64,64),int)
for x in words:
 for m in masks:A[x,x^m]=1
assert (A.sum(1)==15).all()
H=15*np.eye(64,dtype=int)-A
vals,counts=np.unique(np.rint(np.linalg.eigvalsh(H)).astype(int),return_counts=True)
print('H64 spectrum',list(zip(vals.tolist(),counts.tolist())))
d=[0,2,4,6]; D=np.array([[sum(A[x,y] for y in words if y.bit_count()==k) for k in d] for x in [0,3,15,63]])
assert all(np.array_equal([sum(A[x,y] for y in words if y.bit_count()==k) for k in d],D[d.index(x.bit_count())]) for x in words if x.bit_count()%2==0)
print('H64 event count lump',D.tolist())
# Kill on first return to word 0 after leaving it. All 15 exits are distance 2.
T=s.Matrix(D[1:,1:].tolist())-15*s.eye(3); b=s.Matrix(D[1:,0].tolist());z=s.symbols('z',nonnegative=True)
F=s.factor(((z*s.eye(3)-T).inv()*b)[0]); moments=[s.factor((-1)**j*s.diff(F,z,j).subs(z,0)) for j in [0,1,2]]
print('H64 excursion Laplace',F,'moments',moments,'variance',s.factor(moments[2]-moments[1]**2))
print('H64 full return Laplace',s.factor(15/(z+15)*F),'mean',s.factor(moments[1]+s.Rational(1,15)))
assert moments[0]==1 and moments[1]==s.Rational(31,15)
P=s.Matrix(D.tolist())/15; Q=P[1:,1:];b0=P[1:,0];x=s.symbols('x')
print('H64 excursion jump PGF',s.factor((x*(s.eye(3)-x*Q).inv()*b0)[0]))
for t in [.01,.1,.5,1.,2.]:print('H64 excursion survival',t,float((expm(np.array(T,float)*t)@np.ones(3))[0]))
# Exact scaled quaternion coordinates in Z[phi]/2. Integer pairs (a,b)=a+b phi.
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def neg(x):return(-x[0],-x[1])
def mul(x,y):a,b=x;c,d=y;return(a*c+b*d,a*d+b*c+b*d)
def div2(x):assert all(a%2==0 for a in x);return tuple(a//2 for a in x)
def summ(xs):return tuple(map(sum,zip(*xs)))
def dot(q,p):return summ(mul(a,b) for a,b in zip(q,p))
def qm(q,p):
 a,b,c,d=q; e,f,g,h=p
 return tuple(div2(summ(v)) for v in [(mul(a,e),neg(mul(b,f)),neg(mul(c,g)),neg(mul(d,h))),(mul(a,f),mul(b,e),mul(c,h),neg(mul(d,g))),(mul(a,g),neg(mul(b,h)),mul(c,e),mul(d,f)),(mul(a,h),mul(b,g),neg(mul(c,f)),mul(d,e))])
Z=(0,0);O=(1,0);V=(0,1);W=(-1,1)
quats=set()
for j in range(4):
 for sign in [-2,2]:quats.add(tuple((sign,0) if i==j else Z for i in range(4)))
quats.update(tuple((a,0) for a in signs) for signs in it.product([-1,1],repeat=4))
for p in it.permutations(range(4)):
 if sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))%2:continue
 for signs in it.product([-1,1],repeat=4):quats.add(tuple(tuple(signs[i]*v for v in [Z,O,V,W][p[i]]) for i in range(4)))
quats=sorted(quats);assert len(quats)==120 and all(dot(q,q)==(4,0) for q in quats)
ix={q:i for i,q in enumerate(quats)}; ident=((2,0),Z,Z,Z);g=next(q for q in quats if q[0]==V)
# Every product used in this replay exact; check order and partition.
p=ident; orbit=[]
for n in range(10):orbit.append(p);p=qm(p,g)
assert p==ident and len(set(orbit))==10
cells=[];unused=set(quats)
while unused:
 q=min(unused);f=[qm(q,p) for p in orbit];assert len(set(f))==10 and set(f)<=unused;unused-=set(f);cells.append(f)
assert len(cells)==12
order=[ix[q] for f in cells for q in f]
G=np.array([[dot(q,p)==(0,2) for p in quats] for q in quats],int)[np.ix_(order,order)]
assert (G.sum(1)==12).all() and np.array_equal(G,G.T)
B=G.reshape(12,10,12,10)[:,0,:,:]
for n in range(10):assert np.array_equal(G.reshape(12,10,12,10)[:,n,:,:],np.roll(B,n,axis=2))
Q=B.sum(2);assert (Q.diagonal()==2).all() and (Q.sum(1)==12).all() and set(Q.ravel())=={0,2}
print('C10 exact adjacency lump row',Q[0].tolist(),'CTMC cell exit hazard',12-Q[0,0])
C=[];eigs=[]
for k in range(10):
 c=np.einsum('ijn,n->ij',B,np.exp(2j*np.pi*k*np.arange(10)/10));C.append(c)
 assert np.max(abs(c-c.conj().T))<1e-12
 expected={0:[(12,1),(4*phi,3),(4*(1-phi),3),(0,5)],1:[(6*phi,2),(3,4),(-2,6)],2:[(4*phi,3),(0,5),(-3,4)],3:[(6*(1-phi),2),(3,4),(-2,6)],4:[(4*(1-phi),3),(0,5),(-3,4)],5:[(-2,12)]}[min(k,10-k)]
 es=np.repeat([v for v,m in expected],[m for v,m in expected]);eigs.append(es)
 assert np.max(abs(np.linalg.eigvalsh(c)-np.sort(es)))<1e-12
 assert np.max(abs(np.sum(abs(c)**2,1)-abs(c.diagonal())**2-20*np.cos(np.pi*k/10)**2))<1e-11
print('C10 spectrum/variance checks passed; k5 dark residual',np.max(abs(C[5]+2*np.eye(12))))
# Observation every tau; a declared protocol, not a physical clock derivation.
for tau in [.025,.1,.25,1.]:
 u=[];leak=[];rec=0.;eng=0.;trace=0.
 for k,c in enumerate(C):
  U=expm(1j*tau*c);p=abs(U)**2;u.append(p[0,0]);leak.append(np.sum(p[1:,0]));rec=max(rec,np.max(abs(p-p.T)))
  eng=max(eng,abs(np.sum(p[:,0]*(12-c.diagonal().real))-(12-c[0,0].real)))
  trace=max(trace,np.max(abs(U.diagonal()-np.mean(np.exp(1j*tau*eigs[k])))))
  assert abs(u[-1]+leak[-1]-1)<1e-12
  assert abs(u[-1]-abs(np.mean(np.exp(1j*tau*eigs[k])))**2)<1e-12
 u=np.array(u);leak=np.array(leak)
 mean=float(np.mean(1/leak[np.arange(10)!=5]));S=[float(np.mean(u**n)) for n in [1,5,25,100,1000]]
 print('C10 tau',tau,'leak k0..5',np.round(leak[:6],12).tolist(),'survival n1,5,25,100,1000',np.round(S,12).tolist(),'mean conditional gates/time',mean,mean*tau,'reciprocity/energy/trace residual',rec,eng,trace)
 assert rec<1e-12 and eng<1e-12 and trace<1e-12
 # Direct 120x120 survival, without sector decomposition. Four initial conditions.
 U=expm(1j*tau*G);K=U[:10,:10];starts=[np.eye(10)[:,0],np.ones(10)/np.sqrt(10),(-1.)**np.arange(10)/np.sqrt(10),np.exp(2j*np.pi*np.arange(10)/10)/np.sqrt(10)]
 for j,v in enumerate(starts):
  w=abs(np.fft.fft(v)/np.sqrt(10))**2; vv=v.copy()
  for n in range(1,26):
   vv=K@vv;assert abs(np.vdot(vv,vv).real-w@(u**n))<2e-12
  print('  start',j,'survival25',float(np.vdot(vv,vv).real),'survival infinity',float(w[5]))
# Native NOV7 24 clock: charge-one/two from its covariant ring Laplacian.
N=24
for charge in [1,2]:
 L=2*np.eye(N,dtype=complex)
 for j in range(N):L[(j+1)%N,j]-=np.exp(1j*charge*theta);L[j,(j+1)%N]-=np.exp(-1j*charge*theta)
 L*=r*r;E=2*r*r*(1-np.cos(charge*theta-2*np.pi*np.arange(N)/N))
 assert np.max(abs(np.sort(E)-np.linalg.eigvalsh(L)))<1e-12
 for tau in [.025,.1,.25,1.]:
  U=expm(-1j*tau*L);p=abs(U[:,0])**2; leak=sum(p[1:]);a=abs(np.mean(np.exp(-1j*tau*E)))**2
  assert abs(p[0]-a)<1e-12
  # native H64 factor commutes; norm within a retained clock site equals a, independently of history state.
  phase_asym=max(abs(p[1:]-p[:0:-1]));heat=expm(-tau*L)[:,0]
  print('C24 charge/tau',charge,tau,'leak',leak,'mean gates/time',1/leak,tau/leak,'S25',a**25,'opposite exit asym',phase_asym,'heat imag norm',np.linalg.norm(heat.imag))
print('ALL ASSERTIONS PASSED')
