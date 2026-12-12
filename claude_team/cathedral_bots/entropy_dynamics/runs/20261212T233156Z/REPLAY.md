# Reproduce T1/T2 20261212T233156Z

Public NOV7 checked SHA256 `5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd` at repository path `research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py`, save as nov7.py. Prior immutable [223507Z REPLAY](https://github.com/con123-gif/URT-Enhanced-v2.0/blob/4942f757e25db1c1ac787a0a318b1f2dc5933ade/claude_team/cathedral_bots/entropy_dynamics/runs/20261212T223507Z/REPLAY.md) includes entropy_high_seam_223507.py, entropy_high_shape_sampler.cpp, entropy_high_seam_integrate.py, entropy_high_seam_shape_ratio.py, entropy_high_seam_portal.py and full prerequisite chart and shape regeneration. [184120Z REPLAY](https://github.com/con123-gif/URT-Enhanced-v2.0/blob/cb9d217170d404c46723e8cef62434b387e4a5a2/claude_team/cathedral_bots/entropy_dynamics/runs/20261212T184120Z/REPLAY.md) has entropy_compact_trace.py, entropy_dec_neutral_spectrum.py, entropy_periodic_shape_driver.py, entropy_spatial_torus_rank.py, entropy_periodic_joint_soft.py, entropy_screw_graph_shapes.py, entropy_screw_shape_bridge.py. [203524Z REPLAY](https://github.com/con123-gif/URT-Enhanced-v2.0/blob/799e8c955d4c09060855313920d2e12c374c1bee/claude_team/cathedral_bots/entropy_dynamics/runs/20261212T203524Z/REPLAY.md) has entropy_split_replica_graph.py, and [213936Z REPLAY](https://github.com/con123-gif/URT-Enhanced-v2.0/blob/5dc366693b55f2666beb3dc31ac17d93ccfd899f/claude_team/cathedral_bots/entropy_dynamics/runs/20261212T213936Z/REPLAY.md) previous topology/collision statements. Copy named source blocks before running. Shape normalizer summary uses frozen **previous simulated density** values for comparison only, never measured targets. Pure tent arrays and shape density can be reproduced by prior 223507Z commands; no private source bytes. Python3.12.16 NumPy2.3.5 SciPy1.17.0 SymPy, C++17. Random seeds, library compiler differences and host timings stated.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
# Regenerate entropy_high_223507_{swap,swap0}/sparse.npz and three
# chain_N.txt files from prior immutable REPLAY; previous eta check there.
python -u entropy_high_folded_233156.py nov7.py entropy_high_223507_swap 2 233161 10
python -u entropy_high_folded_233156.py nov7.py entropy_high_223507_swap 96 233162 10
python -u entropy_high_folded_233156.py nov7.py entropy_high_223507_swap0 96 233163 16
python -u entropy_high_root_strata_233156.py nov7.py entropy_high_223507_swap0 233164 6 12
python -u entropy_high_portal_integrated_233156.py nov7.py entropy_high_223507_swap 233166 16 10
python -u entropy_high_portal_integrated_233156.py nov7.py entropy_high_223507_swap0 233167 16 16
python -u entropy_high_metric_233156.py nov7.py entropy_high_223507_swap 233168 12 10
python -u entropy_high_metric_233156.py nov7.py entropy_high_223507_swap0 233169 12 16
python -u entropy_high_hx_partition_233156.py nov7.py entropy_high_223507_swap 233170 16 10
python -u entropy_high_hx_partition_233156.py nov7.py entropy_high_223507_swap0 233171 48 16
python -u entropy_high_portal_gauge_233156.py nov7.py entropy_high_223507_swap0 233172 16 16
python -u entropy_high_common_winding_233156.py nov7.py
python -u entropy_high_winding_exact_233156.py
python -u entropy_high_metric_folded_233156.py nov7.py entropy_high_223507_swap0 233173 8 16
python -u entropy_high_portal_gauge_233156.py nov7.py entropy_high_223507_swap 233174 12 10
python -u entropy_high_summary_233156.py
```
All above executed, initial pilot warning due to empty split diagnostics and noisy uncentered portal estimate explicitly scoped in REPORT. Production completed.

## entropy_high_folded_233156.py

```python
#!/usr/bin/env python3
"""All native Gaussian modes on the same 96-cell split graph. Fast exact
block cyclic determinant for positive masses, stable null Schur pivot.
Independent angular radial quadrature with full compact domain and folding."""
from entropy_high_seam_integrate import *
from scipy.linalg import solve_triangular

class Fast:
    def __init__(self,m):
        self.m=m; self.L=int(m['L']);self.n=int(m['V']);assert self.n==4*self.L
        self.groups=groups(); self.src=m['src']; self.dst=m['dst'];self.w=m['weights'];self.h=int(m['h']);self.base,self.cof=base_log(m)
        L=self.L;s=self.src;t=self.dst;self.xs=s%L;self.xt=t%L;self.us=s//L;self.ut=t//L
        self.same=self.xs==self.xt;self.loops=s==t;self.forw=self.xt==(self.xs+1)%L;self.back=self.xs==(self.xt+1)%L
        assert np.all(self.same|self.forw|self.back);assert np.count_nonzero(self.same|self.forw|self.back)==len(s)
        self.diag=np.zeros((L,4,4));np.add.at(self.diag,(self.xs,self.us,self.us),self.w);np.add.at(self.diag,(self.xt,self.ut,self.ut),self.w)
        self.eye=np.eye(4);self.lam=np.r_[self.groups[0][2],self.groups[1][2]];self.mul=np.r_[self.groups[0][3],self.groups[1][3]];self.n1=len(self.groups[0][2]);self.qs=np.r_[np.ones(self.n1,int),np.full(len(self.groups[1][2]),2)]
        self.e,self.U=eigh(m['G']);self.invroot=self.U/np.sqrt(self.e);self.pref=self.h/2*np.log(pi)+np.log(2)-gammaln(self.h/2)-.5*np.log(self.e).sum()-self.h*np.log(2*pi)
    def blocks(self,a,q):
        v=-self.w*np.exp(-1j*q*a);D=self.diag.astype(complex);F=np.zeros_like(D)
        k=self.same;np.add.at(D,(self.xs[k],self.us[k],self.ut[k]),v[k]);np.add.at(D,(self.xt[k],self.ut[k],self.us[k]),v[k].conj())
        k=self.forw;np.add.at(F,(self.xs[k],self.us[k],self.ut[k]),v[k]);k=self.back;np.add.at(F,(self.xt[k],self.ut[k],self.us[k]),v[k].conj())
        return D,F
    @staticmethod
    def cyclic(D,F):
        # D[:,i] diagonal; F[:,i] block (i,i+1), wrap included.
        # Eliminate all odd layers simultaneously. No approximation.
        z=np.zeros(D.shape[0]);herm=lambda x:x.conj().swapaxes(-1,-2)
        while D.shape[1]%2==0 and D.shape[1]>=6:
            A=D[:,1::2];L=F[:,::2];R=F[:,1::2];sg,ld=np.linalg.slogdet(A);assert np.max(abs(sg-1))<1e-8;z+=ld.sum(axis=1)
            invL=np.linalg.solve(A,herm(L));invR=np.linalg.solve(A,R)
            D=D[:,::2]-L@invL-np.roll(herm(R)@invR,1,axis=1);F=-(L@invR)
        n=D.shape[1];M=np.zeros((len(D),4*n,4*n),complex)
        for j in range(n):
            M[:,4*j:4*j+4,4*j:4*j+4]=D[:,j];i=(j+1)%n
            M[:,4*j:4*j+4,4*i:4*i+4]+=F[:,j];M[:,4*i:4*i+4,4*j:4*j+4]+=herm(F[:,j])
        sg,ld=np.linalg.slogdet(M);assert np.max(abs(sg-1))<1e-8;return z+ld
    def logweight(self,a):
        Ds,Fs=zip(*(self.blocks(a,q) for q in (1,2)));D=np.asarray(Ds)[self.qs-1]+self.lam[:,None,None,None]*self.eye;F=np.asarray(Fs)[self.qs-1]
        l=-self.mul@self.cyclic(D,F);s=[]
        for q,c,_,_ in self.groups:
            _,ld,p=logdet(self.m,a,q);l-=c*ld;s.append(p)
        return float(l-self.base),s
    def check(self):
        rg=np.random.default_rng(233160);t=time.monotonic();A=[self.m['H']@(self.invroot@rg.normal(size=self.h))*r/np.sqrt(self.h) for r in (1e-5,.01,.1,1.,3.)]
        ref=[action(self.m,a)[0]-self.base for a in A];t0=time.monotonic();vals=[self.logweight(a)[0] for a in A];t1=time.monotonic();print('fast determinant check',str(self.m['mode']),'ref',ref,'new',vals,'max abs error',max(abs(np.array(ref)-vals)),'seconds old/new',t0-t,t1-t0,flush=True);assert max(abs(np.array(ref)-vals))<1e-7
        # Fold identity q2 exactly invariant, q1 is not.
        b=rg.integers(0,2,size=self.h);a=A[2];p=self.m['H']@(pi*b);Q1=matrix(self.m,a,2)[1];Q2=matrix(self.m,a+p,2)[1];print('fold q2 invariance max',(abs(Q1-Q2)).max(),flush=True)
    def ray(self,u,wshape=None,order=10,fold=False):
        m=self.m;h=self.h;p=h-98;x=self.invroot@u;a=m['H']@x;rmax=(pi/2 if fold else pi)/max(abs(x));R,W=nodes(rmax,p,order,True);l0=[];l1=[]
        if wshape is not None:
            zz,beta,tx=shape_center(m,wshape);v0=d*zz;square=np.sum(m['sw']*2*np.sin(d*(m['F']@wshape)/2)**2)
        else:beta=0.;v0=None;square=0.
        for r in R:
            l0.append(self.logweight(r*a)[0]+98*np.log(r))
            if v0 is not None:l1.append(self.logweight(r*a+v0)[0]+98*np.log(r)-square)
        lw=W+np.array(l0);v=logsumexp(lw);rr=np.exp(lw-v);wangle=np.sqrt(np.mean(x*x))*R
        return v,(logsumexp(W+l1) if v0 is not None else np.nan),float(rr@R),float(rr@wangle),rmax,beta

def run(root,n,seed,order=10):
    f=Fast(load(root));f.check();A=shape_data(root);rng=np.random.default_rng(seed);res=[];ud=[];si=[];t=time.monotonic()
    # Independent angle and shapes, paired width and zero reference.
    for j in range(n):
        u=rng.normal(size=f.h);u/=np.linalg.norm(u);ix=(j%len(A),rng.integers(A.shape[1]));v=f.ray(u,A[ix][3:],order);res.append(v);ud.append(u);si.append(ix)
        if j%8==0:print('new compact ray',str(f.m['mode']),j,v,'elapsed',time.monotonic()-t,flush=True)
    X=np.array(res);D=X[:,:2];w=logsumexp(D,axis=0)-np.log(n);ess=np.exp(2*logsumexp(D,axis=0)-logsumexp(2*D,axis=0));print('new full-cube paired integral',str(f.m['mode']),'N',n,'order',order,'log J0,Jd',w+f.pref,'log width ratio',w[1]-w[0],'ESS',ess,'splits',[(logsumexp(D[i::4],axis=0)-np.log(len(D[i::4]))+f.pref).tolist() for i in range(4)],'angular ranges',D.min(0),D.max(0),flush=True)
    np.savez(Path(root)/f'full_233156_{seed}.npz',res=X,dirs=np.array(ud),shapes=np.array(si),pref=f.pref,logJ=w+f.pref)

if __name__=='__main__':run(sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]))
```

## entropy_high_root_strata_233156.py

```python
#!/usr/bin/env python3
"""Exact fold of compact toron cube into charge-two root sectors.
Root-aware numerical quadrature; importance strata are not model priors.
Discrete support is exhaustive mathematically, sampled estimate is not
a certified global tail bound. All mass and spectator factors retained."""
from entropy_high_folded_233156 import *

