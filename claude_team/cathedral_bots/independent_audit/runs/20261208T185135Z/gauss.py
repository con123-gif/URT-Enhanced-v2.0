"""Conditional independent audit, manager validation requested; no gate closure.
Native NOV7 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348. Manager 171407Z report b503f126b16fdbf89e464039f6f08302f27ad0e3 assigned neutral-root and two-sign audit.
Read STATE, leading RESEARCH_STATE, AGENTS, seven Dec8 source reports, prior audit 164956Z, energy 165623Z, hidden 174308Z, gauge 171520Z and part of source report. Not every archived certificate replayed.
Reproduce: git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py
OPENBLAS_NUM_THREADS=1 python -u certificate.py nov7.py
Optional --shell-only --quick for fast occupation check.
No Delta, target, measured input; archived phase, unit stripped gains, external canonical time and ordering are hypotheses.
Independent pair-winding Gram convolution: A_K=sum G_ij exp[-t(D_i(l)+D_j(K-l)-2a)] weight_i weight_j/N.
Parseval neutral heat = sum_K ||A_K,st||_F²/(4N). Separate lowest shell and adaptive quadrature for rest. Reproduces manager's raw contact roots (not physical normalization). Raw direct four-leg contact absent from native action.
Repair: fixed total constituent 4, charge zero RWA; each sign one history or two vertex daughters.
Hsingle=[[h,-DB],[-B^TD,E+B^TB/4]], B=sqrt(2/N)F S, F=T/(n sqrt(w_i w_j)), D=1/sqrt(n h).
Normal ordering |h(x)|²/4 for x=a+b† produces cross matrix C_(i,l),(k,j)=sum_a F_aij F_alk/N, a partial-transposed Gram not PSD. Four equivalent pair interactions projected to symmetrized two-plus two-minus sector. Independent occupation check below.
Lowest-clock complete spatial shell cuts 5,8,11. This is finite variational restriction, NOT full vacuum, full momentum model, physical binding pole or occupancy. Dark modes, counterrotating terms, entropy and physical time excluded. Normal ordering changes the classical positive potential. Both normalization controls attractive but magnitude not unique. Numerical spectral results not interval certified. No physical gate closed. No RH work.
Executed original complete run results:
neutral raw stiffness binding 6.520156709369825e-08 E 8.010233560299547 Z 2.2271695227454255e-09 P5 0.9999963969745533 residual 3.119005704751987e-15 quadrature 2.747460745437395e-11 2.786273881387744e-14
neutral raw frequency binding 2.1074020088980325 E 3.553069217245994 Z 0.5042946821246913 P5 5.819430481935283e-12 residual 2.686243459997984e-16 quadrature 4.176586667522714e-12 1.2073201249122684e-13
neutral raw field binding 1.0016562002689664e-08 E 5.660471216127465 Z 3.3726009789538994e-09 P5 0.9999969056747399 residual 4.3974772215012e-12 quadrature 2.767532202737908e-15 1.540143001561663e-15
sequential shell 1 5 dimension 529 pair product E 5.660471226144018 with cross E 5.657510631450964 shift -0.0029605946930546523 free four threshold 5.660471226144014 cross one-one min -0.0011302879482600625 hidden marginal P3 P5 3.0202146483707845e-06 1.881559757752335e-05 residual 1.0682644440432367e-14 four lowest [5.657510631450964, 5.658110038429055, 5.658240226085175, 5.658280170321068]
sequential shell 1 8 dimension 1936 pair product E 5.66047122614402 with cross E 5.6569639806790875 shift -0.003507245464932751 free four threshold 5.660471226144014 cross one-one min -0.020909672073235578 hidden marginal P3 P5 5.779023244170764e-06 9.897341101864578e-06 residual 1.270617331088761e-14 four lowest [5.6569639806790875, 5.657561922357125, 5.657563354180924, 5.657665842112282]
sequential shell 1 11 dimension 5476 pair product E 5.660471226144019 with cross E 5.656957970870802 shift -0.0035132552732175526 free four threshold 5.660471226144014 cross one-one min -0.026414181116645313 hidden marginal P3 P5 5.8158824311012975e-06 9.595987841986071e-06 residual 4.2771140611846236e-14 four lowest [5.656957970870802, 5.657555608840747, 5.6575578660000145, 5.657663125084969]
sequential shell 2 5 dimension 529 pair product E 5.6604712261440175 with cross E 5.659736226514047 shift -0.0007349996299703676 free four threshold 5.660471226144014 cross one-one min -0.0002825719870650156 hidden marginal P3 P5 4.10067780339025e-07 1.2820606573899798e-06 residual 1.0506917025045694e-14 four lowest [5.659736226514047, 5.659914714952379, 5.659930141974303, 5.659968909876286]
sequential shell 2 8 dimension 1936 pair product E 5.660471226144018 with cross E 5.659703498243 shift -0.0007677279010183113 free four threshold 5.660471226144014 cross one-one min -0.0052274180183088945 hidden marginal P3 P5 3.9052099094128354e-07 1.0749146971868865e-06 residual 1.6692236368927158e-14 four lowest [5.659703498243, 5.659904578290008, 5.659913883157162, 5.65994766264855]
sequential shell 2 11 dimension 5476 pair product E 5.660471226144019 with cross E 5.659703199801132 shift -0.000768026342887751 free four threshold 5.660471226144014 cross one-one min -0.006603545279161328 hidden marginal P3 P5 3.897892690308396e-07 1.0706269213919053e-06 residual 3.229377231573274e-14 four lowest [5.659703199801132, 5.659904407355979, 5.659913672984439, 5.659947421037628]
PASS conditional two-sign projected Hamiltonian; no selected physical state or quantization
Added direct occupation test rerun timed out after n=1 m=5. Fast --shell-only --quick rerun passed:
quartic-only lowest-shell shift 1 -0.0029255782828433953 occupation-check 1.1492041589884036e-17
quartic-only lowest-shell shift 2 -0.0007313945707108488 occupation-check 2.873010397471009e-18
Both 5-mode sequential outputs identical to above. This is a new attractive neutral direction already from quartic alone, not a claim of selected P5 or physical bound state.
Manager handoff: retain crossed quartic, derive ordering and kinetic normalization, include full momentum, nonconserving constituent sectors and true interacting scattering threshold. Reproduce invariant pole projector rather than chosen eigenvector population. No independent CI or manager review yet.
"""
import sys, subprocess
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import quad_vec
from scipy.optimize import brentq
from scipy.sparse.linalg import LinearOperator,eigsh
p=Path(sys.argv[1]); assert subprocess.check_output(['git','hash-object',str(p)],text=True).strip()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
d={};exec('\n'.join(l for l in p.read_text().split('# For any 50-component')[0].splitlines() if not l.startswith(('Delta=','eta='))),d)
idx=[i for g in d['geom'].values() for i in range(g['offset'],g['offset']+g['V'])]
K=(d['D']@d['D']+d['Cbridge'])[np.ix_(idx,idx)];R=d['C']@d['Plinear'];w,U=eigh(K);X=R@U
keep=np.linalg.norm(X,axis=0)>1e-10;w=w[keep];X=X[:,keep]
Q=[]
for E,P in [(18,d['P3']),(16,d['P5'])]:
    z,v=eigh(d['Hbits']);Y=P@d['Uh'].T@v[:,abs(z-E)<1e-8];u,s,_=np.linalg.svd(Y,full_matrices=False);u=u[:,:4];assert np.linalg.norm(u@u.T-P)<1e-10;Q.append(u)
