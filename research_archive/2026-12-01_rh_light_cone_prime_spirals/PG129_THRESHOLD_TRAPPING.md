# P-G129 — Threshold trapping: exact flux obstruction and native traction test

2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite-cutoff criterion, exact constructed counterexample and discrete test. P1/G1 OPEN. Manager handoff, no fundamental discovery.

Preflight: live AGENTS.md; RESEARCH_STATE 91e1c96f, RESEARCH_LOG 4fccb595, RESEARCH_PROTOCOL ca67d897, CONTINUITY_PROTOCOL 61459cfc leading sections; BOARD 05e57ffc tail M129; exact PG128 e34f6dae3452f9e34d02c383ce22d5992386f3ff and PG126 d671295285df8b6fef0548ee690c17c4624b1086 retrieved. Historical full transcripts and exhaustive archive not recovered; current CI not fetched. User's separate project mandate supersedes old queue; no protected changes.

## Exact finite-cutoff criterion

Use the native angular form PG126, m=2,N=3, threshold omega=1 in dimensionless units, real reciprocal interior and vacuum continuation at R. If the real interior Dirichlet problem at this frequency is invertible, its boundary traction Z is a real symmetric 3x3 matrix (Green identity). Rotate tangent channels by PG126 O. Subtract exterior outgoing traction D=O diag(R H'_nu(R)/H_nu(R), R H'_(N-m)(R)/H_(N-m)(R), -m) O^T+diag(0,N,0), with first order nu=N+m. Hankel functions are first kind. In this basis write Z-D=[[A-iG,b],[b^T,d]], where A is real symmetric, G is diagonal with positive entries 2/(pi |H|²) by the Wronskian, b is real, d=Z_33+m is real. The block A-iG is always invertible: a hypothetical kernel vector has strictly negative imaginary quadratic form. Its inverse has positive definite imaginary Hermitian part, (A-iG)^(-†) G (A-iG)^(-1). Thus effective scalar mismatch d_eff=d-b^T(A-iG)^(-1)b has strictly negative imaginary part if b!=0, and equals d otherwise. The full homogeneous matching operator is singular iff b=0 AND d=0. Equivalently conservation forces the two outgoing massless amplitudes to vanish, but does not force the scalar threshold amplitude to vanish. This is a precise test, not merely conservation. If interior Dirichlet problem is singular the reduction is not justified; use full Cauchy subspaces instead. For the infinite native exterior the scalar-only trace is no longer generally e3 and this simple diagonal form is not applicable without recovering the exterior flux nullspace.

## Exact counterexample to flux-only exclusion

Independent positive-energy physical control: two uncoupled massless channels and scalar wave u_tt - Laplacian u + (1+V(r))u=0 (units c=ell=1). Let m>=2, L>=sqrt(4m(m+1)), V=-4m(m+1)/L²+4m²r²/L⁴ for r<L and zero outside. Then 1+V>=0 everywhere. A time-harmonic scalar mode at omega=1 has radial profile h=r^m exp(-m r²/L²) for r<=L, and h=L^(2m) exp(-m) r^-m outside. Direct differentiation gives h''+h'/r-m²h/r²=Vh. h and h' agree at L, h'(L)=-m h(L)/L, so no delta source. Regular at zero and square integrable with measure r dr since m>1. Total conserved positive wave energy is finite; scalar is nonzero, all outgoing massless amplitudes zero. Thus positive energy, open channels, vacuum exterior and exact conservation do NOT exclude a threshold eigenmode. This control is deliberately constructed, not an autonomously discovered spectral law. It is not the native coupled model and does not falsify RH itself. Physical discriminator: tune a calibrated radial mass profile to the specified V, excite m=2 near gap, switch off drive; ideal model supports persistent localized oscillation with no massless radiation. Generic mixing can destroy the trap; vacuum has no such mode. Length L is in screening-length units; physical gap c/ell. No lab validation.

## Executed native test