def encode(g):
    # First four globals and the relative global phase bit are unchanged.
    # Convert seam bits from wall coordinates to cumulative phases.
    b=g.copy();L=(len(g)-4 if len(g)==100 else (len(g)-3)//2)
    assert L==96
    b[4:4+L-1]=np.bitwise_xor.accumulate(g[4:4+L-1]);j=4+L-1
    if len(g)>100:b[j:]=np.bitwise_xor.accumulate(g[j:])
    return b

def folded(f,b,u,order=12,wshape=None):
    h=f.h;x=f.invroot@u;a=f.m['H']@x;offset=f.m['H']@(pi*b)
    singular=98 if not b.any() else 4
    R,W=nodes(pi/(2*max(abs(x))),h-singular,order,True)
    l0=[];l1=[]
    if wshape is not None:
        z,be,_=shape_center(f.m,wshape);v=d*z;square=np.sum(f.m['sw']*2*np.sin(d*(f.m['F']@wshape)/2)**2)
    else:be=0.;v=None;square=0.
    for r in R:
        val,s=f.logweight(offset+r*a);l0.append(val+singular*np.log(r))
        if v is not None:l1.append(f.logweight(offset+r*a+v)[0]+singular*np.log(r)-square)
    lw=np.array(l0)+W;jn=logsumexp(lw);wx=np.exp(lw-jn);out=[jn+f.pref,logsumexp(np.array(l1)+W)+f.pref if v is not None else np.nan,wx@R,be]
    return np.array(out)

def run(root,seed,nd,order):
    f=Fast(load(root));h=f.h;A=shape_data(root);rng=np.random.default_rng(seed);u=[];sh=[]
    for k in range(nd):
        z=rng.normal(size=h);u.append(z/np.linalg.norm(z));sh.append(A[k%len(A),rng.integers(A.shape[1]),3:])
    # Fold exact partition: first 4 hx0,hx1,hy,hz parity bits and final
    # sheet-global f1 bit. Test all 32 zero-wall sectors with paired angles.
    gi=[0,1,2,3,99];data=[];labels=[];nsmall=nd
    for n in range(32):
        g=np.zeros(h,int);g[gi]=[(n>>k)&1 for k in range(5)];b=encode(g)
        # Every root retained in zerowall stratum, all 32 get at least one.
        # For 4 hx combinations with transverse/global zero, nd directions
        # and finite widths; all others 1 direction (outlier diagnostics).
        count=nd if n<4 else 1
        X=np.array([folded(f,b,u[k],order,sh[k] if n<4 else None) for k in range(count)])
        logv=logsumexp(X,axis=0)-np.log(count) # first 2 only meaningful
        data.append(logv[:2]);labels.append(n)
        print('fold zerowall root',str(f.m['mode']),n,'phase bits',int(b.sum()),'dirs',count,'logJ0/Jd',logv[:2].tolist(),'mean radius',X[:,2].mean(),'range logJ0',[X[:,0].min(),X[:,0].max()],flush=True)
    D=np.array(data);base=D[0,0];print('zero-wall stratum log sum excluding joint',logsumexp(D[1:,0]),'relative to joint',logsumexp(D[1:,0])-base,'four hx log normalized finite ratio',(logsumexp(D[:4,1])-logsumexp(D[:4,0])),flush=True)
    # Wall-count strata: conditional uniform sampling from exact binomial
    # multiplicities, with global bits uniform. 0 wall treated above.
    wi=np.array([i for i in range(h) if i not in gi]);counts=sorted(set([1,2,4,8,16,32,len(wi)//2,len(wi)]));rows=[]
    # One clear root from each of the single-wall end cases and random
    # roots for broader strata. These are stress tests, not exhaustive
    # upper bounds. Exact log multiplicity for uniform root in stratum.
    for c in counts:
        X=[]
        for k in range(4):
            g=np.zeros(h,int);g[gi]=rng.integers(0,2,size=5) if k>=2 else 0;g[rng.choice(wi,c,replace=False)]=1;b=encode(g);v=folded(f,b,u[k%nd],order);X.append([v[0],int(b.sum()),int(g[gi].sum())])
        X=np.array(X);mult=5*np.log(2)+gammaln(len(wi)+1)-gammaln(c+1)-gammaln(len(wi)-c+1)
        # First two g=0 are targeted diagnostics; last two uniform.
        est=logsumexp(X[2:,0])-np.log(2)+mult;rows.append([c,mult,est,est-base]);print('wall stratum',str(f.m['mode']),c,'log multiplicity',mult,'targeted+uniform roots',X.tolist(),'uniform sample stratum log estimate',est,'relative joint',est-base,flush=True)
    np.savez(Path(root)/f'folded_233156_{seed}.npz',zero=D,labels=labels,walls=rows)
    print('wall count sum diagnostic partial strata only',counts,'relative log sum',logsumexp(np.array(rows)[:,3]),flush=True)

if __name__=='__main__':run(sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]))
```

## entropy_high_portal_integrated_233156.py

```python
#!/usr/bin/env python3
"""Integrate literal g=1 active correction INSIDE full free toron/shape
integral via exact Gaussian transport from flat interacting reference.
No change of model, no g inferred. Independent flat chains and held-out
toron directions; MC not interval-certified.
"""
from entropy_high_folded_233156 import *
from entropy_high_seam_portal import Active,sample

def logmean(a):return logsumexp(a)-np.log(len(a))

class Transport:
    def __init__(self,m,seed):
        self.m=m;self.flat=Active(m,np.zeros(len(m['weights'])));self.ev,self.U=eigh(self.flat.Q.toarray());self.ev=np.maximum(self.ev,0.)
        self.ref=[]
        for s in (seed,seed+1):
            X,W=sample(self.flat,s,480)
            Y=np.einsum('ij,sjk->sik',self.U.conj().T,X)*np.sqrt(self.ev[:,None]+la)
            white=np.einsum('ij,sjk->sik',self.U,Y)
            self.ref.append((white,W));print('flat reference active chain',s,'W mean/std',W.mean(),W.std(),flush=True)
    def corr(self,a,rng,k=12):
        b=Active(self.m,a);e,V=eigh(b.Q.toarray());e=np.maximum(e,0.);Ls=[]
        for Y,W in self.ref:
            ii=rng.choice(len(Y),k,replace=False);Z=np.einsum('ij,sjk->sik',V.conj().T,Y[ii])/np.sqrt(e[:,None]+la)
            zz=np.einsum('ij,sjk->sik',V,Z);delta=W[ii]-np.array([b.fromz(x) for x in zz]);Ls.append(delta)
        return np.array(Ls)

def toron_samples(f,u,shape,order,rng,nr=2):
    h=f.h;x=f.invroot@u;a=f.m['H']@x;rr,ww=nodes(pi/max(abs(x)),h-98,order,True)
    zz,be,_=shape_center(f.m,shape);offset=d*zz;square=np.sum(f.m['sw']*2*np.sin(d*(f.m['F']@shape)/2)**2)
    out=[]
    for off,sq in ((0.*offset,0.),(offset,square)):
        ld=np.array([f.logweight(r*a+off)[0]+98*np.log(r)-sq for r in rr]);lw=ld+ww;v=logsumexp(lw)
        # Draw radial quadrature nodes exactly from normalized discrete
        # quadrature weights. One uniform stream per actual reference.
        i=rng.choice(len(rr),size=nr,p=np.exp(lw-v));out.append((v,rr[i],[(r*a+off) for r in rr[i]]))
    return out,be

def run(root,seed,n,order):
    f=Fast(load(root));A=shape_data(root);rng=np.random.default_rng(seed);tr=Transport(f.m,seed+100);Y=[];t=time.monotonic()
    for j in range(n):
        u=rng.normal(size=f.h);u/=np.linalg.norm(u);shape=A[j%len(A),rng.integers(A.shape[1]),3:];D,beta=toron_samples(f,u,shape,order,rng)
        rec=[];rr=[]
        for v,radii,angles in D:
            l=np.stack([tr.corr(a,rng) for a in angles]);lc=logsumexp(l,axis=(0,2))-np.log(l.shape[0]*l.shape[2]);rec.append([v,*lc]);rr.append(radii.tolist())
        Y.append(rec);print('inside-integral active bridge',str(f.m['mode']),j,'beta',beta,'radii',rr,'logJangular and active log correction chain1/2',rec,'elapsed',time.monotonic()-t,flush=True)
    Y=np.array(Y);w=Y[:,:,0];L0=logsumexp(w,axis=0)-np.log(n);L1=logsumexp(w[:,:,None]+Y[:,:,1:],axis=0)-np.log(n)
    print('conditional g1 integrated log ratios to g0 same flat reference',str(f.m['mode']),'N',n,'logJ0',L0+f.pref,'corrections chain1/2',L1-L0[:,None],'g0 log width ratio',L0[1]-L0[0],'g1 log width ratios',L1[1]-L1[0],flush=True)
    for i in range(2):
        w0=w[i::2];y0=Y[i::2,:,1:];print('angular split',i,'logJ0',logsumexp(w0,axis=0)-np.log(len(w0))+f.pref,'g1 corrections',logsumexp(w0[:,:,None]+y0,axis=0)-logsumexp(w0,axis=0)[:,None],flush=True)
    np.savez(Path(root)/f'g1integral_233156_{seed}.npz',Y=Y,pref=f.pref)

if __name__=='__main__':run(sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]))
```

## entropy_high_metric_233156.py

```python
#!/usr/bin/env python3
"""Shared compact gauge/coordinate-state metric stress diagnostic.
External isotropic axial weight k=a^-2-1/4 from L2; time t=1/8 fixed.
Use fixed canonical measure and hold tent width + pure gauge measure fixed.
Computes log-w0 derivative, NOT physical metric stress incl. gauge.
"""
from entropy_high_folded_233156 import *

