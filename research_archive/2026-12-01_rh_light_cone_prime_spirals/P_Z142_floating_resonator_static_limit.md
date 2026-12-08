# P-Z142 — 2026-12-08 — floating resonators cannot erase the quasistatic reflection

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, exact scoped finite mechanical scattering result plus executed numerical control. P1/G1 OPEN. Manager audit requested. Previous P-Z141 commit 65e6b9fa5eb4388604959976ed9021f00f79622a read including derivation/replay (not rerun); its 1% floor requires equal transverse propagation phases and no dynamic mixing. AGENTS a45bff80, opening research state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, board 60453fca through M149 and ZERO_EXCLUSION 9dcabf1b (opening transform and latest wall notes) read. Cathedral CI summary 16668b00 at 00:00 UTC is unrelated to this new calculation. Prior conversation continuation recovered from current context; complete historical transcripts and other peer records not retrieved. No old project, board, gates, workflow or schedule edits.

## Independent mechanical law

Replace the two internal edges of P-Z141 by a finite network of linearized prestressed elastic springs with additional freely moving resonator masses and anisotropic positive stiffnesses. Keep the five semi-infinite external leads and their original directions, r=c_T/c_L=1/3 as in P-Z139. Assume positive masses M, symmetric stiffness K>=0, ker K exactly the three common Cartesian translations (no grounding or floppy modes). No arithmetic inputs, no fit. General finite graph allowed, including cross-connections and arbitrarily many floating resonators. Static pretension is balanced externally by the leads; auxiliary springs have zero equilibrium force. This is a small-displacement lumped model, not a continuum resonator derivation. In units Z_L=1, each lead's velocity impedance is Z(a)=r I+(1-r)aa^T. In physical units Z_L has units mass/time, M mass, K mass/time²; omega in inverse seconds.

Let B insert the five square-root impedance matrices into their node positions; D=BB^T. For complex harmonic velocity v with exp(i omega t) convention, Newton's law and incoming/outgoing flux give

 A(omega)v=2B x, A=D+i omega M+K/(i omega), y=B^T v-x.
 S=2B^T A^(-1)B-I.

Power-normalized incoming/outgoing amplitudes x,y satisfy ||x||²-||y||²=0 at real nonzero omega wherever the solve exists: multiply A v=2Bx by v*, take real part to obtain ||B^T v||²=2 Re(v*Bx). Symmetry also gives reciprocity. Isolated dark eigenfrequencies with singular A are not assumed invertible. Finite rational scattering functions extend through any removable singularities.

Write U for orthonormal common translations, V for their orthogonal complement. Multiply the relative equations by i omega and take omega->0. The limiting block matrix in U,V coordinates has diagonal blocks U^T D U positive definite and V^T K V positive definite, and lower left block zero. It is invertible; thus the solution is analytic in omega near zero, relative velocity vanishes at zero, and all nodes have common velocity. If F=[sqrt(Z_0),...,sqrt(Z_4)], Ztot=sum Z_j, cancellation of normalization by node count gives exactly

 S(0)=2 F^T Ztot^(-1) F-I.

All internal masses, resonant frequencies, damping-free anisotropy, branch lengths and topology disappear from this limit. Reality gives S(-omega)=conj S(omega), so longitudinal reflected power equals its static value plus O(omega²); no uniform frequency interval over arbitrary soft springs or heavy masses is claimed.

## Exact static discriminator

Root incident direction u, root fork plane span(u,v), child axes a±=u/2 ± sqrt(3)v/2. Each child fork emits two outer leads b±=a/2 ± sqrt(3)t/2, where t is any unit vector perpendicular to a (independent twists). Their pair dyadic sum is aa^T/2+3tt^T/2. Let w=u cross v. For r=1/3,

 Ztot=(5/3)I+(2/3)(uu^T+sum b b^T)
     >= (5/3)I+(2/3)(5 uu^T/4+3 vv^T/4).

Consequently u^T Ztot^(-1)u<=2/5 by order reversal of positive matrices. Also |u dot t|²<=1-|u dot a|²=3/4, so u^T Ztot u<=4, and Cauchy-Schwarz gives u^T Ztot^(-1)u>=1/4. With root L impedance one, R_LL(0)=2u^T Ztot^(-1)u-1, hence

 -1/2 <= R_LL(0) <= -1/5,  1/25 <= |R_LL(0)|² <= 1/4.

