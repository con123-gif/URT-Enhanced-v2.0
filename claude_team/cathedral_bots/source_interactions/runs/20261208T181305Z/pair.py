"""Gauss-invariant particle/antiparticle short-string Galerkin test on Q124/Q125.
Hypothesis: compact U(1) rotor on internal contact graph, NOT spacetime Wilson action.
Run: OPENBLAS_NUM_THREADS=1 python -u pair.py ROOT [contact|wedge]
"""
from native import *
from itertools import combinations
from collections import defaultdict
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh,cg,LinearOperator

kind=sys.argv[2] if len(sys.argv)>2 else 'contact'
# Q124 uniform discriminant L=I-D, link=1/26, diagonal degree/26;
# Q125 signed wedge Hamiltonian has no diagonal. Electric units are trial only.
if kind=='contact':
    nodes=set(range(n)); ww=np.full(len(i),1/26); diag1=np.bincount(np.r_[i,j],minlength=n)/26
else:
    nodes=max(nx.connected_components(G0),key=len); ww=abs(J);diag1=np.zeros(n)
nb={x:[] for x in nodes}; hopping={}; phaseL={}; count={}; edgeno={}
for e,(x,y) in enumerate(zip(i,j)):
    x,y=int(x),int(y)
    if x not in nodes or y not in nodes or ww[e]<1e-12:continue
    nb[x].append(y);nb[y].append(x);hopping[x,y]=hopping[y,x]=ww[e];edgeno[x,y]=(e,1);edgeno[y,x]=(e,-1)
    p=1 if kind=='contact' else 1j*np.sign(J[e]) # -H_yx/|H_yx|
    phaseL[x,y]=(p,p*U[e].conjugate());phaseL[y,x]=tuple(np.conj(phaseL[x,y]))
    count[x,y]=J[e];count[y,x]=-J[e]
