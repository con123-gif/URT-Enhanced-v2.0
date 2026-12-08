"""R joint additive binding: exact input enclosures and residual budgets.
Run OPENBLAS_NUM_THREADS=1 python certificate.py ORIGINAL_REPO_ROOT
"""
import sys,pathlib,hashlib,math
from fractions import Fraction
from collections import Counter
from math import lcm
import numpy as np, sympy as sp, networkx as nx
from mpmath import iv
from scipy.linalg import eigh,cholesky
from scipy.sparse.linalg import LinearOperator,eigsh
iv.dps=40
root=pathlib.Path(sys.argv[1])/'research_archive'
p=root/'2026-11-15_q125_native_hidden_charged_join/Q125_NATIVE_WEDGE_CHARGED_COUPLING.py';q=root/'2026-11-14_q101_moving_arf/MOVING_ARF_DERIVATION.py';r=root/'2026-11-14_q124_charged_barrier_extension/Q124_NATIVE_CHARGED_BARRIER.py'
for f in (p,q,r):print(f.name,hashlib.sha256(f.read_bytes()).hexdigest(),flush=True)
s=q.read_text();old={};exec(s.split('# Exact enumeration:')[0],old);exec(s[s.index('# Exact native hidden face geometry.'):s.index('# All-five geometry:')],old);exec(s[s.index('# Exact Iico Iico^T'):s.index('Pl=sp.simplify(P3v+P5v)')+len('Pl=sp.simplify(P3v+P5v)')],old)
charge={};exec(r.read_text().split('W=words@xyz')[0],charge)
s=p.read_text();d=dict(old=old,charge=charge,math=math,np=np,sp=sp,lcm=lcm,Counter=Counter,Fraction=Fraction);exec(s[s.index('V=old["v"]'):s.index('# Q124 U96 links')],d)
allowed=[]
for i,w in enumerate(charge['words']):
 a=int(sum(w[j]*w[k] for j,k in old['edges']))+10;b=int(sum(w))*(1-2*((i>>12)&1));lo=1000*a+min(1618*b,1619*b);hi=1000*a+max(1618*b,1619*b)
 assert (a==b==0) or lo>0 or hi<0
 if hi<=0:allowed.append(i)
assert allowed==d['masks'] and charge['edges']==old['edges']
G=nx.Graph();G.add_nodes_from(range(444));G.add_edges_from(k for k,v in d['jfield'].items() if v!=(0,0));c=sorted(next(x for x in nx.connected_components(G) if len(x)==210));n=len(c);ix={x:i for i,x in enumerate(c)}
def rat(x):
 x=sp.Rational(x);return iv.mpf(int(x.p))/int(x.q)
def mid(x):
 z=(float(x.a)+float(x.b))/2;assert x.a>=iv.mpf(z)-iv.mpf('1e-12') and x.b<=iv.mpf(z)+iv.mpf('1e-12');return z
r5=iv.sqrt(5);H=np.zeros((n,n),complex);label=sys.argv[2] if len(sys.argv)>2 else 'R';axes=[];spin=[]
if label=='L':
 for i in c:
  v=[rat(a)+(1+r5)*rat(b)/2 for a,b in charge['Wcoef'][d['masks'][i]]];norm=iv.sqrt(sum(x*x for x in v));a=[x/norm for x in v];axes.append(a);x,y,z=a
  if z.a>=0:spin.append([iv.mpc(iv.sqrt((1+z)/2)),iv.mpc(x,y)/iv.sqrt(2*(1+z))])
  else:spin.append([iv.mpc(x,-y)/iv.sqrt(2*(1-z)),iv.mpc(iv.sqrt((1-z)/2))])
for (i,j),(a,b) in d['jfield'].items():
 if i not in ix or j not in ix or (a,b)==(0,0):continue
 i,j=ix[i],ix[j];u=iv.mpc(1)
 if label=='L':u=sum(iv.mpc(v.real,-v.imag)*w for v,w in zip(spin[i],spin[j]))/iv.sqrt((1+sum(v*w for v,w in zip(axes[i],axes[j])))/2)
 z=iv.mpc(0,rat(a)+r5*rat(b))*u;H[i,j]=complex(mid(z.real),mid(z.imag));H[j,i]=H[i,j].conjugate()
D=[];V=np.zeros(n);Ppair=np.zeros((n,n));w=[0]
for sector,mu in [(3,18),(5,16)]:
 P=old['P'+str(sector)];basis=[]
 for v in P.columnspace():
  for u in basis:v-=u*(u.dot(v)/u.dot(u))
  basis.append(v)
 assert len(basis)==4 and sum((u*u.T/u.dot(u) for u in basis),sp.zeros(20))==P
 g=np.array([[mid((rat(sum(u[k]*d['fa'][i][k] for k in range(20)))+r5*rat(sum(u[k]*d['fb'][i][k] for k in range(20))))/(d['D']**2*iv.sqrt(rat(u.dot(u))))) for u in basis] for i in c]);om=mid(iv.sqrt(mu));assert abs(g).max()<10
 V+=(.25-.5/mu)*np.sum(g*g,axis=1);Ppair-=g@g.T/mu;D.append((g[None]-g[:,None])/np.sqrt(2*om**3));w.extend([om]*4)