Q=np.column_stack(Q);T=np.einsum('fa,fi,fj->aij',Q,X,X);N,r,theta=d['N'],d['r'],d['theta'];ks=np.arange(N);c=lambda q,k:abs(r*(1-np.exp(1j*(q*theta-2*np.pi*k/N))))**2
groups=np.split(np.arange(len(w)),np.where(np.diff(w)>1e-8)[0]+1);W=np.array([w[g].mean() for g in groups]);G=np.array([[np.einsum('aij,bij->ab',T[:,i[:,None],j],T[:,i[:,None],j]) for j in groups] for i in groups])
for typ in ([] if '--shell-only' in sys.argv else ['stiffness','frequency','field']):
    D=W[:,None]+c(1,ks);D=np.sqrt(D) if typ!='stiffness' else D;a=D.min(); D[abs(D-a)<1e-10]=a
    weight=1/(2*D) if typ=='field' else np.ones_like(D)
    h=np.array([18.,16.])[:,None]+c(2,ks);h=np.sqrt(h) if typ!='stiffness' else h;bare=2*h.mean(1)
    energies=D[:,None,None,:]+D[None,:, (ks[:,None]-ks)%N]-2*a
    ww=weight[:,None,None,:]*weight[None,:,(ks[:,None]-ks)%N]
    assert energies.shape==(len(W),len(W),N,N)
    def heat(t,lowest=False):
        coeff=(ww*((abs(energies)<1e-10) if lowest else np.exp(-t*energies))).sum(3)/N
        A=np.einsum('ijq,ijab->qab',coeff,G,optimize=True)
        return np.array([[np.sum(A[:,4*i:4*i+4,4*j:4*j+4]**2)/(4*N) for j in range(2)] for i in range(2)])
    res=heat(0,True); gap=min((D-a)[D-a>1e-10]); tmax=36/gap
    def selfenergy(delta,deriv=False):
        v,err=quad_vec(lambda t: np.exp(-delta*t)*(t if deriv else 1)*(heat(t)-res),0,tmax,epsabs=2e-11,epsrel=2e-10)
        return v+res/delta**(2 if deriv else 1),err
    def f(delta):return np.linalg.eigvalsh(np.diag(bare-4*a+delta)-selfenergy(delta)[0])[0]
    delta=brentq(f,1e-12,20,xtol=1e-15);S,err=selfenergy(delta);ev,u=eigh(np.diag(bare-4*a+delta)-S);u=u[:,0];der,derr=selfenergy(delta,True);Z=1/(1+u@der@u)
    print('neutral raw',typ,'binding',delta,'E',4*a-delta,'Z',Z,'P5',u[1]**2,'residual',abs(ev[0]),'quadrature',err,derr,flush=True)
    assert abs(ev[0])<1e-6 and 0<Z<1
