# PSI34 — 2026-12-03 — nonlinear branch variance recovered by coherent local return

Preflight: root AGENTS 8db0201d, state 9ae17501, log f75c47f2, protocol ca67d897, continuity 61459cfd, BOARD P-M40 (spiral lane many-channel escape/return, no piston), previous PSI33 blob 4e5d49ceb58cd3caaeec5f2711987cfb94b15312, SPIRAL_INTERACTIONS 63cdcb79, directory listing and supplied conversation. PSI33 proved linear identical-branch return ambiguity; board C46 concerns a distinct nonlinear trapping bound, P-I40 concerns finite algebraic clocks; this work concerns nonlinear inverse branching, not trapping or frequency sweeps. No exhaustive auxiliary audit or recovery of original historical transcripts; no literature priority claimed. No dedicated AGENTS (404). General lossless Kerr coupled-mode Hamiltonians have established precedent, e.g. https://doi.org/10.1038/s41467-023-35891-9 (web excerpt checked, optical propagation version), https://doi.org/10.1016/j.photonics.2024.101316 (web excerpt checked, temporal cavity model; that paper additionally considers losses). No new Cathedral gate, queue, registry or workflow edits, since this is the explicitly separate project. CI summary not independently fetched this session.

## Exact result

A central resonator a is coupled by real g_j>0 to first sites b_j of identical finite lossless chains (positive chain length L, real hopping J). All bare frequencies equal Omega; rotate at Omega. Write G^2=sum g_j^2, u_j=g_j/G, w_j=u_j^2, sum w=1. Let H0 be the zero-diagonal real symmetric hopping matrix. Prepare central amplitude 1, all other amplitudes zero. At the first sites alone introduce a reciprocal Kerr interaction with real symmetric X, representing on-site self-Kerr and optional cross-Kerr between co-located junction modes. H=psi*H0 psi + lambda/2 sum_jk X_jk |b_j|^2 |b_k|^2. Equations i psi'=partial H/partial psi*, in particular i b_j'=(H0 psi)_j+lambda (sum_k X_jk|b_k|^2)b_j; i a'=sum g_j b_j. Action N=sum |psi|^2 and H are conserved exactly by phase symmetry and autonomous Hamiltonian evolution. Finite system globally well-posed since action sphere compact. Physical energy can include Omega N and an action unit; lambda is a dimensionless preparation action relative to a fixed reference, X has units of angular frequency per normalized reference action, G,J have units of angular frequency, t is physical time. In the numerical experiment all frequencies/time use a common independent calibration. Positive Kerr and a common sufficiently large Omega give a nonnegative physical Hamiltonian, but the derivation only needs real symmetric X. Not a full Maxwell or quantum multi-excitation model. No primes, zeta, or golden ratio encoded except a deliberately golden-weight null control.

Define d=Xw, m1=sum w_j d_j, m2=sum w_j d_j^2, V=m2-m1^2=sum w_j(d_j-m1)^2>=0. Compare a matched single bright chain with coupling G, same length and hopping, first-site Kerr coefficient m1 and same lambda. Write its central return A_eff and the original A. Then:

1. Exact all-time equality of the central return to this matched effective chain, for nonzero fixed lambda, holds if and only if V=0. In that case b_j,n=u_j B_n at every site, by invariance and uniqueness; at first sites nonlinear coefficient is lambda d_j|B_1|^2, identical over j iff d_j constant. Thus uniform self-Kerr for equally populated branches or calibrated heterogeneous X with Xw=m1*1 leaves the central ambiguity intact. Rank-one collective X=chi*11^T also leaves it intact for arbitrary weights. The criterion concerns equality to the stated single effective chain, not arbitrary competing nonlinear networks. For zero lambda all redistributions are invisible as PSI33.
2. For small t, Im A=lambda G^4 m1 t^5/20+O(t^7). Real A minus the common linear central return A0 is lambda^2 G^6 m2 t^8/224+O(t^10). Hence Re(A-A_eff)=lambda^2 G^6 V t^8/224+O(t^10), strictly positive for sufficiently small positive t when V>0. Signed phase-sensitive return thus detects a particular variance, not an arithmetic frequency ladder.
3. First-junction dark occupation D=||(I-uu^T)b||^2=lambda^2 G^6 V t^8/16+O(t^10), hence D/Re(A-A_eff) tends to 14 for V>0. This ratio is independent of G, J, X, lambda within the specified class; both signals vanish to high order, so finite precision is a serious limitation. D is a coherent projection measured by phase-resolved junction readout, NOT an independent escape probability or a first passage time.

