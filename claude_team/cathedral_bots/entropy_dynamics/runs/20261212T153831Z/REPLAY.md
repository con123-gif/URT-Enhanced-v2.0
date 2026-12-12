# Executable replay — Cathedral entropy dynamics, 20261212T153831Z

Save each fenced Python file under the indicated filename in one directory. Obtain `nov7.py` from the public original source path `research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py`, blob `7f21bb5e0dc44ab0ba6a7b84106e344f8c092348`, SHA256 `5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd`. For the nine new executable scripts, run `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u <file> nov7.py`. Python with NumPy 2.3.5, SciPy 1.17.0, SymPy and mpmath. Fixed twist, free canonical ensemble diagnostic; no physical temperature or target inputs. Prior helpers are included as required import prefixes. For the ad hoc relative test, adjust the nov7.py pathname to the local copy. Logs may repeat setup diagnostics because scripts import the spectrum calculation. See REPORT.md for evidence grading and interpretation.

## entropy_native_thermal_spectrum.py

```python
#!/usr/bin/env python3
"""Full all-five native 190/H64/24 fixed-twist coordinate Fock extension.
Vacuum-subtracted neutral thermal trace, literal vs normal H4, full
counterrotating torque spectral weight at second order. beta/g diagnostic.
No physical temperature/time or selected quantization claimed."""
from entropy_compact_trace import *
from scipy.special import roots_legendre
import time

theta=2*pi/s['phi']**2
kg=np.maximum(np.linalg.eigvalsh(KN),0.)
kh=np.maximum(np.linalg.eigvalsh(H),0.)
kk=2*pi*np.arange(N)/N
shift1=4*R*np.sin((kk-theta)/2)**2;shift2=4*R*np.sin((kk-2*theta)/2)**2
allz=np.sqrt(kg[None,:]+shift1[:,None]);ally=np.sqrt(kh[None,:]+shift2[:,None])
total_freq=np.r_[allz.ravel(),ally.ravel()];total_charge=np.r_[np.ones(allz.size),2*np.ones(ally.size)]
print('full geometry/history complex oscillators',allz.size,ally.size,'min freq',allz.min(),ally.min(),
      'vacuum free energy complex normalization',total_freq.sum(),'clock theta',theta,flush=True)
# Source-active spectral blocks of exact native vertex stiffness.
kv,ev=eigh(KN[np.ix_(iv,iv)]);V0=Fz@ev
groups=[];i=0
while i<len(kv):
    j=i+1
    while j<len(kv) and abs(kv[j]-kv[i])<1e-9:j+=1
    Z=V0[:,i:j];M0=Z@Z.T
    if np.linalg.norm(Z)>1e-8:groups.append((kv[i],M0,j-i))
    else:assert np.linalg.norm(M0)<1e-13
    i=j
lev=np.array([a[0] for a in groups]);BB=np.array([a[1] for a in groups]);nb=len(lev)
Ps=np.array([P3,P5]);wz=np.sqrt(lev[None,:]+shift1[:,None]);wy=np.sqrt(np.array([18.,16.])[None,:]+shift2[:,None])
assert np.max(abs(BB.sum(0)-Fz@Fz.T))<1e-10
print('active spectral blocks',[(float(a),r) for a,b,r in groups],'nb',nb,'source reconstruction residual',np.max(abs(BB.sum(0)-Fz@Fz.T)),flush=True)
Gram=np.einsum('sfg,ifg,jfg->sij',Ps,BB,BB,optimize=True)
print('unweighted triple Gram min/max',Gram.min(),Gram.max(),'sum by hidden',Gram.sum((1,2)),flush=True)
assert Gram.min()>-1e-9;Gram=np.maximum(Gram,0.)
k1,k2,i1,i2,ss=np.meshgrid(np.arange(N),np.arange(N),np.arange(nb),np.arange(nb),np.arange(2),indexing='ij')
mm=(k1+k2)%N
W=Gram[ss,i1,i2]/(N*wz[k1,i1]*wz[k2,i2]*wy[mm,ss])
keep=W>1e-19
W=W[keep];k1=k1[keep];k2=k2[keep];i1=i1[keep];i2=i2[keep];ss=ss[keep];mm=mm[keep]
a=wz[k1,i1];b=wz[k2,i2];c=wy[mm,ss]
ix1=k1*nb+i1;ix2=k2*nb+i2;iy=mm*2+ss
D=[];signs=[]
for x in (-1,1):
    for y in (-1,1):
        d=c+x*a+y*b;sg=np.where(d>=0,1,-1)
        D.append(abs(d));signs.append(np.stack((sg*x,sg*y,sg)))
D=np.array(D);signs=np.array(signs)
print('native compressed ordered triple count',len(W),'positive-sign pair count',D.size,'gap extrema',D.min(),D.max(),flush=True)
Mv=np.einsum('ki,ifg->fg',1/wz,BB)/N
V4=N/2*np.sum(Ph*Mv**2);V3=-np.sum(W/(a+b+c))
print('exact-order full free vacuum coefficients H4 literal',V4,'cubic second order',V3,'literal vacuum coeff',V4+V3,'normal vacuum coeff',V3,flush=True)

def occ(w,beta,q,psi):
    t=np.exp(-beta*w+1j*q*psi)
    return t/(1-t)

def spec(beta,psi):
    nz=occ(wz,beta,1,psi).ravel();ny=occ(wy,beta,2,psi).ravel()
    out=np.empty_like(D)
    for j,sg in enumerate(signs):
        # z(t) z†(0) uses charge + fugacity in its decaying
        # particle; y†(t)y(0) the opposite. Reverse sign triple
        # is Boltzmann detailed balance times complex conjugation.
        f=np.where(sg[0]>0,1+nz[ix1],nz[ix1].conj())
        h=np.where(sg[1]>0,1+nz[ix2],nz[ix2].conj())
        g0=np.where(sg[2]>0,1+ny[iy].conj(),ny[iy])
        out[j]=W*(f*h*g0).real
    temp=2*nz.real.reshape(wz.shape)
    MT=Mv+np.einsum('ki,ifg->fg',temp/wz,BB)/N
    delta=MT-Mv
    qlit=N/2*np.sum(Ph*MT**2);qnorm=N/2*np.sum(Ph*delta**2)
    contact=N*np.sum(Ph*Mv*delta)
    assert abs(qlit-qnorm-V4-contact)<1e-8
    return out,qlit,qnorm,contact,MT

def independent_corr(beta,psi,tau):
    # Independent spacetime Wick contraction via Fourier transform.
    nz=occ(wz,beta,1,psi);ny=occ(wy,beta,2,psi)
    gz=(np.exp(-tau*wz)*(1+nz)+np.exp(tau*wz)*nz.conj())/wz
    gy=(np.exp(-tau*wy)*(1+ny)+np.exp(tau*wy)*ny.conj())/wy
    g0=np.fft.ifft(np.einsum('ki,ifg->kfg',gz,BB,optimize=True),axis=0)
    y0=np.fft.ifft(np.einsum('ks,sfg->kfg',gy,Ps,optimize=True),axis=0)
    return N*np.sum((y0.conj()*g0*g0).real)

def kfac(beta):
    return np.where(D>1e-14,2*(-np.expm1(-beta*D))/np.maximum(D,1e-300),2*beta)
for beta,psi,tau in ((1.,.021,.27),(2.,.13,.94),(4.,0.,1.5)):
    S,*_=spec(beta,psi)
    c0=np.sum(S*(np.exp(-tau*D)+np.exp(-(beta-tau)*D)))
    c1=independent_corr(beta,psi,tau)
    print('independent Wick spectral vs Fourier',beta,psi,tau,c0,c1,'abs residual',abs(c0-c1),flush=True)
    assert abs(c0-c1)<1e-8

def quadrature(beta,order):
    t=np.exp(-beta*total_freq);om=-np.expm1(-beta*total_freq)
    coeff=4*t/om**2
    var=np.sum(.5*coeff*total_charge**2)
    # exact even Fourier integral on [0,pi], resolve narrow neutrality peak.
    width=1/np.sqrt(var)
    endpoints=[0.,min(width,pi)]
    while endpoints[-1]<pi:endpoints.append(min(2*endpoints[-1],pi))
    xx,ww=roots_legendre(order);pp=[];wt=[]
    for lo,hi in zip(endpoints[:-1],endpoints[1:]):
        pp.extend((hi+lo)/2+(hi-lo)*xx/2);wt.extend((hi-lo)*ww/(2*pi))
    pp=np.array(pp);wt=np.array(wt)
    qq=np.array([0,1,2,5])
    # evaluate free factors first; discard only underflowed weights
    logs=np.array([-np.log1p(coeff*np.sin(total_charge*p/2)**2).sum() for p in pp])
    w=wt*np.exp(logs)
    # analytically controlled tail beyond cutoff, using charge-one
    # monotonicity (charge-two factor cannot increase above 1).
    cutoff=min(12*width,pi);bound=np.exp(-np.log1p(coeff[total_charge==1]*np.sin(cutoff/2)**2).sum())*max(0.,1-cutoff/pi)
    zq=np.cos(pp[:,None]*qq[None,:]).T@w
    vals=np.zeros((4,8));mass=np.zeros_like(D);kf=kfac(beta);ef=np.exp(-beta*D)
    for p,wp in zip(pp,w):
        if wp<1e-100:continue
        # Keep all spectators in free Boltzmann weight.
        fq=wp*np.cos(qq*p)/zq
        n=occ(total_freq,beta,total_charge,p)
        U0=2*np.dot(total_freq,n.real)
        Ezy=2*np.sum(n.real[allz.size:]*total_freq[allz.size:])
        S,qlit,qnorm,contact,MT=spec(beta,p)
        B3=np.sum(S*kf);C3=np.sum(S*(1+ef))
        val=np.array([U0,Ezy,qlit,qnorm,contact,B3,C3,np.sum(S*(np.exp(-beta*D/2)*2))])
        vals+=fq[:,None]*val
        mass+=fq[0]*S
    logZgrand=-2*np.log(om).sum();logZq=logZgrand+np.log(zq)
    U0,Ezy,qlit,qnorm,contact,B3,C3,Cmid=vals.T
    Llit=beta*(-qlit+B3/2+V4+V3)
    Lnorm=beta*(-qnorm+B3/2+V3)
    assert np.max(abs(Llit-Lnorm+beta*contact))<1e-9
    nc=np.min(mass);assert nc>-1e-9
    neg=np.sum(np.maximum(-mass,0));mass=np.maximum(mass,0.)
    # Positive energy spectral measure normalized by total C_J(0).
    Mplus=mass*(1+ef);Norm=Mplus.sum();assert abs(Norm-C3[0])<1e-8
    print('beta/order',beta,order,'nodes',len(pp),'grand charge var',var,'P(Q=0,1,2,5)',zq.tolist(),'charge1 tail upper >12width',bound,'tiny weight clipping mass negative',neg,flush=True)
    print('  logZfree vacuum-sub',logZq.tolist(),'Efree',U0.tolist(),'Sfree',(logZq+beta*U0).tolist(),'history excitation E',Ezy.tolist(),flush=True)
    print('  literal/normal quartic',qlit.tolist(),qnorm.tolist(),'order diff contact',contact.tolist(),'cubic integral',B3.tolist(),'logZ g² coeff literal',Llit.tolist(),'normal',Lnorm.tolist(),flush=True)
    print('  KMS torque/g² variance',4*C3[0],'BKM integrated',4*B3[0],'midpoint',4*Cmid[0],'gap weighted mean',np.sum(Mplus*D)/Norm,'gap second moment',np.sum(Mplus*D**2)/Norm,flush=True)
    # Current spectral histogram of all energy exchanges. No target.
    edges=np.array([0,.1,.5,1.,2.,4.,6.,8.,10.,12.,16.,25.])
    hist=np.histogram(D.ravel(),edges,weights=Mplus.ravel())[0]/Norm
    print('  spectral bins',edges.tolist(),'weights',hist.tolist(),flush=True)
    times=np.array([0.,.1,.25,.5,1.,2.,4.,8.,16.])
    re=[];drop=[]
    for t0 in times:
        re.append(np.sum(Mplus*np.cos(D*t0))/Norm)
        # linear chemical-potential preparation of history Q_y,
        # released under H; χ_Q(0)-χ_Q(t), coefficient of g².
        # Current relation J_ab=i(E_a-E_b)Q_ab; finite D->0 limit.
        fac=np.where(D>1e-12,2*np.sin(.5*D*t0)**2/np.maximum(D**2,1e-300),.5*t0*t0)
        drop.append(4/beta*np.sum(mass*kf*fac))
    print('  sym real-time current C/C0',times.tolist(),re,'linear Q-history release coeff +/- preparation',drop,flush=True)
    return np.r_[logZq,U0,Llit,Lnorm,4*C3[0],4*B3[0]],mass

if __name__=='__main__':
    for beta in (1.,2.,4.,8.):
        t0=time.monotonic();v,m=quadrature(beta,12);v2,m2=quadrature(beta,24)
        print('quadrature refinement max scalar diff',np.max(abs(v-v2)),'spectral L1',np.sum(abs(m-m2)),'wall',time.monotonic()-t0,flush=True)
        assert np.max(abs(v-v2))<1e-5

```

