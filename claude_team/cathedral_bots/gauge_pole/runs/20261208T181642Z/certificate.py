#!/usr/bin/env python3
"""Q161 compact gauge vacuum search and exact charge-paired toron branch.
2026-12-08 18:16:42 UTC. LOCAL COMPUTE; manager independent reproduction requested.
No gate closure, no measured input, no target coupling, no /64, no inserted Delta.
kappa=0 and 1/200 are investigator-selected sensitivity controls, not selected physics.

Exact theorem: for rectangular AP-time periodic-space grid L, A=D a,
a_i=3*pi*s_i/(2 L_i), s_i=+/-1, local Wilson loops trivial and minimal
charge winding +/-i. The integer map i'=-i-s-e_time mod L gives p'=-p-4a/3.
The q=1 and q=1/3 energies coincide under inversion, their derivatives
are opposite in ratio 3. The Q96 multiplicities 6 and 18 cancel; q=2/3
pairs with itself. This gives exact stationarity for any fixed mass
spectrum where logdet defined, not a selected physical vacuum.
Translation invariance gives zero derivative at every individual link.
The result generalizes the archived phase-conjugation mechanism to
flat, nontrivial winding on arbitrary rectangular lattices.

Provenance: original Q125_NATIVE_WEDGE_CHARGED_COUPLING.py SHA256
3809bcf86f0cecaacbec3e75807801910f259d221be187105eabc426e10fd943;
v61 SHA256 e6bd037ffd706150dd9fe8eeeca8908a7c1a88c71a21f589b7eb05ce93128d75.
Original Q161_THERMODYNAMIC_PHOTON_NATIVE_CERT.py blob
7878722468aa965d675f50757bbbe6df1870f255.
AGENTS a45bff80c17a9ffcfe344ffd61366806e726226d; Claude STATE
dd68baf057d534da9f1b36a4f01bb2ca747f2c00; RESEARCH_STATE leading Q161
entries 91e1c96fdf5cc470174397d83fde377bc05685fd; archived flux theorem
ceb09a3a4ef56605ef80b6ba2b9ec326de2c624d; previous gauge_pole
20261208T141900Z/certificate.py; physical_observables sibling
20261208T125917Z/certificate.py d019ab12dd5b70b7b3cb219cd5e644db93e98b3c.
Read 7 Dec 8 source package report summaries and full native exchange/
Wilson charge report. Prior private checkpoint title search returned
unrelated results; manager BOARD returned 404. No original files edited.

REPRODUCE: OPENBLAS_NUM_THREADS=1 python certificate.py REPO_ROOT
where root contains original Q125/v61 source archive layout. Requires
numpy scipy sympy and inherited original source dependencies. This
publication consolidates four separately executed local scripts
(spectrum.py, vacuum.py, realspace.py, toron.py) into one file; not a
claim that this assembled file has itself been CI-executed.
Output JSON/logs written in current directory. Private checkpoint includes
unmodified local scripts, full numerical arrays, exact logs and source data.

Original per-site action S=-1/(2V) sum_q c_q sum_m Tr log(h_q^2+kappa^2 mu_m).
Uniform h^2=E^2 I, hence S=-2 sum_q c_q mean_p sum_m log(E^2+kappa^2 mu_m).
Full transverse Hessian (not merely uniform variations) uses original
resolvent identity. Source current j is average of complementary two-step
temporal paths of physical length two, conserved at k0=sum(ki)/2.
Compute Gaussian 4*pi/(|k_space|^2 j^* H_T^-1 j), no source normalization
selected to match anything. This is a finite-momentum coefficient, not
an interacting photon pole. Bare term is zero in all executed tests.

CAPTURED LOCAL OUTPUT (all assertions passed, 888 native masses,
196 zero modes, spectral sum 108799.20496127623, original source Ward
orders 1,2 PASS). 48 uniform optimization starts. Each line below gives
nt,n,kappa : action density, norm gradient, min quotient eigenvalue,
negative quotient count, max abs triangle phase, first static inverse.
6,2,.005:
-100212.10543323332,2.367815004213466e-05,.07536404815989665,0,1.570796330108012
-100169.44084492349,3.988418214550603e-06,.016476378746958176,0,1.5708006286833156
-100155.52894207629,1.5527937235038557e-05,.00012955464865882504,0,1.570797146441261
8,4,.005:
-87562.58244796173,3.4283297014024165e-05,.015402344994976423,0,1.3925564946296325e-08,6152.339479821388
-87562.57599756299,9.168055157766478e-07,.003597490472545317,0,1.6598374299230248e-06,6151.94702722228
-87446.1458909005,5.113744753919742e-06,.0014237413784653733,0,5.967416140999352e-07,6355.485967812128
6,2,0:
-100149.5893994809,7.702690903613252e-06,.07598332149728124,0,1.5707963394718452
-100106.83109617425,1.5625937215889766e-05,.1564824886892069,0,1.5707963344166418
-100106.70287522174,5.390222038921676e-07,.047687610571498784,0,1.570821305016952
8,4,0:
-87486.57740948364,3.8787957191046834e-07,.01559529212415428,0,3.715327305068664e-10,6172.760808350026
-87486.5708790002,9.202061906704866e-06,.0036387300840701187,0,1.6799973850074731e-06,6172.363872792827
-86989.0025690106,7.441140322207689e-07,.008246055126486315,0,2.37458799304666,5644.850414882855
Best 6x2 nonflat candidate has A=
[2.356194492559828,-7.068583473705581,-7.068583470399458,8.639379522270634,1.5707960366392353,1.5707960405210404,8.639379519995337,-7.85398190150392,-.7853984437719195,-.78539841621979,-7.853981913937824].
Best 8x4 candidate equals exact flat toron action within roundoff.
Archived Astar is stationary at 6x2 but NT=8 is outside its exact theorem.
Do not interpret its negative modes there as a new counterexample.

Full real-space 528-link computation:
direct action/gradient/gauge -100212.10543323333 5.091258208267391 5.091257747854957 -2.9103830456733704e-11 1.3575936350020028e-11
nonlinear FD 0.01 3860.697872878518 3860.775986792898
nonlinear FD 0.003 3860.7689558476623 3860.775986792898
nonlinear FD 0.001 3860.775235807523 3860.775986792898
unrestricted {'E': -100212.1054245301, 'norm_grad': 0.000670514493002668, 'iterations': 68, 'success': True, 'E_minus_uniform': 8.703224011696875e-06, 'max_gradient': 8.891713842729132e-05}
unrestricted {'E': -100212.10543319432, 'norm_grad': 0.0006327861353986744, 'iterations': 169, 'success': True, 'E_minus_uniform': 3.901368472725153e-08, 'max_gradient': 0.0001343001138280897}
native charge diagonal static inverse 2627.2137286741836
The two unrestricted perturbation relaxations return close to the
best nonflat branch; do not claim global or exact minimization.

Exact flat toron branch kappa=.005, lowest sign among 16:
nt,n,E,grad,min toron,first static inverse (where commensurate)
6,2,-100133.2655141167,1.1456110738695644e-12,.03313593323255404
6,4,-87562.59826353705,1.7209340453279366e-12,.035927272460043014
8,4,-87562.58244796174,6.677289976206115e-13,.015402344705726618,6152.339458718743
12,6,-86895.29640950126,2.423616842413647e-12,5.081010686678594e-05,7478.223803121117
16,8,-86840.44256356929,3.1871418163874002e-12,1.721511182181734e-07,8001.940271634716
24,12,-86833.89301488941,2.1893049175015698e-12,3.326030060682201e-13,8373.388582848787
Full quotient census only n<=4, all positive numerical; larger volumes
only sampled static and zero modes. Last tiny eigenvalue at numerical
precision, no interval positivity claim. At nt=24,n=12 first static
k=.5235987755982988 and min transverse sampled eigenvalue 22.445835300379528.
Max Ward residual of sampled optimized candidates <1e-15.
No global minima, unique physical state, metric, scale or continuum limit
proved. Exact stationary holonomies approach zero with size; stabilization
not uniform. Next: integrate complete compact Haar measure with conserved
Wilson sources, use nonflat branches and toron integration, derive connected
current correlator rather than extrapolating a selected Gaussian saddle.
Manager: independently reproduce, review before any promotion.
"""
import sys,runpy,hashlib,json
from pathlib import Path
from itertools import product
import numpy as np
from scipy.linalg import eigh,null_space
from scipy.optimize import minimize

