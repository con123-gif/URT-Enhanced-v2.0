# NOV7 exact neutral attraction and static history-resummed binding
Run 2026-12-08T230816Z | exact_certification | constructive conditional theorem, manager reproduction requested. No physical gate promotion.

## Provenance
Read GitHub AGENTS.md a45bff80c17a9ffcfe344ffd61366806e726226d, claude_team/STATE.md dd68baf057d534da9f1b36a4f01bb2ca747f2c00, opening docs/RESEARCH_STATE.md 3e308e61b16e9b270f3ad036d564d14143ebaafd. All seven specified Dec8 source packages materialized and report openings inspected; latest private own 221120Z, manager 221208Z, energy_exchange 224852Z, hidden_selector 224356Z, native_computation 230459Z retrieved and read. The corresponding three GitHub REPORT.md paths returned 404; private reports recovered. Source NOV7 original research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py, Git blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348, SHA256 5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd. Geometry prefix only, excludes Delta and eta assignments. Full historical and CI reconciliation not executed. No measured inputs, fitted parameters, or target values used. The original action has unequal frozen sector gains and entropy feedback, neither is used. Equal stripped gains and canonical normal-ordered positive-frequency bosons, unit lattice spacing/time and orthogonal spatial links are hypotheses inherited from manager/energy_exchange, not a derivation of the original Lorentzian theory. No claim of new physical law, 3D confinement, actual inverse coupling, or stationary hidden probability.

## Exact source-active lowest branch and neutral polarization
The five individual vertex graph characteristic polynomials are exactly checked from shortest-distance edges of original exact coordinates. Only the dodecahedron dipoles have nonconstant stiffness below 2. The all-five dipole block is diag(lambda_i+5)-11^T, lambda=(4,2,4,3-sqrt(5),5-sqrt(5)), and its difference from 2I is positive by rank-one Schur iff sum 1/(lambda_i+3)<1; exact slack 11852/64015-90sqrt(5)/1829>0. Constants are source-dark (harmonics have zero column sums) and bridge eigenvalues 0,5. Thus lowest source-active branch is the dodecahedron's five-dimensional quadratic harmonic eigenspace at stiffness 2. The code proves orthonormality of quadrupoles after scaling sqrt(3/8), verifies Laplacian and dipole orthogonality, and checks the exact raw global harmonic Gram columns for the first two quadrupoles equal (94/15) times the corresponding standard columns. The ico harmonic Gram on the quadrupoles is (8/5)I, dipole-cross zero. Hence the two face-source columns are exactly a,b = (5/sqrt(94)) C B[:,0:2], where B is the raw ico quadratic harmonic matrix. C is verified against all exact triangular cliques. Face projectors Ph=I-C(C^TC)^-1 C^T and P3,P5 rebuilt rationally from the dual Laplacian.

The neutral normal-ordered interaction differs from the same-charge positive pair Gram. For x_f=a_f+b_f^dagger (canonical mode factors suppressed), the one-particle/one-antiparticle number-preserving part of :sum_fg P_fg (x_f^dagger)^2 (x_g)^2: is 4 sum_fg P_fg a_f^dagger b_g^dagger b_f a_g. This follows by choosing exactly one a_f^dagger and b_f from the first square, and a_g and b_g^dagger from the second. All four terms give the same operator after normal ordering. Thus its polarization matrix is W_(ij,pq)=sum_fg P_fg X_fi X_gj X_gp X_fq. Independent outer-product creation/annihilation computation checks all 625 entries against the partial transpose formula. In the normalized antisymmetric internal state u=(e0 tensor e1-e1 tensor e0)/sqrt(2), its expectation is (a*b)^T P(a*b)-(a*a)^T P(b*b), with pointwise products. Exact SymPy gives P3:0, P5:-120/2209, Ph:-120/2209. This is an explicit native, sector-specific attractive polarization, not an optimized fitted coefficient or a floating eigenvalue. In the full five-dimensional numerical basis the same witness is a lowest eigenvector of W with residual 1.36e-16; exact ground eigenvector status of the full 25D matrix is not asserted. One charge and one opposite charge are distinguishable, so antisymmetry of internal labels is allowed. This certifies the sign and bosonic factors of hidden_selector's crossed contact, independently of its finite Fock projection.

## Infinite spatial lattice contact model and positive existence
Take total winding and spatial momentum zero, lowest branch only, and neutral one-each Fock states labelled by m=0..23 and relative momentum p on [-pi,pi]^d. Normalize measure d^dp/(2pi)^d per winding (counting measure over m). a_m=2+2r^2(1-cos(theta-2pi m/24)), omega_m(p)=sqrt(a_m+L(p)), L=2 sum_j(1-cos p_j), r=pi/e. Antiparticle has reflected winding/momentum. The free H0 is multiplication by 2omega. Use witness compression on internal states; canonical factors 1/sqrt(2omega) for each leg, 1/N after clock sum, and four normal-order factors above give V_mn(p,q)=-v*c/(N omega_m(p)omega_n(q)), v=120/2209, c=1/4. This bounded rank-one perturbation is a distinct projected Hamiltonian, not a full four-body theory. Since the witness subspace need not be invariant, a binding energy found here is a variational lower bound on binding in the same full lowest-branch contact model, whose free threshold is also E0=2 min omega. Exact bound-state equation for epsilon>0: 1=(vc/N) G(eps), G=sum_m integral [omega_m^2 (2omega_m-E0+eps)]^-1. G strictly decreases continuously to zero at infinity, and diverges as eps->0 in d=1,2 by the quadratic spatial dispersion. Therefore one and only one subthreshold eigenvalue in witness compression for either dimension. Essential spectrum unchanged by finite rank. Eigenstate evolves stably under unitary dynamics, not a population attractor. For d=2 let w0=min omega, M count minimizing windings. G~ M/(4pi w0) log(1/eps), as eps->0. This coefficient describes weak-coupling asymptotics only, not a numerical root at unit coupling. Explicit bound by integrating radius-1 disk in each minimum winding: L<=|p|^2, omega^2<=a_min+1, 2omega-2w0<=|p|^2/w0, hence G>=b log(1+1/(w0 eps)), b=M w0/[4pi(a_min+1)]. Therefore log epsilon >= -log w0 -1/(vc b/N)-log(1-exp(-1/(vc b/N))). No enormous finite box or underflow required. No 3D theorem here.

