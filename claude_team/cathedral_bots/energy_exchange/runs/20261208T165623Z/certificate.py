"""NOV7 neutral pair collision candidate, conditional Lorentzian MB model.
Reproduce: OPENBLAS_NUM_THREADS=1 python -u certificate.py nov7.py
Dependencies numpy scipy git. Original source prefix only; unit stripped cubic gain.
"""
import numpy as np
from scipy.special import kn,kve
from scipy.integrate import solve_ivp,quad
from scipy.optimize import brentq
from scipy.interpolate import CubicSpline
from numpy.polynomial.legendre import leggauss
from pathlib import Path
import sys,subprocess
p=Path(sys.argv[1]); assert subprocess.check_output(['git','hash-object',str(p)],text=True).strip()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
raw=p.read_text().split('# For any 50-component complex vertex scalar')[0]
ns={};exec(compile('\n'.join(l for l in raw.splitlines() if not l.startswith(('Delta=','eta='))),str(p),'exec'),ns)
assert 'Delta' not in ns and 'eta' not in ns
D=ns['D']; K=D@D+ns['Cbridge']; idx=[i for g in ns['geom'].values() for i in range(g['offset'],g['offset']+g['V'])]
R=ns['C']@ns['Plinear']; w,U=np.linalg.eigh(K[np.ix_(idx,idx)]); groups=[]
for i,a in enumerate(w):
    if not groups or abs(a-w[groups[-1][0]])>1e-8: groups.append([i])
    else: groups[-1].append(i)
groups=[g for g in groups if np.linalg.norm(R@U[:,g])>1e-6]
U=U[:,sum(groups,[])]; l=np.array([w[g[0]] for g in groups]); d=np.array([len(g) for g in groups]); cuts=np.r_[0,np.cumsum(d)]; groups=[slice(i,j) for i,j in zip(cuts[:-1],cuts[1:])]
assert len(groups)==8
X=R@U; Ts=[]
for P in [ns['P3'],ns['P5']]:
    ev,V=np.linalg.eigh(P); T=np.einsum('fa,fi,fj->aij',V[:,ev>.5],X,X); Ts.append(T)
Gs=np.array([[[np.linalg.norm(T[:,i,j])**2/4 for j in groups] for i in groups] for T in Ts])
N=ns['N']; m=np.arange(N); r=ns['r']; theta=ns['theta']; sh=lambda q:r*r*(2-2*np.cos(q*theta-2*np.pi*m/N))
a=np.sqrt(l[:,None]+sh(1)); M=np.sqrt(np.array([18,16])[:,None]+sh(2)); W=np.zeros_like(M)
for s in range(2):
    for k in m:
        for j in m:
            x=a[:,j,None]; y=a[None,:,(k-j)%N]; mass=M[s,k]; ok=mass>x+y
            W[s,k]+=np.sum(Gs[s][ok]*np.sqrt(((mass**2-(x+y)**2)*(mass**2-(x-y)**2))[ok]))/(N*mass**3)
