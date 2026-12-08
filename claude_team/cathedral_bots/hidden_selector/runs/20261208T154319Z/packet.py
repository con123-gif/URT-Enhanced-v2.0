"""NOV7 two-axis Galerkin packet. Reproduce: OPENBLAS_NUM_THREADS=1 python packet.py /path/to/original_NOV7.py. No rail/target used in construction."""
import sys, subprocess, itertools
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
raw=Path(sys.argv[1]); assert subprocess.check_output(['git','hash-object',str(raw)],text=True).strip()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
s={};exec('\n'.join(l for l in raw.read_text().split('# For any 50-component complex vertex scalar')[0].splitlines() if not l.startswith(('Delta=','eta='))),s);assert 'Delta' not in s
idx=[i for g in s['geom'].values() for i in range(g['offset'],g['offset']+g['V'])]; K=(s['D']@s['D']+s['Cbridge'])[np.ix_(idx,idx)];R=s['C']@s['Plinear'];w,U=np.linalg.eigh(K)
groups=[]
for j,v in enumerate(w):
    if not groups or abs(v-w[groups[-1][0]])>1e-8:groups.append([j])
    else:groups[-1].append(j)
groups=[g for g in groups if np.linalg.norm(R@U[:,g])>1e-9];inds=np.concatenate(groups);B=R@U[:,inds];l=w[inds];ls=np.array([w[g[0]] for g in groups]);d=[len(g) for g in groups];offset=np.r_[0,np.cumsum(d)];P=[s['P3'],s['P5']];Q=np.column_stack([np.linalg.eigh(p)[1][:,np.linalg.eigh(p)[0]>.5] for p in P]);N=s['N'];r=s['r'];theta=s['theta'];shift=lambda q,k:2*r*r*(1-np.cos(q*theta-2*np.pi*k/N))
m=round(N*theta/(2*np.pi))%N;k=2*m%N;mass=np.sqrt(ls+shift(1,m));M=np.sqrt(np.array([18,16])+shift(2,k));a,b=mass[:2];p=np.sqrt((M[0]**2-(a+b)**2)*(M[0]**2-(a-b)**2))/(2*M[0]);E=np.sqrt(l+shift(1,m)+p*p);ang=np.arccos(1-(M[0]**2-M[1]**2)/(2*p*p));print('native groups, masses, momentum, cross-angle',d,mass,M,p,ang,flush=True)
# Polarization chosen for largest P3 mixed source among native numerical basis pairs.
gram=np.array([[np.linalg.norm(Q[:,:4].T@(B[:,i]*B[:,j]))**2 for j in range(offset[1],offset[2])] for i in range(offset[0],offset[1])]);i,j=np.unravel_index(np.argmax(gram),gram.shape);j+=offset[1];print('preparation basis indices',i,j,'P3/P5 strength',[np.linalg.norm(q.T@(B[:,i]*B[:,j]))**2 for q in [Q[:,:4],Q[:,4:]]],flush=True)
# Retain four vertex momenta, all pair-sum hidden modes; all 31 active polarizations.
vs=np.array([[1,0],[-1,0],[0,1],[0,-1]]);hs=np.array(sorted({tuple(x+y) for x in vs for y in vs}));pair=np.array([[np.where(np.all(hs==x+y,axis=1))[0][0] for y in vs] for x in vs]);nh=len(hs);nv=len(vs);D=len(l);zero=int(np.where(np.all(hs==0,axis=1))[0][0]);print('hidden momentum count',nh,'vertex dimensions',D,flush=True)
# Convolutions are exact on projected subspaces. Complex real-gradient convention of NOV7.
A=np.zeros((nh,nv,nv))
for u,v in itertools.product(range(nv),repeat=2): A[pair[u,v],u,v]=1
C=A.reshape(nh,nv*nv);rootN=np.sqrt(N)
def run(angle,amp,seed=0.,uncoupled=False,tol=2e-8,phase=0.):
    basis=p*np.array([[1,0],[np.cos(angle),np.sin(angle)]]);vphys=vs@basis;hphys=hs@basis
    Om=np.sqrt(np.sum(hphys*hphys,axis=1)[:,None]+np.repeat(M*M,4)[None,:]);w=np.r_[np.tile(E,nv),Om.ravel()];L=nv*D
    def sources(z):
        f=z@B.T; h=(C@((f[:,None,:]*f[None,:,:]).reshape(nv*nv,20)))@Q/rootN;return f,h
    def force(u):
        z=u[:L].reshape(nv,D);y=u[L:].reshape(nh,8);f,h=sources(z);h*=0 if uncoupled else 1
        g=(y-h/2)@Q.T/rootN; zz=2*np.einsum('hij,hf,jf->if',A,g,f.conj())@B
        if uncoupled:zz*=0
        return -w*w*u+np.r_[zz.ravel(),h.ravel()]
    def energy(u,v):
        z=u[:L].reshape(nv,D);y=u[L:].reshape(nh,8);_,h=sources(z);h*=0 if uncoupled else 1
        return (np.vdot(v,v).real+np.vdot(w*u,w*u).real)/2-np.vdot(y,h).real+np.vdot(h,h).real/4
    q=np.r_[np.ones(L),np.full(nh*8,2.)];mom=np.r_[np.repeat(vphys,D,axis=0),np.repeat(hphys,8,axis=0)]
    def invariants(u,v):return np.r_[energy(u,v),np.sum(q*np.imag(u.conj()*v)),mom.T@np.imag(u.conj()*v)]
    z=np.zeros((nv,D),complex);z[0,i]=z[2,i]=amp/np.sqrt(2);z[1,j]=amp/np.sqrt(2);z[3,j]=amp*np.exp(1j*phase)/np.sqrt(2)
    # branch 2 perturbation: deterministic orthogonal equal amplitude seed.
    z[:,offset[2]]+=amp*seed/2
    u=np.r_[z.ravel(),np.zeros(nh*8,complex)];v=-1j*w*u;init=invariants(u,v);assert init[0]>0
    # Directional finite-difference check of Hamiltonian force.
    rng=np.random.default_rng(123);du=rng.normal(size=len(u))+1j*rng.normal(size=len(u));du/=np.linalg.norm(du);eps=1e-6
    grad=(energy(u+eps*du,v)-energy(u-eps*du,v))/(2*eps);assert abs(grad+np.vdot(du,force(u)).real)<1e-8
    def rhs(t,y):u,v=np.split(y,2);return np.r_[v,force(u)]
    # Fixed inverse-amplitude observation window; not a relaxation time.
    tf=20/amp; ts=np.linspace(0,tf,401);sol=solve_ivp(rhs,(0,tf),np.r_[u,v],method='DOP853',rtol=tol,atol=tol*.01,t_eval=ts,max_step=.35);assert sol.success
    peak=np.zeros(2);cross=np.zeros(2);drift=0;end=None
    for y in sol.y.T:
        u,v=np.split(y,2);drift=max(drift,np.max(abs(invariants(u,v)-init))/init[0]);ey=(abs(v[L:].reshape(nh,8))**2+abs(Om*u[L:].reshape(nh,8))**2)/2/init[0];e=np.array([ey[:,:4].sum(),ey[:,4:].sum()]);peak=np.maximum(peak,e);cross=np.maximum(cross,[ey[np.sum(abs(hs),axis=1)==2,:4].sum(),ey[np.sum(abs(hs),axis=1)==2,4:].sum()]);end=e
    assert drift<2e-5,(angle,amp,drift)
    print('run',format(angle,'.12g'),amp,seed,uncoupled,tol,phase,'peak',peak.tolist(),'nonzero-sum peak',cross.tolist(),'end',end.tolist(),'drift',drift,flush=True)
    return peak