root=Path(sys.argv[1]); src=next(root.rglob('Q125_NATIVE_WEDGE_CHARGED_COUPLING.py'))
print('Q125 sha256',hashlib.sha256(src.read_bytes()).hexdigest(),flush=True)
d=runpy.run_path(str(src)); S=np.asarray(d['S']); axis=d['axis']; eig=np.array([eigh(x)[1][:,1] for x in S]); HR=np.zeros((444,444),complex); HL=HR.copy()
for i,j,_ in d['links']:
    a,b=d['jfield'][i,j]; w=float(a)+np.sqrt(5)*float(b); u=(np.eye(2)+S[i]@S[j])/np.sqrt(2*(1+axis[i]@axis[j]))
    HR[i,j]=1j*w; HL[i,j]=1j*w*np.vdot(eig[i],u@eig[j]); HR[j,i]=HR[i,j].conjugate(); HL[j,i]=HL[i,j].conjugate()
mu=np.r_[eigh(HR,eigvals_only=True),eigh(HL,eigvals_only=True)]**2
assert len(mu)==888 and sum(mu<1e-12)==196; assert abs(sum(mu)-4*(16896+4608*np.sqrt(5)))<1e-7
v=d['v61']; g,g5=v.gamma_matrices(); r=float(v.R_EXACT); M=float(v.M_EXACT); D=np.array(v.DIRECTIONS); I=np.eye(4)
print('spectrum',len(mu),sum(mu<1e-12),sum(mu),flush=True)
F=g5@np.array([(g[a+1]-r*I)/2 if a<3 else (g[0]-I)/16 for a in range(11)])
B=F.conj().transpose(0,2,1); onsite=(3*r+1-M)*g5
pairs=[(1.,6),(2/3,18),(1/3,18)]; assert abs(sum(q*q*c for q,c in pairs)-16)<1e-12
rng=np.random.default_rng(20261208)
star=np.pi*np.array([.75]*3+[-.25+.75*(-sum(b)) for b in product([0,-1],repeat=3)])
tri=[]
for j,b in enumerate(D[3:],3):
    for i in range(3):
        if b[i+1]==-1:
            l=np.flatnonzero(np.all(D==b+D[i],axis=1))[0]; tri.append(np.eye(11)[j]+np.eye(11)[i]-np.eye(11)[l])
