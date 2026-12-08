"""Nonflat trial external field in neutral pair rotor, R+L equal prepared sectors.
No external bare curvature; minimize within the compact internal edge torus.
Run OPENBLAS_NUM_THREADS=1 python -u alignment.py ROOT contact
"""
from pathlib import Path
exec(Path(__file__).with_name('pair.py').read_text().split("if kind=='contact':\n    one=build(1)")[0])
from scipy.optimize import minimize_scalar
H0,lens,potential,dip,a,b,dw,ph=build(2);N=len(lens)
paths=[(x,) for x in sorted(nodes)]
for l in range(2):paths += [p+(z,) for p in paths if len(p)==l+1 for z in nb[p[-1]] if z not in p]
rr=[];cc=[];vv=[]
for k,p in enumerate(paths):
    for u,v in zip(p,p[1:]):
        e,s=edgeno[u,v];rr.append(k);cc.append(e);vv.append(s)
P=coo_matrix((vv,(rr,cc)),shape=(N,len(i))).tocsr();C=P[b]-P[a]
assert np.all(np.asarray(abs(C).sum(axis=1)).ravel()==4)
Binc=coo_matrix((np.r_[-np.ones(len(i)),np.ones(len(i))],(np.r_[i,j],np.r_[np.arange(len(i)),np.arange(len(i))])),shape=(n,len(i))).tocsr()
assert (Binc@C.T).nnz==0
# Native wedge circulation check over exact radical coefficients (not float tolerance).
from fractions import Fraction
je=list(d['jfield'].values()); exact=[]
for q in range(C.shape[0]):
    row=C.getrow(q);exact.append(tuple(sum(Fraction(je[k][t])*int(s) for k,s in zip(row.indices,row.data)) for t in (0,1)))
print('exact nonzero circulation',sum(x!=(0,0) for x in exact),'of',len(exact));assert sum(x!=(0,0) for x in exact)==sum(abs(dw)>1e-10)
assert np.max(abs(C@J-dw),initial=0)<1e-12
# Actual positive line phase on oriented native graph; using principal link branch
# only chooses interpolation. Exact endpoints and gauge identity are independent of lift.
berry=-np.angle(U);assert np.max(abs(np.exp(1j*(C@berry))-ph[:,1]))<1e-12
# R/L both use uniform contact kinetic, conditional equal occupation of neutral pairs.
E=kappa=1/26;B=H0+diags(E*lens+potential)
def calc(A,chi,needgrad=False):
    z=-kappa/2*ph[:,chi]*np.exp(1j*(C@A));M=B+coo_matrix((np.r_[z,z.conj()],(np.r_[a,b],np.r_[b,a])),shape=(N,N)).tocsr()
    ev,u=eigsh(M,k=1,which='SA',tol=1e-11,v0=np.ones(N,dtype=complex)/np.sqrt(N));u=u[:,0]
    assert np.linalg.norm(M@u-ev[0]*u)<1e-8
    g=C.T@(2*np.real(u[a].conj()*1j*z*u[b])) if needgrad else None
    return ev[0],g
zero=np.zeros(len(i));r,gr=calc(zero,0,True);l,gl=calc(zero,1,True);g=gr+gl
print('zero',r,l,'gradient norms',np.linalg.norm(gr),np.linalg.norm(gl),'Gauss divergence',np.linalg.norm(Binc@g));assert np.linalg.norm(Binc@g)<1e-12
# Exact L-only minimizer: cancel native line holonomy. R has nonpositive hopping.
r2,_=calc(-berry,0);l2,_=calc(-berry,1);assert abs(l2-r)<1e-10 and abs(r2-l)<1e-10
print('cancel endpoint',r2,l2)
for t in [0,.125,.25,.375,.5,.625,.75,.875,1]:
    er,_=calc(-t*berry,0);el,_=calc(-t*berry,1);print('alignment',t,er,el,er+el,flush=True)
# Distinct descent direction calculated from conserved edge current, if nonzero.
if np.linalg.norm(g)>1e-10:
    v=-g/np.linalg.norm(g)
    for t in [.01,.1,.5,1]:
        er,_=calc(t*v,0);el,_=calc(t*v,1);print('gradient descent',t,er+el,'change',er+el-r-l,flush=True)
    ep=sum(calc(.001*v,c)[0] for c in [0,1]);em=sum(calc(-.001*v,c)[0] for c in [0,1]);assert abs((ep-em)/.002+np.linalg.norm(g))<1e-8
# Gradient gauge test with fixed bit vertex profile.
f=np.array([int(m)&1 for m in masks]);A=Binc.T@f;er,_=calc(A,0);el,_=calc(A,1);assert abs(er-r)+abs(el-l)<1e-10
print('PASS alignment')