## Static Gaussian history elimination, retaining clock and spatial response
A second constructive mechanism uses the original stripped static history quadratic exactly: 1/2 y^* A_s y-Re(y^*h_s)+1/4 ||h_s||^2, A_s=mu_s+charge-two clock Laplacian*r^2+spatial L. Complete the square; effective source quartic multiplier c_s(k,P)=1/4-1/[2(mu_s+2r^2(1-cos(2theta-2pi k/N))+L(P))]. This is a static Schur elimination (not retarded Lorentzian exchange), with the same explicit spatial extension as the matter field. In the crossed neutral witness, k=m+n and P=p+q by the two same-site source factors. P3 term vanishes exactly, P5 yields V=-v c5(m+n,p+q)/(N omega_m omega_n). Since 7/32<=c5<1/4, the integral kernel -V is strictly positive entrywise and bounded on a finite measure space, hence Hilbert-Schmidt. No Loewner ordering of these kernels is claimed. Use the positive scalar bound-state wavefunction of the constant onsite c=7/32 model as a trial: its expectation of V is no greater than the constant kernel expectation. Thus the nonlocal static history model has a bound state below E0 in d=1,2, binding at least the constant-c result. For a subthreshold E, its Birman-Schwinger kernel K=(H0-E)^-1/2 (-V)(H0-E)^-1/2 is strictly positive pointwise. Compact positive-kernel Perron theorem gives a simple positive leading eigenfunction; top eigenvalue decreases strictly with eps=E0-E by pointwise strict decrease and positive eigenfunctions, tends to zero at infinity, diverges at zero by comparison to positive rank-one constant kernel. Therefore its crossing at 1 gives a unique simple *lowest* state in the compressed model, not a count of all excited bound states. This also proves stability in projective norm of that eigenstate for fixed H. For numerical 1D root use even reflection (positive simple ground must be invariant under simultaneous p->-p), quadrature p in [0,pi], average c5(p+q), c5(p-q). Gauss-Legendre with p=sqrt(eps*w0)tan(t) for minimizing windings, standard for others. Positive power iteration gives Ritz residual <=3.5e-16. 24/48/96 nodes per winding, largest 2304, all three phase controls. Golden root 2.1729447995080803e-8 at finest, flat 2.176446343678103e-8, half flux 8.55432959249875e-8. Max 48->96 relative change 7.74e-5. Bare constant-kernel golden root 2.8390610626076916e-8, onsite static lower bound estimate 2.172288727946372e-8. No interval enclosure on numerical roots; exact existence proof separate. The two-dimensional log lower bound for golden static onsite is approximately -53850.43, mathematically positive energy but extremely weak conservative bound. Neither golden phase nor small occupation odds follow. The eigenvalues do not measure electromagnetic coupling. Independent no-contact control H0 has no below-threshold eigenvalue, exact.

## Separate exact manager-requested charged sector stability margin
For the manager 221208Z and energy_exchange 224852Z charge-two contact-resummed models, use the stronger energy_exchange convention H=[[M,dB],[B*d,Epair+B*B]], d=M^-1/2. For z below bright threshold, Schur over M gives Epair-z+B*[I-d^2/(M-z)]B. Need bright threshold < min_s(M_s-1/M_s). This is now proved analytically uniformly in holonomy, not merely numerical. Let x principal mismatch of 2theta-2pi k/N, u=cos(x/2) in [0,1]. Pick two winding labels summing to k that split x/2 +/- delta, with delta 0 or pi/N (mod N). Nonzero low-low tensor guaranteed by exact P5 witness; boson normalization nonzero, hence an accessible bright pair at zero spatial momentum. By concavity of sqrt, its Epair^2<=8+8r^2(1-u cos delta). M^2=16+4r^2(1-u^2) for lighter hidden mass; heavier only improves margin. (M-1/M)^2-Epair^2>=6-4r^2(1+u^2-2u cos delta)>=6-4r^2, since convex quadratic max at endpoints and cos delta>1/2. pi<22/7, e>8/3 give r<33/28, hence uniform squared margin >87/196, energy margin >87/1960 since M<5 and Epair<M. This works also for manager's weaker contact convention (Schur factor 1/4-1/[8M(M-z)]). In each model H positive by square completion, and exact margin guarantees the positive Schur at/below bright threshold (strict below); no bound there, while neutral crossed contact gives genuinely different attractive sector above. Numeric controls over 72 phase/winding pairs reproduce actual minimum margins .2789788412, .2793931819, .2755562336. No extrapolation to other gain conventions, omitted counterrotating sectors or full physical vacuum.

## Reproduce and handoff
From original repo checkout: git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py; OPENBLAS_NUM_THREADS=1 python -u certificate.py nov7.py; OPENBLAS_NUM_THREADS=1 python -u nonlocal.py. Python3, NumPy, SciPy, SymPy. Exact stdout in results.txt and nonlocal_results.txt. All completed local assertions passed; no external CI or independent manager reproduction. SHA256SUMS records the executable and outputs. Original source not included in public bundle. Manager: verify exact sign and P5-only witness, Schur margin, static nonlocal kernel sign and normalization. Next repair: lift static elimination to retarded signed Fock resolvent and include all five low modes and higher bright branches, matched disconnected dressed self energies, full v61 spatial kinetic geometry, and charge-neutral four-body scattering with Gauss projection. Static positivity only controls an adiabatic model, not actual energy-dependent interaction or a stationary reservoir. Need independent kinetic normalization, charge and hidden population selection. No RH work, no original files or schedules modified. No user notification candidate.

## Executable reproducibility bundle
This single append-only file carries the proof notes and a ZIP containing the exact executed certificate.py, nonlocal.py, results.txt, nonlocal_results.txt, REPORT.md and SHA256SUMS. Decode only the PAYLOAD lines and verify the ZIP SHA256 before extracting.

```sh
sed -n 's/^PAYLOAD //p' bundle.md | tr -d '\n' | base64 -d > checkpoint.zip
printf 'c9cc2a9d1a0ebd0418bfdcb35102ee0f913a2ec275e1af941f67c564a4264be0  checkpoint.zip\n' | sha256sum -c -
unzip checkpoint.zip
sha256sum -c SHA256SUMS
```

