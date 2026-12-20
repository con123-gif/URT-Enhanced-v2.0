"""Retain ALL simple cycles not spanned over Q by strictly shorter cycles.
No ordering is used to select among tied lengths. Input graph must be connected.
When full rank has not been reached by length five, report that as unresolved.
"""
import numpy as np, math, csv, sys
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
def rings(G,n):
    def extend(path):
        a=path[0]
        if len(path)==n-1:
            for k in G[a]&G[path[-1]]:
                if k>path[1] and k not in path:yield path+[k]
            return
        for k in G[path[-1]]:
            if k>a and k not in path:yield from extend(path+[k])
    for i in range(len(G)):yield from extend([i])
def reduce_row(row,basis):
    while row:
        m=max(row)
        if m not in basis:return row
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
    return row
def test(tag,f):
    if tag.endswith('.npz'):
        data=np.load(tag);V=len(data['P']);edges=sorted(tuple(sorted(map(int,e))) for e in data['E'])
        tag='upstream'
    else:
        P=np.loadtxt(tag+'.csv',delimiter=',')
        edges=sorted(cKDTree(P).query_pairs(1+1e-9));V=len(P)
    E=len(edges);ix={e:i for i,e in enumerate(edges)}
    G=[set() for i in range(V)]
    for a,b in edges:G[a].add(b);G[b].add(a)
    def mat(rows,cols):
        return coo_matrix(([x for r in rows for x in r.values()],([i for i,r in enumerate(rows) for j in r],[j for r in rows for j in r])),shape=(len(rows),cols),dtype=np.int64).tocsr()
    B=mat([{i:-1,j:1} for i,j in edges],V)
    assert connected_components(B.T@B,directed=False)[0]==1
    basis={};rows=[]
    for n in range(3,6):
        added=[];count=0
        for c in rings(G,n):
            count+=1
            row={ix[min(i,j),max(i,j)]:1 if i<j else -1 for i,j in zip(c,c[1:]+c[:1])}
            if reduce_row(row.copy(),basis):added.append(row)
        for orig in added:
            r=reduce_row(orig.copy(),basis)
            if r:basis[max(r)]=r
        rows.extend(added)
        D=mat(rows,E)
        assert (D@B).nnz==0
        assert len(basis)<=E-V+1
        val=[tag,V,E,n,count,len(added),len(rows),E-np.count_nonzero(D.getnnz(axis=0)),len(basis),E-V+1-len(basis)]
        print(*val,flush=True);f.writerow(val)
        if len(basis)==E-V+1:break
    if len(basis)!=E-V+1:print('lengths above five unresolved')
if __name__=='__main__':
    extra=sys.argv[1:]
    with open('upstream.csv' if extra else 'shortest.csv','w',newline='') as out:
        f=csv.writer(out)
        f.writerow(['tag','vertices','edges','length','tested','kept','total_kept','uncovered_links','rank','extra_nullity'])
        for tag in extra or ['points','reverse']:test(tag,f)
