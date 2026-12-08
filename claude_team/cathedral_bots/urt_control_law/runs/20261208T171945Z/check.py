"""Finite charge-two coherent pair conversion; new positive-frequency truncation.
Run OPENBLAS_NUM_THREADS=1 python check.py /path/to/original/nov7.py
"""
import sys, subprocess
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
p=Path(sys.argv[1]); assert subprocess.check_output(['git','hash-object',str(p)],text=True).strip()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
raw=p.read_text().split('# For any 50-component complex vertex scalar')[0]
ns={};exec(compile('\n'.join(l for l in raw.splitlines() if not l.startswith(('Delta=','eta='))),str(p),'exec'),ns)
assert 'Delta' not in ns and 'eta' not in ns
D=ns['D']; K=D@D+ns['Cbridge']; idx=[i for g in ns['geom'].values() for i in range(g['offset'],g['offset']+g['V'])]
R=ns['C']@ns['Plinear']; w,U=eigh(K[np.ix_(idx,idx)]); groups=[]
for i,a in enumerate(w):
    if not groups or abs(a-w[groups[-1][0]])>1e-8:groups.append([i])
    else:groups[-1].append(i)
groups=[g for g in groups if np.linalg.norm(R@U[:,g])>1e-6]
X=R@U; l=np.array([w[g[0]] for g in groups]); assert min(l)>0
B=np.column_stack([eigh(ns[P])[1][:,-4:] for P in ['P3','P5']]); N=ns['N']; r=ns['r']; theta=ns['theta']; m=np.arange(N)
# Full anisotropic Gram; all-five bridge need not have exact A5 symmetry.
T=np.einsum('fa,fi,fj->aij',B,X,X); G=np.empty((len(l),len(l),8,8)); err=0
for i,g in enumerate(groups):
    for j,h in enumerate(groups):
        t=T[:,g,:][:,:,h].reshape(8,-1); q=t@t.T; G[i,j]=q
        v=[np.trace(q[:4,:4])/4,np.trace(q[4:,4:])/4]
        err=max(err,np.linalg.norm(q-np.diag(np.repeat(v,4))))
print('scalar-Gram shortcut invalid: residual',err,'stiffness',l.tolist())
# Equal gain, contact coefficient 1/4, -Re y* h, positive-frequency
# fields normalized with 1/sqrt(2 omega). RWA: charge-two sector only.
def block(k,phase,contact=True):
    a=np.sqrt(l[:,None]+r*r*(2-2*np.cos(phase-2*np.pi*m/N)))
    M=np.sqrt(np.repeat([18,16],4)+r*r*(2-2*np.cos(2*phase-2*np.pi*k/N)))
    E=[]; Q=[]
    for j in m:
        aa=a[:,j,None]; bb=a[None,:,(k-j)%N]; E.extend((aa+bb).ravel()); Q.extend((G/(2*N*aa[:,:,None,None]*bb[:,:,None,None])).reshape(-1,8,8))
    E=np.array(E); Q=np.array(Q); order=np.argsort(E); d=[]; q=[]
    for j in order:
        if np.linalg.norm(Q[j])<1e-16:continue
        if not d or E[j]-d[-1]>1e-10:d.append(E[j]);q.append(Q[j].copy())
        else:q[-1]+=Q[j]
    ds=[]; bs=[]
    for en,gram in zip(d,q):
        ev,U=eigh(gram); assert ev.min()>-1e-12
        keep=ev>1e-13; bs.append(U[:,keep]*np.sqrt(ev[keep])); ds.extend([en]*int(keep.sum()))
    d=np.array(ds); b=np.concatenate(bs,axis=1); v=b/(2*np.sqrt(2*M[:,None]))
    return b,d,M,v
from scipy.linalg import qr
from scipy.sparse.linalg import eigsh,LinearOperator

def op(b,d,M,v,contact=True):
    diag=np.r_[M,d]
    def mv(x):
        z=x.copy()*diag[:,None] if x.ndim==2 else x.copy()*diag
        z[:8]-=v@x[8:];z[8:]-=v.T@x[:8]
        if contact:z[8:]+=.25*b.T@(b@x[8:])
        return z
    return mv

def krylov(b,d,M,v,steps,contact=True):
    # Block Krylov for initial hidden and all normalized bright pair vectors.
    X0=np.zeros((8+len(d),16));X0[:8,:8]=np.eye(8);X0[8:,8:]=b.T/np.linalg.norm(b,axis=1)
    Q,_=qr(X0,mode='economic'); W=Q.copy(); mv=op(b,d,M,v,contact)
    for _ in range(steps):
        Z=mv(W)
        for j in range(2):Z-=Q@(Q.T@Z)
        V,s,_=np.linalg.svd(Z,full_matrices=False); W=V[:,s>1e-11]
        if not W.shape[1]:break
        Q=np.column_stack([Q,W])
    H=Q.T@mv(Q);assert np.linalg.norm(H-H.T)<1e-8
    ev,U=eigh(H); R0=Q[:8]@U; C=U.T@Q.T@X0
    assert np.linalg.norm(Q.T@Q-np.eye(Q.shape[1]))<1e-8
    # finite time populations, not infinite-time limit of full system.
    t=np.linspace(0,80,401); E=np.exp(-1j*ev[:,None]*t)
    out=np.array([np.abs((R0*C[:,i])@E)**2 for i in range(16)])
    return ev,R0,out,Q.shape[1]
