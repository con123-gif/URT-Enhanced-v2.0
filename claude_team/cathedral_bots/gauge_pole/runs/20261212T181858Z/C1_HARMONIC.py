#!/usr/bin/env python3
"""
C1: compact harmonic fibre weights, connected Ward response, near-flat all-link
analyticity. 12 Dec 2026. Conditional Q161 determinant, not physical gate closure.
No measured inputs, fitting, target insertion, Delta in evaluated action or RH work.
Native r,M pinned; inherited mass amplitude 1/256 UNSELECTED.

Provenance: STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00, RESEARCH_STATE,
PROGRAMME, registry and Dec9 allocation fetched (combined output truncated);
C1 172059Z certificate b580d5a8fc53276f4beb5beb6297b4b9eb8a1690, 151949Z
078455b1bf349e5638d38ed49bb4b7ff4fd2f78b, 142027Z
6dfcd10a52508d1034bf223c1ac2247e7a45a903; R1 180834Z
ca36ff0fc48355afb2b14f0b162f46f7f86806e0, B1 174932Z
cc7b427cf08af7f9220950011a9e0844a0e194f6, S1 180912Z
5c1362099552416f85e2a5c3532f2d5334a0d0a6. Nine requested Dec8/9 packages
materialized; report openings, Q161 source and Dec9 report text inspected,
not exhaustive historical replay. Q161_THERMODYNAMIC_PHOTON_NATIVE_CERT.py
prefix before k_KMS assignment, imports Q125/Q124/Q101/v61.
Native 888 masses=(lambda/256)^2, 196 zero; sum1.660144118671816,
max .006136017161132572, 43 numerical groups max error5.117434254131581e-17.
Source imports print historical rails, not used in evaluated action.
R1/B1 49-null scalar screw measure, S1 rotor and Q161 are distinct;
no physical time, charge map or action matching claimed.

PROOF: A=B+D a, a_i=3 theta_i/N_i, theta in T^4, q=j/3.
Gamma=-1/2 sum_(q,m) c_q log det(X_q(A)^2+m), dim X=4V,
signed nonzero charge multiplicities sum42. At uniform flat background
Gamma=-2 sum c_q log(z+m) over momenta. Prior C1 exact gap z>1/2
and m<.011 (row-sum bound). Large gauge theta_i+2pi is diagonal
site phase exp(i2pi j x_i/N_i), also for arbitrary B and AP time.
Flat single-coordinate strip |Im p_i|<=1/3 has Re(z+m)>1/8,
|z+m|<22: real ||x||<4, perturb norm <=1.5(exp(1/3)-1).
Prior rational strip proof; |log(z+m)|<4. Single-coordinate
Fourier aliasing and four-coordinate telescope give total action
|Gamma(theta)-constant|<=2*42*888*V*8 sum_i (exp(N_i/3)-1)^-1.
For Nt=2n, n120/144 bound .0031541271539057697/2.1940591228625896e-6.
If |Gamma-c|<=b, normalized density w.r.t Haar lies [e^-2b,e^2b].
Every omitted toron subset probability is bounded by these factors
times Haar volume, and nonzero winding mean <=e^2b-1 in modulus.
Periodic integration by parts gives exact <J_i>=0 and
<H_ij>=Cov(J_i,J_j) with J=partial Gamma, H=partial² Gamma.
Uniform translation of whole toron integral has zero connected
response. NOT a statement about nonzero-momentum photon.

NEW all-link result: fixed arbitrary nonuniform B with sup<=1/32,
a diagnostic neighborhood, NOT a physical cutoff. For real theta,
||X(A)-X(Da)|| <= [3(1+r)+2]/32<.190 by weighted-shift norm,
so singular gap>.5 from flat sqrt(.5) gap. For complex theta_i
|Im theta_i|<=N_i/20, charged link imaginary phase<=.15.
Norm change <=(2+r)(exp(.15)-1)<.382<.4 (time norm2).
X_real +/- i sqrt(m) have inverse norm<2; complex Neumann
relative perturbation<.8. Both factors invertible. Analytic log
det(X²+m) exists on strip and is periodic: choose real log
on real axis; periodicity follows from similarity and identity
theorem. Real log absolute per dimension of factor <3
(||X||<8 and gap>.5); complex log determinant change per factor
per dimension <=-log(1-.8)<2 by matrix log series along vertical
segment. Thus |Gamma|<=5*4V*42*888 in each single-coordinate strip.
Fourier coefficient bound and successive averaging (other coordinates
real) give |Gamma(theta)-mean_theta Gamma|<=
2*5*4V*42*888 sum_i(exp(N_i/20)-1)^-1 uniformly in B.
n1000,1250,1500, Nt=2n: b=.001726431703911895,
1.570754928164172e-8,1.213814696150268e-13. Any omitted toron
subset weight within e^±2b of Haar, uniformly over fixed B or
any mixture on the near-flat patch. A single Gaussian harmonic
saddle cannot dominate the full harmonic fibre asymptotically.
Does NOT prove dominance of near-flat patch or bound omitted
nonuniform transverse regions; no physical photon inference.

Executed all 528 links on (6,2,2,2), seed20261212, Bmax
.031233459875316817. q=1/3,2/3,1 real perturbed gaps:
1.178145618123765,1.371566638296071,1.3180036077029316.
Perturb norm .014553712659174288,.02791760757796247,
.044829933589715217. Max six large gauge similarity errors
1.1262096821933548e-15. Complex twist min singular >=
1.1400681819681344, max norm .16149772016689035.
These are diagnostics, not new Hessian census or nonflat minimum.

EXACT time elimination: flat B0=1-M+r sum(1-cos p),
s2=sum sin²p, t=prod cos(p_i/2) exp(-i sum p_i/2),
a=B0²+s2+|t|²+m, L=(a+sqrt(a²-4B0²|t|²))/2, w=B0*t/L.
AP time average log L+2/Nt log|1+w^Nt| exactly.
s=sum sin²(p_i/2), B0|t| <=(.21+.712s)(1-s/3)^(3/2).
Max squared bound 2220700859097093/8812112500000000<.51².
min over p0 z>=.5 gives (1-|w|)^2/|w|>=.5/.51 => |w|<.4.
Total time correction <=4*42*888*n³*(.4)^Nt/(1-(.4)^Nt).
n12/16/24/32/48 Nt=2n bounds .07256142075586536,
.00011272024342088881,1.633937936928032e-10,
1.6634571858487962e-16,1.0356312032412474e-28.

Executed finite toron FFT: spatial log L and temporal coefficients
-w^(Nt*l)/(Nt*l), AP sign (-1)^l, spatial aliases n*l,
q=j/3 multiplies harmonic by j, action weight -2c_q V.
n2 Nt6, n4 Nt8, n6 Nt12, n8 Nt16, n12 Nt24, n16 Nt32 action
spans approx 2948417.997,1377164.604,551270.364,185522.6605,
19286.6911,1920.5238; coarse toron grids underresolved (KL changes);
no normalized integral claimed. n24 Nt48 G64 Q40:
span14.633550043203606, KL .9500682332549859, contact
2.7205498072960923, connected variance2.720549807296079,
Ward 1.3322676295501878e-14; charge-one spatial winding
.01457322298693152-3.2652703978869324e-7j.
n32 Nt64 G80 Q40: span .10309607490737882,
KL .00016691450630566124, contact .00031662865741334274,
variance .00031662865741334246, Ward 2.710505431213761e-19,
winding -.0016914245856993629+9.181228769871569e-11j.
Independent paired direct action differences at 3 angles:
n24 (-14.63345730304718,-12.882565408945084,-4.248041331768036)
vs FFT (-14.633550043203602,-12.88264357175895,-4.248065798334461);
n32 (-.10312917828559875,-.09078119695186615,-.029924148693680763)
vs FFT (-.10309546709111522,-.09075246156093182,-.029924352064076322).
No uniform numerical error certificate. n48 binary64 FFT failed
(error ~1e-4, spurious imaginary winding): rejected. Longdouble
even spatial log L with independent cosine projection repaired:
n48 G104/G112 Q32 spans4.0920905620293595e-6/
4.061472584305043e-6, KL2.6396890193124167e-13/
2.5986517320321974e-13, contact5.02300150632544e-13/
4.940284018604087e-13, winding -6.819765869063693e-8/
-6.763380411406157e-8 (imag at roundoff). Spatial Fourier tail
and arithmetic not interval certified. Ward of truncated periodic
action is exact, not proof of approximation accuracy.

REGISTER C1-PATCH-HARMONIC: C1 owner V1 checker, R1/N1/L1
recipients. Reproduce strip bounds and 528-link check; extend to
nonflat stable candidates with operator gap and normalized weights;
integrate transverse backgrounds, no assumed coverage. Closure
full compact measure + conserved transverse Wilson pole/residue
and finite-size errors on common physical B1/J1 action/clock.
C1-IR conditional optical positivity retained. No new full Hessian,
physical coupling, measured observation, promotion or notification.
Pickup18:18:58, final all-link calculation~18:28:04, wall proxy
~9m including retrieval/coding; report/publication later.
Ten-minute active target and 80% fraction not independently metered.
Two long command batches timed out, split and salvaged completed
outputs; streaming unsupported. No idle padding. Full private replay
contains four executed scripts and logs. This standalone replay
combines the same formulas and main diagnostic calculations.

Reproduce: NumPy/SciPy, OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1.
python C1_HARMONIC.py patch
python C1_HARMONIC.py ward ROOT 24 64
python C1_HARMONIC.py ward ROOT 32 80
python C1_HARMONIC.py long ROOT 48 104 112
ROOT is original source tree containing research_archive.
"""
import numpy as np, math, pathlib, sys
from itertools import product
from fractions import Fraction as F
from scipy import special as sc
from scipy.fft import fftn
r=F(355508034923519,10**15);M=F(790940592107124,10**15)
D=np.array([(0,1,0,0),(0,0,1,0),(0,0,0,1)]+[(1,*b) for b in product((0,-1),repeat=3)])
I=np.eye(2);s1=np.array([[0,1],[1,0]]);s2=np.array([[0,-1j],[1j,0]]);s3=np.diag([1,-1])
g=[np.kron(s1,I)]+[np.kron(s2,s) for s in [s1,s2,s3]]
g5=np.kron(s3,I);I4=np.eye(4)
Fs=[(g[i+1]-float(r)*I4)/2 for i in range(3)]+[(g[0]-I4)/16]*8
Bs=[(-g[i+1]-float(r)*I4)/2 for i in range(3)]+[(-g[0]-I4)/16]*8
def proof():
    allnorm=3*(1+r)+2;coord=2+r
    assert allnorm<F(607,100) and coord<F(236,100)
    assert (F(1,2)+allnorm/32)**2<F(1,2)
    a=F(3,20);term=F(1);s=F(0)
    for k in range(1,12):term*=a/k;s+=term
    assert s+term*a/12/(1-a/13)<F(162,1000)
    assert coord*F(162,1000)<F(2,5) and 3*r+1-M+allnorm<8
    print('all-link norm',allnorm,'coord norm',coord,'complex bound',float(coord*F(162,1000)))
    a,b=F(21,100),F(712,1000);s=(6*b-3*a)/(5*b)
    v=(a+b*s)**2*(1-s/3)**3
    assert 0<s<3 and v<F(51,100)**2
    assert F(1,2)/F(51,100)>(1-F(2,5))**2/F(2,5)
    print('exact B*t² bound',v)
    for n in (12,16,24,32,48):
        x=F(2,5)**(2*n);print('time bound',n,float(4*42*888*n**3*x/(1-x)))
    for n in (120,144,1000,1250,1500):
        V=2*n**4
        for label,k,c in [('flat',3,2*42*888*8),('patch',20,2*5*4*42*888)]:
            if n/k>350:continue
            print(label,n,c*V*(1/math.expm1(2*n/k)+3/math.expm1(n/k)))
