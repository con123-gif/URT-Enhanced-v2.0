"""NOV7 composite portal low-noise response. No frozen gain used."""
import sys, hashlib, numpy as np, sympy as s
from pathlib import Path
from fractions import Fraction as F
p=Path(sys.argv[1]); raw=p.read_bytes()
assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
d={'__name__':'native','__file__':str(p.resolve())}; src=raw.decode()
exec(compile(src[:src.index('# The KMS state is a clean internal reference')],str(p),'exec'),d)
C,P3,P5,E,I=[d[k] for k in ['C','P3','P5','Eglobal','Iico']]
# Exact graph spectra and dipole carrier bounds, using native incidences.
x=s.Symbol('x'); a=s.sqrt(5)
expected=[x*(x-4)**3,x*(x-2)**3*(x-4)**3*(x-6),x*(x-4)**3*(x-6)**2,x*(x-2)**5*(x-5)**4*(x*x-6*x+4)**3*(x-3)**4,x*(x-6)**5*(x*x-10*x+20)**3]
# Check all actual integer Laplacian characteristic polynomials.
for (name,g),ex in zip(d['geom'].items(),expected):
 B=s.Matrix(g['b1'].astype(int)); poly=(B*B.T).charpoly(x).as_expr(); print(name,'spectrum polynomial',s.factor(poly))
 assert s.expand(poly-ex)==0
# Exact dipole stiffness and harmonic-centering checks.
ds=[4,2,4,3-np.sqrt(5),5-np.sqrt(5)]
gold=(1+a)/2; vals=[0,1,-1,gold,-gold,1/gold,-1/gold]; vals=list(map(s.sympify,vals))
for g,mu,mue in zip(d['geom'].values(),ds,[4,2,4,3-a,5-a]):
 L=g['b1']@g['b1'].T; assert np.linalg.norm(L@g['Pdip']-mu*g['Pdip'])<1e-12
 X=s.Matrix([[min(vals,key=lambda v:abs(float(v)-t)) for t in row] for row in g['points']]); assert np.max(abs(np.array(X,float)-g['points']))<1e-12
 assert (s.Matrix(L.astype(int))*X-mue*X).applyfunc(s.simplify)==s.zeros(g['V'],3)
 assert (s.ones(1,g['V'])*X).applyfunc(s.simplify)==s.zeros(1,3)
 gram=(X.T*X).applyfunc(s.simplify); assert gram==gram[0,0]*s.eye(3)
print('all five exact dipole eigen-identities and harmonic centering passed')
assert 2*F(1,7)+F(1,5)+F(4,15)+F(4,23)<1
# Exact hidden source trace from native C, rational P and exact ico projectors.
C0=s.Matrix(C.astype(int)); L=s.Matrix(d['Lface'].astype(int)); Id=s.eye(20)
Ph=Id-C0*(C0.T*C0).inv()*C0.T; P=[Ph*(5*Id-L)/2,Ph*(L-3*Id)/2]
B=s.Matrix(d['geom']['icosahedron']['b1'].astype(int)); V=B*B.T
lo=5-a; hi=5+a
# spectral projector onto lower triplet plus fiveplet
q=s.eye(12)
for mu in [0,6,hi]: q=q*(V-mu*s.eye(12))/(lo-mu)
q5=s.eye(12)
for mu in [0,lo,hi]: q5=q5*(V-mu*s.eye(12))/(6-mu)
xx,yy,zz=[X[:,j] for j in range(3)]
had=lambda v,w:v.multiply_elementwise(w)
H2=s.Matrix.hstack(had(xx,xx)-had(yy,yy),had(xx,xx)+had(yy,yy)-2*had(zz,zz),had(xx,yy),had(xx,zz),had(yy,zz))
assert (V*H2-6*H2).applyfunc(s.simplify)==s.zeros(12,5)
assert s.simplify((H2.T*H2).det())!=0
Q=(q+q5).applyfunc(s.simplify); G=(C0*Q*C0.T).applyfunc(s.simplify)
tr=[s.simplify(s.trace(j*G.multiply_elementwise(G))) for j in P]
assert tr==[12+24*a/5,4],tr
assert np.linalg.norm(np.array(Q,float)-I@I.T)<1e-12
print('exact unit covariance source trace factors:',tr)
# 2 <= K <= 9 on per-solid nonconstant vertices, clock adds <6.
# source Wick factors scale with covariance squared; static gains bound by 18 and 22.
assert 5<F(9,4)**2 and 4*F(22,7)**2/F(8,3)**2<6
odds=F(1,6)*F(2,15)**2*F(18,22)**2
assert odds==F(6,3025) and odds/(1+odds)==F(6,3031)
print('strict uniform odds lower bound',odds,'fraction',odds/(1+odds),float(odds/(1+odds)))
# Actual all-five portal, exact Gaussian Wick contraction across all 24 clock sites.
inds=np.concatenate([np.arange(g['offset'],g['offset']+g['V']) for g in d['geom'].values()]); K=(d['D']@d['D']+d['Cbridge'])[np.ix_(inds,inds)]
Qn=np.eye(50); off=0
for g in d['geom'].values():
 v=g['V']; Qn[off:off+v,off:off+v]-=np.ones((v,v))/v;off+=v
assert np.linalg.norm(Qn@E-E)<1e-12 and np.linalg.norm(K@Qn-Qn@K)<1e-12
_,U=np.linalg.eigh(Qn); U=U[:,-45:]; k,Vv=np.linalg.eigh(U.T@K@U); assert k.min()>2-1e-12 and k.max()<9+1e-12
Z=C@I@E.T@U@Vv
r=d['r']; N=d['N']; rng=np.random.default_rng(20261208)
def probe(angles):
 l,T=np.linalg.eigh(d['clock_laplacian'](angles,1)); l=np.maximum(l,0)
 # circular complex Gaussian with covariance K^{-1}, common scale cancels
 Gm=np.array([(Z/(k+r*r*lm))@Z.T for lm in l]);
 cov=np.einsum('tm,um,mab->tuab',T,T.conj(),Gm,optimize=True)
 L2=d['clock_laplacian'](angles,2); w=[]
 for Pj,mu in [(P3,18),(P5,16)]:
  H=2*np.einsum('ab,tuab->tu',Pj,cov**2,optimize=True)
  B=np.linalg.inv(mu*np.eye(N)+r*r*L2); val=np.trace(B@H@B).real
  assert val>0; w.append(val)
 p=w[1]/sum(w); assert p>float(odds/(1+odds))
 noise=[np.trace(np.linalg.inv(mu*np.eye(N)+r*r*L2)).real for mu in (18,16)]
 pn=noise[1]/sum(noise); assert pn>.5
 return np.array(w),p,pn
for label,angles in [('zero control',np.zeros(N)),('half turn',np.full(N,np.pi/N)),('golden archived',np.full(N,d['theta'])),('nonuniform',rng.uniform(-np.pi,np.pi,N))]:
 w,f,pn=probe(angles); print(label,'norms',*[f'{v:.12f}' for v in w],'P5 fraction',f'{f:.12f}','free history variance fraction',f'{pn:.12f}')
 phases=rng.uniform(-np.pi,np.pi,N); w2,f2,pn2=probe(angles+np.roll(phases,-1)-phases)
 assert np.max(abs(w2-w))<1e-10 and abs(f-f2)<1e-12 and abs(pn-pn2)<1e-12
print('four local gauge redistribution checks passed; all assertions passed')
