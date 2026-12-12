# Executable replay — 20261212T163818Z

Save each fenced Python code under the displayed filename, all in one directory. Obtain public original nov7.py from research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py with SHA256 5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd. Run each of the first six scripts with `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u <script> nov7.py`. No measured inputs. The remaining three are required helper files/prefixes (not new independent run). Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0. OUTPUT.md contains exact executed stdout/stderr. See REPORT.md for conditional scope and independent-review requirements.

## entropy_dec_neutral_spectrum.py

```python
#!/usr/bin/env python3
"""T1: neutral one-cell DEC transfer at pinned toron; full geometric
source, all spectators. Compact finite-width neutral negative form
test. This is J1's explicit DEC extension, not native physical time.
"""
from entropy_compact_trace import *
from scipy.integrate import quad
from scipy.special import iv as bessel_iv, roots_legendre
from scipy.stats import qmc
from scipy.special import ndtri, gammaln
from itertools import product

ks=3/4;kt=1/8;d=.0005609749687209334
bits=np.array(list(product((0,1),repeat=3)),int)
edges=[(i,j,int(np.argmax(bits[j]-bits[i]))) for i in range(8) for j in range(8)
       if (bits[j]-bits[i]).sum()==1 and np.all(bits[j]>=bits[i])]
assert len(edges)==12
DE=np.zeros((12,8));axis=[]
for k,(i,j,c) in enumerate(edges):DE[k,i]=-1;DE[k,j]=1;axis.append(c)
axis=np.array(axis);tree=[]
for j in range(1,8):
    i=next(i for i in range(3) if bits[j,i])
    par=np.where(np.all(bits==bits[j]-np.eye(3,dtype=int)[i],axis=1))[0][0]
    tree.append((par,j,i,edges.index((par,j,i))))
rt=[edges.index((0,np.where(np.all(bits==e,axis=1))[0][0],i)) for i,e in enumerate(np.eye(3,dtype=int))]
assert len(set(rt))==3
rs=np.array([e[-1] for e in tree])
nonbot=np.setdiff1d(np.arange(12),rs);nontop=np.setdiff1d(np.arange(12),rt)
assert len(nonbot)+len(nontop)==14
def tent_sample(x):return np.where(x<.5,np.sqrt(2*x)-1,1-np.sqrt(2*(1-x)))
def radial(b,m,R0):
    # R_m(b)=int r dr int r' dr' I_m(b r r') with cut R0.
    # Positive terms; for our b<=1, R0<=2, 36 terms suffice numerically.
    k=np.arange(36);ell=2*k+m
    pref=np.exp(-gammaln(k+1)-gammaln(k+m+1)-2*np.log(ell+2))
    return R0**4*np.sum(pref[None,:]*(b[:,None]*R0**2/2)**ell,axis=1)

def form_sample(a0,seed,pow2=17):
    # Draw a in chart |a-a0|_inf<d and 10 independent tent residuals.
    # Integrate remaining 14 tent factors exactly by importance weights.
    rng=qmc.Sobol(13,scramble=True,seed=seed);x=rng.random_base2(pow2)
    a=a0+d*(2*x[:,:3]-1);r=tent_sample(x[:,3:]);u=np.zeros((len(x),8))
    for k,(i,j,c,l) in enumerate(tree):u[:,j]=u[:,i]+a[:,c]+d*r[:,k]
    du=u@DE.T;ap=du[:,rt]-d*r[:,7:]
    rb=(du-a[:,axis])/d;rp=(du-ap[:,axis])/d
    assert np.max(abs(rb[:,rs]-r[:,:7]))<1e-10 and np.max(abs(rp[:,rt]-r[:,7:]))<1e-10
    w=np.prod(np.maximum(0,1-abs(rb[:,nonbot])),axis=1)*np.prod(np.maximum(0,1-abs(rp[:,nontop])),axis=1)
    w*=np.max(abs(ap-a0),axis=1)<d
    good=w>0;w=w[good];u=u[good]
    S1=np.exp(1j*u).sum(1);S2=np.exp(2j*u).sum(1)
    phase=(S1**2*S2.conj()).real/np.maximum(abs(S1)**2*abs(S2),1e-100)
    b1=kt*abs(S1);b2=kt*abs(S2)
    print('finite tent chart',a0.tolist(),'seed',seed,'nonzero nodes',good.sum(),'reference weight mean',w.sum()/len(x),
          'phase min/max',phase.min(),phase.max(),flush=True)
    if abs(a0[0]-2*pi/3)<1e-8:assert phase.max()<-.9
    else:assert phase.min()>.9
    # Full 190 charge-one, 64 charge-two coordinates, boundary
    # multiplier cancelled by compact-supported test; unchanged norm.
    for rad in (.5,1.,2.):
        l1=radial(b1,0,rad);l2=radial(b2,0,rad);lw=190*np.log(l1)+64*np.log(l2)
        w0=w*np.exp(lw-lw.max());z=w0.sum()
        ratio=radial(b1,2,rad)/l1*radial(b2,1,rad)/l2*phase
        print('  radius',rad,'neutral harmonic quadratic form ratio',np.dot(w0,ratio)/z,
              'node ratio min/max',ratio.min(),ratio.max(),'ESS weight only',z*z/np.dot(w0,w0),flush=True)

def blocks():
    kv,ev=eigh(KN[np.ix_(iv,iv)]);V0=Fz@ev
    a=[];b=[];i=0
    while i<len(kv):
        j=i+1
        while j<len(kv) and abs(kv[j]-kv[i])<1e-9:j+=1
        M0=V0[:,i:j]@V0[:,i:j].T
        if np.linalg.norm(M0)>1e-8:a.append(kv[i]);b.append(M0)
        i=j
    a=np.array(a);b=np.array(b);Gram=np.einsum('sfg,ifg,jfg->sij',np.array([P3,P5]),b,b)
    assert Gram.min()>-1e-10 and np.max(abs(b.sum(0)-Fz@Fz.T))<1e-10
    return a,b,np.maximum(Gram,0.)
lev,BB,Gram=blocks()
def toron(a,charge):
    v=4*ks*np.sum(np.sin(charge*a/2)**2)
    # remove common gauge phase; exact static u_s=s.a
    b=8*kt*np.prod(np.cos(charge*a/2))
    return v,b
def frequencies(a,lam,q,dec=True):
    v,b=toron(a,q)
    W=lam+v
    if dec:
        A=8*kt+W/2
        e=np.arccosh(A/abs(b));w=np.sqrt(A*A-b*b)
        return e,w,np.sign(b)
    return np.sqrt(W),np.sqrt(W),1.
def neutral_trace(es,qs,n):
    t=np.exp(-n*es);om=-np.expm1(-n*es);acc=4*t/om**2
    v=.5*np.dot(acc,qs**2)
    # scale the narrow peak; charge-2 seam included, quadrature comparison.
    ep=[0.,min(pi,1/np.sqrt(max(v,1e-10)))]
    while ep[-1]<pi:ep.append(min(pi,2*ep[-1]))
    def fn(x):
        f=np.exp(-np.log1p(acc*np.sin(qs*x/2)**2).sum())
        z=t*np.exp(1j*qs*x);occ=z/(1-z)
        return np.r_[f,f*(2*np.dot(es,occ.real))]
    from scipy.integrate import quad_vec
    val=sum((quad_vec(fn,lo,hi,epsabs=2e-13,epsrel=1e-11)[0] for lo,hi in zip(ep[:-1],ep[1:])),start=np.zeros(2))/pi
    logZ=-2*np.log(om).sum()+np.log(val[0]);energy=val[1]/val[0]
    return val[0],logZ,energy,logZ+n*energy

def spectral(a,mode,dec=True):
    # J1 uses full D^2+C; actual NOV7 geom_energy omitted exact edge
    # stiffness. Keep both full traces separate, source vertex same.
    Kgeom=KH if mode=='J1' else KN
    lz=np.maximum(np.linalg.eigvalsh(Kgeom),0.);ly=np.maximum(np.linalg.eigvalsh(H),0.)
    e_z,w_z,sg1=frequencies(a,lz,1,dec);e_y,w_y,sg2=frequencies(a,ly,2,dec)
    ea,wa,_=frequencies(a,lev,1,dec);eb,wb,_=frequencies(a,np.array([18.,16.]),2,dec)
    eps=ea[None,:,None]+ea[None,None,:]+eb[:,None,None]
    # For A=Im(y†h), proper complex Wick, E A²=sum Gram/(w_i w_j w_s).
    W=Gram/(wb[:,None,None]*wa[None,:,None]*wa[None,None,:])
    Var=W.sum();m=sg1**2*sg2
    print('pinned toron',a.tolist(),mode,'DEC' if dec else 'canonical',
          'signs',sg1,sg2,'min e',min(e_z),min(e_y),'source variance',Var,
          'ground source norm by hidden',W.sum((1,2)).tolist(),
          'mean gap',np.sum(W*eps)/Var,'gap2',np.sum(W*eps**2)/Var,flush=True)
    print('  Euclidean C(l)/C0',[(l,float(np.sum(W*np.exp(-l*eps))/Var*m**l)) for l in (0,1,2,3,4)],flush=True)
    print('  positive |T| or canonical real-time C(t)/C0',[(t,float(np.sum(W*np.cos(t*eps))/Var)) for t in (.125,.25,.5,1.,2.,4.)],flush=True)
    es=np.r_[e_z,e_y];qs=np.r_[np.ones(len(e_z)),2*np.ones(len(e_y))]
    for n in (2,4,8,24):
        print('  neutral vacuum-sub trace n,P0,logZ,E,S',n,*neutral_trace(es,qs,n),flush=True)
    return (ea,wa,eb,wb,m,Var,eps,W)

def crossing(a,dec,seed,pow2=16):
    # Full source active geometry, conditional free ground two-time
    # Gaussian. Integrate history exactly via sign of a bivariate Gaussian.
    kv,ev=eigh(KN[np.ix_(iv,iv)]);M=Fz@ev;take=np.linalg.norm(M,axis=0)>1e-9
    kv=kv[take];M=M[:,take]
    ea,wa,sg1=frequencies(a,kv,1,dec);eb,wb,sg2=frequencies(a,np.array([18.,16.]),2,dec)
    P=np.column_stack([eigh(P3)[1][:,-4:],eigh(P5)[1][:,-4:]])
    assert np.max(abs(P@P.T-Ph))<1e-10
    r=len(kv);sq=qmc.Sobol(4*r,scramble=True,seed=seed)
    G=ndtri(sq.random_base2(pow2)).reshape(-1,4,r)
    z0=(G[:,0]+1j*G[:,1])/np.sqrt(2*wa)
    innov=(G[:,2]+1j*G[:,3])/np.sqrt(2*wa)
    h0=(z0@M.T)**2@P
    vy=np.repeat(1/wb,4)
    v0=np.sum(abs(h0)**2*vy,axis=1)
    for lag in (1,2,3):
        corrz=sg1**lag*np.exp(-lag*ea);corry=sg2**lag*np.repeat(np.exp(-lag*eb),4)
        z1=z0*corrz+innov*np.sqrt(1-corrz**2);h1=(z1@M.T)**2@P
        v1=np.sum(abs(h1)**2*vy,axis=1)
        cov=np.sum((h0.conj()*h1).real*vy*corry,axis=1)
        rr=np.clip(cov/np.sqrt(v0*v1),-1.,1.)
        p=np.mean(np.arccos(rr)/pi)
        # independent Wick estimate should match spectral prediction.
        print('  equilibrium sign crossing',a.tolist(),'DEC',dec,'seed',seed,'lag',lag,
              'Pcross',p,'rate/slab',p/lag,'conditional range',rr.min(),rr.max(),
              'sample mean A²',v0.mean()/2,'sample normalized lag corr',cov.mean()/v0.mean(),flush=True)

if __name__=='__main__':
    # Exact nonpositivity certificate using elementary rational bounds.
    # |delta S1| <=24 d <.024, |delta S2| <=48 d <.048.
    er=.024*(8+.024)*(4+.048)+16*.048
    phase_upper=(-64+er)/((4+.024)**2*(4+.048))
    assert phase_upper<-.9
    bmin=(4-.048)*kt;bmax=(4+.048)*kt
    lo2=4*(bmin/2)**2/(2*16*np.exp(bmax));lo1=4*(bmin/2)/(9*np.exp(bmax))
    print('analytic phase upper',phase_upper,'r=1 negative form ratio upper',-.9*lo2*lo1,flush=True)
    for a0 in (np.array([2*pi/3,0.,0.]),np.array([pi/3,0.,0.])):
        for seed in (171,172):form_sample(a0,seed)
        for dec in (True,False):
            for mode in ('J1','NOV7'):spectral(a0,mode,dec)
            for seed in (213,214):crossing(a0,dec,seed)
    print('T1 fixed-toron and full compact neutral form checks complete',flush=True)

```