Derivation: analytically expand psi=psi0+lambda psi1+lambda^2 psi2+... locally in t and lambda (real analytic polynomial vector field). With initial real central state, b0=-i g t+O(t^3) since the graph is bipartite. First order nonlinear drive at b is -i g G^2 d t^3 componentwise; integrating -i times this drive yields b1=-g G^2 d t^4/4+O(t^6), then a1= i G^4 m1 t^5/20+O(t^7). At second order the forcing at b is (X|b0|^2)b1 + (X[2Re(conj(b0)b1)]) b0; the second term has zero leading contribution because b0 imaginary and b1 real. Thus b2=i g G^4 d^2 t^7/28+O(t^9), a2=G^6 m2 t^8/224+O(t^10). Linear feedback or chain propagation costs at least two additional powers of time for these leading central coefficients. More generally coefficient r>=1 at b is O(t^(3r+1)), at centre O(t^(3r+2)): induction using the cubic product, sum of indices r-1 and integration; adjacent linear terms can only increase order. Bipartite parity S (+ at centre, alternating sign along chains) gives psi_-lambda=S conj(psi_lambda) at equal t by substitution; time reversal gives psi_lambda(-t)=conj(psi_lambda(t)), so the central real part is even both in lambda and t, imaginary odd in both. Therefore higher nonlinear orders cannot change the coefficients or indicated time remainders even for fixed finite lambda. The dark vector leading term is -lambda G^3 diag(u)(d-m1) t^4/4; its squared norm is even in t and has the stated leading coefficient. V=0 iff d_j all equal since w_j>0; the all-time invariant-subspace substitution proves sufficiency, the positive short-time real difference proves necessity. No assumption of random phases or statistical closure.

Concrete matched-moment counterexample: common self-Kerr X=I. Two branches w=(1/2,1/2) and three w=(2/3,1/6,1/6) both have m1=1/2, but m2=1/4 vs 11/36, V=0 vs 1/18. They have exactly identical linear return and leading nonlinear phase shift but different subsequent real return and coherent dark response. First nonlinear shift cannot identify branch count, even if all X_jj are independently calibrated. Conversely compensating self-Kerr X_jj=kappa/w_j or collective X=kappa*11^T gives exact central ambiguity for any positive weight distribution with fixed G. With arbitrary X unknown a central signal alone still does not identify branch count. No evidence of intrinsic prime selection, universal critical energy or logarithmic spectrum.

Physical experiment: prepare a single central lossless resonator and independently calibrate couplers from weak-probe normal mode splitting, Kerr shifts of isolated occupied modes and cross-Kerr shifts under separately calibrated occupancy. Match G and m1 across the two devices, compare phase-resolved central return after subtraction of common carrier, then real difference vs t^8 and independently measure projected dark occupation using coherent junction readout. V=0 controls must remain equal for all time in the ideal model. V>0 predicts factor 14 in the early-time ratio; test across preparation action and vary hopping, keeping independently calibrated inputs. Compare uniform, power, golden, and random weights; golden has no distinguished role. Finite precision, loss, unequal carrier frequencies, imperfect phase calibration, and noninstantaneous nonlinear response can obscure the t^8 signal. Do not subtract an arbitrary fitted phase or claim a universal factor outside the specified Hamiltonian. No laboratory execution.

## Executed local certificate

