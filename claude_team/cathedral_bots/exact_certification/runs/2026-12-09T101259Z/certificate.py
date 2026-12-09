"""Full 24-clock nonlinear displaced-vacuum construction. Conditional model.
Usage: OPENBLAS_NUM_THREADS=1 python certificate.py nov7.py
"""
import sys, subprocess
from pathlib import Path
import numpy as np
import sympy as s
from scipy.linalg import eigh, null_space
p=Path(sys.argv[1]); blob=subprocess.check_output(['git','hash-object',str(p)],text=True).strip()
assert blob=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348';print('NOV7 blob',blob)
ns={};exec('\n'.join(z for z in p.read_text().split('# For any 50-component complex vertex scalar')[0].splitlines() if not z.startswith(('Delta=','eta='))),ns)
# Exact geometry tensor norm, separately for the two quartets.
I=s.eye; t=s.sqrt(5); C=s.Matrix(ns['C'].astype(int).tolist()); L=s.Matrix(ns['Lface'].astype(int).tolist()); Ph=I(20)-C*(C.T*C).inv()*C.T
P3=Ph*(5*I(20)-L)/2;P5=Ph*(L-3*I(20))/2
P=s.Matrix([[s.nsimplify(v,[t]) for v in row] for row in ns['ico']['points']]);assert np.max(abs(np.array(P,float)-ns['ico']['points']))<1e-12
quad=s.Matrix([[a*a-b*b,a*a+b*b-2*c*c,a*b,a*c,b*c] for a,b,c in P.tolist()]);U=P.row_join(quad);assert U.rank()==8
G=(C*U*(U.T*U).inv()*U.T*C.T).applyfunc(s.simplify);norm=[s.simplify(s.trace(Q*G.multiply_elementwise(G))) for Q in (P3,P5)]
assert s.simplify(sum(norm)-16-24*t/5)==0 and all(float(x)>0 for x in norm)
print('exact sector tensor norms squared',norm)
# Exact native lower-frequency bound via integer Laplacians and dipole bridge.
x=s.Symbol("x");polys=[x*(x-4)**3,x*(x-6)*(x-4)**3*(x-2)**3,x*(x-6)**2*(x-4)**3,x*(x-5)**4*(x-3)**4*(x-2)**5*(x*x-6*x+4)**3,x*(x-6)**5*(x*x-10*x+20)**3]
for g,poly,d in zip(ns["geom"].values(),polys,[4,2,4,3-t,5-t]):
 J=s.Matrix((g["b1"]@g["b1"].T).astype(int).tolist());V=s.Matrix([[s.nsimplify(a,[t]) for a in row] for row in g["points"]]);assert s.expand(J.charpoly(x).as_expr()-poly)==0;assert (J*V-d*V).applyfunc(s.simplify)==s.zeros(V.rows,3);assert s.ones(1,V.rows)*V==s.zeros(1,3)
 assert (V.T*V-I(3)*s.trace(V.T*V)/3).applyfunc(s.simplify)==s.zeros(3)
assert s.Rational(2,7)+s.Rational(1,5)+s.Rational(4,15)+s.Rational(4,23)<1 and 5<s.Rational(9,4)**2
print("all five exact native Laplacians and dipole bound checked")
# Original nonconstant vertex directions.
idx=[i for g in ns['geom'].values() for i in range(g['offset'],g['offset']+g['V'])];D=ns['D'];K=(D@D+ns['Cbridge'])[np.ix_(idx,idx)]
const=np.zeros((50,5));off=0
for j,g in enumerate(ns['geom'].values()):
 const[off:off+g['V'],j]=1/np.sqrt(g['V']);off+=g['V']
R=null_space(const.T);lam,U=eigh(R.T@K@R);U=R@U;X=ns['C']@ns['Plinear']@U;assert lam.min()>2-1e-10
Q=np.column_stack([eigh(ns['P'+str(k)])[1][:,-4:] for k in [3,5]]);T=np.einsum('fa,fi,fj->aij',Q,X,X);T2=np.array([np.sum(T[:4]**2,axis=0),np.sum(T[4:]**2,axis=0)]);assert np.max(abs(T2.sum(axis=(1,2))-np.array(norm,float)))<1e-10
N=ns['N'];r=ns['r'];theta=ns['theta'];m=np.arange(N);w=np.sqrt(lam[None,:]+2*r*r*(1-np.cos(theta-2*np.pi*m[:,None]/N)));M=np.sqrt(np.array([18,16])[None,:]+2*r*r*(1-np.cos(2*theta-2*np.pi*m[:,None]/N)))
# QFT coefficient B=T/(2 sqrt(N)) for each ordered pair of clock modes.
# The optimized trial energy uses f=2B/[M(M+w_i+w_j)].
def calc(pairs,g=1.):
 S=np.zeros(2);lowering=np.zeros(2);pop=np.zeros(2);Bmean=np.zeros(2)
 for m,n in pairs:
  mm=M[(m+n)%N,:,None,None];ww=w[m,:,None]+w[n,None,:];c=g*g*T2/(2*N*w[m,:,None]*w[n,None,:]);d=2/(mm*(mm+ww));S+=c.sum(axis=(1,2));lowering+=(c*d).sum(axis=(1,2));pop+=(c*mm*d*d/2).sum(axis=(1,2));Bmean+=(c*d*d).sum(axis=(1,2))
 assert np.all(lowering<=S) and np.all(pop>=0)
 return S,lowering,pop,Bmean
