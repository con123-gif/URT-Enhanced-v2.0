import numpy as np,itertools,csv
from collections import Counter,deque
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix,bmat
from scipy.sparse.csgraph import connected_components
def check(P,tag):
    V=len(P)
    es=sorted(cKDTree(P).query_pairs(1+1e-9))
    i,j=np.array(es).T
    assert np.min(np.linalg.norm(P[i]-P[j],axis=1))>=1-1e-9
    B=[set() for u in P]
    for u,v in es:B[v].add(u)
    assert all(len(a)>=min(k,4) for k,a in enumerate(B))
    idx={e:k for k,e in enumerate(es)}
    tri=[]
    for c,back in enumerate(B):
        for a,b in itertools.combinations(sorted(back),2):
            if a in B[b]:tri.append([idx[a,b],idx[b,c],idx[a,c]])
    E=len(es);T=len(tri)
    H=coo_matrix((np.tile([1,1,-1],T),(np.repeat(np.arange(T),3),np.ravel(tri))),shape=(T,E)).tocsr()
    G=coo_matrix((np.tile([-1,1],E),(np.repeat(np.arange(E),2),np.ravel(es))),shape=(E,V)).tocsr()
    assert (H@G).nnz==0
    n,ids=connected_components(bmat([[None,abs(H).T],[abs(H),None]],format='csr'),directed=False)
    labels=Counter(ids[:E])
    iso=np.sum(H.getnnz(axis=0)==0)
    # Real rank bounds from incidence counts. Every graph cycle using an isolated
    # link needs an additional generator beyond triangles.
    lower=max(0,E-V+1-T)
    print(tag,'sites,edges,triangles,isolated edges,largest component (edges),lower bound on excess curl nullity',V,E,T,iso,max(labels.values()),lower)
    return [tag,V,E,T,iso,max(labels.values()),lower]
with open('networks.csv','w',newline='') as out:
    w=csv.writer(out)
    w.writerow(['tag','sites','edges','triangles','edges_in_no_triangle','largest_coupled_edge_component','min_nongradient_curl_nullity'])
    for tag in ['points','reverse']:
        P=np.loadtxt(tag+'.csv',delimiter=',')
        for n in [500,1000,2000,4000]:w.writerow(check(P[:n],tag))
