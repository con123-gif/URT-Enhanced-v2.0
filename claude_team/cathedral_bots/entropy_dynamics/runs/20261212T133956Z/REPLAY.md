# Executed replay — T1 finite-step compact trace, 20261212T133956Z

Obtain public pinned NOV7 from research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py as nov7.py, blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348, SHA256 5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd. Save each named Python block in one directory. Last two helper files are only the prior required prefixes; no private material. Python NumPy 2.3.5/SciPy 1.17.0 (other compatible versions possible).
```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python -u entropy_compact_trace.py nov7.py 1200 602
python -u entropy_compact_trace.py nov7.py 1200 603
python -u entropy_compact_trace.py nov7.py 600 604 --virial
python -u entropy_sparse_history_flux.py
python -u entropy_compact_cycle_check.py nov7.py
python -u entropy_compact_clock_exact.py nov7.py
```
Sparse eigensolver final digits may vary; exact tolerances assertions. The initial failed HMC used .045 fixed step, integer 6..12 leaps, no acceptance threshold, seed601, 600 iterations. Corrected warmup is in final code. Initial sparse quadrature cancellation at order108 with raw determinant is repaired by explicit small-angle patch; O(angle^4) asymptotic and sensitivity checks. None of these numerical solver parameters are physical.


## entropy_compact_trace.py
```python
#!/usr/bin/env python3
"""Finite-step compact temporal transport on actual NOV7 190+64.
New gauge extension; no physical clock, plaquette coefficient or target.
Run with pinned nov7.py as argv[1]."""
from pathlib import Path
exec(Path(__file__).with_name('entropy_native_null_clock.py').read_text().split('# Exact Laguerre')[0])
from itertools import combinations
from scipy.linalg import block_diag,eigh
from scipy.special import i0e,i1e
from collections import Counter
from math import ceil

rows=[];types=[]
for name,h in g.items():
    o,v,e,f=map(h.get,('offset','V','E','F'))
    for offset,block,typ in ((o,h['b1'].T,'vertex'),(o+v,h['b2'].T,'edge'),(o+v+e,h['b2'],'face')):
        for row in block:
            r=np.zeros(254);r[offset:offset+len(row)]=row;rows.append(r);types.append(typ)
for a in range(64):
    for i,j in combinations(range(6),2):
        b=a^(1<<i)^(1<<j)
        if a<b:
            r=np.zeros(254);r[190+a]=1;r[190+b]=-1;rows.append(r);types.append('history')
rows=np.asarray(rows);typ=np.array(types)
assert Counter(types)=={'vertex':90,'edge':50,'face':90,'history':480}
H=rows[typ=='history',190:].T@rows[typ=='history',190:]
assert np.array_equal(np.diag(H),np.full(64,15))
K=block_diag(KN,H)
assert np.max(abs(rows.T@rows+block_diag(C,np.zeros((64,64)))-K))<1e-10
S=(rows!=0).astype(int);adj=S.T@S;np.fill_diagonal(adj,0)
adj=adj>0
# DSATUR deterministic (no target, ordinary combinatorial certificate).
lab=np.full(254,-1,int)
for j in range(254):
    rem=np.flatnonzero(lab<0)
    i=max(rem,key=lambda i:(len(set(lab[adj[i]])-{-1}),int(adj[i].sum()),-i))
    bad=set(lab[adj[i]]);lab[i]=next(c for c in range(254) if c not in bad)
kcol=int(lab.max()+1)
# Explicit 8-colour certificate for six-bit pair-flip graph.
for a in range(64):
    c=0
    for i in range(6):
        if (a>>i)&1:c^=i+1
    lab[190+a]=c
kcol=int(lab.max()+1)
for r in S:
    cs=lab[r>0];assert len(set(cs))==len(cs)
assert kcol<=8 and N>kcol
choices=np.argmax(S,axis=0);assert np.all(S[choices,np.arange(254)]==1)
for c in range(kcol):assert len(set(choices[lab==c]))==sum(lab==c)
print('incidence row counts',Counter(types),'row arities',Counter(S.sum(1)),'coordinate occurrences',Counter(S.sum(0)))
print('proper colour count',kcol,'sizes',np.bincount(lab),'geometry colours',np.bincount(lab[:190]),'history colours',np.bincount(lab[190:]),'max graph degree',adj.sum(1).max())
print('trace tail individual coordinate upper power',1-N/kcol,'time slices per colour (integer alternative)',N//kcol)

# Actual portal, reconstructed from native prefix (no frozen inputs).
ico=g['icosahedron'];Cico=np.zeros((20,12))
for i,f in enumerate(ico['faces']):Cico[i,f]=1
Lf=3*np.eye(20)-(Cico@Cico.T==2)
Ph=np.eye(20)-Cico@np.linalg.inv(Cico.T@Cico)@Cico.T
P3=Ph@(5*np.eye(20)-Lf)/2;P5=Ph@(Lf-3*np.eye(20))/2
M=np.zeros((64,20));pairs=[];remain=set(range(12))
while remain:
    i=min(remain);j=min(remain-{i},key=lambda j:np.linalg.norm(ico['points'][i]+ico['points'][j]))
    pairs.append((i,j));remain.remove(i);remain.remove(j)
for a in range(64):
    chosen={pairs[i][(a>>i)&1] for i in range(6)}
    for i,f in enumerate(ico['faces']):M[a,i]=set(f)<=chosen
Uh=M@Ph/np.sqrt(2);assert np.linalg.norm(Uh.T@Uh-Ph)<1e-10
assert np.linalg.norm(H@Uh@P3-18*Uh@P3)<1e-10 and np.linalg.norm(H@Uh@P5-16*Uh@P5)<1e-10
U=np.column_stack([eigh(P3)[1][:,-4:],eigh(P5)[1][:,-4:]])
F=np.zeros((20,190));F[:,deg==0]=Cico@s['Iico']@s['Eglobal'].T
assert np.linalg.norm(F@eigh(KN)[1][:,:47])<1e-9
V=Uh@U;Fz=F[:,deg==0]
iv=np.flatnonzero(deg==0)

def potential(x,gradient=True):
    # Flat spatial links in the central/root gauge (new temporal extension).
    # HMC coordinates retain all 254 fields, local relative temporal
    # transporters integrated exactly with independent Haar, kappa=0.
    n=x.shape[0];z=x[:,:,:190];y=x[:,:,190:]
    kz=z@KN;hy=y@H
    f=z[:,:,iv]@Fz.T
    h=(f*f)@U
    yy=y@V
    raw=.5*np.sum((z.conj()*kz).real+(0*z.real),axis=(1,2))+.5*np.sum((y.conj()*hy).real,axis=(1,2))
    raw+=.25*np.sum(abs(h)**2,axis=(1,2))-np.sum((yy.conj()*h).real,axis=(1,2))
    r=abs(x);s=np.roll(r,-1,axis=1);u=R*r*s
    raw+=np.sum(.5*R*(r-s)**2-np.log(i0e(u)),axis=(1,2))
    if not gradient:return raw
    gz=kz;gz[:,:,iv]+=2*(f.conj()*((.5*h-yy)@U.T))@Fz
    gy=hy-h@V.T
    ir=i1e(u)/i0e(u)
    d=R*((r-s)+s*(1-ir)+(r-np.roll(r,1,axis=1))+np.roll(r*(1-ir),1,axis=1))
    grad=np.concatenate((gz,gy),axis=2)+d*x/np.maximum(r,1e-300)
    return raw,grad

def obs(x,virial=False):
    y=x[:,:,190:];z=x[:,:,:190];v=y@V
    n3=np.sum(abs(v[:,:,:4])**2,axis=2);n5=np.sum(abs(v[:,:,4:])**2,axis=2)
    b=(n5>n3);nc=b.sum(1);cross=(b!=np.roll(b,-1,axis=1)).sum(1)
    rec=(b!=np.roll(b,-1,axis=1))&(np.roll(b,-1,axis=1)!=np.roll(b,-2,axis=1))
    h=((z[:,:,iv]@Fz.T)**2)@U
    r=abs(x);s=np.roll(r,-1,axis=1);u=R*r*s
    kinetic=.5*R*(r-s)**2+u*(1-i1e(u)/i0e(u))
    # Signed rooted relative phase of portal and history, invariant centre
    # phase, odd under conjugation; temporal event rate is not real time.
    zz=np.sum(v.conj()*h,axis=2)
    sign=zz.imag>0
    ev=(sign!=np.roll(sign,-1,axis=1)).mean(1)
    q=np.column_stack((nc/N,(nc/N)**2,cross/N,rec.mean(1),n3.mean(1),n5.mean(1),ev,
                       kinetic.mean((1,2)),(r[:,:,:190]**2).mean((1,2)),(r[:,:,190:]**2).mean((1,2)),r.max((1,2))))
    if virial:
        d=254*N
        gz=.5*np.sum((z.conj()*(z@KN)).real,axis=(1,2))/d
        hy=.5*np.sum((y.conj()*(y@H)).real,axis=(1,2))/d
        cu=-np.sum((v.conj()*h).real,axis=(1,2))/d
        qu=.25*np.sum(abs(h)**2,axis=(1,2))/d
        kt=kinetic.mean((1,2))
        corr=i1e(u)/i0e(u)
        cvar=np.maximum(0.,1-corr/np.maximum(u,1e-300)-corr*corr)
        var_cond=np.sum(u*u*cvar,axis=(1,2))/d
        vv=2*(gz+hy+kt)+3*cu+4*qu
        # Numerically centering squares at a fixed diagnostic value
        # avoids cancellation; variance invariant under this shift.
        q=np.column_stack((q,gz,hy,cu,qu,vv,var_cond,d*(kt-.4)**2,d*(gz-.25)**2,d*(gz-.25)*(kt-.4)))
    j=np.array([np.bincount(2*b0.astype(int)+np.roll(b0,-1).astype(int),minlength=4).reshape(2,2) for b0 in b])
    assert np.all(j[:,0,1]==j[:,1,0])
    return q,j

def simulate(steps,seed,virial=False):
    rg=np.random.default_rng(seed);nc=6
    def gauss():return rg.normal(size=(nc,N,254))+1j*rg.normal(size=(nc,N,254))
    x=gauss()*np.array([.08,.4,.8,1.6,.35,.7])[:,None,None]
    # Two initial states carry coherent displacements in native flat sectors.
    Q=eigh(KN)[1][:,:47];Y=eigh(H)[1][:,:2]
    x[4,:,:190]+=2*(rg.normal(size=47)@Q.T)[None,:]
    x[5,:,190:]+=3*(rg.normal(size=2)@Y.T)[None,:]
    a,gr=potential(x)
    print('initial actions',a.tolist(),'initial observables',obs(x)[0].tolist(),flush=True)
    dx=gauss();eps=1e-6
    derr=(potential(x+eps*dx,False)-potential(x-eps*dx,False))/(2*eps)
    aerr=np.sum((dx.conj()*gr).real,axis=(1,2))
    print('directional derivative FD relative max',np.max(abs(derr-aerr)/np.maximum(1,abs(aerr))))
    assert np.max(abs(derr-aerr)/np.maximum(1,abs(aerr)))<2e-5
    # Step sizes are solver parameters, not model coefficients. Check
    # two sizes against each other and exact Metropolis reversibility.
    ac=np.zeros(nc);js=np.zeros((nc,2,2));batches=[];tab=[];sample=0
    for it in range(steps):
        step=.012 if it<80 else (.032 if seed%2 else .025)
        leaps=rg.integers(12,20) if it<80 else rg.integers(8,15)
        p=gauss();q=x.copy();v=p.copy()
        old=a+.5*np.sum(abs(p)**2,axis=(1,2));v-=step*gr/2
        for j in range(leaps):
            q+=step*v;aa,gg=potential(q);v-=step*gg*(.5 if j==leaps-1 else 1)
        new=aa+.5*np.sum(abs(v)**2,axis=(1,2))
        yes=np.isfinite(new)&(np.log(rg.random(nc))<old-new)
        x[yes]=q[yes];a[yes]=aa[yes];gr[yes]=gg[yes];ac+=yes
        # Irreducibility aided by independent phase proposals? A global
        # charge-invariant common rotation is exact symmetry but not needed.
        if it>=steps//3 and it%4==0:
            o,j=obs(x,virial);tab.append(o);js+=j;sample+=1
            if len(tab)==20:batches.append(np.mean(tab,axis=0));tab=[]
        if (it+1)%200==0:print('progress',it+1,'accept',ac/(it+1),'current mean',obs(x)[0].mean(0),flush=True)
    batches=np.asarray(batches);m=batches.mean((0,1));chain=batches.mean(0)
    se=batches.reshape(-1,batches.shape[-1]).std(0,ddof=1)/np.sqrt(len(batches)*nc)
    print('steps',steps,'seed',seed,'retained',sample,'blocks',len(batches),'accept',ac/steps)
    assert np.min(ac/steps)>.2, 'failed chain: not a stationary estimate'
    print('means p5win,p5win2,event,recross joint,P3 norm,P5 norm,phase sign event,kinetic/coord,radialZ2,radialY2,maxr',m.tolist())
    print('batch SE heuristic',se.tolist(),'chains',chain.tolist())
    print('discrete susceptibility',N*(m[1]-m[0]**2),'recross conditional',m[3]/m[2],'actual pair entry counts',js.tolist())
    if virial:
        d=254*N
        vv=m[16]+m[17]-d*(m[7]-.4)**2
        vg=m[18]-d*(m[11]-.25)**2
        cov=m[19]-d*(m[11]-.25)*(m[7]-.4)
        print('virial added columns geom,history,cubic,quartic,virial,conditional varT/d,centred T2/d,G2/d,cross/d',m[11:].tolist())
        print('exact virial target 2 from dimension, sample',m[15],'batch SE',se[15])
        print('single-measure response Var(T)/d,Var(G)/d,Cov(T,G)/d',vv,vg,cov)
        print('normalized heat logR derivative/d',1-m[7],'second/d',vv-m[7],'mixed logR/logG/d',cov,'logG second/d',vg-m[11])
    print('stationary pair entropy production exactly zero (cyclic); path law reversible by symmetric radial kernel')

if __name__=='__main__':
    if len(sys.argv)>2:
        simulate(int(sys.argv[2]),int(sys.argv[3]) if len(sys.argv)>3 else 601,'--virial' in sys.argv)

```