def metric(m,l):
    z=dict(m);L=int(m['L']);V=2*L;E=11*V;i=np.arange(len(m['weights']));ax=(i>=2*E)|((i%11)<3)
    z['weights']=m['weights'].copy();z['weights'][ax]*=(np.exp(-2*l)-.25)/.75
    D=m['D'];z['Q0']=(D@diags(z['weights'])@D.T).tocsc()
    # Same coordinate chart G kept as integration map, not replaced by
    # candidate metric-dependent saddle geometry. Exact Haar fixed.
    return z

def logJ(f,old,u,wshape,order):
    m=old.m;h=old.h;xx=old.invroot@u;a=m['H']@xx;R,W=nodes(pi/max(abs(xx)),h-98,order,True);zz,beta,_=shape_center(m,wshape);sq=np.sum(m['sw']*2*np.sin(d*(m['F']@wshape)/2)**2);Y=[]
    for offset,square in ((0.*zz,0.),(d*zz,sq)):
        Y.append(logsumexp(W+np.array([f.logweight(r*a+offset)[0]+98*np.log(r)-square for r in R]))+old.pref)
    return Y

def run(root,seed,n,order):
    m=load(root);f=Fast(m);ep=.001;fs=[Fast(metric(m,l)) for l in (-ep,0.,ep)];rng=np.random.default_rng(seed);A=shape_data(root);Y=[]
    print('metric flat normalizer log derivatives',str(m['mode']),(fs[2].base-fs[0].base)/(2*ep),'finite second',(fs[2].base+fs[0].base-2*fs[1].base)/ep**2,flush=True)
    # Exact trace derivative at a single angle, cross-check FD for each
    # grouped mass and null, retaining q1+q2 (no portal here).
    u=rng.normal(size=f.h);u/=np.linalg.norm(u);a=m['H']@(f.invroot@u)*.1
    i=np.arange(len(m['weights']));E=22*int(m['L']);ax=(i>=2*E)|((i%11)<3);dw=m['weights']*(-2/.75)*ax
    exact=0.
    for q,c,lam,mul in groups():
        B,Q=matrix(m,a,q);qp=(B.conj().T@diags(dw)@B).toarray();ev,U=eigh(Q.toarray());r=np.real(np.diag(U.conj().T@qp@U));exact-=c*np.sum(r/ev);exact-=mul@np.sum(r[None,:]/(ev[None,:]+lam[:,None]),axis=1)
    cand=(fs[2].logweight(a)[0]+fs[2].base-fs[0].logweight(a)[0]-fs[0].base)/(2*ep)
    print('metric full determinant trace vs central FD',exact,cand,'difference',cand-exact,flush=True)
    for j in range(n):
        u=rng.normal(size=f.h);u/=np.linalg.norm(u);shape=A[j%len(A),rng.integers(A.shape[1]),3:];row=np.array([logJ(z,f,u,shape,order) for z in fs]);Y.append(row)
        print('metric ray',str(m['mode']),j,'logJ0,Jd',row.tolist(),'score',((row[2]-row[0])/(2*ep)).tolist(),flush=True)
    Y=np.array(Y);L=logsumexp(Y,axis=0)-np.log(n);der=(L[2]-L[0])/(2*ep);print('metric integrated logJ0,Jd',str(m['mode']),L.tolist(),'dlogJ0,Jd/dloga',der.tolist(),'width stress response',der[1]-der[0],flush=True)
    np.savez(Path(root)/f'metric_233156_{seed}.npz',Y=Y,logJ=L,der=der)