C=np.array(tri); assert len(C)==12 and np.max(abs(C@D))==0
assert np.max(abs(C@star-1.5*np.pi))<1e-12
def grid(nt,n):
    shape=np.array([nt,n,n,n]); ids=np.array(list(np.ndindex(*shape))); return shape,ids,2*np.pi*(ids+[.5,0,0,0])/shape
def evals(eu):
    X=onsite+np.einsum('pj,jab->pab',eu,F)+np.einsum('pj,jab->pab',eu.conj(),B)
    return X,np.einsum('pab,pba->p',X,X).real/4
def compressed(k):
    m=k*k*mu; _,ix=np.unique(np.round(m,12),return_inverse=True); w=np.bincount(ix); mm=np.bincount(ix,weights=m)/w; assert np.max(abs(m-mm[ix]))<1e-11
    return mm,w
def obj(A,pD,mm,w):
    val=0.; grad=np.zeros(11)
    for q,c in pairs:
        eu=np.exp(1j*(pD+q*A)); X,E=evals(eu); den=E[:,None]+mm
        if np.min(den)<1e-20: return 1e100,np.zeros(11)
        J=1j*q*(eu[:,:,None,None]*F-eu.conj()[:,:,None,None]*B)
        dE=np.einsum('pab,pjba->pj',X,J).real/2
        val-=2*c*np.mean(np.log(den)@w); grad-=2*c*np.mean(((1/den)@w)[:,None]*dE,axis=0)
    return val,grad