## entropy_sparse_history_flux.py
```python
#!/usr/bin/env python3
"""Native H64 parity graph: independent sparse relative temporal
plaquettes lift the two radial nulls in the finite Euclidean trace.
Actual free-history determinants; no physical plaquette coefficient.
The portal integrability comparison is proved separately."""
import numpy as np
from scipy.linalg import eigh
from scipy.special import roots_legendre,i0e
from scipy.sparse import coo_matrix,kron,eye,csr_matrix
from scipy.sparse.linalg import eigsh
from itertools import combinations
from math import pi,e

N=24;R=(pi/e)**2;q=2;n=32*N
ids=[a for a in range(64) if a.bit_count()%2==0]
idx={a:i for i,a in enumerate(ids)}
H=np.eye(32)*15
for i,a in enumerate(ids):
    for b,c in combinations(range(6),2):H[i,idx[a^(1<<b)^(1<<c)]]=-1
hv,Q=eigh(H);hv[0]=0
assert np.max(abs(np.sort(hv)-np.r_[0.,np.repeat(10.,6),np.repeat(16.,15),np.repeat(18.,10)]))<1e-10
assert np.linalg.norm(H@np.ones(32))==0
freq=2*pi*np.arange(N)/N
ee0=hv[:,None]+4*R*np.sin(freq/2)**2
mask=np.ones_like(ee0,bool);mask[0,0]=False
ld0=np.sum(np.log(ee0[mask]))
# Uniform-mode-separated Green matrix at one history site, times 0..k.
def green(psi,k):
    ee=hv[:,None]+4*R*np.sin((freq-q*psi/N)/2)**2
    # all squared eigenfunction weights at site zero exactly 1/32
    inv=np.zeros_like(ee);inv[mask]=1/ee[mask]
    dt=np.arange(k+1)[:,None]-np.arange(k+1)[None,:]
    G=np.sum(np.exp(1j*dt[:,:,None]*freq[None,None,:])*inv.mean(0),axis=2)/N
    v=np.ones(k+1)/np.sqrt(n)
    A=np.linalg.inv(G);av=A@v
    c=(v@av).real+ee[0,0]
    S=A-np.outer(av,av.conj())/c
    lfac=np.sum(np.log(ee[mask]))-ld0+np.linalg.slogdet(G)[1]+np.log(c)
    return S,lfac,ee[0,0]

def ratio(psi,delta,small=0.):
    # det actual magnetic H32 x time Laplacian divided by det' flat.
    delta=np.array(delta);k=delta.shape[-1]
    if k==0:
        ee=hv[:,None]+4*R*np.sin((freq-q*psi/N)/2)**2
        return np.full(delta.shape[:-1],ee[0,0]*np.exp(np.sum(np.log(ee[mask]))-ld0))
    S,lfac,_=green(psi,k)
    S=np.broadcast_to(S,delta.shape[:-1]+S.shape).copy()
    old=np.exp(1j*q*psi/N)
    change=-R*old*np.expm1(1j*q*delta)
    for i in range(k):
        S[...,i+1,i]+=change[...,i]
        S[...,i,i+1]+=change[...,i].conj()
    det=np.linalg.det(S)
    assert np.max(abs(det.imag))<1e-8
    value=det.real*np.exp(lfac)
    if small:
        # Explicit asymptotic patch ONLY for numerical quadrature extremely
        # near the seam: determinant/pseudodet = Q(theta)+O(|theta|^4).
        # Compare two patch sizes and raw overlap; not interval-certified.
        coords=np.concatenate((np.full(delta.shape[:-1]+(1,),psi),delta),axis=-1)
        vq=np.einsum('...i,ij,...j->...',coords,hessian(k),coords)
        value=np.where(np.linalg.norm(coords,axis=-1)<small,vq,value)
    return value

def hessian(k):
    # cycle-space projection of independent link phase vectors.
    inv=np.zeros_like(ee0);inv[mask]=1/ee0[mask]
    timeG=np.fft.ifft(inv.mean(0)).real
    B=np.zeros((k,k))
    for i in range(k):
        for j in range(k):
            B[i,j]=2*timeG[(i-j)%N]-timeG[(i-j+1)%N]-timeG[(i-j-1)%N]
    Q0=np.zeros((k+1,k+1));Q0[0,0]=q*q*R/N**2;Q0[0,1:]=q*q*R/(n*N);Q0[1:,0]=Q0[0,1:]
    Q0[1:,1:]=q*q*R/n*(np.eye(k)-R*B)
    return Q0

def direct(psi,delta):
    # Independent full sparse matrix, no low-rank determinant lemma.
    op=kron(eye(N),csr_matrix(H),format='csr').astype(complex)
    src=[];dst=[];val=[]
    for t in range(N):
        for i in range(32):
            a=t*32+i;b=((t+1)%N)*32+i;ang=q*(psi/N+(delta[t] if i==0 and t<len(delta) else 0))
            src.extend([a,b,b,a]);dst.extend([a,b,a,b]);val.extend([R,R,-R*np.exp(1j*ang),-R*np.exp(-1j*ang)])
    op+=coo_matrix((val,(src,dst)),shape=(n,n)).tocsr()
    return eigsh(op,k=1,which='SA',tol=1e-11,return_eigenvectors=False)[0]

print('native history spectrum',np.unique(np.round(hv,8),return_counts=True),'R,N,n',R,N,n,'log pseudodet',ld0)
for k in (0,1,2,3,4):
    Q0=hessian(k);w=np.linalg.eigvalsh(Q0)
    assert w.min()>0
    d=np.r_[.7,np.cos(np.arange(k)+.3)]
    pred=d@Q0@d
    print('k',k,'cycle quadratic matrix',Q0.tolist(),'eigenvalues',w.tolist(),'direction prediction',pred)
    for eps in (.1,.02,.004):
        p=d*eps;l=direct(p[0],p[1:]);dd=ratio(p[0],p[1:])
        print('  eps',eps,'lambda/eps2',l/eps**2,'det/pseudodet/eps2',float(dd/eps**2))
        if eps==.004:assert abs(l/eps**2-pred)<1e-6

def quad01(n):
    x,w=roots_legendre(n);return (x+1)/2,w/2

def intdelta(psi,k,order=48,power=1,small=0.,kap=0.):
    # Exact coordinate integral up to numerical quadrature, smooth
    # logarithmic near radial seam after u=psi*sinh(a).
    # power>1 is a determinant-singularity diagnostic, not a true
    # moment away from seam; same divergence exponents.
    x,w=quad01(order)
    if k==0:return float(ratio(psi,np.zeros(0))**(-power))
    top=np.arcsinh(pi/(2*psi));a=x*top;u=psi*np.sinh(a);du=psi*np.cosh(a)*w*top
    result=0.
    if k==1:
        for sign in (-1,1):
            weight=np.exp(-2*kap*np.sin(u)**2)/i0e(kap)
            result+=np.dot(du,weight*ratio(psi,(sign*u)[:,None],small)**(-power))/pi
    elif k==2:
        vv=2*x-1;wv=2*w
        for sign in (-1,1):
            A,B=np.broadcast_arrays(sign*u[:,None],u[:,None]*vv[None,:])
            for d in (np.stack((A,B),axis=2),np.stack((B,A),axis=2)):
                val=ratio(psi,d,small)
                assert val.min()>0
                weight=np.exp(-2*kap*np.sum(np.sin(d)**2,axis=-1))/i0e(kap)**2
                result+=np.sum((du*u)[:,None]*wv[None,:]*weight*val**(-power))/pi**2
    else:raise ValueError(k)
    return result

for psi in (.3,.03,.003,.0003,.00003):
    a=[intdelta(psi,k,72) for k in (0,1,2)]
    m=intdelta(psi,2,72,power=2)
    print('psi',psi,'I0,I1,I2',a,'scaled psi2*I0 psi*I1 I2/log',a[0]*psi**2,a[1]*psi,a[2]/np.log(1/psi),'psi2 I2power2',psi**2*m)

# Free two parity components, two independent relative plaquettes per
# component. Full Haar integrates the common root holonomy, not a
# forced seam. This computes a finite partition and root-angle moments.
for k in (1,2):
    Q=hessian(k);D=Q[1:,1:];sch=Q[0,0]-Q[0,1:]@np.linalg.solve(D,Q[1:,0])
    print('exact-leading seam coefficient k',k,'Schur',sch,'detD',np.linalg.det(D),
          'I1*psi' if k==1 else 'I2/log',1/np.sqrt(np.linalg.det(D)*sch) if k==1 else 2/(pi*np.sqrt(np.linalg.det(D))),
          'I2power2*psi2' if k==2 else '',1/(pi*np.sqrt(np.linalg.det(D))*sch) if k==2 else '')
for eps in (.002,.001,.0003,.0001):
    d=np.array([.7,.3,-.5])*eps
    a=ratio(d[0],d[1:]);b=d@hessian(2)@d
    print('quadratic seam patch overlap',eps,'raw',a,'quadratic',b,'relative',abs(a/b-1))
for nr,small in ((36,0.),(72,0.),(108,.0003),(108,.0001),(144,.0001)):
    u,w=quad01(nr);p=(pi/2)*u*u;ww=2*u*w
    a=np.array([intdelta(x,2,96,small=small) for x in p]);z=np.dot(ww,a*a)
    v=np.dot(ww,a*a*p*p)/z
    c=np.dot(ww,a*a*np.cos(2*p))/z
    print('root quadrature order',nr,'seam patch radius',small,'Z times pseudodet squared',z,'folded psi2',v,'cos2psi',c)
print('SPARSE HISTORY FLUX TEST COMPLETE; free determinant diagnostic and analytic full-portal bounds, no physical identification')

# Distinct compact Wilson stiffness diagnostic. A normalized positive
# von Mises weight on each independent relative charge-two phase.
# kappa is NOT selected by NOV7; compare finite families and derive
# the stiff-limit exponent/coefficient, not a fitted physical law.
Q=hessian(2);D=Q[1:,1:];a=Q[0,0];b=Q[1:,0]
ev,W=np.linalg.eigh(D);bb=(W.T@b)**2
for nr in (80,160,320):
    u,w=quad01(nr);s0=1/np.sqrt(np.linalg.det(D))
    ss=s0*(u/(1-u))**2;ww=w*2*s0*u/(1-u)**3
    d=1+2*ss[:,None]*ev
    norm=1/np.sqrt(np.prod(d,axis=1))
    g0=ss*(a-2*ss*np.sum(bb/d,axis=1))
    assert min(g0)>0
    gp=g0[:,None]+g0[None,:]
    weight=np.outer(ww*norm,ww*norm)*np.sqrt(pi/gp)
    z=weight.sum();m=(weight/(2*gp)).sum()/z
    print('stiff analytic Laplace order',nr,'Z/kappa^1.5 coefficient',8/pi*z,'kappa Epsi2',m/4)
for kap in (1.,4.,16.,64.,256.,1024.,4096.):
    u,w=quad01(84);p=(pi/2)*u*u;ww=2*u*w
    a=np.array([intdelta(x,2,100,small=.0001,kap=kap) for x in p]);z=np.dot(ww,a*a)
    v=np.dot(ww,a*a*p*p)/z
    print('compact stiff kappa',kap,'Z/pseudodet factors',z,'Z/kappa^1.5',z/kap**1.5,'kappa Epsi2',kap*v)
print('STIFFNESS LIMIT CHECK COMPLETE; relative compact dynamics explicitly varying, no coefficient selected')

```

