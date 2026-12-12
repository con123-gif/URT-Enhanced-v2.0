# Run after replay.py in same interpreter; public source verified there.
exec(open('replay.py').read())
# Only dodeca vertex band; exact moment formula in floating arithmetic.
BB=np.asarray(B,float); w0=np.linalg.eigh(BB.T@BB); WW=BB@((w0[1]/np.sqrt(w0[0]))@w0[1].T)
inds=np.arange(o,o+20); mon=[(i,j) for i in range(20) for j in range(i,20)]; n=len(mon)
P=P3+P5; coeffs=[]
for i,j in mon:
    r,s=WW[i],WW[j]; k=1 if i==j else 2
    pol=np.array([(r[a]*s[b]+s[a]*r[b])/np.sqrt(2) if a!=b else r[a]*s[a] for a,b in pairs5]);coeffs.append(k*np.outer(P@(X[:,inds[i]]*X[:,inds[j]]),pol))
coef=np.array(coeffs)
exps=np.zeros((n,20),int)
for a,(i,j) in enumerate(mon):exps[a,i]+=1;exps[a,j]+=1
for eps in (0,.001,.01,.1,1):
    u=moments(eps*A)[:,vi[inds]]; mm=np.ones((n,n),complex)
    for i in range(20):
        d=exps[None,:,i]-exps[:,None,i]; q=np.array([u[2,i].conjugate(),u[1,i].conjugate(),1,u[1,i],u[2,i]]);mm*=q[d+2]
    G=np.einsum('afi,ab,bfj->ij',coef.conj(),mm,coef,optimize=True);ev=np.linalg.eigvalsh(G);print('full expectation eps',eps,'min',ev[0],'max',ev[-1],'rank threshold 1e-10',sum(ev>1e-10),'trace',ev.sum());assert np.max(abs(G-G.conj().T))<1e-10
    if eps==0:assert sum(ev>1e-10)==8
    else:assert ev[0]>0
print('FULL CONTACT EXPECTATION PASS')