def X(A,shape,q):
    sites=np.array(list(product(*map(range,shape))));V=len(sites)
    out=np.kron(np.eye(V),g5*(3*float(r)+1-float(M))).astype(complex)
    for j,d in enumerate(D):
        for i,x in enumerate(sites):
            y=x+d;sign=-1 if y[0]>=shape[0] else 1;k=np.ravel_multi_index(y%shape,shape)
            u=np.exp(1j*q*A[i,j]);ii=slice(4*i,4*i+4);kk=slice(4*k,4*k+4)
            out[ii,kk]+=sign*g5@Fs[j]*u;out[kk,ii]+=sign*g5@Bs[j]/u
    return out
def patch():
    proof();shape=np.array([6,2,2,2]);V=np.prod(shape);rng=np.random.default_rng(20261212)
    B=rng.uniform(-1/32,1/32,(V,11));print('all links',B.size,'max',abs(B).max())
    for q in (1/3,2/3,1):
        th=rng.uniform(0,2*np.pi,4);A=B+D@(3*th/shape);x=X(A,shape,q);flat=X(A-B,shape,q)
        assert np.max(abs(x-x.conj().T))<1e-12
        print('charge',q,'flat gap',min(abs(np.linalg.eigvalsh(flat))),'pert gap',min(abs(np.linalg.eigvalsh(x))),'delta norm',np.linalg.norm(x-flat,2))
        for i in (0,1):
            sh=np.zeros(4);sh[i]=2*np.pi;shifted=X(A+D@(3*sh/shape),shape,q)
            sites=np.array(list(product(*map(range,shape))))
            phases=np.repeat(np.exp(1j*3*q*2*np.pi*sites[:,i]/shape[i]),4)
            err=np.max(abs(shifted-phases.conj()[:,None]*x*phases[None,:]));assert err<1e-12
            z=X(A+1j*D[:,i]*(3/20),shape,q)
            delta=np.linalg.norm(z-x,2);sg=np.linalg.svd(z,compute_uv=False)[-1]
            print('axis',i,'large gauge',err,'complex norm',delta,'complex gap',sg)
            assert delta<.4 and sg>.1
