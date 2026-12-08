"""Native NOV7 moving isotropic collision Galerkin benchmark, not physical identification.
Run: OPENBLAS_NUM_THREADS=1 python collision.py /path/to/nov7.py
Requires numpy scipy git. All energies in native mass units; no target input.
"""
import sys, subprocess
from pathlib import Path
import numpy as np
from scipy.linalg import eigh, null_space
from scipy.special import xlogy
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
from scipy.sparse import coo_matrix
from numpy.polynomial.legendre import leggauss
p=Path(sys.argv[1]); assert subprocess.check_output(['git','hash-object',str(p)],text=True).strip()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
raw=p.read_text().split('# For any 50-component complex vertex scalar')[0]
ns={};exec('\n'.join(l for l in raw.splitlines() if not l.startswith(('Delta=','eta='))),ns)
D=ns['D']; K=D@D+ns['Cbridge']; idx=[i for g in ns['geom'].values() for i in range(g['offset'],g['offset']+g['V'])]
w,U=eigh(K[np.ix_(idx,idx)]); R=ns['C']@ns['Plinear']; X=R@U
blocks=[]
for i,a in enumerate(w):
    if not blocks or abs(a-w[blocks[-1][0]])>1e-8:blocks.append([i])
    else:blocks[-1].append(i)
blocks=[b for b in blocks if np.linalg.norm(X[:,b])>1e-8]; l=np.array([w[b[0]] for b in blocks]); d=np.array([len(b) for b in blocks]); N=ns['N']; r=ns['r']; theta=ns['theta']
Q=[eigh(ns['P'+str(s)])[1][:,-4:] for s in [3,5]]
T=[np.einsum('fa,fi,fj->aij',q,X,X) for q in Q]
# one neutral clock pair and two most source-active light vertex branches.
# This explicit restriction is an investigator-selected control, not a native truncation theorem.
m=9;k=2*m%N
mass=np.r_[np.sqrt(l[:2]+2*r*r*(1-np.cos(theta-2*np.pi*m/N))),np.sqrt(np.array([18,16])+2*r*r*(1-np.cos(2*theta-2*np.pi*k/N)))]; deg=np.r_[d[:2],4,4]
print('masses',mass,'deg',deg)
# per-polarization Gram for inverse decay amplitudes, summed over all polarizations below
G=np.array([[[np.linalg.norm(t[:,a][:,:,b])**2/4 for b in blocks[:2]] for a in blocks[:2]] for t in T]); print('G',G)
# actual neutral-pair t-channel Gram, lowest daughter multiplet; internal includes all sourced branches.
L=l+2*r*r*(1-np.cos(theta-2*np.pi*(k-m)/N))
GG=[]
for t in T:
    # A_abij = 4/N sum_j B_j/(L_j-t), with B_j summed over internal eigenvectors.
    B=np.array([np.einsum('ail,bjl->abij',t[:,blocks[0]][:,:,b],t[:,blocks[0]][:,:,b]).ravel() for b in blocks]);GG.append(B@B.T*(4/N)**2)
GG=np.array(GG)
def pairkernel(E1,E2,E3,E4,s,ng=6):
    """angular-integrated invariant |M|², integrated d|Ptot|, no frozen amplitudes."""
    h=mass[s+2]; a=mass[0]; p1,p2,p3,p4=np.sqrt(np.maximum(0,np.array([E1*E1-h*h,E2*E2-h*h,E3*E3-a*a,E4*E4-a*a])))
    lo=max(abs(p1-p2),abs(p3-p4));hi=min(p1+p2,p3+p4)
    if hi<=lo:return 0.
    x,b=leggauss(ng); P=(hi+lo)/2+(hi-lo)*x/2
    z1=(P*P+p1*p1-p2*p2)/(2*P);z3=(P*P+p3*p3-p4*p4)/(2*P)
    perp=np.sqrt(np.maximum(0,p1*p1-z1*z1)*np.maximum(0,p3*p3-z3*z3))
    # azimuth periodic trapezoid
    tt=h*h+a*a-2*(E1*E3-z1[:,None]*z3[:,None]-perp[:,None]*np.cos(np.arange(2*ng)*np.pi/ng)) # sign immaterial under azimuth average
    assert tt.max()<1e-9 # identical mass pairs, same CM incoming/outgoing energies
    inv=1/(L[None,None,:]-tt[:,:,None]); val=np.einsum('pqi,ij,pqj->pq',inv,GG[s],inv)
    return (hi-lo)/2*np.dot(b,val.mean(axis=1))
