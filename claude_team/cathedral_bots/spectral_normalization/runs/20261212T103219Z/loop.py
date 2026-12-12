"""Exact Gaussian nonlinear Wilson covariance and stability on same toron chart.
Run with response.py alongside, same ROOT argument. Gaussian, not determinant Haar.
"""
from response import *
from math import gcd
F=ns['F'];B=ns['B'];g5=ns['g5'];r=ns['r'];M=ns['M'];I=np.eye(4);theta=np.pi*np.array([0,1.5,1.5,1.5]); mass(1/256)

def gradient(shape,theta):
    shape=np.array(shape);p=2*np.pi*(np.array(list(product(*[range(n) for n in shape])))+np.array([.5,0,0,0]))/shape
    A=D@(theta/shape); grad=np.zeros(11)
    for q,c in ns['pairs']:
        eu=np.exp(1j*(p@D.T+q*A));X=g5@((3*r+1-M)*I+np.einsum('jab,pj->pab',F,eu)+np.einsum('jab,pj->pab',B,eu.conj()))
        J=1j*q*np.einsum('ab,pjbc->pjac',g5,F[None]*eu[:,:,None,None]-B[None]*eu.conj()[:,:,None,None]);e=np.einsum('pab,pba->p',X,X).real/4
        gamma=(1/(e[:,None]+ns['masses']))@ns['weights'];grad-=c*np.einsum('p,pab,pjba->j',gamma,X,J).real/len(p)
    return grad

def loop(shape,m):
    shape=np.array(shape); k=2*np.pi*np.array([m,m,m,0])/shape; H,ward=Hfn(shape,(m,m,m,0),theta);g=1-np.exp(-1j*D@k);N=null_space(g.conj()[None]);C=N@np.linalg.inv(N.conj().T@H@N)@N.conj().T
    lookup={tuple(d):i for i,d in enumerate(D)};paths=[];loops=[]
    for i in range(3,11):
        j=lookup[tuple(np.r_[1,-1-D[i,1:]])]; p=np.zeros(11,complex);p[i]+=1;p[j]+=np.exp(-1j*D[i]@k)
        L=(1-np.exp(-1j*k[2]))*p
        assert abs(p@g)<1e-12 and abs(L@g)<1e-12
        paths.append(p);loops.append(L)
    paths=np.array(paths); loops=np.array(loops); row=paths.mean(axis=0)/2;R=(row@C@row.conj()).real
    period=shape[0]//gcd(int(shape[0]),m);assert period>2
    phases=np.exp(-2j*np.pi*np.arange(period)/period);L=(phases[:,None,None]*loops[None,:,:]).reshape(-1,11)
    cov=2/np.prod(shape)*(L@C@L.conj().T).real;var=np.diag(cov)
    weights=np.repeat(2/period*np.cos(2*np.pi*np.arange(period)/period)/8,8)
    linear=weights@cov@weights; nonlinear=weights@(np.exp(-.5*(var[:,None]+var[None,:]))*np.sinh(cov))@weights
    recovered=np.prod(shape)*linear/(8*abs(1-np.exp(-1j*k[2]))**2);assert abs(recovered/R-1)<1e-10
    print('LOOP',shape.tolist(),m,'period',period,'R',R,'raw V/4 variance',np.prod(shape)*linear/4,'factor',np.prod(shape)*linear/(4*R),'normalized nonlinear',np.prod(shape)*nonlinear/(8*abs(1-np.exp(-1j*k[2]))**2),'relative sine correction',nonlinear/linear-1,flush=True)

for sh,m in [([4]*4,1),([4,4,4,8],1),([8]*4,1),([8]*4,2),([12,12,12,8],1),([12,12,12,8],2)]:loop(sh,m)
for sh in [[4]*4,[8]*4,[12,12,12,8]]:
    grad=gradient(sh,theta);H,ward=Hfn(np.array(sh),(0,0,0,0),theta);ev=np.linalg.eigvalsh(H); print('UNIFORM',sh,'gradient',np.linalg.norm(grad),'min eigen',ev[0],'eigenvalues',ev.tolist(),flush=True)
sh=np.array([4]*4);minima=[];wardmax=0
for md in product(range(4),repeat=4):
    if md>(tuple((-np.array(md))%sh)) or not any(md):continue
    H,wd=Hfn(sh,md,theta);k=2*np.pi*np.array(md)/sh;g=1-np.exp(-1j*D@k);N=null_space(g.conj()[None]);ev=np.linalg.eigvalsh(N.conj().T@H@N);minima.append((float(ev[0]),md));wardmax=max(wardmax,wd)
print('ALL 4^4 nonzero transfers',len(minima),'minimum',min(minima),'negative blocks',sum(x[0]<0 for x in minima),'max ward',wardmax,flush=True)
print('PASS exact Gaussian loop and stationarity checks; seconds',time.monotonic()-start,flush=True)