Local container Python/NumPy/SciPy, OPENBLAS_NUM_THREADS=1, PG126 native form and stationary BVP N=3 lambda=.7, m=2, 5548 nodes, wall 128. FE inner wall exp(-7); hybrid log mesh to 8 and physical step <=8dx beyond. R=12,24,48; dx=.006,.003,.0015. Native, PG126 power and randomized scalar pin controls, vacuum, and constructed scalar trap L=8. Each Dirichlet solve has three columns. Compute Z via Schur complement of K-M, then leakage ||Z[:2,2]||, d=Z[2,2]+2, and smallest singular value of Z-D. The norm is rotation invariant. First execution completed 43 printed systems (129 RHS), then failed strict trap leakage <1e-9 at R48 dx=.003 because numerical polarization of the decoupled form creates roundoff off-block terms. Preserved failure. Second BVP and three full Schur solves at R48 trap plus three explicitly decoupled scalar solves (12 RHS) completed, with full/scalar defects agreeing within 1e-7. No exact-arithmetic certification. Native results at finest grid (R, leakage, d, min singular value):
12, .4778234601054098, 4.279137730645289, 4.2819590100676095
24, .09731710985874353, 4.0192219515690795, 4.019016659344207
48, .10560770915251744, 4.001196361316033, 4.001232707969497.
Power/random reproduce nonzero leakage and d about 4.0016 at R48; vacuum d tends to 4, leakage roundoff. Trap scalar defect at R12 .0002912173 -> .0000729599 -> .0000182455; R24 .00471703 -> .00118146 -> .000295515; R48 .07419803 -> .018824984 -> .00472426. At R48 spurious full leakage 8.73e-10,5.13e-9,4.37e-9. Native full linear residual <2.4e-14, reciprocity <2.5e-10 across all nontrap cases. Trap convergence deteriorates at large R because growing scalar solution magnifies small errors (relative r^(2m) scaling). Finite results indicate no native threshold kernel at sampled cutoffs; do not certify continuum, infinite domain, or all parameters. Selected couplings, pinning, radii and numerical tolerances. No independent replay or new CI; no prime inputs, no arithmetic-specific observable.

## Reproduction

Use exact PG126 replay at commit d671295285df8b6fef0548ee690c17c4624b1086 for core(), form(), assemble(). The executed test used the following modifications: hybrid mesh physical step 8*dx instead of .035 (replace both occurrences), and trap branch in form before native branch (same vacuum Q and M, add r2*(-4*m*(m+1)/64+4*m*m*r2/4096)*(r2<=64)*h*h). Then run the following test. The original failed leakage assertion and successful separate scalar-block replay are both included. This compact reconstruction of the executed script was not separately executed as a combined wrapper.
~~~python
from scipy.sparse.linalg import splu
def probe(sol,R,dx,kind,strict=True):
    K,M=assemble(sol,R,dx,kind,True)
    A=K-M
    B=A[:-3,-3:].toarray()
    U=splu(A[:-3,:-3]).solve(-B)
    Z=A[-3:,-3:].toarray()+B.T@U
    H=hankel1([N+m,N-m],R); Hp=R*h1vp([N+m,N-m],R)
    D=O@np.diag(np.r_[Hp/H,-m])@O.T+np.diag([0,N,0])
    res=np.linalg.norm(A[:-3,:-3]@U+B)/max(1,np.linalg.norm(B))
    rec=np.max(abs(Z-Z.T))
    leak=np.linalg.norm(Z[:2,2]); d=Z[2,2]+m
    sv=np.linalg.svd(Z-D,compute_uv=False)[-1]
    print(kind,R,dx,leak,d,sv,res,rec)
    assert res<1e-9 and rec<1e-8
    if kind=='vacuum': assert leak<1e-9 and abs(d-2*m)<1e-5
    if kind=='trap' and strict: assert leak<1e-9
    if kind=='trap' and not strict:
        ids=np.arange(2,A.shape[0],3); S=A[ids,:][:,ids]
        b=S[:-1,-1].toarray().ravel()
        u=splu(S[:-1,:-1]).solve(-b)
        z=S[-1,-1]+b@u
        print('scalar-block',z+m,np.linalg.norm(S[:-1,:-1]@u+b)/np.linalg.norm(b))
        assert abs(z-Z[2,2])<1e-7
        if dx==.0015: assert abs(z+m)<.01
    return leak,d,sv
# Original first run (expected strict failure at last R=48, trap dx=.003):
sol=core()
for R in [12.,24.,48.]:
    for kind in ['native','power','random','vacuum','trap']:
        data=[probe(sol,R,dx,kind) for dx in [.006,.003,.0015]]
        if kind=='trap': assert abs(data[-1][1])<abs(data[0][1]) and abs(data[-1][1])<.01
# Run this separately after the above assertion:
sol=core()
for dx in [.006,.003,.0015]: probe(sol,48.,dx,'trap',False)
~~~

RESUME HERE: manager audit Schur criterion and constructed nonnegative-energy threshold counterexample. Next derive flux-nullspace exterior traction for the actual infinite coupled system (PG128), not vacuum; test matching projected onto its real nonradiating trace and quantify its distance from the regular interior Cauchy subspace. No broad fundamental discovery or decisive falsification of RH-as-physics. Prior research unchanged.