Gamma=W/(8*np.pi) # canonical complex g=1; all dimensionless in native mass units
assert Gamma.min()>0
# Pair annihilation at threshold, all active daughter branches and clocks.
# y_s(k)+anti-y_t(-k)->x_i(m)+anti-x_j(-m), sum over internal modes at k-m.
# Each cubic vertex carries 2/sqrt(N), and there is one charge-allowed diagram.
# initial polarizations summed, then divide by 16 for quartet average.
rest=np.zeros((2,2,N)); selected=np.zeros((2,2)); min_den=np.inf
for s in range(2):
    for t in range(2):
        for k in m:
            ms,mt=M[s,k],M[t,k]; S=(ms+mt)**2
            for j in m:
                ma=a[:,j]; mb=ma; internal=a[:,(k-j)%N]**2
                for u,i in enumerate(groups):
                    for v,h in enumerate(groups):
                        aa,bb=ma[u],mb[v]
                        if aa+bb>=ms+mt:continue
                        E=(S+aa*aa-bb*bb)/(2*np.sqrt(S)); transfer=ms*ms+aa*aa-2*ms*E
                        denom=internal-transfer; min_den=min(min_den,denom.min()); assert denom.min()>0
                        g=np.repeat(1/denom,d)
                        L=Ts[s][:,i,:].reshape(-1,len(g)); B=Ts[t][:,h,:].reshape(-1,len(g))
                        amp=(4/N)*(L*g)@B.T
                        q=np.sqrt((S-(aa+bb)**2)*(S-(aa-bb)**2))/(2*np.sqrt(S))
                        rate=np.linalg.norm(amp)**2/16*q/(4*np.pi*np.sqrt(S))/(4*ms*mt)
                        rest[s,t,k]+=rate
                        if k==18 and j==9 and u==v==0:selected[s,t]=rate
print('threshold inclusive rate/g^4, all 24 k min/max',[(s,t,rest[s,t].min(),rest[s,t].max()) for s in range(2) for t in range(2)])
print('threshold minimum propagator denominator',min_den,'exchange symmetry residual',np.max(abs(rest-rest.transpose(1,0,2))))
assert np.max(abs(rest-rest.transpose(1,0,2)))<1e-12
print('selected low branch k18 m9 threshold rates',selected,'inclusive fraction',selected/ rest[:,:,18])
# Exact finite-temperature partial rate: both parents same sector, k=18,
# daughters both lowest branch, m=9. Equal incoming and outgoing masses
# imply t=-(p_in^2+p_out^2-2 p_in p_out cos) <=0 for all s.
# Polarization summed Gram in internal stiffness channels.
cs=[]
for s in range(2):
    L=Ts[s][:,groups[0],:].reshape(4*d[0],-1)
    H=np.array([(4/N)*L[:,g]@L[:,g].T for g in groups]); gram=H.reshape(8,-1)@H.reshape(8,-1).T
    cs.append(gram)
    assert np.linalg.eigvalsh(gram).min()>-1e-12
# Angular quadrature for polarization summed amplitude.
def kernel(s,z,n=32):
    mass=M[s,18]; low=a[0,9]; p=np.sqrt(np.maximum(z*z/4-mass*mass,0)); q=np.sqrt(z*z/4-low*low)
    x,wt=nodes[n]; inv=1/(a[:,9]**2 + (p[...,None,None]-q[...,None,None])**2+2*p[...,None,None]*q[...,None,None]*(1-x[:,None]))
    val=np.einsum('...xi,ij,...xj->...x',inv,cs[s],inv)
    return val@wt
nodes={n:leggauss(n) for n in [32,64,128]}
for s in range(2):
    mass=M[s,18]; low=a[0,9]; k0=kernel(s,np.array(2*mass)); q=np.sqrt(mass*mass-low*low)
    assert abs(k0/2/16*q/(8*np.pi*mass)/(4*mass*mass)/selected[s,s]-1)<1e-10
from scipy.special import roots_laguerre
lag={n:roots_laguerre(n) for n in [48,96]}
def pair(s,T,n=96,ang=64):
    mass=M[s,18]; low=a[0,9]; u,wt=lag[n]; z=2*mass+T*u
    pin=np.sqrt(z*z/4-mass*mass); pout=np.sqrt(z*z/4-low*low)
    return T*T*np.exp(-2*mass/T)/(128*np.pi**5)*np.dot(wt,pin*pout*kernel(s,z,ang)*kve(1,z/T))