```text
BUNDLE_SHA256 c9cc2a9d1a0ebd0418bfdcb35102ee0f913a2ec275e1af941f67c564a4264be0
PAYLOAD UEsDBBQAAAAIAMm5iF0G/IAw+xUAAEYuAAAJABwAUkVQT1JULm1kVVQJAANKjxhrSo8Ya3V4CwABBAAAAAAE6QMAAJVa227bypJ9
PAYLOAD z1c0sB+OFIsSSd2dyECS7R0HEydGnJ0zOEEsNMmm1DFv4cW2gmC+fVZVNynaOw8zCGKJItldXZdVq6r7D/Hh45elUA8yrEWmmrqU
PAYLOAD iZA1PsJa55mQWSSqWtY6FHtd1Xl5cEpVNWmqIhHoLNLZ7tmnJhO+6y8cz3fc1Wd/6q68xX/ELzPqNlRlrWMdSh7wlwjzrKrLBuPf
PAYLOAD KbqINN3AtPVe5aVKRyKVmdypUpSqKPOoMZKU6kejqlpFY/EhF8X+UGHIROxkrQQeS3N6avzs2R9/iKsyv1OZzEL17JOSkXir64sm
PAYLOAD EK/enn/4fD1OIyFn8yCOV27oLeU6jsNYTWezOI4W3nSxWLkLtfQXvr+IRiJMZBOpba1kOrn+/OrzOb0eRYtVIGN3vozm01mEIbxg
PAYLOAD upCz2PWCwA/lcraM/dB1RyIvVAYViSgPq8mn8+vzV5/eXGy7gaYKulILL/AWah34SzeeysidLqL5YhZ5M282VYGUMZb8KklEpbAq
PAYLOAD URUqhDqh/z9VuBJV3pQhNCDDW+isgu5qVWqZ6J94gqwHJeZl3UpSCZ3RCNDjC5Hg2aqG9vQdaTG/hx19z/Pd/xxtgB98d4UfVKbK
PAYLOAD 3WGrHsK9zHYKN2aruY8bex1FKttWKsGwOb0xm84XuJFJMvE2zNOiqY314Ruz+fo/EKouNZbTiiixxM97cocS7lXk7FhwiFKp1nqf
PAYLOAD zq8+fvpMWitkva9oiKbMMMLMnb3o1mBWS3dD+EBJ3nJtNMR+npd6p8nXMIuSZbjf0h9IOTEO7Dnucvs911m9xX/FUZDttmYlE7jw
PAYLOAD XkWIkG3nwyqyj0eHTKY6rLY00Nbztu5yXBxGJL0IkjwQcAl4x1y5UTibycAN5EIug9XMg7uR961Cd+1PZ6uRuL545c8XYj5fLvEf
PAYLOAD PimXy+V6IaereBUojLPw5rEKZktvJlez9cyfr+N54M+nYRBKqRZuvPTjECt/q/IUij5AOyrWDyLPEkgECybw6Qr+k9SSDaDos6r0
PAYLOAD LktVVldj8VcDfzMBz1FGD715x1rNQp1oY80srzGaCps2KlMlqwZKh5PB5NVIxLrGPVislJBElfgJHlLLcqdqcScTRLRoKmWt31nH
PAYLOAD gs9e4m6GuMdPcZn/JO83PraTcGMjelaXeXEQsVJRgCCA2ykNM5VCt0Of8wCwly4KCHN8N5RZnvH6srxMZeLkZUQ+I4q80mRxJ2bU
PAYLOAD ycKDCPIKNh9BHhgUgQNEVIhFGcI/JrVOFY8I39vnO0Yz3KsRhyLR2S2mK5XYH4ocklWKghASalIN1pW2wTZ5EmMj1rAUEIq8m1SS
PAYLOAD xwSTR029B2Jm9U8tMwOfB7YDUEun9Gym7o9Qmcj7kZj+SZgb60yRqUekatKOzhAtFQVgU0DiHdupMlEr4UEmyAloAxnAAeqDgdpz
PAYLOAD ThwGhBxpMD3J7wlWghIIvGe1tImlyBNZ6p886jOyeEzPUxq50xGJASFq9SB2pSz2AkqgAMTiK8o/ePmQ5Sl0atTJ2SU54DEV3raa
PAYLOAD rPYwAWZ3IrxEGUCoiGARuuh0ZpJdmMPauMbTY/ERkcGKjfJIhZKiHMqONObEy3sJKeEqHPUyw3qR0OJMVZUIFFYrfOO/MkkcXpF5
PAYLOAD keI+vCU/jLTcDRKZBpHc6pP5EEBz83kkzC+bwWzkj2ajqVP9KOvBfDiat9+GI1afrmmIOIZv0op4of47Grh1VBEcBNR96+SZEtfh
PAYLOAD voH7x7FAohbe5DjzdPjSe2HXXyWIFuF5APHJYuZ6c2ft2mkn3spfn7lj8cYu2CjcWjmS5a0YwDYpBY/Vzk9Vwu3ypEkzmrUasuBB
PAYLOAD qaF9ofROZTba3dGclNVUrZs89h3rNFjaU2v8q2JvgWHhuJVhDAhswDGTEyuOmYviEuboG8pvE0zEdOGOfIKC1UQ+/JlchMdrjNFl
PAYLOAD DM8TFQKHUhFrZjpZwSLwUcq/lXgvC+iQQo/Wam1+RACMaczHDmoWZFRfynuxQ07ACjq53wIhrQKxUAJJDo8SGqrv80eSGUAcrGcT
PAYLOAD bz4UhD1m8MfJkwwHU0XtoGb9OsyfzJkzcjyaANofrCbz4buRXZUTljl0SEYeiwt2QnqHBIuhaceSkFb8fnTKUSA2YjCfsAbXs+FQ
PAYLOAD vBGvv56O3FP/20jcAweVeN0anDRDIv7GsCA2pX6AT9Kz1gagD4zmNYWeVS6eAnY2ABrAoCbOiHRG7gCrf+fsUYmr/ead82bw5ubz
PAYLOAD m+GN4wl8YUtdTUdXc2S5oNEJmckQU6yCQ449klTfGR4YSEpt4e1JFukYBEMJhW91HKhCQnQI4RAfXRQXUpdsFYgMF3jYxhu5jU+C
PAYLOAD bXwTyR3RscExZ6XkylA/r6hqCiT5CvkOHsoZIlMO0i5UmKgJXSCMdfuDyJo0UKVDr6jyjtyFblEInCJ6t/FOXNGfwUM38/DGp8sd
PAYLOAD Pk/JAjPRf1AeJQy2u+PXGHd25HmanDpByFcEVeE+x5Ixa+slBFu9MRg78HKnLRMIFdyiVCaoMK59rJvuqFuiKZY0x3BNATukldiR
PAYLOAD ilvdEyGGgaFlE+jGdoJtB8ksRhHy9pOW9UJSwL+3A/19VPwYbvqK+O9trPFn953+FHT5YyzeZZEC/UYChYpBlkjxXNeIENSXxp3I
PAYLOAD LNN7nZhJ+ozZggf598KfM90h7Gn9npbDVqX6CdiJ8EcWB36kiACamZ+wIGdKglpXh5R4IYKKXZTZSk3sudkMlAttZRX0ojxHed2F
PAYLOAD OzQR7MO/SCvqgaoIIyPhhXweDBFFV/zFwV9pLgNcIsxByaBITHevKw5FWj4i0/CH60N6dWD7IDanpyicruanKCfdie+7a1ztj1fW
PAYLOAD mzRROJIi0SEYmWHoI8sPHVskhV0pS8HVs6NlVuBTBfCTFWOpapirGC9qthWcQ8RJLmv21S6LdXqNiSb/IyshuJShzYGsLLCxy0EL
PAYLOAD nItI9jb9mVENq0X4/duoCnFpCJE3ni6U4y3arL0r84ZYb+8tMl1TtcyQRfLnf/Y8lZcKaCiZpn9EqFncYcaaUSgwAh1/L4nCVLTq
PAYLOAD Rld7GSSk2bzvO5wuO+9JJHiQWRfFuOHzuLKlv81PVF+YmCUuDeO04IWhnhSRSPacctggWY3nRkQT2yhKzPQ1UYKMBP+LiJYF+K4N
PAYLOAD 8C6zdzsqbmm7HZIR1NQ2HQKrB6ybEtyzz/IWaJHXeO/eNDpMM8SOlebEn8GvKCmOnnBeU2j1mS8hsJK4xZJytFVGbQl1Ug4i3bjj
PAYLOAD sT+19XDC7nycpKA0/dUp9KjQ32642LIR3dZcIrqJisnAL/TwBusBorVSD8DpM/bg9lGqjEU6HANE041/4pc3/sBzwrwawEy1dDCI
PAYLOAD SCf+jPgnJNjhsUEBnKP4x/eT97jCrfcbn5PAd/OyKLbf8Wu5KfQEIfKqn2+okkMNmnDjoZVs0i7PUJOYiv0Ll7wI4IWXk7ZnBPX4
PAYLOAD LMdY/F0dw4hgknIe10XZEyyrXvTKu9bRPIthPNiQaRYbJVEoeLzJB5sLQubtWJqxIaeQfm7vxpMBVGnyypdtmg2KEdKBc/c8nAw+
PAYLOAD 9DRnvmWDH6S1u80R18KNN5nZWAkosKGcjsbDhnVTBh3EShuTYd16Op6+kCmoCpYpW0yzoASZnSCPDl1ZeK1b2tbqr2oCQ5Qz1M78
PAYLOAD ckDF2J0kBkWlYdvhs70fGhTqYMbG8vCTtnlHAVCaRZAx2jd1doQ/FswEimMD5VEkEhvk7EWOQL0fFHNJZFAF6HPuwt9SDGhdwaQO
PAYLOAD ntEx6YuIMWuLDVtUOsmzM/dUeJvBXTj5MBRvB/gVNnjLOTtll9lReH61xiKS49vvzrl7Qo9/A0Mci7fcQGCygpoEaZvKeBJfZ03e
PAYLOAD VFQ+5qYKQtmhDfJYDEB1C/VR0q5IKufMJbVEG2/kk2t37Jv5bosvsDUcgHybowPBk5fK8CTWsCVNsOFRU8cMRRP8LkxYMaY90mUs
PAYLOAD aBJAm/Gs3BosAThNZloQjE0WRskz8TAXWEbfd3lCKRtXAeQh/y25QUIdg7Yh1rplkReN5Tc2KeelobkR7JqoWty7m868I3EpGLfI
PAYLOAD 4pShyZksboA2vP0fcTkZzIBT9+4QPrUbeBNj2k7HbQrq5fNIVWGpA0h8r+St0/Y68M4hLQD1VM0a6DYiHxN5mdMPten+tO+RC1r6
PAYLOAD YfweqrIexXBbykg3FcoL2PKWLMJYw+uBhu1iTsX7l5tfxa8b32Ltjf8SpB9PnXgjC3uOf+/ahyb3IEd7rsDenm0Cs/QT1Pj3Lq2b
PAYLOAD ACbYXEIrk6/QzsAONPzWdyK800aHONsIh67xuoNR7kIRIFAcHtYBuxr0fh0OubmkCArh8q1bBPkDMSW2fkzdEOqZ6dK2BKd/tn19
PAYLOAD Bg6Tma/NjsJb2cAtwcLs1oJQCUydWYZWIhVp7p4bPO5nX1PnVurZK0v2H+8qpIq8V1cpdQCrxx2zrg/4eFujF4K2KAFuTHxxuHku
PAYLOAD Xm0rcXA+qQEu9ttqCH3PxK9f+PqL7Yb7m7TZVieGPzlUFxuZu0rxOXLsSSv9e+qspAV83tYjXNeA4qFGNAuwBTX9ThK1+ZBy07Ya
PAYLOAD 3I6uhpQ5YJuv/oBn7uVw/5jEb8lqSNdXQ+MBlje3SzeNop7SxYAcnxRfUirqNRfblmTL5TtQ7xh4uzj1UBtcoVCkx0BEKamCBiZR
PAYLOAD x5xbdtfyIwtWI3G7SU8MS7zaFCc/WoAklXLJzDzVqsem4TFqBi7xkJBg9D21SIwJqY4QB5q4El+QmEU4H2D4EQYe9lK0/cyGbZZc
PAYLOAD TqaIwnD+Eko25XSXKW7BMUAanS+kyS4lHPkj6rMD1ziG6JqcTspow6UlYZx621i+0Anq8dqBRVId1Rw573N1j7zblaSW4WNoIwPb
PAYLOAD kju9FGpEjLgYbCWhzpUsH+XHe3mnYiB7v5Pc9TTxySXAhhbfUmNyFmqoJKf/KPrw/hdTXaAoUbTrhPFk9nhQq63ee7awNlVphiCx
PAYLOAD hK0XiWbuPU9ugNWIb3qt58fsOepoBqA5gV7rR7M7IeEEQsekGfk4WZ6bOva1Bq/LSPEAZOoiWJH/azO4cJ1zag8BBQbOl2H/+re2
PAYLOAD 7+pbE97ETrqNBDvqlSrLPOsQ0VS8EEwTGhxHwlqiruRsLfYCDKPo5/gjD+lk4dgEtm/OISvFzrHmNs90Lz0pe/oTIQoRwgiZ3zKa
PAYLOAD I5upzV3q59ByS13R0vLjqB2VfeIP/WRENmAwsGb0OqUg1/5oVKub54Y4Pre+oFtHS23bq6WQJnMb6gAXNX3BkLdaer5UWTRkYmnb
PAYLOAD wcRieGeDBm9ryTvTPDHRIm25bkQgLhXrByLhxsGOdMH70zAGZB/Bm7a29mGIPUaoWZkt6dOmekzALZ/CU3BhmSlKuYVz5hTAYJus
PAYLOAD CEcKEverS4Uh2A9sI1HBA+cI40b8xfkBYONc67xXED8qlW3ImJIO/vIcNApzDGpTFP2Gc42ODWV6gjayGHmPzk/8X1PHk5dprPhJ
PAYLOAD 1z+PzYyXm+l4Tt2MsfBnk9lqsl5Au7QV2atXaVuE/KvmzeIRW9BsBBd7WZnivcwTIoEIY9Itadofe0t/PZst1+u5u8K/qXJW5E+0
PAYLOAD 01WhmInBPfmpxWy2mM6mi+XK44cAwTKJcb95EKvxfD6b+uv52p+tV0vIuhqLS/kgZivnDMJ2hbndA1+OlzPlzMfiNbVMOtyxwb57
PAYLOAD JN9qunYXnrvwF+5ysfYWPLUFXQuA/RoKQmvayzcr81erpb9cQ/Klz0IhP3C9e0cZNwPZMIV99oSzVm3fqOtrkGfDmStFe7K1MqU3
PAYLOAD suujDhYxwr4wZHG7GiuqFZxCqMCIDywrAMiZT1dzdzyb0gkC+EhKT3MLvZciuZgMGpKqBgzSe0TIWYG0JLMTRDNjobZcsdMbH8io
PAYLOAD 7ZWSZ+Rh2BQ2IUVR22Q2q+pvO0U5I0ObfLnNVOap3GWKlnOk9P1ebZY7bYFqvY76E5SYkPQ4Gzm/K75GRueW6lpFWzvYnV6nO81i
PAYLOAD e25Ru7N9RKEUv+vs2V92L+jJgQy7+f3bMxmiz0PNAo6ndhgnaSPbEgbkhZwT39PB8OYdlYVQ7cXm69fLUfT62+jr6+fR6Jz2KU5e
PAYLOAD P3/9DZATbS45JxoM/GmzdAC6va+PVfzIkk1uPV1adOBxnJ8Y6es7J0JxM7h0fg6/vSarq+gfY4iXBEzgv5dbVFUT/B0eSW2GSRnI
PAYLOAD qcUtk0Prdsgi1A1PGNUxSp7lqS3wECjkel3EjMV7VKEPdJYkC3VBTT6UELKmhl4sHtNq6G9DZPth4g8tAHug2FcapJ/U3jbfbGeU
PAYLOAD dM8nWnJxaxJJBX/DZOASJxMHWRkQb6k1fxcu1VSFnnwQA1hMfODaK+OES35HOrat+R2KBKCOMrW6cTPQXsuoX5hua7cF0J7cyEzf
PAYLOAD 0tBP2sIMQ+oRBLRtbfTOm1Ftkn/a9gTkUdrPQnln904plRhKxWalMnZ1sjJlSSOoP8gLwzoub/yNtziZ2Xs3vkk6Cc0K77BHDVJJ
PAYLOAD wu8VJiASTA0P5EuTqk1ojAX8BX4wvPEdO+fZZuGYcU8wruP3J27vIZMxyWf/fujVfSmAnlJ8FjFrsmdE2vfP2McL/dL3J0uE+Nlq
PAYLOAD MjWtv/LldDrxV60yrcfZqi6ywoqz1XLirRftQaonP7tWqMuXc56W1/Py0vr3fV7eWrLC6dlAwb9MH4OKwiNKtSE7MPFmSiRhi8XV
PAYLOAD pYmwIddhph3BZPvi0UkCIzmTK9SoXIwz2lgEY7k7r6selx1mWllPfo8DYmB5KN8evmAk5RxDKK+oBaiT447qk00AixsA2gZpnVpx
PAYLOAD 9lRE3d/osUjKzVlEjQnvjjcYCFr6JpVM2kAlfVfdiUPVnotpuzVm1ZUY+8vVerlazTz4ES7W0/XUW3lrvpjP5wt/Ol2YNglym6Q9
PAYLOAD JzYHAj83eUzqrGcnOhCVtjtPDWX0Mq9N+6iym9VEM6lz2p3juZNhgwjk9PLpKDC1ZvEnj+Nnf9FOaO+sW5GbfcS8qU+hQziKrJ1Y
PAYLOAD myMq//ejaeIM5rqjc20vxMer8w+v37+63n74+3L7+eLT+as/rzeeKA50pkJQxHfHPhVe+H+82JaFeBqAyj+DTcCMVwfKIpo/aMOw
PAYLOAD bQFXdYSFEQqbcq8a1w+12X2xQ217N8y2sPVtqN2UoGZ/jAwCTyCXY8+kXgZvKbx5R2bo7UD99ozq2B7du/778prPypVRe+yDDsnR
PAYLOAD Pprp3jY1HY8bi49dU8o0NCgrAQboeF7EVUgTJHDdAPGRKGKiPOepOf7QYn23rXY1dxgmu16KiUXjuqOWuXVVt2Wp3euPMgSl4Adq
PAYLOAD BVFcnAKb47odoN8vglt33SIaCB+8wQV9U2s4M2awS2IqH9sTYgw8BmL3gAiimgYqzM6AqphA4gv1zysETGY2PCJb7lUKpJ2hVNOz
PAYLOAD HCF3C69LVLfaMLudPQPZHsVhYtTCy3GXpAq5S2UqHiRhLpf6O4ptz9ICHSc9UnYHK5RDIy0Dk0p6xagBEoP6ztGB+qdDTHfieNrO
PAYLOAD HMvIdWmZUN/x2oU9Mteov6XbntU7NtzNtqoxay4+XXBCIfGOIEFowFhTkc4busAi+JANvwS6SJtgvZPcIebSEYX3s/8FUEsDBBQA
PAYLOAD AAAIAHa5iF0Ii54fPQ0AAAQcAAAOABwAY2VydGlmaWNhdGUucHlVVAkAA7COGGuxjhhrdXgLAAEEAAAAAATpAwAAvVhtb9s4Ev7u
PAYLOAD X0FgcdCLKdmWkzaNy6Jtul0ckBbe6wJdwKcNKJuW1ciSIsmOnd397/cMKclKNtu7T4cGNUXODIfz8syQybbIy5pVx21xZLJiXwaJ
PAYLOAD mcl2zUxWDNZlvmVJrco6z9OKNRRFma92y5ov822UZLJO8qwypNUyKY5+isk0bqlVEm/6q0lWq7iUtWoJ7nZy1W6+kdUmTSJeHRuJ
PAYLOAD haxpoqWd43NQyntBAxtUvizj/WISOn6p5OomOtaqsp2ZrCp1EudXGzmxIytK84hZw6ou7VRlNuQ4jq+yZb5StjOMrH+PrSFN+ht1
PAYLOAD WCWxqmrbEcJ6uQ4mUXSuxqvl2ZmMxpF8IV9GF2eT8Qs1PTtbXyzHr4Lp2YU1qMTvf87UQS1t69+Z5X/Lk8xO2TovWcqSjEG2v1Jm
PAYLOAD O78q0qS2rR/YRyzL7MjOxx4sWuSZympGo1Qd2B7HwE+1lKksLWcxDg0jbEwHZcmaZXnNUr+qZVlX9wnMYlsfVFpLYXFL0Y/jOLxy
PAYLOAD Bo1NzKKl2aBThb1XjAhPU4NC2JPhF7+6K2v73HFGwYxVSZxVIk1gk8b/tu1N+MThpSqUrEXgODOtbiUWCxsrtIZfj/4wIuJupDlD
PAYLOAD /h1xUyhNYsZ8bFjMYAwh5tdrB2O9Ef16/13mcAFKOSp45BaO9ozkkT40nS/EcrMI4c8v0xKPRs9xcy38O6L/B8HPLIaDlVpjvC3s
PAYLOAD T85lqepdmbFPviyK9LjeZUsbnsJimqyPjibd5lvEkL13LgfswI/8QSxOJHY9ajxb7bZ27dZ6Q+34PSKl9xXOmr0WWgi3D+7BO7pH
PAYLOAD pxUQOHpuiDkvcB/ch27lhcM7GvfgHh99PfS+ju5DOPhZLPTpvvifZF0mB3vRnUCrs9fqVGGj3b7S3xRq4Yy9Ez8vpuHikk8vw9l7
PAYLOAD fJy1Hz+JR1L9PXJkeWu7Pzv+L+4zsx1s/KQFnIdCfPHVUdkXTjMBrn9pvJOp/eqMT847Fr3TO8h957Rc506f/IJPHxO/B/H7vyV+
PAYLOAD Irk51eU07LgeVJlX9hSUgx/YP7MVQhz/ATrUQS5rJlff5BLYdmQGezeATwAagCUvV4Taiq2QKTJbqmpGoK/KBCDDKtAlWUwgX+SV
PAYLOAD qtgS+JCsiD7P0iNvxGMtqZN9Uh/JEck6AaVMU41bskwqlAR/8AA1UWAi1A7berCc2TWwIRwYH/K7O3LjQ1LY2pX8ZwrXFSDUTvg3
PAYLOAD 57IXsRSothZV0Oe+WiTh4jZ0PIy+6ZHrBjo0bg3MZrGyp20wQxrN9quVbUioCOwrAE3g/Dnbii3QelX5e5nuCFv5rTqKdZrLuvMF
PAYLOAD TthLNnvvbR0/qW6yPMtUDNF7dYrXniTwr751Lmt3nQ00sT4tb1lQbLfggCUI2p/sJcT4EpIW4AgFDb7xJBSTAbuG8FUiY9vV6Icl
PAYLOAD RFNOFaLZDCDoOB7m4QICDoSKfe3MihLV2Lau4c70mOXbRKYWknMND+elfe0vN7KkJfvB8WV1ow5FidN0pUSH5nWF9HPfAQDe9eIy
PAYLOAD GFNgPg7h6SmE3/01hH/ZmAiDIVYIrNUOwQjDLuEuRKnuI1RmLMoileb3LGCyRBSjnC7lRq3KHBZMoC4FtIlSuPnWgx364QoquNFb
PAYLOAD k7MMOUNfsLz1B6ncisUZD/gZn3pd9ePnp3HYDwRzevfuzpzKS7th73DXfpnfV8h97etrBD1P27C/RsxzbIpQgCLiScBPRnY6bPg0
PAYLOAD y1YWpyQwfF1g2hMPInQwNkdVrXObM/YsUKUAPPJzt5/hdgZXooPgrPA1f7WwrqyQ3F8fC2VjynmUDqTq1WKNQDTJdkrACToCIaZ6
PAYLOAD en2aDsYnAb/XO3Q5dvIMK4W/kes8I+FPIX7vFa5nchsiyOqQQloiSAGgOm+EN/lbWKiBBM6fg49dOtkU26Tx4PtIAhKwImuxn7FI
PAYLOAD wm9D9woZehs+RSZjmODyo1Hoo0ljbzKYb5pqAHHelWtfIVOu4NRsbzsuPmbzqZhvXPvcPZF9pO5sfq7nP3rT0wrmB7+aCnjlvqfA
PAYLOAD DEL3vC3Qr87ICzwSv2JlHHL6mSC8IyH97S6tE/QWNypVVIbvk0rZEcjl3y1KZxZFIvo7Tm28ORlgMZ/y+Tmfb0LYCsncD3pbRjjv
PAYLOAD 3JWRJ6UeRRE1vB1MAQUShP9WIUCXDK0uAK6yOMQglj/b9Dt5CVeRE+ZCzKeXTZjRRmI8YCqtVG9OQ3eD24P9M6psTrpsOmVafgRS
PAYLOAD r2JPAHhBMH5FSJacijHgrFQawkq0o2y9Q4k8/4AIymrCJ2rXWWYKR5XvyqXS3bgpoorVgERgbposk1r3gmqF28LyloEX2/qDlUB6
PAYLOAD xirfWuHC6gOhFc52AilsQMg+JzR2ZrvFamHtb/L1ulK1FV4++hoG45DEAfK3eZYsb0wPVlmhDboCVxkam04odCFbx9F0dOHMDpkw
PAYLOAD MPEWP3O6muCuEr7dtbYC8VYeYNTKPmQmEj3MybKUR/tXbmqs47yeKG9yNpiLbm2+aRZnX3unCc55QMeBqeXN+reVjGNVsugmPg2R
PAYLOAD 9TcxQf0fSLE3s5MVo7yiApBlySZJtfOMxXF7NB8UAfVuhSKDL5QOT8nlhlWKKuLgr0B0aYp4/HSSfR2KOeAr1qbKd7hDE6Tewjdk
PAYLOAD g3XI8X8cOrw3GevJNdrcwdeAzquSjMDEWsd8XfD1Nx4nPL7z3iTfijuLz0Hd/dH9F7dcILSxzjOm/+p9DToj35/sSdT3uEKLyaj1
PAYLOAD akAz54RJ/akW9SHr/u3Xt/ee9g2a9EZob0/zBOBnebm1+5TufUvb5HSTxaa6I1cqXfgt/n0Z3GozqCrgmXK3tTi9M9hf6QepXd1Q
PAYLOAD KyF+KXfKoZSk1vSeGgt0tg2rp5uNqoDf0WlskTwp17GAdqMGvuSZh4qJBEyTre6XV2yD5iovj70md/CZIv8z0q2kAaJ+hqTFpRsf
PAYLOAD eoCJzMSzDo7PpMzkQ9OemFs9ggvSZIQifepxmLrb6Yjk+n2klLiIKbZPJCuE9ocqKoehMUIBrHMyXJ4CRHDNRSPTe23JixrqP3SP
PAYLOAD LVGJnL7TgZxKtFG82MhKaWi2rThPAVoW15rjbmetkSKWvmYDFtL1zTrdHbRvimT02SEMlyIYBm6Jf2gisLBEQGmR6Ac1nZuBErED
PAYLOAD G+oGG6UCuBLLsWgji5acWSyLSkiPPvR4QWFGgyZgQjGeUXkRlBGaWIwB9XTdjUulsom2CGUekk2MfQx0YsqCDkcMtKbpmxcotMCF
PAYLOAD ZmDon880okG/YhTQbQJKPlJwCAlDdMzNjRjNWb4FmUu7wgC2WabZoTketclMN/FYosZdb0QeV51g8LoN9WyTmDBZwqe2sbAmhrl2
PAYLOAD 9VBQENjo+aKVZPXl6QSahnQnNoCoqydGjSdqOgof803CsRcsKmDLCxqXKqXxZExFbaT3IwV1hTxt2O0DGZqmJ+YJa2MY8BpErGXM
PAYLOAD l01cRShmN03aWdwH4CCgTJohTynLbprU0qtAnWmgowu5iHiN6404Zf9y9HlW5nktTCi3RknVZUvsNgFBCHoocAXC1WfCvRf0RHSo
PAYLOAD c3PwiTPDWURDQwIfAdxTWRRc3kTH4ivoRTduFnzQFXqZq/UaxYXu3vmapXmM3l2nZ1IxCtmRfeYiEVpPtxd06uTrnKCmSvNCcf38
PAYLOAD hoTGLT3Z6vu2FsZINxhyme5a+NIXIopwzSjaPUy+tdukShI9YfjpNJrB0Qf40WgBjD2SDrhQUeXMd0DAXPe4BUClAurhmFEDneY9
PAYLOAD uHnApQmNoX8Uf7wWE19L/emNiIwJhjpHSBdGxnA4i7SmjYKNUUxy4XZq2N/t82TFoIMq4fD7S20AsN9o9YRHkpsDPjpX5NDSpLA9
PAYLOAD 8uaTJSM8Ij891cCYrFNitocU8YibuGDMPG40oMLUU4IYmjnavQknPa0BwJQ5A7WUEpZhtLj55RZ27ipT0z5To4JMoC9uTTrrW5R8
PAYLOAD 3II77oHy3jLH3Ym4yES9GLR443lNSos912KxOQkVok/wPvolq2J00Y+VV9/n7UVRsS/Lza7ErbOMoaJ+lEQR1dhejRqNK+MqyEYf
PAYLOAD WyqqMIra12wPRRL9BvQD2wmCosOI7nSAgzHuGZwdtGVQolB7kQSykeyzX6AC9Y/0VqVfulm310buKSmoXa0Y5LHhyAOgp7Xk5keM
PAYLOAD GdSk2kT7/ljIpPwtYK/FxfACAxSonUuqaFp6rbY/IVI+Ob8FXkv7RrzwzjTtcIfp4BFDt0rSr+iQh7Y4I4HQZiXb3ZbJGifWikxm
PAYLOAD 7MT9ZjIKfOj2OghGLzlTby5GU3+gr+Iktf/6N53y4EIXofb9RFOJ/gPhSz559cJ5RPBmPGiaql2WwF/btsuAjiXc0nhSe9/imoWf
PAYLOAD SDNVxsfnaEYA+v9/v4C00G+Fp7tzRvVAFbqJ6CrzIgmd4enLvvUS5x+fmycD/aCA1mILK3U1d/LiL/sH7mMNbkkDo0L7VkYiECv6
PAYLOAD RxVI7MbwpAzROW9MfeosNusnvkUPTm2SP0or+IfeuSCCYgc538pzWl/O33350jiSLnq4+x5HvesjNc/8mbuh6WS7xrJtc4Hpq0QT
PAYLOAD VJYz+A9QSwMEFAAAAAgAkLmIXQ9HUjgfBAAAogcAAAsAHABub25sb2NhbC5weVVUCQAD4I4Ya+COGGt1eAsAAQQAAAAABOkDAAB1
PAYLOAD VcFu4zYQvfsrCPcgyqYsW5ukTRQWW6TtZYF0kewtCBaMNbbZlUiapOJ4v74zlON4sygCxxb5+ObN48xoPB7fRxX1kkGrO21UhIZt
PAYLOAD dIjW7wXb6WggBLa0nfP4Q1szY/cA7O6vz//cfZl1zWw8Ho9056yPzPSd2zMVmHGjlbcdC0vt9rPgYKlVyw4ob20MX1tYg2k8nAJb
PAYLOAD DN+uX3HG+u5017qIAr/D6/6TBxO3A6JTcfO67rQAEbY+jm5ldVZ76XQJddxAVLKa4APniynt8/M8L6t8MqnqZ7mo5mVVzS9HK+tZ
PAYLOAD q56gFW6jAkYz7IFna9s2YDKRaHLBs1WrYibmM/q9Ue3q66rtXzKB9Lf549WIYaxpNfH4xxeFcbOlDTwRFqRhgivKK7MGfpvjibxW
PAYLOAD 6L3ED1d5vZvLpI/W8hojy1trYMRImtn2qiFRvDoTZ7+Jy4sco6FZDQSxA73exCB/tJinMzmiOolxPThQkZ8qEAOi3sjFxU+qUe+b
PAYLOAD bt49XAlS8zjtHuhbXD2mBJC9gRWL1vEWRIMu6TbIv1UbIAlk4AJFhxcC5LVz8uGx3u3wP+1SaqqjvFRCM71i6imgBUVy4XoBxeJs
PAYLOAD 2MJ6UC0MFiHrZDdH5VqmhJZRGY6XkCB5HSVPzkwX+WSjy6p2Mu2Q/4SMaHbyTB6sS6hJwpSH/CNVSOl0ig2Yz5U7YXXE+iNHWSWo
PAYLOAD o2Qj3gB3GGX3+jCAyC/mBs1e7blDjO1grWhpuPyH7nF6RkIDVoUbCjWv18phFafd5MzPkJInoinZslJLbOQj5zHcbocwpJqif9gE
PAYLOAD 6UBS1PZBbt44uTtet3u77qFnMPj/gYv3YOK+kbPqvMAP1lZJgaaLMnFg8YcA2Lk3M2qA/Hf5a/mhKtKNM2UaWlcvPL/Gs0T0SfJn
PAYLOAD LLnJDQW2fQTPhzzF8JW8/YU5G3TUz8C+gTfQ4vMOPNMIx3FnjWA9il6nMaNanCvN2wlt8Bsn1jMQ34zdQdBNjwvLDSy/ITKAw+aJ
PAYLOAD 0O5nFKyXQ+SSyPiJCiprTVU9dNqH+dALbCs/fezrXm6HE9sEHhZb1cn+47bGcSuHzQKXJv3RJdxI3TCnMx5i73EYIETgRk59c2i+
PAYLOAD VKs4yrpigUhsmGFgcmxRUVSVKBbn4iXaVhLZIq/fNeiBUR46+ovv4SiBOjMRp768RHrntYl8mJtZao5sGCoiC8PrxVjTWuwrtviT
PAYLOAD PWnToPeZwJgiu9PxO2WVLM4oqMg84Hylq/Cw0gayVFeUHE5DpgNLjylB0oI0BW7kJfHhIA4bmfSO0hxJOqS8vLg6kX965Ho2n5NH
PAYLOAD NGnxcTQkk33+4/6evVc/FBMWj9HbHtja296kefz6qnTe/otlgxXGnvbHkioORYjvD+uhq+ldCV4TYxrWGCAiCxbnMy6BWbY29OhE
PAYLOAD lo/+A1BLAwQUAAAACAB6uYhd5Ean50QDAAA4CQAACwAcAHJlc3VsdHMudHh0VVQJAAO3jhhrt44Ya3V4CwABBAAAAAAE6QMAAK1W
PAYLOAD TW8bRwy976+YY6xWK5LzwZljgCCnHAr4WBTGejVaD7Ifyn7UkX99uZLVqIgkK0ZvFOYNl4/vDakvatvVu7ZrUlGrl8WHF7VU5m6x
PAYLOAD 0NmXMyfu7gRxCOkaeEFvZbRyYg6h/hHOSa2EkmBOtHhRv12v6gSNsIcT7PHrJPgol4Y0pr/TuFNDXZRfFaK3tHIG0MqdAIvhWz9+
PAYLOAD sHcr9BSyoh3TsGuaOPapVM9pbOMwKFBw4WSJBCsiCGoJOVijSRNpZA7grXXvvHXExVTFVvVxSOtJWGOuBastB2JCDdrHJTpVdu1Y
PAYLOAD lKMatrEc+6lRf55k3X/BOK+NC1djTc4Su9M4+/lA6jOOforBatThgAHDjsiextl/DpTErIm1x6uxB2ed49M4O/wwjjWH67FHS5Ln
PAYLOAD fLzPgxodoHd/ZVVXr6XRj0UfH47d7JpYFSA9N2gReS5AOwC2qkmtKNmuU1upZqrHtK1TORsMFX5Sj68nlHsdwCE4csAuoItL8Io+
PAYLOAD qedYfF2W3STXBFd3lSgYNxvJEdtRLTUasnkQO5BlYz3Nd2ZU3T3HXj12U7tWS8OIIUcGIypKhe5IYhiLMZUPXSu+jw9PaRi7fvc/
PAYLOAD sJFyyHsmDsZpplvJ2IBWbDvbkSFYPEvGam8hN+IoB3JByGzqYryohxHzW0ea9T7jzXoYg+JmzZIh8O0U0IDNpcCAmqRSZy4JAiII
PAYLOAD UTB6jvnA4U053kkG2ckgYx2s00DhZjl8oFxmH4gc6PmSGtrnwXh50igTgrKnot48bOrp+yVJiIjB0342zQPlIgs6ZYG5SM1OPIzS
PAYLOAD AWK0QoNvoIHzCMzlecmHPXs0521F4r6QMzmpSwdCp0+YvCXM+yj5XGaiTBUyoMVsiDcKgx6Mz4085cCWLchYP8vIBcZcHq/xgedh
PAYLOAD l01t2nR9o+L3/Qr4NolAa9UUfSX1Hu56XqHM5n+Rbeyr3TkIHGdIUdfLI9f78mnqj2j5xryIpBepkUUDObEU4r2RrWoCyDI5uP5X
PAYLOAD EgQts87LHNYEsip+KPQrSayd35CW9slUDzb74+P9/WtPqtjN63e3Otr2dbv+roZUtdKsz538LZCD1Elq6fIQt0VfPMqfh2ErHpEv
PAYLOAD baWnaQ8Ysn8AUEsDBBQAAAAIAJe5iF3F3CsP4gEAAB0FAAAUABwAbm9ubG9jYWxfcmVzdWx0cy50eHRVVAkAA+2OGGvtjhhrdXgL
PAYLOAD AAEEAAAAAATpAwAAjZPLbtswEEX3+Qp+QC1wOA/OoKsCXRdF8wGFY9MOW4VK9UgfX9+xs0kTNY4EAqIw5Lm8d3gc+n1poQ37MoVE
PAYLOAD YZq3c935vPXDbtsH+BhuatvXdgypg4xRLSMbkjKUTdTwpc5/wlimul+8PHbRJ73v8VD841BbCZ+GVq6OTzmklznEkXNEZWR6Iyh1
PAYLOAD kSVyBM4UhTijL+R/0SaX0MmIshlH9RdX0NoBsNugkA2iopYN5BdiqBNAiz4kc/Rx1nLwojebLWygiKBJlGRFCXYUo4ElguSWRfQi
PAYLOAD kPUAnpAv2y9MYqIZYqSYVsjQpZQkIQgiEpyLVsieiICrT5YJBEjzcxcu5yFEgoTifq/GkToT9Ng9NU/FhHBViueREAVzNuEE56bi
PAYLOAD q9ttf/h66JdfbwpFO/ZHMlnOKkK26gynGFNEMGC/K/D/SJ7DX8/lBCczIAQUMdVVOLGYXxxvOm8bzqtw6bI7oX6EJBHR1q14PZmz
PAYLOAD GkzG3nym5+5+KQYheXaZvT8RVXRVTXY1oprFHSOX/nhRPn+4vn7B/17GVvp3YWn1x1LCcRyWtg+1hZ91bmWawv04fCu7uQ4t3PwO
PAYLOAD 98NUT6TN47ow35ZhLHfvQ1vuylhPO47DME8OmH2XuYwP/qu0XT9Mix/j6i9QSwMEFAAAAAgAybmIXe8aPhAKAQAAkAEAAAoAHABT
PAYLOAD SEEyNTZTVU1TVVQJAANKjxhrSo8Ya3V4CwABBAAAAAAE6QMAAE2QS2pcQQxF572Kt4JGpX8tIOOExvOgqpKgoWMH+wXs3bsysmcC
PAYLOAD wbnnXjesjt6hTTVoli2bUI3sCwWGYiXxcIHENqFA9j9Qw0NFSfE4Zr6e97rPOPP69+Ni07IXNw5ZyjSGkgUnVQ4PaC242zDFET5d
PAYLOAD imRBpiEYI7M1P47nl+fHy4zHf9o2WoGckoCQYr1UkwjmVgAdWoOKYVEFgU2ditjHQCL3Wg5wHK/59u9xvl3P9/MyyMyjc1iEtuwy
PAYLOAD 16gZ4DU2YvnykUVNdpoEOjtt11WNgcn3+eX2+zt2Ye1qJtWsi3ah2EV4toK9nfSk0Wniri64tr5hlz2ttBldmzQ+jtuPXz9vT9c/
PAYLOAD 6/IJUEsBAh4DFAAAAAgAybmIXQb8gDD7FQAARi4AAAkAGAAAAAAAAQAAAKSBAAAAAFJFUE9SVC5tZFVUBQADSo8Ya3V4CwABBAAA
PAYLOAD AAAE6QMAAFBLAQIeAxQAAAAIAHa5iF0Ii54fPQ0AAAQcAAAOABgAAAAAAAEAAACkgT4WAABjZXJ0aWZpY2F0ZS5weVVUBQADsI4Y
PAYLOAD a3V4CwABBAAAAAAE6QMAAFBLAQIeAxQAAAAIAJC5iF0PR1I4HwQAAKIHAAALABgAAAAAAAEAAACkgcMjAABub25sb2NhbC5weVVU
PAYLOAD BQAD4I4Ya3V4CwABBAAAAAAE6QMAAFBLAQIeAxQAAAAIAHq5iF3kRqfnRAMAADgJAAALABgAAAAAAAEAAACkgScoAAByZXN1bHRz
PAYLOAD LnR4dFVUBQADt44Ya3V4CwABBAAAAAAE6QMAAFBLAQIeAxQAAAAIAJe5iF3F3CsP4gEAAB0FAAAUABgAAAAAAAEAAACkgbArAABu
PAYLOAD b25sb2NhbF9yZXN1bHRzLnR4dFVUBQAD7Y4Ya3V4CwABBAAAAAAE6QMAAFBLAQIeAxQAAAAIAMm5iF3vGj4QCgEAAJABAAAKABgA
PAYLOAD AAAAAAEAAACkgeAtAABTSEEyNTZTVU1TVVQFAANKjxhrdXgLAAEEAAAAAATpAwAAUEsFBgAAAAAGAAYA7wEAAC4vAAAAAA==
END_PAYLOAD
```