## entropy_compact_cycle_check.py
```python
#!/usr/bin/env python3
"""All-five central compact gauge extension, actual native H64 and
explicit relative temporal cycle variables. Not a native gauge action."""
from entropy_compact_trace import *
rg=np.random.default_rng(709)
qi=np.r_[np.ones(190),2*np.ones(64)]
vrows=rows[typ=='vertex'];other=rows[typ!='vertex']
edges=[]
for row in vrows:
    i=np.flatnonzero(row<0)[0];j=np.flatnonzero(row>0)[0];edges.append((i,j))
ei,ej=np.array(edges).T
def cm(shape):return rg.normal(size=shape)+1j*rg.normal(size=shape)
x=cm((N,254));a=rg.uniform(-pi,pi,(N,254));b=rg.uniform(-pi,pi,(N,90))
tt=rg.uniform(-pi,pi,(N,254));th=rg.uniform(-pi,pi,N)
def S(x,a,b,tt,th):
    X=x*np.exp(-1j*a*qi);z=X[:,:190];y=X[:,190:]
    h=((z[:,iv]@Fz.T)**2)@U
    vv=x[:,ej]-np.exp(1j*b)*x[:,ei]
    xx=X@other.T
    V=.5*(np.linalg.norm(vv)**2+np.linalg.norm(xx)**2+np.vdot(z,z@C).real)+.25*np.linalg.norm(h)**2-np.vdot(y@V0,h).real
    T=.5*R*np.linalg.norm(np.roll(x,-1,axis=0)-np.exp(1j*tt*qi)*x)**2
    sp=b+a[:,ei]-a[:,ej]
    tm=tt+a-np.roll(a,-1,axis=0)-th[:,None]
    return np.array([V,T]),sp,tm
V0=V
base,sp,tm=S(x,a,b,tt,th)
ph=rg.uniform(-pi,pi,(N,254));root=rg.uniform(-pi,pi,N)
trans,s1,t1=S(x*np.exp(1j*ph*qi),a+ph-root[:,None],b+ph[:,ej]-ph[:,ei],
              tt+np.roll(ph,-1,axis=0)-ph,th+np.roll(root,-1)-root)
assert np.max(abs(base-trans))<1e-8
assert np.max(abs(sp-s1))<1e-12 and np.max(abs(tm-t1))<1e-12
# Fix radial spokes then N-1 root links via phase gauge;
# all residual spatial triangles and temporal rectangles are free
# coordinates with Haar Jacobian one.
root2=np.r_[0.,np.cumsum(-th[:-1])]
ph2=root2[:,None]-a
aa=a+ph2-root2[:,None];th2=th+np.roll(root2,-1)-root2
bt=b+ph2[:,ej]-ph2[:,ei];tt2=tt+np.roll(ph2,-1,axis=0)-ph2
assert np.max(abs(aa))<1e-12 and np.max(abs(th2[:-1]))<1e-12
assert abs(th2[-1]-th.sum())<1e-12
assert np.max(abs(bt-sp))<1e-12 and np.max(abs(tt2-th2[:,None]-tm))<1e-12
fixed,_,_=S(x*np.exp(1j*ph2*qi),aa,bt,tt2,th2)
assert np.max(abs(base-fixed))<1e-8
print('full central gauge 254 leaf action',base,'covariant',trans,'fixed',fixed,'flux residuals',np.max(abs(sp-s1)),np.max(abs(tm-t1)))
for leaves in (190,254):
    nodes=N*(leaves+1);links=N*(leaves+90+leaves+1);rank=links-nodes+1
    assert rank==N*(90+leaves)+1
    print('leaves',leaves,'nodes',nodes,'links',links,'independent cycles',rank,'spatial',N*90,'relative temporal',N*leaves,'root',1)
print('sparse history relative cycles with same full geometry',N*(90+190)+1+4,'trace finite case (2+2)',
      N*(90+190)+1+8,'second-moment finite case (4+4); not physically selected')

```

## entropy_compact_clock_exact.py
```python
#!/usr/bin/env python3
"""Exact phase-sign clock at independent local temporal Haar and
finite-difference checks of conditional energy estimators."""
from entropy_compact_trace import *
from math import comb
from scipy.integrate import quad
rg=np.random.default_rng(747)
def g0(shape):return rg.normal(size=shape)+1j*rg.normal(size=shape)
x=.35*g0((3,N,254))
def read(z):
    y=z[:,:,190:]@V
    h=((z[:,:,:190][:,:,iv]@Fz.T)**2)@U
    return np.imag(np.sum(y.conj()*h,axis=2))
b=read(x);assert np.min(abs(b))>0
u=potential(x,False)
for it in range(30):
    sig=rg.choice([-1,1],size=(3,N))
    y=np.where(sig[:,:,None]>0,x,x.conj())
    assert np.max(abs(potential(y,False)-u))<1e-9
    assert np.max(abs(read(y)-b*sig))<1e-10
print('independent per-slice conjugation covariance exactly checked, sign nonzero sample min',np.min(abs(b)))

# Independent integer recurrence for cyclic sign-event count.
for n in (3,4,8,24):
    c=np.zeros(n+1,dtype=object);v=np.zeros((2,n+1),dtype=object);v[0,0]=1
    for t in range(n):
        w=v.copy();w[0,1:]+=v[1,:-1];w[1,1:]+=v[0,:-1];v=w
    c=2*v[0]
    assert list(c)==[2*comb(n,k) if k%2==0 else 0 for k in range(n+1)]
    mu=sum(k*c[k] for k in range(n+1))/2**n
    var=sum((k-mu)**2*c[k] for k in range(n+1))/2**n
    print('N',n,'exact cyclic counts',list(c),'mean',mu,'variance',var)
    assert mu==n/2 and var==n/4

# Exact conditional angle moments independently from quadrature.
for u in (.001,.1,1.,10.,100.):
    f=lambda x:np.exp(-2*u*np.sin(x/2)**2)
    z=quad(f,-pi,pi,epsabs=1e-13)[0]
    c=quad(lambda a:f(a)*np.cos(a),-pi,pi,epsabs=1e-13)[0]/z
    ss=quad(lambda a:f(a)*np.cos(a)**2,-pi,pi,epsabs=1e-13)[0]/z-c*c
    r=i1e(u)/i0e(u);v=1-r/u-r*r
    assert abs(r-c)<1e-12 and abs(v-ss)<1e-12
    print('u',u,'angle mean cos',r,'variance cos',v,'quadrature residuals',r-c,v-ss)
raw,grad=potential(x)
r=abs(x);s0=np.roll(r,-1,axis=1);u=R*r*s0;rt=i1e(u)/i0e(u);T=.5*R*(r-s0)**2+u*(1-rt)
z=x[:,:,:190];y=x[:,:,190:];p5=y@V;h=((z[:,:,iv]@Fz.T)**2)@U
G=.5*np.sum((z.conj()*(z@KN)).real,axis=(1,2));Y=.5*np.sum((y.conj()*(y@H)).real,axis=(1,2))
cu=-np.sum((p5.conj()*h).real,axis=(1,2));qu=.25*np.sum(abs(h)**2,axis=(1,2))
vir=2*(G+Y+T.sum((1,2)))+3*cu+4*qu
gvir=np.sum((x.conj()*grad).real,axis=(1,2))
assert np.max(abs(vir-gvir))<1e-8
def logR(theta):
    Rp=R*np.exp(theta);up=Rp*r*s0
    return np.sum(.5*Rp*(r-s0)**2-np.log(i0e(up)),axis=(1,2))
eps=.0001
fd1=(logR(eps)-logR(-eps))/(2*eps)
fd2=(logR(eps)-2*logR(0)+logR(-eps))/eps**2
v=np.sum(u*u*(1-rt/u-rt*rt),axis=(1,2))
assert np.max(abs(fd1/T.sum((1,2))-1))<1e-7 and np.max(abs(fd2-(T.sum((1,2))-v)))<.001
print('uniform scaling virial direct vs action gradient',vir.tolist(),gvir.tolist())
print('log R derivatives first residual', (fd1-T.sum((1,2))).tolist(),'second residual',(fd2-(T.sum((1,2))-v)).tolist())
print('EXACT SIGN CLOCK, REVERSIBLE ACTIVITY AND CONDITIONAL ENERGY DERIVATIVES COMPLETE')

```