# Exact kinematic detuning check for cross pair 0,3 and individual opposite pairs.
for x in [.1,.6,ang,1.3]:
    print('cross squared invariant minus P5 pole',x,M[0]**2-2*p*p*(1-np.cos(x))-M[1]**2,flush=True)
assert abs(M[0]**2-2*p*p*(1-np.cos(ang))-M[1]**2)<1e-12
# Same-branch near resonance flagged by manager: determine using actual branch mass and ring.
print('branch2 same-momentum invariant detuning',4*mass[2]**2-M[1]**2,flush=True)
for x,amp,seed,off,tol,phase in [(0.1,.2,0,False,2e-8,0),(.6,.2,0,False,2e-8,0),(ang,.2,0,False,2e-8,0),(ang,.1,0,False,2e-8,0),(ang,.2,.01,False,2e-8,0),(ang,.2,.01,False,2e-8,np.pi),(ang,.2,0,True,2e-8,0),(ang,.2,0,False,2e-9,0)]:
    peak=run(x,amp,seed,off,tol,phase)
    if off: assert max(peak)==0
print('PASS',flush=True)
# Independent transport construction: crossing beams produce on-shell P5 with
# momentum sqrt(M3^2-M5^2); same-axis mixed beams produce resting P3.
# Native widths are summed over all open clock/vertex/polarization channels.
clock=np.arange(N);x=np.sqrt(ls[:,None]+shift(1,clock));Y=np.sqrt(np.array([18,16])[:,None]+shift(2,clock));H=[B[:,offset[i]:offset[i+1]]@B[:,offset[i]:offset[i+1]].T for i in range(len(d))]
width=[]
for P_s,M_s in zip(P,Y[:,k]):
    G=np.maximum(0,np.array([[np.trace(P_s@(u*v))/4 for v in H] for u in H]));aa=x[:,:,None];bb=x[:,(k-clock)%N].T[None,:,:];rad=(M_s*M_s-(aa+bb)**2)*(M_s*M_s-(aa-bb)**2);width.append(np.sum(G[:,None,:]*np.sqrt(np.maximum(rad,0))*(M_s>aa+bb))/(8*np.pi*N*M_s**3))
K5=np.sqrt(M[0]**2-M[1]**2);v5=K5/M[0];ell5=K5/(M[1]*width[1]);print('rest widths, moving P5 momentum, group velocity, decay length',width,K5,v5,ell5)
# A localized event's ballistic escape before decay, at a specified radius;
# actual region/escape geometry and full transport not selected by NOV7.
for radius in [1,10,100,1000]:print('radius, P5 escape probability',radius,np.exp(-radius/ell5))
# Exact squared-mass detuning for branch2 if its bare eigenvalue is 4.
assert abs(ls[2]-4)<1e-12
c=theta-2*np.pi*m/N
assert abs(4*mass[2]**2-M[1]**2-4*r*r*(1-np.cos(c))**2)<1e-12
print('branch2 detuning identity',4*r*r*(1-np.cos(c))**2)
print('PASS transport diagnostics')
