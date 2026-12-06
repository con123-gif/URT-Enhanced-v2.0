# P-G109 — Homogeneous outgoing poles, rather than driven phase maxima
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the finite annular model's exact Schur identity and numerical roots only. P1/G1 OPEN. Manager handoff M109. No fundamental-discovery notification.

Preflight: AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, PRIME_GEOMETRY c633efb8, BOARD 8bf31af4 (M109 tail); CI run 47619755946 PASS at 07:12:20 UTC, predates this experiment, does not certify it. Read exact PG97 528b4f0a1a4c7e5711825f8d203960e7be556122 and PG108 717f91afb6a7d2aa891b26c5a8fc439cdf0221f6 (blob b9dd7cb5). PG108 repaired inner-cutoff dependence but real-frequency peaks alone do not identify resonances. Prior PG104/105/106 reports ruled out the prepared-source storage interpretation in their sampled model; no such source optimized here. Full historical transcripts/exhaustive archive not recovered. No edits to prior work, board, workflows, gates or schedules.

## Exact discriminator
Use PG108 transformed annular stiffness K, positive mass M, inner regularity approximation, time convention exp(-i omega tau), tau=ct/ell. Exterior vacuum match at radius R with U and orders (m+N,|m-N|,m). Let A(w)=K-w^2 M, partition into interior I and outer trace B of dimension 3. Outgoing homogeneous equation is [A(w)-E_B D(w) E_B^T]u=0. For the two massless channels use z=w R, D_l=z H_l^(1)'(z)/H_l^(1)(z). Below the massive threshold use z=R sqrt(1-w^2), D_3=z K_m'(z)/K_m(z) on continuation from the positive real evanescent branch; above use z=R sqrt(w^2-1), D_3=z H_m^(1)'(z)/H_m^(1)(z), continuation from positive real propagating branch into lower half-plane. These local sheets are different; no claim of global pole enumeration across cuts. D=U diag(D_l) U^T. At nonzero Im w with Re w>0, A_II invertible since K_II real symmetric and M_II positive definite, so w^2 is nonreal and cannot be its generalized eigenvalue. Away from Hankel/K zeros, exact block elimination gives
  H(w)=A_BB-A_BI A_II^(-1) A_IB-D(w).
  det[A-E_B D E_B^T]=det(A_II) det(H).
At an isolated zero, reconstruct u=(-A_II^(-1)A_IB v,v) for H v=0. This tests a source-free outgoing solution, not a driven maximum. An isolated singularity of the analytic finite full inverse cannot be removable (otherwise continuity would give an inverse at the singular point). Visibility in a particular scattering channel still requires nonzero residue coupling; not measured. At real positive w, multiplying the homogeneous equation by u* and taking imaginary part yields v* Im(D) v=0. Wronskian positivity in open channels forces zero amplitude there; this does not exclude a closed-channel bound state. Complex outgoing roots do not represent normalizable real-frequency eigenstates. With exp(-i w tau), a root w=a-i b predicts amplitude decay rate b c/ell and angular frequency a c/ell for a pole contribution, not an exact exponential for the entire ringdown (branch cut and other poles can contribute).

Complex-frequency cutoff sensitivity is a different issue from real-axis unitarity: an outgoing Hankel wave at fixed Im(w)<0 grows asymptotically as exp(|Im w|r)/sqrt(r); the product of two such waves has exp(2|Im w|r)/r envelope. Thus algebraically small neglected exterior coefficients need not be small in outgoing complex-frequency perturbation integrals; real-frequency calibration cannot certify lower-half-plane convergence. This is an asymptotic warning, not a bound on native errors. No claim of an analytic continuation of the actual infinite-domain tail.