## entropy_native_null_clock.py
```python
#!/usr/bin/env python3
"""Actual NOV7 missing-edge/null sector: exact Gaussian neutral trace,
relational crossing law, entropy divergence and small-regulator scaling.
No physical regulator or clock identified. Includes free active comparison.
"""
from pathlib import Path
exec(Path(__file__).with_name('entropy_full190_gauge.py').read_text().split('# Two declared spanning-tree')[0])
import numpy as np
from scipy.integrate import quad_vec,quad
from scipy.special import ellipk,ellipe,hyp2f1
from scipy.stats import qmc
from scipy.special import ndtri
from math import comb,pi,log,sqrt,tan,atan
from fractions import Fraction

N=int(s['N']);R=s['r']**2;assert N==24
# Rebuild actual geom_energy Hessian (edge term B2 B2^T only).
KN=C.copy();KH=D0@D0+C;G=np.zeros((190,190));edge_ranks=[]
for name,z in g.items():
    o=z['offset'];nv,ne,nf=z['V'],z['E'],z['F'];b1=z['b1'].astype(int);b2=z['b2'].astype(int)
    KN[o:o+nv,o:o+nv]+=b1@b1.T
    KN[o+nv:o+nv+ne,o+nv:o+nv+ne]+=b2@b2.T
    KN[o+nv+ne:o+nv+ne+nf,o+nv+ne:o+nv+ne+nf]+=b2.T@b2
    G[o+nv:o+nv+ne,o+nv:o+nv+ne]=b1.T@b1
    assert np.all(b1@b2==0) and np.linalg.matrix_rank(b1)==nv-1 and np.linalg.matrix_rank(b2)==nf-1
    edge_ranks.append(nv-1)
assert np.max(abs(KN+G-KH))<1e-12
lam=np.linalg.eigvalsh(KN);lh=np.linalg.eigvalsh(KH);active=lam[lam>1e-9]
assert len(active)==143 and sum(lh<=1e-9)==2
print('actual null ranks geometry/history',190-len(active),2,'edge ranks',edge_ranks,'traces',np.trace(KN),np.trace(KH),'positive minimum',active[0])
ds=np.r_[np.repeat(10.,12),np.repeat(16.,30),np.repeat(18.,20)]
qa=np.r_[np.ones(len(active),int),np.full(len(ds),2,int)];la=np.r_[active,ds]
ea=np.arccosh(1+la/(2*R));ta=np.exp(-N*ea)
d1=190-len(active);d2=2
k=2*pi*np.fft.fftfreq(N)


```

## entropy_full190_gauge.py
```python
#!/usr/bin/env python3
"""Native full 190 incidence graph, compact Gauss routing, and clock discriminators.
Requires pinned original NOV7 source argv[1]; execute its geometry prefix only.
The alternative Hamiltonian interpretations D, D^2, K are declared, not native time.
"""
import sys,hashlib
from pathlib import Path
from collections import deque,defaultdict,Counter
from fractions import Fraction as Fr
from itertools import product
from math import sqrt
import numpy as np
from scipy.linalg import eigh
from scipy.stats import qmc
path=Path(sys.argv[1]);raw=path.read_bytes()
assert hashlib.sha256(raw).hexdigest()=="5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd"
s={};exec("\n".join(l for l in raw.decode().split("# Original six-bit")[0].splitlines()
                   if not l.startswith(("Delta=","eta="))),s)
g=s["geom"];D0=s["D"].astype(int);C=s["Cbridge"];n=190
deg=np.zeros(n,int);solid=np.zeros(n,int);roots=[]
blocks=[]
for j,(name,h) in enumerate(g.items()):
    o=h["offset"];v,e,f=h["V"],h["E"],h["F"];roots.append(o)
    deg[o+v:o+v+e]=1;deg[o+v+e:o+v+e+f]=2
    solid[o:o+v+e+f]=j
    blocks.append((o,v,e,f))
assert np.bincount(deg).tolist()==[50,90,50]
links=[(i,j) for i in range(n) for j in range(i+1,n) if D0[i,j]]
assert len(links)==360
# Four explicit tree joins, carry gauge paths but no incidence spring.
links += [(roots[0],i) for i in roots[1:]]
assert len(links)==364
lookup={e:i for i,e in enumerate(links)}
div=np.zeros((n,len(links)),int)
for l,(i,j) in enumerate(links):
    div[i,l]=1;div[j,l]=-1
def route(i,j): # source j -> destination i; phase lambda_i-lambda_j
    l=lookup[tuple(sorted((i,j)))]
    return (l+1) if i<j else -(l+1)
def vector(path):
    z=np.zeros(len(links),int)
    for tok in path:z[abs(tok)-1]+=1 if tok>0 else -1
    return z
def token_key(path):
    c=Counter()
    for tok in path:c[abs(tok)-1]+=1 if tok>0 else -1
    return tuple(sorted((k,v) for k,v in c.items() if v))
def path_div(key):
    a=np.zeros(n,int)
    for l,v in key:a+=v*div[:,l]
    return a
F=[];fsol=[];corner=[]
for j,(o,nv,ne,nf) in enumerate(blocks):
    for a in range(o,o+nv):
        for b in range(o+nv+ne,o+nv+ne+nf):
            mids=np.flatnonzero(D0[a,:]*D0[:,b])
            if not len(mids):continue
            assert len(mids)==2
            i,k=mids
            assert D0[a,i]*D0[i,b]==-D0[a,k]*D0[k,b]
            key=[route(a,i),route(i,b),-route(a,k),-route(k,b)]
            f0=vector(key);assert not np.any(div@f0) and f0@f0==4
            F.append(f0);fsol.append(j);corner.append((a,b))
F=np.array(F);fsol=np.array(fsol)
assert F.shape==(180,364) and np.bincount(fsol).tolist()==[12,24,24,60,60]
assert np.all(np.count_nonzero(F,axis=0)[:360]==2)
# Consistently orient each diamond surface; each graph incidence edge
# receives two opposite diamond incidences. Tree joins no flux.
sg=np.zeros(180,int)
for j in range(5):
    st=int(np.flatnonzero(fsol==j)[0]);sg[st]=1;q=[st]
    for a in q:
        for l in np.flatnonzero(F[a]):
            b=next(b for b in np.flatnonzero(F[:,l]) if b!=a)
            v=-sg[a]*F[a,l]*F[b,l]
            if not sg[b]:sg[b]=v;q.append(b)
            else:assert sg[b]==v
assert np.all(sg)
F=F*sg[:,None];assert np.all(F.sum(0)==0)
Ld=F@F.T
assert np.all(np.diag(Ld)==4) and np.all(Ld.sum(0)==0) and np.max(Ld-np.diag(np.diag(Ld)))<=0
assert np.count_nonzero(Ld<0)==720
print("native 190,364 links,180 oriented diamonds, cycle rank175, per solid",np.bincount(fsol).tolist(),
      "dual graph degree-four; all exact corner cancellation at flat")
for j in range(5):
    a=np.flatnonzero(fsol==j);w=np.linalg.eigvalsh(Ld[np.ix_(a,a)])
    assert sum(abs(w)<1e-9)==1
    print("diamond dual per solid",j,"size",len(a),"spectral gap",w[1],"max",w[-1])
assert int(np.trace(D0@D0))==720 and int(np.trace(np.linalg.matrix_power(D0,4)))==3456
print("Haar trace D^4",3456+4*2*180,"flat",3456)


```

# Exact output captured from completed executions