def propagate(b,d,M,v,order=18,contact=True):
    X=np.zeros((8+len(d),16),complex);X[:8,:8]=np.eye(8);X[8:,8:]=b.T/np.linalg.norm(b,axis=1)
    mv=op(b,d,M,v,contact); E0=np.sum(X.conj()*mv(X),axis=0).real
    out=[abs(X[:8].T)**2]; normerr=0.; energyerr=0.
    # Taylor expansion of shifted propagator, shift changes only global phase.
    # Bound ||H-5I|| <= max(abs(diag-5)) + ||v|| + .25||b||².
    bound=max(abs(np.r_[M,d]-5))+np.linalg.norm(v,2)+(.25*np.linalg.norm(b,2)**2 if contact else 0.)
    from math import factorial,exp
    tail=exp(.2*bound)*(.2*bound)**(order+1)/factorial(order+1)
    for _ in range(100):
        term=X.copy(); Y=X.copy()
        for j in range(1,order+1):
            term=(-.2j/j)*(mv(term)-5*term);Y+=term
        X=Y;out.append(abs(X[:8].T)**2)
        normerr=max(normerr,np.max(abs(np.sum(abs(X)**2,axis=0)-1)))
    energyerr=np.max(abs(np.sum(X.conj()*mv(X),axis=0).real-E0));assert normerr<1e-9 and energyerr<1e-8
    print('  propagation Taylor order',order,'bound per step',tail,'norm/energy residual',normerr,energyerr)
    return np.stack(out,axis=-1)
for phase in [theta,0.,np.pi/N]:
    k=int(round(2*phase*N/(2*np.pi)))%N;b,d,M,v=block(k,phase)
    print('phase',phase,'clock',k,'dimension',8+len(d),'cross Gram',np.linalg.norm((b@b.T)[:4,4:]))
    # Check resolvent in projected Krylov model against exact Woodbury.
    e2,R2,_,dim2=krylov(b,d,M,v,28); out2=propagate(b,d,M,v,14); out=propagate(b,d,M,v,12) if phase==theta else out2
    scale=np.diag(1/(2*np.sqrt(2*M)))
    for zz in [1j,M[0]+.5j,M[4]-.3+.5j]:
        F=(b/(zz-d))@b.T;pred=np.linalg.inv(np.diag(zz-M)-scale@F@np.linalg.inv(np.eye(8)-.25*F)@scale)
        actual=(R2/(zz-e2))@R2.T;print('  resolvent discrepancy',np.linalg.norm(pred-actual));assert np.linalg.norm(pred-actual)<1e-7
    print('  resolvent Krylov dim',dim2,'Taylor refinement discrepancy (golden only)',np.max(abs(out2-out)))
    for start in [0,4,8,12]:
        a=out2[start:start+4].mean(0);print('  initial quartet',start,'time-mean P3/P5',a[:4].sum(0).mean(),a[4:].sum(0).mean(),'final',a[:4,-1].sum(),a[4:,-1].sum())
    if phase==theta:
        control=propagate(b,d,M,v,14,False);print('  without contact P3/P5 time means',[(control[start:start+4,:4].sum(1).mean(),control[start:start+4,4:].sum(1).mean()) for start in [0,4,8,12]])
# Alternative: lowest bright charge-two energy under flux variation; min-max
# exact positivity bound from completing the hidden square. Use iterative eigensolve.
def ground(k,phase):
    b,d,M,v=block(k,phase);mv=op(b,d,M,v)
    # Schur at zero: 1/4 - 1/(8 M^2)>0, hence H positive.
    assert np.min(.25-1/(8*M*M))>0
    n=8+len(d); A=LinearOperator((n,n),matvec=mv,dtype=float)
    val,vec=eigsh(A,k=1,which='SA',tol=1e-9,maxiter=2000,v0=np.ones(n));res=np.linalg.norm(mv(vec[:,0])-val[0]*vec[:,0]);assert res<1e-7
    return val[0]
for f in np.linspace(-np.pi,np.pi,9):
    ph=f/N; k=int(round(2*ph*N/(2*np.pi)))%N;print('lowest bright at nearest clock total flux',f,k,ground(k,ph))
k=int(round(2*theta*N/(2*np.pi)))%N;eps=1e-5
print('golden nearest-sector current dE/dflux',(ground(k,theta+eps)-ground(k,theta-eps))/(2*eps*N))
print('all local assertions passed')