## entropy_dec_literal_transfer.py

```python
#!/usr/bin/env python3
"""Finite-g literal coordinate transfer vs literal canonical Hamiltonian
on the SAME restricted native active dipole + both history polarizations.
Local one-cell Gauss equality imposed before diagonalization. Gram method
controls free-Mehler tail analytically; radial quadrature error empirical.
"""
from entropy_dec_neutral_spectrum import *
from scipy.special import roots_laguerre, eval_genlaguerre, ive
from scipy import sparse
from scipy.linalg import eigh
from math import factorial

seed=np.zeros(50);geo=g['tetrahedron'];start=np.where(iv==geo['offset'])[0][0]
seed[start:start+geo['V']]=geo['points'][:,0]/np.linalg.norm(geo['points'][:,0])
kv,ev=eigh(KN[np.ix_(iv,iv)]);lam=lev[1];Q0=ev[:,abs(kv-lam)<1e-8]
v=Q0@(Q0.T@seed);v/=np.linalg.norm(v)
cs=np.array([np.linalg.norm(P@(Fz@v)**2) for P in (P3,P5)])
C2=cs@cs;assert min(cs)>0.
print('one-cell native restriction lambda',lam,'portal coefficients',cs.tolist(),'C2',C2,flush=True)
q=np.array([1,-1,2,-2,2,-2]);cost=abs(q)
def states(C):
    result=[]
    def rec(i,rem,charge,pre):
        if i==5:
            n=charge//2
            if n>=0 and 2*n<=rem and 2*n==charge:result.append(pre+[n])
            return
        for n in range(rem//cost[i]+1):rec(i+1,rem-n*cost[i],charge+n*q[i],pre+[n])
    rec(0,C,0,[]);b=np.array(result,int);b=b[np.argsort(b@cost,kind='stable')]
    assert np.all(b@q==0);return b

def gram(b,ww,g0,nrad):
    """G=<phi_i,M² phi_j>; G_A via angular integration by parts,
    G_A2 via second derivative. G_Q is exact symmetrized charge action.
    oscillator angular convention m=n+−n−.
    """
    x,w=roots_laguerre(nrad)
    r=[np.sqrt(x/w0) for w0 in ww]
    f=[];m=b[:,::2]-b[:,1::2];h=np.minimum(b[:,::2],b[:,1::2])
    for k in range(3):
        big=h[:,k]+abs(m[:,k]);lo=h[:,k];ab=abs(m[:,k])
        V=np.array([(-1.)**l*np.sqrt(float(factorial(l))/float(factorial(z)))*x**(a/2)*eval_genlaguerre(l,a,x)
                    for l,z,a in zip(lo,big,ab)]).T
        f.append(V)
    F=(f[0][:,None,None,:]*f[1][None,:,None,:]*f[2][None,None,:,:]).reshape(nrad**3,-1)
    # normalized radial Gaussian measure is exp(-x)dx.
    r0=r[0][:,None,None];r3=r[1][None,:,None];r5=r[2][None,None,:]
    u=g0*cs[0]*r0*r0*r3;v=g0*cs[1]*r0*r0*r5
    base=(w[:,None,None]*w[None,:,None]*w[None,None,:])*np.exp(u+v-g0*g0*C2*r0**4/4)
    base=base.reshape(-1)
    M=m[:,1:];keys=sorted(set(map(tuple,M)));inds=[np.flatnonzero(np.all(M==key,axis=1)) for key in keys]
    Dmax=np.max(abs(M[:,None,:]-M[None,:,:]))
    Iu=[ive(k,u) for k in range(Dmax+2)];Iv=[ive(k,v) for k in range(Dmax+2)]
    G=np.zeros((len(b),len(b)));GR=np.zeros_like(G)
    for i,ii in enumerate(inds):
        for j,jj in enumerate(inds[:i+1]):
            k,l=np.abs(np.array(keys[i])-keys[j]);a=Iu[k];c=Iv[l]
            W=base*(a*c).reshape(-1)
            X=F[:,ii].T@(W[:,None]*F[:,jj])
            # Re(y†h) multiplied by M² (cosine Fourier moment).
            Xr=F[:,ii].T@((base*(cs[0]*r0*r0*r3*.5*(Iu[abs(k-1)]+Iu[k+1])*c+
                                  cs[1]*r0*r0*r5*.5*a*(Iv[abs(l-1)]+Iv[l+1])).reshape(-1))[:,None]*F[:,jj])
            G[np.ix_(ii,jj)]=X;GR[np.ix_(ii,jj)]=Xr
            if i!=j:G[np.ix_(jj,ii)]=X.T;GR[np.ix_(jj,ii)]=Xr.T
    assert np.max(abs(G-G.T))<1e-11
    mt=M.sum(1);dm=mt[None,:]-mt[:,None]
    GQ=(mt[None,:]+mt[:,None])*G
    if g0==0:return G,GQ,None,None
    GA=-1j*dm*G/g0
    GA2=-dm*dm*G/g0**2+GR/g0
    return G,GQ,GA,GA2

def tail_bound(C,es,ww):
    # T=Σ signed e^-E_n |Mphi_n><Mphi_n| with M²<=exp(|y|²).
    # Sum absolute tail ≤ exp[-(1-f)Ecut] Tr(M² e^-f H0abs).
    ecut=(C+1)*min(np.repeat(es,2)/cost)
    results=[]
    for f in np.linspace(.05,.95,181):
        t=np.exp(-f*es)
        xy=ww[1:]*(1-t[1:])/(1+t[1:])
        if np.min(xy)<=1:continue
        logZ=-2*np.log1p(-t).sum()-np.log1p(-1/xy).sum()
        results.append((np.exp(-(1-f)*ecut+logZ),f))
    return min(results),ecut

def calculate_dec(a,C,g0,nrad):
    b=states(C)
    e0,w0,s0=frequencies(a,np.array([lam]),1,True)
    eh,wh,sh=frequencies(a,np.array([18.,16.]),2,True)
    es=np.r_[e0,eh];ww=np.r_[w0,wh]
    D=np.exp(-b@np.repeat(es,2))*sh**(b[:,2:].sum(1))*s0**(b[:,:2].sum(1))
    G,GQ,GA,GA2=gram(b,ww,g0,nrad)
    if g0==0:assert np.max(abs(G-np.eye(len(b))))<1e-9
    eg,U=eigh(G);assert min(eg)>0.
    S=(U*np.sqrt(eg))@U.T;IS=(U/np.sqrt(eg))@U.T
    T=(S*D)@S;val,V=eigh(T);j=np.argsort(-abs(val));val=val[j];V=V[:,j]
    assert val[0]>0 and np.max(abs(V.T@V-np.eye(len(b))))<1e-9
    tt,ecut=tail_bound(C,es,ww)
    print('DEC literal',a.tolist(),'g,C,nrad,dim',g0,C,nrad,len(b),
          'free e',es.tolist(),'width',ww.tolist(),'G min/max',eg[[0,-1]].tolist(),
          'relative T eigenvalues first10',(val[:10]/val[0]).tolist(),
          'leading eigenvalue (free normalization)',val[0],'absolute Mehler tail upper',tt,'Ecut',ecut,flush=True)
    # magnitude of omitted eigenvalues bounded by sum abs tail, and
    # finite-rank eigenvalue errors ≤ tail. Quadrature not interval.
    keep=abs(val)>1e-13*val[0];en=-np.log(abs(val[keep]/val[0]));sig=np.sign(val[keep]);R=IS@V[:,keep]
    QQ=R.T@GQ@R;qg=QQ[:,0];qg[0]=0
    wt=en**2*qg**2
    Qvar=np.sum(qg*qg)
    if g0:
        Ar=R.conj().T@GA@R;a2=Ar[:,0].conj()*Ar[:,0];fullA2=(R[:,0]@GA2@R[:,0]).real
        assert min(a2.real)>-1e-12 and fullA2>=a2.sum().real-1e-7
        print('  torque coordinate ground var projected/full',a2.sum().real,fullA2,'positive-root current var',wt.sum(),
              'Q_history variance projected',Qvar,'ground source signed Euclidean',[(i,float(np.dot(a2.real,(sig*np.exp(-en))**i)/a2.sum().real)) for i in (1,2,3)],
              'real-time root current',[(t,float(np.dot(wt,np.cos(t*en))/max(wt.sum(),1e-300))) for t in (.125,.5,1.,2.)],flush=True)
        # Linear release of prepared ground by infinitesimal unitary charge
        # rotation. J= i[Habs,Qy]; impulse rotates ground, releases exchange.
        print('  impulse first-order charge response +/- opposite',[(t,float(2*np.dot(qg*qg,np.sin(t*en)))) for t in (.125,.5,1.,2.)],flush=True)
    for n in (2,4,8):
        p=np.exp(-n*en);z=p.sum();E=p@en/z
        print('  positive two-step trace n',n,'logZ',np.log(z),'E',E,'S',np.log(z)+n*E,
              'negative-eigen sign weight',p[sig<0].sum()/z,flush=True)
    return val[:min(12,len(val))],val[0]

def matrix(b,terms):
    tab={tuple(v):i for i,v in enumerate(b)};ii=[];jj=[];vv=[]
    for j,v0 in enumerate(b):
        for coef,ops in terms:
            v=v0.copy();c=coef
            for i,sg in ops:
                if sg<0:
                    if v[i]==0:c=0.;break
                    c*=np.sqrt(v[i]);v[i]-=1
                else:c*=np.sqrt(v[i]+1);v[i]+=1
            if c and tuple(v) in tab:ii.append(tab[tuple(v)]);jj.append(j);vv.append(c)
    return sparse.coo_matrix((vv,(ii,jj)),shape=(len(b),len(b))).toarray()
def canonical(a,C,g0):
    b=states(C);oz=frequencies(a,np.array([lam]),1,False)[0][0]
    oy=frequencies(a,np.array([18.,16.]),2,False)[0]
    e=np.r_[oz,oy]
    z=[(0,-1),(1,1)];zd=[(0,1),(1,-1)]
    terms3=[]
    for k in range(2):
        y=[(2+2*k,-1),(3+2*k,1)];yd=[(2+2*k,1),(3+2*k,-1)]
        c=-cs[k]/(2*oz*np.sqrt(oy[k]))
        terms3 += [(c,ops) for ops in product(z,z,yd)]+[(c,ops) for ops in product(y,zd,zd)]
    term4=[(C2/(4*oz*oz),ops) for ops in product(z,z,zd,zd)]
    A=matrix(b,terms3);B=matrix(b,term4)
    HH=np.diag(b@np.repeat(e,2)+e.sum())+g0*A+g0*g0*B
    assert np.max(abs(HH-HH.T))<1e-12
    en,U=eigh(HH);Qy=b[:,2:]@q[2:]
    Q=U.T@(Qy[:,None]*U);en0=en.copy();en=en-en[0]
    mass=en**2*Q[:,0]**2
    print('CANONICAL literal',a.tolist(),'g,C',g0,C,'dim',len(b),'omega',e.tolist(),'vacuum shift',en0[0]-e.sum(),
          'gaps first10',en[:10].tolist(),'ground charge var',np.sum(Q[1:,0]**2),
          'current var',mass.sum(),'real-time current',[(t,float(np.dot(mass,np.cos(t*en))/max(mass.sum(),1e-300))) for t in (.125,.5,1.,2.)],
          'impulse charge response',[(t,float(2*np.dot(Q[:,0]**2,np.sin(t*en)))) for t in (.125,.5,1.,2.)],flush=True)
    for n in (2,4,8):
        p=np.exp(-n*en);Z=p.sum();E=p@en/Z
        print('  canonical trace n',n,'logZ',np.log(Z),'E',E,'S',np.log(Z)+n*E,flush=True)

if __name__=='__main__':
    for a in (np.array([pi/3,0.,0.]),np.array([2*pi/3,0.,0.])):
        calculate_dec(a,6,0.,12)
        for C in (6,10,14):
            calculate_dec(a,C,1.,16)
            canonical(a,C,1.)
        v1,vac=calculate_dec(a,14,1.,22)
        v2,vac2=calculate_dec(a,14,1.,28)
        print('radial quadrature refinement 22/28 first12 abs residual',np.max(abs(v1-v2)),'vac',abs(vac-vac2),flush=True)
    print('finite-g literal DEC transfer vs canonical completed',flush=True)

```