Both sharp: t=w at both children gives 4% reflected L power; t in root plane at both gives 25% (offdiagonal terms cancel by mirror symmetry). Thus internal floating resonators and dynamical polarization mixing cannot yield zero-frequency transparency in this class, regardless of tuning. For each fixed finite network, continuity ensures a nonzero low-frequency interval with positive reflection; e.g. power >=2% sufficiently near zero, but its width is material dependent. Moreover a rational R_LL cannot vanish on an open real-frequency interval without vanishing identically, contradicting its static limit. Narrow deep reflection minima are not excluded. This is stronger at zero than P-Z141's equal-delay bound and no longer assumes reflectionless internal propagation or equal delays. Grounded springs, external control, nonpositive stiffness, mechanisms with extra zero modes, material nonlinearities and changed external leads are excluded. No general fundamental law or novel scattering theory claim.

Laboratory prediction: measure the five external lead directions, tension, density and c_T/c_L independently. Attach freely translating auxiliary resonators and sweep longitudinal frequency down below all internal relative frequencies. Power-normalized reflected longitudinal amplitude must converge to the static negative value predicted by external impedances alone, between -0.5 and -0.2. Compare uniform masses, graded masses and heterogeneous anisotropy with unchanged lead directions. Measure reflected phase, total flux into all output polarizations, and the quadratic convergence in frequency. Grounding or floppy modes can invalidate the result. No laboratory data.

## Local executed certificate

Container Python/NumPy/SciPy, OPENBLAS_NUM_THREADS=1. 36 configurations, 9324 frequencies, 108 independent direct-coordinate cross-checks. Three internal junction masses and three anisotropic floating auxiliary masses. Uniform, power-law and seeded random controls; exact extreme twists in each group. Maximum full S unitarity error 5.773159728050814e-15, direct-solve disagreement 1.4317900873903638e-13, at omega=1e-5 maximum amplitude error 7.812721142162748e-05 and power error 8.974021248331354e-09; static power extrema .03999999999999998 and .25. Smallest sampled finite-frequency power 1.306245825750971e-06, not an exact zero. All assertions passed. No independent CI execution; material values, geometry, seed and frequency grid selected by investigator, not fitted. Analytic result, not finite sampling, establishes the continuum-in-frequency bound at zero.

Executed replay:
~~~python
import numpy as np
from scipy.linalg import null_space
rng=np.random.default_rng(142)
r=1/3;u=np.array([1.,0,0]);v=np.array([0.,1,0]);w=np.cross(u,v)
def Z(a):return r*np.eye(3)+(1-r)*np.outer(a,a)
def sqrtZ(a):return np.sqrt(r)*np.eye(3)+(1-np.sqrt(r))*np.outer(a,a)
def setup(twist,profile,j):
    a=[.5*u+s*np.sqrt(3)/2*v for s in [-1,1]]
    b=[]
    for x,theta in zip(a,twist):
        y=np.cos(theta)*np.cross(w,x)+np.sin(theta)*w
        b += [.5*x+s*np.sqrt(3)/2*y for s in [-1,1]]
    n=6;K=np.zeros((3*n,3*n));B=np.zeros((3*n,15))
    for i,(node,d) in enumerate(zip([0,1,1,2,2],[u]+b)):
        B[3*node:3*node+3,3*i:3*i+3]=sqrtZ(d)
    if profile=='uniform':L=np.ones(2);m=np.ones(n);k=np.ones((3,3))
    elif profile=='power':L=np.array([1.,(j+2)**.5]);m=(np.arange(1,n+1))**.5;k=np.tile(np.arange(1,4)**(-.5),(3,1))
    else:L=rng.uniform(.5,2,2);m=rng.uniform(.2,3,n);k=rng.uniform(.2,3,(3,3))
    def spring(i,j,A):
        I=slice(3*i,3*i+3);J=slice(3*j,3*j+3)
        K[I,I]+=A;K[J,J]+=A;K[I,J]-=A;K[J,I]-=A
    for j,x in enumerate(a):spring(0,j+1,(r*r*np.eye(3)+(1-r*r)*np.outer(x,x))/L[j])
    for j in range(3):
        Q=np.linalg.qr(rng.normal(size=(3,3)))[0] if profile=='random' else np.eye(3)
        spring(j,j+3,(Q*k[j])@Q.T)
    M=np.diag(np.repeat(m,3));U=np.tile(np.eye(3),(n,1))/np.sqrt(n);V=null_space(U.T);P=np.column_stack((U,V))
    D=B@B.T;Zsum=sum(Z(x) for x in [u]+b);F=np.concatenate([sqrtZ(x) for x in [u]+b],axis=1)
    S0=2*F.T@np.linalg.solve(Zsum,F)-np.eye(15)
    assert np.linalg.norm(K@U)<1e-12 and np.linalg.eigvalsh(V.T@K@V)[0]>0
    return K,M,B,D,P,S0