k=int(np.argmin(c(1,ks)));h=np.sqrt(np.repeat([18.,16.],4)+c(2,2*k))
for n in [1,2]:
 for m in ([5] if '--quick' in sys.argv else [5,8,11]):
    Wm=np.sqrt(w[:m]+c(1,k));F=T[:,:m,:m]/(n*np.sqrt(Wm[None,:,None]*Wm[None,None,:])); ij=[(i,j) for i in range(m) for j in range(i,m)];L=len(ij);S=np.zeros((m*m,L))
    for a,(i,j) in enumerate(ij):S[i*m+j,a]=S[j*m+i,a]=1 if i==j else 1/np.sqrt(2)
    assert np.linalg.norm(S.T@S-np.eye(L))<1e-12
    B=np.sqrt(2/N)*F.reshape(8,-1)@S;D=1/np.sqrt(n*h);E=np.array([Wm[i]+Wm[j] for i,j in ij]);H=np.block([[np.diag(h),-D[:,None]*B],[-B.T*D[None,:],np.diag(E)+B.T@B/4]])
    l=8+L; e1,u=eigh(H);base=2*e1[0]
    cross=np.einsum('aij,alk->ilkj',F,F).reshape(m*m,m*m)/N
    assert np.linalg.norm(cross-cross.T)<1e-12
    def corr(M):
        X4=(S@M@S.T).reshape(m,m,m,m)
        Y=np.einsum('ilkj,kbjd->ibld',cross.reshape(m,m,m,m),X4,optimize=True)
        return 4*S.T@Y.reshape(m*m,m*m)@S
    M=np.zeros((L,L));M[0,0]=1;assert abs(corr(M)[0,0]-4*sum(F[:,0,0]**2)/N)<1e-12
    def mv(x):
        M=x.reshape(l,l); Y=H@M+M@H.T;Y[8:,8:]+=corr(M[8:,8:]);return Y.ravel()
    if m==5:
        A=np.zeros((m,m,L,L))
        for col,(i,j) in enumerate(ij):
            occ=np.bincount([i,j],minlength=m)
            for k0 in range(m):
                if occ[k0]==0:continue
                q=occ.copy();q[k0]-=1
                for i0 in range(m):
                    amp=np.sqrt(occ[k0]*(q[i0]+1));u0=q.copy();u0[i0]+=1;out=tuple(np.repeat(np.arange(m),u0));A[i0,k0,ij.index(out),col]=amp
        direct=np.einsum('ilkj,ikac,ljbd->abcd',cross.reshape(m,m,m,m),A,A,optimize=True).reshape(L*L,L*L)
        probe=np.arange(L*L,dtype=float).reshape(L,L)/(L*L)
        assert np.linalg.norm(direct@probe.ravel()-corr(probe).ravel())<1e-12
        V=B.T@B/4;four=direct+np.kron(V,np.eye(L))+np.kron(np.eye(L),V)
        g=np.linalg.eigvalsh(four)[0];print('quartic-only lowest-shell shift',n,g,'occupation-check',np.linalg.norm(direct@probe.ravel()-corr(probe).ravel()),flush=True)
        assert g<0
    rng=np.random.default_rng(812);a,b=rng.normal(size=(2,l*l));assert abs(a@mv(b)-b@mv(a))<1e-9
    H2=LinearOperator((l*l,l*l),matvec=mv,dtype=float)
    ev,v=eigsh(H2,k=4,which='SA',tol=2e-11,v0=rng.normal(size=l*l));i=np.argmin(ev);e=ev[i];v=v[:,i];M=v.reshape(l,l);res=np.linalg.norm(mv(v)-e*v)
    p3=(np.sum(M[:4,:]**2)+np.sum(M[:,:4]**2))/2;p5=(np.sum(M[4:8,:]**2)+np.sum(M[:,4:8]**2))/2
    mask=abs(ev-e)<1e-8;V=v if sum(mask)==1 else None
    print('sequential shell',n,m,'dimension',l*l,'pair product E',base,'with cross E',e,'shift',e-base,'free four threshold',4*Wm.min(),'cross one-one min',np.linalg.eigvalsh(cross)[0],'hidden marginal P3 P5',p3,p5,'residual',res,'four lowest',ev.tolist(),flush=True)
    assert res<1e-8 and e<=2*min(h)+1e-10 and abs(np.sum(M*M)-1)<1e-10
