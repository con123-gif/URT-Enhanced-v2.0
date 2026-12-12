# T1 executed replay — 20261212T143906Z

Use public pinned NOV7 as nov7.py, SHA256 5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd, blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348, original path research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py. Save each code block to its named Python file, same directory. Last two files are trimmed prior public-source loading prefixes; no private material. NumPy 2.3.5, SciPy 1.17.0. S1 source comparison public archive at commit 2e796b5b961b5aabe42db3edd16901da6cf1cc7b; original K_H versus K_N verified by action identity.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python -u entropy_joint_flux_clock.py nov7.py 701 600 .055 14 hb .2
python -u entropy_joint_flux_clock.py nov7.py 702 2300 .055 14 hb 1.2
python -u entropy_joint_flux_clock.py nov7.py 703 2300 .060 14 hbr .35
python -u entropy_joint_flux_clock.py nov7.py 704 900 .06 14 hbr .35 --hodge
python -u entropy_history_rotor_clock.py nov7.py fluxclock_N24_seed701_hb.npz fluxclock_N24_seed702_hb.npz fluxclock_N24_seed703_hbr.npz
python -u entropy_joint_sector_factor.py nov7.py
python -u entropy_flux_bkm_bounds.py fluxclock_N24_seed701_hb.npz fluxclock_N24_seed702_hb.npz fluxclock_N24_seed703_hbr.npz fluxclock_N24_seed704_hbr_hodge.npz
python -u entropy_transfer_realtime.py
```

The hot initial test first used subtraction of absolute log source integral at very small eps=1e-4; failed second finite-difference tolerance, repaired using expm1 exact difference. 701/703 original logs use old absolute FD; this check consumes separate RNG, so trajectories unchanged. No physical solver coefficient chosen. Timing and final last digits can differ. All raw results below (tool split headers omitted when absent, no missing substantive result). 


## entropy_joint_flux_clock.py
```python
#!/usr/bin/env python3
"""Full central compact finite ring, native 47+2 nulls, exact conditional
Gaussian history flux/sign/memory. Unit Wilson extension as in S1,
but actual NOV7 onsite K (no extra exact-edge term unless --hodge).
HMC and exact angular heatbaths are sampling, not time."""
from entropy_compact_trace import *
from scipy import sparse
from scipy.sparse.linalg import splu
from scipy.special import ndtr,roots_legendre
from scipy.linalg import eigh
from pathlib import Path
import os,time

N=int(os.environ.get('CLOCK_N','24'));assert N%2==0
nv=190;ny=64;shape=(N,nv+ny);nx=N*(nv+ny)
vr=rows[typ=='vertex',:190]
ii=np.argmax(vr<0,axis=1);jj=np.argmax(vr>0,axis=1);ne=len(ii);nb=N*ne
Ei=sparse.csr_matrix((np.ones(ne),(np.arange(ne),ii)),shape=(ne,nv))
Ej=sparse.csr_matrix((np.ones(ne),(np.arange(ne),jj)),shape=(ne,nv))
nativeK=KN.copy()
K=KN.copy() if '--hodge' not in sys.argv else KH.copy()
Kr=K-vr.T@vr
assert np.linalg.eigvalsh(Kr)[0]>-1e-9
print('geometry selected', 'hodge-added comparison' if '--hodge' in sys.argv else 'actual NOV7',
      'trK',np.trace(K),'nulls',sum(np.linalg.eigvalsh(K)<1e-9),'extra exact-edge norm',np.linalg.norm(K-nativeK),
      'S1 D^2+bridge has tr',np.trace(KH),'N',N,flush=True)
charge=np.r_[np.ones(nv),2*np.ones(ny)]
def pack(x,u,b,th):return np.r_[x.real.ravel(),x.imag.ravel(),u.ravel(),b.ravel(),th]
def unpack(p):return p[:nx].reshape(shape)+1j*p[nx:2*nx].reshape(shape),p[2*nx:3*nx].reshape(shape),p[3*nx:3*nx+nb].reshape(N,ne),p[-N:]
massx=np.r_[np.diag(K),np.diag(H)]+2*R
mass=pack(np.tile(massx,(N,1))*(1+1j),np.full(shape,2.),np.full((N,ne),3.),np.full(N,4.))
kap=1. # exactly declared unit Wilson comparison, not physically selected.
def calc(p,grad=True):
    x,u,b,th=unpack(p);z=x[:,:nv];y=x[:,nv:];f=z[:,iv]@Fz.T;h=(f*f)@U
    yy=y@V;src=h@V.T
    Gz=z@Kr;Gy=y@H
    W=.5*np.real(np.vdot(z,Gz)+np.vdot(y,Gy))+.25*np.vdot(h,h).real-np.vdot(y,src).real
    Gz[:,iv]+=2*(f.conj()*((.5*h-yy)@U.T))@Fz
    Gy-=src
    G=np.c_[Gz,Gy];eb=np.exp(1j*b);d=z[:,jj]-eb*z[:,ii];W+=.5*np.vdot(d,d).real
    G[:,:nv]+=(Ej.T@d.T-Ei.T@(np.conj(eb)*d).T).T
    gb=np.imag(np.conj(z[:,jj])*eb*z[:,ii])
    et=np.exp(1j*(u+th[:,None])*charge);xt=np.roll(x,-1,axis=0);d=xt-et*x;W+=.5*R*np.vdot(d,d).real
    G+=R*(np.roll(d,1,axis=0)-np.conj(et)*d)
    gu=R*charge*np.imag(np.conj(xt)*et*x);gt=gu.sum(axis=1)
    a=b-np.roll(b,-1,axis=0)+u[:,jj]-u[:,ii];sa=kap*np.sin(a)
    W+=kap*(np.sum(1-np.cos(b))+np.sum(1-np.cos(u))+np.sum(1-np.cos(a)))
    gb+=kap*np.sin(b)+sa-np.roll(sa,1,axis=0)
    gu+=kap*np.sin(u);gu[:,:nv]+=(Ej.T@sa.T-Ei.T@sa.T).T
    return (W,pack(G,gu,gb,gt)) if grad else W

def wrap(x):return (x+np.pi)%(2*np.pi)-np.pi
def heatbath(p,rg):
    """Exact single-colour compact conditional densities. All time slices
    independent for u updates; alternating time parity for b.
    This is a sampler, not a physical feedback mechanism."""
    x,u,b,th=unpack(p);u=u.copy();b=b.copy()
    mt=R*np.roll(x,-1,axis=0).conj()*x*np.exp(1j*th[:,None]*charge)
    # vertices plus all other charge-one cochains, same proper colouring
    for col in range(5):
        m=mt[:,:nv]+kap
        d=b-np.roll(b,-1,axis=0)
        m+=(Ei.T@np.exp(-1j*(d+u[:,jj])).T+Ej.T@np.exp(1j*(d-u[:,ii])).T).T*kap
        idx=np.flatnonzero(lab[:nv]==col)
        u[:,idx]=rg.vonmises(-np.angle(m[:,idx]),abs(m[:,idx]))
    # charge two: fundamental Wilson factor is positive and bounded,
    # exact twofold von Mises proposal + rejection, acceptance >=exp(-2).
    m=mt[:,nv:];out=np.empty(m.shape);active=np.ones(m.shape,bool);nt=0
    while active.any():
        nt+=1
        v=rg.vonmises(-np.angle(m[active]),abs(m[active]))
        v=(v+2*np.pi*rg.integers(0,2,size=len(v)))/2
        take=np.log(rg.random(len(v)))<kap*(np.cos(v)-1)
        it=np.flatnonzero(active);out.flat[it[take]]=v[take];active.flat[it[take]]=False
    u[:,nv:]=out
    for col in range(2):
        a=u[:,jj]-u[:,ii]
        m=x[:,jj].conj()*x[:,ii]+kap*(1+np.exp(1j*(a-np.roll(b,-1,axis=0)))+
                                       np.exp(-1j*np.roll(a+b,1,axis=0)))
        b[col::2]=rg.vonmises(-np.angle(m[col::2]),abs(m[col::2]))
    return pack(x,wrap(u),wrap(b),th),nt

def hsources(x):
    f=x[:,:190][:,iv]@Fz.T;h=(f*f)@U
    return h[:,:4]@V[:,:4].T,h[:,4:]@V[:,4:].T

def rotor_heatbath(p,rg):
    """Exact local orbit heatbath under history-only phase rotations
    y_t->e^(2i beta_t)y_t, u_hist -> u_hist+beta_next-beta.
    Preserves all matter kinetic and Hbits, changes source/compact u.
    First or second harmonic proposal, rejection against other factor."""
    x,u,b,th=unpack(p);x=x.copy();u=u.copy();b3,b5=hsources(x)
    nt=0
    for col in range(2):
        B=np.sum(x[:,nv:].conj()*(b3+b5),axis=1)[col::2]
        W=kap*np.sum(np.exp(1j*u[:,nv:]),axis=1)
        M=(np.roll(W,1)+W.conj())[col::2]
        a=np.empty_like(B.real);active=np.ones(len(B),bool)
        while active.any():
            nt+=1
            ix=np.flatnonzero(active);b0=B[ix];m0=M[ix];first=abs(m0)>=abs(b0)
            v=np.empty(len(ix))
            v[first]=rg.vonmises(-np.angle(m0[first]),abs(m0[first]))
            vv=rg.vonmises(np.angle(b0[~first]),abs(b0[~first]))
            v[~first]=(vv+2*np.pi*rg.integers(0,2,size=len(vv)))/2
            logacc=np.where(first,np.real(b0*np.exp(-2j*v))-abs(b0),
                            np.real(m0*np.exp(1j*v))-abs(m0))
            yes=np.log(rg.random(len(ix)))<logacc
            a[ix[yes]]=v[yes];active[ix[yes]]=False
        beta=np.zeros(N);beta[col::2]=a
        x[:,nv:]*=np.exp(2j*beta[:,None])
        u[:,nv:]+=np.roll(beta,-1)[:,None]-beta[:,None]
    return pack(x,wrap(u),b,th),nt

def history_A(u,th):
    d=N*ny;src=np.arange(d);dest=np.roll(src.reshape(N,ny),-1,axis=0).ravel()
    et=np.exp(2j*(u[:,nv:]+th[:,None])).ravel()
    return (sparse.kron(sparse.eye(N),sparse.csr_matrix(H),format='csc')+
            sparse.eye(d,format='csc')*(2*R)+
            sparse.coo_matrix((np.r_[-R*et,-R*et.conj()],(np.r_[dest,src],np.r_[src,dest])),shape=(d,d)).tocsc())

nodes,weights=roots_legendre(24)
def signcorr(j,cov,order=24):
    sd=np.sqrt(np.diag(cov));a=j/sd
    rho=np.clip(cov/np.outer(sd,sd),-1.,1.)
    np.fill_diagonal(rho,0)
    if order==24:xx,ww=nodes,weights
    else:xx,ww=roots_legendre(order)
    # Plackett derivative, substitute rho=sin t to avoid endpoint singularity
    tt=np.arcsin(rho)[...,None]*(xx+1)/2
    r=np.sin(tt);aa=a[:,None,None];bb=a[None,:,None]
    val=np.exp(-.5*(aa*aa-2*r*aa*bb+bb*bb)/np.maximum(1-r*r,1e-16))/(2*np.pi)
    joint=(val@ww)*np.arcsin(rho)/2
    s=2*ndtr(a)-1
    c=np.outer(s,s)+4*joint;np.fill_diagonal(c,1.)
    assert np.max(abs(c))<=1+1e-9
    return c