def native(root):
    p=next(pathlib.Path(root).rglob('Q161_THERMODYNAMIC_PHOTON_NATIVE_CERT.py'))
    g={'__name__':'__main__','__file__':str(p)}
    exec(compile(p.read_text().split('k_KMS=float')[0],str(p),'exec'),g)
    m=(np.r_[g['er'],g['el']]/256)**2
    tag,ix=np.unique(np.round(m,12),return_inverse=True)
    w=np.bincount(ix);a=np.bincount(ix,weights=m)/w
    print('native masses',len(m),m.sum(),m.max(),sum(m<1e-25),'groups',len(w),'spread',max(abs(m-a[ix])))
    return a,w
def fspace(n):
    return 2*np.pi*np.array(list(product(range(n),repeat=3)))/n
def terms(a,w,n,Nt,G,L,S):
    assert 2*S*n<G
    p=fspace(G);B=1-float(M)+float(r)*(1-np.cos(p)).sum(1)
    ss=(np.sin(p)**2).sum(1);t=np.exp(1j*p@D[3:,1:].T).mean(1)
    out=np.zeros((L+1,len(p)),complex)
    for m,c in zip(a,w):
        aa=B*B+ss+abs(t)**2+m
        ll=(aa+np.sqrt((aa-2*B*abs(t))*(aa+2*B*abs(t))))/2
        ww=(B*t/ll)**Nt;out[0]+=c*np.log(ll);power=ww.copy()
        for j in range(1,L+1):out[j]-=c*power/(Nt*j);power*=ww
    fs=[np.fft.fftn(x.reshape((G,)*3))/G**3 for x in out];co={}
    for l0 in range(-L,L+1):
        for ll in product(range(-S,S+1),repeat=3):
            if l0==0 and not any(ll):continue
            k=np.array((l0,*ll));v=fs[l0][tuple(np.array(ll)*n%G)] if l0>=0 else fs[-l0][tuple(-np.array(ll)*n%G)].conjugate()
            for j,c in [(1,18),(2,18),(3,6)]:
                kq=tuple(j*k);co[kq]=co.get(kq,0)-2*c*Nt*n**3*(-1)**l0*v
    return np.array(list(co)),np.array(list(co.values()))