print('PASS conditional two-sign projected Hamiltonian; no selected physical state or quantization')
# Proposed compact internal-clock rotor completion. The coupling is a declared extension.
# No electric energy coefficient enters the initial flux response below.
i,j=np.triu_indices(len(w));A=T[:,i,j]*np.sqrt(np.where(i==j,2.,4.));C=A.T@A;C/=np.linalg.norm(C)
# C is the coefficient of two + and two - particles all at one site.
# A local hop of mode l sends one particle to an empty neighbor. Its annihilation
# action on symmetric normalized two-particle states has the sqrt occupation factor.
L=len(i);one=np.zeros((len(w),len(w),L));lookup={tuple(x):k for k,x in enumerate(zip(i,j))}
for k,(a,b) in enumerate(zip(i,j)):
 if a==b:one[a,a,k]=np.sqrt(2.)
 else:one[a,b,k]=one[b,a,k]=1.
assert np.linalg.norm(np.einsum('abk,abl->kl',one,one)-2*np.eye(L))<1e-12
plus=np.einsum('abk,kl->abl',one,C,optimize=True);minus=np.einsum('abk,lk->abl',one,C,optimize=True)
assert abs(np.linalg.norm(plus)**2-2)<1e-12 and abs(np.linalg.norm(minus)**2-2)<1e-12
# E_x-E_{x-1}=charge_x. One hop of charge sign from x to x+dir shifts one oriented rotor.
checks=0
for x in range(N):
 for step in [-1,1]:
  y=(x+step)%N;edge=x if step==1 else y
  for sign in [-1,1]:
   q=np.zeros(N,dtype=int);q[x]-=sign;q[y]+=sign;flux=np.zeros(N,dtype=int);flux[edge]=-step*sign
   assert np.array_equal(flux-np.roll(flux,1),q) and flux@flux==1;checks+=1
# All one-hop final occupations identify the initial site and hopped sign/direction.
# Four direction/sign blocks each have norm^2=2 r^4. Uniform source over sites cancels N.
coef=2*r**4*(np.linalg.norm(plus)**2+np.linalg.norm(minus)**2)
print('exact Gauss one-hop cases',checks,'annihilation norms',np.linalg.norm(plus)**2,np.linalg.norm(minus)**2)
print('initial flux sum E^2 / t^2',coef,'second derivative',2*coef,'expected',8*r**4)
assert abs(coef-8*r**4)<1e-11
print('PASS: initial gauge-invariant local contact emission in compact rotor extension')
