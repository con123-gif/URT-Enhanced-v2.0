"""Exact F3 rank of constant-link and seam cochains after tree gauge."""
import numpy as np
from bounds import graph,D

def r3(A):
    A=A.copy()%3;k=0
    for j in range(A.shape[1]):
        ix=np.flatnonzero(A[k:,j]);
        if not len(ix):continue
        i=k+ix[0];A[[k,i]]=A[[i,k]];p=(A[k]*int(A[k,j]))%3
        A=(A-A[:,j,None]*p[None,:])%3;A[k]=p;k+=1
        if k==len(A):break
    return k

def calc(nt,ns):
    sites,edges,ap,C,G=graph(nt,ns);n=len(sites);e=n*11;ii=np.arange(e)//11;jj=edges.ravel();a=np.arange(e)%11
    adj=[[] for _ in sites];par={0:(-1,-1,0)};todo=[0];tree=[]
    for l,(i,j) in enumerate(zip(ii,jj)):adj[i].append((j,l,1));adj[j].append((i,l,-1))
    for i in todo:
        for j,l,d in adj[i]:
            if j not in par:par[j]=(i,l,d);todo.append(j);tree.append(l)
    ch=np.setdiff1d(np.arange(e),tree)
    diff=sites[ii]+D[a]-sites[jj];k=diff[:,0]//nt;tor=np.c_[k,(diff[:,1:]+k[:,None]*(nt//2))//ns]; assert not np.any(C@tor)
    Q=np.c_[np.eye(11,dtype=int)[a],tor];g=np.zeros((n,15),int)
    for i in todo[1:]:p,l,d=par[i];g[i]=g[p]-d*Q[l]
    Q=(Q+g[jj]-g[ii])%3;assert not np.any(Q[tree]);Q=Q[ch]
    h=r3(Q[:,:11]);t=r3(Q[:,11:]);u=r3(Q)
    print(nt,ns,'links',e,'chords',len(ch),'homogeneous rank',h,'flat toron rank',t,'intersection',h+t-u,'combined rank',u,'count',3**u)
    assert t==4
    if (nt,ns)==(6,2):assert (h,u)==(10,11)
    if (nt,ns)==(4,4):assert (h,u)==(11,11)
if __name__=='__main__':
    for nt,ns in [(2,2),(6,2),(4,4),(6,3)]:calc(nt,ns)
