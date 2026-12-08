"""Independent RWA two-body contact calculation. Hypothetical canonical complex kinetic half.|dot z|^2.
Run OPENBLAS_NUM_THREADS=1 python pair.py nov7.py
"""
import numpy as np,sys,subprocess
from pathlib import Path
from scipy.linalg import eigh
from scipy.sparse.linalg import LinearOperator,eigsh
p=Path(sys.argv[1]);assert subprocess.check_output(['git','hash-object',str(p)],text=True).strip()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
d={};exec('\n'.join(l for l in p.read_text().split('# For any 50-component')[0].splitlines() if not l.startswith(('Delta=','eta='))),d)
idx=[i for g in d['geom'].values() for i in range(g['offset'],g['offset']+g['V'])];K=(d['D']@d['D']+d['Cbridge'])[np.ix_(idx,idx)];R=d['C']@d['Plinear'];w,U=eigh(K);X=R@U;keep=np.linalg.norm(X,axis=0)>1e-10;w=w[keep];X=X[:,keep];Q=np.column_stack([eigh(d[s])[1][:,-4:] for s in ['P3','P5']]);N,r,theta=d['N'],d['r'],d['theta'];c=lambda q,k:2*r*r*(1-np.cos(q*theta-2*np.pi*k/N));W=np.sqrt(w[:,None]+c(1,np.arange(N)));T=np.einsum('fa,fi,fj->aij',Q,X,X)
for convention in [1.,2.]: # 1: per-real-field 1/sqrt(w); 2: worker benchmark 1/sqrt(2w)
    margins=[]
    for k in range(N):
        h=np.sqrt(np.repeat([18.,16.],4)+c(2,k));j=np.arange(N);l=(k-j)%N;E=(W.T[:,:,None]+W[:,l].T[:,None,:]).reshape(-1);B=(np.sqrt(2/N)*T[:,None,:,:]/(convention*np.sqrt(W.T[:,:,None]*W[:,l].T[:,None,:]))).reshape(8,-1);D=1/np.sqrt(convention*h);e0=E.min();margin=np.min(h-e0-4*D**2);margins.append(margin)
        # exact threshold-shell Gram, ordered symmetric representation. No numerical eigenspace vector selection.
        mask=abs(E-e0)<1e-10;G=B[:,mask]@B[:,mask].T;assert np.linalg.eigvalsh(G).min()>-1e-10
        if k in [0,6,12,18]:print('convention',convention,'k',k,'pair threshold',e0,'completion margin',margin,'shell Gram trace sectors',np.trace(G[:4,:4]),np.trace(G[4:,4:]),'shell rank',sum(np.linalg.eigvalsh(G)>1e-10))
        # Completing the quartic square at threshold: H-e0>=0 if margin>=0.
        # Independently use full ordered-pair Schur inertia for below-threshold probes.
        for delta in [1e-4,.1,1.]:
            z=e0-delta;g=(B/(E-z))@B.T;S=np.diag(h-z)-(D[:,None]*np.linalg.solve(np.eye(8)+g/4,g))*D[None,:];ev=np.linalg.eigvalsh(S);assert ev.min()>=min(margin+delta,0)-1e-9
    print('convention',convention,'min/max completion margin',min(margins),max(margins),'nonnegative blocks',sum(np.array(margins)>=0))
print('PASS: no physical preparation selected; two-charge normal-ordered approximation only')