## entropy_thermal_fock_cutoffs.py

```python
#!/usr/bin/env python3
"""Finite canonical coordinate Fock restriction taken from a fixed
native source eigenmode and BOTH hidden quartet directions.
No RWA; literal vs normal H4, vacuum subtraction, charge sectors,
KMS spectral Ward and autonomous release. A diagnostic submodel,
not invariant truncation of all native spatial modes."""
from entropy_native_thermal_spectrum import *
from scipy import sparse
from scipy.linalg import eigh
from scipy.integrate import quad
from itertools import product
from math import sqrt

# Geometrically fixed projection of tetrahedral x dipole on lowest
# source-active dipole stiffness (the secular lowest root 2.38085...).
# This fixes vector without using occupancy/thermal results.
seed=np.zeros(50);name='tetrahedron';geo=g[name]
start=np.where(iv==geo['offset'])[0][0]
seed[start:start+geo['V']]=geo['points'][:,0]/np.linalg.norm(geo['points'][:,0])
kv,ev=eigh(KN[np.ix_(iv,iv)]);target=lev[1];Q=ev[:,abs(kv-target)<1e-8]
v=Q@(Q.T@seed);v/=np.linalg.norm(v)
assert np.linalg.norm(KN[np.ix_(iv,iv)]@v-target*v)<1e-9
fs=(Fz@v)**2
cs=np.array([np.linalg.norm(P@fs)/np.sqrt(N) for P in (P3,P5)])
k0=int(np.argmin(shift1));m0=2*k0%N
omega=np.sqrt(target+shift1[k0]);Omega=wy[m0]
C2=np.dot(cs,cs)
print('restricted native carrier lambda,k,m',target,k0,m0,'omega/Omega',omega,Omega.tolist(),
      'portal coefficients P3,P5',cs.tolist(),'quartic sum c²',C2,flush=True)
assert min(cs)>1e-5
# Basis (a+,a-,b3+,b3-,b5+,b5-), cut weighted total occupations.
q=np.array([1,-1,2,-2,2,-2]);cost=abs(q);freq=np.r_[omega,omega,np.repeat(Omega,2)]
E0free=omega+Omega.sum()
def states(C,Q0):
    a=[]
    def rec(i,rem,charge,pre):
        if i==5:
            n=(Q0-charge)//q[i]
            if n>=0 and n*cost[i]<=rem and charge+n*q[i]==Q0:a.append(tuple(pre+[int(n)]))
            return
        for n in range(rem//cost[i]+1):rec(i+1,rem-n*cost[i],charge+n*q[i],pre+[n])
    rec(0,C,0,[])
    a=np.array(a,dtype=int);a=a[np.argsort(a@cost,kind='stable')]
    assert np.all(a@q==Q0)
    return a
# Monomials use list in order of application, with intermediate
# occupations unrestricted. Hamiltonian only projected at final state.
z=[(0,-1),(1,1)];zd=[(0,1),(1,-1)]
def monprod(*ls):return [tuple(v) for v in product(*ls)]
def matrix(basis,terms,target=None):
    if target is None:target=basis
    tab={tuple(v):i for i,v in enumerate(target)}
    a=[];b=[];c=[]
    for j,ns in enumerate(basis):
        for coef,ops in terms:
            n=ns.copy();val=coef
            for i,sg in ops:
                if sg<0:
                    if n[i]==0:val=0;break
                    val*=sqrt(n[i]);n[i]-=1
                else:n[i]+=1;val*=sqrt(n[i])
            if val:
                i=tab.get(tuple(n))
                if i is not None:a.append(i);b.append(j);c.append(val)
    return sparse.coo_matrix((c,(a,b)),shape=(len(target),len(basis))).tocsr()
h3=[]
for s0 in range(2):
    y=[(2+2*s0,-1),(3+2*s0,1)];yd=[(2+2*s0,1),(3+2*s0,-1)]
    coeff=-cs[s0]/(2*omega*np.sqrt(Omega[s0]))
    h3+= [(coeff,x) for x in monprod(z,z,yd)]+[(coeff,x) for x in monprod(y,zd,zd)]
h4=[(C2/(4*omega**2),x) for x in monprod(z,z,zd,zd)]
sq=[(1/omega,x) for x in monprod(z,zd)]
def matrices(basis,target=None):
    A=matrix(basis,h3,target);B=matrix(basis,h4,target);D=matrix(basis,sq,target)
    if target is None:
        for x in (A,B,D):assert np.max(abs((x-x.T).data),initial=0)<1e-12
    return A,B,D

# Harmonic comparator: complete g² quartic/linear source square >= -sum |y_s|².
# Literal normal order difference c²/omega |z|² - c²/(2omega²).
# Ground and thermal trace bounds use this continuum operator, not cutoff.
def comparator(g0,normal):
    oz=np.sqrt(omega**2-(2*g0*g0*C2/omega if normal else 0.))
    oy=np.sqrt(Omega**2-2.)
    constant=g0*g0*C2/(2*omega**2) if normal else 0.
    return np.r_[oz,oz,np.repeat(oy,2)],oz+oy.sum()+constant
def comp_trace(f0,e0,beta,Q0):
    w=f0[[0,2,4]];ch=np.array([1,2,2]);t=np.exp(-beta*w)
    z=quad(lambda p:np.cos(Q0*p)/np.prod((1-t)**2+4*t*np.sin(ch*p/2)**2),0,pi,epsabs=1e-12,epsrel=1e-12)[0]/pi
    return z*np.exp(-beta*e0)
def cmp_tail(f0,e0,beta,Q0,d):
    # Rigorous ordered tail upper from comparator eigenvalues.
    # Enumerate enough weighted occupation that all first d energies
    # lie below the complement minimum, then subtract exact finite sum.
    M=10
    while True:
        b=states(M,Q0);e=np.sort(e0+b@f0)
        if len(e)>=d and e[d-1]<e0+(M+1)*min(f0/cost):break
        M+=4
    val=comp_trace(f0,e0,beta,Q0)-np.exp(-beta*e[:d]).sum()
    return max(0.,val),M,e[d-1]

def run(C,g0,normal,betas=(1.,2.,4.)):
    print('CUT',C,'coupling marker',g0,'normal',normal,flush=True)
    E={};data={}
    fcmp,ecmp=comparator(g0,normal)
    for Q0 in (0,1,2):
        bs=states(C,Q0);A,B,D=matrices(bs)
        H0=sparse.diags(E0free+bs@freq)
        if normal:B=B-(C2/omega)*D+C2/(2*omega**2)*sparse.eye(len(bs))
        HH=H0+g0*A+g0*g0*B
        energy,U=eigh(HH.toarray())
        E[Q0]=energy;data[Q0]=(bs,A,U,HH)
        print('  Q',Q0,'dim',len(bs),'lowest',energy[:5].tolist(),flush=True)
    Ehi=E[0][0]
    # Ground residual against unprojected operator: H only changes
    # weighted occupation by <=4, so C+4 captures all omitted entries.
    bs,A,U,HH=data[0];ext=states(C+4,0);tab={tuple(v):i for i,v in enumerate(ext)}
    em=np.array([tab[tuple(v)] for v in bs]);psi=np.zeros(len(ext));psi[em]=U[:,0]
    A1,B1,D1=matrices(bs,ext)
    hp=np.zeros(len(ext));hp[em]=(E0free+bs@freq)*U[:,0]
    hp+=g0*(A1@U[:,0])+g0*g0*(B1@U[:,0])
    if normal:hp-=g0*g0*C2/omega*(D1@U[:,0]);hp+=g0*g0*C2/(2*omega**2)*psi
    res=np.linalg.norm(hp-Ehi*psi)
    # Comparator first excitation IN NEUTRAL SECTOR from free weighted
    # modes: a+ a- pair or history pair, or one parent two antiordinary.
    f0=fcmp[0];f3=fcmp[2];f5=fcmp[4]
    E1=ecmp+min(2*f0,2*f3,2*f5,f3+2*f0,f5+2*f0)
    Elo=ecmp
    if Ehi<E1:Elo=max(Elo,Ehi-res**2/(E1-Ehi))
    print('  vacuum comparator',ecmp,'Ritz',Ehi,'residual',res,'Temple lower',Elo,'neutral comparator E1',E1,'width',Ehi-Elo,flush=True)
    bs,A,U,HH=data[0]
    Qy=2*(bs[:,2]-bs[:,3]+bs[:,4]-bs[:,5])
    qmat=U.T@(Qy[:,None]*U);de=E[0][None,:]-E[0][:,None]
    J2=de**2*qmat**2
    # exact projected operator Ward i[H,Qy] only cubic, charge-conserving cut
    jop=(HH@sparse.diags(Qy)-sparse.diags(Qy)@HH)
    check=g0*(A@sparse.diags(Qy)-sparse.diags(Qy)@A)
    assert np.max(abs((jop-check).data),initial=0)<1e-11
    for beta in betas:
        print(' beta',beta,flush=True)
        for Q0 in (0,1,2):
            e=E[Q0];shift=e-Ehi
            z=np.exp(-beta*shift).sum();mu=np.dot(np.exp(-beta*shift),shift)/z
            zcomp=comp_trace(fcmp,ecmp,beta,Q0)*np.exp(beta*Ehi)
            zlo=z*np.exp(beta*(Elo-Ehi))
            tail,M,th=cmp_tail(fcmp,ecmp,beta,Q0,len(e))
            # upper tail may be smaller than fp subtraction noise; report
            # absolute rounding floor separately, no interval certification.
            tail=(tail+2e-13*comp_trace(fcmp,ecmp,beta,Q0))*np.exp(beta*Ehi)
            print('   Q',Q0,'Zcut',z,'Ucut',mu,'Scut',np.log(z)+beta*mu,
                  'global Z bracket',zlo,zcomp,'tail above rank',tail,'tail cutoff M',M,flush=True)
        e=E[0];p=np.exp(-beta*(e-e[0]));p/=p.sum()
        Pdiff=p[:,None]-p[None,:]
        kup=np.zeros_like(de);it=np.triu_indices(len(e),1);kup[it]=2*Pdiff[it]*de[it]*qmat[it]**2
        Bcur=kup.sum();contact=-4*g0*np.dot(p,np.diag(U.T@(A@U)))
        assert abs(Bcur-contact)<1e-9
        var=np.dot(p,J2.sum(1))
        # exact Kubo susceptibility drop under initial small chemical bias
        # χ_Q(0)-χ_Q(t) with p_i-p_j and zero-energy limit finite.
        times=np.array([0,.25,.5,1.,2.,4.,8.])
        drop=[np.sum(kup*np.where(abs(de)>1e-12,
              2*np.sin(de*t/2)**2/np.maximum(de**2,1e-300),t*t/2))/beta for t in times]
        sym=[np.sum(.5*(p[:,None]+p[None,:])*J2*np.cos(de*t))/var if var else 0 for t in times]
        print('   torque equilibrium variance',var,'BKM int',Bcur,'Ward contact',contact,
              'linear release',drop,'sym current',sym,flush=True)
        # exact finite initial ± chemical perturbation under the same H,
        # one diagnostic beta/cut only (no fit), compare linear response.
        if C==10 and beta==2. and g0==1.:
            eps=.01
            e2,U2=eigh(-beta*np.diag(e-e[0])+eps*qmat)
            pp=np.exp(e2-e2.max());pp/=pp.sum();rho=(U2*pp)@U2.T
            me=[np.sum(rho*qmat*np.cos(de*t)) for t in times]
            e2,U2=eigh(-beta*np.diag(e-e[0])-eps*qmat)
            pp=np.exp(e2-e2.max());pp/=pp.sum();rho2=(U2*pp)@U2.T
            me2=[np.sum(rho2*qmat*np.cos(de*t)) for t in times]
            print('   actual +/- prep eps',eps,'history charge expectation',me,me2,
                  'finite-difference linear drop',((np.array(me)[0]-me-np.array(me2)[0]+me2)/(2*eps)).tolist(),flush=True)
    return Ehi,Elo

if __name__=='__main__':
    for C in (6,8,10,12,14):
        for normal in (False,True):run(C,1.,normal)
    # Exact small-g comparison, benchmark leading Wick coefficients.
    for g0 in (.1,.05):run(10,g0,False,betas=(2.,))

```