## Initial failed HMC attempt (incomplete first tool header; cold chain rejection, no estimate)
```text
incidence row counts Counter({'history': 480, 'vertex': 90, 'face': 90, 'edge': 50}) row arities Counter({np.int64(2): 660, np.int64(3): 32, np.int64(5): 12, np.int64(4): 6}) coordinate occurrences Counter({np.int64(2): 90, np.int64(3): 64, np.int64(15): 64, np.int64(5): 24, np.int64(4): 12})
proper colour count 8 sizes [67 66 56 26 15  8  8  8] geometry colours [59 58 48 18  7] history colours [8 8 8 8 8 8 8 8] max graph degree 15
trace tail individual coordinate upper power -2.0 time slices per colour (integer alternative) 3
initial actions [354.19058781663205, 8622.564037621545, 32670.40972552197, 130856.36095844036, 8506.652307897608, 25415.62963074998] initial observables [[0.5416666666666666, 0.29340277777777773, 0.5833333333333334, 0.25, 0.0430025192601671, 0.04643723847327318, 0.5, 0.01685514381414061, 0.012725074818937174, 0.012734100377726883, 0.3522844728244773], [0.4583333333333333, 0.21006944444444442, 0.4166666666666667, 0.08333333333333333, 1.183521597260208, 1.1041695425310791, 0.4166666666666667, 0.3423266106455552, 0.319472818912483, 0.3129270213169101, 1.6729625085007147], [0.2916666666666667, 0.08506944444444446, 0.5, 0.25, 5.497607521851296, 5.048633455363928, 0.5, 0.8450632435172769, 1.2880591287627763, 1.2179508056155421, 3.1828295168146576], [0.4583333333333333, 0.21006944444444442, 0.25, 0.041666666666666664, 21.268341458972866, 20.079671963857496, 0.6666666666666666, 1.9789038866148205, 5.191605789834916, 5.0827707820019485, 6.99399163044825], [0.5416666666666666, 0.29340277777777773, 0.5833333333333334, 0.25, 0.9281604771812851, 1.004212030162788, 0.5833333333333334, 0.38601913599375326, 1.6166579840707385, 0.23833831280028728, 5.334425994061846], [0.5833333333333334, 0.34027777777777785, 0.5, 0.20833333333333334, 3.51576161354208, 4.1785253176517365, 0.5833333333333334, 0.7534406118467475, 0.9782029818312945, 1.4734490875655786, 3.143871551629776]]
directional derivative FD relative max 8.265313863800233e-08

progress 200 accept [0.    0.83  0.74  0.86  0.775 0.815] current mean [0.53472222 0.29484954 0.55555556 0.26388889 0.33941727 0.37097442
 0.48611111 0.33304583 0.50726323 0.11605208 2.47066963]
progress 400 accept [0.     0.8125 0.7425 0.8375 0.7725 0.7825] current mean [0.49305556 0.24855324 0.43055556 0.15277778 0.32922684 0.36893579
 0.44444444 0.33441463 0.5100397  0.11499583 2.47630984]
progress 600 accept [0.         0.78666667 0.75166667 0.83       0.795      0.78166667] current mean [0.52777778 0.28645833 0.54166667 0.29861111 0.33607584 0.35879743
 0.5        0.33423941 0.51861452 0.11317125 2.53724461]
steps 600 seed 601 retained 100 blocks 5 accept [0.         0.78666667 0.75166667 0.83       0.795      0.78166667]
means p5win,p5win2,event,recross joint,P3 norm,P5 norm,phase sign event,kinetic/coord,radialZ2,radialY2,maxr [0.5412499999999998, 0.30044560185185176, 0.5169444444444445, 0.2536111111111111, 0.34047507764417634, 0.369513503994456, 0.5009722222222222, 0.33490323291720847, 0.5136650085627897, 0.11654896749617664, 2.5144686033893224]
batch SE heuristic [0.0032342801868341033, 0.0034952781915268422, 0.007318289748028604, 0.005909408603813789, 0.02474613452354675, 0.02686484986051162, 0.003298932480816217, 0.026413866659567152, 0.04162845703028426, 0.008625590404932245, 0.18020315531896167] chains [[0.5416666666666666, 0.29340277777777773, 0.5833333333333335, 0.25, 0.043002519260167085, 0.04643723847327318, 0.5, 0.01685514381414061, 0.012725074818937174, 0.01273410037772688, 0.35228447282447733], [0.5479166666666666, 0.30984375000000003, 0.4866666666666667, 0.2379166666666667, 0.3938913712806464, 0.42910323915230536, 0.4991666666666667, 0.3990563215695449, 0.6173223519462037, 0.13752081872035787, 2.940088301563042], [0.5491666666666666, 0.3101041666666666, 0.5066666666666666, 0.26083333333333336, 0.39771775091555617, 0.436739199911843, 0.5058333333333334, 0.39790257870236645, 0.611151262361678, 0.1363931311931253, 2.9583903553238797], [0.54125, 0.3024131944444444, 0.5041666666666667, 0.24916666666666662, 0.40392844648518, 0.4345451191125803, 0.5008333333333334, 0.3978105442554276, 0.6065754867562385, 0.1382279163608434, 2.8800518455881363], [0.5433333333333333, 0.303125, 0.5025, 0.2525, 0.3991370263004187, 0.43792627759896163, 0.5033333333333333, 0.39850386280693906, 0.6153923872979419, 0.13826691904227068, 2.9757260538358956], [0.5241666666666667, 0.2837847222222222, 0.5183333333333333, 0.27125000000000005, 0.4051733516230893, 0.4323299497177723, 0.4966666666666667, 0.39929094635483164, 0.6188234881957393, 0.1361509192827357, 2.980270591200499]]
discrete susceptibility 0.179856944444448 recross conditional 0.49059645351961306 actual pair entry counts [[[400.0, 700.0], [700.0, 600.0]], [[501.0, 584.0], [584.0, 731.0]], [[474.0, 608.0], [608.0, 710.0]], [[496.0, 605.0], [605.0, 694.0]], [[493.0, 603.0], [603.0, 701.0]], [[520.0, 622.0], [622.0, 636.0]]]
stationary pair entropy production exactly zero (cyclic); path law reversible by symmetric radial kernel

```

## Repaired run 602
```text
native 190,364 links,180 oriented diamonds, cycle rank175, per solid [12, 24, 24, 60, 60] dual graph degree-four; all exact corner cancellation at flat
diamond dual per solid 0 size 12 spectral gap 2.0 max 6.000000000000003
diamond dual per solid 1 size 24 spectral gap 0.9999999999999991 max 7.000000000000003
diamond dual per solid 2 size 24 spectral gap 0.9999999999999989 max 7.000000000000002
diamond dual per solid 3 size 60 spectral gap 0.38196601125010343 max 6.618033988749903
diamond dual per solid 4 size 60 spectral gap 0.3819660112501013 max 6.618033988749899
Haar trace D^4 4896 flat 3456
actual null ranks geometry/history 47 2 edge ranks [3, 7, 5, 19, 11] traces 699.9999999999999 880.0 positive minimum 0.7639320225002102
incidence row counts Counter({'history': 480, 'vertex': 90, 'face': 90, 'edge': 50}) row arities Counter({np.int64(2): 660, np.int64(3): 32, np.int64(5): 12, np.int64(4): 6}) coordinate occurrences Counter({np.int64(2): 90, np.int64(3): 64, np.int64(15): 64, np.int64(5): 24, np.int64(4): 12})
proper colour count 8 sizes [67 66 56 26 15  8  8  8] geometry colours [59 58 48 18  7] history colours [8 8 8 8 8 8 8 8] max graph degree 15
trace tail individual coordinate upper power -2.0 time slices per colour (integer alternative) 3
initial actions [363.7130493709111, 8661.91503295326, 33099.56235236208, 133651.94874991808, 8550.2038784767, 25609.45089991654] initial observables [[0.4166666666666667, 0.17361111111111113, 0.5833333333333334, 0.2916666666666667, 0.05010607137412535, 0.049935993263787636, 0.4166666666666667, 0.01719604725502605, 0.012976211768648629, 0.013010053992454166, 0.3519588020719078], [0.4166666666666667, 0.17361111111111113, 0.3333333333333333, 0.08333333333333333, 1.34506213722801, 1.2326543771688512, 0.5833333333333334, 0.34084404143364094, 0.31643188933779787, 0.3205714345193162, 1.9301836234434555], [0.5416666666666666, 0.29340277777777773, 0.5833333333333334, 0.20833333333333334, 4.978783179634692, 5.422672411606594, 0.5, 0.8533212358233612, 1.2897480233260374, 1.284567033957129, 3.4068573527160027], [0.75, 0.5625, 0.5, 0.375, 17.33731457225612, 23.6628332868145, 0.5833333333333334, 2.0091368625931385, 5.039010270381599, 5.458284241926495, 6.657432367162907], [0.4583333333333333, 0.21006944444444442, 0.5833333333333334, 0.2916666666666667, 0.9439828448331441, 0.9738447215834155, 0.4166666666666667, 0.3997898636598492, 1.0244563782850675, 0.24605431057780694, 3.609946124879097], [0.3333333333333333, 0.1111111111111111, 0.4166666666666667, 0.16666666666666666, 4.565893347595238, 3.710977136389403, 0.5, 0.7625148472577952, 0.9842827135523385, 1.3374856368221584, 3.2708535596228514]]
directional derivative FD relative max 3.697275322518239e-08

progress 200 accept [0.955 0.94  0.935 0.955 0.96  0.935] current mean [0.55555556 0.31944444 0.5        0.26388889 0.37850757 0.43930718
 0.56944444 0.39744096 0.61731313 0.13862346 2.83801104]
progress 400 accept [0.9425 0.93   0.9475 0.9525 0.94   0.925 ] current mean [0.52777778 0.28414352 0.51388889 0.25       0.38697711 0.42144607
 0.5        0.40178699 0.62966208 0.13592718 2.91807649]
progress 600 accept [0.94333333 0.92166667 0.94333333 0.945      0.94833333 0.925     ] current mean [0.56944444 0.33969907 0.40277778 0.15972222 0.38256848 0.42686159
 0.375      0.39705122 0.61590394 0.13373122 3.02028285]
progress 800 accept [0.945   0.92    0.93875 0.94625 0.95    0.93375] current mean [0.5625     0.32841435 0.45833333 0.19444444 0.39923681 0.45501671
 0.48611111 0.39764132 0.61011004 0.13744841 3.26931824]
progress 1000 accept [0.949 0.93  0.938 0.95  0.946 0.931] current mean [0.54861111 0.31741898 0.43055556 0.20833333 0.39635736 0.42881648
 0.44444444 0.39695339 0.60986102 0.13408651 2.90036706]
progress 1200 accept [0.94166667 0.935      0.94083333 0.9475     0.94583333 0.93      ] current mean [0.4375     0.20804398 0.5        0.25694444 0.40740801 0.39802041
 0.51388889 0.39793882 0.61236333 0.13423686 3.15026643]
steps 1200 seed 602 retained 200 blocks 10 accept [0.94166667 0.935      0.94083333 0.9475     0.94583333 0.93      ]
means p5win,p5win2,event,recross joint,P3 norm,P5 norm,phase sign event,kinetic/coord,radialZ2,radialY2,maxr [0.544861111111111, 0.30743344907407416, 0.4951388888888888, 0.24802083333333336, 0.40040292016133516, 0.43537179998114234, 0.49590277777777775, 0.39873815499767823, 0.6132651129089979, 0.13760541654439548, 2.942901250937519]
batch SE heuristic [0.0033906857867729927, 0.0037237612809300916, 0.002901268654107393, 0.0031048964940397876, 0.0011462845365846075, 0.0013861286308476054, 0.0033210869475651054, 0.0002921699301430194, 0.0015227113151675073, 0.0001916577405943154, 0.016242319576694326] chains [[0.5445833333333334, 0.3063888888888889, 0.49833333333333335, 0.255, 0.4010325089280985, 0.43296676269810164, 0.49541666666666667, 0.39772975552338885, 0.6080386021736799, 0.13787548990481452, 2.925940648234662], [0.5433333333333333, 0.3058159722222223, 0.4845833333333333, 0.23604166666666665, 0.3994882683041677, 0.43235659814237426, 0.4895833333333333, 0.3993562772722015, 0.6143898818662297, 0.13763769781861887, 2.9355976996030115], [0.5460416666666666, 0.31014756944444444, 0.4895833333333332, 0.24437499999999995, 0.4013967436627871, 0.43662995783156333, 0.50125, 0.399901825700632, 0.6212510035264286, 0.13714189891966053, 2.9901568073929794], [0.5495833333333333, 0.31130208333333337, 0.5025000000000001, 0.2625, 0.40086057546206755, 0.4425896086951351, 0.49375, 0.3976345009116183, 0.6090832111563246, 0.13680884335895388, 2.910281004594065], [0.540625, 0.3029427083333333, 0.5025, 0.251875, 0.400196275055559, 0.432187584899553, 0.5058333333333332, 0.3996165558619648, 0.6163799909338378, 0.13814635617143198, 2.972848481211028], [0.5449999999999999, 0.3080034722222222, 0.49333333333333335, 0.23833333333333334, 0.39944314955533144, 0.4355002876201265, 0.4895833333333333, 0.3981900147162639, 0.6104479877974861, 0.13802221309289298, 2.922582864589362]]
discrete susceptibility 0.2534356481481521 recross conditional 0.5009116409537169 actual pair entry counts [[[990.0, 1196.0], [1196.0, 1418.0]], [[1029.0, 1163.0], [1163.0, 1445.0]], [[1004.0, 1175.0], [1175.0, 1446.0]], [[956.0, 1206.0], [1206.0, 1432.0]], [[999.0, 1206.0], [1206.0, 1389.0]], [[1000.0, 1184.0], [1184.0, 1432.0]]]
stationary pair entropy production exactly zero (cyclic); path law reversible by symmetric radial kernel

```