# Exact shell energies j*h; momentum magnitude determined by physical mass. Angular support exact.
def network(h,emax,ng=6):
    bins=[np.arange(int(np.floor(m/h))+1,int(emax/h)+1) for m in mass]; labels=[(s,int(j)) for s,bb in enumerate(bins) for j in bb]; lookup={a:i for i,a in enumerate(labels)}; e=np.array([j*h for s,j in labels]); species=np.array([s for s,j in labels]); cap=deg[species]*e*np.sqrt(e*e-mass[species]**2)*h/(2*np.pi**2)
    rx=[]; ka=[]; kind=[]
    # ordered daughters: 1/2 symmetry factor. coefficient full polarization sum 16G / N.
    for s in range(2):
        for a in range(2):
            for b in range(2):
                if mass[s+2]<=mass[a]+mass[b] or G[s,a,b]<1e-12:continue
                for ia in bins[a]:
                    for ib in bins[b]:
                        if (s+2,ia+ib) not in lookup:continue
                        A,B,H=ia*h,ib*h,(ia+ib)*h; P=np.sqrt(H*H-mass[s+2]**2); pa=np.sqrt(A*A-mass[a]**2);pb=np.sqrt(B*B-mass[b]**2)
                        if abs(pa-pb)>P or P>pa+pb:continue
                        rx.append((lookup[a,ia],lookup[b,ib],lookup[s+2,ia+ib],-1)); ka.append(16*G[s,a,b]/N*h*h/(64*np.pi**3));kind.append(0)
    # sign-symmetric neutral pair: H+ H- -> v+ v-. each bin triple counted once; no factorial.
    for s in range(2):
        for i in bins[s+2]:
            for j in bins[s+2]:
                for a in bins[0]:
                    b=i+j-a
                    if (0,b) not in lookup:continue
                    val=pairkernel(i*h,j*h,a*h,b*h,s,ng)
                    if val>0:rx.append((lookup[s+2,i],lookup[s+2,j],lookup[0,a],lookup[0,b]));ka.append(val*h**3/(256*np.pi**5));kind.append(1)
    rx=np.array(rx);ka=np.array(ka);kind=np.array(kind); n=len(e); nr=len(rx); # per-sign N=(N+ + N-)/2
    rows=[];cols=[];data=[]
    for j,(a,b,c,d) in enumerate(rx):
        for i,v in ((a,-1),(b,-1),(c,1)) if d<0 else ((a,-.5),(b,-.5),(c,.5),(d,.5)):
            rows.append(i);cols.append(j);data.append(v)
    S=coo_matrix((data,(rows,cols)),shape=(n,nr)).tocsr();assert np.max(abs(e@S))<1e-12
    used=np.asarray(abs(S).sum(axis=1)).ravel()>0
    # discard disconnected bins, never silently declare them thermalized
    remap=np.cumsum(used)-1; rx=np.where(rx<0,-1,remap[rx]); S=S[used];e=e[used];cap=cap[used];species=species[used];
    return e,cap,species,S,rx,ka,kind