if __name__=='__main__':run(sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]))
```

## entropy_high_hx_partition_233156.py

```python
#!/usr/bin/env python3
"""Exact four-sector partition folding only two x holonomies. Remaining
seam and transverse torons retain full compact cube. Paired quadrature
isolates important common-pi root without discarding other torons."""
from entropy_high_folded_233156 import *

def evalray(f,b,u,shape,order,wide=True):
    h=f.h;m=f.m;x=f.invroot@u;a=m['H']@x;p0=np.zeros(h);p0[:2]=pi*np.array(b);off=m['H']@p0
    rmax=pi/max(abs(x)) if wide else min(pi/(2*max(abs(x[:2]))),pi/max(abs(x[2:])))
    sing=98 if b==(0,0) else 4;R,W=nodes(rmax,h-sing,order,True);zz,be,_=shape_center(m,shape);sq=np.sum(m['sw']*2*np.sin(d*(m['F']@shape)/2)**2)
    vv=[];rr=[]
    for offset,square in ((off,0.),(off+d*zz,sq)):
        l=np.array([f.logweight(offset+r*a)[0]+sing*np.log(r)-square for r in R]);v=logsumexp(l+W);vv.append(v+f.pref);rr.append(np.exp(l+W-v)@R)
    return vv,rr

def run(root,seed,n,order):
    f=Fast(load(root));A=shape_data(root);rng=np.random.default_rng(seed);D=[];t=time.monotonic()
    for j in range(n):
        u=rng.normal(size=f.h);u/=np.linalg.norm(u);shape=A[j%len(A),rng.integers(A.shape[1]),3:];Y=[]
        for b in ((0,0),(1,1),(1,0),(0,1)):
            # All four sectors contribute; for individual-x sectors use
            # every fourth direction, exact estimator normalized by count.
            if b in ((1,0),(0,1)) and j%4:Y.append([np.nan]*2);continue
            val,rr=evalray(f,b,u,shape,order,False);Y.append(val)
        D.append(Y);print('partitioned hx paired',str(f.m['mode']),j,Y,'elapsed',time.monotonic()-t,flush=True)
    D=np.array(D);N=np.sum(np.isfinite(D),axis=0);Z=logsumexp(np.where(np.isfinite(D),D,-np.inf),axis=0)-np.log(N);Q=logsumexp(Z,axis=0)
    print('hx partition total',str(f.m['mode']),'counts',N.tolist(),'sector logJ0,Jd',Z.tolist(),'total logJ0,Jd',Q.tolist(),'common pi mass fractions',np.exp(Z[1]-Q).tolist(),'width log ratio',Q[1]-Q[0],flush=True)
    for i in range(4):
        B=D[i::4,:2];print('paired split joint/common pi',i,(logsumexp(B,axis=0)-np.log(len(B))).tolist(),flush=True)
    np.savez(Path(root)/f'hxpartition_233156_{seed}.npz',D=D,Z=Z,Q=Q)