## entropy_dec_periodic_bridge.py

```python
#!/usr/bin/env python3
"""Full one-cell compact periodic free bridge, 190+64, all modes and
local endpoint Haar. Gauge-only path reference by exact rejection.
Matter determinants weighted afterwards. Numerical IS not certified.
"""
from entropy_dec_neutral_spectrum import *
from scipy.linalg import eigh
from math import ceil
import time

def reference(rg,M):
    # Exact accepted 10-tent reference, translation-invariant in torons.
    out=[];tot=0;acc=0
    while acc<M:
        n=1<<16;tot+=n;r=tent_sample(rg.random((n,10)));u=np.zeros((n,8))
        for k,(i,j,c,l) in enumerate(tree):u[:,j]=u[:,i]+r[:,k]
        du=u@DE.T;step=du[:,rt]-r[:,7:];rb=du;rp=du-step[:,axis]
        w=np.prod(np.maximum(0,1-abs(rb[:,nonbot])),axis=1)*np.prod(np.maximum(0,1-abs(rp[:,nontop])),axis=1)
        keep=rg.random(n)<w;out.append(np.column_stack((step[keep],u[keep])));acc+=keep.sum()
    print('reference draws, accepted',tot,acc,flush=True)
    return np.concatenate(out)[:M]

def bridge(rg,N,M,pool):
    # Last slab draws seven bottom-tree tent residuals, closes torons
    # exactly. Remaining 5 bottom and 12 top constraints accept.
    pp=[];uu=[];acc=0;tot=0
    while acc<M:
        n=1<<15;tot+=n
        path=pool[rg.integers(len(pool),size=(n,N-1))]
        pos=np.concatenate((np.zeros((n,1,3)),np.cumsum(path[:,:,:3],axis=1)),axis=1)
        end=pos[:,-1];r=tent_sample(rg.random((n,7)));u=np.zeros((n,8))
        for k,(i,j,c,l) in enumerate(tree):u[:,j]=u[:,i]+r[:,k]
        du=u@DE.T;w=np.prod(np.maximum(0,1-abs(du[:,nonbot])),axis=1)*np.prod(np.maximum(0,1-abs(du+end[:,axis])),axis=1)
        keep=rg.random(n)<w;pp.append(pos[keep]);uu.append(np.concatenate((path[keep,:,3:],u[keep,None,:]),axis=1));acc+=keep.sum()
        if tot>=2**24 and acc<M:break
    if acc==0:raise RuntimeError('bridge reference produced no samples')
    print('closed bridge draws accepted',N,tot,acc,'requested',M,flush=True)
    return np.concatenate(pp)[:M],np.concatenate(uu)[:M]

def wrap(a):return (a+pi)%(2*pi)-pi
def wc_pdf(x,s): # wrapped Cauchy relative to normalized Haar
    # r=e^-s, robust denominator
    om=-np.expm1(-s);r=np.exp(-s)
    return (-np.expm1(-2*s))/(om**2+4*r*np.sin(x/2)**2)
def wc_draw(rg,s,size):
    return 2*np.arctan(np.tanh(s/2)*np.tan(pi*(rg.random(size)-.5)))
def sample_toron(rg,n,N):
    # Independent proposal mixture on four angular degrees, deliberately
    # includes all charge2 spatial and temporal corners and broad Haar.
    scales=np.array([d,4*d,16*d,.1,10.]);probs=np.array([.35,.30,.20,.1,.05])
    ix=rg.choice(len(scales),size=n,p=probs);zero=rg.random(n)<.8
    center=(rg.integers(0,2,(n,4))*pi);center[zero]=0.
    X=wrap(center+wc_draw(rg,scales[ix,None]*np.array([1.,1.,1.,N]),(n,4)))
    ref=np.zeros(n)
    for w,s in zip(probs,scales):
        ss=s*np.array([1.,1.,1.,N]);p0=wc_pdf(X,ss);p1=wc_pdf(X-pi,ss)
        ref+=w*(.8*np.prod(p0,axis=1)+.2*np.prod((p0+p1)/2,axis=1))
    return X,np.log(ref)

def Qmat(a,u,psi,q):
    N=len(a);v=4*ks*np.sum(np.sin(q*a/2)**2,axis=1)
    B=kt*np.exp(1j*q*u).sum(1);B[-1]*=np.exp(1j*q*psi)
    Q=np.diag(v+16*kt).astype(complex)
    for i in range(N):
        j=(i+1)%N;Q[j,i]-=B[i];Q[i,j]-=B[i].conj()
    return Q

def cov(E,U,l):
    return (U*(2/(E+l)))@U.conj().T

def run(N,M,seed,mode='J1'):
    rg=np.random.default_rng(seed);pool=reference(rg,10000)
    pos,r=bridge(rg,N,M,pool);M=len(pos)
    X,lp=sample_toron(rg,M,N)
    a=wrap(X[:,:3,None].transpose(0,2,1)+d*pos)
    u=np.einsum('nti,si->nts',a,bits)+d*r
    # Holonomy coordinates relative to charge1 aggregate phase.
    psi=wrap(X[:,3]-np.angle(np.exp(1j*u).sum(2)).sum(1))
    Kgeom=KH if mode=='J1' else KN
    l1=np.maximum(np.linalg.eigvalsh(Kgeom),0);l1[l1<1e-10]=0
    l2=np.maximum(np.linalg.eigvalsh(H),0);l2[l2<1e-10]=0
    # Exact conditional proper complex Gaussian source, with all
    # determinant spectators, no golden twist or null deletion.
    lw=np.empty(M);vals=np.empty((M,8));minl=np.inf
    for j in range(M):
        E1,U1=eigh(Qmat(a[j],u[j],psi[j],1));E2,U2=eigh(Qmat(a[j],u[j],psi[j],2))
        assert E1[0]>0 and E2[0]>0
        minl=min(minl,E1[0],E2[0]);lw[j]=-np.log(E1[:,None]+l1).sum()-np.log(E2[:,None]+l2).sum()-lp[j]
        c1=np.array([cov(E1,U1,x) for x in lev]);c2=np.array([cov(E2,U2,x) for x in (18.,16.)])
        # Translation averaging on actual periodic bridge.
        G0=np.einsum('sij,it,jt,st->t',Gram,c1.diagonal(axis1=1,axis2=2),c1.diagonal(axis1=1,axis2=2),c2.diagonal(axis1=1,axis2=2).conj()).real
        cols=[]
        for lag in (1,2):
            idx=np.arange(N);nxt=(idx+lag)%N
            Gt=np.einsum('sij,it,jt,st->t',Gram,c1[:,nxt,idx],c1[:,nxt,idx],c2[:,nxt,idx].conj()).real
            cols.append(Gt.mean())
        vals[j]=[G0.mean(),*cols,4*c2[0].trace().real/N,4*c2[1].trace().real/N,
                 np.mean(np.sum(np.sin(a[j]/2)**2,axis=1)),E1[0],E2[0]]
    w=np.exp(lw-lw.max());ww=w/w.sum();mean=ww@vals
    print('PERIODIC all-mode compact free local Gauss',mode,'N',N,'samples',M,'seed',seed,
          'min Q eigen',minl,'ESS',1/(ww@ww),'max normalized weight',ww.max(),
          'log integral relative reference (constant omitted)',lw.max()+np.log(w.mean()),flush=True)
    print('  A variance',mean[0],'C1/C0',mean[1]/mean[0],'C2/C0',mean[2]/mean[0],
          'P3/P5 coordinate powers',mean[3:5].tolist(),'share',mean[4]/sum(mean[3:5]),
          'toron sin², minQ1/2 means',mean[5:].tolist(),flush=True)
    for z0 in range(4):
        I=np.arange(M)%4==z0;mw=w[I]@vals[I]/w[I].sum()
        print('   split',z0,'C1/C0',mw[1]/mw[0],'C2/C0',mw[2]/mw[0],'toron sin²',mw[5],
              'ESS',w[I].sum()**2/(w[I]@w[I]),flush=True)
    # Path detailed balance/zero entropy production exact from symmetric T,
    # not from finite-sample estimate. Odd one-step correlation here is
    # the dynamic averaged observable, not pinned negative toron sign.
    print('  all modes, periodic path, no physical clock or ground convergence claimed',flush=True)

if __name__=='__main__':
    for N,M in ((4,1024),(6,1024)):
        for seed in (1301,1302):run(N,M,seed,'J1')
    print('free compact periodic bridge diagnostics completed',flush=True)

```

