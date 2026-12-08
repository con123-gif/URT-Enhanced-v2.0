#!/usr/bin/env python3
"""Native NOV7 charge-two coherent conversion with repulsive contact. No frozen input.
Usage: OPENBLAS_NUM_THREADS=1 python certificate.py path/to/nov7.py
"""
import sys, subprocess, numpy as np
from pathlib import Path
from scipy.linalg import eigh
from scipy.sparse.linalg import LinearOperator, expm_multiply
p=Path(sys.argv[1]); assert subprocess.check_output(['git','hash-object',str(p)],text=True).strip()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
raw=p.read_text().split('# For any 50-component')[0]
raw='\n'.join(l for l in raw.splitlines() if not l.startswith(('Delta=','eta=')))
s={};exec(compile(raw,'native_geometry_prefix','exec'),s)
D=s['D']; ix=np.concatenate([np.arange(g['offset'],g['offset']+g['V']) for g in s['geom'].values()]); K=(D@D+s['Cbridge'])[np.ix_(ix,ix)]
e,V=eigh(K); R=s['C']@s['Plinear']@V; Q=np.column_stack([eigh(s[x])[1][:,-4:] for x in ('P3','P5')]); r=s['r']; th=s['theta']; N=s['N']
# A5 sector bases; eigenvalue grouped portal kernels are basis independent.
groups=[]
for a in np.unique(np.round(e,10)):
    idx=np.isclose(e,a,atol=1e-9); F=R[:,idx]; G=F@F.T
    if np.linalg.norm(G)>1e-10: groups.append((float(e[idx].mean()),G))
# Unordered geometry energy group pairs, including multiplicity for distinct labels.
terms=[]
for i,(a,G) in enumerate(groups):
    for j,(b,H) in enumerate(groups[:i+1]):
        M=2*(1 if i==j else 2)*Q.T@(G*H)@Q
        w,U=eigh(M); keep=w>1e-10
        if keep.any(): terms.append((a+b,M,U[:,keep]*np.sqrt(w[keep])))
Mtot=sum(t[1] for t in terms); assert np.linalg.norm(Mtot-2*Q.T@((R@R.T)**2)@Q)<1e-8
print('active_geometry_groups',len(groups),'pair_groups',len(terms),'contact_gram_eigenvalues',np.linalg.eigvalsh(Mtot))
# Finite ring and longer relative-coordinate cylinder (new extension for n>24).
# Relative momentum p=2pi l/n; total K=2pi m/24; physical pair k and K-k.
# Bath free energy a+b+4r²-4r² cos(K/2-theta) cos(p-K/2).
# Each factor B has columns for exact active subspace of one grouped pair block.
def build(m,phase,n,contact=True):
    k=2*np.pi*m/N; mom=2*np.pi*np.arange(n)/n
    clock=4*r*r*(1-np.cos(k/2-phase)*np.cos(mom-k/2)); h=np.r_[np.full(4,18.),np.full(4,16.)]+2*r*r*(1-np.cos(k-2*phase))
    # Aggregate equal pair energies across l. Rank factors combined via Gram, not dropping coherence.
    dd={}
    for a,M,_ in terms:
        for c in clock:
            key=round(a+c,10)
            dd[key]=dd.get(key,0)+M/n
    d=[]; b=[]
    for val,M in sorted(dd.items()):
        w,U=eigh(M); keep=w>1e-11
        if keep.any():d.extend([val]*sum(keep));b.append(U[:,keep]*np.sqrt(w[keep]))
    d=np.array(d);B=np.concatenate(b,axis=1); assert np.linalg.norm(B@B.T-Mtot)<1e-7
    # Sparse diagonal + rank8 interaction; matmat also works for independent block test.
    def mv(x):
        v=x[:8]; w=x[8:]; bw=B@w
        return np.concatenate((h[:,None]*v-bw, d[:,None]*w+B.T@(-v+(.5*bw if contact else 0))),axis=0)
    def f(x):return mv(x.reshape(-1,1)).ravel()
    op=LinearOperator((len(d)+8,)*2,matvec=f,rmatvec=f,matmat=mv,rmatmat=mv,dtype=float)
    tr=h.sum()+d.sum()+(.5*np.trace(Mtot) if contact else 0)
    return h,d,B,op,tr