if __name__=='__main__':run(sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]))
```

## entropy_high_portal_gauge_233156.py

```python
#!/usr/bin/env python3
"""Gauge-centred exact active transport and paired finite-width correction.
Uses same random quantiles and same interacting reference field samples in
the flat/finite-width pair. Tests common-pi sector separately for h195."""
from entropy_high_portal_integrated_233156 import *

class GaugeTransport(Transport):
    def __init__(self,m,seed):
        super().__init__(m,seed);self.dmat=m['D'];self.weights=m['weights'];self.lu=splu(m['Q0'][1:,1:].tocsc())
    def center(self,a):
        ph=np.r_[0.,-self.lu.solve((self.dmat@(self.weights*a))[1:])];b=a+self.dmat.T@ph
        assert max(abs(self.dmat@(self.weights*b)))<1e-8;return b,ph
    def corr_pair(self,aa,ii,check=False):
        D=[];norms=[]
        for a in aa:
            c,ph=self.center(a);b=Active(self.m,c);e,V=eigh(b.Q.toarray());e=np.maximum(e,0.);norms.append(float(np.sqrt(c@(self.weights*c))))
            if check:
                raw=Active(self.m,a);x=np.random.default_rng(339).normal(size=(raw.n,len(la)))+1j*np.random.default_rng(340).normal(size=(raw.n,len(la)));z=x/raw.scale
                assert abs(raw.fromz(z)-b.fromz(np.exp(1j*ph)[:,None]*z))<1e-8
                assert abs(raw.pot(x)[0]-b.pot(np.exp(1j*ph)[:,None]*x)[0])<1e-7
            ll=[]
            for j,(Y,W) in enumerate(self.ref):
                ids=ii[j];Z=np.einsum('ij,sjk->sik',V.conj().T,Y[ids])/np.sqrt(e[:,None]+la);zz=np.einsum('ij,sjk->sik',V,Z);ll.append(W[ids]-np.array([b.fromz(x) for x in zz]))
            D.append(ll)
        return np.array(D),norms