def hessian(A,shape,ids,pD,mm,w,mode):
    k=2*np.pi*np.array(mode)/shape; idx=np.ravel_multi_index(((ids+mode)%shape).T,shape); H=np.zeros((11,11),complex)
    for q,c in pairs:
        eu=np.exp(1j*(pD+q*A)); ev=eu[idx]; X,ex=evals(eu); Y=X[idx]; inv=1/(ex[:,None]+mm); prod=inv*inv[idx]; aa=prod@w; bb=prod@(w*mm); gam=inv@w
        J=1j*q*(F[None]*eu[:,:,None,None]-B[None]*ev.conj()[:,:,None,None]); W=-q*q*(F[None]*eu[:,:,None,None]+B[None]*eu.conj()[:,:,None,None]); T=Y[:,None]@J@X[:,None]
        H+=c*(np.einsum('p,pjab,pkab->jk',aa,T,J.conj(),optimize=True)-np.einsum('p,pjab,pkab->jk',bb,J,J.conj(),optimize=True))/len(ids)
        H[np.diag_indices(11)]-=c*np.einsum('p,pab,pjba->j',gam,X,W)/len(ids)
    assert np.max(abs(H-H.conj().T))<1e-7
    return (H+H.conj().T)/2
def source(k):
    jstar=np.zeros(11,complex)
    for b in range(3,11):
        comp=np.flatnonzero(np.all(D==np.array([2,-1,-1,-1])-D[b],axis=1))[0]
        jstar[b]+=1/16;jstar[comp]+=np.exp(-1j*D[b]@k)/16
    return jstar.conj()
def audit(A,shape,ids,pD,mm,w):
    minval=float('inf'); neg=0; ward=0; zero=0; worst=None; charges=[]; tor=None
    for mode in ids:
        other=(-mode)%shape
        if tuple(mode)>tuple(other):continue
        H=hessian(A,shape,ids,pD,mm,w,mode); k=2*np.pi*mode/shape
        if mode.any():
            gv=1-np.exp(-1j*D@k); ward=max(ward,np.linalg.norm(H@gv)/(np.linalg.norm(H)*np.linalg.norm(gv))); N=null_space(gv.conj()[None]); Hq=N.conj().T@H@N
        else: N=np.eye(11); Hq=H;tor=np.linalg.eigvalsh(Hq).tolist()
        ev=np.linalg.eigvalsh(Hq); mul=1 if np.array_equal(mode,other) else 2
        neg+=int(sum(ev<-1e-6))*mul;zero+=int(sum(abs(ev)<=1e-6))*mul
        if ev[0]<minval: minval=float(ev[0]);worst=mode.tolist()
        if mode[0]*2*shape[1]==mode[1]*shape[0] and mode[1]>0 and not mode[2:].any() and ev[0]>1e-6:
            j=source(k); assert abs(np.vdot(j,gv))<1e-12; b=N.conj().T@j; response=np.vdot(b,np.linalg.solve(Hq,b)).real; charges.append({'mode':mode.tolist(),'alpha_inv_Gaussian':float(4*np.pi/(k[1]**2*response))})
    assert ward<1e-10
    return dict(min=minval,worst=worst,negative=neg,extra_zero=zero,ward=ward,toron_eigenvalues=tor,static=charges)