D=np.concatenate(D,axis=2);w=np.array(w);m=len(w);Ppair+=V[:,None]+V[None,:]
t=np.sum(D*D,axis=2)/2;assert t.max()<.99
S=np.ones_like(t);term=S.copy()
for j in range(1,21):term*=(-t/j);S+=term
F=np.empty((m,m,n,n));F[0,0]=S
for a in range(1,m):
 F[a,0]=D[:,:,a-1]*S;F[0,a]=-F[a,0]
 for b in range(1,m):F[a,b]=((a==b)-D[:,:,a-1]*D[:,:,b-1])*S
# IEEE binary64 conditional error estimates; deliberately conservative.
def nf(x):return float(np.sqrt(np.sum(x.real*x.real+x.imag*x.imag)))*(1+1e-8)+1e-14
def err(a,b):return (1e-12 if a.shape[-1]<=210 else 1e-11)*nf(a)*nf(b)
def herm(x):return (x+x.conj().T)/2
e,Q=eigh(H);B=Q*np.sqrt(abs(e));K=herm(B@B.conj().T);H2=H@H;K2=K@K
kb=err(B,B.conj().T)+1e-12;he=2*n*1e-12;hn=float(np.max(np.sum(abs(H),axis=1)))+1e-8
ke=math.sqrt(nf(K2-H2)+err(K,K)+err(H,H)+kb*(2*nf(K)+kb)+he*(2*nf(H)+he)+1e-10)+kb
fe=1e-8;ve=1e-8
Ablocks=F*K;Ak=herm(Ablocks.transpose(0,2,1,3).reshape(m*n,m*n));P2=herm((F*H2).transpose(0,2,1,3).reshape(m*n,m*n));ae=ke+m*fe*nf(K)+1e-10;pe=he*(2*hn+he)+err(H,H)+m*fe*nf(H2)+1e-10
G2=herm(P2-Ak@Ak);ge=pe+ae*(2*hn+ae)+err(Ak,Ak)+1e-9;A=Ak+np.diag((V[None]+w[:,None]).ravel());aerr=ae+ve+1e-12
_,Q=eigh(A,subset_by_index=[0,0]);v=Q[:,0];upper=float(np.vdot(v,A@v).real/np.vdot(v,v).real)+aerr+1e-7
gap=math.floor((8+float(V.min())-ve-upper)*1000)/1000-.001;assert gap>0
T=herm(A-G2/gap);te=aerr+ge/gap+1e-8;lam=float(eigh(T,subset_by_index=[0,0],eigvals_only=True)[0]);ell=math.floor((lam-.005)*1000)/1000
C=cholesky(T-ell*np.eye(m*n),lower=True);cr=nf(C@C.conj().T-(T-ell*np.eye(m*n)))+err(C,C.conj().T)+1e-8;lower=ell-cr-te
print('SINGLE',label,n,'K_error',ke,'H_norm',hn,'lower',lower,'upper',upper,'raw',lam,'errors',ae,ge,te,cr,flush=True)
def vac(x):
 X=x.reshape(n,n);return (Ablocks[0,0]@X+X@Ablocks[0,0]+Ppair*X).ravel()
_,Z=eigsh(LinearOperator((n*n,n*n),matvec=vac,dtype=complex),k=1,which='SA',tol=2e-9,v0=np.exp(1j*np.arange(n*n)*np.sqrt(3)))
def act(x):
 X=x.reshape(m,n,n);return (np.array([sum(Ablocks[a,b]@X[b]+X[b]@Ablocks[b,a] for b in range(m)) for a in range(m)])+(Ppair[None]+w[:,None,None])*X).ravel()
x=np.zeros((m,n,n),complex);x[0]=Z[:,0].reshape(n,n);x=x.ravel();x/=np.linalg.norm(x);bs=[];ys=[]
for j in range(4):
 bs.append(x);ys.append(act(x));B=np.stack(bs);Y=np.stack(ys);ee,v=eigh(herm(B.conj()@Y.T));trial=v[:,0]@B;x=v[:,0]@Y-ee[0]*trial
 for _ in range(2):x-=(B.conj()@x)@B
 x/=np.linalg.norm(x)
ray=float(np.vdot(trial,act(trial)).real/np.vdot(trial,trial).real);X=trial.reshape(m,n,n);de=sum(err(Ablocks[a,b],X[b])+err(X[b],Ablocks[b,a]) for a in range(m) for b in range(m));assert de<1e-7
pairupper=ray+2*ae+ve+1e-6
print('PAIR',label,'rayleigh',ray,'upper',pairupper,'binding_lower',2*lower-pairupper,'dot_error_budget',de,flush=True)
assert 2*lower>pairupper
print('CONDITIONAL BINDING MARGIN PASSED',label)
