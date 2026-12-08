"""Conditional NOV7 collision/finite-reservoir construction. See REPORT.md."""
import sys, subprocess, math
from pathlib import Path
import numpy as np
from scipy.signal import fftconvolve
from scipy.special import kv
from scipy.linalg import eigh
from scipy.integrate import quad

p=Path(sys.argv[1]); raw=p.read_text(); assert subprocess.check_output(['git','hash-object',str(p)],text=True).strip()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
prefix=raw.split('# For any 50-component complex vertex scalar')[0]
prefix='\n'.join(line for line in prefix.splitlines() if not line.startswith(('Delta=','eta=')))
ns={};exec(compile(prefix,str(p),'exec'),ns); assert 'Delta' not in ns
D=ns['D']; K=D@D+ns['Cbridge']; idx=[]
for g in ns['geom'].values():idx.extend(range(g['offset'],g['offset']+g['V']))
R=ns['C']@ns['Plinear']; w,U=np.linalg.eigh(K[np.ix_(idx,idx)]); groups=[]
for i,x in enumerate(w):
    if not groups or abs(x-w[groups[-1][0]])>1e-8: groups.append([i])
    else: groups[-1].append(i)
branches=[]
for g in groups:
    X=R@U[:,g]; H=X@X.T
    if np.trace(H)>1e-10: branches.append((w[g[0]],len(g),H))
l,d,H=zip(*branches); l=np.array(l); d=np.array(d); N=ns['N']; r=ns['r']; th=ns['theta']; k=np.arange(N)
a=np.sqrt(l[:,None]+r*r*(2-2*np.cos(th-2*np.pi*k/N)))
M=np.sqrt(np.array([18,16])[:,None]+r*r*(2-2*np.cos(2*th-2*np.pi*k/N)))
G=np.array([[[np.trace(P@(h*j))/4 for j in H] for h in H] for P in [ns['P3'],ns['P5']]])
assert G.min()>-1e-10; G=np.maximum(G,0)
# Conditional canonical complex fields phi=z/sqrt(2), chi=y/sqrt(2), common unit portal gain.
# Amplitude squared 8 G/N, ordered daughters factor 1/2. No frozen rail input.
Gamma=np.zeros_like(M); channels=np.zeros_like(M,dtype=int)
for s in range(2):
    for j in k:
        for m in k:
            x=a[:,m,None]; y=a[None,:,(j-m)%N]; mass=M[s,j]; mask=(mass>x+y)&(G[s]>1e-12)
            rad=(mass**2-(x+y)**2)*(mass**2-(x-y)**2)
            Gamma[s,j]+=np.sum(G[s][mask]*np.sqrt(rad[mask]))/(4*np.pi*N*mass**3)
            channels[s,j]+=mask.sum()
assert np.all(Gamma>0)
print('Open channels by sector min/max',channels.min(axis=1),channels.max(axis=1))
print('Unit-gain rest width min/max',Gamma.min(axis=1),Gamma.max(axis=1))
# Independent integration of MB forward phase space: integral p^2 dp exp(-E/T) M/E.
for T in [.5,1.,2.]:
    thflux=np.sum(4*Gamma*M*M*T*kv(1,M/T)/(2*np.pi**2),axis=1)
    numerical=np.zeros(2)
    for s in range(2):
        for m,g in zip(M[s],Gamma[s]):
            numerical[s]+=4*g/(2*np.pi**2)*quad(lambda p:p*p*m/np.hypot(p,m)*np.exp(-np.hypot(p,m)/T),0,np.inf,epsabs=1e-11)[0]
    assert np.allclose(thflux,numerical,rtol=1e-8,atol=1e-12)
    print('T',T,'forward=reverse at chemical equilibrium, per unit V and fugacity squared',thflux,'quadrature error',max(abs(thflux-numerical)))
# Exact microcanonical count construction with conditional fast mixing and no total momentum constraint.
# Positive particles only, active vertex modes, free gas energies in native units; volume and Q,E are controls.
masses=[a.ravel(), M[0], M[1]]; deg=[np.repeat(d,N),np.full(N,4),np.full(N,4)]