def uniform_search():
    out=[]
    for nt,n,kappa in [(6,2,.005),(8,4,.005),(6,2,0),(8,4,0)]:
        shape,ids,p=grid(nt,n); pd=p@D.T; mm,w=compressed(kappa)
        fun=lambda a:obj(a,pd,mm,w)
        eps=1e-6; A=rng.uniform(-np.pi,np.pi,11); unit=rng.normal(size=11); unit/=np.linalg.norm(unit)
        fd=(fun(A+eps*unit)[0]-fun(A-eps*unit)[0])/(2*eps); grad=fun(A)[1]@unit; assert abs(fd-grad)<1e-4*max(1,abs(grad))
        fdH=np.column_stack([(fun(A+eps*v)[1]-fun(A-eps*v)[1])/(2*eps) for v in np.eye(11)])
        H=hessian(A,shape,ids,pd,mm,w,np.zeros(4,int)); assert np.linalg.norm(fdH-H)/np.linalg.norm(H)<1e-7
        starts=[star,np.zeros(11)]+[rng.uniform(-3*np.pi,3*np.pi,11) for _ in range(10)]
        sols=[]
        for x in starts:
            res=minimize(fun,x,jac=True,method='BFGS',options={'gtol':1e-6,'maxiter':500}); a=(res.x+3*np.pi)%(6*np.pi)-3*np.pi
            E,gr=fun(a); assert abs(E-fun(-a)[0])<1e-7; assert abs(E-fun(a+6*np.pi*np.eye(11)[0])[0])<1e-7
            sols.append(dict(E=float(E),grad=float(np.linalg.norm(gr)),A=a.tolist(),triangle=np.angle(np.exp(1j*C@a/3)).tolist()))
        sols.sort(key=lambda x:x['E']); candidates=[]
        for row in sols:
            if row['grad']>1e-3 or any(abs(row['E']-x['E'])<1e-5 for x in candidates):continue
            row['audit']=audit(np.array(row['A']),shape,ids,pd,mm,w); candidates.append(row); print('candidate',nt,n,kappa,json.dumps(row),flush=True)
            if len(candidates)>=3:break
        E,gr=fun(star); starrow=dict(E=float(E),grad=float(np.linalg.norm(gr)),audit=audit(star,shape,ids,pd,mm,w));print('star',nt,n,kappa,json.dumps(starrow),flush=True)
        out.append(dict(nt=nt,n=n,kappa=kappa,starts=sols,candidates=candidates,star=starrow,flat=float(fun(np.zeros(11))[0])));Path('results.json').write_text(json.dumps(out,indent=2))
    return out
def realspace(out):
    shape,ids,p=grid(6,2); V=len(ids); pd=p@D.T; mm,w=compressed(.005)
    end=(ids[:,None,:]+D)%shape; dst=np.ravel_multi_index(end.transpose(2,0,1),shape); signs=np.where(ids[:,None,0]+D[:,0]>=shape[0],-1,1)
    ix=4*np.arange(V)[:,None,None,None]+np.arange(4)[None,None,:,None]; iy=4*dst[:,:,None,None]+np.arange(4)[None,None,None,:]
    ix=np.broadcast_to(ix,(V,11,4,4)); iy=np.broadcast_to(iy,(V,11,4,4)); H0=np.kron(np.eye(V),onsite)
    def operator(a,q):
        hop=signs[:,:,None,None]*np.exp(1j*q*a)[:,:,None,None]*F
        H=H0.copy(); np.add.at(H,(ix,iy),hop);np.add.at(H,(iy,ix),hop.conj());return H,hop
    def direct(a,check_sign=False):
        A=a.reshape(V,11); val=0.;grad=np.zeros_like(A)
        for q,c in pairs:
            H,hop=operator(A,q); assert np.max(abs(H-H.conj().T))<1e-12
            e,U=eigh(H,check_finite=False);den=e[:,None]**2+mm; assert np.min(den)>1e-20
            val-=c*.5*np.sum(np.log(den)@w)/V
            gg=-e*((1/den)@w); G=(U*gg)@U.conj().T
            grad+=c*2*np.real(np.sum(G[iy,ix]*(1j*q*hop),axis=(2,3)))/V
            if check_sign:
                other=eigh(operator(A,-q)[0],eigvals_only=True,check_finite=False)
                assert np.max(abs(np.sort(e**2)-np.sort(other**2)))<1e-9
        return val,grad.ravel()
    a0=np.array(out[0]['candidates'][0]['A']); a=np.tile(a0,(V,1)); rg=np.random.default_rng(811)
    E,G=direct(a.ravel(),True); assert abs(E-obj(a0,pd,mm,w)[0])<1e-7
    u=rg.normal(size=a.shape); u/=np.linalg.norm(u); x=a+.15*rg.normal(size=a.shape)
    eps=1e-5; e,g=direct(x.ravel(),True); fd=(direct((x+eps*u).ravel())[0]-direct((x-eps*u).ravel())[0])/(2*eps); an=g@u.ravel(); assert abs(fd-an)<1e-4*max(1,abs(an))
    gauge=rg.normal(size=V); shifted=x+gauge[:,None]-gauge[dst]; Eg,Gg=direct(shifted.ravel()); assert abs(Eg-e)<1e-8 and np.linalg.norm(Gg-g)<1e-8
    print('direct action/gradient/gauge',E,fd,an,Eg-e,float(np.linalg.norm(Gg-g)),flush=True)
    mode=np.array([1,0,0,0]); k=2*np.pi*mode/shape; v=np.cos(ids@k)[:,None]*np.eye(11)[0]; H=hessian(a0,shape,ids,pd,mm,w,mode); target=H[0,0].real/2
    for eps in [.01,.003,.001]:
        actual=(direct((a+eps*v).ravel())[0]+direct((a-eps*v).ravel())[0]-2*E)/eps**2
        print('nonlinear FD',eps,actual,target,flush=True)
    starts=[a+.15*rg.normal(size=a.shape),a+.8*rg.normal(size=a.shape)]; rows=[]
    for start in starts:
        res=minimize(direct,start.ravel(),jac=True,method='L-BFGS-B',options={'gtol':1e-5,'ftol':1e-13,'maxiter':200,'maxcor':20}); b=res.x.reshape(V,11); ev,gr=direct(res.x,True); row={'E':float(ev),'norm_grad':float(np.linalg.norm(gr)),'iterations':int(res.nit),'success':bool(res.success),'E_minus_uniform':float(ev-E),'max_gradient':float(np.max(abs(gr)))}; rows.append(row); print('unrestricted',row,flush=True);np.save('realspace_min'+str(len(rows))+'.npy',b)
    k=np.array([np.pi,np.pi,np.pi,0]); mode=np.array([3,1,1,0]); H=hessian(a0,shape,ids,pd,mm,w,mode); gv=1-np.exp(-1j*D@k)
    N=null_space(gv.conj()[None]); j=source(k); assert abs(np.vdot(j,gv))<1e-12; Hq=N.conj().T@H@N; b=N.conj().T@j; assert np.linalg.eigvalsh(Hq)[0]>0; inv=4*np.pi/(2*np.pi**2*np.vdot(b,np.linalg.solve(Hq,b)).real); print('native charge diagonal static inverse',inv,flush=True)
    Path('realspace_results.json').write_text(json.dumps(rows,indent=2))