def pair(f,u,shape,order,rng,b):
    h=f.h;m=f.m;x=f.invroot@u;a=m['H']@x;rb=np.zeros(h);rb[:2]=pi*np.array(b);off=m['H']@rb
    rmax=min(pi/(2*max(abs(x[:2]))),pi/max(abs(x[2:])));sing=98 if b==(0,0) else 4;R,W=nodes(rmax,h-sing,order,True)
    zz,be,_=shape_center(m,shape);sq=np.sum(m['sw']*2*np.sin(d*(m['F']@shape)/2)**2);q=rng.random(2);D=[]
    for offset,square in ((off,0.),(off+d*zz,sq)):
        lw=W+np.array([f.logweight(offset+r*a)[0]+sing*np.log(r)-square for r in R]);z=logsumexp(lw);cdf=np.cumsum(np.exp(lw-z));cdf[-1]=1.;rr=R[np.searchsorted(cdf,q)];D.append((z,[offset+r*a for r in rr],rr.tolist()))
    return D,be

def run(root,seed,n,order):
    f=Fast(load(root));A=shape_data(root);rng=np.random.default_rng(seed);tr=GaugeTransport(f.m,seed+100);Y=[];t=time.monotonic()
    bs=[(0,0)] if f.h==100 else [(0,0),(1,1)]
    for j in range(n):
        u=rng.normal(size=f.h);u/=np.linalg.norm(u);shape=A[j%len(A),rng.integers(A.shape[1]),3:];y=[]
        for b in bs:
            D,be=pair(f,u,shape,order,rng,b);nd=[];nn=[]
            for r in range(2):
                ids=[rng.choice(len(z),12,replace=False) for z,_ in tr.ref];v,norm=tr.corr_pair([D[0][1][r],D[1][1][r]],ids,check=(j==0 and r==0));nd.append(v);nn.append(norm)
            M=np.array(nd);lc=logsumexp(M,axis=(0,3))-np.log(M.shape[0]*M.shape[3]);row=np.c_[[D[0][0],D[1][0]],lc];y.append(row)
            print('gauge paired active',str(f.m['mode']),j,b,'radii',[v[2] for v in D],'projected norms',nn,'logJ and active corrections',row.tolist(),'delta logweights std across reps',np.std(M[:,1]-M[:,0]),'wall time',time.monotonic()-t,flush=True)
        Y.append(y)
    Y=np.array(Y);w=Y[:,:,:,0];l0=logsumexp(w,axis=0)-np.log(n);l1=logsumexp(w[:,:,:,None]+Y[:,:,:,1:],axis=0)-np.log(n)
    print('gauge paired sector free logJ',str(f.m['mode']),l0+f.pref,'active log corrections',l1-l0[:,:,None],'g0 width',l0[:,1]-l0[:,0],'g1 width',l1[:,1]-l1[:,0],flush=True)
    L0=logsumexp(l0,axis=0);L1=logsumexp(l1,axis=0);print('gauge paired joint plus common pi combined log corrections',str(f.m['mode']),L1-L0[:,None],'g0 width',L0[1]-L0[0],'g1 widths',L1[1]-L1[0],flush=True)
    np.savez(Path(root)/f'gaugeportal_233156_{seed}.npz',Y=Y,pref=f.pref)