Local Python NumPy/SciPy DOP853 with single-thread OpenBLAS. Final complete run: 44 finite-amplitude trajectory integrations (including repeated controls), and 44 independent augmented perturbative coefficient integrations, each with same model as its corresponding trajectory, no failed assertions. 16 parameter sets each against a matched single chain, then finite-amplitude and dark-ratio controls at lambda=.4,.8,1.6 including tolerance refinement. Four sites per chain, G=1.1, J=.73, t=0..3; early coefficient times .025,.05,.1,.2. Equal bare carriers removed. Random seed 341203. Positive cross-Kerr controls from Q Q^T where Q random nonnegative entries. All parameters are investigator-chosen not fits. Max norm residual 2.220446049250313e-15; max absolute rotating-frame Hamiltonian residual 7.112366251504909e-16 (initial H=0, so not a relative energy residual). At t=.025 max relative first and second perturbative coefficient errors against leading asymptotic .0002852553034662364 and .0004864397046506763; nonzero-V variance coefficient ratio .99952923911721 to .99952923911727. Zero-V matched central return maximum discrepancy 6.407872222066844e-16. Two vs three matched example central difference maximum .0063629770217104335 over time interval. Golden weights m1=.2828596527274257, m2=.09678768225218604, V=.016778099111106195, finite matched discrepancy .0019601695449040853; random, power and concentrated controls show continuously varying variance. Finite lambda direct real-difference coefficient (Re difference/lambda^2/t^8) expected .00043937524801587345; at t=.1 values .00043604009292153,.00043605744015629,.00043607478739105, at t=.2 .00042633648347778,.00042633621242724,.00042633541621627. Dark/real difference ratios at t=.1: 13.9391482933,13.9385937014,13.9380389591; at t=.2: 13.7531374056,13.7531421343,13.7531517589. Refinement at lambda=.8 gave max central discrepancy 2.618455766672135e-16. These are finite-time asymptotic comparisons, not proof by simulation; cancellation at smaller times can cause floating-point loss. No CI replay or laboratory or independent manager audit.

Executed reproduction (same operations; output formatting compacted):

~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(341203)
G=1.1; J=.73; phi=(1+np.sqrt(5))/2
def model(w,X,L=4,lam=.8,tmax=3,rtol=2e-12):
    w=np.array(w,float); w=w/w.sum(); X=np.array(X,float); m=len(w); g=G*np.sqrt(w); n=1+m*L
    H=np.zeros((n,n)); ii=1+np.arange(m)*L
    H[0,ii]=H[ii,0]=g
    for i in ii:
        for j in range(i,i+L-1): H[j,j+1]=H[j+1,j]=J
    z0=np.zeros(n,complex);z0[0]=1
    def rhs(t,z):
        h=H@z; b=z[ii]; h[ii]+=lam*(X@abs(b)**2)*b
        return -1j*h
    t=np.unique(np.r_[np.array([.025,.05,.1,.2]),np.linspace(0,tmax,301)])
    sol=solve_ivp(rhs,(0,tmax),z0,t_eval=t,rtol=rtol,atol=rtol/20,method='DOP853',max_step=.025)
    assert sol.success
    z=sol.y.T; p=abs(z[:,ii])**2
    E=np.einsum('ij,ij->i',z.conj(),z@H).real+lam/2*np.einsum('ij,jk,ik->i',p,X,p)
    norm=np.sum(abs(z)**2,axis=1); en=max(abs(E)); no=max(abs(norm-1)); assert max(en,no)<1e-9
    def vrhs(t,Y):
        a,b,c=Y.reshape(3,n); f0=H@a; f1=H@b; f2=H@c; d=a[ii]; e=b[ii]
        f1[ii]+=(X@abs(d)**2)*d
        f2[ii]+=(X@abs(d)**2)*e+(X@(2*np.real(d.conj()*e)))*d
        return -1j*np.r_[f0,f1,f2]
    v=solve_ivp(vrhs,(0,.2),np.r_[z0,np.zeros(2*n,complex)],t_eval=[.025,.05,.1,.2],rtol=rtol,atol=rtol/1000,method='DOP853',max_step=.0025)
    assert v.success
    return t,z[:,0],z[:,ii],v.y[[n,2*n]],no,en
models=[]
def add(name,w,X=None):
    w=np.array(w,dtype=float);w/=w.sum()
    models.append((name,w,np.eye(len(w)) if X is None else np.asarray(X,float)))
add('two',[1,1]);add('three matched',[4,1,1]);add('uniform',[1]*5)
add('power',np.arange(1,6)**-1.4);add('golden',phi**(-np.arange(5)));add('concentrated',[1,.01,.01,.01,.01])
for i in range(5): add('random'+str(i),rng.lognormal(0,1,5))
for i in range(3):
    w=rng.lognormal(0,1,4);Q=rng.random((4,4));add('cross'+str(i),w,Q@Q.T)