def fft(K,C,Q):
    f=np.zeros((Q,)*4,complex);np.add.at(f,tuple((K%Q).T),C)
    return (np.fft.ifftn(f)*Q**4).real
def integrate(K,C,Q):
    y=fft(K,C,Q);d=y-y.min();logZ=sc.logsumexp(-d)-4*np.log(Q);w=np.exp(-d-sc.logsumexp(-d))
    th=2*np.pi*np.arange(Q)/Q
    print('Q',Q,'span',d.max(),'KL',-np.sum(w*d)-logZ,'logZ/min',logZ)
    for i in (0,1):
        J=fft(K,1j*K[:,i]*C,Q);H=fft(K,-K[:,i]**2*C,Q)
        jm=np.sum(w*J);v=np.sum(w*(J-jm)**2);h=np.sum(w*H)
        marg=w.sum(axis=tuple(k for k in range(4) if k!=i))
        print('axis',i,'Jmean',jm,'contact',h,'connected',v,'Ward',h-v,'charge-one',marg@np.exp(3j*th))
def diff(a,w,n,Nt,theta,reference):
    p=fspace(n);ans=0.
    for j,c in [(1,18),(2,18),(3,6)]:
        def value(pp,th):
            pp=pp+j*np.asarray(th[1:])/n
            B=1-float(M)+float(r)*(1-np.cos(pp)).sum(1);ss=(np.sin(pp)**2).sum(1)
            t=np.exp(1j*pp@D[3:,1:].T).mean(1)*np.exp(1j*j*th[0]/Nt)
            b=B[:,None];u=abs(t[:,None]);aa=b*b+ss[:,None]+u*u+a
            L=(aa+np.sqrt((aa-2*b*u)*(aa+2*b*u)))/2
            return np.log(L)+2/Nt*np.log(abs(1+(b*t[:,None]/L)**Nt))
        for start in range(0,len(p),2048):
            pp=p[start:start+2048];ans-=2*c*Nt*np.sum((value(pp,theta)-value(pp,reference))@w)
    return ans