def lags(a):
    return np.array([np.mean(a[np.arange(N),(np.arange(N)+t)%N]) for t in range(N//2+1)])

def rb(p,verify=False):
    x,u,b,th=unpack(p);b3,b5=hsources(x);source=[b3,b5];A=history_A(u,th);lu=splu(A,permc_spec='MMD_AT_PLUS_A')
    B=np.zeros((N*ny,2*N),complex)
    for q in range(2):
        for t in range(N):B[t*ny:(t+1)*ny,q*N+t]=source[q][t]
    X=lu.solve(B)
    M=B.conj().T@X
    assert np.max(abs(M-M.conj().T))<2e-10
    m=X.sum(axis=1).reshape(N,ny)
    j=-M.sum(1).imag
    assert abs(j.sum())<2e-10
    # full source torque and its conditional Gaussian covariance
    joint=M[:N,:N]+M[:N,N:]+M[N:,:N]+M[N:,N:]
    jm=j[:N]+j[N:]
    cov=joint.real
    assert np.min(np.linalg.eigvalsh(cov))>-1e-10
    cont=(joint@np.ones(N)).real
    assert abs(cont.sum()-cov.sum())<1e-9
    et=np.exp(2j*(u[:,nv:]+th[:,None]))
    I=R*np.imag(np.sum(np.roll(m,-1,axis=0).conj()*et*m,axis=1))
    err=np.max(abs(jm-I+np.roll(I,1)))
    assert err<1e-10
    bound=np.r_[np.sum(abs(b3)**2,axis=1)/18,np.sum(abs(b5)**2,axis=1)/16]
    assert np.linalg.eigvalsh(np.diag(bound)-M).min()>-2e-10
    csign=signcorr(jm,cov);jcor=lags(cov+np.outer(jm,jm));scor=lags(csign)
    # actual source torque in each channel and conditional moments.
    y=x[:,nv:];a3=np.imag(np.sum(y.conj()*b3,axis=1));a5=np.imag(np.sum(y.conj()*b5,axis=1))
    jj0=a3+a5;ss=np.sign(jj0)
    dsign=lags(np.outer(ss,ss));dcor=lags(np.outer(jj0,jj0))
    # zero mode of source torque covariance equals contact after y integration
    contact=np.sum(cont)/N
    varzero=np.sum(cov+np.outer(jm,jm))/N
    # channel-resolved cross from conditional Gaussian (integrated over clock)
    g3=j[:N].sum();g5=j[N:].sum()
    ch=np.array([[M[:N,:N].real.sum()+g3*g3,M[:N,N:].real.sum()+g3*g5],
                 [M[N:,:N].real.sum()+g5*g3,M[N:,N:].real.sum()+g5*g5]])/N
    out=np.r_[dsign,scor,dcor,jcor,contact,varzero,
              np.real(np.vdot(y,b3+b5))/N,jm.mean(),g3*g3/N,ch.ravel(),
              np.linalg.norm(M[:N,N:]),np.mean(abs(jm)),err]
    if verify:
        print('conditional A solve residual',np.linalg.norm(A@X-B)/np.linalg.norm(B),'current divergence error',err,
              'sum j',j.sum(),'phase covariance bound min',np.linalg.eigvalsh(np.diag(bound)-M).min(),flush=True)
        print('conditional sign 24 vs 64 quadrature',np.max(abs(csign-signcorr(jm,cov,64))),flush=True)
        # independent conditional Gaussian draw of current vector.
        rg=np.random.default_rng(1841)
        w,Qc=eigh(cov);assert np.min(w)>-1e-10
        draws=jm+rg.normal(size=(131072,N))@(Qc*np.sqrt(np.maximum(w,0))).T
        sd0=np.sign(draws);emp=(sd0.T@sd0)/len(draws)
        print('conditional MC sign lag',lags(emp).tolist(),'exact',scor.tolist(),
              'max sign correlation abs residual',np.max(abs(emp-csign)),flush=True)
        print('conditional means total and sector-summed',jm.tolist(),g3,g5,'contact',contact,'conditional zero-mode variance',varzero,flush=True)
        # Independent finite-phase derivative of source effective logZ
        rg=np.random.default_rng(8);v=rg.normal(size=N);v/=np.linalg.norm(v)
        def logz(e):
            # Stable exact difference from the zero-phase value; avoids
            # cancellation for hot initial states with large source powers.
            return .5*np.sum(joint*np.expm1(1j*e*(v[None,:]-v[:,None]))).real
        eps=1e-4
        a=(logz(eps)-logz(-eps))/(2*eps)
        aa=(logz(eps)-2*logz(0)+logz(-eps))/eps**2
        target=-jm@v;target2=v@(cov-np.diag(cont))@v
        print('phase derivatives FD',a,target,aa,target2,flush=True)
        assert abs(a-target)<1e-8 and abs(aa-target2)<1e-6
    return out

def orbit_model(p,rg=None):
    """Exact conditioned conjugation signs on slice and link-vector orbits.
    Sum over link conjugation signs, yielding a zero-field nonuniform
    cyclic Ising model. This does not assert physical Ising dynamics."""
    x,u,b,th=unpack(p)
    b3,b5=hsources(x);s=np.sign(np.imag(np.sum(x[:,nv:].conj()*(b3+b5),axis=1)))
    assert np.all(s!=0)
    xp=np.where(s[:,None]>0,x,x.conj());bp=s[:,None]*b
    # Relative time vector orbit representative arbitrary; use current stored one.
    # onsite b and u terms invariant; link costs only need cross terms.
    Di=np.empty((2,N))
    for k,sd in enumerate((1,-1)):
        xn=np.roll(xp,-1,axis=0);bn=np.roll(bp,-1,axis=0)
        if sd<0:xn=xn.conj();bn=-bn
        e=[]
        for z in (1,-1):
            et=np.exp(1j*z*(u+th[:,None])*charge)
            cost=.5*R*np.sum(abs(xn-et*xp)**2,axis=1)
            cost+=kap*np.sum(1-np.cos(bp-bn+z*(u[:,jj]-u[:,ii])),axis=1)
            e.append(-cost)
        Di[k]=np.logaddexp(e[0],e[1])
    # Conditional joint bond sign distribution independent except product +1.
    t=np.tanh((Di[0]-Di[1])/2)
    prod=np.prod(t)
    # avoid catastrophic 1+prod near -1 by log-space dynamic programming.
    # Conditional sign law transfer matrices normalized row sums.
    w=np.exp(Di-np.logaddexp(Di[0],Di[1])[None,:]);trans=[np.array([[w[0,i],w[1,i]],[w[1,i],w[0,i]]]) for i in range(N)]
    def tr(ins):
        a=np.eye(2)
        for i,T in enumerate(trans):a=a@(ins[i]@T if i in ins else T)
        return np.trace(a)
    Z=tr({});assert Z>0
    sig=np.diag([1.,-1.])
    # exact correlation from cyclic transfer product, including rare closure.
    corr=np.array([np.mean([tr({i:sig,(i+d)%N:sig})/Z for i in range(N)]) if d else 1. for d in range(3)])
    return corr, np.mean(abs(t)),np.max(abs(Di[0]-Di[1])),Z

def chain(seed,steps,dt,leaps,mode,init):
    rg=np.random.default_rng(seed);x=(rg.normal(size=shape)+1j*rg.normal(size=shape))*init
    if init>1.:x[:,nv:]*=.3
    if seed%3==0:
        # coherent displacement along actual flat directions; actual action retains them.
        _,Q=eigh(KN);x[:,:nv]+=1.0*Q[:,:47]@(rg.normal(size=47)+1j*rg.normal(size=47))
    p=pack(x,rg.uniform(-np.pi,np.pi,shape),rg.uniform(-np.pi,np.pi,(N,ne)),rg.uniform(-np.pi,np.pi,N))
    S,g=calc(p);v=rg.normal(size=len(p));v/=np.linalg.norm(v);h=1e-4
    err=abs((calc(p+h*v,False)-calc(p-h*v,False))/(2*h)-g@v)
    print('seed',seed,'init',init,'mode',mode,'gradient FD',err,'action',S,flush=True);assert err<3e-6
    old=p.copy();cc=rb(p,True)
    # Verify actual recovered covariance independent from S1 equilibrium claim.
    data=[];orb=[];accepted=0;hbr=0;begin=time.monotonic()
    for k in range(steps):
        step=dt*.45 if k<60 else dt
        mom=rg.normal(size=len(p))*np.sqrt(mass);q=p.copy();m=mom-step*g/2
        for l in range(leaps):
            q+=step*m/mass;Sq,gq=calc(q);m-=step*gq*(.5 if l==leaps-1 else 1.)
        dh=Sq-S+.5*np.sum((m*m-mom*mom)/mass)
        if np.isfinite(dh) and np.log(rg.random())<-dh:
            p=q;p[2*nx:]=wrap(p[2*nx:]);S=Sq;g=gq;accepted+=1
        if mode in ('hb','hbr') and (k+1)%4==0:
            p,tries=heatbath(p,rg);S,g=calc(p);hbr=max(hbr,tries)
            if mode=='hbr':
                p,tries=rotor_heatbath(p,rg);S,g=calc(p);hbr=max(hbr,tries)
        if k>=steps//3 and k%12==0:
            r0=rb(p)
            x,u,b,th=unpack(p);yv=x[:,nv:]@V
            n3=np.sum(abs(yv[:,:4])**2,axis=1);n5=np.sum(abs(yv[:,4:])**2,axis=1)
            data.append(np.r_[r0,n3.mean(),n5.mean(),np.mean(n5>n3),abs(x[:,:nv]) .__pow__(2).mean(),abs(x[:,nv:]).__pow__(2).mean()])
            o=orbit_model(p);orb.append(np.r_[o[0],o[1:]])
        if (k+1)%100==0:print('progress',seed,k+1,'accept',accepted/(k+1),'S',S,'retained',len(data),flush=True)
    print('done seed',seed,'accept',accepted/steps,'max HB rounds',hbr,'wall',time.monotonic()-begin,'samples',len(data),flush=True)
    a=np.asarray(data);bb=np.asarray(orb);name=f'fluxclock_N{N}_seed{seed}_{mode}'+('_hodge' if '--hodge' in sys.argv else '')
    np.savez(name+'.npz',data=a,orb=bb,p=p)
    k=N//2+1
    m=a.mean(0);se=np.std(np.array([q.mean(0) for q in np.array_split(a,4)]),axis=0,ddof=1)/2
    print('direct sign C',m[:k].tolist(),'SE',se[:k].tolist(),flush=True)
    print('RB sign C',m[k:2*k].tolist(),'SE',se[k:2*k].tolist(),flush=True)
    print('direct J C',m[2*k:3*k].tolist(),'RB J C',m[3*k:4*k].tolist(),'RB J SE',se[3*k:4*k].tolist(),flush=True)
    print('extra contactRB,varzero,contactDirect,sumJ,sectorMeanSq,JJblock4,crossnorm,meanT,err,Y3,Y5,P5win,z2,y2',m[4*k:].tolist(),flush=True)
    print('extra SE',se[4*k:].tolist(),'orbit conditional [C0..2,meanabsT,max2J,Z]',bb.mean(0).tolist(),flush=True)
    for j in (0,1):
        c=m[j*k:(j+1)*k];switch=(1-c[1])/2
        rec=(1-2*c[1]+c[2])/4
        print('direct' if j==0 else 'Rao-Blackwell','switch',switch,'recross',rec/switch,'discrete susceptibility',1+2*sum(c[1:-1])+c[-1],flush=True)
    rb(p,True)

if __name__=='__main__':
    if len(sys.argv)>2:
        seed=int(sys.argv[2]);steps=int(sys.argv[3]);dt=float(sys.argv[4]);leaps=int(sys.argv[5]);mode=sys.argv[6];init=float(sys.argv[7])
        chain(seed,steps,dt,leaps,mode,init)

```

## entropy_history_rotor_clock.py
```python
#!/usr/bin/env python3
"""Exact orbit rotor on the same full compact joint trace.
Gauss-Legendre split at torque sign zeros; no approximate sampler.
Actual conditional orbit measure, not a new physical coupling."""
from entropy_joint_flux_clock import *

def rotor(p,order):
    x,u,b,th=unpack(p);b3,b5=hsources(x)
    B=np.sum(x[:,nv:].conj()*(b3+b5),axis=1);W=kap*np.sum(np.exp(1j*u[:,nv:]),axis=1)
    # Split four beta intervals exactly at sign zero; Gauss weight
    # normalized to d beta/(2pi), all nodes independent by slice.
    gr,gwt=roots_legendre(order)
    beta=np.angle(B)[:,None]/2+((np.arange(4)[:,None]+(gr[None,:]+1)/2)*np.pi/2).ravel()[None,:]
    wt=np.tile(gwt/8,4);q=len(wt)
    bb=B[:,None]*np.exp(-2j*beta);J=bb.imag;C0=bb.real;sg=np.sign(J)
    assert np.all(abs(sg)==1)
    ang=np.roll(beta,-1,axis=0)[:,None,:]-beta[:,:,None]
    ww=W[:,None,None]*np.exp(1j*ang)
    T=np.exp(C0[:,:,None]-abs(B)[:,None,None]+ww.real-abs(W)[:,None,None])*wt[None,:,None]
    # Each segment product starts at t, length ell; no different
    # quadrature grid assumed across time. Normalized trace stable.
    prod=np.empty((N,N+1,q,q))
    for t in range(N):
        prod[t,0]=np.eye(q)
        for L in range(1,N+1):prod[t,L]=prod[t,L-1]@T[(t+L-1)%N]
    zz=np.trace(prod[:,N],axis1=1,axis2=2);Z=zz.mean()
    assert np.max(abs(zz/Z-1))<1e-10
    one=np.diagonal(prod[:,N],axis1=1,axis2=2)/Z
    assert np.max(abs(one.sum(1)-1))<1e-10
    j=(one*J).sum(1);contact=(one*C0).sum(1)
    sc=[];jc=[];wil=[];Wcorr=[]
    for d in range(N//2+1):
        si=[];ji=[]
        for t in range(N):
            s=(t+d)%N
            joint=prod[t,d]*prod[s,N-d].T/Z
            si.append(sg[t]@joint@sg[s]);ji.append(J[t]@joint@J[s])
            if d==1:
                wil.append(np.sum(joint*ww[t].imag))
                Wcorr.append(np.sum(joint*ww[t].real))
        sc.append(np.mean(si));jc.append(np.mean(ji))
    wil=np.asarray(wil)
    residual=2*j+wil-np.roll(wil,1)
    # Sign-zero quadrature does not introduce a derivative term for
    # smooth Ward integrands. Raw identity: global phase Ward.
    zero=jc[0]+2*sum(jc[1:-1])+jc[-1]
    return np.r_[np.log(Z)+np.sum(abs(B)+abs(W)),sc,jc,contact.mean(),zero,
                 j.sum(),max(abs(residual)),np.mean(Wcorr)]

def invariance(p):
    x,u,b,th=unpack(p);b3,b5=hsources(x);B=np.sum(x[:,nv:].conj()*(b3+b5),axis=1);W=kap*np.sum(np.exp(1j*u[:,nv:]),axis=1)
    rg=np.random.default_rng(834);beta=rg.uniform(-np.pi,np.pi,N)
    x=x.copy();u=u.copy();x[:,nv:]*=np.exp(2j*beta[:,None]);u[:,nv:]+=np.roll(beta,-1)[:,None]-beta[:,None]
    pp=pack(x,wrap(u),b,th)
    want=np.sum((B*(1-np.exp(-2j*beta))).real+(W*(1-np.exp(1j*(np.roll(beta,-1)-beta)))).real)
    err=abs(calc(pp,False)-calc(p,False)-want)
    print('full action orbit difference residual',err,flush=True);assert err<1e-9
    return pp

if __name__=='__main__':
    k=N//2+1
    for file in sys.argv[2:]:
        p=np.load(file)['p'];pp=invariance(p);prev=None
        for q in (8,12,18,24):
            res=rotor(p,q)
            print(file,'Gauss order per sign segment',q,'logZ',res[0],
                  'sign C',res[1:1+k].tolist(),'J C',res[1+k:1+2*k].tolist(),
                  'contact,zero,sum mean,local Ward,max etc',res[1+2*k:].tolist(),flush=True)
            if prev is not None:print('refinement max delta',np.max(abs(res-prev)),flush=True)
            prev=res
        re=rotor(pp,24)
        print('orbit representative invariance max',np.max(abs(re-res)),flush=True)
        assert np.max(abs(re-res))<1e-6
        assert abs(res[-4]-res[-5])<1e-7 and abs(res[-3])<1e-7 and res[-2]<1e-7

```

## entropy_flux_bkm_bounds.py
```python
#!/usr/bin/env python3
"""Outer moment relaxation for the positive-transfer BKM integral.
Input intervals from exploratory MCMC are NOT statistical certificates.
Mathematical bound valid for any true C(t) in declared intervals."""
import numpy as np
from scipy.optimize import linprog
import sys

def funcs(w,N):
    w=np.asarray(w)
    with np.errstate(over='ignore',invalid='ignore',divide='ignore'):
        k=np.array([(np.exp(-t*w)+np.exp(-(N-t)*w))/(1+np.exp(-N*w)) for t in range(1,N//2+1)])
        b=2*np.tanh(N*w/2)/w
    b=np.where(w==0,N,b);b=np.where(np.isinf(w),0,b)
    return k,b

def bound(N,low,high,ngrid):
    # All functions decrease on omega>=0. One variable per interval,
    # no assumption that a spectral atom sits at a grid point.
    edge=np.r_[0.,np.geomspace(1e-5,10000.,ngrid),np.inf]
    k,b=funcs(edge,N)
    A=np.r_[k[:,1:],-k[:,:-1]]
    lim=np.r_[high,-low]
    # necessary conditions: lower endpoint of each moment integral
    # <= allowed upper; upper endpoint >= allowed lower.
    values=[]
    for cost in (b[1:],-b[:-1]):
        r=linprog(cost,A_ub=A,b_ub=lim,A_eq=np.ones((1,len(cost))),b_eq=[1.],
                  bounds=(0,None),method='highs',options={'dual_feasibility_tolerance':1e-9,'primal_feasibility_tolerance':1e-9})
        if not r.success:return None,r.message
        y=np.minimum(0.,r.ineqlin.marginals);l=r.eqlin.marginals[0]
        # Explicit endpoint dual envelope; shift constant down to
        # ensure numerical feasibility (not interval arithmetic).
        violation=max(0.,np.max(A.T@y+l-cost));l-=violation+1e-9
        lower=l+y@lim
        values.append((r.fun,lower,violation,l,len(np.flatnonzero(abs(y)>1e-9))))
    return (max(0.,values[0][1]),min(N,-values[1][1]),values),None

for file in sys.argv[1:]:
    x=np.load(file)['data'];N=2*((x.shape[1]-17)//4-1)
    # extra count = 17 (12 raw flux outputs + 5 field observables).
    # verify layout using sign C(0), positive direct and RB variance.
    k=N//2+1
    assert x.shape[1]==4*k+17 and np.allclose(x[:,0],1) and np.allclose(x[:,k],1)
    a=x[:,k:2*k];m=a.mean(0);se=np.std(np.array([v.mean(0) for v in np.array_split(a,4)]),axis=0,ddof=1)/2
    low=np.maximum(0.,m[1:]-4*se[1:]);high=m[1:]+4*se[1:]
    print(file,'N',N,'mean+/-4 heuristic SE',list(zip(m[1:],low,high)))
    if min(high)<0:
        print('infeasible positivity warning; no spectral interval claimed');continue
    for n in (1000,4000):
        v,msg=bound(N,low,high,n)
        print('moment outer relaxation bins',n,v,msg)
    # A simple analytic bound independent of LP: for any cutoff omega0,
    # probability concentrated below cutoff <= C1/k1(cutoff).
    w=np.geomspace(.01,20,2000);kk,bb=funcs(w,N)
    upper=bb+(N-bb)*np.minimum(1.,high[0]/kk[0])
    i=np.argmin(upper)
    print('simple cutoff bound',upper[i],'omega',w[i],'discrete susceptibility sample',1+2*m[1:-1].sum()+m[-1])
    # Independent analytic envelope: x=e^-omega, k1(x)>=x,
    # b(x)<=min(N,2/(-log x)); last function concave on [0,e^-2].
    # Its tangent at C1 upper is also a global majorant when the
    # two endpoint checks below hold. Thus no discretization needed.
    x0=high[0]
    if 0<x0<np.exp(-2):
        q0=2/(-np.log(x0));slope=2/(x0*np.log(x0)**2)
        A=q0+slope*(np.exp(-2)-x0)
        B=q0+slope*(.5-x0)
        if A>=2/np.log(2) and B>=N:
            print('analytic tangent majorant BKM <=',q0,'checks tangent(e^-2),tangent(.5)',A,B)

```

## entropy_joint_sector_factor.py
```python
#!/usr/bin/env python3
"""Exact spectator factorization and native vs Hodge-added correction.
Sector-neutral positive top states are source-map consequences, not a
physical charge identification. Numerical checks of action identities."""
import entropy_joint_flux_clock as m
from entropy_joint_flux_clock import *
rg=np.random.default_rng(806)
x=(rg.normal(size=shape)+1j*rg.normal(size=shape))*.5
u=rg.uniform(-np.pi,np.pi,shape);b=rg.uniform(-np.pi,np.pi,(N,ne));th=rg.uniform(-np.pi,np.pi,N)
p=pack(x,u,b,th);total=calc(p,False)
deg0=np.flatnonzero(deg==0);deg1=np.flatnonzero(deg==1);deg2=np.flatnonzero(deg==2)
parts=[np.r_[deg0,np.arange(190,254)],deg1,deg2]
vals=[]
for i,idx in enumerate(parts):
    xx=np.zeros_like(x);uu=np.zeros_like(u);xx[:,idx]=x[:,idx];uu[:,idx]=u[:,idx]
    qq=pack(xx,uu,b if i==0 else np.zeros_like(b),th)
    val=calc(qq,False);vals.append(val)
    # Sector-wise local root time rephasing with same holonomy.
    la=rg.uniform(-np.pi,np.pi,N)
    xx[:,idx]*=np.exp(1j*la[:,None]*charge[idx])
    # theta shifts; all other fields zero, hence harmless
    q2=pack(xx,uu,b if i==0 else np.zeros_like(b),th+np.roll(la,-1)-la)
    assert abs(calc(q2,False)-val)<1e-8
assert abs(sum(vals)-total)<1e-8
print('actual full action partition active/edge/face',vals,'sum',sum(vals),'all',total,'error',abs(total-sum(vals)))
diff=KH-KN
assert np.max(abs(diff[np.ix_(np.r_[deg0,deg2],np.arange(190))]))<1e-12
delta=.5*np.vdot(x[:,:190],x[:,:190]@diff).real
orig=m.Kr.copy();m.Kr=orig+diff
hodge=m.calc(p,False);m.Kr=orig
assert abs(hodge-total-delta)<1e-8
native_check=0.
for g0 in g.values():
    o=g0['offset'];a=x[:,o+g0['V']:o+g0['V']+g0['E']]
    native_check+=.5*np.linalg.norm(a@g0['b1'].T)**2
assert abs(native_check-delta)<1e-8
print('Hodge-added minus actual',hodge-total,'extra exact-edge form',delta,'direct per-solid',native_check)
print('sector sizes',[len(i) for i in parts],'root U1 equivariance checked; exact product before common Haar and neutral product ground theorem in report')

```

## entropy_transfer_realtime.py
```python
#!/usr/bin/env python3
"""Exact finite-ring moment ambiguity and autonomous sign preparation.
These are diagnostic spectral witnesses, NOT a native physical spectrum."""
from fractions import Fraction as F
from math import comb
import numpy as np
N=24
# 25th finite difference annihilates every degree<=24 polynomial.
# Thus two positive measures have all 13 native cyclic clock moments
# exactly identical; no experimental/target inputs.
x=[F(i+1,1000000) for i in range(26)]
d=[F((-1)**i*comb(25,i))*(1+v**N) for i,v in enumerate(x)]
assert sum(d)==0
norm=sum(v for v in d if v>0)
pp=[max(v,0)/norm for v in d];pm=[max(-v,0)/norm for v in d]
def moment(w,t):
    return sum(a*(v**t+v**(N-t))/(1+v**N) for a,v in zip(w,x))
assert sum(pp)==sum(pm)==1
for t in range(13):assert moment(pp,t)==moment(pm,t)
print('all thirteen cyclic sign moments exact equality', [float(moment(pp,t)) for t in range(13)])
# Any such measure can be realized by finite direct-sum two-level
# blocks, H=diag(c,c+omega), F=sigma_x (odd under parity sigma_z).
# Choose Gibbs spectral weight by c=log((1+x^N)/w)/N, normalization1.
# This is diagnostic exact construction, not calibration of Cathedral.
x0=np.array([float(v) for v in x]);omega=-np.log(x0)
for w in (pp,pm):
    w0=np.array(w,dtype=float);keep=w0>0
    c=np.log((1+x0[keep]**N)/w0[keep])/N
    assert abs(np.sum(np.exp(-N*c)*(1+x0[keep]**N))-1)<1e-14
    H=np.diag(np.ravel(np.column_stack((c,c+omega[keep]))))
    FF=np.kron(np.eye(sum(keep)),np.array([[0.,1.],[1.,0.]]))
    assert np.max(abs(FF@FF-np.eye(len(H))))==0
    rho=np.diag(np.exp(-N*np.diag(H)));P=(np.eye(len(H))+FF)/2
    plus=2*P@rho@P;minus=2*(np.eye(len(H))-P)@rho@(np.eye(len(H))-P)
    for t in (.1,.5,1.,3.,17.,100.):
        U=np.diag(np.exp(-1j*t*np.diag(H)))
        a=np.trace(U@plus@U.conj().T@FF).real;b=np.trace(U@minus@U.conj().T@FF).real
        want=np.dot(w0,np.cos(omega*t))
        assert abs(a-want)<1e-12 and abs(a+b)<1e-12
        print('even support' if w is pp else 'odd support','t',t,'plus/minus',a,b)
    # Three preparations, with no reset/drive. Fine-grained entropy
    # remains constant; sign entropy is not monotone.
    ts=np.linspace(0,500,10001);C=np.cos(np.outer(ts,omega))@w0
    print('first t=0,1,2 sign expectation',C[:3].tolist(),'range sampled',C.min(),C.max())
    if w is pp:cp=C
    else:
        im=np.argmax(abs(cp-C));print('same exact Euclidean clock, real-time witness max separation',abs(cp[im]-C[im]),'t',ts[im],cp[im],C[im])
print('Exact moment counterexamples; actual native transfer spectral measure not reconstructed.')

```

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

# Captured outputs

## Native cold 701 (old direct logZ FD, trajectory identical)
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
geometry selected actual NOV7 trK 699.9999999999999 nulls 47 extra exact-edge norm 0.0 S1 D^2+bridge has tr 880.0 N 24
seed 701 init 0.2 mode hb gradient FD 6.7112007617886604e-09 action 12727.30620723659
conditional A solve residual 5.187352965790185e-16 current divergence error 2.642742795433417e-18 sum j -1.1384122811097797e-18 phase covariance bound min 3.012983781357239e-05
conditional sign 24 vs 64 quadrature 3.469446951953614e-18
conditional MC sign lag [1.0, 0.001079559326171875, -6.103515625e-05, 0.00021489461263020834, -0.000484466552734375, 0.000286102294921875, -0.000392913818359375, -0.000732421875, -5.0862630208333336e-05, -0.00017293294270833334, -0.000514984130859375, 0.00022633870442708334, 0.0005200703938802084] exact [1.0, 0.0005653961046921626, -2.7850898175218227e-05, -2.640595592380592e-05, -2.1565755435200856e-06, 2.376275168149517e-07, -1.0914305487868316e-07, 6.871339085810935e-08, -3.431710372388006e-08, 1.7549518770931435e-07, 5.525402434260568e-08, -2.2993252203688427e-07, 1.271655117706222e-07] max sign correlation abs residual 0.009834462785923242
conditional means total and sector-summed [-0.0001715216389621517, 9.563773918892752e-05, 0.0001339337081180405, 0.00016204936211269404, -0.00017809789381442948, 0.00010662475572131809, -8.275625256229744e-05, -7.508925466289767e-05, 6.460174753675448e-05, -4.3030218738801506e-05, 6.861799114172907e-05, 9.031382561221956e-05, -0.00028787121484047786, 0.00019415015008735149, -8.879626817023341e-05, -5.436585688391745e-05, -1.620664280966477e-05, 0.00015377831854313933, 4.5480006861426505e-05, -0.00010389829229124668, 0.00011249769190736803, -3.2205960660039576e-05, -3.576438522837598e-06, -9.026936391197457e-05] -0.00022786934764845702 0.00022786934764845593 contact 0.01808824949332988 conditional zero-mode variance 0.01808824949332988
phase derivatives FD -0.00012996028420086958 -0.0001299602841342209 -6.0423888115224145e-05 -6.042561691473127e-05
progress 701 100 accept 0.96 S 11299.53975997387 retained 0
progress 701 200 accept 0.965 S 11382.351220484426 retained 0
progress 701 300 accept 0.9366666666666666 S 11222.905666225453 retained 8

progress 701 400 accept 0.93 S 11530.142056038852 retained 17
progress 701 500 accept 0.93 S 11359.167147056338 retained 25
progress 701 600 accept 0.94 S 11406.749642816385 retained 33
done seed 701 accept 0.94 max HB rounds 19 wall 12.422431033999601 samples 33
direct sign C [1.0, 0.05555555555555555, 0.06565656565656566, -0.03535353535353535, -0.02525252525252525, -0.09595959595959597, -0.030303030303030304, -0.030303030303030304, -0.050505050505050504, 0.010101010101010098, -0.005050505050505048, -0.010101010101010098, 0.15656565656565655] SE [0.0, 0.026297610572920745, 0.04310468622577795, 0.009837962962962963, 0.02105718217437529, 0.05915529526875284, 0.04583464855015307, 0.027783805287402326, 0.03757565527950909, 0.03541458629813482, 0.039322054350368486, 0.05311478659992484, 0.044288795980665464]
RB sign C [1.0, -0.00013577223904057863, -1.7638247058355808e-05, -1.6905382719181038e-09, -5.258989625451196e-07, 7.918016949586878e-07, -1.9316863549044933e-07, 2.911979277200146e-08, -8.908663131426285e-08, 6.938951930225758e-07, 5.611005340545201e-08, -7.460983637335364e-07, 5.541493843148297e-07] SE [0.0, 0.00012731489072266217, 1.8991114552236317e-05, 1.1513052589447828e-06, 7.522640088062456e-07, 4.376912187302777e-07, 6.88605748893705e-07, 7.972950438311812e-07, 8.769687994072761e-07, 5.346489396641351e-07, 5.152123154854473e-07, 8.417039018800322e-07, 1.0327698338465597e-06]
direct J C [0.20667706279300774, 0.010160180332569624, 0.001518853188361391, -0.008104614952366623, -0.0024262282194138876, -0.0075290723933459985, -0.004550918515252359, 0.0027016720290041554, -0.004397364086287832, 0.0012478188266536348, 0.005659372835147755, 0.014393551356395886, 0.0132232469291839] RB J C [0.19901571700319612, -2.4062222182567098e-05, -2.338862895620211e-06, 4.0388711849816324e-07, -7.41615773072191e-08, 1.4875455987946258e-07, -6.291126296010276e-08, -5.966316262336651e-08, -1.599713834819768e-07, 2.8224578136498313e-07, -1.0066216910981632e-08, -1.4802035761986548e-07, 1.5331845598234618e-07] RB J SE [0.006567587539662539, 3.324676050416046e-05, 5.319997066369707e-06, 5.70185361626419e-07, 2.696928478476452e-07, 1.9416546477847056e-07, 1.926605800062702e-07, 2.534311446688779e-07, 2.2981999633554672e-07, 1.1087010813612377e-07, 1.2571684523853798e-07, 2.1727688845850239e-07, 3.2488729646522017e-07]
extra contactRB,varzero,contactDirect,sumJ,sectorMeanSq,JJblock4,crossnorm,meanT,err,Y3,Y5,P5win,z2,y2 [0.19896370833849344, 0.19896370833849342, 0.2071737329034642, 5.4757685479059265e-22, 5.755305328031036e-07, 0.16114436613424002, -3.966484249321789e-05, -3.966484249321796e-05, 0.03789867188923983, 0.0058368686010491725, 0.0016888485462959945, 4.578536492489354e-17, 0.3969724512765444, 0.43574116325923967, 0.5429292929292928, 0.6546398646783134, 0.13908025723840806]
extra SE [0.006521510811423273, 0.006521510811423267, 0.021453575970627695, 3.089547402109229e-19, 2.584783501388839e-07, 0.006784633639877431, 2.990362433638492e-05, 2.990362433638492e-05, 0.0014598876479903818, 0.00014750021771934842, 6.511392637876118e-05, 3.3477571233636917e-18, 0.011057035361013328, 0.007704578593798218, 0.02222930418595928, 0.007475880024273476, 0.0007285827044861242] orbit conditional [C0..2,meanabsT,max2J,Z] [1.0, 0.05555555555555555, 0.06565656565656566, 1.0, 135.4444927756413, 2.0]
direct switch 0.4722222222222222 recross 0.5053475935828877 discrete susceptibility 0.8535353535353536
Rao-Blackwell switch 0.5000678861195202 recross 0.5000590589774216 discrete susceptibility 0.999693763144392
conditional A solve residual 5.420041370355424e-16 current divergence error 4.889751797909625e-17 sum j 1.457167719820518e-16 phase covariance bound min 8.42444950128572e-05
conditional sign 24 vs 64 quadrature 1.734723475976807e-18
conditional MC sign lag [1.0, -0.0019963582356770835, -5.4677327473958336e-05, 7.120768229166667e-05, -0.000370025634765625, -4.9591064453125e-05, -0.00013860066731770834, -0.00081634521484375, 0.0012613932291666667, 0.0010248819986979167, -0.000583648681640625, 0.00035858154296875, -0.000492095947265625] exact [1.0, -0.0015804385082425823, -6.371294116664705e-06, -2.0014433806959102e-06, -5.487854799303571e-06, 1.1207380790837966e-06, -1.146852576977119e-06, 2.8614422515469977e-06, 1.6974911534381251e-07, -8.793055995456737e-07, -2.182708824265792e-07, -4.2334045560149407e-07, 4.6183339960334236e-07] max sign correlation abs residual 0.010022507393894169
conditional means total and sector-summed [-0.0005827844437058348, -0.0001243536939046809, 0.0018734108590135717, -0.0017461347427972485, 0.0007613037881807581, -0.0015729352598916186, 0.000801097287479086, -0.000439837300366153, 0.0020516735641377625, -0.0007275276279342675, -0.0012880106570451867, -0.0004071996163285271, -0.00202177298465783, 0.0006150406892193551, 0.00011067628055185538, 0.0031187981003009796, 0.0014308784929840473, -0.0021483601926139575, 0.0016760617679975453, -0.0015782441354001639, 0.0005512551985583957, 0.00026655516789080957, -0.0011515199538237883, 0.0005319294121552364] -0.001021738690422868 0.001021738690423014 contact 0.18386503095403128 conditional zero-mode variance 0.1838650309540313
phase derivatives FD 0.0007909969967911934 0.0007909969983961537 0.0010131451233519329 0.0010130959488088744

```

## Initial hot 702 FD cancellation (no chain started)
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
geometry selected actual NOV7 trK 699.9999999999999 nulls 47 extra exact-edge norm 0.0 S1 D^2+bridge has tr 880.0 N 24
seed 702 init 1.2 mode hb gradient FD 1.9412182084010965e-08 action 62109.02108720744
conditional A solve residual 5.35134824343672e-16 current divergence error 2.8033131371785203e-15 sum j -2.55351295663786e-15 phase covariance bound min 0.0506109833043972
conditional sign 24 vs 64 quadrature 3.469446951953614e-18
conditional MC sign lag [1.0, -0.0005315144856770834, -0.0011774698893229167, -0.0007298787434895834, 0.0007998148600260416, 0.00020599365234375, -0.0003217061360677083, -0.0005938212076822916, -0.0004908243815104166, -0.00013860066731770834, -0.0005734761555989584, 0.00034332275390625, 0.0012880961100260417] exact [1.0, 6.732648831945034e-05, -0.0001042372984061476, -0.00028793763769510835, 0.00010241119485164436, -0.00014912043879057534, 2.945062122133734e-05, 0.0002892347436619917, -8.929520909912894e-05, 0.00012843373884066083, -0.00025714216834246705, 0.0002809021385820598, -0.0004453723173326785] max sign correlation abs residual 0.009639237840272017
conditional means total and sector-summed [-0.03477898575148174, 0.14196991763817035, 0.07282560082830222, -0.09005670539369504, -0.49421182921605766, 0.5303585235887514, -0.19708827839884274, -0.038533500037494756, -0.09743512508169205, 0.30802653581020856, -0.11167929832168678, -0.00010545621900994416, 0.10865568363221505, -0.006665446894198991, 0.02908674474370001, -0.2471717345556808, 0.01593282194364696, -0.16850155949546392, 0.5142146365989042, 0.05888072268629682, -0.15921837028760785, -0.08847823352991348, -0.07539586749393024, 0.029369203206558038] 1.1286068699492762 -1.1286068699492788 contact 26.6512211502307 conditional zero-mode variance 26.651221150230707
phase derivatives FD -0.1011683900742355 -0.10116838989104854 0.11976908353972249 0.119759307333432
Traceback (most recent call last):
  File "/workspace/scratch/82f93566bafd/entropy_joint_flux_clock.py", line 263, in <module>
    chain(seed,steps,dt,leaps,mode,init)
  File "/workspace/scratch/82f93566bafd/entropy_joint_flux_clock.py", line 224, in chain
    old=p.copy();cc=rb(p,True)
                    ^^^^^^^^^^
  File "/workspace/scratch/82f93566bafd/entropy_joint_flux_clock.py", line 174, in rb
    assert abs(a-target)<1e-8 and abs(aa-target2)<1e-6
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError

```

## Repaired hot 702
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
geometry selected actual NOV7 trK 699.9999999999999 nulls 47 extra exact-edge norm 0.0 S1 D^2+bridge has tr 880.0 N 24

seed 702 init 1.2 mode hb gradient FD 1.9412182084010965e-08 action 62109.02108720744
conditional A solve residual 5.35134824343672e-16 current divergence error 2.8033131371785203e-15 sum j -2.55351295663786e-15 phase covariance bound min 0.0506109833043972
conditional sign 24 vs 64 quadrature 3.469446951953614e-18
conditional MC sign lag [1.0, -0.0005315144856770834, -0.0011774698893229167, -0.0007298787434895834, 0.0007998148600260416, 0.00020599365234375, -0.0003217061360677083, -0.0005938212076822916, -0.0004908243815104166, -0.00013860066731770834, -0.0005734761555989584, 0.00034332275390625, 0.0012880961100260417] exact [1.0, 6.732648831945034e-05, -0.0001042372984061476, -0.00028793763769510835, 0.00010241119485164436, -0.00014912043879057534, 2.945062122133734e-05, 0.0002892347436619917, -8.929520909912894e-05, 0.00012843373884066083, -0.00025714216834246705, 0.0002809021385820598, -0.0004453723173326785] max sign correlation abs residual 0.009639237840272017
conditional means total and sector-summed [-0.03477898575148174, 0.14196991763817035, 0.07282560082830222, -0.09005670539369504, -0.49421182921605766, 0.5303585235887514, -0.19708827839884274, -0.038533500037494756, -0.09743512508169205, 0.30802653581020856, -0.11167929832168678, -0.00010545621900994416, 0.10865568363221505, -0.006665446894198991, 0.02908674474370001, -0.2471717345556808, 0.01593282194364696, -0.16850155949546392, 0.5142146365989042, 0.05888072268629682, -0.15921837028760785, -0.08847823352991348, -0.07539586749393024, 0.029369203206558038] 1.1286068699492762 -1.1286068699492788 contact 26.6512211502307 conditional zero-mode variance 26.651221150230707
phase derivatives FD -0.10116838985962556 -0.10116838989104854 0.11975930731685468 0.119759307333432
progress 702 100 accept 0.97 S 11378.312879994483 retained 0
progress 702 200 accept 0.955 S 11387.349923691354 retained 0
progress 702 300 accept 0.94 S 11227.46144224116 retained 0
progress 702 400 accept 0.9425 S 11306.530411741098 retained 0
progress 702 500 accept 0.942 S 11304.157289573192 retained 0
progress 702 600 accept 0.9416666666666667 S 11153.864317624802 retained 0
progress 702 700 accept 0.94 S 11207.358799802285 retained 0
progress 702 800 accept 0.93875 S 11407.51276243603 retained 3
progress 702 900 accept 0.9377777777777778 S 11392.420575995464 retained 11
progress 702 1000 accept 0.935 S 11221.515621671288 retained 20
progress 702 1100 accept 0.9372727272727273 S 11218.699880465174 retained 28
progress 702 1200 accept 0.9375 S 11292.808619182477 retained 36
progress 702 1300 accept 0.9392307692307692 S 11467.788707675103 retained 45
progress 702 1400 accept 0.9392857142857143 S 11219.809809615674 retained 53
progress 702 1500 accept 0.94 S 11545.246765917353 retained 61
progress 702 1600 accept 0.938125 S 11137.145372822879 retained 70
progress 702 1700 accept 0.9394117647058824 S 11451.861701954589 retained 78
progress 702 1800 accept 0.9411111111111111 S 11262.381569125328 retained 86
progress 702 1900 accept 0.9421052631578948 S 11424.065348664219 retained 95
progress 702 2000 accept 0.9415 S 11514.838810123096 retained 103
progress 702 2100 accept 0.9404761904761905 S 11308.540934183551 retained 111
progress 702 2200 accept 0.9422727272727273 S 11210.920311545435 retained 120
progress 702 2300 accept 0.9434782608695652 S 11438.051771165938 retained 128
done seed 702 accept 0.9434782608695652 max HB rounds 29 wall 48.49460179400194 samples 128
direct sign C [1.0, 0.015624999999999998, -0.010416666666666668, -0.016927083333333336, 0.001302083333333331, 0.003906250000000001, -0.001302083333333338, -0.010416666666666663, 0.00390625, 0.023437499999999997, 0.020833333333333343, 0.0013020833333333335, -0.04947916666666666] SE [0.0, 0.02586747296137385, 0.01394303680920921, 0.01964664982249353, 0.019761375760125367, 0.01858226964288858, 0.022135416666666664, 0.01221462437454018, 0.004447461269947743, 0.0201156774761397, 0.009743899444723803, 0.016793005314369013, 0.027021497250474626]
RB sign C [1.0, 2.1982624174659587e-05, 3.3671632320413616e-06, -7.29372809806326e-07, -1.6564235068492857e-07, 2.787985506307602e-07, -2.222312721221557e-08, -1.27427055431353e-07, -3.3782511931330524e-07, 2.296890606199013e-07, 8.123508852361834e-08, -1.6042010141872216e-07, 2.454234468284684e-07] SE [0.0, 5.668476310957724e-05, 4.610223720564036e-06, 7.790293278661835e-07, 3.3359161981016717e-07, 2.5120562122913706e-07, 1.684172343863982e-07, 4.456436356366957e-07, 2.9763337831355643e-07, 2.1404514254457778e-07, 1.1335779632352338e-07, 2.476226829214584e-07, 4.5034949892535823e-07]
direct J C [0.2111492515167303, -0.001993031175325198, 6.637525879253772e-05, 0.0016963409932972805, -0.0019534735128764412, -0.0004893598265300284, 6.0818170201006507e-05, 0.000659779350745001, 0.0033055997654658537, 0.007107717128312616, 0.0004086848512723848, -0.005366604185982363, -0.005272108274642231] RB J C [0.205982961296098, 1.2263398519351661e-06, 1.593494053744565e-06, -2.6585667102815825e-07, -6.861470004368973e-08, 1.3503418854515775e-07, -3.5056787254887383e-08, -2.470532979749542e-09, -1.1686899956767102e-07, 6.776190778071718e-08, 3.594473615387744e-08, -2.292133801636467e-08, 2.1895715390628925e-08] RB J SE [0.003173948896080752, 2.0276143931328485e-05, 1.6868480632674602e-06, 2.5028948714030094e-07, 1.1004161741227607e-07, 1.1207752465652703e-07, 5.063847530776262e-08, 1.5817453705782555e-07, 1.3650381323844112e-07, 9.838758835770017e-08, 7.564804017700629e-08, 5.555027133756353e-08, 1.4290945926736915e-07]
extra contactRB,varzero,contactDirect,sumJ,sectorMeanSq,JJblock4,crossnorm,meanT,err,Y3,Y5,P5win,z2,y2 [0.20598807676323191, 0.20598807676323191, 0.2213758317202056, 1.3240183756768787e-19, 7.509071209386497e-07, 0.16923103191079417, -2.3861301138179477e-06, -2.3861301138179892e-06, 0.036761817112665324, 0.005904831389149016, 0.0016611974082965636, 4.5889786701457485e-17, 0.4015430149733829, 0.4339654899828269, 0.5439453124999999, 0.6684497766213623, 0.13828100281875602]
extra SE [0.0031839901996228207, 0.0031839901996228207, 0.008753821080672977, 2.8586705827663054e-19, 6.117309521901272e-08, 0.0025691300787795894, 9.29147046385911e-06, 9.291470463859013e-06, 0.0007096482546291226, 0.00011277830461930009, 3.780955627222682e-05, 1.680380960656901e-18, 0.0023394695945429325, 0.005238308346035494, 0.015555900085509087, 0.003953448350723562, 0.0008818021889454085] orbit conditional [C0..2,meanabsT,max2J,Z] [1.0, 0.015624999999999998, -0.010416666666666668, 1.0, 139.76751568881406, 2.0]
direct switch 0.4921875 recross 0.4867724867724868 discrete susceptibility 1.0130208333333333
Rao-Blackwell switch 0.4999890086879127 recross 0.49999069206491586 discrete susceptibility 1.000049038622532
conditional A solve residual 5.455755028902463e-16 current divergence error 4.336808689942018e-17 sum j -6.071532165918825e-18 phase covariance bound min 0.0007771204520848874
conditional sign 24 vs 64 quadrature 5.204170427930421e-18
conditional MC sign lag [1.0, 0.0008544921875, -0.0005124409993489584, -0.000637054443359375, 0.0005276997884114584, -0.0009613037109375, -8.392333984375e-05, 0.000591278076171875, -0.000926971435546875, 0.0006535847981770834, 0.0007883707682291666, 9.1552734375e-05, 6.357828776041667e-06] exact [1.0, 0.00026063577735750215, 2.1498943327832355e-05, 9.048092324196725e-06, 6.358404358550567e-07, 6.270066729151338e-06, -1.3142597891863513e-05, 9.372858863980726e-06, 7.710466220661477e-06, -8.966407913637693e-06, -5.32499064126073e-06, -2.7664770774222115e-06, 1.100155477034337e-05] max sign correlation abs residual 0.00980951802399409
conditional means total and sector-summed [0.0064482159088890285, -0.00916201563194212, 0.002560987781701814, -0.0009721572155426098, -0.0010404101318745702, -0.0010009933266322184, 0.013174309049421304, -0.0012288334944414274, -0.009493977612362066, 0.0008386104177295246, 3.157630565113554e-05, -0.0019219464293459268, 3.0670076837306404e-05, -0.0023929095550233813, 0.003459229110687644, -0.0012924355182624254, -0.0010307274282857519, 0.001915277682114407, -0.0027306474660862843, 0.00935464081929814, -0.007978357941902913, -0.0039943222690856425, 0.007461469650020723, -0.0010352527815636968] -0.0037416729450854766 0.0037416729450854714 contact 0.2657832104788671 conditional zero-mode variance 0.2657832104788671
phase derivatives FD 0.008060744915230516 0.008060744916679533 -0.0008661139410159798 -0.0008661139411271007

```

## Native alternate rotor 703 (old direct logZ FD; trajectory unchanged)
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
geometry selected actual NOV7 trK 699.9999999999999 nulls 47 extra exact-edge norm 0.0 S1 D^2+bridge has tr 880.0 N 24
seed 703 init 0.35 mode hbr gradient FD 3.1311094828012642e-09 action 17388.893647347388
conditional A solve residual 5.281987644085853e-16 current divergence error 4.683753385137379e-17 sum j -1.734723475976807e-17 phase covariance bound min 0.0005410055548031218
conditional sign 24 vs 64 quadrature 2.6020852139652106e-18
conditional MC sign lag [1.0, -0.0024464925130208335, 3.814697265625e-06, 0.00061798095703125, -0.000118255615234375, 0.000240325927734375, 0.00026702880859375, -0.000431060791015625, -0.0006663004557291666, -0.0002988179524739583, -2.4159749348958332e-05, -0.000644683837890625, -0.00016276041666666666] exact [1.0, -0.002206872827899308, -0.00010435852741824057, -4.23030668470895e-06, 8.607407682001889e-07, -4.317930893964916e-07, -2.0294394854861393e-06, 6.044301316420032e-07, 2.427320308286028e-06, 5.611446633597865e-07, -5.053598460434956e-06, 3.53055890443848e-07, 4.615242355234871e-06] max sign correlation abs residual 0.009519269032085434
conditional means total and sector-summed [-0.0018058675718481414, 5.4993798190294384e-05, 0.0010425122052949982, 0.0031540373620039803, -0.001631638607732666, 0.0006175915099743451, -6.217041319626795e-05, 0.0007278043651309649, -0.0018149926510244072, 0.0007247716128800202, 0.0006424639761284089, -0.0017130922631375385, 7.96693094120101e-05, -0.00016002141007899804, 0.002202666150090506, 0.0004129009063273345, -0.0022602600529995948, -0.0006179302710533206, 0.0019495659497917204, -0.0006381333482720742, -0.003964806028175119, 0.004004322636455975, -0.0001581312190914607, -0.0007862559450709868] 0.0041099096201421175 -0.004109909620142135 contact 0.18910057260096266 conditional zero-mode variance 0.18910057260096266
phase derivatives FD -0.0001425369466900861 -0.0001425369427515754 0.0002879474436667806 0.0002879151086717822
progress 703 100 accept 0.97 S 11169.622406291623 retained 0
progress 703 200 accept 0.965 S 11247.239184597362 retained 0
progress 703 300 accept 0.95 S 11446.94926558841 retained 0
progress 703 400 accept 0.96 S 11321.65458794318 retained 0
progress 703 500 accept 0.96 S 11277.239709123758 retained 0
progress 703 600 accept 0.9616666666666667 S 11340.9708563284 retained 0
progress 703 700 accept 0.9528571428571428 S 11499.50110888974 retained 0
progress 703 800 accept 0.95 S 11413.719436632866 retained 3
progress 703 900 accept 0.9488888888888889 S 11350.471759351929 retained 11
progress 703 1000 accept 0.941 S 11320.240062666697 retained 20
progress 703 1100 accept 0.9409090909090909 S 11501.751871698229 retained 28
progress 703 1200 accept 0.9425 S 11279.022525018852 retained 36
progress 703 1300 accept 0.9423076923076923 S 11282.272482378155 retained 45
progress 703 1400 accept 0.9421428571428572 S 11245.589969274208 retained 53
progress 703 1500 accept 0.94 S 11468.495588068823 retained 61
progress 703 1600 accept 0.939375 S 11397.784990735378 retained 70
progress 703 1700 accept 0.9388235294117647 S 11348.516798162851 retained 78
progress 703 1800 accept 0.9394444444444444 S 11412.618437175715 retained 86
progress 703 1900 accept 0.9394736842105263 S 11056.480315559178 retained 95
progress 703 2000 accept 0.9395 S 11277.570511890088 retained 103
progress 703 2100 accept 0.9380952380952381 S 11437.286799454472 retained 111
progress 703 2200 accept 0.9372727272727273 S 11429.301783866693 retained 120
progress 703 2300 accept 0.9373913043478261 S 11530.04046369825 retained 128
done seed 703 accept 0.9373913043478261 max HB rounds 124 wall 48.89360495599976 samples 128
direct sign C [1.0, -0.0065104166666666696, -1.3010426069826053e-18, 0.0052083333333333304, 0.001302083333333336, -0.03906250000000002, 0.018229166666666664, -0.014322916666666668, 0.010416666666666673, 0.005208333333333335, 0.01822916666666666, -0.019531250000000014, 0.0026041666666666644] SE [0.0, 0.012466498798910652, 0.024613623053399005, 0.01889890716760177, 0.01665784814444053, 0.0234375, 0.02142181020703657, 0.030023304870696637, 0.01125128593473587, 0.01753386274021194, 0.027682671387329816, 0.01596490812304646, 0.01612341633767944]
RB sign C [1.0, 9.426023635407209e-05, 5.321151625155933e-06, 1.2415783408632025e-06, 1.5069382145075148e-08, 2.925663840675781e-08, -1.3208839699278084e-07, 3.183568979670394e-07, -1.2436750950453937e-07, -1.2502509570829584e-10, 2.744319242090656e-07, -4.390533394544425e-07, 2.0833078390569143e-07] SE [0.0, 6.621512629416939e-05, 2.3559084926375115e-05, 7.463415474116216e-07, 2.608693082188004e-07, 1.8820841345101453e-07, 2.5978111243771833e-07, 1.597616851011592e-07, 4.5675290316581946e-07, 2.2060766302791133e-07, 1.832828462125395e-07, 2.804561403733685e-07, 3.9036265158355323e-07]
direct J C [0.19196903021409625, 0.002376910521821074, -0.00022165201591767633, -0.003499040306248708, -0.0008003765804275954, 0.000332625013634426, 0.005287947038308447, -8.610510453007316e-05, -0.003024668675547972, 0.0007559804239391145, 0.0019363560827478335, -0.0032617114033254894, -0.0031805620837951033] RB J C [0.1971536848946684, 1.5657575590194806e-05, -5.976013817934406e-08, 2.3762928775953524e-07, 3.5163015487858655e-08, -4.525446624058813e-08, 5.964100257305721e-10, 7.533573879921253e-08, -6.045757410640829e-08, -2.030966872939818e-08, 1.030903759913256e-07, -4.341112337673647e-08, -4.9314191331958464e-08] RB J SE [0.003036143138252289, 1.660916612934242e-05, 7.919591849767554e-06, 2.3350881439215928e-07, 8.119847864889055e-08, 8.411451275482546e-08, 1.1244735078640053e-07, 3.836158794041753e-08, 1.6578698574628036e-07, 9.312341519720138e-08, 5.2564008164511734e-08, 1.0684574792146086e-07, 1.4883083233038347e-07]
extra contactRB,varzero,contactDirect,sumJ,sectorMeanSq,JJblock4,crossnorm,meanT,err,Y3,Y5,P5win,z2,y2 [0.19718539597537219, 0.19718539597537219, 0.19153120361491419, -6.658031895813496e-20, 5.743317945195659e-07, 0.16195071100755756, 1.6446431664261246e-05, 1.6446431664261252e-05, 0.03520179210448631, 0.005603504093399732, 0.0015815044484886794, 4.341086206325652e-17, 0.3949728692688544, 0.4317026800599283, 0.5462239583333335, 0.6739525836185434, 0.13788060260535692]
extra SE [0.003037464979460908, 0.003037464979460904, 0.006087306868295648, 2.767828208764401e-19, 4.094578935142251e-09, 0.002511838129770675, 3.1352995596334435e-06, 3.135299559633468e-06, 0.000553830842660571, 9.833303734781644e-05, 3.2210446818402974e-05, 2.7868949901794674e-18, 0.0035498178427453594, 0.00254582829654634, 0.0034654339024894126, 0.005420174743465311, 0.0005839240827888595] orbit conditional [C0..2,meanabsT,max2J,Z] [1.0, -0.0065104166666666696, -1.3010426069826053e-18, 1.0, 141.95863699873794, 2.0]
direct switch 0.5032552083333334 recross 0.5032341526520051 discrete susceptibility 0.9609374999999999
Rao-Blackwell switch 0.49995286988182297 recross 0.4999555262655308 discrete susceptibility 1.0002017372245675
conditional A solve residual 5.430302217327136e-16 current divergence error 7.448468924975415e-17 sum j 1.1492543028346347e-16 phase covariance bound min 0.0004208239181483477
conditional sign 24 vs 64 quadrature 3.469446951953614e-18
conditional MC sign lag [1.0, -0.001071929931640625, 0.000225067138671875, 0.00022125244140625, 0.000102996826171875, -0.0003751118977864583, -3.814697265625e-05, -0.000152587890625, 0.000514984130859375, -0.0013211568196614583, -0.00013478597005208334, -0.00020853678385416666, 0.0004285176595052083] exact [1.0, -0.001122756298823919, -6.138573765620738e-05, -1.784622339672911e-05, 1.5743690262630346e-06, 2.452623045622598e-06, -5.442467647292096e-06, 6.1230827902851286e-06, -5.457109903384905e-06, 2.542332350249228e-06, 3.3495623393834746e-06, -7.785477178561753e-07, -4.664308405541202e-06] max sign correlation abs residual 0.00932610392727328
conditional means total and sector-summed [-0.004756633957193652, 0.0018573937988527692, 0.0025036075854500597, -0.0021130372601093858, 0.0016279765308810275, 0.0011455023202797867, -0.000927293495855316, 0.002682435669102407, -0.003218721314996399, -0.000490724838863348, -0.00011129256968771351, -0.00017050334797967612, 0.0044109783224246185, -0.0035410404944302178, -0.000603303485034844, -0.0006182692308191277, 0.0007765596876665957, -0.00031872374798792564, 0.002511903298659337, 0.0016614895430564262, -0.010004567736960077, 0.007431363892812039, -0.0009292788886539666, 0.0011941797193866992] -0.0008115668052317958 0.0008115668052319112 contact 0.29094475838142914 conditional zero-mode variance 0.2909447583814291
phase derivatives FD 0.0011130208910081762 0.0011130208893177904 -0.0004050537683042421 -0.00040493563699109506

```

## Hodge-added 704 comparison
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
geometry selected hodge-added comparison trK 880.0 nulls 2 extra exact-edge norm 29.393876913398138 S1 D^2+bridge has tr 880.0 N 24
seed 704 init 0.35 mode hbr gradient FD 8.834495579534973e-09 action 17584.53805815719
conditional A solve residual 5.674878269852728e-16 current divergence error 7.28583859910259e-17 sum j 1.1839487723541708e-16 phase covariance bound min 0.0008002932797889417
conditional sign 24 vs 64 quadrature 1.734723475976807e-18
conditional MC sign lag [1.0, -0.0013682047526041667, -0.00042724609375, 0.00023396809895833334, -0.0006014506022135416, -0.0006624857584635416, -0.0008799235026041666, -0.0003954569498697917, 0.000507354736328125, -0.00016276041666666666, 0.00019200642903645834, -0.0006777445475260416, 0.0004107157389322917] exact [1.0, -0.001153074100337009, -0.00033168662145028396, -1.1585451018510903e-05, 1.5885602554211097e-06, 1.7022967880454655e-06, -1.2411646102157071e-06, -1.356930074904711e-06, 1.1846487877590481e-06, 1.2037303665795362e-06, -6.10673398491586e-07, 2.1658780532482968e-07, -1.6972075432760993e-06] max sign correlation abs residual 0.009612874976280814
conditional means total and sector-summed [-0.00023990152368894816, 0.00035631765294896224, 0.0009649106165312261, -0.0016815871818384705, 9.36363969475012e-05, 3.651380310407102e-05, -0.0007384588990100412, -0.0007824351027715482, 0.00185998391407794, -0.0002482595169656348, 0.00027314782811525373, 0.0010144017021741936, -0.00029768324598420314, 0.000353129747060581, -0.0012505308554172957, -0.0008809667337247209, 0.0009604124470261534, 0.0023473672309753894, -0.0006502260201396035, -0.0010548745505440447, -0.002988127079024435, 0.003022032052510297, 4.1201094990079754e-05, -0.0005100037773525854] 0.000824751670082516 -0.000824751670082397 contact 0.17152374652383925 conditional zero-mode variance 0.17152374652383925
phase derivatives FD -0.0009226671382213747 -0.0009226671388132162 0.00025866294641542286 0.00025866294645244566
progress 704 100 accept 0.97 S 11343.202006047202 retained 0
progress 704 200 accept 0.96 S 11272.19663560341 retained 0
progress 704 300 accept 0.9533333333333334 S 11390.32140698913 retained 0
progress 704 400 accept 0.9475 S 11380.203051065346 retained 9
progress 704 500 accept 0.956 S 11332.082261992371 retained 17
progress 704 600 accept 0.95 S 11235.876003582714 retained 25
progress 704 700 accept 0.9485714285714286 S 11379.698711983481 retained 34
progress 704 800 accept 0.95 S 11530.523959234511 retained 42
progress 704 900 accept 0.9488888888888889 S 11570.927165517971 retained 50
done seed 704 accept 0.9488888888888889 max HB rounds 37 wall 19.040766263002297 samples 50
direct sign C [1.0, 1.1102230246251566e-18, -0.03, 0.02, 0.013333333333333334, 0.003333333333333341, -0.013333333333333332, -0.00666666666666667, -0.023333333333333334, -0.03, -0.02333333333333333, -0.006666666666666667, -0.016666666666666673] SE [0.0, 0.033274383552131276, 0.027880316988674974, 0.025694296366946603, 0.0340049602146201, 0.051793288011854115, 0.026186113202513128, 0.02859112227798458, 0.01783140142144713, 0.01616966973041166, 0.03871389345237066, 0.029852461554803138, 0.02767614749867074]
RB sign C [1.0, -7.786072786728069e-05, -2.04673045603719e-05, 2.2942592964232805e-07, -6.792818533262665e-07, 6.327155550249998e-07, 1.686535615922408e-08, -4.569268344659208e-07, -1.2977871237940652e-07, 5.161580976911207e-07, 4.062779885531904e-07, -3.700033155442692e-07, -3.0261554710141905e-07] SE [0.0, 0.00012358019940240199, 2.332241685914953e-05, 8.384095133314099e-07, 4.315721520621816e-07, 1.912448694391851e-07, 1.3476919668031278e-07, 2.3569761372287422e-07, 9.876438181805901e-08, 1.8442666019663065e-07, 4.145603387683086e-07, 6.431664114290392e-07, 9.338083301783975e-07]
direct J C [0.1926984653552515, -0.0006101823406219461, -0.0012299227004959213, -0.004765018571040611, 5.0864803566985914e-05, 0.009088934940865179, -0.0011543932777070612, -1.7600548640890611e-06, 0.0005954641048156438, -0.005128393236318192, -0.00434060110368546, -5.7091882107909774e-05, -0.0005032162213973526] RB J C [0.20530749734925935, -2.1782653704548245e-05, -8.299825369407157e-06, 5.539744803791665e-08, -8.512439669489226e-08, 1.010031735774065e-07, 5.5977122205235115e-08, -1.00212973339855e-07, -3.0248895568897964e-08, -3.4906508647968235e-09, 1.7825748031748624e-07, -1.3034109956524153e-07, -9.256948867703567e-09] RB J SE [0.0015275849465874753, 1.6967933568192822e-05, 8.33038948605942e-06, 2.0985155912572527e-07, 8.624573881624941e-08, 6.400320393713756e-08, 8.974740564227287e-08, 3.157137635253075e-08, 4.889203149203827e-08, 1.4068240168250568e-07, 1.540457535162814e-07, 2.0312139563525858e-07, 2.822327085350833e-07]
extra contactRB,varzero,contactDirect,sumJ,sectorMeanSq,JJblock4,crossnorm,meanT,err,Y3,Y5,P5win,z2,y2 [0.20524740556857868, 0.20524740556857868, 0.2014555347586123, 9.125368285086322e-20, 9.078552228579742e-07, 0.16794702172347772, -1.3363772101813857e-05, -1.3363772101813371e-05, 0.03732711138930458, 0.005780053346636501, 0.0015756620486162831, 4.030413155997614e-17, 0.3945395848749282, 0.4309537928285359, 0.5383333333333333, 0.3369928181123016, 0.13869902791529226]
extra SE [0.0015046019880249207, 0.0015046019880249207, 0.009753237952190455, 2.527920683793121e-19, 2.1326532701315126e-07, 0.0010926028481020595, 2.0286042061990794e-05, 2.0286042061990662e-05, 0.0005507762229191726, 0.00016273108028572408, 7.565530336968791e-05, 3.749667197053522e-18, 0.007380256962205822, 0.001999776145099349, 0.009002957121745219, 0.0007821714340718918, 0.001344378511656503] orbit conditional [C0..2,meanabsT,max2J,Z] [1.0, 1.1102230246251566e-18, -0.03, 0.9999999986819275, 68.61718735033638, 1.9999999683662497]
direct switch 0.5 recross 0.485 discrete susceptibility 0.7899999999999999
Rao-Blackwell switch 0.5000389303639337 recross 0.5000286944774806 discrete susceptibility 0.9998033722240204
conditional A solve residual 5.173400925141506e-16 current divergence error 8.017675065530305e-17 sum j -5.345116710353537e-17 phase covariance bound min 0.0005512081534468769
conditional sign 24 vs 64 quadrature 3.469446951953614e-18
conditional MC sign lag [1.0, -0.00093841552734375, 0.0004107157389322917, 9.282430013020833e-05, -0.0009485880533854166, -0.000324249267578125, 0.0010655721028645833, 0.0008023579915364584, -1.3987223307291666e-05, 0.0009600321451822916, 0.000431060791015625, -0.00023651123046875, 0.0004450480143229167] exact [1.0, -0.0005789046477481042, 0.00011624878806929191, -7.5368051286720685e-06, -3.199680070968192e-06, 3.9913801531878446e-07, 7.500614769950881e-07, -1.4548768569111554e-06, 1.6907914388385538e-06, -9.99364275171705e-07, 9.381250219419018e-07, 2.930386694019842e-07, -1.7651576266105133e-06] max sign correlation abs residual 0.010023962381604586
conditional means total and sector-summed [-0.0011903864899889603, 0.00014039169421474094, -9.665526280326547e-05, 0.0013495371132711122, 9.356616591921674e-05, 1.2245902505326361e-05, 9.336953724371972e-05, -0.0004546819739540728, 0.0009108382043175956, -0.0014753076411636872, -0.0015088187548077238, 0.0022704890994174323, -0.0009596777021038276, 5.067078609084514e-05, 0.0008373285470952959, -0.00048442129976824437, 0.00017454466820965173, 0.0006824130604979404, -0.0021604721656046295, 0.0009630831533896959, -0.0006253073923567032, 0.001970703883637321, 0.0002588961125972197, -0.0008523492458560524] 1.5828408387588352e-07 -1.582840839283589e-07 contact 0.1950655646954557 conditional zero-mode variance 0.19506556469545575
phase derivatives FD 0.00022795379559832098 0.0002279537956883449 0.0005640154220401671 0.0005640154221162758

```

## Continuous history rotor 701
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
geometry selected actual NOV7 trK 699.9999999999999 nulls 47 extra exact-edge norm 0.0 S1 D^2+bridge has tr 880.0 N 24
full action orbit difference residual 9.094947017729282e-13
fluxclock_N24_seed701_hb.npz Gauss order per sign segment 8 logZ 654.9152057491335 sign C [1.0, 0.24955137291468166, 0.03213971635387845, -0.0569651390320447, -0.07967887528174264, 0.026900303362406498, -0.03586621267752128, -0.11745444100696618, 0.0025787001759772035, 0.04438999816149677, -0.01491996811946523, 0.0257982978661272, -0.1193592834195402] J C [0.22939033816015728, 0.053354862563141515, 0.03453666643284794, -0.007431322035050456, -0.019015216743727737, -0.01318894581293375, -0.013864727441430769, -0.00372217396281446, 0.02326645731507662, -0.0007049376672333072, -0.03838691254848723, -0.0063840483088939215, -0.043225490971726566] contact,zero,sum mean,local Ward,max etc [0.20309216945217923, 0.2030842507694196, -0.0018568280405573123, 0.03629257102937766, 29.226826885012013]
fluxclock_N24_seed701_hb.npz Gauss order per sign segment 12 logZ 654.911828798332 sign C [1.0, 0.24934646088372506, 0.03218200245760847, -0.05684579639371343, -0.07983826366834486, 0.027222880808627264, -0.03568228501381512, -0.11747917092072929, 0.0026780295187015892, 0.044145167594437346, -0.015029167312206585, 0.025817625524146588, -0.11938784197858336] J C [0.22942561142712292, 0.053278846957274494, 0.034584915735990415, -0.0074480836015332575, -0.019028183792412855, -0.013130294558145959, -0.013879048788312026, -0.0037591392644545246, 0.023249478704151796, -0.0007823396428471262, -0.03837697568933823, -0.006310104473372022, -0.04322284362909331] contact,zero,sum mean,local Ward,max etc [0.20300044105549178, 0.203000910972031, -9.314703548479741e-07, 0.00018539962329455761, 29.22613377745111]
refinement max delta 0.036107171406083105
fluxclock_N24_seed701_hb.npz Gauss order per sign segment 18 logZ 654.9118308243133 sign C [1.0, 0.2493471337171552, 0.03218163328756087, -0.05684629447056405, -0.07983727583817972, 0.027223081849179098, -0.03568231295615637, -0.11747924049703595, 0.002677568795219983, 0.04414488939534403, -0.01502969723650536, 0.025816973086149053, -0.11938836728140063] J C [0.22942561059221478, 0.05327888835730151, 0.034584859303679015, -0.007448139941953789, -0.019028138290226673, -0.013130179684916412, -0.013878996841421137, -0.0037591106884428426, 0.023249478069000434, -0.0007824234349148885, -0.03837716341203762, -0.006310244999390622, -0.04322304982807399] contact,zero,sum mean,local Ward,max etc [0.203000217651114, 0.20300021763749476, 1.0843881348421291e-10, 2.3751494104828907e-09, 29.226135052997233]
refinement max delta 0.00018539724814514713

fluxclock_N24_seed701_hb.npz Gauss order per sign segment 24 logZ 654.9118308243352 sign C [1.0, 0.24934713373139053, 0.03218163354271931, -0.056846294447315905, -0.07983727577883414, 0.027223081841042482, -0.035682312957454, -0.1174792404998977, 0.0026775687903101883, 0.04414488939047939, -0.015029697231170721, 0.02581697307428742, -0.1193883672845754] J C [0.22942561059295366, 0.05327888835961287, 0.03458485930456132, -0.007448139941849244, -0.019028138292057153, -0.01313017968750813, -0.013878996842104398, -0.0037591106877070124, 0.023249478070936625, -0.0007824234314997078, -0.038377163409338895, -0.006310244998693766, -0.04322304982636361] contact,zero,sum mean,local Ward,max etc [0.20300021765529563, 0.20300021765529508, 4.218847493575595e-15, 9.992007221626409e-15, 29.22613505300592]
refinement max delta 2.375139418475669e-09
orbit representative invariance max 1.1368683772161603e-13

```

## Rotor 702/703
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
geometry selected actual NOV7 trK 699.9999999999999 nulls 47 extra exact-edge norm 0.0 S1 D^2+bridge has tr 880.0 N 24
full action orbit difference residual 1.3642420526593924e-12
fluxclock_N24_seed702_hb.npz Gauss order per sign segment 8 logZ 654.1975252085396 sign C [1.0, -0.13172492682511353, 0.16544953983404287, -0.08906520721578841, 0.005581403529978536, -0.05002882269778761, 0.033614440715820974, -0.08073584590237554, 0.001962822711830283, 0.04883947844039837, 0.1279425044423781, -0.04705444384090653, 0.05996092933297823] J C [0.30067024042705864, -0.020689608626734732, 0.08316498087977277, -0.03593250203562034, 0.005976979499778647, -0.0544437861595037, 0.01141962954771743, -0.041431641732314735, 0.005418285262106995, -0.004096555276531477, 0.053974388519911244, -0.014928900087977615, 0.057704287349969706] contact,zero,sum mean,local Ward,max etc [0.3346068691161592, 0.3352370673582373, -0.0004363083365845899, 0.049519920492030356, 29.089680660666243]
fluxclock_N24_seed702_hb.npz Gauss order per sign segment 12 logZ 654.1988924665641 sign C [1.0, -0.13230715629595144, 0.16570538051674646, -0.08922956240187933, 0.005601139364826609, -0.050287153817756225, 0.03361684670617276, -0.0806021178616901, 0.002054560193926432, 0.0487333042316332, 0.12778215469777696, -0.04713951509378594, 0.059957870966232917] J C [0.3007758801368469, -0.02077899927445803, 0.08330731161333031, -0.0360373654962143, 0.0060023183681651255, -0.05467177155972239, 0.011401820808227313, -0.04155074934511862, 0.005446080838598866, -0.0041434186975381855, 0.05398688783223463, -0.01489774286140768, 0.05770933889721815] contact,zero,sum mean,local Ward,max etc [0.33461268816080736, 0.33461396348625916, 4.34614812161449e-06, 0.00015782928782942518, 29.090019269743653]
refinement max delta 0.04936209120420093
fluxclock_N24_seed702_hb.npz Gauss order per sign segment 18 logZ 654.1989066902755 sign C [1.0, -0.1323079423248807, 0.16570435232134317, -0.08923007917868449, 0.005601516753893375, -0.05028735046543348, 0.03361682684757757, -0.08060203880957502, 0.00205452690402295, 0.04873317306732722, 0.1277828915793767, -0.047139994807311604, 0.0599585053331502] J C [0.3007754048400774, -0.020779412807306167, 0.08330739001865863, -0.03603740573905107, 0.006002219798012372, -0.054671722314716474, 0.011401738694790461, -0.04155086427247808, 0.005446117718812901, -0.004143406509045253, 0.053987088810556534, -0.014897674324951501, 0.057709597094960284] contact,zero,sum mean,local Ward,max etc [0.3346131400825594, 0.33461314008160237, 2.262412479581144e-12, 3.0545091456168905e-09, 29.090024920095374]
refinement max delta 0.00015782623332027956
fluxclock_N24_seed702_hb.npz Gauss order per sign segment 24 logZ 654.1989066902725 sign C [1.0, -0.13230794235774465, 0.16570435179518475, -0.08923007919016555, 0.005601516797653676, -0.0502873504704845, 0.033616826851784826, -0.08060203881845246, 0.0020545268965033677, 0.04873317306749516, 0.12778289156998876, -0.04713999481549976, 0.059958505331843694] J C [0.3007754048328511, -0.020779412806450355, 0.08330739001314029, -0.036037405734951546, 0.006002219796080681, -0.05467172230890932, 0.011401738693671093, -0.04155086427168819, 0.005446117718139341, -0.0041434065075866555, 0.05398708881164411, -0.014897674325631697, 0.05770959709686324] contact,zero,sum mean,local Ward,max etc [0.33461314008463083, 0.33461314008462983, 2.220446049250313e-15, 3.774758283725532e-15, 29.090024920088222]
refinement max delta 3.0545053708586067e-09
orbit representative invariance max 3.4416913763379853e-15
full action orbit difference residual 4.547473508864641e-13
fluxclock_N24_seed703_hbr.npz Gauss order per sign segment 8 logZ 606.1615995489368 sign C [1.0, -0.16252615896520428, -0.07929082411198672, 0.08136939953462531, 0.09748515097832501, -0.05678793827666698, 0.03457279007434113, -0.012995013487441046, -0.05125435536784991, -0.03700270590915947, -0.007584709413647551, -0.04721473450416417, 0.10156587666983734] J C [0.2828493012248264, -0.03260375186101317, -0.006221742395595617, 0.02563222575791788, 0.019202714097895424, -0.014322907416824515, 0.003956138714634881, 0.007077946919829419, -0.02523482203948958, -0.0037224084393361035, 0.00257891757286798, 0.014165840104323335, 0.03494380088555813] contact,zero,sum mean,local Ward,max etc [0.2986839774205196, 0.2988094041408044, 0.0039000055992717275, 0.01505880891639444, 27.08997908055395]
fluxclock_N24_seed703_hbr.npz Gauss order per sign segment 12 logZ 606.16185663772 sign C [1.0, -0.16269026273458448, -0.07912159370152407, 0.08138618796781007, 0.09745194289784671, -0.05667754701029082, 0.03463352925028996, -0.013017594139955018, -0.05129276476083616, -0.036872242402497646, -0.00776768733041711, -0.04748671675701899, 0.10169741616114047] J C [0.2828892246230589, -0.0326430255090524, -0.006254912018680414, 0.025641699281773515, 0.019231165845295897, -0.01434854938783424, 0.00393677701382237, 0.007115353075220428, -0.025228017568199545, -0.0037342395174218327, 0.002577338917460665, 0.01413554559981415, 0.0349773569495481] contact,zero,sum mean,local Ward,max etc [0.2987245281521754, 0.2987248530370042, -3.7799571328545056e-06, 1.7784252195840455e-05, 27.090076046670504]
refinement max delta 0.015041024664198599
fluxclock_N24_seed703_hbr.npz Gauss order per sign segment 18 logZ 606.1618549016883 sign C [1.0, -0.16269023868693802, -0.07912306870068568, 0.08138553965404693, 0.09745237701101601, -0.05667773388030698, 0.03463356245224826, -0.013017295815786168, -0.05129278776103069, -0.0368721237796401, -0.007767695031762829, -0.04748664463684107, 0.10169751781491253] J C [0.2828891886027206, -0.032643006119566505, -0.006254892615274721, 0.02564168668271528, 0.019231076538820727, -0.014348449562241704, 0.00393672033492964, 0.007115355317420738, -0.025228043819430498, -0.003734255218848797, 0.0025772671125129537, 0.014135570152939014, 0.03497725753915167] contact,zero,sum mean,local Ward,max etc [0.2987245037504778, 0.2987245037498245, 1.2601253374100452e-11, 1.754766332240365e-10, 27.09007529672611]
refinement max delta 1.778407671920723e-05
fluxclock_N24_seed703_hbr.npz Gauss order per sign segment 24 logZ 606.1618549016911 sign C [1.0, -0.162690238674057, -0.07912306903832718, 0.08138553968900718, 0.0974523770339919, -0.05667773389609342, 0.034633562439188394, -0.013017295822155531, -0.05129278774550349, -0.036872123791500636, -0.007767695017271166, -0.04748664463213572, 0.10169751780279819] J C [0.2828891886027168, -0.032643006119642354, -0.006254892615290328, 0.025641686682810236, 0.01923107653883356, -0.01434844956250409, 0.003936720335273006, 0.007115355317252519, -0.025228043819454166, -0.0037342552187169206, 0.002577267112703741, 0.014135570152870244, 0.03497725753977082] contact,zero,sum mean,local Ward,max etc [0.2987245037507594, 0.2987245037507585, 3.3861802251067274e-15, 4.884981308350689e-15, 27.090075296727886]
refinement max delta 3.3764149809378807e-10
orbit representative invariance max 7.105427357601002e-15


```

## Exact sector decomposition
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
geometry selected actual NOV7 trK 699.9999999999999 nulls 47 extra exact-edge norm 0.0 S1 D^2+bridge has tr 880.0 N 24
actual full action partition active/edge/face [np.float64(16542.215494366028), np.float64(4680.5579927566305), np.float64(3479.028832970014)] sum 24701.80232009267 all 24701.802320092673 error 3.637978807091713e-12
Hodge-added minus actual 1147.2910117150786 extra exact-edge form 1147.2910117150798 direct per-solid 1147.2910117150798
sector sizes [114, 90, 50] root U1 equivariance checked; exact product before common Haar and neutral product ground theorem in report


```

## Moment bounds including exact tangent tests
```text
fluxclock_N24_seed701_hb.npz N 24 mean+/-4 heuristic SE [(np.float64(-0.00013577223904057863), np.float64(0.0), np.float64(0.00037348732385007006)), (np.float64(-1.7638247058355808e-05), np.float64(0.0), np.float64(5.8326211150589455e-05)), (np.float64(-1.6905382719181038e-09), np.float64(0.0), np.float64(4.603530497507213e-06)), (np.float64(-5.258989625451196e-07), np.float64(0.0), np.float64(2.483157072679863e-06)), (np.float64(7.918016949586878e-07), np.float64(0.0), np.float64(2.5425665698797985e-06)), (np.float64(-1.9316863549044933e-07), np.float64(0.0), np.float64(2.561254360084371e-06)), (np.float64(2.911979277200146e-08), np.float64(0.0), np.float64(3.2182999680967266e-06)), (np.float64(-8.908663131426285e-08), np.float64(0.0), np.float64(3.4187885663148417e-06)), (np.float64(6.938951930225758e-07), np.float64(0.0), np.float64(2.8324909516791166e-06)), (np.float64(5.611005340545201e-08), np.float64(0.0), np.float64(2.1169593153472413e-06)), (np.float64(-7.460983637335364e-07), np.float64(0.0), np.float64(2.620717243786592e-06)), (np.float64(5.541493843148297e-07), np.float64(0.0), np.float64(4.685228719701068e-06))]
moment outer relaxation bins 1000 (0.0, np.float64(0.25863369713269435), [(0.0, np.float64(-1e-09), 0.0, np.float64(-1e-09), 0), (-0.2586336961326943, np.float64(-0.25863369713269435), np.float64(5.551115123125783e-17), np.float64(-0.22624148202250569), 1)]) None
moment outer relaxation bins 4000 (0.0, np.float64(0.25471315227200714), [(0.0, np.float64(-1e-09), 0.0, np.float64(-1e-09), 0), (-0.2547131512720072, np.float64(-0.25471315227200714), 0.0, np.float64(-0.2222757199348558), 1)]) None
simple cutoff bound 0.8385422488074917 omega 3.1392585825884542 discrete susceptibility sample 0.999693763144392
analytic tangent majorant BKM <= 0.2534010702048613 checks tangent(e^-2),tangent(.5) 11.855107611855324 43.20274196548817
fluxclock_N24_seed702_hb.npz N 24 mean+/-4 heuristic SE [(np.float64(2.1982624174659587e-05), np.float64(0.0), np.float64(0.00024872167661296854)), (np.float64(3.3671632320413616e-06), np.float64(0.0), np.float64(2.1808058114297505e-05)), (np.float64(-7.29372809806326e-07), np.float64(0.0), np.float64(2.386744501658408e-06)), (np.float64(-1.6564235068492857e-07), np.float64(0.0), np.float64(1.1687241285557402e-06)), (np.float64(2.787985506307602e-07), np.float64(0.0), np.float64(1.2836210355473085e-06)), (np.float64(-2.222312721221557e-08), np.float64(0.0), np.float64(6.514458103333773e-07)), (np.float64(-1.27427055431353e-07), np.float64(0.0), np.float64(1.6551474871154297e-06)), (np.float64(-3.3782511931330524e-07), np.float64(0.0), np.float64(8.527083939409205e-07)), (np.float64(2.296890606199013e-07), np.float64(0.0), np.float64(1.0858696307982123e-06)), (np.float64(8.123508852361834e-08), np.float64(0.0), np.float64(5.346662738177118e-07)), (np.float64(-1.6042010141872216e-07), np.float64(0.0), np.float64(8.300706302671113e-07)), (np.float64(2.454234468284684e-07), np.float64(0.0), np.float64(2.0468214425299014e-06))]
moment outer relaxation bins 1000 (0.0, np.float64(0.24603468909457318), [(0.0, np.float64(-1e-09), 0.0, np.float64(-1e-09), 0), (-0.24603468809457318, np.float64(-0.24603468909457318), np.float64(2.7755575615628914e-17), np.float64(-0.21445222859442067), 1)]) None
moment outer relaxation bins 4000 (0.0, np.float64(0.24223935285196302), [(0.0, np.float64(-1e-09), 0.0, np.float64(-1e-09), 0), (-0.242239351851963, np.float64(-0.24223935285196302), 0.0, np.float64(-0.21259510249128705), 1)]) None
simple cutoff bound 0.762703986924253 omega 3.3873018836498403 discrete susceptibility sample 1.000049038622532
analytic tangent majorant BKM <= 0.24098777850287123 checks tangent(e^-2),tangent(.5) 16.011963083601813 58.5855409162264
fluxclock_N24_seed703_hbr.npz N 24 mean+/-4 heuristic SE [(np.float64(9.426023635407209e-05), np.float64(0.0), np.float64(0.00035912074153074966)), (np.float64(5.321151625155933e-06), np.float64(0.0), np.float64(9.95574913306564e-05)), (np.float64(1.2415783408632025e-06), np.float64(0.0), np.float64(4.226944530509689e-06)), (np.float64(1.5069382145075148e-08), np.float64(0.0), np.float64(1.0585466150202768e-06)), (np.float64(2.925663840675781e-08), np.float64(0.0), np.float64(7.82090292210816e-07)), (np.float64(-1.3208839699278084e-07), np.float64(0.0), np.float64(9.070360527580924e-07)), (np.float64(3.183568979670394e-07), np.float64(0.0), np.float64(9.574036383716761e-07)), (np.float64(-1.2436750950453937e-07), np.float64(0.0), np.float64(1.7026441031587384e-06)), (np.float64(-1.2502509570829584e-10), np.float64(0.0), np.float64(8.82305627015937e-07)), (np.float64(2.744319242090656e-07), np.float64(0.0), np.float64(1.0075633090592236e-06)), (np.float64(-4.390533394544425e-07), np.float64(0.0), np.float64(6.827712220390315e-07)), (np.float64(2.0833078390569143e-07), np.float64(0.0), np.float64(1.7697813902399043e-06))]

moment outer relaxation bins 1000 (0.0, np.float64(0.25738769654534255), [(0.0, np.float64(-1e-09), 0.0, np.float64(-1e-09), 0), (-0.2573876955453425, np.float64(-0.25738769654534255), np.float64(5.551115123125783e-17), np.float64(-0.22624148202250569), 1)]) None
moment outer relaxation bins 4000 (0.0, np.float64(0.2534538189749158), [(0.0, np.float64(-1e-09), 0.0, np.float64(-1e-09), 0), (-0.25345381797491584, np.float64(-0.2534538189749158), np.float64(5.551115123125783e-17), np.float64(-0.22129247669217952), 1)]) None
simple cutoff bound 0.8307056776409631 omega 3.1632227220506164 discrete susceptibility sample 1.0002017372245675
analytic tangent majorant BKM <= 0.2521479252964253 checks tangent(e^-2),tangent(.5) 12.200207789538469 44.48024735892966
fluxclock_N24_seed704_hbr_hodge.npz N 24 mean+/-4 heuristic SE [(np.float64(-7.786072786728069e-05), np.float64(0.0), np.float64(0.00041646006974232726)), (np.float64(-2.04673045603719e-05), np.float64(0.0), np.float64(7.282236287622622e-05)), (np.float64(2.2942592964232805e-07), np.float64(0.0), np.float64(3.5830639829679677e-06)), (np.float64(-6.792818533262665e-07), np.float64(0.0), np.float64(1.04700675492246e-06)), (np.float64(6.327155550249998e-07), np.float64(0.0), np.float64(1.3976950327817402e-06)), (np.float64(1.686535615922408e-08), np.float64(0.0), np.float64(5.559421428804752e-07)), (np.float64(-4.569268344659208e-07), np.float64(0.0), np.float64(4.858636204255761e-07)), (np.float64(-1.2977871237940652e-07), np.float64(0.0), np.float64(2.652788148928295e-07)), (np.float64(5.161580976911207e-07), np.float64(0.0), np.float64(1.2538647384776433e-06)), (np.float64(4.062779885531904e-07), np.float64(0.0), np.float64(2.0645193436264248e-06)), (np.float64(-3.700033155442692e-07), np.float64(0.0), np.float64(2.2026623301718876e-06)), (np.float64(-3.0261554710141905e-07), np.float64(0.0), np.float64(3.432617773612171e-06))]
moment outer relaxation bins 1000 (0.0, np.float64(0.26230929943042325), [(0.0, np.float64(-1e-09), 0.0, np.float64(-1e-09), 0), (-0.2623092984304232, np.float64(-0.26230929943042325), 0.0, np.float64(-0.23028104418702725), 1)]) None
moment outer relaxation bins 4000 (0.0, np.float64(0.2582769847004157), [(0.0, np.float64(-1e-09), 0.0, np.float64(-1e-09), 0), (-0.25827698370041574, np.float64(-0.2582769847004157), 0.0, np.float64(-0.2252456894128931), 1)]) None
simple cutoff bound 0.8609352013358937 omega 3.0684499671707286 discrete susceptibility sample 0.9998033722240204
analytic tangent majorant BKM <= 0.25694655090561264 checks tangent(e^-2),tangent(.5) 10.95130572415713 39.85650491979698

```

## Real-time witnesses
```text
all thirteen cyclic sign moments exact equality [1.0, 1.35e-05, 1.885e-10, 2.7135e-15, 4.01635e-20, 6.09876e-25, 9.482551e-30, 1.50715701e-34, 2.445155401e-39, 4.043960151975e-44, 6.8101689088225e-49, 1.166563666918408e-53, 4.061445075888395e-58]
even support t 0.1 plus/minus 0.4328147141701907 -0.4328147141701907
even support t 0.5 plus/minus 0.7814965179779552 -0.7814965179779552
even support t 1.0 plus/minus 0.22815032214792827 -0.22815032214792827
even support t 3.0 plus/minus -0.5371404511998106 0.5371404511998106
even support t 17.0 plus/minus 0.014564843722707894 -0.014564843722707894
even support t 100.0 plus/minus 0.41880348251541355 -0.41880348251541355
first t=0,1,2 sign expectation [1.0, 0.8463925902780775, 0.43281471417019074] range sampled -0.979296095100762 1.0
odd support t 0.1 plus/minus 0.43281471423633094 -0.43281471423633094
odd support t 0.5 plus/minus 0.781496518368515 -0.781496518368515
odd support t 1.0 plus/minus 0.22815032260279575 -0.22815032260279575
odd support t 3.0 plus/minus -0.5371404511176576 0.5371404511176576
odd support t 17.0 plus/minus 0.022043310629566232 -0.022043310629566232
odd support t 100.0 plus/minus 0.16365142165214464 -0.16365142165214464
first t=0,1,2 sign expectation [1.0, 0.8463925903011958, 0.4328147142363309] range sampled -0.9792960946724193 1.0
same exact Euclidean clock, real-time witness max separation 1.4990649127650415 t 42.400000000000006 0.7431414720839582 -0.7559234406810833
Exact moment counterexamples; actual native transfer spectral measure not reconstructed.

```