# Exact Green function for infinite relative line; quartic contact resummation.
def green(m,phase,z,contact=True):
    k=2*np.pi*m/N; W=4*r*r*abs(np.cos(k/2-phase)); h=np.r_[np.full(4,18.),np.full(4,16.)]+2*r*r*(1-np.cos(k-2*phase))
    G=np.zeros((8,8),complex)
    for a,M,_ in terms:
        zz=z-(a+4*r*r);G+=M/(np.sqrt(zz-W)*np.sqrt(zz+W))
    if contact:G=np.linalg.solve(np.eye(8)-.5*G,G)
    return np.linalg.inv(np.diag(z-h)-G)
# Native finite ring resolvent independently checks exact Schur formula and Hermiticity.
m=round(N*(2*th%(2*np.pi))/(2*np.pi)); h,d,B,H,tr=build(m,th,N)
z=17.2+.7j; G=(B/(z-d))@B.T; G=np.linalg.solve(np.eye(8)-.5*G,G); sch=np.linalg.inv(np.diag(z-h)-G)
# Direct dense inverse only for native ring; verify by multiplication of block inverse solution.
y=-((B.T@sch)-.5*B.T@(G@sch))/(z-d)[:,None]
# Correct formula y= -(z-Hpair)^-1 B.T sch ; Woodbury contact term adds to numerator.
y=-(B.T@(sch+.5*G@sch))/(z-d)[:,None]
full=np.vstack([sch,y]); rhs=np.vstack([np.eye(8),np.zeros((len(d),8))]); assert np.linalg.norm(z*full-H@full-rhs)<1e-8
print('native_selected_clock_momentum',m,'bath_rank',len(d),'resolvent_residual',np.linalg.norm(z*full-H@full-rhs))
# Continuum resolvent numerical comparison at complex energy, no Lorentzian-width fitting.
for n in (24,96,384):
    h,d,B,_,_=build(m,th,n); G=(B/(z-d))@B.T; G=np.linalg.solve(np.eye(8)-.5*G,G); g=np.linalg.inv(np.diag(z-h)-G)
    print('continuum_check',n,np.linalg.norm(g-green(m,th,z)))