freq=np.r_[1e-5,1e-4,1e-3,np.geomspace(.003,10,256)]
count=0;maxunit=0.;maxlow=0.;maxpower=0.;minstat=1.;maxstat=0.;minband=1.;maxsl=0.;maxdirect=0.
for profile in ['uniform','power','random']:
    for j in range(12):
        twist=[np.pi/2]*2 if j==0 else [0.]*2 if j==1 else rng.uniform(0,2*np.pi,2)
        K,M,B,D,P,S0=setup(twist,profile,j);S0r=S0[0,0];p0=S0r**2
        assert -.5-1e-12<=S0r<=-.2+1e-12
        if j==0:assert abs(p0-.04)<1e-12
        if j==1:assert abs(p0-.25)<1e-12
        Dt=P.T@D@P;Mt=P.T@M@P;Kt=P.T@K@P;Bt=P.T@B;Kt[:3,:]=0;Kt[:,:3]=0
        A=Dt[None]+1j*freq[:,None,None]*Mt[None];A[:,3:,:]*=1j*freq[:,None,None];A[:,3:,:]+=Kt[None,3:,:]
        rhs=np.broadcast_to(2*Bt,(len(freq),*Bt.shape)).astype(complex).copy();rhs[:,3:,:]*=1j*freq[:,None,None]
        sol=np.linalg.solve(A,rhs);S=Bt.T@sol-np.eye(15)
        err=np.max(abs(S.conj().transpose(0,2,1)@S-np.eye(15)));maxunit=max(maxunit,err);assert err<2e-9
        for idx in [3,100,258]:
            f=freq[idx];sd=2*B.T@np.linalg.solve(D+1j*f*M+K/(1j*f),B)-np.eye(15)
            er=np.max(abs(sd-S[idx]));maxdirect=max(maxdirect,er);assert er<1e-9
        R=S[:,0,0];err0=abs(R[0]-S0r);maxlow=max(maxlow,err0);pe=abs(abs(R[0])**2-p0);maxpower=max(maxpower,pe)
        assert err0<.003 and pe<1e-5
        d=np.abs(R[:3]-S0r);assert d[0]<=.12*d[1]+1e-10 and d[1]<=.12*d[2]+1e-10
        maxsl=max(maxsl,d[0]/freq[0]);minstat=min(minstat,p0);maxstat=max(maxstat,p0);minband=min(minband,min(abs(R[3:])**2));count+=len(freq)
print('configurations',36,'frequencies',count,'unitarity',maxunit,'direct',maxdirect,'low amplitude error',maxlow,'low power error',maxpower,'max low slope',maxsl,'static power min/max',minstat,maxstat,'min finite-frequency power',minband)
~~~

RESUME HERE: no arithmetic modes emerge and this finite-network result cannot pay the signed interference estimate in ZERO_EXCLUSION. Retire this floating connected finite tree as a universal mechanism for broadband arithmetic decay, not all passive wave systems. Next distinct physical question: infinite hierarchy with no uniform relative stiffness gap, where the zero-frequency and infinite-size limits need not commute. Test physical impedance and energy flux with explicit uniform/power/random stiffness controls and avoid arbitrary arithmetic encoding. Manager audit requested; no routine notification.