def ward(root,n,G,Nt=None,L=2,S=1):
    if Nt is None:Nt=2*n
    a,w=native(root);K,C=terms(a,w,n,Nt,G,L,S);ref=np.zeros(4)
    ev=lambda th:np.dot(np.exp(1j*K@th),C).real
    for th in [np.pi*np.array([.75,.5,.5,.5]),*np.random.default_rng(20261212).uniform(0,2*np.pi,(2,4))]:
        x=diff(a,w,n,Nt,th,ref);y=ev(th)-ev(ref);print('paired direct',x,'FFT',y,'error',x-y)
    for Q in (16,24,32,40):integrate(K,C,Q)
def longquad(root,n,Gs):
    a,w=native(root)
    for G in Gs:
        dt=np.longdouble;pi=np.arccos(dt(-1));rr=dt(r.numerator)/r.denominator;MM=dt(M.numerator)/M.denominator
        p=2*pi*np.arange(G,dtype=dt)/G;co=np.cos(p);ss=np.sin(p)**2;t2=(1+co)/2
        B=1-MM+rr*(3-co[:,None,None]-co[None,:,None]-co[None,None,:])
        s2=ss[:,None,None]+ss[None,:,None]+ss[None,None,:];u=t2[:,None,None]*t2[None,:,None]*t2[None,None,:]
        f=np.zeros_like(B)
        for m,c in zip(a,w):
            A=B*B+s2+u+dt(m);rad=(u+s2+dt(m)-B*B)**2+4*B*B*(s2+dt(m))
            f+=int(c)*np.log((A+np.sqrt(rad))/2)
        idx=(-np.arange(G))%G
        for i in range(3):f=(f+np.take(f,idx,axis=i))/2
        f-=f.mean(dtype=dt);h=fftn(f)/G**3
        print('n,G',n,G,'direct cos',np.mean(f*np.cos(n*p)[:,None,None],dtype=dt),'FFT',h[n,0,0])
        assert 2*n<G
        K=[];C=[]
        for l in product(range(-1,2),repeat=3):
            if not any(l):continue
            v=h[tuple(np.array(l)*n%G)].real
            for j,c in [(1,18),(2,18),(3,6)]:
                K.append((0,*[j*x for x in l]));C.append(float(-2*c*2*n**4*v))
        integrate(np.array(K),np.array(C),32)
if __name__=='__main__':
    if sys.argv[1]=='patch':patch()
    elif sys.argv[1]=='ward':ward(sys.argv[2],*map(int,sys.argv[3:]))
    elif sys.argv[1]=='long':longquad(sys.argv[2],int(sys.argv[3]),list(map(int,sys.argv[4:])))