def experiment(h,emax,ng=6,integrate=True):
    e,c,s,S,rx,K,k=network(h,emax,ng); n=len(e); a,b,d,f=rx.T; one=k==0; two=~one
    def flows(y):
        x=np.maximum(y/c,0); A=x[a];B=x[b];D=x[d];F=x[f]
        out=np.empty(len(K));out[one]=K[one]*(A[one]*B[one]*(1+D[one])-D[one]*(1+A[one])*(1+B[one]));out[two]=K[two]*(A[two]*B[two]*(1+D[two])*(1+F[two])-D[two]*F[two]*(1+A[two])*(1+B[two]));return out
    def rhs(t,y):return S@flows(y)
    def ent(y):
        x=np.maximum(y/c,0);return np.sum(c*(xlogy(1+x,1+x)-xlogy(x,x)))
    def pop(y):return np.array([y[s==i].sum() for i in range(4)])
    def frac(y):p=pop(y);return p[3]/(p[2]+p[3])
    # Rank and actual stationary Bose distribution. Energy is prepared, not a fitted physical datum.
    rank=np.linalg.matrix_rank(S.toarray(),tol=1e-8);print('grid',h,emax,'bins',n,'reactions',one.sum(),two.sum(),'nullity',n-rank,'sum coefficients',K[one].sum(),K[two].sum())
    E=.05
    def eq(T):return c/np.expm1(e/T)
    Te=brentq(lambda T:e@eq(T)-E,.01,10,xtol=1e-14); y=eq(Te);assert np.max(abs(rhs(0,y)))<1e-16
    print('equilibrium T, occupations, p5, entropy',Te,pop(y),frac(y),ent(y))
    # linear noise equilibrium, exact detailed balance in truncated network (per-sign average).
    x=y/c; A=x[a];B=x[b];D=x[d];F=x[f];flux=np.where(one,K*A*B*(1+D),K*A*B*(1+D)*(1+F));
    # one reaction direction per sign: 4 rates with half jumps -> diffusion flux S S^T; pair has 2 directions with S jumps -> 2 flux S S^T
    # mobility M= S diag(flux*[1,2]) S^T; Jacobian = -M diag(1/(c*x*(1+x)))
    H=1/(c*x*(1+x)); M=(S.multiply(flux*np.where(one,1,2)))@S.T; M=M.toarray();root=np.sqrt(H); eig=eigh(-root[:,None]*M*root[None,:],eigvals_only=True); print('relaxation eig range and slow',eig[0],eig[-min(8,len(eig)):]);
    # equilibrium constrained covariance for mean of signs: remove all left-null constraints.
    Z=null_space(S.toarray().T); C0=np.diag(1/H); C=(C0-C0@Z@np.linalg.inv(Z.T@C0@Z)@Z.T@C0)/2; J=-M*H[None,:]; residual=np.linalg.norm(J@C+C@J.T+M)/np.linalg.norm(M); assert residual<1e-9
    # finite difference actual drift, including pair factor
    rng=np.random.default_rng(20261208); v=rng.normal(size=n)*y; eps=1e-5; fd=(rhs(0,y+eps*v)-rhs(0,y-eps*v))/(2*eps); assert np.linalg.norm(fd-J@v)/np.linalg.norm(fd)<1e-7
    print('covariance ledger residual',residual,'sector covariance',np.sum(C[np.ix_(s==2,s==3)]))
    if not integrate:return
    # Stiff native drift integration. Positive different prepared mixtures with same E, no thermostat.
    # Physical late slow time may be enormous: no rate rescaling; stop at finite horizon if stiff.
    for j,weights in enumerate([[1,1,.01,.01],[.01,.01,1,.01],[.01,.01,.01,1]]):
        initial=y*np.array(weights)[s];initial*=E/(e@initial)
        times=np.geomspace(1e-3,1e6,37); sol=solve_ivp(rhs,(0,times[-1]),initial,method='BDF',rtol=2e-7,atol=1e-13,t_eval=times)
        assert sol.success and sol.y.min()>-1e-11; err=np.max(abs(e@sol.y-E)); ss=np.array([ent(v) for v in sol.y.T]); assert err<1e-9 and np.min(np.diff(ss))>-1e-8
        print('initial',j,'p5 start/end',frac(initial),frac(sol.y[:,-1]),'energy err',err,'entropy gain',ss[-1]-ent(initial),'minimum entropy increment',np.diff(ss).min(),'residual',np.linalg.norm(rhs(0,sol.y[:,-1])),'pop',pop(sol.y[:,-1]),flush=True)
if __name__=='__main__':
    experiment(.5,9,6,True)
    experiment(.5,9,12,False)
    experiment(.25,9,6,False)
    print('ALL ASSERTIONS PASSED')
