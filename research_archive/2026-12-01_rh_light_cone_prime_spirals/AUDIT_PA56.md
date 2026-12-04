# PA56 — Isospectral mirrored receivers can require exponentially different relative resolution

2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite passive chain theorem. P1/G1 OPEN. No arithmetic or laboratory discovery. Preflight: AGENTS 8db0201d, state d5399d3e, log 65e391bc, protocol ca67d897, continuity 61459cfd, BOARD M56 7472afc1, CERTIFICATION C62 4b1532c1, PA55 recovered. Separate native CI summary 4942cbc8 PASS run 47250789597, unrelated to this theorem. Recovered prior conversations from 30 Nov–1 Dec (arithmetic echoes and prime-resonator models encoded arithmetic inputs), M56 and PG56 summaries; no earlier mirrored receiver inverse-moment test located. Full auxiliary archive and historical receipts incomplete; I54/C60 still not recovered. Standard Jacobi spectral measure and continued fractions already established, e.g. https://doi.org/10.1016/j.aim.2018.11.017; no literature priority claim.

## M56 audit ACCEPT scoped

Chiral odd path H=[[0,C],[C^T,0]], C of rank N (positive couplings); zero mode f_j=(-1)^j exp(a S_j) on N+1 even sites; normalized weight W=1/Z, Z=sum exp(2a S_j). Positive carrier shift omega_c>2g exp(a/2) follows from row-sum bound; units and demodulated time correct. Reflection principle maps balanced paths hitting h to endpoint 2h, so ratio of binomial counts is exact (integer h>=1). Stirling for h/sqrt(m)->x yields exp(-x²). The additive log(N+1) normalization error vanishes on sqrt(m) scale for fixed a>0. Paired S_{2j}=0, S_{2j-1}=+/-1 gives stated LLN constant. Power profile bounds follow elementary summation. D_delta is amplitude heterodyne, not intensity. Gap-based delta/G << sqrt(W) is sufficient for guaranteed relative error, not necessary. M56 wording "requires" should be read as requirement of its conservative guarantee, not a universal necessary linewidth. Finite time truncation error <=exp(-delta tau_max) absolute, so for relative tolerance epsilon it suffices tau_max>=log(1/(epsilon W))/delta. No assumption of RH, autonomous geometry or material universality.

## Exact local resolution formula and finite-linewidth counterexample

Use general real profile X_j=a S_j (X_0=X_N=0), u_j=exp((X_j-X_{j-1})/2), v_j=1/u_j. C couples odd site j to even sites j-1,j with u_j,v_j. Define r_j=exp X_j, f_j=(-1)^j r_j, m_j=r_j², c_j=r_{j-1}² u_j²=exp(X_{j-1}+X_j), Z=sum m_j, T_j=sum_{i=j}^N m_i. W=1/Z. For the source b=e_0-f/Z, C x=b has unique solution since f^T b=0 and C injective. Multiplying by f_j and telescoping gives f_{j-1}u_j x_j=1-sum_{i<j}m_i/Z=T_j/Z. Therefore inverse second spectral moment excluding zero is ||H^+e0||²=sum T_j²/(Z² c_j). For relative receiver response R_delta=D_delta/W, exact slope at delta²=0 is
K = sum_{j=1}^N T_j²/(Z c_j).
Spectral theorem gives 1<=R_delta<=1+delta² K at all delta>0. K has dimensionless units (physical inverse angular frequency squared is K/g²). This local coefficient may be much smaller than the conservative 1/(W G²).

Ground-state substitution A_j=f_j y_j in the constrained positive quadratic form of I+CC^T/delta² gives the exact variational identity
R_delta = Z / min_{y0=1} [sum m_j y_j² + delta^(-2) sum c_j(y_j-y_{j-1})²].
Indeed for any positive matrix B, min_{A0=1} A^T B A=1/(B^-1)_00 by Cauchy or Schur complement; D_delta=(I+CC^T/delta²)^-1_00. Real y sufficient. Eliminate from right: Y_N=m_N; Y_{j-1}=m_{j-1}+Y_j/(1+delta² Y_j/c_j). Then R_delta=Z/Y_0. This positive recursion avoids subtraction of nearly equal eigenvalues and is independent of an eigensolver.