## Repaired run 603
```text
native 190,364 links,180 oriented diamonds, cycle rank175, per solid [12, 24, 24, 60, 60] dual graph degree-four; all exact corner cancellation at flat
diamond dual per solid 0 size 12 spectral gap 2.0 max 6.000000000000003
diamond dual per solid 1 size 24 spectral gap 0.9999999999999991 max 7.000000000000003
diamond dual per solid 2 size 24 spectral gap 0.9999999999999989 max 7.000000000000002
diamond dual per solid 3 size 60 spectral gap 0.38196601125010343 max 6.618033988749903
diamond dual per solid 4 size 60 spectral gap 0.3819660112501013 max 6.618033988749899
Haar trace D^4 4896 flat 3456
actual null ranks geometry/history 47 2 edge ranks [3, 7, 5, 19, 11] traces 699.9999999999999 880.0 positive minimum 0.7639320225002102
incidence row counts Counter({'history': 480, 'vertex': 90, 'face': 90, 'edge': 50}) row arities Counter({np.int64(2): 660, np.int64(3): 32, np.int64(5): 12, np.int64(4): 6}) coordinate occurrences Counter({np.int64(2): 90, np.int64(3): 64, np.int64(15): 64, np.int64(5): 24, np.int64(4): 12})
proper colour count 8 sizes [67 66 56 26 15  8  8  8] geometry colours [59 58 48 18  7] history colours [8 8 8 8 8 8 8 8] max graph degree 15
trace tail individual coordinate upper power -2.0 time slices per colour (integer alternative) 3
initial actions [359.0932908151229, 8776.569114835402, 33415.97303964534, 131760.8077830501, 8499.28053415137, 25260.54380496037] initial observables [[0.5, 0.25, 0.5, 0.375, 0.04959749710491764, 0.054537434506039185, 0.5, 0.017162559047378404, 0.013059135164327187, 0.012673165126704071, 0.3616718746494717], [0.375, 0.140625, 0.5833333333333334, 0.25, 1.5441164300061179, 0.9984913456332728, 0.5, 0.34347047525028196, 0.3213842797440343, 0.31992528833702977, 1.6076762790249284], [0.4166666666666667, 0.17361111111111113, 0.5, 0.2916666666666667, 5.059790436472618, 5.477037158221474, 0.5833333333333334, 0.8481213527067969, 1.2628131348499976, 1.2882438845094797, 3.4106565411357126], [0.5, 0.25, 0.5, 0.25, 18.61578474315545, 21.404695786720467, 0.5, 1.993029959082359, 5.237626185246758, 5.19337156504566, 8.419255908292051], [0.5, 0.25, 0.5, 0.25, 0.9980055667659422, 0.9926562465979746, 0.5833333333333334, 0.4071890600159819, 1.0904787656203516, 0.2407406702538709, 4.694174367021128], [0.625, 0.390625, 0.6666666666666666, 0.5, 3.302895932363343, 3.767661037439101, 0.5833333333333334, 0.7269854188214664, 0.9935305161087549, 0.9376545736266714, 2.9639481397831227]]
directional derivative FD relative max 1.1649794273092699e-08

progress 200 accept [0.925 0.93  0.925 0.96  0.96  0.93 ] current mean [0.59722222 0.36805556 0.51388889 0.27777778 0.37901614 0.43770473
 0.43055556 0.39755704 0.6160978  0.13469071 2.89874364]
progress 400 accept [0.9125 0.89   0.9175 0.9425 0.9225 0.9075] current mean [0.44444444 0.21469907 0.41666667 0.1875     0.42290887 0.42119695
 0.45833333 0.39693472 0.61662504 0.13433121 2.88697756]
progress 600 accept [0.90166667 0.89333333 0.91166667 0.92833333 0.91333333 0.91833333] current mean [0.57638889 0.3365162  0.48611111 0.29861111 0.3983589  0.43915254
 0.5        0.40149754 0.61633956 0.13803889 3.07160258]
progress 800 accept [0.89125 0.89    0.8925  0.91375 0.91375 0.91125] current mean [0.57638889 0.33883102 0.48611111 0.22222222 0.37917177 0.43899446
 0.54166667 0.4027067  0.62209199 0.13846364 2.85007827]

progress 1000 accept [0.885 0.895 0.884 0.905 0.905 0.911] current mean [0.58333333 0.34780093 0.43055556 0.18055556 0.3972595  0.44464118
 0.52777778 0.39663698 0.60442902 0.13925498 2.90807937]
progress 1200 accept [0.8875     0.89583333 0.87916667 0.90166667 0.89666667 0.91083333] current mean [0.48611111 0.25810185 0.44444444 0.19444444 0.42519939 0.42621053
 0.52777778 0.39881021 0.61775045 0.13634317 2.9821633 ]
steps 1200 seed 603 retained 200 blocks 10 accept [0.8875     0.89583333 0.87916667 0.90166667 0.89666667 0.91083333]
means p5win,p5win2,event,recross joint,P3 norm,P5 norm,phase sign event,kinetic/coord,radialZ2,radialY2,maxr [0.5489583333333331, 0.31135416666666665, 0.49590277777777775, 0.24736111111111111, 0.39822983576219784, 0.4369668485865334, 0.49486111111111125, 0.3990502372084468, 0.6146600653162193, 0.1375398158696824, 2.9258459491122557]
batch SE heuristic [0.0029314680258474973, 0.0031929848245090993, 0.0027845227666663617, 0.0030788998682012556, 0.0012214795655374636, 0.0013235784537074776, 0.0024002516302837162, 0.00024925042429339747, 0.0013915397953026298, 0.00018270277770487345, 0.01093201397811277] chains [[0.5489583333333334, 0.3101996527777778, 0.48583333333333334, 0.23208333333333328, 0.39927617268123106, 0.4396691395286836, 0.4879166666666667, 0.3982846389424115, 0.6108985820661071, 0.1374895064298845, 2.925978238555595], [0.55125, 0.31480902777777775, 0.5037499999999999, 0.2566666666666667, 0.39506296336354735, 0.4323732059864086, 0.495, 0.39915280655952146, 0.6176833294597411, 0.13732466273261404, 2.9377910321706433], [0.5429166666666667, 0.30501736111111105, 0.4966666666666667, 0.24770833333333334, 0.3979483479898149, 0.43489984955511496, 0.5004166666666667, 0.3996776225194797, 0.615763897091931, 0.13820186222242098, 2.884808921222125], [0.5472916666666667, 0.3087413194444445, 0.5008333333333334, 0.2502083333333333, 0.39995984642396143, 0.4362091471834827, 0.49874999999999997, 0.39935616567889964, 0.6155138887134792, 0.13716907032535247, 2.9005547956700166], [0.5633333333333332, 0.3284201388888889, 0.48958333333333337, 0.24937500000000004, 0.39674603866087865, 0.44429688984679067, 0.4933333333333333, 0.3993572810847719, 0.6167093037557069, 0.13791119806837832, 2.9313286393589957], [0.5399999999999999, 0.3009375, 0.49874999999999997, 0.248125, 0.4003856454537524, 0.4343528594187199, 0.49375, 0.3984729084655971, 0.6113913908103508, 0.13714259543944401, 2.9746140676961597]]
discrete susceptibility 0.23997395833333846 recross conditional 0.4988096905195351 actual pair entry counts [[[999.0, 1166.0], [1166.0, 1469.0]], [[945.0, 1209.0], [1209.0, 1437.0]], [[1002.0, 1192.0], [1192.0, 1414.0]], [[971.0, 1202.0], [1202.0, 1425.0]], [[921.0, 1175.0], [1175.0, 1529.0]], [[1011.0, 1197.0], [1197.0, 1395.0]]]
stationary pair entropy production exactly zero (cyclic); path law reversible by symmetric radial kernel

```