## entropy_thermal_schur_bounds.py

```python
#!/usr/bin/env python3
"""Complement Schur form bounds for native restricted canonical thermal
trace, and convexity bounds on continuum KMS torque susceptibility.
Harmonic lower comparators and finite-band residual are exact form
inequalities. Numerical matrix eigenvalue evaluations not interval-certified."""
from entropy_thermal_fock_cutoffs import *
from scipy.linalg import eigh

def comps(lam,g0,normal):
    # Quartic fixed at g0², cube independently probed at lam.
    f0=omega**2-(2*g0*g0*C2/omega if normal else 0.)
    fy=Omega**2-2*(lam/g0)**2
    const=g0*g0*C2/(2*omega**2) if normal else 0.
    ff=np.r_[np.sqrt(f0),np.sqrt(f0),np.repeat(np.sqrt(fy),2)]
    diag=np.r_[f0/omega,f0/omega,np.repeat(fy/Omega,2)]
    Ediag=diag[0]+diag[2]+diag[4]+const
    Ecmp=ff[0]+ff[2]+ff[4]+const
    assert min(ff)>0 and min(diag)>0
    return ff,Ecmp,diag,Ediag

def Hblocks(C,Q0,lam,g0,normal):
    bs=states(C,Q0);ext=states(C+4,Q0);tab={tuple(v):i for i,v in enumerate(ext)}
    em=np.array([tab[tuple(v)] for v in bs]);rest=np.setdiff1d(np.arange(len(ext)),em)
    A,B,D=matrices(bs);A1,B1,D1=matrices(bs,ext)
    if normal:B=B-C2/omega*D+C2/(2*omega**2)*sparse.eye(len(bs))
    # offdiagonal identity and free oscillator vanish in complement.
    CC=lam*A1[rest,:]+g0*g0*B1[rest,:]
    if normal:CC-=g0*g0*C2/omega*D1[rest,:]
    HH=sparse.diags(E0free+bs@freq)+lam*A+g0*g0*B
    return HH.toarray(),(CC.T@CC).toarray(),bs

def comp_sorted_tail(ff,Ecmp,Q0,n,beta,M0):
    M=M0
    while True:
        a=states(M,Q0);e=np.sort(Ecmp+a@ff)
        if len(e)>=n and e[n-1]<Ecmp+(M+1)*min(ff/cost):break
        M+=4
    # Ordered first n exactly contained by the energy lower bound.
    # Positive tail sum plus geometric bound (unrestricted charge).
    rem=np.exp(-beta*Ecmp-.5*beta*min(ff/cost)*(M+1))/np.prod(-np.expm1(-.5*beta*ff))
    return e[:n],np.exp(-beta*e[n:]).sum()+rem,M

def bounded(C,Q0,lam,g0,normal,beta):
    ff,ec,fd,ed=comps(lam,g0,normal)
    HH,GG,bs=Hblocks(C,Q0,lam,g0,normal)
    E=eigh(HH,eigvals_only=True);d=len(E)
    comp,tail,M=comp_sorted_tail(ff,ec,Q0,d,beta,C+20)
    # P_perp H P_perp >= b I in original Fock coordinates by
    # diagonal comparison. For chosen L<b use completed block square
    # H >= [A-CC*/(b-L)] direct sum [L I].
    b=ed+(C+1)*min(fd/cost)
    lower=comp.copy();nc=0
    for f in (.3,.5,.7,.85,.95):
        L=E[0]+f*(b-E[0])
        if L>=b or L<=E[0]:continue
        el=eigh(HH-GG/(b-L),eigvals_only=True)
        good=el<L;nc=max(nc,int(good.sum()))
        lower[good]=np.maximum(lower[good],el[good])
    # True E_j <= Ritz, and >= lower for first d with sorted comparator.
    assert np.max(lower-E)<1e-9
    Zlo=np.exp(-beta*E).sum();Zhi=np.exp(-beta*lower).sum()+tail
    assert Zhi>=Zlo-1e-13
    print('bound C,Q,lam,g,normal,beta',C,Q0,lam,g0,normal,beta,
          'dim',d,'comp complement',b,'Schur low count',nc,
          'vac/lowest bracket',lower[0],E[0],'logZ bracket',np.log(Zlo),np.log(Zhi),
          'relative width',Zhi/Zlo-1,'tail bound',tail,'tail enum',M,flush=True)
    return np.log(Zlo),np.log(Zhi),lower[0],E[0]

if __name__=='__main__':
    for C in (8,12,16):
        for normal in (False,True):
            for Q0 in (0,1,2):
                lo,hi,vlo,vhi=bounded(C,Q0,1.,1.,normal,2.)
                if Q0==0:ground=(vlo,vhi)
                print('  vacuum-subtracted logZ interval',lo+2*ground[0],hi+2*ground[1],flush=True)
    # Convex log absolute trace f(lam), fixed quartic. This bounds
    # true untruncated integrated torque by finite differences.
    for normal in (False,True):
        C=16;beta=2.;a=bounded(C,0,1.,1.,normal,beta)
        for h in (.1,.02,.005):
            p=bounded(C,0,1.+h,1.,normal,beta)
            m=bounded(C,0,1.-h,1.,normal,beta)
            low=4/beta*(a[0]-m[1])/h;high=4/beta*(p[1]-a[0])/h
            print('KMS exact-form slope bounds normal',normal,'h',h,'B_J interval',low,high,flush=True)

```

