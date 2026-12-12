# Executable replay — 20261212T193132Z

All prior immutable helper prefixes available at pinned [T1 184120Z REPLAY](https://github.com/con123-gif/URT-Enhanced-v2.0/blob/cb9d217170d404c46723e8cef62434b387e4a5a2/claude_team/cathedral_bots/entropy_dynamics/runs/20261212T184120Z/REPLAY.md). Copy their named fenced code to files; the earlier helper imports need the complete dependency prefixes. New files below. Public NOV7 path research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py SHA256 5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd. No private source bytes. Python3 NumPy SciPy, C++17. Random seeds fixed numerical proposals, GCC RNG version may affect output. Original old near-singular conditional CDF in helper retained for historical reproduction; final new script monkeypatches locally and asserts exact self-return. First replica attempt empty tuple dtype error and CDF import name collision repaired (OUTPUT). Original long bridge old mod3 driver incorrect for order2; final driver recomputes correct Z2. This is a fixed finite positive screw calculation, not external observation.

```bash
# Set up immutable helpers from prior T1 REPLAY, pinned commit
# cb9d217170d404c46723e8cef62434b387e4a5a2 at
# claude_team/cathedral_bots/entropy_dynamics/runs/20261212T184120Z/REPLAY.md
# Copy its named helper code blocks (NOT the large old run commands).
# Obtain public NOV7 as nov7.py and verify SHA256 per REPORT.
g++ -O3 -std=c++17 entropy_periodic_shape_sampler.cpp -o entropy_periodic_shape_sampler
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python entropy_screw_graph_shapes.py 2 2 2 2 0 20000 entropy_193132_N2_raw
python entropy_screw_graph_shapes.py 2 2 2 2 1 20000 entropy_193132_N2_screw
python entropy_screw_graph_shapes.py 4 2 2 2 1 12000 entropy_193132_N4_screw
for label in N2_raw N2_screw N4_screw; do
  for k in 0 1 2; do
    ./entropy_periodic_shape_sampler entropy_193132_${label}/shape_input.txt $((193140+k)) $k entropy_193132_${label}/chain_${k}.txt
  done
done
python -u entropy_screw_joint.py nov7.py entropy_193132_N2_raw entropy_193132_N2_screw entropy_193132_N4_screw
python entropy_screw_graph_shapes.py 2 2 2 2 0 60000 entropy_193132_N2_raw_long
python entropy_screw_graph_shapes.py 2 2 2 2 1 60000 entropy_193132_N2_screw_long
for label in N2_raw_long N2_screw_long; do
  for k in 0 1 2; do
    ./entropy_periodic_shape_sampler entropy_193132_${label}/shape_input.txt $((193200+k)) $k entropy_193132_${label}/chain_${k}.txt
  done
done
python -u entropy_193132_volume.py nov7.py entropy_193132
python -u entropy_region_null_readout.py nov7.py entropy_193132_N2_screw entropy_193132_N4_screw
python -u entropy_region_readout_check.py nov7.py entropy_193132_N2_screw entropy_193132_N4_screw
python -u entropy_region_replica.py nov7.py
python -u entropy_region_clock_cdf.py nov7.py entropy_193132_N2_screw entropy_193132_N4_screw
```

## entropy_region_null_readout.py

```python
#!/usr/bin/env python3
"""Gauge-invariant regional readout in the all-49-null positive screw state.

Compute an information lower-bound formula from the SAME compact joint
measure (zero-chart importance representation, finite-d complement not
numerically integrated). All nulls: 47 charge1 and 2 charge2. No added mass,
no physical entropy/area identification. d variation is a regulator test.
"""
from entropy_screw_joint import *
from scipy.constants import pi
from itertools import combinations

EULER=0.577215664901532860606512

def grouped_pairs(m):
    L=tuple(int(i) for i in m['L']); N,*sp=L
    sites=list(product(*(range(i) for i in L)))
    assert all(i==2 for i in sp)
    grp={i:[] for i in (1,2,3)}
    # Same slice, each unordered pair; both orientations for h(X).
    for i,j in combinations(range(len(sites)),2):
        if sites[i][0]!=sites[j][0]:continue
        k=sum(a!=b for a,b in zip(sites[i][1:],sites[j][1:]))
        grp[k].extend([(i,j),(j,i)])
    return [np.array(grp[i]).T for i in (1,2,3)]

def cov_rows(e,U,width):
    # Each row generates the scaled proper complex Gaussian field d z_x.
    assert e.min()>0
    return U*(width*np.sqrt(2/e))[None,:]

def pair_stats(R,S,i,j):
    x=R[i];y=R[j];u=S[i];v=S[j]
    vx=np.sum(abs(x)**2,axis=1);vy=np.sum(abs(y)**2,axis=1)
    ux=np.sum(abs(u)**2,axis=1)
    # Move y to the same phase convention as x. Both relative charges
    # transformed together; W at each vertex is gauge invariant.
    c=np.sum(x.conj()*y,axis=1);phase=c.conj()/abs(c)
    y=y*phase[:,None];v=v*phase[:,None]**2
    a=abs(c)/vx
    res=y-a[:,None]*x
    rr=np.sum(abs(res)**2,axis=1)/vy
    assert rr.max()<1+1e-9
    # Conditional proper complex reference: E|unit(y)-unit(x)|
    # <= pi sqrt(1-r^2)/r, and trivial cap 2.
    p=np.minimum(2,pi*np.sqrt(rr/np.maximum(1-rr,1e-300)))
    delta1=np.sqrt(pi/4*np.sum(abs(y-x)**2,axis=1))
    delta2=np.sqrt(pi/4*np.sum(abs(v-u)**2,axis=1))
    # | |phi_y|-|phi_x| | <= |phi_y-phi_x|. Remaining independent
    # fields can be separated from the reference phase in expectation.
    b0=delta1
    b1=delta1+np.sqrt(pi/4*vy)*p
    b2=delta2+np.sqrt(pi/4*np.sum(abs(v)**2,axis=1))*np.minimum(2,2*p)
    # Conditional marginal differential entropy after quotienting by
    # the phase of the first charge-one null. No Jacobian omitted:
    # first coordinate Rayleigh; other 48 complex coords proper Gaussian.
    hs=.5*np.log(vx)+1+EULER/2-np.log(2)+46*np.log(pi*np.e*vx)+2*np.log(pi*np.e*ux)
    # A separate bounded binary pair readout exact crossing law.
    e1=.5*np.sqrt(rr)
    cu=np.sum(u.conj()*v,axis=1);a2=cu/ux
    res2=v-a2[:,None]*u
    e2=.5*np.sqrt(np.sum(abs(res2)**2,axis=1)/np.sum(abs(v)**2,axis=1))
    return np.stack([hs,b0,b1,b2,e1,e2],axis=1)

def entropy_bound(row):
    hs,b0,b1,b2,p1,p2=row
    # max entropy for fixed absolute first moment: real Laplace and
    # isotropic two-dimensional radial Laplace respectively.
    hd=np.log(2*np.e*b0)+46*np.log(pi*np.e**2*b1*b1/2)+2*np.log(pi*np.e**2*b2*b2/2)
    def hb(p):return -p*np.log(p)-(1-p)*np.log1p(-p)
    return hs-hd,24*np.log(2)-23*hb(p1)-hb(p2),hs,hd

def run(root,width,g2,seed,ns):
    root=Path(root);m=dict(np.load(root/'matrices.npz'));chains=[np.loadtxt(f) for f in sorted(root.glob('chain_*.txt'))]
    aa=np.concatenate(chains);rg=np.random.default_rng(seed);ix=rg.choice(len(aa),ns,replace=False)
    zz=np.load(root/f'active_{int(g2)}.npz')['z'];iz=np.resize(rg.permutation(len(zz)),ns)
    e0=np.maximum(eigh(m['Q0'],eigvals_only=True),0.);grp=grouped_pairs(m);rec=[];lw=[]
    # Active HMC stream independent of gauge proposal, use exactly
    # the determinant/portal correction in entropy_screw_joint.joint.
    for ind,j in enumerate(ix):
        z=zz[iz[ind]];h=((z@M0.T)**2)@U
        a,L=soft(m,aa[j,3:],rg)
        q1,e1,u1,ld1=magnetic(m,a,1,width);q2,e2,u2,ld2=magnetic(m,a,2,width)
        lead=np.log(width*width*L)+float(m['logcof'])
        ln=-47*(ld1-lead)-2*(ld2-lead-np.log(4))
        lsp=-(logdet_positive(e1,zt)-logdet_positive(e0,zt)+logdet_positive(e2,yp)-logdet_positive(e0,yp))
        fs=m['sq']@a;lsq=-.5*np.sum(2*np.sin(width*fs/2)**2)
        Gs=[invq(e2,u2,x) for x in (18.,16.)]
        G0=[np.linalg.inv(m['Q0']+x*np.eye(len(q1))) for x in (18.,16.)]
        Wdiff=-.5*sum(np.vdot(h[:,4*k:4*k+4],(Gs[k]-G0[k])@h[:,4*k:4*k+4]).real for k in (0,1))
        lw.append(ln+lsp+lsq-.5*np.vdot(z,(q1-m['Q0'])@z).real-g2*Wdiff)
        R=cov_rows(e1,u1,width);S=cov_rows(e2,u2,width)
        rec.append([pair_stats(R,S,i,j).mean(0) for i,j in grp])
    rec=np.array(rec);lw=np.array(lw);w=np.exp(lw-lw.max());w/=w.sum();r=np.einsum('n,nij->ij',w,rec)
    print('region chart',root.name,'width',width,'g²',g2,'seed',seed,'n',ns,'ESS',1/(w@w),'max log weight',max(abs(lw)),flush=True)
    for k,row in enumerate(r,1):
        b=entropy_bound(row);spl=[]
        for part in np.array_split(np.arange(ns),4):
            v=w[part];v=v/v.sum();spl.append(entropy_bound(np.einsum('n,ni->i',v,rec[part,k-1]))[0])
        print(' same-slice Hamming',k,'h,b0,b1,b2,p1,p2',row.tolist(),'MI formula, binary lower, h, hdiff',list(b),'split',spl,flush=True)
    return r

if __name__=='__main__':
    for root in sys.argv[2:]:
        for g2 in (0.,1.):
            vals=[]
            for width in (2*d,d,.5*d):
                r=run(root,width,g2,193177,512);vals.append(np.array([entropy_bound(row)[0] for row in r]))
            print('half-width MI lower-formula growth/log2',root,'g²',g2,((vals[2]-vals[0])/np.log(4)).tolist(),flush=True)
        # separate gauge/source sample for diagnostic stochastic precision
        run(root,d,1.,193178,512)
    print('regional quotient readout complete',flush=True)
```

## entropy_region_readout_check.py

```python
#!/usr/bin/env python3
"""Independent proper-complex sampling of quotient readout and its
finite moment/entropy inequalities. No native new dynamics introduced."""
from entropy_region_null_readout import *
from scipy.special import i0e

def check(root):
    m=dict(np.load(Path(root)/'matrices.npz'));w=np.loadtxt(Path(root)/'chain_0.txt',max_rows=1)[3:]
    rg=np.random.default_rng(193211);a,L=soft(m,w,rg)
    _,e1,U1,_=magnetic(m,a,1,d);_,e2,U2,_=magnetic(m,a,2,d)
    R=cov_rows(e1,U1,d);S=cov_rows(e2,U2,d);i,j=0,7
    h,b0,b1,b2,p1,p2=pair_stats(R,S,np.array([i]),np.array([j]))[0]
    n=120000;C=[];sd=[];raw=0.
    for T,k in ((R,47),(S,2)):
        X=T[[i,j]];vx=np.vdot(X[0],X[0]).real;v2=np.vdot(X[1],X[1]).real;c=np.vdot(X[0],X[1]);a=c/vx
        residual=X[1]-a*X[0];vv=np.vdot(residual,residual).real
        raw-=k*np.log(vv/v2)
        z=(rg.normal(size=(n,k))+1j*rg.normal(size=(n,k)))/np.sqrt(2)
        zz=(rg.normal(size=(n,k))+1j*rg.normal(size=(n,k)))/np.sqrt(2)
        x=np.sqrt(vx)*z;y=a*x+np.sqrt(vv)*zz
        C.append((x,y));sd.append(vx)
    x,y=C[0];u,v=C[1]
    def dress(x,u):
        r=abs(x[:,0]);p=x[:,0].conj()/r
        return r,x[:,1:]*p[:,None],u*p[:,None]**2
    A=dress(x,u);B=dress(y,v)
    ang=rg.uniform(-pi,pi,size=n);ph=np.exp(1j*ang)
    AA=dress(x*ph[:,None],u*ph[:,None]**2)
    assert max(np.max(abs(a-b)) for a,b in zip(A,AA))<1e-11
    vals=[np.mean(abs(a-b)) for a,b in zip(A,B)]
    assert all(a0<=b0 for a0,b0 in zip(vals,[b0,b1,b2]))
    logp=np.log(2*A[0]/sd[0])-A[0]**2/sd[0]
    logp-=46*np.log(pi*sd[0])+np.sum(abs(A[1])**2,axis=1)/sd[0]
    logp-=2*np.log(pi*sd[1])+np.sum(abs(A[2])**2,axis=1)/sd[1]
    he=-logp.mean();se=logp.std(ddof=1)/np.sqrt(n)
    assert abs(he-h)<6*se
    lo=entropy_bound([h,b0,b1,b2,p1,p2])[0];assert lo<raw
    print('direct independent fixed-gauge sample',root,'n',n,'mean difference',vals,'bounds',[b0,b1,b2],
          'conditional entropy numerical/exact/SE',he,h,se,'conditional MI lower vs raw MI upper',lo,raw,
          'reference gauge quotient max discrepancy',max(np.max(abs(a-b)) for a,b in zip(A,AA)),flush=True)
    # Rician radius uniform density diagnostic across all relative means;
    # analytical bound follows from e^-t I0(t)<=C/sqrt(1+t), not this grid.
    mx=[]
    for mu in (0.,.01,.1,1.,10.,100.,10000.):
        rr=np.maximum(0.,mu+np.linspace(-8,8,100001));p=2*rr*np.exp(-(rr-mu)**2)*i0e(2*rr*mu)
        mx.append(float(p.max()))
    print('unit-variance Rician radius density maxima',mx,flush=True)

if __name__=='__main__':
    for root in sys.argv[2:]:check(root)
```

## entropy_region_replica.py

```python
#!/usr/bin/env python3
"""Gaussian frozen-flat conditional reduced-region replica, all 254 modes.

Not the dynamical compact gauge trace. Spatial links fixed to pure gauge,
all fields tree dressed, residual global charge zero imposed by Haar.
The uniform positive mass mu is an explicitly diagnostic regulator.
Scalar subregion algebra is the U(1)-invariant algebra; reduced states
commute with regional charge. Positive P^n, N=2n, not raw K^N.
"""
from entropy_periodic_joint_soft import *
from scipy.special import roots_legendre,logsumexp
from itertools import product

def groups():
    out=[]
    for q,ll in [(1,np.r_[np.zeros(47),zp]),(2,np.r_[np.zeros(2),yp])]:
        l,c=np.unique(np.round(ll,11),return_counts=True)
        out.extend((q,x,int(n)) for x,n in zip(l,c))
    assert sum(a[2] for a in out)==254
    return out

def kernels(L,N,mu):
    X=np.array(list(product(*(range(l) for l in L))));p=2*pi*X/np.array(L)
    F=np.exp(1j*X@p.T)/np.sqrt(len(X));assert np.max(abs(F.conj().T@F-np.eye(len(X))))<1e-10
    sp=2*(1-np.cos(p));b=np.abs(np.prod(np.cos(p/2),axis=1))
    b[b<1e-13]=0
    out=[]
    for q,l,m in groups():
        a=1+(l+mu+.75*sp.sum(1))/2
        w=np.sqrt((a-b)*(a+b));e=np.full(len(a),np.inf);ok=b>0;e[ok]=np.arccosh(a[ok]/b[ok])
        t=np.exp(-N*e);A=(F*(w*(1+t*t)/(1-t*t)))@F.conj().T
        B=(F*(2*w*t/(1-t*t)))@F.conj().T
        assert max(abs(A.imag).max(),abs(B.imag).max())<1e-10
        A=A.real;B=B.real;logdet=np.linalg.slogdet(2*(A-B))[1]
        out.append((q,l,m,t,A,B,logdet))
    return X,out

def phase_grid(n,s):
    x,w=roots_legendre(n);u=pi*x/2;v=np.tan(u)
    th=2*np.arctan(s*v);wt=w*s*(1+v*v)/(2*(1+s*s*v*v))
    return th,wt

def phase_scale(ms):
    h=sum(m*2*q*q*np.sum(t/(1-t)**2) for q,l,m,t,A,B,ld in ms)
    return min(1.,1/np.sqrt(max(1,h)))

def proj(ms,nn):
    th,wt=phase_grid(nn,phase_scale(ms));f=np.zeros(len(th))
    for q,l,m,t,*_ in ms:
        f-=m*np.sum(np.log1p(4*t[None,:]*np.sin(q*th[:,None]/2)**2/(1-t[None,:])**2),axis=1)
    return logsumexp(f+np.log(wt))

def logZ(ms):
    return -2*sum(m*np.log1p(-t).sum() for q,l,m,t,*_ in ms)

def swap(ms,ids,nn):
    v=len(ms[0][3]);p=np.arange(2*v);ids=np.asarray(ids,dtype=int);p[ids]+=v;p[ids+v]-=v
    th,wt=phase_grid(nn,phase_scale(ms));a=np.broadcast_to(th[:,None],(nn,nn)).ravel();b=np.broadcast_to(th[None,:],(nn,nn)).ravel()
    ww=np.log(wt[:,None]*wt[None,:]).ravel();f=np.zeros(len(a));f0=0.;mine=1e9
    for q,l,m,t,A,B,ld in ms:
        Ap=block_diag(A,A);Bp=block_diag(B,B)
        base=Ap+Ap[p][:,p]
        # trace (rho R(theta) ⊗ rho R(phi)) Swap_A: S acts on
        # endpoints, global R phases on each copy. The determinant is
        # over complex site coordinates (no square root).
        D=np.exp(1j*q*np.stack((a,b),axis=1)).repeat(v,axis=1)
        C=(Bp[None,:,:]*D[:,None,:])[:,:,p]
        M=base[None,:,:]-C-C.conj().transpose(0,2,1)
        sg,ldm=np.linalg.slogdet(M);assert np.max(abs(sg-1))<1e-7
        f+=m*(2*ld-ldm)
        C0=Bp[:,p];M0=base-C0-C0.T
        mn=eigh(M0,eigvals_only=True)[0];mine=min(mine,mn);assert mn>0
        f0+=m*(2*ld-np.linalg.slogdet(M0)[1])
    return logsumexp(f+ww),f0,mine

def cut(X,L,ids):
    V=len(X);reg=set(ids);d={tuple(x):i for i,x in enumerate(X)};n=0
    for i,x in enumerate(X):
        for k in range(3):
            y=x.copy();y[k]=(y[k]+1)%L[k];j=d[tuple(y)]
            n+=(i in reg)!=(j in reg)
    return n

def run(L,N,mu):
    X,ms=kernels(L,N,mu);_,ms2=kernels(L,2*N,mu);v=len(X)
    ln=proj(ms,96);ln2=proj(ms2,96)
    s0=2*logZ(ms)-logZ(ms2);st=s0+2*ln-ln2
    # Independent global charge projection trace identity.
    se=swap(ms,[],40)
    assert abs(se[1])<1e-7 and abs(se[0]-2*proj(ms,40))<1e-7
    if L==(2,2,2):
        regs=[('single',[0]),('adjacent',[0,1]),('diagonal',[0,7]),('slab',[0,1,2,3]),('checker',[i for i,x in enumerate(X) if x.sum()%2==0])]
    else:regs=[('single',[0]),('half',list(range(v//2)))]
    print('flat scalar neutral replica L,N,mu',L,N,mu,'global free/projected S2',s0,st,'log projector mass',ln,'groups',len(ms),flush=True)
    for tag,ids in regs:
        cs=[i for i in range(v) if i not in ids];rr=[]
        # independent quadrature refinement, no fit. Compare both sides.
        for region in (ids,cs):
            s32,f0,mine=swap(ms,region,32);s64,_,_=swap(ms,region,64)
            rr.append((-s64+2*ln,-f0,abs(s64-s32),mine))
        print(' region',tag,'size',len(ids),'cut',cut(X,L,ids),'S2 A/B,I2',rr[0][0],rr[1][0],rr[0][0]+rr[1][0]-st,
              'unprojected A/B,I2',rr[0][1],rr[1][1],rr[0][1]+rr[1][1]-s0,'quad32/64 errors',rr[0][2],rr[1][2],'min Gaussian eig',rr[0][3],rr[1][3],flush=True)

if __name__=='__main__':
    for L in [(2,2,2),(3,1,1)]:
        for mu in (1e-2,1e-3,1e-4,1e-5):run(L,2,mu)
    print('frozen-flat conditional gauge-neutral replica complete',flush=True)
```

## entropy_region_clock_cdf.py

```python
#!/usr/bin/env python3
"""Repair conditional Gaussian sign crossings at correlations ±1.
Exact self-return zero; integrate Plackett in arcsin coordinate.
Old checkpoint/code unchanged. Same data, no new clock parameter."""
from entropy_screw_joint import *
import entropy_screw_joint as jointmod
from scipy.special import ndtr,roots_legendre

def stable(mu,va,mu2,va2,cov):
    a=-mu/np.sqrt(va);b=-mu2/np.sqrt(va2)
    r=np.clip(cov/np.sqrt(va*va2),-1.,1.)
    pp=ndtr(a);qq=ndtr(b);out=np.zeros_like(r)
    eq=r>=1-1e-13;opp=r<=-1+1e-13;mid=~(eq|opp)
    out[eq]=abs(pp[eq]-qq[eq]);out[opp]=1-abs(pp[opp]+qq[opp]-1)
    u,w=roots_legendre(64);t=np.arcsin(r[mid]);s=t[:,None]*(u+1)/2
    A=a[mid,None];B=b[mid,None]
    # Equivalent positive numerator as sum of squares; stable near |r|=1.
    si=np.sin(s);co=np.cos(s);ex=-.25*((A-B)**2/(1-si)+(A+B)**2/(1+si))
    inte=t*(np.exp(ex)@w)/(4*pi)
    out[mid]=pp[mid]+qq[mid]-2*(pp[mid]*qq[mid]+inte)
    assert out.min()>-1e-10 and out.max()<1+1e-10
    return out.mean()

def test():
    from scipy.integrate import quad
    for r in [-1,-.99999999,-.9,-.2,0,.2,.9,.99999999,1]:
        z=np.array([0.]);v=np.array([1.]);rr=np.array([r]);p=stable(z,v,z,v,rr)
        assert abs(p-np.arccos(r)/pi)<1e-9
        print('Gaussian zero mean rho',r,'cross',p,'exact',np.arccos(r)/pi,flush=True)
    for a,b,r in [(1.,.9,.9999),(1.,1.,.9999999),(-1.,.9,-.9999),(.1,.7,.5)]:
        t=np.arcsin(r);u=quad(lambda s:np.exp(-.25*((a-b)**2/(1-np.sin(s))+(a+b)**2/(1+np.sin(s))))/(2*pi),0,t,epsabs=1e-13)[0]
        exact=ndtr(a)+ndtr(b)-2*(ndtr(a)*ndtr(b)+u)
        v=stable(np.array([-a]),np.ones(1),np.array([-b]),np.ones(1),np.array([r]));assert abs(v-exact)<1e-7
        print('nonzero threshold',a,b,r,'stable/certifying quad',v,exact,flush=True)

if __name__=='__main__':
    test();jointmod.sign_cross=stable
    for root in sys.argv[2:]:
        m=dict(np.load(Path(root)/'matrices.npz'));A=np.concatenate([np.loadtxt(f) for f in sorted(Path(root).glob('chain_*.txt'))]);S=reweight(m,A,512,8421)
        for g2 in (0.,1.):
            zs=np.load(Path(root)/('active_'+str(int(g2))+'.npz'))['z'];Q=m['Q0'];G=[np.linalg.inv(Q+x*np.eye(len(Q))) for x in (18.,16.)];rec=[]
            for z in zs:
                h=((z@M0.T)**2)@U;Gh=np.column_stack([G[0]@h[:,:4],G[1]@h[:,4:]]);W=.25*np.sum(abs(h)**2)-.5*np.vdot(h,Gh).real;rec.append((z,h,Gh,W))
            obs=joint(m,S,rec,g2,9194)
            if int(m['L'][0])==2 and m['screw']:
                assert abs(obs[8])<1e-12
    print('stable conditional event crossing complete',flush=True)
```

## entropy_193132_volume.py

```python
#!/usr/bin/env python3
"""Three-dimensional larger volume trace and correct Z2 character.
Requires pinned previous run's entropy_screw_constants helpers.
"""
from entropy_screw_constants import *

def sector(m,A,n,B):
    assert tuple(m['L'])==(2,2,2,2) and tuple(n['L'])==(2,2,2,2)
    # Spatial translation S by (1,1,1) has order TWO, unlike prior Lx3.
    # Tr(S^-1 rho)=1-2 p_odd. No clipping noisy negative estimates.
    r=shape_ratio(m,A,n,B)+const(n,0)-const(m,0)
    p=-.5*np.expm1(-r)
    print('Z2 log positive/raw',r.tolist(),'odd fractions',p.tolist(),'mean',p.mean(),'between-chain SD',p.std(ddof=1),flush=True)
    return r

if __name__=='__main__':
    base=sys.argv[2];keys=['N2_raw','N2_screw','N4_screw'];cc={};dd={}
    for key in keys:
        m,A=load(base+'_'+key);dd[key]=(m,A);li=abs_shape(m,A,193153);cc[key]=np.array([const(m,x) for x in li]);print(key,'logI',li.tolist(),'logC',cc[key].tolist(),flush=True);metrics(m,A)
    a,A=dd[keys[0]];b,B=dd[keys[1]];sector(a,A,b,B)
    k=2*cc[keys[1]]-cc[keys[2]];print('positive S2 finite part',k.tolist(),'leading d',(k-97*np.log(d)).tolist(),flush=True)
    a,A=load(base+'_N2_raw_long');b,B=load(base+'_N2_screw_long');sector(a,A,b,B)
    # Same total volume active bridge to avoid subtracting extensive
    # thermodynamic integrals; independent replica source samples.
    z=np.load(Path(base+'_N2_screw')/'active_1.npz')['z'];m=dd['N2_screw'][0];n=dd['N4_screw'][0]
    rep=np.array([v[0] for v in flat_hmc(m,1.,193220,3200)])
    w=np.load(Path(base+'_N4_screw')/'active_1.npz')['z']
    val=activity_ratio(block_diag(m['Q0'],m['Q0']),n['Q0'],np.concatenate((z,rep),axis=1),w)
    print('active interaction S2 shift',-val,flush=True)
```