## Third virial run
```text
native 190,364 links,180 oriented diamonds, cycle rank175, per solid [12, 24, 24, 60, 60] dual graph degree-four; all exact corner cancellation at flat
diamond dual per solid 0 size 12 spectral gap 2.0 max 6.000000000000003
diamond dual per solid 1 size 24 spectral gap 0.9999999999999991 max 7.000000000000003
diamond dual per solid 2 size 24 spectral gap 0.9999999999999989 max 7.000000000000002
diamond dual per solid 3 size 60 spectral gap 0.38196601125010343 max 6.618033988749903
diamond dual per solid 4 size 60 spectral gap 0.3819660112501013 max 6.618033988749899
Haar trace D^4 4896 flat 3456
actual null ranks geometry/history 47 2 edge ranks [3, 7, 5, 19, 11] traces 699.9999999999999 880.0 positive minimum 0.7639320225002102
incidence row counts Counter({'history': 480, 'vertex': 90, 'face': 90, 'edge': 50}) row arities Counter({np.int64(2): 660, np.int64(3): 32, np.int64(5): 12, np.int64(4): 6}) coordinate occurrences Counter({np.int64(2): 90, np.int64(3): 64, np.int64(15): 64, np.int64(5): 24, np.int64(4): 12})
proper colour count 8 sizes [67 66 56 26 15  8  8  8] geometry colours [59 58 48 18  7] history colours [8 8 8 8 8 8 8 8] max graph degree 15
trace tail individual coordinate upper power -2.0 time slices per colour (integer alternative) 3
initial actions [354.35387031596315, 8736.528030893298, 33960.77853242403, 123457.13401794303, 8609.372973442138, 25676.527902072437] initial observables [[0.20833333333333334, 0.04340277777777778, 0.4166666666666667, 0.25, 0.05149491082259559, 0.03962216152695521, 0.5, 0.01698967605667671, 0.01300622755429794, 0.01230899567566844, 0.36813875959240383], [0.5416666666666666, 0.29340277777777773, 0.75, 0.5833333333333334, 1.1154016210285176, 1.2387029763329716, 0.4166666666666667, 0.34285646402773257, 0.31585529895077413, 0.32554603289301903, 1.7093107075188698], [0.625, 0.390625, 0.5, 0.2916666666666667, 4.920591334570217, 5.7723037452404755, 0.4166666666666667, 0.8609964435025244, 1.3059005232449166, 1.3288313285635878, 3.4095806702213984], [0.5, 0.25, 0.4166666666666667, 0.08333333333333333, 19.31428810579538, 18.530746247898936, 0.4166666666666667, 1.9679264002302763, 5.070106309406799, 4.893692974167926, 7.355409504733463], [0.5, 0.25, 0.5833333333333334, 0.2916666666666667, 0.9621008719049774, 1.0047155554133649, 0.5, 0.40288894959632576, 1.220341933825599, 0.24159760718416193, 5.490837285801774], [0.375, 0.140625, 0.5, 0.2916666666666667, 4.428020069066257, 4.069095279739554, 0.5, 0.7251384108896208, 0.9620632220955737, 1.011136325974075, 2.8401069368708938]]
directional derivative FD relative max 1.232485490622697e-08

progress 200 accept [0.955 0.965 0.955 0.96  0.955 0.995] current mean [0.50694444 0.26128472 0.5        0.25       0.38137135 0.42731752
 0.55555556 0.39805181 0.61387214 0.13825844 2.84052334]
progress 400 accept [0.9425 0.9525 0.95   0.955  0.96   0.97  ] current mean [0.5        0.25289352 0.5        0.25       0.42023342 0.41593101
 0.51388889 0.39737961 0.60591204 0.13971533 2.86586527]
progress 600 accept [0.94166667 0.94333333 0.96       0.95333333 0.95       0.965     ] current mean [0.60416667 0.37181713 0.54166667 0.29861111 0.38236056 0.46405241
 0.51388889 0.3983739  0.61182795 0.13874113 2.85482565]
steps 600 seed 604 retained 100 blocks 5 accept [0.94166667 0.94333333 0.96       0.95333333 0.95       0.965     ]
means p5win,p5win2,event,recross joint,P3 norm,P5 norm,phase sign event,kinetic/coord,radialZ2,radialY2,maxr [0.5449305555555556, 0.30671585648148153, 0.49722222222222234, 0.24833333333333335, 0.3992629063731928, 0.435009428137692, 0.5023611111111111, 0.3987342766394289, 0.6117418268632443, 0.13767965372575325, 2.8894277293120125, 0.3842236723889584, 0.21047118596167352, -0.0007632985234769143, 0.003910576328375278, 2.000210679723192, 0.1359141281253869, 0.14334118503242047, 110.11987490512472, -0.9471223141405193]
batch SE heuristic [0.004718787487622411, 0.0050171282075587974, 0.003849693004407261, 0.003962175489610795, 0.0020479954870839304, 0.0017982371228522378, 0.004077999748622584, 0.0003842820667689811, 0.0020493107890726834, 0.00027776703512529986, 0.01897064858329057, 0.00035377136833884604, 0.0002350263733741696, 1.499042970781093e-05, 2.1722514195601093e-05, 0.0015237487261926736, 0.00034214884648434195, 0.00876277326204473, 0.579771271061553, 0.3149252086002764] chains [[0.54125, 0.3017534722222222, 0.495, 0.2416666666666667, 0.3986939646978505, 0.4357085863166487, 0.49416666666666664, 0.3987062304814608, 0.61155621711116, 0.13727036899550607, 2.9017061976264125, 0.3837659124174596, 0.21069026776096594, -0.0007384573376959644, 0.00391292103105307, 1.9997611334308967, 0.13594167031865606, 0.1458635470101038, 109.3806767325298, -0.9635793578333487], [0.5366666666666667, 0.2980208333333333, 0.4925, 0.24125000000000002, 0.4034423211513157, 0.43604180181024865, 0.5033333333333332, 0.39698076035933183, 0.6035275199370551, 0.1380653368495684, 2.877011784038874, 0.3835287663263509, 0.20931565831616195, -0.0007948159918273153, 0.003962052518855816, 1.9931141321036303, 0.1344283362102315, 0.15652845868012874, 108.93942966541715, -2.406336256758929], [0.5691666666666666, 0.33208333333333334, 0.5058333333333334, 0.25666666666666665, 0.3903553425294642, 0.43962006920198815, 0.4999999999999999, 0.39780679843298833, 0.6055740065579285, 0.13843293621451544, 2.831162819778152, 0.3845444237798016, 0.21103666208817767, -0.0007013131309265463, 0.0038626670403708275, 2.000122497370639, 0.13505408835959293, 0.16169050071831964, 110.72345624002101, -1.6893400984414648], [0.5370833333333334, 0.30039930555555555, 0.4916666666666666, 0.24250000000000002, 0.397559105886362, 0.42883026327942175, 0.5191666666666667, 0.39984409862715076, 0.6145846204512179, 0.13733163441921592, 2.82179496271504, 0.3856155610286375, 0.20993438872655643, -0.0007667560672949495, 0.003884609840623783, 2.0040262679253, 0.1364555260123211, 0.10295421798171114, 112.36875935989784, -0.05247007704432567], [0.5354166666666667, 0.29609375, 0.49499999999999994, 0.2479166666666667, 0.40765466600950706, 0.4347051428277882, 0.5, 0.4004171323522979, 0.6232455059518979, 0.13792298416842075, 2.9931153619795445, 0.38345794496817004, 0.21116515913492084, -0.0007788274162229457, 0.003939283457548475, 2.003501124492303, 0.13748499168126785, 0.16625151704712482, 108.8716502026411, 0.44748430458874455], [0.55, 0.31194444444444447, 0.5033333333333333, 0.25999999999999995, 0.3978720379646571, 0.4351507053900561, 0.49750000000000005, 0.39865063958334374, 0.6119630911702079, 0.137054661707293, 2.9117752497340543, 0.38442942581333106, 0.210684979743258, -0.0007996211968937638, 0.003901924081799698, 2.0007389230163835, 0.13612015617025203, 0.12675886875713482, 110.43527723024147, -1.0184923993537918]]
discrete susceptibility 0.23439710648148138 recross conditional 0.4994413407821228 actual pair entry counts [[[507.0, 594.0], [594.0, 705.0]], [[521.0, 591.0], [591.0, 697.0]], [[427.0, 607.0], [607.0, 759.0]], [[521.0, 590.0], [590.0, 699.0]], [[521.0, 594.0], [594.0, 691.0]], [[476.0, 604.0], [604.0, 716.0]]]
virial added columns geom,history,cubic,quartic,virial,conditional varT/d,centred T2/d,G2/d,cross/d [0.3842236723889584, 0.21047118596167352, -0.0007632985234769143, 0.003910576328375278, 2.000210679723192, 0.1359141281253869, 0.14334118503242047, 110.11987490512472, -0.9471223141405193]
exact virial target 2 from dimension, sample 2.000210679723192 batch SE 0.0015237487261926736
single-measure response Var(T)/d,Var(G)/d,Cov(T,G)/d 0.26948918206478706 0.2943740816146061 0.08852735558327895
normalized heat logR derivative/d 0.6012657233605712 second/d -0.12924509457464184 mixed logR/logG/d 0.08852735558327895 logG second/d -0.08984959077435228
stationary pair entropy production exactly zero (cyclic); path law reversible by symmetric radial kernel

```

