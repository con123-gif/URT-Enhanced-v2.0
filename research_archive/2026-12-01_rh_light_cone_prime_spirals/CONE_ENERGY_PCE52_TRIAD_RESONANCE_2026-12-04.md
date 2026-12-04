# PCE52 — reciprocal longitudinal pump creates opposite polarization charges, with rational material-selected triads

2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the selection rule and finite Galerkin weak-pump limit; numerical finite-time nonlinear result only. P1/G1 OPEN. Manager audit requested. Continuation of PCE51 commit 3a067f8d32f0b08ad3ea3f53d560c4f2a09849e8 (exact source diff recovered), BOARD blob f64aab6be2231fd92596ac17d08aed2193267248 (M54 retains native rotor participation and nonlinear leakage assignment). AGENTS 8db0201d, continuity 61459cfd, state d5399d3e, protocol ca67d897 and log 84ce8d89 sampled; CONE_ENERGY 66f5f61a historical C1 sampled. Full earlier auxiliary records and original conversation receipts not exhaustively recovered. No claim of literature priority. Distinct from manager phase slips and chiral waves. No gates, old files, registry or protected workflow changed. No notification warranted: ordinary parametric resonance, not evidence of arithmetic-specific law.

## Exact selection rule; leading-order growth prediction

Use PCE51 leading geometric strain string on x in [0,pi], fixed ends, unit scaled transverse speed, native longitudinal inertia and axial speed c>1. Time unit L_phys/(pi v_transverse), displacement unit L_phys/pi, c=v_axial/v_transverse dimensionless. Hamiltonian H=<(|u_t|²+w_t²+|u_x|²+c²(w_x+|u_x|²/2)²)/2>, <f>=(2/pi) integral f. No external forcing in this Hamiltonian. The exact solution u=0, w=sum_m B_m cos(cm t+theta_m) sin(mx) is periodic with period 2pi/c. Perturbations of either transverse polarization obey the same linear system q''+K(t)q=0:
 
K_nk=n² delta_nk+c² sum_m B_m cos(cm t+theta_m) S^m_nk,
S^m_nk=(mnk/2)(1_{m=|n-k|}+1_{m=n+k}).

This follows directly from the triple cosine integral. Positive pump strain small enough gives instantaneous positive stiffness (1+c²w_x>0), but it does not guarantee time-dependent stability. In the reciprocal problem pump energy supplies growth. The exact total transverse angular momentum J=<u cross u_t> remains conserved, including for the linear transverse perturbation system because K symmetric. Axial oscillation carries no such charge.

Expand q_n=(a_n exp(int)+conj(a_n)exp(-int))/sqrt(n) for a real polarization. In the weak-amplitude limit B=epsilon b, first-order rotating-wave averaging retains sum resonance cm=n+k or difference resonance cm=|n-k| with nonzero S. For c>1 difference resonance impossible, since m=|n-k| would require c=1 and m=n+k would require c<1. Sum resonance with m=n+k would also require c=1. Thus all first-order resonant interactions require

c=(n+k)/|n-k|, n != k, m=|n-k|.

These are rational material-speed ratios, not universal constants. This is a necessity for the first-order three-wave coupling, not exclusion of higher-order or finite-amplitude resonances. In particular c=5 gives n=2m,k=3m. The pair frequencies are integer harmonics of the tension wave. The material ratio is set independently; nothing generates it autonomously. For finite mode sets at fixed exact c, integrating the interaction-picture generator for one common period (when c rational) retains precisely resonant terms; finite-dimensional perturbation of the identity monodromy gives the leading growth rates. For irrational c with no first-order resonances the bounded primitive of the finite off-resonant exponential sum removes the O(epsilon) generator by a near-identity change of variables, leaving O(epsilon²) on the weak-pump timescale. No infinite-mode uniform estimate follows.

At exact resonance, a'=i G conj(a), G_nk=c² sum_m B_m exp(i theta_m) S^m_nk 1_{cm=n+k}/(4 sqrt(nk)). G complex symmetric. The doubled generator [0,iG;-i conj(G),0] is Hermitian and squares to diag(GG*,G*G); maximal real exponent to first order is the largest singular value of G, with an O(epsilon²) correction at fixed finite rational c. This works for interfering multitone pumps, not an assumption of random phases.

For one isolated pair at detuning Delta=cm-n-k=O(epsilon), rotate each complex envelope by exp(i Delta t/2); the resulting 2x2 generator for (a_n,conj(a_k)) has diagonal (-i Delta/2,+i Delta/2) and offdiagonal (iG,-i conj(G)). Squaring gives the weak-amplitude growth law

lambda=sqrt(max(0, |G|²-Delta²/4)), |G|=c² |B| m sqrt(nk)/8.