for s in range(2):
    for T in [.08,.2,.5,1.]:
        f=pair(s,T); g=pair(s,T,48,32); h=pair(s,T,96,128)
        print('partial pair gamma',s,T,f,'coarse discrepancy',abs(g/f-1),'angular discrepancy',abs(h/f-1))
        assert abs(g/f-1)<.004 and abs(h/f-1)<1e-8
    T=.025; mass=M[s,18]; n0=mass*mass*T*kn(2,mass/T)/(2*np.pi**2)
    cold=pair(s,T)/(16*n0*n0); print('cold partial rate',s,cold,'ratio to threshold',cold/selected[s,s]); assert abs(cold/selected[s,s]-1)<.07
# Thermodynamic closure: equal conjugate densities n per sign, total energy=2E.
ms=[a.ravel(),M[0],M[1]]; ds=[np.repeat(d,N),np.full(N,4),np.full(N,4)]
def thermo(T):
    Z=[]; E=[]; V=[]; mz=[]
    for mass,deg in zip(ms,ds):
        x=mass/T; rat=kve(1,x)/kve(2,x); z=deg*mass**2*T*kn(2,x)/(2*np.pi**2)
        ee=3*T+mass*rat; vv=T*T*(3-x*x*(rat*rat+3*rat/x-1)); zz=z.sum(); en=np.dot(z,ee)/zz
        Z.append(zz); E.append(en); V.append(np.dot(z,vv+(ee-en)**2)/zz); mz.append(z)
    return np.array(Z),np.array(E),np.array(V),mz
def direct(T):
    Z,e,V,mz=thermo(T); A=np.array([np.dot(mz[s+1],Gamma[s]*kve(1,M[s]/T)/kve(2,M[s]/T)) for s in range(2)])
    return np.r_[np.log(Z),e,V,np.log(A),np.log([pair(s,T) for s in range(2)])]
TT=np.geomspace(.045,4,1001); table=CubicSpline(TT,np.array([direct(T) for T in TT]),axis=0)
def coeff(T):
    c=table(T); return np.exp(c[:3]),c[3:6],c[6:9],np.exp(c[9:11]),np.exp(c[11:13])
C=np.array([[-2.,-2.],[1,0],[0,1]]); Asto=np.array([[1.,1.],[-1,0],[0,-1]])
energy=.05
Te=brentq(lambda T:np.dot(*coeff(T)[:2])-energy,.045,4); ne=coeff(Te)[0]
Z,e,V,alpha,beta=coeff(Te); H=np.diag(1/ne)+np.outer(e,e)/np.dot(ne,V)
J=-(C@np.diag(alpha)@C.T+2*Asto@np.diag(beta)@Asto.T)@H
# Direct eigensolve cannot resolve slow rate when it is >14 decades below fast.
qvec=np.array([1.,2.,2.]); tangent=np.linalg.solve(H,qvec); tangent/=qvec@tangent
slow=2*beta.sum()*(H@tangent)[0]
print('neutral equilibrium per sign E',energy,'T',Te,'n',ne,'p5',ne[2]/sum(ne[1:]),'fast eigenvalues',np.linalg.eigvals(J),'projected slow rate',slow,'pair coefficients',beta)
assert slow>0 and np.linalg.eigvalsh(H).min()>0
Qstar=qvec@ne
def fast_eq(Q):
    def state(T):
        Z,e,_,_,_=coeff(T); z=2*Q/(Z[0]+np.sqrt(Z[0]**2+8*Q*sum(Z[1:])))
        n=Z*np.array([z,z*z,z*z]);return n,z,np.dot(n,e)
    T=brentq(lambda t:state(t)[2]-energy,.045,4,xtol=1e-13); n,z,_=state(T);return n,z,T
def T_at(n):return brentq(lambda T:np.dot(n,coeff(T)[1])-energy,.045,4,xtol=1e-12)
def ent(n,T):return 2*(np.dot(n,1-np.log(n/coeff(T)[0]))+energy/T)
def slowrhs(t,v):
    n,z,T=fast_eq(v[0]*Qstar); b=coeff(T)[4];return [-b.sum()*z*z*(z*z-1)/(Qstar*slow)]