## Final sparse determinant and stiffness replay (includes repaired quadrature)
```text
native history spectrum (array([ 0., 10., 16., 18.]), array([ 1,  6, 15, 10])) R,N,n 1.3357057070547476 24 768 log pseudodet 2154.8054900172656
k 0 cycle quadratic matrix [[0.00927573407676908]] eigenvalues [0.00927573407676908] direction prediction 0.004545109697616849
  eps 0.1 lambda/eps2 0.00454509680929987 det/pseudodet/eps2 0.004537690866882295
  eps 0.02 lambda/eps2 0.004545109188162201 det/pseudodet/eps2 0.004544812758209558
  eps 0.004 lambda/eps2 0.004545109731426636 det/pseudodet/eps2 0.004545097819743057
k 1 cycle quadratic matrix [[0.00927573407676908, 0.00028986668989903374], [0.00028986668989903374, 0.005794669878367398]] eigenvalues [0.005770697886821632, 0.009299706068314845] direction prediction 0.010221406666610667
  eps 0.1 lambda/eps2 0.010195850148878237 det/pseudodet/eps2 0.010191761738349032
  eps 0.02 lambda/eps2 0.010220382168358475 det/pseudodet/eps2 0.010220218966138781
  eps 0.004 lambda/eps2 0.010221365589398092 det/pseudodet/eps2 0.010221359155651108
k 2 cycle quadratic matrix [[0.00927573407676908, 0.00028986668989903374, 0.00028986668989903374], [0.00028986668989903374, 0.005794669878367398, 0.00044822970124091247], [0.00028986668989903374, 0.0004482297012409123, 0.005794669878367398]] eigenvalues [0.005346440177126485, 0.006188467800554862, 0.009330165855822525] direction prediction 0.010973693929653907
  eps 0.1 lambda/eps2 0.010943809768047937 det/pseudodet/eps2 0.01094059519300102
  eps 0.02 lambda/eps2 0.010972495739660056 det/pseudodet/eps2 0.010972367623256561
  eps 0.004 lambda/eps2 0.010973646280675764 det/pseudodet/eps2 0.010973640873621777
k 3 cycle quadratic matrix [[0.00927573407676908, 0.00028986668989903374, 0.00028986668989903374, 0.00028986668989903374], [0.00028986668989903374, 0.005794669878367398, 0.00044822970124091247, 4.366433482992563e-05], [0.00028986668989903374, 0.0004482297012409123, 0.005794669878367398, 0.00044822970124091247], [0.00028986668989903374, 4.3664334829925695e-05, 0.0004482297012409123, 0.005794669878367398]] eigenvalues [0.005180738622221913, 0.005751005543537473, 0.006366280479942167, 0.009361719066169725] direction prediction 0.013060341251096272
  eps 0.1 lambda/eps2 0.013020875449362894 det/pseudodet/eps2 0.013026627890493369
  eps 0.02 lambda/eps2 0.013058758811991922 det/pseudodet/eps2 0.013058990708038579
  eps 0.004 lambda/eps2 0.01306027795153584 det/pseudodet/eps2 0.013060287226198999
k 4 cycle quadratic matrix [[0.00927573407676908, 0.00028986668989903374, 0.00028986668989903374, 0.00028986668989903374, 0.00028986668989903374], [0.00028986668989903374, 0.005794669878367398, 0.00044822970124091247, 4.366433482992563e-05, 1.1905672533335893e-05], [0.00028986668989903374, 0.0004482297012409123, 0.005794669878367398, 0.00044822970124091247, 4.366433482992563e-05], [0.00028986668989903374, 4.3664334829925695e-05, 0.0004482297012409123, 0.005794669878367398, 0.00044822970124091247], [0.00028986668989903374, 1.190567253333591e-05, 4.3664334829925695e-05, 0.0004482297012409123, 0.005794669878367398]] eigenvalues [0.0051049634200454035, 0.005482506616763856, 0.006024240962915149, 0.006449623223826819, 0.00939307936668745] direction prediction 0.018854366114505916
  eps 0.1 lambda/eps2 0.01876417767264906 det/pseudodet/eps2 0.01880455529611582
  eps 0.02 lambda/eps2 0.018850745305441563 det/pseudodet/eps2 0.01885237196948602
  eps 0.004 lambda/eps2 0.01885422133157073 det/pseudodet/eps2 0.018854286345837218
psi 0.3 I0,I1,I2 [1234.4609231709917, np.float64(434.242555376921), np.float64(216.1967805819496)] scaled psi2*I0 psi*I1 I2/log 111.10148308538925 130.2727666130763 179.56948845118717 psi2 I2power2 7011.579261012128
psi 0.03 I0,I1,I2 [119822.80812005464, np.float64(4547.797054495888), np.float64(478.7085578488209)] scaled psi2*I0 psi*I1 I2/log 107.84052730804918 136.43391163487664 136.51808179602332 psi2 I2power2 5989.991639120964
psi 0.003 I0,I1,I2 [11978722.4952197, np.float64(45501.705294530155), np.float64(732.706982237106)] scaled psi2*I0 psi*I1 I2/log 107.80850245697731 136.50511588359046 126.12996158965225 psi2 I2power2 5957.687960046302
psi 0.0003 I0,I1,I2 [1197868691.8457766, np.float64(455019.4295231495), np.float64(986.4404959817766)] scaled psi2*I0 psi*I1 I2/log 107.80818226611987 136.50582885694485 121.60670153769415 psi2 I2power2 5957.156273822479
psi 3e-05 I0,I1,I2 [119786865626.88603, np.float64(4550195.35912421), np.float64(1240.169680609455)] scaled psi2*I0 psi*I1 I2/log 107.80817906419743 136.50586077372628 119.0831944089673 psi2 I2power2 5957.15123309069
exact-leading seam coefficient k 1 Schur 0.009261234079413459 detD 0.005794669878367398 I1*psi 136.50583621527716  
exact-leading seam coefficient k 2 Schur 0.009248816232955774 detD 3.337728913418392e-05 I2/log 110.19314859902988 I2power2*psi2 5957.148775774406
quadratic seam patch overlap 0.002 raw 2.5198649081826854e-08 quadratic 2.5198663490871043e-08 relative 5.718177947811043e-07
quadratic seam patch overlap 0.001 raw 6.299664973275129e-09 quadratic 6.299665872717761e-09 relative 1.427762440497915e-07
quadratic seam patch overlap 0.0003 raw 5.669699269038504e-10 quadratic 5.669699285445984e-10 relative 2.8938889062857243e-09
quadratic seam patch overlap 0.0001 raw 6.29966645534716e-11 quadratic 6.29966587271776e-11 relative 9.248576215981075e-08

root quadrature order 36 seam patch radius 0.0 Z times pseudodet squared 34320.66513653757 folded psi2 0.20076309222457125 cos2psi 0.7197337048335237
root quadrature order 72 seam patch radius 0.0 Z times pseudodet squared 34320.47268392468 folded psi2 0.20076421800689678 cos2psi 0.719732133235695
root quadrature order 108 seam patch radius 0.0003 Z times pseudodet squared 34320.459900732145 folded psi2 0.20076429278466812 cos2psi 0.7197320288455397
root quadrature order 108 seam patch radius 0.0001 Z times pseudodet squared 34320.45990147014 folded psi2 0.20076429278035107 cos2psi 0.7197320288515663
root quadrature order 144 seam patch radius 0.0001 Z times pseudodet squared 34320.45762048947 folded psi2 0.2007643061233941 cos2psi 0.7197320102246093
SPARSE HISTORY FLUX TEST COMPLETE; free determinant diagnostic and analytic full-portal bounds, no physical identification
stiff analytic Laplace order 80 Z/kappa^1.5 coefficient 295675.18014977075 kappa Epsi2 0.04708691929032034
stiff analytic Laplace order 160 Z/kappa^1.5 coefficient 295680.5110424572 kappa Epsi2 0.047075671717430045
stiff analytic Laplace order 320 Z/kappa^1.5 coefficient 295681.8544106611 kappa Epsi2 0.04707284093769971
compact stiff kappa 1.0 Z/pseudodet factors 195767.18551739215 Z/kappa^1.5 195767.18551739215 kappa Epsi2 0.06413251715416284
compact stiff kappa 4.0 Z/pseudodet factors 2126790.844731065 Z/kappa^1.5 265848.8555913831 kappa Epsi2 0.05616304946040382
compact stiff kappa 16.0 Z/pseudodet factors 18502814.20586426 Z/kappa^1.5 289106.4719666291 kappa Epsi2 0.052088279871058095
compact stiff kappa 64.0 Z/pseudodet factors 150566935.0061413 Z/kappa^1.5 294076.04493386974 kappa Epsi2 0.04976917613775565
compact stiff kappa 256.0 Z/pseudodet factors 1209493554.110027 Z/kappa^1.5 295286.5122338933 kappa Epsi2 0.048470904430721086
compact stiff kappa 1024.0 Z/pseudodet factors 9685909209.836483 Z/kappa^1.5 295590.4910228419 kappa Epsi2 0.04778337986740109
compact stiff kappa 4096.0 Z/pseudodet factors 77508808773.3979 Z/kappa^1.5 295672.640889732 kappa Epsi2 0.047429083398243636
STIFFNESS LIMIT CHECK COMPLETE; relative compact dynamics explicitly varying, no coefficient selected

```

## Central gauge cycle check
```text
native 190,364 links,180 oriented diamonds, cycle rank175, per solid [12, 24, 24, 60, 60] dual graph degree-four; all exact corner cancellation at flat
diamond dual per solid 0 size 12 spectral gap 2.0 max 6.000000000000003
diamond dual per solid 1 size 24 spectral gap 0.9999999999999991 max 7.000000000000003
diamond dual per solid 2 size 24 spectral gap 0.9999999999999989 max 7.000000000000002
diamond dual per solid 3 size 60 spectral gap 0.38196601125010343 max 6.618033988749903
diamond dual per solid 4 size 60 spectral gap 0.3819660112501013 max 6.618033988749899
Haar trace D^4 4896 flat 3456
actual null ranks geometry/history 47 2 edge ranks [3, 7, 5, 19, 11] traces 699.9999999999999 880.0 positive minimum 0.7639320225002102
incidence row counts Counter({'history': 480, 'vertex': 90, 'face': 90, 'edge': 50}) row arities Counter({np.int64(2): 660, np.int64(3): 32, np.int64(5): 12, np.int64(4): 6}) coordinate occurrences Counter({np.int64(2): 90, np.int64(3): 64, np.int64(15): 64, np.int64(5): 24, np.int64(4): 12})
proper colour count 8 sizes [67 66 56 26 15  8  8  8] geometry colours [59 58 48 18  7] history colours [8 8 8 8 8 8 8 8] max graph degree 15
trace tail individual coordinate upper power -2.0 time slices per colour (integer alternative) 3

full central gauge 254 leaf action [41969.25503002 16202.07041319] covariant [41969.25503003 16202.07041319] fixed [41969.25503003 16202.07041319] flux residuals 1.7763568394002505e-15 3.552713678800501e-15
leaves 190 nodes 4584 links 11304 independent cycles 6721 spatial 2160 relative temporal 4560 root 1
leaves 254 nodes 6120 links 14376 independent cycles 8257 spatial 2160 relative temporal 6096 root 1
sparse history relative cycles with same full geometry 6725 trace finite case (2+2) 6729 second-moment finite case (4+4); not physically selected

```

## Exact sign action/energy checks
```text
native 190,364 links,180 oriented diamonds, cycle rank175, per solid [12, 24, 24, 60, 60] dual graph degree-four; all exact corner cancellation at flat
diamond dual per solid 0 size 12 spectral gap 2.0 max 6.000000000000003
diamond dual per solid 1 size 24 spectral gap 0.9999999999999991 max 7.000000000000003
diamond dual per solid 2 size 24 spectral gap 0.9999999999999989 max 7.000000000000002
diamond dual per solid 3 size 60 spectral gap 0.38196601125010343 max 6.618033988749903
diamond dual per solid 4 size 60 spectral gap 0.3819660112501013 max 6.618033988749899
Haar trace D^4 4896 flat 3456
actual null ranks geometry/history 47 2 edge ranks [3, 7, 5, 19, 11] traces 699.9999999999999 880.0 positive minimum 0.7639320225002102

incidence row counts Counter({'history': 480, 'vertex': 90, 'face': 90, 'edge': 50}) row arities Counter({np.int64(2): 660, np.int64(3): 32, np.int64(5): 12, np.int64(4): 6}) coordinate occurrences Counter({np.int64(2): 90, np.int64(3): 64, np.int64(15): 64, np.int64(5): 24, np.int64(4): 12})
proper colour count 8 sizes [67 66 56 26 15  8  8  8] geometry colours [59 58 48 18  7] history colours [8 8 8 8 8 8 8 8] max graph degree 15
trace tail individual coordinate upper power -2.0 time slices per colour (integer alternative) 3
independent per-slice conjugation covariance exactly checked, sign nonzero sample min 0.008313079487765745
N 3 exact cyclic counts [2, 0, 6, 0] mean 1.5 variance 0.75
N 4 exact cyclic counts [2, 0, 12, 0, 2] mean 2.0 variance 1.0
N 8 exact cyclic counts [2, 0, 56, 0, 140, 0, 56, 0, 2] mean 4.0 variance 2.0
N 24 exact cyclic counts [2, 0, 552, 0, 21252, 0, 269192, 0, 1470942, 0, 3922512, 0, 5408312, 0, 3922512, 0, 1470942, 0, 269192, 0, 21252, 0, 552, 0, 2] mean 12.0 variance 6.0
u 0.001 angle mean cos 0.0004999999375000103 variance cos 0.49999981250005215 quadrature residuals -6.006480035569695e-17 0.0
u 0.1 angle mean cos 0.04993760398793892 variance cos 0.4981301958285546 quadrature residuals -2.7755575615628914e-17 0.0
u 1.0 angle mean cos 0.4463899658965346 variance cos 0.354346032450356 quadrature residuals 1.6653345369377348e-16 -3.3306690738754696e-16
u 10.0 angle mean cos 0.9485998259548459 variance cos 0.0052983876029514265 quadrature residuals 1.1102230246251565e-16 0.0
u 100.0 angle mean cos 0.9949873730051687 variance cos 5.025383022150276e-05 quadrature residuals -3.3306690738754696e-16 5.551115123125783e-16
uniform scaling virial direct vs action gradient [13175.13255275886, 13143.855517781372, 13208.030575357001] [13175.13255275886, 13143.85551778137, 13208.030575357]
log R derivatives first residual [1.5113259905774612e-06, 1.5122434433578746e-06, 1.517018063168507e-06] second residual [-3.329265632601164e-05, -8.024222324820585e-06, -7.018310043349629e-06]
EXACT SIGN CLOCK, REVERSIBLE ACTIVITY AND CONDITIONAL ENERGY DERIVATIVES COMPLETE

```