print('model',kind,'vertices',len(nodes),'edges',len(hopping)//2)

def build(L):
    paths=[(x,) for x in sorted(nodes)]
    for l in range(L):
        paths += [p+(z,) for p in paths if len(p)==l+1 for z in nb[p[-1]] if z not in p]
    N=len(paths); index={p:k for k,p in enumerate(paths)}; lens=np.array([len(p)-1 for p in paths]); assert len(index)==N
    ph=np.ones((N,2),complex); w=np.zeros(N); potential=np.zeros(N); dip=np.zeros(N); rows=[];cols=[];vals=[]; endpoint=defaultdict(list)
    # First native contact bit is a fixed scalar-potential profile, not a fitted field.
    bit=lambda x: (int(masks[x])&1)-.5
    for a,p in enumerate(paths):
        x,y=p[0],p[-1];potential[a]=diag1[x]+diag1[y];dip[a]=bit(y)-bit(x)
        divergence=Counter()
        for u,v in zip(p,p[1:]):
            divergence[u]-=1;divergence[v]+=1;ph[a]*=phaseL[u,v];w[a]+=count[u,v]
        rhs=Counter({y:1,x:-1}) if x!=y else Counter()
        assert all(divergence[k]==rhs[k] for k in divergence.keys()|rhs.keys()) # Gauss law at each basis state
        assert abs(abs(ph[a])-1).max()<1e-12
        if len(p)>1:
            for q,uv in [(p[1:],p[:2]),(p[:-1],p[-2:])]:
                b=index[q]; rows.extend([a,b]);cols.extend([b,a]);vals.extend([-hopping[uv]]*2)
        if len(p)==3:endpoint[x,y].append(a)
    H0=coo_matrix((vals,(rows,cols)),shape=(N,N)).tocsr(); assert (H0-H0.T).nnz==0
    # Flux strings with common endpoints differ by the elementary bit-flip square.
    # Projected plaquette U acts between these states, and U+U* gives unit matrix element.
    ra=[];cb=[];diff=[];angles=[]
    for k,group in endpoint.items():
        for a,b in combinations(group,2):
            p,q=paths[a],paths[b]; assert len(set(p+q))==4
            # Verify square corresponds to distinct bit flips in the actual graph.
            m=[int(masks[x]) for x in (p[0],p[1],p[2],q[1])]; bits=[m[k]^m[(k+1)%4] for k in range(4)];assert bits[0]==bits[2] and bits[1]==bits[3] and bits[0]!=bits[1]
            ra.append(a);cb.append(b);diff.append(w[b]-w[a]);angles.append(ph[a].conj()*ph[b])
    ra=np.asarray(ra,int);cb=np.asarray(cb,int);diff=np.asarray(diff);angles=np.asarray(angles,complex).reshape(-1,2)
    print('length cutoff',L,'states',Counter(lens),'square transitions',len(ra),'nonzero wedge circulation',sum(abs(diff)>1e-10))
    return H0,lens,potential,dip,ra,cb,diff,angles

def run(data,E,kappa,chi):
    H0,lens,potential,dip,a,b,dw,ph=data;N=len(lens)
    c=-kappa/2*ph[:,chi];
    def mag(z):return coo_matrix((np.r_[z,z.conj()],(np.r_[a,b],np.r_[b,a])),shape=(N,N)).tocsr()
    B=H0+diags(E*lens+potential);H=B+mag(c);Hp=mag(1j*dw*c);Hpp=mag(-dw**2*c)
    # R contact (or no magnetic term) real matrix speeds eigensolves.
    real=(kappa==0 or np.max(abs(c.imag),initial=0)<1e-14)
    if real:H=H.real
    def ground(M):
        vs,us=eigsh(M,k=2,which='SA',tol=2e-10,v0=np.ones(N)/np.sqrt(N));ix=np.argsort(vs);return vs[ix],us[:,ix]
    ev,vec=ground(H);e=ev[0];u=vec[:,0];gap=ev[1]-e;assert gap>1e-10,(kind,E,kappa,chi,gap)
    res=np.linalg.norm(H@u-e*u);assert res<1e-7
    # E0 below all separated strings: compare principal submatrix QHQ, not free particles in 4D.
    ids=np.flatnonzero(lens>0);Q=H[ids][:,ids];eq=eigsh(Q,k=1,which='SA',tol=1e-9,return_eigenvectors=False)[0];assert eq>e
    # Reduced resolvent (H-e+|u><u|)^-1. Static susceptibility and magnetic curvature.
    op=LinearOperator((N,N),matvec=lambda z:H@z-e*z+u*np.vdot(u,z),dtype=np.complex128)
    def response(A):
        mu=np.vdot(u,A@u);v=A@u-u*mu
        z,info=cg(op,v.astype(complex),rtol=2e-9,atol=1e-12,maxiter=8000); assert info==0,(info,np.linalg.norm(v));r=np.linalg.norm(op@z-v);assert r<1e-6
        return mu.real,2*np.vdot(v,z).real,r
    D=diags(dip);mu,pol,rD=response(D);m,para,rA=response(Hp);dia=np.vdot(u,Hpp@u).real;curv=dia-para
    fsum=np.vdot(dip*u,H@(dip*u)-e*dip*u).real
    assert pol>=-1e-10 and fsum>=-1e-10
    print('case',E,kappa,chi,'E0',e,'gap',gap,'Qthreshold',eq,'binding',eq-e,'p0',np.vdot(u[lens==0],u[lens==0]).real,'mean_length',np.dot(lens,abs(u)**2),'dipole',mu,'polarizability',pol,'f_sum',fsum,'mag_current',m,'dia',dia,'para',para,'mag_curvature',curv,'res',res,rD,rA,flush=True)
    if kappa:
        # A direct centered finite difference is independent of the reduced-resolvent calculation.
        step=1e-3; ep=eigsh(B+mag(c*np.exp(1j*step*dw)),k=1,which='SA',tol=1e-11,return_eigenvectors=False,v0=u.astype(complex))[0];em=eigsh(B+mag(c*np.exp(-1j*step*dw)),k=1,which='SA',tol=1e-11,return_eigenvectors=False,v0=u.astype(complex))[0];fd=(ep+em-2*e)/step**2
        print('mag FD',fd,'error',fd-curv,flush=True);assert abs(fd-curv)<.003*max(1,abs(curv))
    else:assert abs(curv)<1e-12
    return e,pol,curv

if kind=='contact':
    one=build(1);two=build(2)
    # electric gap in the same dimensionless units; independent controls, no fit.
    for E in [1/26,1,2]:
        a0=run(one,E,0,0);a1=run(two,E,0,0);assert a1[0]<=a0[0]+1e-9
    for E in [1/26,1]:
        for c in [0,1]:run(two,E,1/26,c)
else:
    one=build(1);two=build(2)
    for E in [1,4,16]:
        a0=run(one,E,0,0);a1=run(two,E,0,0);assert a1[0]<=a0[0]+1e-9
    for c in [0,1]:run(two,4,1,c)
print('PASS',kind,flush=True)