## entropy_thermal_energy_charge.py

```python
#!/usr/bin/env python3
"""Same native free thermal charge projection and interacting leading
energy-flux spectral coefficients; exact normalized hidden charge
distribution via convolution with Chernoff alias check."""
from entropy_native_thermal_spectrum import *
from scipy.special import roots_legendre

def hidden_statistics(beta):
    # Full two complex charge-conjugate gases, 190 and H64 all windings.
    # DFT of charge characteristic functions, with alias upper bound.
    z=allz.ravel();y=ally.ravel();NFFT=8192;grid=2*pi*np.arange(NFFT)/NFFT
    probs=[]
    for freq,q0 in ((z,1),(y,2)):
        rr=np.exp(-beta*freq);om=-np.expm1(-beta*freq);coef=4*rr/om**2
        l=np.empty(NFFT)
        for i in range(0,NFFT,128):
            u=grid[i:i+128]
            l[i:i+128]=-np.log1p(np.sin(q0*u[:,None]/2)**2*coef[None,:]).sum(1)
        p=np.fft.fftshift(np.fft.fft(np.exp(l)).real/NFFT)
        neg=np.sum(np.maximum(-p,0));p=np.maximum(p,0.);p/=p.sum()
        a=.5*beta*min(freq)/q0
        mg=np.sum(2*np.log(om)-np.log1p(-rr*np.exp(a*q0))-np.log1p(-rr*np.exp(-a*q0)))
        alias=2*np.exp(mg-a*NFFT/2)
        print('free charge DFT beta,q',beta,q0,'Chernoff alias bound',alias,'roundoff negative mass',neg,
              'variance',np.dot(p,(np.arange(NFFT)-NFFT//2)**2),flush=True)
        probs.append(p)
    x=np.arange(NFFT)-NFFT//2;p0=probs[0]*probs[1]
    Z=p0.sum();p0/=Z;nz=p0>0
    print('neutral shared hidden charge beta',beta,'P_total0',Z,'Var Q_history',np.dot(p0,x*x),
          'mutual info H(Q_history)',-np.dot(p0[nz],np.log(p0[nz])),'P_Qhistory=0',p0[NFFT//2],
          'P_Qhistory=±2',p0[NFFT//2+2],flush=True)
    # independent analytic neutral moment integral, plus energy variance
    rr=np.exp(-beta*total_freq);coef=4*rr/(-np.expm1(-beta*total_freq))**2
    width=1/np.sqrt(.5*np.dot(coef,total_charge**2));end=[0.,min(width,pi)]
    while end[-1]<pi:end.append(min(2*end[-1],pi))
    xg,wg=roots_legendre(24);out=np.zeros(8)
    for a,b in zip(end[:-1],end[1:]):
        for p,w in zip((a+b)/2+(b-a)*xg/2,(b-a)*wg/(2*pi)):
            ww=w*np.exp(-np.log1p(coef*np.sin(total_charge*p/2)**2).sum())
            if ww<1e-100:continue
            n=occ(y,beta,2,p);mm=2*np.sum(2j*n.imag);vv=8*np.sum((n*(1+n)).real)
            e=2*np.dot(y,n.real);ev=2*np.dot(y*y,(n*(1+n)).real)
            nquart=8*np.sum(occ(wy,beta,2,p).real,axis=0) # 4 deg x 2 charges
            out+=ww*np.r_[1.,vv+(mm*mm).real,e,ev+e*e,nquart,
                           (mm*e).imag,0.]
    out/=out[0]
    print('  independent history VarQ, E, VarE, free P3/P5 excitation counts',out[1],out[2],out[3]-out[2]**2,
          out[4:6].tolist(),'ratio P5 free excitations',out[5]/sum(out[4:6]),'DFT VarQ diff',out[1]-np.dot(p0,x*x),flush=True)
    assert abs(out[1]-np.dot(p0,x*x))<2e-5
    return out

if __name__=='__main__':
    for beta in (1.,2.,4.,8.):
        out=hidden_statistics(beta)
        _,m=quadrature(beta,16)
        ef=np.exp(-beta*D);kf=kfac(beta)
        # Each cubic monomial changes hidden energy by +/- Omega,
        # history charge by +/-2; J_E spectral weight = Omega² C3.
        weight=m*(1+ef)*c[None,:]**2;norm=weight.sum()
        B=np.sum(m*kf*c[None,:]**2)
        times=np.array([0.,.1,.25,.5,1.,2.,4.,8.,16.])
        drop=[];sym=[]
        for t in times:
            fac=np.where(D>1e-12,2*np.sin(D*t/2)**2/np.maximum(D**2,1e-300),.5*t*t)
            drop.append(np.sum(m*kf*fac*c[None,:]**2)/beta)
            sym.append(np.sum(weight*np.cos(D*t))/norm)
        print('ENERGY flux beta',beta,'variance/g²',norm,'integrated KMS/g²',B,
              'mean gap',np.sum(weight*D)/norm,'sym real-time',sym,
              'linear energy release coefficient',drop,
              'relative history energy release / free variance',np.array(drop)/(out[3]-out[2]**2),flush=True)

```