fd=(slowrhs(0,[1+1e-5])[0]-slowrhs(0,[1-1e-5])[0])/(2e-5)
print('projected dimensionless slope',fd); assert abs(fd+1)<1e-6
for scale in [[.8,5,.1],[1.1,.1,5],[.6,2,3]]:
    n0=ne*np.array(scale); Q=qvec@n0; nf,zf,Tf=fast_eq(Q)
    def fast_rhs(t,x):
        n=np.r_[Q-2*sum(x),x]; T=T_at(n); Z,_,_,aa,_=coeff(T); z=n/Z
        return aa*(z[0]**2-z[1:])
    f=solve_ivp(fast_rhs,(0,5e4),n0[1:],method='Radau',rtol=1e-9,atol=1e-15,t_eval=np.linspace(0,5e4,81)); assert f.success
    err=max(abs(f.y[:,-1]/nf[1:]-1)); assert err<1e-6
    sol=solve_ivp(slowrhs,(0,32),[Q/Qstar],method='Radau',rtol=1e-9,atol=1e-11,t_eval=np.linspace(0,32,101));assert sol.success
    states=[fast_eq(v*Qstar) for v in sol.y[0]]; ss=np.array([ent(n,t) for n,z,t in states]); er=max(abs(np.dot(n,thermo(t)[1])-energy) for n,z,t in states); end=states[-1][0]; err2=max(abs(end/ne-1)); print('initial scale',scale,'fast error',err,'Q/Qstar',Q/Qstar,'slow final relative error',err2,'energy error',er,'min entropy step',np.diff(ss).min())
    assert err2<1e-6 and er<1e-9 and np.diff(ss).min()>-1e-9
print('ALL REDUCED MODEL ASSERTIONS PASSED; full stiff integration not completed')
# Finite neutral counterpropagating shell, rest-parent collision integral.
k=18; j=9; q0=np.sqrt((M[0,k]**2-(a[0,j]+a[1,j])**2)*(M[0,k]**2-(a[0,j]-a[1,j])**2))/(2*M[0,k]); cap=1-np.cos(np.pi/12)
print('stimulated shell q0',q0,'two-cap solid angle fraction',cap)
for width in [q0/2,q0/8,q0/32]:
    for occ in [1.,10.]:
        creation=[]; relaxation=[]; energy_shell=0.
        for i in [0,1]:
            mass=a[i,j]; energy_shell+=d[i]*cap*occ*quad(lambda p:p*p*np.hypot(p,mass)*np.exp(-.5*((p-q0)/width)**2),0,np.inf)[0]/(2*np.pi**2)
        for s in range(2):
            create=0.; relax=0.; mass=M[s,k]
            for jm in m:
                jn=(k-jm)%N
                for i in range(8):
                    for h in range(8):
                        aa,bb=a[i,jm],a[h,jn]
                        if aa+bb>=mass:continue
                        q=np.sqrt((mass*mass-(aa+bb)**2)*(mass*mass-(aa-bb)**2))/(2*mass)
                        gamma=Gs[s,i,h]*2*q/(N*mass**2)/(8*np.pi)
                        f=occ*np.exp(-.5*((q-q0)/width)**2) if jm==j and i<2 else 0.
                        g=occ*np.exp(-.5*((q-q0)/width)**2) if jn==j and h<2 else 0.
                        create+=gamma*cap*f*g;relax+=gamma*(1+cap*(f+g))
            creation.append(create);relaxation.append(relax)
        ff=np.array(creation)/relaxation
        print('shell width/q0',width/q0,'occupancy',occ,'energy per sign',energy_shell,'inverse rates',creation,'relax',relaxation,'frozen bath occupations',ff,'P5 fraction',ff[1]/sum(ff))
        assert min(creation)>=0 and min(relaxation)>0 and energy_shell>0
print('STIMULATED SHELL ASSERTIONS PASSED (instantaneous rest-parent only)')