if __name__=='__main__':run(sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]))
```

## entropy_high_common_winding_233156.py

```python
#!/usr/bin/env python3
"""Common x holonomy at zero other torons, native thin checker. Derive
period-two Bloch fibre and actual long-wave stiffness; compare exactly
to finite-ring determinant and winding response as L grows."""
from entropy_high_folded_233156 import *

def bloch(m,k):
    # Bloch period is 2 original cells. Map x0,x1, four slab/rep lanes.
    L=int(m['L']);src=m['src'];dst=m['dst'];w=m['weights'];xs=src%L;xt=dst%L;us=src//L;ut=dst//L;M=np.zeros((8,8),complex)
    ids=np.flatnonzero(xs<2)
    for j in ids:
        x,y=xs[j],xt[j];i=4*x+us[j];dx=(y-x+L//2)%L-L//2;yy=x+dx;vf=4*(yy%2)+ut[j];n=yy//2
        z=np.zeros(8,complex);z[i]-=1;z[vf]+=np.exp(1j*k*n);M+=w[j]*np.outer(z.conj(),z)
    return M

def run():
    for L in (8,16,32,64,96,128):
        m=make(L,'swap');f=Fast(m);u=np.zeros(f.h);u[:2]=1.;kap=u@m['G']@u;assert abs(kap*L-4)<1e-8
        B=bloch(m,0);e0=eigh(B,eigvals_only=True);assert abs(e0[0])<1e-12
        kh=.0001;eff=eigh(bloch(m,kh),eigvals_only=True)[0]/kh**2;ev0=np.concatenate([eigh(bloch(m,2*pi*j/(L//2)),eigvals_only=True) for j in range(L//2)])
        assert np.max(abs(np.sort(ev0)-eigh(m['Q0'].toarray(),eigvals_only=True)))<1e-10
        vals=[]
        for x in (.1,pi/2,pi):
            a=m['H']@(u*x);Q,ld,ss=logdet(m,a,1);direct=np.exp(ld-f.cof);ring=kap*(2-2*np.cos(x));ev=np.concatenate([eigh(bloch(m,(2*pi*j+x)/(L//2)),eigvals_only=True) for j in range(L//2)]);err=np.max(abs(np.sort(ev)-eigh(Q.toarray(),eigvals_only=True)));assert err<1e-9
            vals.append([x,direct,ring,direct/ring,float(ev.min()),err]);
        print('common winding exact Bloch',L,'fibre at zero',e0.tolist(),'curvature in cell-angle k',eff,'G common*L',kap*L,'[theta, det/cofactor, sine prediction, ratio, lambda_min, spectrum error]',vals,flush=True)

if __name__=='__main__':run()
```

## entropy_high_winding_exact_233156.py

```python
#!/usr/bin/env python3
"""Exact Laurent polynomial of the native 8x8 period-two Bloch fibre.
Resultant yields the entire finite-L common winding determinant."""
import sympy as sp
from entropy_high_seam_223507 import make
import numpy as np

def main():
    L=8;m=make(L,'swap');v=sp.symbols('v');M=sp.zeros(8);src=m['src'];dst=m['dst'];w=m['weights'];xs=src%L;xt=dst%L;us=src//L;ut=dst//L
    for j in np.flatnonzero(xs<2):
        x,y=int(xs[j]),int(xt[j]);i=4*x+int(us[j]);dx=(y-x+L//2)%L-L//2;yy=x+dx;f=4*(yy%2)+int(ut[j]);n=yy//2;c=sp.Rational(float(w[j]));
        M[i,i]+=c;M[f,f]+=c;M[i,f]-=c*v**n;M[f,i]-=c*v**(-n)
    det=sp.factor(M.det(method='domain-ge'));print('exact Bloch zero mass determinant',det,flush=True)
    p=sp.factor(det/(2-v-1/v));print('exact gapped factor',p, 'value at unity',p.subs(v,1),flush=True)
    # Full ring product on roots v^m=e^{i theta}. For the null factor
    # product(2-v-v^-1)=2-2cos(theta). All other factors can be
    # evaluated via algebraic resultant or paired roots.
    num,den=sp.fraction(p);print('factorization numerator',sp.factor_list(num),'denominator',den,flush=True)
    print('exact F(0) eigenvalues',M.subs(v,1).charpoly().as_expr().factor(),flush=True)
    # Integer twice-physical dx per edge, using staggered x-t/2 coframe.
    # Divergence-free with 8*w integer, so no floating harmonic projection.
    dx=(xt-xs+L//2)%L-L//2;twodx=2*dx+(us%2)-(ut%2);w8=np.rint(8*w).astype(int)
    assert not np.any(m['D']@(w8*twodx));assert int(w8@(twodx*twodx))==128*L
    print('exact common axial harmonic norm sq 4/L from integer weighted dx, divergence zero',int(w8@(twodx*twodx)),flush=True)
    for f,n in sp.factor_list(num)[1]:
        if sp.degree(f,v)>0:print('gapped factor roots',f,'multiplicity',n,'roots',sp.nroots(f,maxsteps=100),flush=True)
    r1=sp.Rational(1,81);r2=(974-sp.sqrt(974**2-4*87**2))/(2*87);x=sp.symbols('x',real=True);p0=p.subs(v,1)
    pr=p0*((1-r1*v)*(1-r1/v))*((1-r2*v)*(1-r2/v))/((1-r1)**2*(1-r2)**2)
    assert sp.simplify(sp.expand(p-pr))==0
    for L in (8,16,32,96):
        m=L//2;theta=sp.pi
        corr=sp.prod((1-2*r**m*sp.cos(theta)+r**(2*m))/(1-r**m)**2 for r in (r1,r2))
        print('exact common-pi finite-ring correction',L,'factor minus one',sp.N(corr-1,16),'det/cofactor',sp.N(sp.Rational(16,L)*corr,17),flush=True)

if __name__=='__main__':main()
```

## entropy_high_metric_folded_233156.py

```python
#!/usr/bin/env python3
"""Same compact-state metric derivative, now explicitly including
dominant common pi sector and comparing it to joint sector. All other
sectors excluded from this two-sector diagnostic, not certified zero."""
from entropy_high_metric_233156 import *

def calc(f,old,u,shape,b,order):
    m=old.m;h=old.h;x=old.invroot@u;a=m['H']@x;g=np.zeros(h);g[:2]=pi*np.array(b);off=m['H']@g;rmax=min(pi/(2*max(abs(x[:2]))),pi/max(abs(x[2:])));sing=98 if b==(0,0) else 4;R,W=nodes(rmax,h-sing,order,True)
    zz,be,_=shape_center(m,shape);sq=np.sum(m['sw']*2*np.sin(d*(m['F']@shape)/2)**2)
    return [logsumexp(W+np.array([f.logweight(off+v+r*a)[0]+sing*np.log(r)-s for r in R]))+old.pref for v,s in [(0.*zz,0.),(d*zz,sq)]]

def run(root,seed,n,order):
    m=load(root);f=Fast(m);ep=.001;fs=[Fast(metric(m,x)) for x in (-ep,ep)];A=shape_data(root);rng=np.random.default_rng(seed);Y=[]
    for j in range(n):
        u=rng.normal(size=f.h);u/=np.linalg.norm(u);shape=A[j%len(A),rng.integers(A.shape[1]),3:];z=np.array([[calc(a,f,u,shape,b,order) for b in ((0,0),(1,1))] for a in fs]);Y.append(z);print('two-sector metric',j,z.tolist(),'score',((z[1]-z[0])/(2*ep)).tolist(),flush=True)
    Y=np.array(Y);I=logsumexp(Y,axis=0)-np.log(n);D=(I[1]-I[0])/(2*ep);J=logsumexp(I,axis=1);print('metric two-sector integrated',str(m['mode']),'logJ',I.tolist(),'deriv',D.tolist(),'combined derivative',((J[1]-J[0])/(2*ep)).tolist(),flush=True);np.savez(Path(root)/f'metricfold_233156_{seed}.npz',Y=Y,I=I,D=D,J=J)

if __name__=='__main__':run(sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]))
```

## entropy_high_summary_233156.py

```python
#!/usr/bin/env python3
"""Combine current toron integral estimators with prior primitive shape
density replay; no new physical constants, no target or normalization fit."""
import numpy as np
from scipy.special import logsumexp

def main():
    a='entropy_high_223507_swap/';b='entropy_high_223507_swap0/'
    A=np.load(a+'full_233156_233162.npz');B=np.load(b+'full_233156_233163.npz');d=.0005609749687209334;eta=np.array([.06734390352164626,.06298407960079651,.06515991159523842]);J=A['logJ'];K=B['logJ'];print('full J',J,K,'logw0',np.log(d/(2*np.pi*eta[:,None]))+K-J,'finite d correction',(K[1]-K[0])-(J[1]-J[0]))
    for z in (A,B):
        v=z['res'][:,:2];F=np.exp(v-v.max(0));print('relative MC SEM naive',F.std(0,ddof=1)/np.sqrt(len(v))/F.mean(0),'width paired',np.std(np.exp(v[:,1]-v[:,0]),ddof=1)/np.sqrt(len(v)))
    print('metric relative score at d0 and d',np.load(b+'metric_233156_233169.npz')['der']-np.load(a+'metric_233156_233168.npz')['der'])
    C=np.load(a+'hxpartition_233156_233170.npz');D=np.load(b+'hxpartition_233156_233171.npz');print('four-sector logw0',np.log(d/(2*np.pi*eta[:,None]))+D['Q']-C['Q'],'finite width shift',(D['Q'][1]-D['Q'][0])-(C['Q'][1]-C['Q'][0]));print('partition log diff full vs folded',D['Q']-K);print('common pi fraction',np.exp(D['Z'][1]-D['Q']))

if __name__=='__main__':main()
```

