"""Cycle census on the independently grown graphs. Integer elimination over Q."""
import numpy as np, csv,math
from scipy.spatial import cKDTree
def test(tag):
    P=np.loadtxt(tag+'.csv',delimiter=',')
    edges=sorted(cKDTree(P).query_pairs(1+1e-9))
    V=len(P);E=len(edges)
    ix={e:i for i,e in enumerate(edges)}
    G=[set() for i in P]
    for a,b in edges:G[a].add(b);G[b].add(a)
    def rings(n):
        def extend(path):
            a=path[0]
            if len(path)==n-1:
                for k in G[a]&G[path[-1]]:
                    if k>path[1] and k not in path:yield path+[k]
                return
            for k in G[path[-1]]:
                if k>a and k not in path:yield from extend(path+[k])
        for i in range(V):yield from extend([i])
    basis={}
    seen=set();parent=list(range(E))
    def root(i):
        while parent[i]!=i:
            parent[i]=parent[parent[i]];i=parent[i]
        return i
    def add(c):
        row={ix[min(i,j),max(i,j)]:1 if i<j else -1 for i,j in zip(c,c[1:]+c[:1])}
        seen.update(row)
        k=root(next(iter(row)))
        for j in row:parent[root(j)]=k
        while row:
            m=max(row)
            if m not in basis:
                basis[m]=row;return
            v=basis[m]
            a,b=v[m],row[m]
            if a!=1:row={i:a*x for i,x in row.items()}
            for j,y in v.items():
                z=row.get(j,0)-b*y
                if z:row[j]=z
                else:row.pop(j,None)
            if row and abs(a)!=1:
                d=math.gcd(*row.values())
                if d!=1:row={j:y//d for j,y in row.items()}
    from collections import Counter
    sets={}
    for n in [3,4,5]:
        sets[n]=list(rings(n))
    def needed(c):
        n=len(c)
        if n==3:return True
        if any(c[(j+2)%n] in G[i] for j,i in enumerate(c)):return False
        if set.intersection(*(G[j] for j in c)):return False
        return True
    for key in [3,4,5]:sets[-key]=[c for c in sets[key] if needed(c)]
    for lengths in ((3,4,5),(5,3,4),(-3,-4,-5)):
        basis.clear();seen.clear();parent[:]=range(E);L=[]
        for n in lengths:
            L.append(n)
            for c in sets[n]:add(c)
            C=Counter(root(i) for i in range(E))
            line=[tag,('reduced:' if n<0 else '')+'+'.join(str(abs(j)) for j in L),sum(len(sets[j]) for j in L),E-len(seen),max(C.values()),len(basis),E-V+1-len(basis)]
            print(*line,flush=True);writer.writerow(line)
            assert len(basis)<=E-V+1
with open('cycle_ranks.csv','w',newline='') as f:
    writer=csv.writer(f)
    writer.writerow(['network','included_lengths','cycles','uncovered_edges','largest_component','exact_rank','non_gradient_nullity'])
    for tag in ['points','reverse']:test(tag)
