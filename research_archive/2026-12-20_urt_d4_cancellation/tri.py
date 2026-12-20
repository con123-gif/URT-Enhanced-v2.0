import numpy as np,itertools as it
E=np.eye(4,dtype=int)
dirs=np.array([E[i]+s*E[j] for i,j in it.combinations(range(4),2) for s in (-1,1)])
index={tuple(s*u):(k,s) for k,u in enumerate(dirs) for s in (-1,1)}
T=[]
O=(0,0,0,0)
for i,u in enumerate(dirs):
    for j in range(i+1,len(dirs)):
        v=dirs[j]; w=tuple(v-u)
        if w in index:
            k,s=index[w]
            T.append(((i,1,u),(k,s,u+v),(j,-1,v)))
assert len(T)==32
ids=np.array([[i for i,s,b in t] for t in T]);sign=np.array([[s for i,s,b in t] for t in T])
mid=np.array([[b for i,s,b in t] for t in T])/2
def curl(t):
    M=np.zeros((32,12),complex)
    M[np.arange(32)[:,None],ids]=sign*np.exp(1j*(mid@t))
    return M
def K(t):
    return 2*np.eye(12)+curl(-t).T@curl(t)
def grad(t):return 2j*np.sin(dirs@t/2)
# Site readout is an average of signed incident links. In the smooth
# limit it returns the vector whose bond projections were put on edges.
def obs(t):return dirs.T*np.cos(dirs@t/2)/(3*np.sqrt(2))
def G(t):
    v=obs(t)
    return v@np.linalg.solve(K(t),v.T)