w=np.array([.2,.3,.5]);add('compensated',w,np.diag(.4/w));add('collective',w,np.full((3,3),.4))
maxnorm=maxenergy=maxrel1=maxrel2=maxequal=0; rec={};runs=0
for name,w,X in models:
    d=X@w;m1=w@d;m2=w@(d*d);var=w@((d-m1)**2)
    a=model(w,X);b=model([1],[[m1]]);runs+=2
    t,A,_,v,no,en=a;_,B,_,vb,nb,eb=b
    maxnorm=max(maxnorm,no,nb);maxenergy=max(maxenergy,en,eb)
    ts=np.array([.025,.05,.1,.2]);pred1=G**4*m1/20;pred2=G**6*m2/224
    r1=v[0].imag/ts**5;r2=v[1].real/ts**8;delta=(v[1]-vb[1]).real/ts**8;target=G**6*var/224
    err1=abs(r1[0]/pred1-1);err2=abs(r2[0]/pred2-1);maxrel1=max(maxrel1,err1);maxrel2=max(maxrel2,err2)
    assert max(err1,err2)<.003
    assert max(abs(v[0].real))<1e-13 and max(abs(v[1].imag))<1e-13
    if var>1e-8:
        assert abs(delta[0]/target-1)<.004,(name,delta,target)
        assert max(abs(A-B))>1e-5
    else:
        maxequal=max(maxequal,max(abs(A-B)));assert max(abs(A-B))<2e-10
    rec[name]=(a,m1,m2,var)
    print(name,m1,m2,var,err1,err2,delta[0]/target if var>1e-8 else 0,max(abs(A-B)))
A,m1,m2,var=rec['two'];B,n1,n2,var2=rec['three matched']
assert abs(m1-n1)<1e-15 and abs(m2-n2)>0.05
print('matched finite central difference',max(abs(A[1]-B[1])),m2,n2)
w=np.array([4,1,1],float)/6;X=np.eye(3);d=X@w;m1=w@d
for lam in [.4,.8,1.6]:
    a=model(w,X,lam=lam,rtol=5e-14);b=model([1],[[m1]],lam=lam,rtol=5e-14);runs+=2
    i=np.argmin(abs(a[0]-.2));j=np.argmin(abs(a[0]-.1));target=G**6*(w@(d*d)-m1*m1)/224
    scaled=[(a[1][k]-b[1][k]).real/(lam**2*a[0][k]**8) for k in [j,i]]
    print('finite amplitude',lam,scaled,target)
    assert abs(scaled[1]/target-1)<.15 and abs(scaled[0]/target-1)<.12
    if lam==.8:
        old=rec['three matched'][0];ref=max(abs(a[1]-old[1]));print('refine',ref);assert ref<1e-10
    maxnorm=max(maxnorm,a[-2],b[-2]);maxenergy=max(maxenergy,a[-1],b[-1])
print('cases',runs,'norm',maxnorm,'energy',maxenergy,'relative coefficients',maxrel1,maxrel2,'equivalent',maxequal)
for lam in [.4,.8,1.6]:
    a=model(w,X,lam=lam,rtol=5e-14);b=model([1],[[m1]],lam=lam,rtol=5e-14);runs+=2
    u=np.sqrt(w);Z=a[2];dark=np.sum(abs(Z-(Z@u)[:,None]*u)**2,axis=1)
    for T in [.1,.2]:
        k=np.argmin(abs(a[0]-T));ratio=dark[k]/(a[1][k]-b[1][k]).real
        print('dark ratio',lam,T,ratio);assert abs(ratio/14-1)<.12
    maxnorm=max(maxnorm,a[-2],b[-2]);maxenergy=max(maxenergy,a[-1],b[-1])
print('total',runs,'norm',maxnorm,'energy',maxenergy)
~~~

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for this exact variance/bright-subspace discriminator, independent manager audit requested. This extends PSI33 with calibrated reciprocal Kerr but does not identify a prime selector or a logarithmic spectrum. P1/G1 OPEN. No user notification warranted. Manager handoff: factor 14 and exact iff are scoped to initially empty identical chains and local junction Kerr; central return with a known nonlinearity can detect weighted variance, but collective nonlinearities still hide microscopic branching. RESUME HERE: no more static branching parameter scans; investigate whether independently generated propagating interactions can make branch weights dynamically evolve with a measurable multiplicative action law, without encoding arithmetic, after board overlap check. Prior research, schedules, gates and protected workflows unchanged.
