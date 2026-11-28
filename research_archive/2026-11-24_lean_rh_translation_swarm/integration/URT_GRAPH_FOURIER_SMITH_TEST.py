import itertools, numpy as np, json, random
rng=random.Random(20261128)
def coeff_reduce(v,p,h):
    v=list(map(int,v)); N=p**h; m=N//p
    for i in range(N-1,N-m-1,-1):
        c=v[i]
        for j in range(p-1): v[i-(p-1-j)*m]-=c
        v[i]=0
    return v[:N-m]
def gl(p,h,a):
    N=p**h
    H=np.array(list(itertools.product(range(N),repeat=a*a)),dtype=np.int64)
    det=H[:,0] if a==1 else H[:,0]*H[:,3]-H[:,1]*H[:,2]
    ok=det%p!=0
    return H[ok],det[ok]%p
def weights(det,p,nontriv):
    return np.array([1 if not nontriv or pow(int(d),(p-1)//2,p)==1 else -1 for d in det],dtype=np.int64)
def hist(H,w,C,N):
    return np.bincount((H@np.asarray(C,dtype=np.int64))%N,weights=w,minlength=N).astype(np.int64)
checks=terms=vanish=survive=0; rows=[]
for p,h,a in [(2,2,2),(2,3,2),(3,2,2),(5,2,1),(5,3,1)]:
    N=p**h; l=N//p; H,det=gl(p,h,a); H0,d0=gl(p,1,a)
    for nontriv in ([False] if p==2 else [False,True]):
        w=weights(det,p,nontriv); w0=weights(d0,p,nontriv)
        candidates=[tuple(rng.randrange(N) for _ in range(a*a)) for _ in range(12)]
        candidates += [tuple(l*rng.randrange(p) for _ in range(a*a)) for _ in range(12)]
        candidates += [tuple(l*int(i==j) for i in range(a) for j in range(a)), (0,)*(a*a)]
        for C in candidates:
            v=hist(H,w,C,N); reduced=coeff_reduce(v,p,h)
            expect=np.zeros(N,dtype=np.int64)
            if all(c%l==0 for c in C):
                C0=[c//l for c in C]; expect[::l]=hist(H0,w0,C0,p)*l**(a*a)
            else:
                assert not any(reduced); vanish+=1
            assert reduced==coeff_reduce(expect,p,h),(p,h,a,C)
            if any(reduced): survive+=1
            if nontriv and all(c%l==0 for c in C):
                D=[c//l for c in C]; d=D[0] if a==1 else D[0]*D[3]-D[1]*D[2]
                assert bool(any(reduced))==bool(d%p)
            terms+=len(H);checks+=1
    rows.append([p,h,a,len(H)])
print(json.dumps(dict(checks=checks,terms=terms,off_conductor_vanish=vanish,nonzero=survive,groups=rows)))