## Executed local experiment
Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1. N=m=3, lambda=.7, no arithmetic forcing. Reused PG97/108 background and regularized form. First scan uses three complex starts per each of five PG108 phase-peak neighborhoods (.22,.50,.74,1.28,2.0), with imaginary parts -.005,-.025,-.07. Six completed configurations before process timeout; two subsequent planned full scans not completed. 5,166 Schur evaluations including reconstructed roots in the six completed cases (each one sparse LU and three RHS); 90 root attempts, 14 rejected by convergence/neighborhood/residual rules. No aggregate assertion claimed for the interrupted full run. Separate targeted run completed 15 attempts, 300 Schur evaluations (900 RHS), including random, power, vacuum, larger radius and finer radius/mesh cases; 13 accepted, two vacuum attempts rejected. Accepted full reconstructed residuals <=4.782e-12 across both experiments. Max accepted boundary singular value <4e-11. Rejected attempts not evidence of nonexistence. Counts exclude any work in interrupted unprinted configuration.

Targeted pole values (Re w, Im w), first three native neighborhoods:
R24 dx .0125 inner -12 native: (.2222799783,-.0268496323),(.7488288520,-.0126614461),(1.2870099436,-.1308769260)
R24 dx .00625 inner -12 native: (.2222754971,-.0268503128),(.7488211617,-.0126598396),(1.2870581880,-.1305363649)
R36 dx .0125 inner -12 native: (.2222798478,-.0268493545),(.7488286329,-.0126618934),(1.3055581647,-.1449561052)
R36 dx .00625 inner -12 native: (.2222753026,-.0268501331),(.7488210781,-.0126599528),(1.3049124168,-.1651635639)
R24 dx .0125 inner -8 native: (.2222799793,-.0268496325),(.7488288572,-.0126614474),(1.2870099480,-.1308769277)
R24 dx .0125 inner -12 power: (.2224564706,-.0269123137),(.7488961467,-.0126789423),(1.2870735331,-.1309687018)
R24 dx .0125 inner -12 random: (.2224782553,-.0269199024),(.7489029867,-.0126796315),(1.2870711499,-.1309590109)
R24 dx .0125 inner -12 vacuum: first two attempts failed, third accepted (1.2808401001,-.1563783329).

The two near-real roots .22228-.02685i and .74882-.01266i are consistent across sampled native radius, mesh and origin changes, with small physical-pin shifts. Approximate pole amplitude lifetimes 37.24 ell/c and 78.99 ell/c (not full ringdown measurements). The .50 peak yielded only deep, cutoff-dependent roots or no accepted nearby result; no certified pole exclusion. The 1.28 region's broad root moves appreciably with aperture and finer mesh and a broad root occurs in vacuum; no intrinsic assignment. The 2.0 region also moves strongly: R24 dx .025:1.968419-.177884i; dx .0125:1.969010-.206182i; dx .00625:1.969385-.233337i; R36 dx .0125:2.011144-.137394i. These are finite mesh matching artifacts candidates, not certified continuum poles. Two stable near-real frequencies do not establish logarithmic hierarchy; no prime/zeta comparison was fitted. No full contour count, interval certification, residue visibility, nonlinear evolution or laboratory validation. Material parameters and initial root neighborhoods investigator-selected. No independent replay of packaged delta; the two scripts were executed separately using the same definitions. No fundamental new law.

## Reproduction
Use PG97 background and PG108 form, hybrid mesh and boundary stiffness. PG97 assemble returns x,K,M after slicing; replace grid and form as in PG108 and remove slicing; PG108 outer emb and U definitions unchanged. Import numpy, scipy.special hankel1,h1vp,kv,kvp, scipy.sparse.linalg splu and scipy.optimize root. The following is the executed root kernel and condensed drivers (the original first scan restricted real w to .05..2.6, abs(Im w)<.4, same side of threshold as f; target driver restricted abs(w-seed)<=.12). Rejected branches return artificial residual solely to limit solver exploration; they are not actual analytic values and no contour theorem is applied to them.
~~~python
def traction(w,R,above):
    z=w*R;ls=[m+N,abs(m-N)]
    ds=[z*h1vp(l,z)/hankel1(l,z) for l in ls]
    if above:
        z=R*np.sqrt(w*w-1);ds.append(z*h1vp(m,z)/hankel1(m,z))
    else:
        z=R*np.sqrt(1-w*w);ds.append(z*kvp(m,z)/kv(m,z))
    return U@np.diag(ds)@U.T