def toron():
    rows=[]
    for nt,n in [(6,2),(6,4),(8,4),(12,6),(16,8),(24,12)]:
        shape,ids,p=grid(nt,n); pd=p@D.T; mm,w=compressed(.005)
        cand=[]
        for sign in product([-1,1],repeat=4):
            ix=(-ids-np.array(sign)-np.array([1,0,0,0]))%shape
            assert len(set(map(tuple,ix)))==len(ids)
            assert np.all((ids+ix+np.array(sign)+np.array([1,0,0,0]))%shape==0)
            A=D@(3*np.pi*np.array(sign)/(2*shape)); assert np.max(abs(C@A))<1e-12
            E,g=obj(A,pd,mm,w); assert np.linalg.norm(g)<1e-7
            cand.append((E,sign,A,float(np.linalg.norm(g))))
        E,sign,A,gr=min(cand,key=lambda x:x[0]); row=dict(nt=nt,n=n,E=float(E),sign=sign,grad=gr,energy_spread=float(max(x[0] for x in cand)-E),flat=float(obj(np.zeros(11),pd,mm,w)[0]))
        if n<=4:row['full']=audit(A,shape,ids,pd,mm,w)
        row['toron']=np.linalg.eigvalsh(hessian(A,shape,ids,pd,mm,w,np.zeros(4,int))).tolist(); row['static']=[]
        for j in range(1,min(3,n)):
            if nt*j%(2*n):continue
            mode=np.array([nt*j//(2*n),j,0,0]); k=2*np.pi*mode/shape; H=hessian(A,shape,ids,pd,mm,w,mode); gv=1-np.exp(-1j*D@k); N=null_space(gv.conj()[None]); Hq=N.conj().T@H@N; ev=np.linalg.eigvalsh(Hq); jv=source(k); assert abs(np.vdot(jv,gv))<1e-12; b=N.conj().T@jv; row['static'].append(dict(k=float(k[1]),min=float(ev[0]),inv=float(4*np.pi/(k[1]**2*np.vdot(b,np.linalg.solve(Hq,b)).real)) if ev[0]>0 else None))
        rows.append(row); print(json.dumps(row),flush=True);Path('toron_results.json').write_text(json.dumps(rows,indent=2))
if __name__=='__main__':
    result=uniform_search()
    realspace(result)
    toron()