## entropy_thermal_fock_wick_replay.py

```python
#!/usr/bin/env python3
"""Independent restricted-mode neutral Wick versus exact finite-g
Fock and energy-current Ward check (both ordering choices)."""
from entropy_thermal_fock_cutoffs import *

beta=2.;C=14;bs=states(C,0);A,B0,D0=matrices(bs)
e0=E0free+bs@freq;Qy=2*(bs[:,2]-bs[:,3]+bs[:,4]-bs[:,5])
Ey=bs[:,2:]@freq[2:]
# Exact neutral small-mode Wick using all conjugate directions.
ww=np.r_[omega,Omega];qs=np.array([1,2,2]);rr=np.exp(-beta*ww)
w0=cs**2/(omega**2*Omega)
vac4=C2/(2*omega**2);vac3=-np.sum(w0/(2*omega+Omega))
def gpsi(psi):
    n=occ(ww,beta,qs,psi);M=(1+2*n[0].real)/omega;Mv=1/omega
    Z=1/np.prod((1-rr)**2+4*rr*np.sin(qs*psi/2)**2)
    lit=C2*M*M/2;norm=C2*(M-Mv)**2/2
    B3=0.;B3E=0.
    for i in range(2):
        for a in (-1,1):
            for b in (-1,1):
                d=Omega[i]+(a+b)*omega;sg=1 if d>=0 else -1;d=abs(d)
                f=(1+n[0]) if a*sg>0 else n[0].conj()
                h=(1+n[0]) if b*sg>0 else n[0].conj()
                j=(1+n[i+1].conj()) if sg>0 else n[i+1]
                wt=w0[i]*(f*h*j).real
                p=wt*(2*(-np.expm1(-beta*d))/d if d>1e-14 else 2*beta)
                B3+=p;B3E+=p*Omega[i]**2
    return Z*np.array([1.,lit,norm,B3,B3E])
from scipy.integrate import quad_vec
gq=quad_vec(gpsi,0,pi,epsabs=1e-13)[0]/pi
Zexact=gq[0];_,ql,qn,b3,b3E=gq/Zexact
print('restricted exact free neutral logZ excitation',np.log(Zexact),
      'vacuum literal/normal second coeff',vac4+vac3,vac3,
      'logZ second coeff literal',beta*(-ql+b3/2+vac4+vac3),
      'normal',beta*(-qn+b3/2+vac3),'KMS torque/g²',4*b3,'energy/g²',b3E,flush=True)
for nf in (False,True):
    B=B0-C2/omega*D0+C2/(2*omega**2)*sparse.eye(len(bs)) if nf else B0
    for gg in (.2,.1,.05,.025,1.):
        Hm=(sparse.diags(e0)+gg*A+gg*gg*B).toarray();en,U=eigh(Hm)
        shift=en-en[0];p=np.exp(-beta*shift);Z=p.sum();p/=Z
        de=en[None,:]-en[:,None]
        dq=U.T@(Qy[:,None]*U);dy=U.T@(Ey[:,None]*U)
        pd=p[:,None]-p[None,:];it=np.triu_indices(len(en),1)
        bq=2*np.sum(pd[it]*de[it]*dq[it]**2)
        be=2*np.sum(pd[it]*de[it]*dy[it]**2)
        bx=2*np.sum(pd[it]*de[it]*dq[it]*dy[it])
        # Double commutator in original Fock basis from [D,[H,D]].
        ctE=-gg*(Ey[:,None]-Ey[None,:])**2*A.toarray()
        ctQ=-gg*(Qy[:,None]-Qy[None,:])**2*A.toarray()
        rho=(U*p)@U.T
        assert abs(be-np.sum(rho*ctE))<1e-10 and abs(bq-np.sum(rho*ctQ))<1e-10 and abs(bx)<1e-10
        print('normal',nf,'g',gg,'logZ vacuum-sub second quotient',(np.log(Z)-np.log(Zexact))/gg**2,
              'vacuum coeff quotient',(en[0]-E0free)/gg**2,
              'charge BKM/g²',bq/gg**2,'energy BKM/g²',be/gg**2,'mixed KMS',bx,flush=True)
print('finite-g energy Ward and small-g neutral Wick replay complete')

```