## entropy_dec_native_null_integrability.py

```python
#!/usr/bin/env python3
"""Full actual NOV7 47+2 nulls, rather than repaired D² 2+2.
Parallel temporal edge frustration gives extra determinant confinement.
Numerical replay of analytic determinant comparison and divergence ray.
"""
from entropy_dec_neutral_spectrum import *
from scipy.linalg import eigh
from fractions import Fraction

def matrices(a,u,q,periodic,psi=0.):
    N=len(a);M=len(u);assert M==N if periodic else M==N-1
    v=4*ks*np.sum(np.sin(q*a/2)**2,axis=1)
    B=kt*np.exp(1j*q*u).sum(1);B[-1]*=np.exp(1j*q*psi)
    Q=np.diag(v).astype(complex);P=np.zeros_like(Q);m=v.copy()
    for i in range(M):
        j=(i+1)%N;Q[i,i]+=8*kt;Q[j,j]+=8*kt;Q[j,i]-=B[i];Q[i,j]-=B[i].conj()
        k=8*kt-abs(B[i]);m[i]+=k;m[j]+=k
        # One exact path from selected u_0, dropping periodic last edge.
        if i<N-1:
            w=kt*np.exp(1j*q*u[i,0]);P[i,i]+=kt;P[j,j]+=kt;P[j,i]-=w;P[i,j]-=w.conj()
    # Q≥P (all spatial and other link terms PSD), Q≥diag(m)
    # via each aggregate S_q; average the two inequalities.
    lower=(P+np.diag(m))/2
    return Q,lower,m

def check():
    rg=np.random.default_rng(319);max_bad=0.;minrat=np.inf;min_eig=np.inf
    for N in (3,4,6,10,24):
        for periodic in (False,True):
            for _ in range(30):
                a=rg.uniform(-pi,pi,(N,3));u=rg.uniform(-pi,pi,(N if periodic else N-1,8));psi=rg.uniform(-pi,pi) if periodic else 0.
                for q in (1,2):
                    Q,L,m=matrices(a,u,q,periodic,psi)
                    e=np.linalg.eigvalsh(Q-L);min_eig=min(min_eig,e[0]);assert e[0]>-1e-10
                    bound=(kt/2)**(N-1)*m.sum()/2
                    logQ=np.linalg.slogdet(Q)[1];logL=np.linalg.slogdet(L)[1]
                    rr=np.exp(logQ-np.log(bound));minrat=min(minrat,rr)
                    assert logQ>=logL-1e-10 and logL>=np.log(bound)-1e-10
    print('full actual parallel-edge determinant comparison checks',5*2*30*2,
          'minimum PSD residual eigenvalue',min_eig,'min detQ/tree lower',minrat,flush=True)

def scaling():
    rg=np.random.default_rng(323);N=24
    # Near any gauge-zero with all tent constraints strictly interior.
    a0=rg.normal(size=(N,3));u0=rg.normal(size=(N,8));u0[:,0]=0
    u0+=a0@bits.T;psi0=.7
    d1=sum(np.linalg.eigvalsh(KN)<1e-9);d2=sum(np.linalg.eigvalsh(H)<1e-9)
    hd1=sum(np.linalg.eigvalsh(KH)<1e-9)
    assert (d1,d2,hd1)==(47,2,2)
    print('native and full D² null ranks',d1,d2,hd1,d2,flush=True)
    for periodic in (False,True):
        uu=u0 if periodic else u0[:-1]
        prev=None
        for e in (1e-3,1e-4,1e-5,1e-6,1e-7):
            a=e*a0;u=e*uu;p=e*psi0 if periodic else 0.
            Q1,L1,m1=matrices(a,u,1,periodic,p);Q2,L2,m2=matrices(a,u,2,periodic,p)
            D1=np.linalg.slogdet(Q1)[1];D2=np.linalg.slogdet(Q2)[1]
            ln=-d1*D1-d2*D2;lh=-hd1*D1-d2*D2
            print('near-zero radial',periodic,e,'min eig scale',np.linalg.eigvalsh(Q1)[0]/e**2,np.linalg.eigvalsh(Q2)[0]/e**2,
                  'native log weight',ln,'D² log weight',lh,
                  'observed consecutive power',None if prev is None else ((ln-prev[0])/np.log(10),(lh-prev[1])/np.log(10)),flush=True)
            prev=(ln,lh)
    for N in range(3,25):
        Dopen=10*N-7;Dper=10*N;Dper_actual=Dper+1
        print('N',N,'open lower-bound radial exponent',Dopen-98,'periodic',Dper-98,
              'periodic actual near-zero dimension',Dper_actual,
              'open convergence',Dopen>98,'periodic convergence',Dper>98,
              'open divergence certified',Dopen<=98,'periodic divergence certified',Dper_actual<=98,flush=True)
    print('N24 sufficient even null moments m open/periodic',max(m for m in range(100) if 233>98+2*m),
          max(m for m in range(100) if 240>98+2*m),flush=True)

if __name__=='__main__':
    check();scaling()
    print('literal native compact null determinant comparison complete',flush=True)

```

