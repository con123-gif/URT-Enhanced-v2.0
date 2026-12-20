"""Direct closure penalties on every simple 3,4 or 5 cycle of D4."""
from tri import *
from collections import defaultdict,Counter
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def loops(n):
    def rec(path):
        if len(path)==n:
            if path[-1] in index and path[1]<path[-1]:yield path
            return
        for e in index:
            v=add(path[-1],e)
            if v>O and v not in path:yield from rec(path+[v])
    return rec([O])
def faces(c):
    return [(*index[sub(b,a)],add(a,b)) for a,b in zip(c,c[1:]+c[:1])]
def supported(c):
    if len(c)==3:return True
    for a,b in it.combinations(range(len(c)),2):
        if b-a in (1,len(c)-1):continue
        if sub(c[a],c[b]) in index:
            return supported(c[a:b+1]) and supported(c[b:]+c[:a+1])
    return any(all(sub(q,z) in index for z in c) for q in index)
def matrix(n):
    T=list(loops(n))
    print('length',n,'cycles',len(T),'triangulations with chords or a cone',Counter(supported(c) for c in T))
    m=defaultdict(lambda:np.zeros((12,12),dtype=np.int64))
    for c in T:
        F=faces(c)
        for i,s,a in F:
            for j,t,b in F:m[sub(b,a)][i,j]+=s*t
    offsets=np.asarray(list(m.keys()))
    B=np.array(list(m.values()))
    S=dirs/np.sqrt(6)
    def tensor(q):
        return S.T@np.tensordot(-(offsets@q)**2/16,B,axes=1)@S
    k=tensor(E[0])[1,1]
    for q in [*E,*[a+b for a,b in it.combinations(E,2)]]:
        assert np.allclose(tensor(q),k*((q@q)*np.eye(4)-np.outer(q,q)))
    print('low-momentum coeff',k,'matched mass coefficient',6*k)
    def calc(t):
        H=np.tensordot(np.cos(offsets@t/2),B,axes=1)
        assert np.linalg.norm(H@grad(t))<1e-8
        return H/(3*k)
    return calc
def check(fn):
    for p in [0,np.pi/3,1.5,2.5]:
        w=2*np.pi*np.arange(256)/256
        H=[]
        for f in w:
            t=p*E[0]+f*E[3]
            G=np.linalg.inv(2*np.eye(12)+fn(t))
            H.append(obs(t)@G@obs(t).T)
        C=np.fft.ifft(H,axis=0).real
        for k in [0,1,3]:
            a=(1 if k!=3 else -1)*C[np.add.outer(np.arange(1,5),np.arange(1,5)),k,k]
            if p == 0 and k == 0:
                assert np.linalg.eigvalsh(a)[0] < -1e-10
            if p == np.pi/3 and k == 3:
                assert np.linalg.det(a[:2,:2]) < -1e-12
            print('p,component,min reflected eigenvalue,det2',p,k,np.linalg.eigvalsh(a)[0],np.linalg.det(a[:2,:2]))
if __name__=='__main__':
    fn=[matrix(i) for i in [3,4,5]]
    for t in [E[0],np.array([.1,.3,.4,.8])]:
        assert np.allclose(fn[0](t)+2*np.eye(12),K(t))
    check(fn[2])