## entropy_thermal_entropy_derivative.py

```python
#!/usr/bin/env python3
"""Full neutral thermodynamic derivative at g², same normalized trace.
Differentiates twisted occupations and includes projection covariance."""
from entropy_native_thermal_spectrum import *

def neutral(beta,deriv=True):
    rr=np.exp(-beta*total_freq);coef=4*rr/(-np.expm1(-beta*total_freq))**2
    width=1/np.sqrt(.5*np.dot(coef,total_charge**2));ends=[0.,min(width,pi)]
    while ends[-1]<pi:ends.append(min(2*ends[-1],pi))
    xg,wg=roots_legendre(16);out=np.zeros(8);kf=kfac(beta);ef=np.exp(-beta*D)
    for lo,hi in zip(ends[:-1],ends[1:]):
        for p,w in zip((lo+hi)/2+(hi-lo)*xg/2,(hi-lo)*wg/(2*pi)):
            ww=w*np.exp(-np.log1p(coef*np.sin(total_charge*p/2)**2).sum())
            if ww<1e-100:continue
            zz=occ(total_freq,beta,total_charge,p);u=2*np.dot(total_freq,zz.real)
            nz=occ(wz,beta,1,p).ravel();ny=occ(wy,beta,2,p).ravel()
            dz=-(wz.ravel()*nz*(1+nz));dy=-(wy.ravel()*ny*(1+ny))
            MT=Mv+np.einsum('ki,ifg->fg',2*nz.real.reshape(wz.shape)/wz,BB)/N
            MD=np.einsum('ki,ifg->fg',2*dz.real.reshape(wz.shape)/wz,BB)/N
            ql=N/2*np.sum(Ph*MT**2);qn=N/2*np.sum(Ph*(MT-Mv)**2)
            qld=N*np.sum(Ph*MT*MD);qnd=N*np.sum(Ph*(MT-Mv)*MD)
            B3=0.;B3d=0.
            for i,sg in enumerate(signs):
                f=np.where(sg[0]>0,1+nz[ix1],nz[ix1].conj())
                h=np.where(sg[1]>0,1+nz[ix2],nz[ix2].conj())
                g0=np.where(sg[2]>0,1+ny[iy].conj(),ny[iy])
                A=W*(f*h*g0).real
                B3+=np.sum(kf[i]*A)
                if deriv:
                    df=np.where(sg[0]>0,dz[ix1],dz[ix1].conj())
                    dh=np.where(sg[1]>0,dz[ix2],dz[ix2].conj())
                    dg=np.where(sg[2]>0,dy[iy].conj(),dy[iy])
                    Ad=W*(df*h*g0+f*dh*g0+f*h*dg).real
                    B3d+=np.sum(kf[i]*Ad+2*ef[i]*A)
            f=np.array([-ql+B3/2+V4+V3,-qn+B3/2+V3])
            df=np.array([-qld+B3d/2,-qnd+B3d/2])
            out+=ww*np.r_[1.,u,f,df,f*u]
    out/=out[0];f=out[2:4];df=out[4:6]-out[6:8]+f*out[1]
    L=beta*f
    return L, -f-beta*df, -beta**2*df

if __name__=='__main__':
    for beta in (1.,2.,4.,8.):
        L,U,S=neutral(beta)
        h=.001*beta
        FD=-(neutral(beta+h,False)[0]-neutral(beta-h,False)[0])/(2*h)
        print('beta',beta,'logZ g² literal/normal',L.tolist(),'excitation energy g²',U.tolist(),
              'entropy g²',S.tolist(),'finite-difference U',FD.tolist(),
              'FD error',np.max(abs(FD-U)),flush=True)

```

## entropy_thermal_hidden_dressing.py