## entropy_dec_autonomous_detailed_balance.py

```python
#!/usr/bin/env python3
"""Exact reversible free pinned-toron Doob Markov process; no external
gain, two independent initial Gaussian variances and portal phase bias.
Not a real-time physical measurement or a stable-temperature derivation.
"""
from entropy_dec_neutral_spectrum import *
from scipy.linalg import eigh
from scipy.stats import qmc
from scipy.special import ndtri

def experiment(a,lagmax,seed):
    # All 190+64 modes retained; transition in eigenbasis follows
    # normalized Mehler kernel with signed correlation r.
    lk,uk=eigh(KN);lk=np.maximum(lk,0)+0.
    lh,uh=eigh(H);lh=np.maximum(lh,0)
    ez,wz,sz=frequencies(a,lk,1,True);ey,wy,sy=frequencies(a,lh,2,True)
    ek=np.r_[ez,ey];wk=np.r_[wz,wy];r=np.r_[sz*np.exp(-ez),sy*np.exp(-ey)]
    # Work in normalized coordinates with stationary complex variance1.
    # History P3/5 projectors in eigenbasis; exact sizes four each.
    W=np.row_stack([np.zeros((190,8)),uh.T@V]);Z=np.column_stack([F@uk,np.zeros((20,64))])
    # Choose both opposite energy allocations and opposite signed
    # coherent hidden quadrature, initial amplitude one normalized unit.
    # Means and variances are diagnostic initial states, not model gains.
    rg=np.random.default_rng(seed);M=8192
    for label in ('excess P3','excess P5','opposite phase'):
        # Hidden eigenvalue 18 and 16 includes spectator multiplicities;
        # initialize charge-conjugation symmetric sector wide/narrow;
        # coherent odd phase test uses deterministic source dipole seed.
        var=np.ones(254);var[:190]=2 if label=='excess P3' else .5
        var[190:][abs(lh-18)<1e-8]=4 if label=='excess P3' else .25
        var[190:][abs(lh-16)<1e-8]=.25 if label=='excess P3' else 4
        mean=np.zeros(254,complex)
        if label=='opposite phase':mean[190:]=1j*W[190:,0];var[:]=1.
        x=(rg.normal(size=(M,254))+1j*rg.normal(size=(M,254)))*np.sqrt(var/2)+mean
        oldsign=None
        print('initial',label,'toron',a.tolist(),'seed',seed,flush=True)
        lastKL=np.inf
        for n in range(lagmax+1):
            vn=1+(var-1)*r**(2*n);mn=mean*r**n
            kl=np.sum(vn+abs(mn)**2-1-np.log(vn))
            assert kl<=lastKL+1e-10
            # Conditional one-step path entropy production for reversible
            # stationary reference = D(mu_n||pi)-D(mu_{n+1}||pi).
            vn1=1+(var-1)*r**(2*n+2);mn1=mn*r
            nxtKL=np.sum(vn1+abs(mn1)**2-1-np.log(vn1))
            y=(x/np.sqrt(wk))@W
            z=(x/np.sqrt(wk))@Z.T;h=(z*z)@U
            A=np.sum(y.conj()*h,axis=1).imag;sig=A>0
            p3=np.sum(abs(y[:,:4])**2,1).mean();p5=np.sum(abs(y[:,4:])**2,1).mean()
            th3=np.sum(abs(W[:,:4])**2*(vn/wk)[:,None])+np.sum(abs((mn/np.sqrt(wk))@W[:,:4])**2)
            th5=np.sum(abs(W[:,4:])**2*(vn/wk)[:,None])+np.sum(abs((mn/np.sqrt(wk))@W[:,4:])**2)
            print('  tick',n,'relative entropy',kl,'one-step irreversible relaxation entropy',kl-nxtKL,
                  'exact coordinate hidden powers/share',th3,th5,th5/(th3+th5),
                  'sample powers',p3,p5,'mean A',A.mean(),
                  'event',None if oldsign is None else np.mean(sig!=oldsign),flush=True)
            lastKL=kl;oldsign=sig
            if n<lagmax:x=x*r+(rg.normal(size=x.shape)+1j*rg.normal(size=x.shape))*np.sqrt((1-r*r)/2)
    print('stationary reference entropy production exactly 0, despite nonzero ticks',flush=True)

if __name__=='__main__':
    for a in (np.array([pi/3,0.,0.]),np.array([2*pi/3,0.,0.])):
        experiment(a,4,2201)
    print('autonomous reversible Doob replay completed',flush=True)

```