For single m=1, n=2,k=3 near c=5 this is the unique first-order growing pair in the retained bandwidth. Near the band edge this is a leading-order statement, not an exact finite-amplitude stability boundary. A circular seed in mode n preferentially stimulates the opposite rotating component in mode k (real polarization system identical for both coordinates; phase-conjugate envelopes). Total J is conserved, so growth of both opposite signed charges can occur without net charge creation. This is an explicit counterexample to equating positive instantaneous wave energy with no exponential amplification.

## Executed local certificate and physical discriminator

Python/NumPy/SciPy, OPENBLAS_NUM_THREADS=1, fixed RNG seed 521204. Three exact overlap matrix checks; 18 full linear monodromy comparisons at c=5, three strain scales and six pump profiles (uniform, two power laws, three randomized, with independent phases). Largest relative growth error at smallest scale 0.00025227291844842625. Seven detuning comparisons, max rate error divided by central leading rate 0.0004790767547912416. Nine nonresonant controls including irrational and random speed ratios (explicit finite-mode detuning check); max observed rate divided by central rate 2.6582423086144252e-12. Maximum monodromy symplectic residual 9.27757870528012e-12. These finite observations do not prove exact stability outside the tongue.

Three full reciprocal nonlinear Hamiltonian integrations with N=3 transverse and M=6 axial modes, initial axial displacement B=.002 and circular transverse n=2 seed B/100. No prescribed pump after initial preparation. At c=5, peak quadratic transverse energy / total initial H = 0.9997781456542318, minimum J3/H0=-0.19994852499687987 (dimensionless units). At c=4.7 and 5.3 peak fractions 3.700466096730274e-05 and 2.9430389744014424e-05 respectively. Max relative H drift 4.6443442758281606e-08, max total-J drift divided by H0 2.785007231729113e-12. All assertions passed. Quadratic transverse energy is an independently defined nonnegative part of H, not the entire nonlinear energy; this reports transient pump conversion, not irreversible capture. Parameters, cutoff, controls and observation window investigator-selected without fitting. No laboratory data.

Physical test: tension-tunable extensible elastic string, independently calibrate axial and transverse propagation speeds. Prepare axial standing mode 1, weak circular transverse spatial mode 2, measure growth of opposite handedness mode 3 and pump depletion. Sweep c through 5 and vary axial amplitude; leading bandwidth in cm-n-k is 4|G|, proportional to amplitude. Measure total polarization angular momentum, axial energy and support work/torque independently. Compare off-resonance same initial preparation and phase-random multitone axial controls. Damping, actual constitutive relation and finite supports require calibration; the ideal model is not an experimental measurement. No zeta or golden inputs or spectrum comparisons. This mechanism cannot establish RH or arithmetic uniqueness; it selects rational material-dependent triads. Higher-order resonance, continuum cutoff convergence and autonomous generation of initial axial population remain open.

Executed code (single script):

~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigvals,svdvals
rng=np.random.default_rng(521204)
N=9; n=np.arange(1,N+1); m=np.arange(1,4); x=np.pi*(np.arange(128)+.5)/128
D=np.cos(x[:,None]*n)*n; L=np.cos(x[:,None]*m)*m; fac=2/len(x)
S=np.array([fac*D.T@(L[:,j,None]*D) for j in range(len(m))])
for j,M in enumerate(m):
    expected=n[:,None]*n[None,:]*M/2*((abs(n[:,None]-n[None,:])==M).astype(float)+(n[:,None]+n[None,:]==M))
    assert np.max(abs(S[j]-expected))<1e-12
def floquet(c,B,ph):
    T=2*np.pi/c; I=np.eye(N); base=np.diag(n*n)
    def rhs(t,y):
        Y=y.reshape(2*N,2*N); K=base+c*c*np.einsum('m,mij->ij',B*np.cos(c*m*t+ph),S)
        return np.vstack((Y[N:],-K@Y[:N])).ravel()
    sol=solve_ivp(rhs,(0,T),np.eye(2*N).ravel(),rtol=2e-12,atol=2e-14,method='DOP853',max_step=T/100)
    assert sol.success
    Y=sol.y[:,-1].reshape(2*N,2*N); J=np.block([[0*I,I],[-I,0*I]])
    sym=np.max(abs(Y.T@J@Y-J)); assert sym<1e-9
    return max(np.log(abs(eigvals(Y))))/T,sym
def rwa(c,B,ph):
    G=np.zeros((N,N),complex)
    for j,M in enumerate(m):
        G+=c*c*B[j]*np.exp(1j*ph[j])*S[j]*(n[:,None]+n[None,:]==c*M)/(4*np.sqrt(n[:,None]*n[None,:]))
    return svdvals(G)[0]