# Actual coherent initial hidden preparations. Time units are native inverse stiffness.
# Infinite line approximated by n=96; independently check n=192 at shorter times.
def evolve(m,phase,n,contact,tmax,steps):
    h,d,B,H,tr=build(m,phase,n,contact)
    # Fixed reproducible independent preparations plus phase variants.
    rng=np.random.default_rng(812); u=rng.normal(size=4)+1j*rng.normal(size=4);u/=np.linalg.norm(u);v=rng.normal(size=4)+1j*rng.normal(size=4);v/=np.linalg.norm(v)
    x=np.zeros((len(d)+8,4),complex);x[:4,0]=u;x[4:8,1]=v;x[:4,2:]=u[:,None]/np.sqrt(2);x[4:8,2]=v/np.sqrt(2);x[4:8,3]=1j*v/np.sqrt(2)
    E0=np.sum(x.conj()*(H@x),axis=0).real
    out=expm_multiply((-1j)*H,x,start=0,stop=tmax,num=steps,endpoint=True,traceA=(-1j)*tr)
    norm=np.sum(abs(out)**2,axis=1); assert np.max(abs(norm-1))<1e-8
    E=np.stack([np.sum(a.conj()*(H@a),axis=0).real for a in out]); assert np.max(abs(E-E0))<1e-7
    p3=np.sum(abs(out[:,:4])**2,axis=1);p5=np.sum(abs(out[:,4:8])**2,axis=1); means=np.stack([p3[steps//2:].mean(axis=0),p5[steps//2:].mean(axis=0)])
    print('trajectory',m,round(phase,9),n,contact,tmax,'maxnorm',np.max(abs(norm-1)),'maxenergy',np.max(abs(E-E0)))
    print('tail hidden 3,5',means.tolist(),'conditional5',(means[1]/means.sum(axis=0)).tolist())
    return p3,p5
p3,p5=evolve(m,th,96,True,12,61);a,b=evolve(m,th,192,True,12,61);print('relative_mesh_error',max(np.max(abs(a-p3)),np.max(abs(b-p5))))
evolve(m,th,24,True,12,61);evolve(m,th,96,False,12,61);evolve(0,0.,96,True,12,61);evolve((m+12)%24,th,96,True,12,61)
# Test clock selection independently: local continuum response at bare hidden energies.
# eta=.1 is solely diagnostic spectral smoothing, not a physical width.
for phase in (th,0.):
    vals=[]
    for j in range(N):
        k=2*np.pi*j/N; c=2*r*r*(1-np.cos(k-2*phase)); g3=green(j,phase,18+c+.1j);g5=green(j,phase,16+c+.1j)
        vals.append([float(-np.trace(g3[:4,:4]).imag/(4*np.pi)),float(-np.trace(g5[4:,4:]).imag/(4*np.pi))])
    print('clock_local_spectral_density',phase,'max',np.argmax(vals,axis=0).tolist(),'min',np.argmin(vals,axis=0).tolist(),'range',np.min(vals,axis=0).tolist(),np.max(vals,axis=0).tolist())
print('PASS: native charge-two coherent conversion; model assumptions remain explicit')
# Alternative constructive mechanism: autonomous inverse production from an incoming
# propagating pair. On-shell scattering on relative line with flux normalization.
# Choose incoming energy at each native pair band's center; no target-based choice.
def scatter(m,phase,contact=True):
    k=2*np.pi*m/N; width=4*r*r*abs(np.cos(k/2-phase)); h=np.r_[np.full(4,18.),np.full(4,16.)]+2*r*r*(1-np.cos(k-2*phase))
    out=[]
    for i,(a,M,F) in enumerate(terms):
        E=a+4*r*r
        if min(abs(E-h))<1e-9:continue
        g=np.zeros((8,8),complex); inputs=[]; which=[]
        for j,(a0,M0,F0) in enumerate(terms):
            dz=complex(E-a0-4*r*r,0.0)
            if abs(abs(dz)-width)<1e-9:break # exact band threshold requires different normalization
            g+=M0/(np.sqrt(dz-width)*np.sqrt(dz+width))
            if abs(dz)<width:
                # DOS of uniform relative momentum 1/(pi sqrt(W²-dz²));
                # factor basis sums both velocity signs, odd relative channel decouples.
                W=F0/np.sqrt(np.pi*np.sqrt(width**2-dz.real**2)); inputs.append(W);which.extend([j]*W.shape[1])
        else:
            W=np.column_stack(inputs);assert np.linalg.norm(W@W.T+g.imag/np.pi)<1e-8
            V=np.diag(1/(E-h))+(.5 if contact else 0)*np.eye(8)
            D=np.linalg.solve(np.eye(8)-g@V,W)
            T=V@D;S=np.eye(W.shape[1])-2j*np.pi*W.T@T
            residual=np.linalg.norm(S.conj().T@S-np.eye(len(S)))
            assert residual<1e-8
            # For maximally mixed incident channels in selected geometry group,
            # local dwell strengths are sums of squared hidden components. They
            # are not outgoing probabilities, have inverse-energy dimensions.
            hid=-D/(E-h)[:,None]; chosen=np.array(which)==i
            p3=np.linalg.norm(hid[:4,chosen])**2/sum(chosen);p5=np.linalg.norm(hid[4:,chosen])**2/sum(chosen)
            out.append((a,E,p3,p5,p5/(p3+p5),residual))
    print('scattering',m,round(phase,9),'groups',len(out),'unitarymax',max(x[-1] for x in out))
    print('lowest',out[0],'highest',out[-1]);print('all_scattering',out)
    return out
s1=scatter(m,th);s0=scatter(0,0.);s2=scatter((m+12)%24,th)
assert len(s1)>10 and len(s0)>10
print('PASS: flux-normalized inverse-production control')
# Exact free return memory: B exp(-i D t) B^T on cylinder tends to Bessel kernel.
from scipy.special import j0
h,d,B,H,tr=build(m,th,384);k=2*np.pi*m/N;w=4*r*r*abs(np.cos(k/2-th));err=[]
for t in np.linspace(0,12,25):
    exact=j0(w*t)*sum(M*np.exp(-1j*(a+4*r*r)*t) for a,M,_ in terms)
    actual=(B*np.exp(-1j*d*t))@B.T
    err.append(np.linalg.norm(actual-exact))
assert max(err)<1e-7
rng=np.random.default_rng(12);x=rng.normal(size=(len(d)+8,3))+1j*rng.normal(size=(len(d)+8,3));x/=np.linalg.norm(x,axis=0)
v=x[:8];b=x[8:]; lhs=np.sum(x.conj()*(H@x),axis=0).real;rhs=np.sum((h-2)[:,None]*abs(v)**2,axis=0)+np.sum(d[:,None]*abs(b)**2,axis=0)+.5*np.sum(abs(B@b-2*v)**2,axis=0)
assert max(abs(lhs-rhs))<1e-10
print('memory_Bessel_kernel_error',max(err),'positive_square_identity_error',max(abs(lhs-rhs)))
