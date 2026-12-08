#!/usr/bin/env python3
"""NOV7 full polarization continuum decay and reciprocal inverse filter.
Reproduce: OPENBLAS_NUM_THREADS=1 python selector.py nov7.py
Original geometry prefix only, canonical external Lorentzian continuum and
unit stripped gains are hypotheses. No frozen rail in model construction.
"""
import sys,hashlib
from pathlib import Path
import numpy as np
from scipy.linalg import eigh,expm
from scipy.special import logsumexp
raw=Path(sys.argv[1]).read_bytes();assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
s={};exec('\n'.join(l for l in raw.decode().split('# For any 50-component complex vertex scalar')[0].splitlines() if not l.startswith(('Delta=','eta='))),s);assert 'Delta' not in s
idx=[i for g in s['geom'].values() for i in range(g['offset'],g['offset']+g['V'])];K=(s['D']@s['D']+s['Cbridge'])[np.ix_(idx,idx)];R=s['C']@s['Plinear'];w,U=eigh(K)
groups=[]
for i,v in enumerate(w):
    if not groups or abs(v-w[groups[-1][0]])>1e-8:groups.append([i])
    else:groups[-1].append(i)
B=[R@U[:,g] for g in groups];active=[i for i,b in enumerate(B) if np.linalg.norm(b)>1e-9];B=[B[i] for i in active];l=np.array([w[groups[i][0]] for i in active]);H=[b@b.T for b in B]
V=np.column_stack([eigh(s[p])[1][:,-4:] for p in ['P3','P5']]);assert np.max(abs(V.T@V-np.eye(8)))<1e-12
G=np.array([[V.T@(a*b)@V for b in H] for a in H]);assert np.min(np.linalg.eigvalsh(G))>-1e-10
N=s['N'];n=np.arange(N);r=s['r'];theta=s['theta'];
# Ordered identical scalar pair phase space, fixed total clock momentum.
def masses(th):
    sh=lambda q:r*r*(2-2*np.cos(q*th-2*np.pi*n/N))
    return np.sqrt(l[:,None]+sh(1)),np.sqrt(np.array([18,16])[:,None]+sh(2))
def spectral(E,k,x):
    a=x[:,:,None];b=x[:,(k-n)%N].T[None,:,:];rad=(E*E-(a+b)**2)*(E*E-(a-b)**2)
    p=np.sqrt(np.maximum(rad,0))/(2*E)*(E>a+b)
    weights=p.sum(axis=1)/(4*np.pi*N*E*E)
    return np.einsum('ij,ijab->ab',weights,G),weights

def blocks(k,x,y):
    a,_=spectral(y[0,k],k,x);b,_=spectral(y[1,k],k,x)
    return a[:4,:4],b[4:,4:]