## entropy_dec_mehler_check.py

```python
#!/usr/bin/env python3
"""Independent direct cyclic Gaussian determinant vs Mehler trace,
including all physical charge-one/two fields and temporal Haar."""
from entropy_dec_neutral_spectrum import *
from scipy.integrate import quad
from scipy.special import roots_legendre

def test(a,n,mode):
    lz=np.maximum(np.linalg.eigvalsh(KN if mode=='NOV7' else KH),0.)
    ly=np.maximum(np.linalg.eigvalsh(H),0.)
    lams=[lz,ly];qs=[1,2];es=[];b0=[];v0=[]
    for l,q in zip(lams,qs):
        e,w,sg=frequencies(a,l,q,True);es.append(e)
        v,b=toron(a,q);b0.append(b);v0.append(v)
    E=np.concatenate(es);Q=np.r_[np.ones(len(lz)),2*np.ones(len(ly))]
    P,logZ,U,S=neutral_trace(E,Q,n)
    # In fixed toron root gauge, eliminate phase sum n*(a_i/2)
    # by a shift in temporal Haar. Exact cyclic determinant:
    # Q+lambda diag(lambda+v+16kt), offdiag -B sign.
    # Divide by product of single-mode vacuum eigenvalues, including
    # all Gaussian 2pi factors. Compare unprojected plus neutral.
    def direct(p):
        k=2*pi*np.arange(n)/n
        ll=0.
        for l,q,e,b,v in zip(lams,qs,es,b0,v0):
            D=l[:,None]+v+16*kt-2*b*np.cos(k[None,:]-q*p/n)
            assert np.min(D)>0.
            # per-mode leading partition factor 2pi/(|b| exp(e))
            # (det = (|b|exp(e))^n (1-2t cos ψ+t²)).
            ll+=np.sum(n*(np.log(abs(b))+e)-np.log(D).sum(1))
        return ll
    t=np.exp(-n*E);om=-np.expm1(-n*E);lg=-2*np.log(om).sum()
    for p in (0.,.171,1.7,2.8):
        # Negative mode sign at odd n shifts charge-two factor by pi.
        sg=np.r_[np.ones(len(lz)),np.full(len(ly),np.sign(b0[1])**n)]
        l0=-np.log(1-2*t*sg*np.cos(Q*p)+t*t).sum()
        err=abs(direct(p)-l0);assert err<1e-9
        print('direct determinant character residual',mode,a[0],n,p,err,flush=True)
    if n%2==0:
        mass=quad(lambda p:np.exp(direct(p)-lg),0,pi,epsabs=1e-12,epsrel=1e-11)[0]/pi
        lg2=lg+np.log(mass)
        print('even neutral projected logZ direct/product',lg2,logZ,'residual',abs(lg2-logZ),flush=True)
        assert abs(lg2-logZ)<1e-9

if __name__=='__main__':
    for a in (np.array([pi/3,0.,0.]),np.array([2*pi/3,0.,0.])):
        for n in (3,4,6):
            for mode in ('NOV7','J1'):test(a,n,mode)
    print('all direct Gaussian determinant / Mehler checks passed',flush=True)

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
