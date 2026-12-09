import sys, hashlib
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from scipy.sparse import csr_matrix, eye, kron, diags
from scipy.sparse.csgraph import connected_components
from scipy.sparse.linalg import eigsh
root=Path(sys.argv[1]); ar=root/'research_archive'
p=ar/'2026-11-14_q101_moving_arf/MOVING_ARF_DERIVATION.py'; q=ar/'2026-11-14_q124_charged_barrier_extension/Q124_NATIVE_CHARGED_BARRIER.py'
def prefix(p,mark):
 s=p.read_text(); assert mark in s; ns={'__file__':str(p),'__name__':'__main__'};exec(compile(s.split(mark)[0],str(p),'exec'),ns);return ns
s=prefix(p,'# Original eight-dimensional source'); b=prefix(q,'I2=np.eye(2,dtype=complex)')
print('sources',*[hashlib.sha256(x.read_bytes()).hexdigest() for x in (p,q)])
C,Pl,W,P3,P5=[np.array(s[k],float) for k in ('C','Pl','W','P3','P5')];P=np.array(s['P3v'],float);Pp=(np.eye(12)-np.array(s['Kv'],float))/2-P
L=eigh(P)[1][:,-3:];R=eigh(Pp)[1][:,-3:];ids=b['allowed'];at=b['at'];f=(b['words'][ids]@Pl.T@C.T)**2; h3=f@P3;h5=f@P5;Y=np.einsum('vi,xv,vj->xij',L,f@C,R);E=b['H'][ids].copy();E-=E.min();sig=b['S'];axis=b['axis'][ids];frames=np.linalg.eigh(sig)[1];J=f@W@f.T/2
T=np.zeros((444,444),complex); H=T.copy()
for x,y,k in b['links']:
 i,j=at[x],at[y];z=1j*J[i,j];U=(np.eye(2)+sig[i]@sig[j])/np.sqrt(2*(1+axis[i]@axis[j]));T[i,j]=z;T[j,i]=z.conjugate()
 val=z*np.vdot(frames[i,:,1],U@frames[j,:,1]);H[i,j]=val;H[j,i]=val.conjugate()
nc,labs=connected_components(abs(T)>1e-8,directed=False);sizes=np.bincount(labs);print('components',sorted(sizes.tolist()));i=np.flatnonzero(labs==np.argmax(sizes));n=len(i);assert n==210
G=Y[i]@Y[i].transpose(0,2,1);lam,v=np.linalg.eigh(G);pr=np.einsum('aik,ajk->akij',v,v)
a=h3[i];b5=h5[i];M=a@a.T/18+b5@b5.T/16
S=np.sum(a*a,1)*(1/4-1/36)+np.sum(b5*b5,1)*(1/4-1/32)
D=E[i]+S;g=E[i]<1e-10;assert g.sum()==30
V=D[:,None]+D[None,:]-M;V0=D[:,None]+D[None,:]
minmask=np.isclose(V,V.min(),atol=1e-10,rtol=0);print('classical min',V.min(),'multiplicity',minmask.sum(),'ground pair min',np.min(V[np.ix_(g,g)]),'defect',np.min(V[~minmask])-V.min())
match=np.isclose(np.diag(M)[:,None]+np.diag(M)[None,:]-2*M,0,atol=1e-10,rtol=0)
I=eye(n,format='csr');rng=np.random.default_rng(921);v0=rng.normal(size=n*n)+1j*rng.normal(size=n*n)
for name,X,Z in [('RR',T,T),('LR',H,T),('LL',H,H)]:
 A=csr_matrix(X[np.ix_(i,i)]); B=csr_matrix(Z[np.ix_(i,i)]); K=kron(A,I,format='csr')+kron(I,B,format='csr')
 Q=K+diags(V.ravel());ev,u=eigsh(Q,k=4,which='SA',tol=2e-10,v0=v0,maxiter=10000);order=np.argsort(ev);ev=ev[order];u=u[:,order];res=np.linalg.norm(Q@u-u*ev,axis=0).max();assert res<1e-6
 mult=np.count_nonzero(ev-ev[0]<1e-8);prob=np.sum(abs(u[:,:mult])**2,axis=1).reshape(n,n)/mult;pg=prob.sum(1);j=int(np.argmax(prob.sum(0)));cond=prob[:,j]/prob[:,j].sum()
 def residue(p):return np.linalg.eigvalsh(np.einsum('a,akij->kij',p,pr))[:,-1]
 cg=cond*g;cg=cg/cg.sum();rg=residue(cg)
 ex,ux=eigsh(K+diags(V0.ravel()),k=1,which='SA',tol=2e-10,v0=v0);pn=abs(ux[:,0].reshape(n,n))**2;nullmatch=float(pn[match].sum());assert ev[0]<=ex[0]+np.max(abs(M))+1e-7
 print(name,'E',ev[0],'mult_capped',mult,'gap4',ev[-1]-ev[0],'res',res,'ground marginal',pg[g].sum(),'same',prob[match].sum(),'null_same_single_state',nullmatch,'conditioned ground weight',cond[g].sum(),'ground-conditioned largest residues',rg.tolist(),flush=True)
print('PASS')