# Exact conditional weak-coupling outgoing limit: free hidden levels are
# separated by nonzero gap, secular Lindblad jumps to vacuum. No reset.
# At each k, factor positive width matrix into eigenchannels.
# The full vacuum+8 density generator is CPTP, conditional survival nonlinear.
rng=np.random.default_rng(851)
for label,th in [('golden',theta),('flat',0.),('half_flux',np.pi/N)]:
    x,y=masses(th);A=[];C=[];cross=[]
    for k in n:
        a,b=blocks(k,x,y);A.append(np.linalg.eigvalsh(a));C.append(np.linalg.eigvalsh(b));
        S,_=spectral(y[0,k],k,x);cross.append(np.linalg.norm(S[:4,4:])/np.linalg.norm(S))
        assert np.min(A[-1])>0 and np.min(C[-1])>0
        # Compare independently computed tensor Gram using explicit tensor amplitudes.
        if k==int(np.argmin(y[0])):
            ref=np.zeros((8,8));E=y[0,k]
            for i,j in np.ndindex(len(l),len(l)):
                for m in n:
                    aa,bb=x[i,m],x[j,(k-m)%N]
                    if E<=aa+bb:continue
                    p=np.sqrt((E*E-(aa+bb)**2)*(E*E-(aa-bb)**2))/(2*E)
                    T=np.einsum('fa,fi,fj->aij',V,B[i],B[j]).reshape(8,-1)
                    ref+=p/(4*np.pi*N*E*E)*(T@T.T)
            assert np.max(abs(ref-S))<1e-12
    A=np.array(A);C=np.array(C)
    print(label,'P3 width range',A.min(),A.max(),'P5',C.min(),C.max(),'cross fraction',min(cross),max(cross),'slowest P3/P5',A.min()/C.min())
    k=int(np.argmin(y[0]));a,b=blocks(k,x,y);ew=np.r_[np.linalg.eigvalsh(a),np.linalg.eigvalsh(b)];assert min(ew[:4])>max(ew[4:])
    # Evolve normalized diagonal populations in each native width eigenbasis.
    # Check exact map trace and positivity with arbitrary coherent starts.
    wa,ua=eigh(a);wb,ub=eigh(b);W=np.zeros((8,8));W[:4,:4]=a;W[4:,4:]=b
    for initial in [0.01,.5,.99]:
        z=rng.normal(size=8)+1j*rng.normal(size=8);z[:4]*=np.sqrt((1-initial)/np.vdot(z[:4],z[:4]).real);z[4:]*=np.sqrt(initial/np.vdot(z[4:],z[4:]).real)
        p=[]
        for t in [0.,100.,1000.,10000.]:
            Q=expm(-W*t/2);zz=Q@z;pop=np.array([np.vdot(zz[:4],zz[:4]).real,np.vdot(zz[4:],zz[4:]).real]);vac=1-pop.sum();rho=np.zeros((9,9),complex);rho[:8,:8]=np.outer(zz,zz.conj());rho[8,8]=vac
            assert abs(np.trace(rho)-1)<1e-12 and np.linalg.eigvalsh(rho).min()>-1e-12
            p.append((float(pop.sum()),float(pop[1]/pop.sum())))
        assert p[-1][1]>p[0][1];print('escape k,initial p5, survival and conditional p5',k,initial,p)
    # Reciprocal continuum input: at fixed E, each polarization pair is a
    # channel vector. Whiten summed Gram and construct a coherent incident
    # state from the P5-nullspace, using only actual open channels. This is
    # not an energy-conserving simultaneous P3/P5 on-shell decay model;
    # it measures SOURCE selectivity, with both sectors off-shell as needed.
    E=y[0,k];S,_=spectral(E,k,x);S3=S[:4,:4];S5=S[4:,4:];crossS=S[:4,4:]
    Q=S3-crossS@np.linalg.pinv(S5,rcond=1e-12)@crossS.T
    vals,vec=eigh(Q);assert vals.min()>-1e-12
    u=vec[:,-1];v=-np.linalg.pinv(S5,rcond=1e-12)@crossS.T@u;w0=np.r_[u,v];norm=np.sqrt(w0@S@w0);out=S@w0/norm
    assert np.linalg.norm(out[4:])<1e-10
    # Independent explicit channel-space verification; no special phase target.
    cols=[]
    for i,j in np.ndindex(len(l),len(l)):
        for m in n:
            aa,bb=x[i,m],x[j,(k-m)%N]
            if E<=aa+bb:continue
            p=np.sqrt((E*E-(aa+bb)**2)*(E*E-(aa-bb)**2))/(2*E)
            T=np.einsum('fa,fi,fj->aij',V,B[i],B[j]).reshape(8,-1)
            cols.append(np.sqrt(p/(4*np.pi*N*E*E))*T)
    F=np.concatenate(cols,axis=1);assert np.max(abs(F@F.T-S))<1e-12
    incoming=F.T@w0/norm;assert abs(incoming@incoming-1)<1e-12 and np.max(abs(F@incoming-out))<1e-12
    # Source phase dephasing control; same individual channel intensities.
    incoherent=(F*F)@(incoming*incoming);randoms=[]
    for z in range(64):
        phase=np.exp(2j*np.pi*rng.random(len(incoming)));q=F@(incoming*phase);randoms.append(np.linalg.norm(q[4:])**2/max(np.linalg.norm(q[:4])**2,1e-300))
    print('inverse coherent channel count',F.shape[1],'P3 source power',np.linalg.norm(out[:4])**2,'P5 power',np.linalg.norm(out[4:])**2,'unfiltered optimum',np.linalg.eigvalsh(S3)[-1],'incoherent odds',incoherent[4:].sum()/incoherent[:4].sum(),'random median odds',np.median(randoms))
    # Passive time reversal of actual P3 emission, without designing a P5 null.
    natural=[]
    for u0 in eigh(S3)[1].T:
        ww=np.r_[u0,np.zeros(4)];incoming0=F.T@ww/np.sqrt(ww@S@ww);out0=F@incoming0
        natural.append(np.linalg.norm(out0[4:])**2/np.linalg.norm(out0[:4])**2)
    print('natural time-reversed P3 source odds per width eigenmode',natural)
    # Dephasing strength sweep: convex mixture of coherent pure input and
    # its diagonal. Exactly linear powers, no ad hoc rate chosen.
    for eps in [0.,.001,.01,.1,1.]:
        power=(1-eps)*out*out+eps*incoherent;print('dephasing',eps,'source odds',power[4:].sum()/power[:4].sum())
print('PASS: full tensor, reciprocal filter and vacuum CPTP checks; no derived reinjection or preparation')

phi=(1+np.sqrt(5))/2
print('posthoc frozen odds',(3/20-80*np.pi/(1053*phi))**2)