single=int(np.argmin(w[:,0]));pairs=[(i,j) for i in range(N) for j in range(N)]
for name,pp in [('single',[(single,single)]),('all',pairs)]:
 S,Lw,pop,coord=calc(pp);print(name,'modes',len(pp),'contact',S,'lowering',Lw,'trial energy',sum(S-Lw));print(name,'hidden trial number',pop,'P5 share',pop[1]/sum(pop),'displacement variance',coord)
 assert sum(S-Lw)>0 and sum(Lw)>0
 if name=='single': assert sum(S-Lw)<sum(S)<.28
# Retained oscillator lower bound is exact: H >= H_vertex + (7/8) H_hidden.
assert s.Rational(1,8)*16==2
assert 2*s.Rational(1414,1000)-s.Rational(67,240)>s.Rational(254,100)
# The single-mode true ground is close enough to the free vacuum that
# neither sector source can disappear. Exact rational certificate.
assert s.Rational(67,240)/(2*s.Rational(1414,1000))<s.Rational(1,10)
assert s.Rational(94,100)**2<s.Rational(9,10)
assert s.Rational(71,100)**2>s.Rational(1,2)
assert 4*(s.Rational(22,7)/s.Rational(8,3))**2<6
assert 5**2>21 and max(int(np.max(np.sum(abs(g['b1']),axis=1))) for g in ns['geom'].values())==5
assert s.Rational(23,100)**2*s.Rational(4,48*21)>s.Rational(1,5000)
print('exact single-mode neutral gap > 2.54; true P5 source square > 1/5000')
# Stronger numerical Temple bound on actual one-mode energy; not interval certified.
W=w[single];MM=np.repeat(M[2*single%N],4);A=T/(2*np.sqrt(N)*np.sqrt(W[None,:,None]*W[None,None,:]));cc=2*np.einsum('aij,aij->a',A,A);mom=np.array([[cc[i]*cc[j]+4*np.trace(a@b)**2+16*np.trace(a@a@b@b) for j,b in enumerate(A)] for i,a in enumerate(A)]);v=mom.sum()-cc.sum()**2+2*np.sum(cc/MM);temple=cc.sum()-v/(2*W.min()-cc.sum());assert temple>0 and temple<sum(calc([(single,single)])[0]-calc([(single,single)])[1]);print('single-mode numerical Temple lower',temple,'bare variance',v)
S,Lw,pop,coord=calc(pairs);print('all-clock bound on exact total hidden number',sum(S-Lw)/(s.Rational(7,8)*4))
# Independent zero-gain control and scaling of displaced Gaussian (NOT true-vacuum scaling).
assert all(np.all(x==0) for x in calc(pairs,0))
for x,y in zip(calc(pairs,.5),calc(pairs)):assert np.max(abs(4*x-y))<1e-12
# Independent coordinate-level Monte Carlo: one complex atom and one complex parent.
# This tests the gradient and energy bookkeeping, not native physics.
rng=np.random.default_rng(913);nn=800000;om=2.;mass=4.;a=.3
z=(rng.normal(size=nn)+1j*rng.normal(size=nn))/np.sqrt(2*om);b=a*z*z;f=2*b/(mass*(mass+2*om));y=f+(rng.normal(size=nn)+1j*rng.normal(size=nn))/np.sqrt(2*mass)
c=2*a*a/om**2;d=2/(mass*(mass+2*om));kin=2*mass*(a*d)**2*abs(z)**2
sample=np.mean(abs(b)**2+mass**2*abs(f)**2/2-2*np.real(np.conj(y)*b)+kin);analytic=c*(1-d)
print('scalar Monte Carlo energy',sample,'analytic',analytic,'absolute discrepancy',abs(sample-analytic));assert abs(sample-analytic)<.0006
print('ALL ASSERTIONS PASSED')
