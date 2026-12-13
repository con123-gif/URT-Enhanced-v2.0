# Conditional compact charge transfer on exact icosahedron: charge at antipodes
# to charge two at a site. Use the equal average over all shortest paths.
from h64_local_charge import G,edges,pairs
import numpy as np
import networkx as nx
E=len(edges); B=np.zeros((12,E),dtype=int)
lookup={}
for l,(u,v) in enumerate(edges):
    B[u,l]=-1;B[v,l]=1;lookup[u,v]=(l,1);lookup[v,u]=(l,-1)
flows=[]
for v,w in pairs:
    for i,j in [(v,w),(w,v)]:
        ff=[]
        for p in nx.all_shortest_paths(G,j,i):
            f=np.zeros(E,dtype=int)
            for a,b in zip(p,p[1:]):
                l,sg=lookup[a,b];f[l]+=sg
            want=np.eye(12,dtype=int)[i]-np.eye(12,dtype=int)[j];assert np.array_equal(B@f,want)
            ff.append(f)
        flows.append(np.stack(ff))
assert len(flows)==12 and all(f.shape==(10,30) for f in flows)
F=flows[0]; d=B@F[0]; a=np.arange(E)*.137; z=.3+.7j
w=np.exp(1j*F@a); S=-np.real(z*w.mean()); J=np.imag(z*w)@F/len(F); H=np.einsum('p,pi,pj->ij',np.real(z*w),F,F)/len(F)
assert np.linalg.norm(B@J-d*np.imag(z*w.mean()))<1e-14
assert np.linalg.norm(B@H-np.outer(d,np.real(z*w)@F/len(F)))<1e-14
lam=np.sin(np.arange(12)); ap=a+B.T@lam; zp=z*np.exp(-1j*d@lam); assert abs(np.real(zp*np.exp(1j*F@ap).mean())+S)<1e-14
f=np.cos(np.arange(E)); h=1e-4
energy=lambda a:-np.real(z*np.exp(1j*F@a).mean())
D1=(energy(a+h*f)-energy(a-h*f))/(2*h);D2=(energy(a+h*f)+energy(a-h*f)-2*energy(a))/h**2
assert abs(D1-J@f)<1e-7 and abs(D2-f@H@f)<1e-7
print('path flows',len(flows)*len(F),'exact divergence +1 target -1 opposite; charge-two conversion source has weight e_v+e_w; target 2e_v')
print('energy',S,'first analytic/FD',J@f,D1,'second analytic/FD',f@H@f,D2,'Ward residuals',np.linalg.norm(B@J-d*np.imag(z*w.mean())),np.linalg.norm(B@H-np.outer(d,np.real(z*w)@F/len(F))))
