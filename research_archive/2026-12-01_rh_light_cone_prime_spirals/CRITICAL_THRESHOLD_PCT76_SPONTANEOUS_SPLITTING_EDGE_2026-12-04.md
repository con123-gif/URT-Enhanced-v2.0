# PCT76 — spontaneous reciprocal splitting at a continuum edge
2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped spectral identities; local numerical experiment. P1/G1 OPEN. Manager handoff M76. No notification.

Preflight: PCT75 b453c3e2b8d4e33aba7e50228e16e00b0305b1f9 retrieved; root AGENTS, state/log/protocol/continuity heads, BOARD M76, CRITICAL_THRESHOLD main tail and directory index, AS53, AS67, AS80, PG69, PS32 consulted. Latest orchestrator PASS 47435189664, not this experiment. M76 requests spontaneous receiver rather than engineered contacts. AS53 already covers pair association with local optical phonons; PCT74 covers two-body binding; PCT75 spectator channel. Here test spontaneous parent decay into two independently moving daughters, with edge shifts and survival measured, rather than another collision. Standard Fano-Anderson physics (Longhi 2007 https://doi.org/10.1140/epjb/e2007-00143-2), not literature priority. Full auxiliary and historical archive not inspected. No Cathedral gates, queues, workflows, board or schedules modified.

Hypothesis: spontaneous splitting into conserved reciprocal daughter waves near a spectral edge could produce a native scale and residual survival, with no imposed prime or zeta frequencies. Distinguishable species A,B,C, local conversion A_j <-> B_j C_j (or finite relative offsets), autonomous Hermitian hopping and conversion. N_A+N_B and N_A+N_C separately conserved; sector of both charges one, total momentum zero. Reduced basis parent A and relative coordinate r of two daughters; choosing nearest neighbor daughter hopping with sum J sets pair dispersion J*4 sin²(q/2). Shift energy zero to lower two-daughter band edge and choose bare parent there (explicit calibration, not spontaneous tuning). Units J, hbar/J, lattice spacing. Positive physical offsets can be restored using the fixed conserved charges. g dimensionless conversion energy in units J. Finite offset real amplitudes f_r normalized sum f_r²=1, vertex W(q)=|sum_r f_r exp(iqr)|². Parent and daughter exchange is reciprocal, no external drive, individual daughter counts not separately conserved. Power-law dispersions epsilon=(2|sin(q/2)|)^p for p=1,2,3,4 are control Hamiltonians, p=1,3 not strictly local; p=4 finite-range engineered. 2D nearest-neighbor control uses sum along axes. Random positive three-range hopping and seeded random four-offset vertex (one seed each), normalized mean W=1; hopping strengths sum one, curvature need not match.

Exact lower isolated energy -delta: delta=g² I1(delta), I_j=mean_q W(q)/(delta+epsilon(q))^j. I1 positive decreasing so unique root; parent probability in normalized bound state Z=[1+g² I2]^-1. This equals spectral weight of initial bare parent on the bound mode. Contribution to parent survival amplitude is Z exp(i delta t); cannot infer entire long-time survival from Z² without accounting for other poles and continuum. For nonzero W(0), p>1 in 1D, rescale q=delta^(1/p) u: I1~C delta^(1/p-1) and I2/I1~(1-1/p)/delta, from integrable rescaled kernels (C=W(0) times curvature factor and integral). Hence delta proportional to g^(2p/(2p-1)) and Z tends to p/(2p-1). For p=2 constant coupling I1=1/sqrt(delta(delta+4)), I2=(delta+2)/[delta(delta+4)]^(3/2). For 1D p=1, I1~log(1/delta)/pi, Z tends to one; for 2D p=2, I1~log(1/delta)/(4pi), Z tends to one. Logarithmic correction in an independently defined material spectrum is conventional density-of-states phase space, NOT logarithmic arithmetic spectrum or time. 2D I1=2 K(m)/(pi*(delta+4)), m=(4/(delta+4))², I2=2 E(m)/(pi*delta*(delta+8)). These are standard complete elliptic integrals in parameter convention. Nodal vertex f=(1,-1)/sqrt(2) has W=1-cos q=epsilon/2 for nearest-neighbor 1D, hence I1=(1-delta/sqrt(delta(delta+4)))/2 ->1/2; delta~g²/2 and Z->1. A change in the local conversion symmetry changes the scale exponent despite unchanged receiver spectrum and conserved charges. No RH critical value imposed or derived. Weak coupling residue is a property of a prepared bare parent at a tuned band edge, not a universal fraction.

Local Python/SciPy executed 56 continuum roots (8 profiles times 7 couplings), 12 real-space quantum trajectories (1024/2048 relative sites, g=.1,.2, T=160, 201 samples), and a disconnected null. First continuum run emitted quadrature warnings at unnecessarily tiny bracket delta; corrected via log integration coordinate, tightened bracket to [-30,5] in log delta, made warnings fatal, and added independent exact/elliptic checks. Final script executed with no warning and all assertions passed. No tolerances relaxed. No measured physical data. At g=1e-4, rows [dimension, p, vertex, slope fitted last 3 g, delta, Z] (rounded):
[1,1,const,1.88079,5.74807e-8,.947529]
[1,2,const,1.333331,2.92402e-6,.6666665]
[1,3,const,1.200227,8.93849e-6,.6000455]
[1,4,const,1.143183,1.48137e-5,.5715070]
[1,2,node,1.999861,4.99982e-9,.9999823]
[1,2,random,1.343416,4.42031e-7,.6687958]
[1,random,const,1.334542,1.95217e-6,.6669206]
[2,2,const,1.900339,1.69946e-8,.9552695].
Rows for N=2048 dynamics [g,vertex,delta,Z,mean parent survival last 50 samples]:
[.2,const,.07323637,.66269494,.44697660]
[.2,node,.01863796,.96490642,.92848815]
[.2,random,.02309725,.83649488,.66845594]
[.1,const,.02916944,.66506175,.50697376]
[.1,node,.00482642,.98235665,.96365208]
[.1,random,.00739626,.80473722,.63645595].
Disconnected parent survival exactly 1 (within 1e-12). Maximum norm discrepancy 9.02e-12, energy discrepancy <9.25e-14 J. Finite ring roots and residues agree with continuum within 1e-5 relative delta/absolute Z (asserted); ring-size mean survival difference <1e-7 (asserted). Finite-time oscillations remain, especially weak/random, so do not identify last-window mean with asymptotic residue.

Physical discriminator: tune independently measured parent energy to daughter band minimum, calibrate g from microscopic conversion matrix element, measure below-band shift and spectral weight as g varies, change relative contact sign while retaining same total squared coupling. Observe quadratic rather than 4/3 exponent for the nodal nearest-neighbor coupling; compare dimensional and power-law controls. Limitations: prescribed bare edge, selected microscopic conversion term, no derivation of actual material constitutive constants, reduced conserved-charge sector, one random sample each, finite duration and finite ring, no rigorous numerical quadrature enclosure or laboratory validation, no exhaustive novelty review. No prime statistics, RH modes or universal threshold. Next: do not sweep this standard Fano model further; test an independently generated conversion vertex or dynamical detuning rather than calibrated edge. Manager audit of scaling and distinction from PCT74 requested via this note. Previous evidence preserved.

Replay (local Python, OPENBLAS_NUM_THREADS=1; output pct76.json):
~~~python
import numpy as np,json
from scipy.integrate import quad,IntegrationWarning
from scipy.optimize import brentq
from scipy.special import ellipk,ellipe
import warnings
from scipy.sparse import diags,coo_matrix
from scipy.sparse.linalg import expm_multiply
warnings.simplefilter("error",IntegrationWarning)
rng=np.random.default_rng(761204)
weights=rng.uniform(.2,1,3);weights/=sum(weights)
coeff=rng.normal(size=4);coeff/=np.linalg.norm(coeff)
def eps(q,p):
    if p=='random':return sum(a*4*np.sin((i+1)*q/2)**2 for i,a in enumerate(weights))
    return (2*abs(np.sin(q/2)))**p
def w(q,shape):
    if shape=='node':return 2*np.sin(q/2)**2
    if shape=='random':return abs(sum(a*np.exp(1j*i*q) for i,a in enumerate(coeff)))**2
    return 1.
def integrals(d,p,shape,delta):
    if d==2:
        def f(q,j):
            a=delta+4*np.sin(q/2)**2; b=a+4
            return 1/np.sqrt(a*b) if j==1 else (a+2)/(a*b)**1.5
    else:
        def f(q,j):return w(q,shape)/(delta+eps(q,p))**j
    scale=min(1.,delta**(1/(2 if p=='random' else p)))
    return [quad(lambda t:f(scale*np.expm1(t),j)*scale*np.exp(t),0,np.log1p(np.pi/scale),epsabs=1e-9,epsrel=2e-10,limit=150)[0]/np.pi for j in (1,2)]
def root(d,p,shape,g):
    def f(x):
        a=np.exp(x);return a-g*g*integrals(d,p,shape,a)[0]
    delta=np.exp(brentq(f,-30,5,xtol=1e-12));i1,i2=integrals(d,p,shape,delta);Z=1/(1+g*g*i2)
    assert abs(delta-g*g*i1)/delta<1e-9
    if d==1 and p==2 and shape=='constant':
        a=delta*(delta+4);assert abs(i1*np.sqrt(a)-1)<1e-8 and abs(i2*a**1.5/(delta+2)-1)<1e-8
    if d==2:
        a=delta+4;m=(4/a)**2;assert abs(i1/(2*ellipk(m)/(np.pi*a))-1)<2e-7 and abs(i2/(2*ellipe(m)/(np.pi*delta*(delta+8)))-1)<2e-7
    return delta,Z
def dynamics(N,g,shape,T):
    n=N+1;r=np.arange(N);rows=np.r_[r+1,r+1];cols=np.r_[(r+1)%N+1,(r-1)%N+1];data=-np.ones(2*N)
    if shape=='node':ids=np.array([1,2]);v=g*np.array([1,-1])/np.sqrt(2)
    elif shape=='random':ids=1+np.arange(len(coeff));v=g*coeff
    else:ids=np.array([1]);v=np.array([g])
    H=coo_matrix((np.r_[data,v,v],(np.r_[rows,np.zeros(len(ids),int),ids],np.r_[cols,ids,np.zeros(len(ids),int)])),shape=(n,n)).tocsr()+diags(np.r_[0,np.full(N,2.)]);z=np.zeros(n,complex);z[0]=1
    X=expm_multiply(-1j*H,z,start=0,stop=T,num=201);P=abs(X[:,0])**2;norm=np.sum(abs(X)**2,axis=1);E=np.einsum('ij,ij->i',X.conj(),(H@X.T).T).real
    q=2*np.pi*np.arange(N)/N;es=eps(q,2);vs=g*g*w(q,shape)/N
    def eq(x):return x-np.sum(vs/(x+es))
    delta=brentq(eq,1e-14,2.);Z=1/(1+np.sum(vs/(delta+es)**2))
    dc,zc=root(1,2,shape,g)
    out=dict(N=N,g=g,shape=shape,T=T,delta=delta,Z=Z,continuum_delta=dc,continuum_Z=zc,mean_last=P[-50:].mean(),min_last=P[-50:].min(),max_last=P[-50:].max(),normerr=max(abs(norm-1)),energyerr=max(abs(E)))
    assert out['normerr']<1e-8 and out['energyerr']<1e-8 and abs(delta/dc-1)<1e-5 and abs(Z-zc)<1e-5
    return out
if __name__=='__main__':
    rows=[];gs=[.1,.03,.01,.003,.001,.0003,.0001];configs=[(1,1,'constant'),(1,2,'constant'),(1,3,'constant'),(1,4,'constant'),(1,2,'node'),(1,2,'random'),(1,'random','constant'),(2,2,'constant')]
    for d,p,s in configs:
        vals=np.array([root(d,p,s,g) for g in gs]);slope=np.polyfit(np.log(gs[-3:]),np.log(vals[-3:,0]),1)[0];out=dict(d=d,p=p,shape=s,delta=vals[:,0].tolist(),Z=vals[:,1].tolist(),slope=slope);rows.append(out);print(out,flush=True)
        if d==1 and s=='constant' and p in (2,3,4):assert abs(slope-2*p/(2*p-1))<.015 and abs(vals[-1,1]-p/(2*p-1))<.005
        if d==1 and p==2 and s=='node':assert abs(slope-2)<.005 and vals[-1,1]>.999
    dyn=[]
    for g in [.2,.1]:
        for s in ['constant','node','random']:
            for N in [1024,2048]:
                a=dynamics(N,g,s,160);dyn.append(a);print(a,flush=True)
    H=diags(np.r_[0,np.ones(32)]);z=np.zeros(33,complex);z[0]=1;X=expm_multiply(-1j*H,z,start=0,stop=160,num=201);assert np.max(abs(X[:,0]-1))<1e-12
    for a,b in zip(dyn[::2],dyn[1::2]):assert abs(a['mean_last']-b['mean_last'])<1e-7
    json.dump(dict(gs=gs,weights=weights.tolist(),coeff=coeff.tolist(),rows=rows,dyn=dyn),open('pct76.json','w'),indent=2)
~~~