maxerr=maxsym=0.; count=0
for profile in [np.ones(3),m**-1.5,m**2,*rng.uniform(.2,2,(3,3))]:
    ph=rng.uniform(-np.pi,np.pi,3); profile=profile/np.linalg.norm(m*profile)
    errs=[]
    for scale in [1e-3,3e-4,1e-4]:
        B=scale*profile; g=rwa(5,B,ph); actual,sym=floquet(5,B,ph); err=abs(actual/g-1); errs.append(err);maxsym=max(maxsym,sym);count+=1
        assert err<.035,(profile,scale,g,actual,err)
    maxerr=max(maxerr,errs[-1]); print('profile',profile,'relative errors',errs)
print('resonant profile comparisons',count,'smallest-scale maximum error',maxerr)
B=np.array([1e-4,0.,0.]);ph=np.zeros(3);g0=rwa(5,B,ph);errs=[]
for ratio in [-3,-1.5,-.75,0.,.75,1.5,3]:
    c=5+ratio*g0; g=c*c*B[0]*np.sqrt(6)/8
    expected=np.sqrt(max(0,g*g-((c-5)/2)**2)); actual,sym=floquet(c,B,ph);err=abs(actual-expected)/g0;errs.append(err);maxsym=max(maxsym,sym)
    print('detuning/g0',ratio,'observed/g0',actual/g0,'expected/g0',expected/g0);assert err<.035
controls=[np.sqrt(2),np.sqrt(3),np.pi,2.7,*rng.uniform(2.1,6.9,5)]
maxoff=0
for c in controls:
    profile=m**-1.5; b=1e-4*profile/np.linalg.norm(m*profile)
    for j,M in enumerate(m):
        mask=abs(S[j])>1e-10
        assert min(np.min(abs((n[:,None]+n[None,:]-c*M)[mask])),np.min(abs((abs(n[:,None]-n[None,:])-c*M)[mask])))>.01
    actual,sym=floquet(c,b,np.zeros(3));maxoff=max(maxoff,actual/g0);maxsym=max(maxsym,sym)
    assert actual/g0<.01,(c,actual/g0)
print('detuning max scaled error',max(errs),'off-resonance max scaled rate',maxoff,'max symplectic error',maxsym)
N2=3; M2=6; nn=np.arange(1,N2+1); mm=np.arange(1,M2+1)
DD=np.cos(x[:,None]*nn)*nn; LL=np.cos(x[:,None]*mm)*mm
def pack(q,b,v,d):return np.r_[q.ravel(),b,v.ravel(),d]
def unpack(z):return z[:6].reshape(3,2),z[6:12],z[12:18].reshape(3,2),z[18:24]
def rhs(t,z,c):
    q,b,v,d=unpack(z); u=DD@q; e=LL@b+.5*np.sum(u*u,axis=1)
    f=-fac*DD.T@((1+c*c*e)[:,None]*u); g=-fac*c*c*LL.T@e
    return pack(v,d,f,g)
def read(z,c):
    q,b,v,d=unpack(z); u=DD@q; e=LL@b+.5*np.sum(u*u,axis=1)
    H=.5*(np.sum(v*v)+d@d)+fac*.5*np.sum(np.sum(u*u,axis=1)+c*c*e*e)
    J=q[:,0]*v[:,1]-q[:,1]*v[:,0]
    Et=.5*(np.sum(v*v)+np.sum((nn[:,None]*q)**2))
    return H,J,Et
maxH=maxJ=0.
for c in [4.7,5.,5.3]:
    B=.002; A=B/100; q=np.zeros((3,2));q[1,0]=A;v=q*0;v[1,1]=2*A;b=np.zeros(6);b[0]=B;d=b*0
    sol=solve_ivp(rhs,(0,450),pack(q,b,v,d),args=(c,),rtol=2e-10,atol=2e-13,method='DOP853',max_step=.08,t_eval=np.linspace(0,450,901));assert sol.success
    vals=[read(z,c) for z in sol.y.T]; H=np.array([v[0] for v in vals]);J=np.array([v[1] for v in vals]);Et=np.array([v[2] for v in vals]);
    he=np.max(abs(H/H[0]-1)); je=np.max(abs(J.sum(axis=1)-J[0].sum()))/H[0]; maxH=max(he,maxH);maxJ=max(je,maxJ);assert he<1e-7 and je<1e-8
    frac=np.max(Et)/H[0]; opposite=np.min(J[:,2])/H[0];print('reciprocal c',c,'peak transverse fraction',frac,'min J3/H',opposite,'H error',he,'J error/H',je)
    if c==5.:assert frac>.1 and opposite<-.01
    else:assert frac<.002
print('full nonlinear max H drift',maxH,'max J drift / initial H',maxJ)
~~~

RESUME HERE: independently audit the first-order resonance rule and singular-value growth, then test whether nonlinear geometric strain feedback shifts axial/transverse speed ratio toward a resonant rational value from detuned initial preparations (no external tuning). Compare changes in effective mean tension with actual growth bandwidth and energy cost. If capture requires material-dependent initial conditions, do not promote as fundamental arithmetic mechanism. Preserve existing schedules and separate project.