Now let N=4m, fixed a>0, path S: descend from 0 to -m in m steps, ascend to +m in 2m steps, descend to 0 in m steps; mirrored path S'_j=S_{N-j}. Same coupling inventory (N bonds of each strength), same Z and W at either endpoint, EXACT same entire eigenvalue spectrum (permutation similarity by reversing all sites). No arithmetic labels in Hamiltonian. Pick delta=exp(-3am/2). In forward variational problem use y=1 through the valley j=m, zero thereafter. Prefix mass <=m+1, cut conductance exp(-2am+a). Thus
R_forward >= exp(2am)/(m+1+exp(am+a)) -> infinity.
In reverse profile put U_j=max_{i>=j} S'_i. For every j, 4U_j-2S'_{j-1}-2m<=2m: ascending to peak Sprev>=0,U=m; descending with Sprev>=0,U<=Sprev; negative section U=0,Sprev>=-m. Since T_j<=(N+1)exp(2aU_j), c_j>=exp(2a S'prev-a), Z>=exp(2am), obtain K_reverse <=N(N+1)^2 exp(2am+a). Hence
1<=R_reverse<=1+N(N+1)^2 exp(-am+a) ->1.
This is a finite-linewidth contrast, not merely derivative at zero. Same protected eigenfrequency, boundary zero-mode weight, gap, ALL eigenvalues and couplings, but exponentially different relative contamination at the same linewidth. Reciprocity is not violated: transmission matrix elements are symmetric; diagonal local spectral measures need not coincide. Both absolute response values may be exponentially small. It is a counterexample to inferring local spectral observability from spectrum and zero weight alone, NOT to RH or a proof that all physical dynamics fail to generate arithmetic. Prepared spatial ordering, not autonomous rearrangement.

Laboratory prediction: use one reciprocal chain, excite/read at opposite ends (or mirror it), measure complex demodulated impulse response with matched linewidth and independent carrier/coupling calibration. At fixed a and growing m compare R at delta above. Observe local mode weights and calibrated finite observation error separately; actual duration scales at least with chosen window if using that acquisition method, and noise, detuning, losses and long-range couplings can invalidate ideal accuracy. This is a scoped measurement discrimination, not an assertion of a realizable large-N experiment. No fit.

## Executed local receipt

Six mirrored pairs (m=4,8,16,32,64,128; a=.4), positive recursion; at m=16 forward/reverse R=3829.23921089/1.00532313022, at 32 =2320913.532706/1.00000884495, at 64=840685279274.737/1.000000000024419. At m=128 reverse rounds to 1, not exact equality. 72 spectral cases plus mirrored eigensystems with independent uniform, smooth power-law, random bridge, paired and continuous random controls; max normalized receiver discrepancy 3.60715e-14, inverse moment discrepancy 4.68430e-15, mirror eigenvalue discrepancy 2.10942e-15. Three independently propagated time-domain integrals (8001 time samples each): max absolute discrepancy 5.21124e-7 and norm drift <1e-10. All assertions passed. Large mirror cases use analytic positive recursion, not long time integration. No rigorous floating-point enclosure; no actual experiment. Numerical integration issued a deprecation warning for np.trapz, not a test failure.

## C62 audit ACCEPT and exact detuning coefficient

Hamiltonian gradient has Fourier multiplier 1-exp(-ik) on the extension force; a=(omega Q+iP)/sqrt(2omega), hence the stated first variation with i sqrt(N)(1-exp(-ik))/sqrt(2omega) and ordered products is correct. Duhamel gives T exp(i Delta T/2) sinc(Delta T/2); O_T(eps²) only fixed T. Stabilizer enters at second order. At h=0 the derivative omega'_j=sin(theta_j)+sin(3 theta_j), theta_j=pi j/15. In target-minus-seed mismatch omega6+omega3-omega1-omega11-omega12, terms 3 and 12 cancel identically even for h>0. The remaining fundamental sine terms cancel by resonance. Triple-angle terms give EXACT derivative -3 sin(pi/5) !=0. Independently executed four finite-difference controls h=.01,.001,.0001,.00001: slopes -1.750324984,-1.762035220,-1.763223525,-1.763342532 against exact -1.763355757. Thus small positive homogeneous dispersion destroys the exact channel, not necessarily all channels or nonlinear retuning. Did not rerun C62 full nonlinear trajectories or cyclotomic enumeration. Odd-prime linear independence reasoning accepted. No physical law of RH.

## Reproduction (locally executed Python, OPENBLAS_NUM_THREADS=1)

~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.sparse import diags
from scipy.sparse.linalg import expm_multiply
rng=np.random.default_rng(561205)

def calc(S,d):
    mass=np.exp(2*S); c=np.exp(S[:-1]+S[1:]); Z=sum(mass)
    tails=np.cumsum(mass[:0:-1])[::-1]
    K=sum(tails**2/c)/Z
    y=mass[-1]
    for j in range(len(c)-1,-1,-1):
        k=c[j]/d**2; y=mass[j]+y/(1+y/k)
    ratio=Z/y
    assert 1-1e-12<=ratio<=1+d*d*K+1e-10*max(1,ratio)
    return ratio,K,1/Z

def spectral(S,d):
    a=np.diff(S); off=np.column_stack([np.exp(a/2),np.exp(-a/2)]).ravel()
    lam,V=eigh_tridiagonal(np.zeros(len(off)+1),off); j=np.argmin(abs(lam)); mask=np.arange(len(lam))!=j
    w=V[0]**2; W=1/sum(np.exp(2*S)); D=np.sum(w*d*d/(d*d+lam**2)); K=sum(w[mask]/lam[mask]**2)/W
    return D/W,K,lam,off

if __name__=='__main__':
    for m in [4,8,16,32,64,128]:
        a=.4; s=np.r_[-np.ones(m),np.ones(2*m),-np.ones(m)]; S=a*np.r_[0,np.cumsum(s)]; d=np.exp(-1.5*a*m)
        R,K,W=calc(S,d); r,k,w=calc(S[::-1],d)
        assert abs(W/w-1)<1e-13 and R>=np.exp(2*a*m)/(m+1+np.exp(a*m+a))-1e-10
        assert r<=1+d*d*k+1e-10
        print('mirror',m,'W',W,'delta',d,'D/W',R,r,'K ratio',K/k)
    err=np.zeros(3); ncases=0; tcase=0; terr=0.
    for n in [8,16,32,64]:
        for i in range(6):
            if i==0: S=np.zeros(n+1)
            elif i==1: S=.5*np.log1p(np.minimum(np.arange(n+1),np.arange(n,-1,-1)))
            elif i==2: S=-.75*np.log1p(np.minimum(np.arange(n+1),np.arange(n,-1,-1)))
            elif i==3: S=.4*np.r_[0,np.cumsum(rng.permutation(np.r_[np.ones(n//2),-np.ones(n//2)]))]
            elif i==4:
                q=rng.choice([-1,1],n//2); S=.4*np.r_[0,np.cumsum(np.column_stack([q,-q]).ravel())]
            else:
                s=rng.normal(0,.2,n); S=np.r_[0,np.cumsum(s-s.mean())];S[-1]=0
            for d in [.005,.05,.5]:
                R,K,W=calc(S,d); r,k,lam,off=spectral(S,d); rr,kk,ll,oo=spectral(S[::-1],d)
                assert abs(r-R)<1e-8*max(1,R) and abs(k-K)<1e-8*max(1,K)
                assert np.max(abs(lam-ll))<1e-12 and np.max(abs(off-oo[::-1]))<1e-12
                err=np.maximum(err,[abs(r-R)/max(1,R),abs(k-K)/max(1,K),np.max(abs(lam-ll))]);ncases+=1
                if n==8 and i in [0,3,4] and d==.5:
                    H=diags([off,off],[-1,1],format='csr'); e=np.zeros(len(off)+1,complex);e[0]=1
                    t=np.linspace(0,40,8001); Y=expm_multiply(-1j*H,e,start=0,stop=40,num=len(t)); D=d*np.trapz(np.exp(-d*t)*Y[:,0].real,t)
                    assert abs(D-R*W)<3e-6; assert np.max(abs(np.sum(abs(Y)**2,axis=1)-1))<1e-10
                    terr=max(terr,abs(D-R*W));tcase+=1
    print('spectral cases',ncases,'max relative errors and absolute mirror spectrum error',err,'time checks',tcase,'max integral error',terr)
    j=np.arange(15); th=np.pi*j/15
    def delta(h):
        w=2*np.sqrt(np.sin(th)**2+h*np.sin(2*th)**2); return w[6]-w[1]-w[11]
    ex=-3*np.sin(np.pi/5)
    for h in [1e-2,1e-3,1e-4,1e-5]:print('detuning',h,delta(h)/h,ex)
    assert abs(delta(1e-5)/1e-5-ex)<1e-4
~~~

Manager handoff: accept M56 with sufficient vs necessary linewidth qualification, promote PA56 exact receiver distinction only within fixed reciprocal chain; C62 exact detuning verified. Next: test reciprocal dynamic bond rearrangement only if manager model is independent of imposed spectral objective; use PA56 left/right response and actual conserved mechanical+wave energy separately. Do not duplicate disorder scans. No routine notification; no fundamental discovery or decisive falsification of broad RH-physics hypothesis. No prior research, protected workflow, gate, board, or schedule modified.