```python
#!/usr/bin/env python3
"""Native all-winding hidden quartet occupation derivatives, literal
and normal at g². Distinguish vacuum virtual quanta from excitations."""
from entropy_native_thermal_spectrum import *

vocc=np.array([np.sum((W/(a+b+c)**2)[ss==s0]) for s0 in range(2)])
print('vacuum dressed parent number/g²',vocc.tolist(),'P5 fraction of virtual parent quanta',vocc[1]/vocc.sum(),flush=True)
def dk(beta):
    z=beta*D;ans=np.empty_like(z);sm=z<.001
    ans[sm]=beta**2*(-1+2*z[sm]/3-z[sm]**2/4+z[sm]**3/15-z[sm]**4/72)
    ans[~sm]=2*(np.exp(-z[~sm])*z[~sm]+np.expm1(-z[~sm]))/D[~sm]**2
    return ans

def derivative(beta):
    rr=np.exp(-beta*total_freq);co=4*rr/(-np.expm1(-beta*total_freq))**2
    w0=1/np.sqrt(.5*np.dot(co,total_charge**2));ends=[0.,min(w0,pi)]
    while ends[-1]<pi:ends.append(min(2*ends[-1],pi))
    q,w=roots_legendre(16);kf=kfac(beta);kd=dk(beta)
    # N_s probe shifts parent energy but preserves coordinate matrix
    # elements/normal ordering reference; this is number, not strain.
    out=np.zeros(9)
    for lo,hi in zip(ends[:-1],ends[1:]):
        for p,wt in zip((lo+hi)/2+(hi-lo)*q/2,(hi-lo)*w/(2*pi)):
            ww=wt*np.exp(-np.log1p(co*np.sin(total_charge*p/2)**2).sum())
            if ww<1e-100:continue
            nz=occ(wz,beta,1,p).ravel();ny=occ(wy,beta,2,p).ravel()
            ns=8*ny.real.reshape(wy.shape).sum(0)
            S,ql,qn,*_=spec(beta,p);B3=np.sum(S*kf)
            dl=np.zeros(2)
            nyD=-beta*ny*(1+ny)
            for i,sg in enumerate(signs):
                f=np.where(sg[0]>0,1+nz[ix1],nz[ix1].conj())
                h=np.where(sg[1]>0,1+nz[ix2],nz[ix2].conj())
                dg=np.where(sg[2]>0,nyD[iy].conj(),nyD[iy])
                ap=W*(f*h*dg).real
                d0=ap*kf[i]+S[i]*kd[i]*sg[2]
                for s0 in range(2):dl[s0]+=.5*np.sum(d0[ss==s0])
            F=np.array([-ql+B3/2,-qn+B3/2])
            # separate f correlation from extra term using sums below
            if 'fagg' not in locals():fagg=np.zeros((2,2));sagg=np.zeros(2)
            fagg+=ww*np.outer(F,ns);sagg+=ww*F
            out+=ww*np.r_[1.,ns,dl,np.zeros(4)]
    z=out[0];out/=z;fagg/=z;sagg/=z
    ns=out[1:3];dl=out[3:5]
    nd=-dl[None,:]+beta*(fagg-sagg[:,None]*ns[None,:])
    print('beta',beta,'free P3/P5 number',ns.tolist(),'dressed number g² literal/normal',nd.tolist(),
          'above vacuum g² coeff',(nd-vocc[None,:]).tolist(),flush=True)
    # g² perturbative coefficient only; do not plug g=1 to infer a
    # normalized interacting population or assume thermal beta.
    for h in (0,1):
        print('  coefficient of P5 fraction at g²',h,(nd[h,1]*ns.sum()-ns[1]*nd[h].sum())/ns.sum()**2,
              'free ratio',ns[1]/ns.sum(),flush=True)
    return nd

def probe(beta,lam,s0):
    # independent finite difference: shift exactly four hidden modes
    # per winding in the relevant eigenspace, all others retained.
    yy=ally.copy()
    ii0=np.flatnonzero(abs(kh-[18.,16.][s0])<1e-9)[:4]
    assert len(ii0)==4
    yy[:,ii0]+=lam
    freq=np.r_[allz.ravel(),yy.ravel()]
    rr=np.exp(-beta*freq);co=4*rr/(-np.expm1(-beta*freq))**2
    w0=1/np.sqrt(.5*np.dot(co,total_charge**2));ends=[0.,min(w0,pi)]
    while ends[-1]<pi:ends.append(min(2*ends[-1],pi))
    q,w=roots_legendre(16)
    wyy=wy.copy();wyy[:,s0]+=lam
    Ds=D+lam*signs[:,2,:]*(ss==s0)[None,:]
    ks=np.where(abs(Ds)>1e-14,2*(-np.expm1(-beta*Ds))/np.where(abs(Ds)>1e-14,Ds,1.),2*beta)
    z=0.;out=np.zeros(2)
    for lo,hi in zip(ends[:-1],ends[1:]):
        for p,wt in zip((lo+hi)/2+(hi-lo)*q/2,(hi-lo)*w/(2*pi)):
            ww=wt*np.exp(-np.log1p(co*np.sin(total_charge*p/2)**2).sum())
            if ww<1e-100:continue
            nz=occ(wz,beta,1,p).ravel();ny=occ(wyy,beta,2,p).ravel()
            MT=Mv+np.einsum('ki,ifg->fg',2*nz.real.reshape(wz.shape)/wz,BB)/N
            ql=N/2*np.sum(Ph*MT**2);qn=N/2*np.sum(Ph*(MT-Mv)**2);B3=0.
            for i,sg in enumerate(signs):
                f=np.where(sg[0]>0,1+nz[ix1],nz[ix1].conj())
                h=np.where(sg[1]>0,1+nz[ix2],nz[ix2].conj())
                g0=np.where(sg[2]>0,1+ny[iy].conj(),ny[iy])
                B3+=np.sum(W*(f*h*g0).real*ks[i])
            out+=ww*np.array([-ql+B3/2,-qn+B3/2]);z+=ww
    return out/z

if __name__=='__main__':
    for beta in (1.,2.,4.,8.):
        ans=derivative(beta)
        if beta==2.:
            for s0 in (0,1):
                dx=.0005
                fd=-(probe(beta,dx,s0)-probe(beta,-dx,s0))/(2*dx)
                print('  independent hidden number derivative FD sector',s0,fd.tolist(),
                      'residual',np.max(abs(fd-ans[:,s0])),flush=True)
                assert np.max(abs(fd-ans[:,s0]))<1e-6
    j0,i0=np.unravel_index(np.argmin(D),D.shape)
    print('smallest positive free gap winding/sector/vertex stiffness',
          k1[i0],k2[i0],mm[i0],ss[i0],lev[i1[i0]],lev[i2[i0]],
          'signs',signs[j0,:,i0].tolist(),'gap',D[j0,i0],'Gram weight',W[i0],flush=True)
    # Actual native near-degeneracy at k1=k2=9, lambda=4 and parent16:
    # (2 omega)^2 - Omega^2 =16 R sin^4((k-theta)/2), no fit.
    if k1[i0]==k2[i0] and abs(lev[i1[i0]]-4)<1e-8 and abs(lev[i2[i0]]-4)<1e-8 and ss[i0]==1:
        exact=16*R*np.sin((kk[k1[i0]]-theta)/2)**4/(a[i0]+b[i0]+c[i0])
        print('stable native resonance gap formula',exact,'direct subtraction residual',abs(exact-D[j0,i0]),flush=True)

```

## entropy_normal_order_dark_test.py

```python
#!/usr/bin/env python3
"""Test full g=1 normal-ordered coordinate potential on exact native
dark-source directions from M1. Distinct from small-g thermal expansion."""
from entropy_native_thermal_spectrum import *
Z=s['Eglobal'];T=Cico@s['Iico'];W0=Ph*Mv
KV=KN[np.ix_(iv,iv)]
k0=int(np.argmin(shift1));Kk=KV+shift1[k0]*np.eye(50)
Keff=np.linalg.inv(Z.T@np.linalg.solve(Kk,Z))
lift=np.linalg.solve(Kk,Z)@Keff
assert np.max(abs(Z.T@lift-np.eye(8)))<1e-10
N2=Keff-2*T.T@W0@T
print('relative normal quadratic generalized eig max',
      np.max(eigh(2*Fz.T@W0@Fz,Kk,eigvals_only=True)),
      'k',k0,'full interface normal quadratic eig',np.linalg.eigvalsh(N2).tolist(),flush=True)
print('pure dipole dark block normal eig',np.linalg.eigvalsh(N2[:3,:3]).tolist(),flush=True)
for i in range(3):
    xi=np.eye(8)[i];x=lift@xi;f=Fz@x
    h=Ph@(f*f)
    print('pure dipole',i,'source norm',np.linalg.norm(h),'quadratic literal',x@Kk@x,
          'normal',xi@N2@xi,flush=True)
# Explicit exact real-axis/circular quadrupole seed from M1, plus
# aligned dipole, evaluated in the actual whitened interface.
pts=ico['points'];xx,yy,zz=pts.T
seeds=[xx*xx-yy*yy-np.sqrt(5)/3*(xx*xx+yy*yy-2*zz*zz)+4*xx*yy,
       xx*xx-yy*yy+1j/np.sqrt(3)*(xx*xx+yy*yy-2*zz*zz)]
for x in seeds:
    xi=s['Iico'].T@x;xi/=np.linalg.norm(xi)
    f=T@xi;print('dark quadrupole seed source residual',np.linalg.norm(Ph@(f*f)),
                 'normal quadratic',np.vdot(xi,N2@xi).real,flush=True)
# M1 real axis mixed dark span; A4 and A5 orientations not all
# equivalent under full five-solid stiffness, enumerate actual six axes.
for i in range(6):
    # choose one vector from each antipodal pair
    axis=pts[pairs[i][0]];axis=axis/np.linalg.norm(axis)
    Dq=pts@axis;Qq=(pts@axis)**2-np.sum(pts*pts,axis=1)/3
    a0=s['Iico'].T@Dq;b0=s['Iico'].T@Qq
    a0/=np.linalg.norm(a0);b0/=np.linalg.norm(b0)
    R0=np.column_stack((a0,b0));K0=R0.T@N2@R0
    fd=T@a0;fq=T@b0
    assert max(np.linalg.norm(Ph@(fd*fd)),np.linalg.norm(Ph@(fq*fq)),np.linalg.norm(Ph@(fd*fq)))<1e-9
    print('axis dark span',i,'normal form',K0.tolist(),'eig',np.linalg.eigvalsh(K0).tolist(),flush=True)

```

## entropy_normal_order_dark_certificate.py