def solve(E,Q,V,h,verbose=False):
    n=round(E/h); assert abs(n*h-E)<1e-10; grid=np.arange(n+1)*h
    g=[]; loss=[]
    for i,(ms,ds) in enumerate(zip(masses,deg)):
        dens=V/(2*np.pi**2)*ds[:,None]*grid*np.sqrt(np.maximum(grid**2-ms[:,None]**2,0))
        g.append(dens.sum(axis=0))
        if i: loss.append(np.sum(dens*Gamma[i-1,:,None]*ms[:,None]/np.maximum(grid,1e-100),axis=0))
    def conv(x,y): return np.maximum(fftconvolve(x,y)[:n+1]*h,0)
    # Convolutions of single-particle densities; factorials counted separately.
    states=[(Q-2*(i+j),i,j) for i in range(Q//2+1) for j in range(Q//2-i+1)]
    def density(count,weighted=None):
        seq=[]
        for i,c in enumerate(count):
            seq.extend([g[i]]*(c-(weighted==i)))
            if weighted==i: seq.append(loss[i-1])
        x=seq[0]
        for y in seq[1:]: x=conv(x,y)
        # FFT has tiny roundoff below support. Every queried shell is above thresholds.
        return x[-1]/math.prod(math.factorial(c) for c in count)
    omega=np.array([density(c) for c in states]); assert omega.min()>0
    pi=omega/omega.sum(); L=np.zeros((len(states),len(states)))
    for j,c in enumerate(states):
        for s in [1,2]:
            if c[s]==0:continue
            q=list(c); q[0]+=2; q[s]-=1; i=states.index(tuple(q))
            flux=c[s]*density(c,s)  # unnormalized shell conductance, forward decay
            L[i,j]+=flux/omega[j]; L[j,i]+=flux/omega[i]
    L-=np.diag(L.sum(axis=0)); assert np.max(abs(L.sum(axis=0)))<1e-10
    assert np.max(abs(L*pi[None,:]-(L*pi[None,:]).T))<1e-11
    S=L*np.sqrt(pi[None,:]/pi[:,None]); ev,U=eigh(S)
    assert ev[-2]<0 and abs(ev[-1])<1e-10
    gap=-ev[-2]; C=np.array(states,float); mean=pi@C; cov=(C-mean).T@(pi[:,None]*(C-mean)); assert np.max(abs(C@np.array([1,2,2])-Q))==0
    assert np.max(abs(cov@np.array([1,2,2])))<1e-10
    assert np.linalg.norm(L@pi)<1e-10
    errors=[]; entropy_increases=[]
    for c in [(Q,0,0),(0,Q//2,0),(0,0,Q//2)]:
        p0=np.zeros(len(states)); p0[states.index(c)]=1
        prev=np.inf; mx=0
        for t in np.linspace(0,24/gap,49):
            pt=np.sqrt(pi)*(U@(np.exp(np.minimum(ev,0)*t)*(U.T@(p0/np.sqrt(pi)))))
            assert pt.min()>-1e-9 and abs(pt.sum()-1)<1e-8
            ppos=np.maximum(pt,1e-300); kl=np.sum(ppos*np.log(ppos/pi)); mx=max(mx,kl-prev);prev=kl
        errors.append(np.linalg.norm(pt-pi,1));entropy_increases.append(mx)
    assert max(errors)<1e-6 and max(entropy_increases)<1e-8
    # Exact shell energy fixed by construction. Evaluate mean rest mass energy on shell by weighted convolution.
    # This measures the kinetic reservoir energy and sector correlations without specifying a bath T.
    def mass_energy(count):
        tot=0.
        for i,c in enumerate(count):
            if not c:continue
            ms=masses[i]; ds=deg[i]; mg=np.sum(V/(2*np.pi**2)*ds[:,None]*ms[:,None]*grid*np.sqrt(np.maximum(grid**2-ms[:,None]**2,0)),axis=0)
            seq=[mg]
            for j,b in enumerate(count):seq.extend([g[j]]*(b-(i==j)))
            x=seq[0]
            for y in seq[1:]:x=conv(x,y)
            tot+=c*x[-1]/math.prod(math.factorial(b) for b in count)
        return tot/density(count)
    rest=np.array([mass_energy(c) for c in states]); kin=E-rest; assert kin.min()>0
    kmean=pi@kin; kcov=(C-mean).T@(pi*(kin-kmean))
    if verbose and E==18 and V==1:
        for c in [(Q,0,0),(0,Q//2,0),(0,0,Q//2)]:
            p0=np.zeros(len(states)); p0[states.index(c)]=1
            for tau in [0,1,4,24]:
                pt=np.sqrt(pi)*(U@(np.exp(np.minimum(ev,0)*tau/gap)*(U.T@(p0/np.sqrt(pi)))))
                mu=pt@C; c35=pt@(C[:,1]*C[:,2])-mu[1]*mu[2]
                print('trajectory',c,'scaled time',tau,'mean',mu.round(9),'kinetic',round(pt@kin,9),'cov35',round(c35,9))
    if verbose:
        print('E,Q,V,step',E,Q,V,h,'means(v,3,5)',mean,'odds5/3',mean[2]/mean[1],'gap',gap,'cov35',cov[1,2],'kinetic mean',kmean,'kinetic cov3/5',kcov[1:],'max final L1',max(errors),'KL max increase',max(entropy_increases))
    return np.r_[mean,mean[2]/mean[1],gap,cov[1,2],kmean,kcov[1:]]

for E,V in [(15.,1.),(18.,1.),(24.,1.),(18.,8.)]:
    c=solve(E,6,V,.01); f=solve(E,6,V,.005); ff=solve(E,6,V,.0025,True)
    err=np.max(abs(f-ff)/np.maximum(abs(ff),.001)); print('refinement relative max (floor .001)',err,'coarser',np.max(abs(c-f)/np.maximum(abs(f),.001)))
    assert err<.015
print('ALL ASSERTIONS PASSED')
# Distinct constructive repair: energy-resolved coherent portal on full hidden 8.
# This tests a common-energy dressed response, not a free on-shell width.
P=ns['P3']+ns['P5']; ew,ev=np.linalg.eigh(P); B=ev[:,ew>.5]; P5=B.T@ns['P5']@B
T=np.array([[B.T@(h*j)@B for j in H] for h in H]); T=(T+T.swapaxes(-1,-2))/2
assert np.linalg.eigvalsh(T.reshape(-1,8,8)).min()>-1e-10
mins=[]; weights=[]; cross=[]; threshold_ranks=[]
for j in k:
    terms=[]
    for m in k:
        x=a[:,m,None]; y=a[None,:,(j-m)%N]; thres=x+y; diff=x-y
        for i,b in np.ndindex(8,8):
            if np.trace(T[i,b])>1e-12:terms.append((thres[i,b],diff[i,b],T[i,b]))
    first=min(x[0] for x in terms); nextth=min(x[0] for x in terms if x[0]>first+1e-8)
    def spectral(E):
        return sum((J*np.sqrt(max(0,(E*E-u*u)*(E*E-v*v)))/(N*E**3) for u,v,J in terms if u<E),np.zeros((8,8)))
    # First band center is determined by threshold geometry, not target values.
    S=spectral((first+nextth)/2); vals,vecs=np.linalg.eigh(S); rank=np.count_nonzero(vals>max(vals)*1e-9); threshold_ranks.append(rank)
    # Compare fully coherent to block-diagonal at the two native shell energies.
    for E in M[:,j]:
        S=spectral(E); vals,vecs=np.linalg.eigh(S); assert vals[0]>-1e-12
        mins.append(vals[0]/vals[-1]); weights.append(vecs[:,0]@P5@vecs[:,0]); cross.append(np.linalg.norm((np.eye(8)-P5)@S@P5)/np.linalg.norm(S))
print('Coherent common-energy spectral matrix first-band rank histogram',np.unique(threshold_ranks,return_counts=True))
print('Native shell common-energy min/max eigenvalue ratio range',min(mins),max(mins),'P5 weight of least-coupled eigenvectors range',min(weights),max(weights),'cross-block relative norm range',min(cross),max(cross))
assert min(mins)>1e-6
print('COHERENT REPAIR ASSERTIONS PASSED')