def schur(K,M,R,w,above):
    A=K-w*w*M;B=A[:-3,-3:].toarray()
    Y=splu(A[:-3,:-3].tocsc()).solve(B);D=traction(w,R,above)
    H=A[-3:,-3:].toarray()-B.T@Y-D
    return H,A,Y,D

def residual(K,M,w,H,A,Y,D):
    _,sv,vh=np.linalg.svd(H);v=vh[-1].conj();u=np.r_[-Y@v,v]
    res=np.linalg.norm(A@u-np.r_[np.zeros(len(u)-3),D@v])/max(np.linalg.norm(K@u),np.linalg.norm(w*w*(M@u)),1e-30)
    return res,sv[-1]

# Target driver (all five cases executed)
N=m=3;lam=.7
seeds=[.22228-.02685j,.74883-.01266j,1.28701-.13088j]
for R,dx,inner,pin in [(36,.0125,-12,'none'),(24,.0125,-12,'random'),(24,.0125,-12,'power'),(24,.0125,-12,'vac'),(36,.00625,-12,'none')]:
    sol=background(N,lam,inner,R);K,M=assemble(sol,N,lam,m,R,dx,inner,pin)
    for seed in seeds:
        count=[0]
        def calc(w):
            count[0]+=1;return schur(K,M,R,w,seed.real>1)
        def fun(z):
            w=complex(*z)
            if abs(w-seed)>.12:return [100+z[0],100+z[1]]
            H,*_=calc(w);d=np.linalg.det(H);return [d.real,d.imag]
        s=root(fun,[seed.real,seed.imag],tol=1e-10);w=complex(*s.x)
        res,sv=residual(K,M,w,*calc(w))
        ok=s.success and abs(w-seed)<.12 and res<1e-7 and sv<1e-7
        print(R,dx,inner,pin,seed,ok,w,res,sv,count[0],flush=True)

# First scan (six complete cases; no claim about interrupted cases)
for R,dx,inner,pin in [(24,.025,-12,'none'),(24,.0125,-12,'none'),(36,.0125,-12,'none'),(24,.00625,-12,'none'),(24,.0125,-8,'none'),(24,.0125,-12,'power')]:
    sol=background(N,lam,inner,R);K,M=assemble(sol,N,lam,m,R,dx,inner,pin)
    count=[0];fails=0;out=[]
    def calc(w,above):
        count[0]+=1;return schur(K,M,R,w,above)
    for f in [.22,.5,.74,1.28,2.0]:
        roots=[]
        for shift in [.005,.025,.07]:
            def fun(z):
                w=complex(*z)
                if not (0.05<w.real<2.6 and abs(w.imag)<.4) or (w.real>1)!=(f>1):return [1e3+z[0],1e3+z[1]]
                H,*_=calc(w,f>1);d=np.linalg.det(H);return [d.real,d.imag]
            s=root(fun,[f,-shift],tol=1e-10);w=complex(*s.x)
            if not (s.success and abs(w.real-f)<.15 and -.3<w.imag<0):fails+=1;continue
            res,sv=residual(K,M,w,*calc(w,f>1))
            if res>1e-7 or sv>1e-7:fails+=1;continue
            assert res<1e-7
            if not any(abs(w-a[0])<1e-6 for a in roots):roots.append((w,res,sv))
        out.append((f,roots))
    print(R,dx,inner,pin,count[0],fails,out,flush=True)
~~~

## RESUME HERE / manager handoff
Use two near-real pole candidates as falsifiable, model-specific predictions (dimensionless frequency and amplitude decay constants above). Next single step: compute source-independent resolvent residues and compare free-ringdown pole fits with withheld initial states plus vacuum control, or test pole count in a fixed small contour around both candidates, not repeat phase-peak sweeps. Broad poles are not converged; actual exterior analytic continuation unresolved. Do not infer RH or an arithmetic spectrum. No notification warranted; previous evidence preserved.