```python
#!/usr/bin/env python3
"""Interval certificate of negative *full normal-order* quadratic
form along an exactly dark native pure dipole. No diagonalization
or fitted coefficient. mpmath.iv elementary interval arithmetic."""
from entropy_native_thermal_spectrum import *
from mpmath import iv as I
import sympy as sy
from itertools import product
I.dps=45
ph=(1+I.sqrt(5))/2;pts0={
 'tetrahedron':[(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)],
 'cube':list(product((-1,1),repeat=3)),
 'octahedron':[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)],
 'dodecahedron':list(product((-1,1),repeat=3))+[(0,a/ph,b*ph) for a,b in product((-1,1),repeat=2)]+[(a/ph,b*ph,0) for a,b in product((-1,1),repeat=2)]+[(a*ph,0,b/ph) for a,b in product((-1,1),repeat=2)],
 'icosahedron':[(0,a,b*ph) for a,b in product((-1,1),repeat=2)]+[(a,b*ph,0) for a,b in product((-1,1),repeat=2)]+[(a*ph,0,b) for a,b in product((-1,1),repeat=2)]}
def mat(rows):return I.matrix(rows)
def fnum(x):return float(x.mid)
def show(x):return str(x)
raw=[];Ir=None;dip=[];h0=[]
for name,geo in g.items():
    pts=pts0[name];assert len(pts)==geo['V']
    rows=[];unit=[]
    for p,q0 in zip(pts,geo['points']):
        p=[I.mpf(x) for x in p]
        assert max(abs(fnum(x)-y) for x,y in zip(p,q0))<1e-14
        d=I.sqrt(sum(x*x for x in p));x,y,z=(x/d for x in p)
        unit.append([x,y,z])
        rows.append([x,y,z,(x*x-y*y)/I.sqrt(2),(x*x+y*y-2*z*z)/I.sqrt(6),
                     I.sqrt(2)*x*y,I.sqrt(2)*x*z,I.sqrt(2)*y*z])
    raw+=rows;n=len(pts);dip.append(I.sqrt(I.mpf(3)/n)*mat(unit));h0.append(1/I.sqrt(n))
    if name=='icosahedron':Ir=mat(rows)
R0=mat(raw);G=R0.T*R0;GI=Ir.T*Ir
# Fixed signed coordinate rotations of each solid, and x*y*z
# asymmetry only on tetrahedron, imply the exact raw Gram block
# structure independently certified by V1/H1. Verify each presumed
# zero interval encloses zero; exact zeros follow the symmetry.
blocks=((0,7),(1,6),(2,5),(3,),(4,))
for i in range(8):
    for j in range(8):
        if not any(i in b and j in b for b in blocks):assert 0 in G[i,j]
        if i!=j:assert 0 in GI[i,j]
def invsqrt_blocks(G,blocks):
    A=I.matrix(8,8)
    for b in blocks:
        if len(b)==1:A[b[0],b[0]]=1/I.sqrt(G[b[0],b[0]])
        else:
            i,j=b;d=I.sqrt(G[i,i]*G[j,j]-G[i,j]*G[j,i]);s0=I.sqrt(G[i,i]+G[j,j]+2*d)
            a=G[i,i]+d;c0=G[j,j]+d;den=a*c0-G[i,j]*G[j,i]
            A[i,i]=s0*c0/den;A[j,j]=s0*a/den
            A[i,j]=-s0*G[i,j]/den;A[j,i]=-s0*G[j,i]/den
    return A
Z=R0*invsqrt_blocks(G,blocks);J=Ir*invsqrt_blocks(GI,tuple((i,) for i in range(8)))
# K vertex exact incidence plus exact constant/dipole bridges.
K=I.matrix(50,50);offs=[];o=0
for ii,(name,geo) in enumerate(g.items()):
    n=geo['V'];offs.append((o,n));L=geo['b1'].astype(int)@geo['b1'].astype(int).T
    for i in range(n):
        for j in range(n):K[o+i,o+j]=int(L[i,j])
    o+=n
for i,(oi,ni) in enumerate(offs):
    for j,(oj,nj) in enumerate(offs):
        k=4 if i==j else -1
        for a in range(ni):
            for b in range(nj):
                K[oi+a,oj+b]+=k*(h0[i]*h0[j]+sum(dip[i][a,l]*dip[j][b,l] for l in range(3)))
CC=sy.Matrix(Cico.astype(int));P=sy.eye(20)-CC*(CC.T*CC).inv()*CC.T
XI=sy.Matrix([0]*4+[a for a,b in product((-1,1),repeat=2)]+[a*(1+sy.sqrt(5))/2 for a,b in product((-1,1),repeat=2)])
assert all(sy.simplify(x)==0 for x in P*sy.Matrix([v*v for v in CC*XI]))
print('exact algebraic pure x dipole dark verified rational P',flush=True)
Piv=mat([[I.mpf(int(P[i,j].p))/int(P[i,j].q) for j in range(20)] for i in range(20)])
Civ=mat(Cico.astype(int).tolist());T=Civ*J;F=T*Z.T;f=T[:,0];u=Z[:,0]
Riv=(I.pi/I.e)**2;shift=4*Riv*I.sin((2*I.pi*9/24-2*I.pi/ph**2)/2)**2
cost=(u.T*K*u)[0]+shift*(u.T*u)[0]
# Scalar convexity in clock shift (mean=2R), then tangent at
# lambda=4. Matrix spectral theorem and Schur product preserve
# Loewner order. No numerical eigenvector needed for this lower bound.
A=(4+2*Riv)**(-I.mpf(1)/2);B=(4+2*Riv)**(-I.mpf(3)/2)/2
Mlo=(A+4*B)*(F*F.T)-B*(F*K*F.T)
S=mat([[Piv[i,j]*Mlo[i,j] for j in range(20)] for i in range(20)])
cor=2*(f.T*S*f)[0]
gap=cost-cor
print('interval literal quadratic',show(cost),'normal subtraction lower',show(cor),
      'normal quadratic upper',show(gap),flush=True)
assert cost.b< I.mpf('2.474') and cor.a>I.mpf('2.876')
assert gap.b<0
print('certified strict negative dark-ray direction at equal gain g=1; sufficient instability g>',show(I.sqrt(cost/cor)),flush=True)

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

## Ad hoc relative quadratic test

```python
import sys
sys.argv=['x','cathedral_inputs_20261208/nov7.py']
from entropy_native_thermal_spectrum import *
W0=Ph*Mv
kp=KN[np.ix_(iv,iv)];l,Q=eigh(kp);I=Q[:,l>1.e-9]/np.sqrt(l[l>1.e-9]);M=2*I.T@Fz.T@W0@Fz@I
print('normal quadratic relative generalized eigenvalue range',np.linalg.eigvalsh(M)[[0,-1]],'norm W0',np.linalg.norm(W0,2),'F norm',np.linalg.norm(Fz,2),'K positive min',min(l[l>1e-9]))
print('relative order g condition',1/np.sqrt(np.linalg.eigvalsh(M)[-1]))
```

## Ad hoc tangent test

```python
import sys
sys.argv=['x','nov7.py']
from entropy_native_thermal_spectrum import *
Z=s['Eglobal'];T=Cico@s['Iico'];KV=KN[np.ix_(iv,iv)];k0=int(np.argmin(shift1));Kk=KV+shift1[k0]*np.eye(50)
q=np.eye(8)[0];f=T@q
for p in (2,3,4,5,6,7,8):
 a=(p+2*R)**-.5; b0=.5*(p+2*R)**-1.5
 Mlo=(a+b0*p)*(Fz@Fz.T)-b0*(Fz@KV@Fz.T)
 print('tangent',p,'normal correction lower',2*f@(Ph*Mlo)@f)
print('direct geometry Eglobal cost',q@Z.T@Kk@Z@q)
P=np.eye(50)-Z@Z.T;u=Z@q;v=P@Kk@u
for alpha in (0.1,0.2,0.25,0.3):
 z=u-alpha*v
 print('trial alpha',alpha,'geom cost',z@Kk@z,'interface residual',np.linalg.norm(Z.T@z-q))
```
