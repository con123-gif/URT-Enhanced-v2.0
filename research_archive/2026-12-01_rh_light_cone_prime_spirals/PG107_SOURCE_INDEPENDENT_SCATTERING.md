# P-G107 — flux-normalized scattering, vacuum calibration and inner-boundary sensitivity
2026-12-06. PHYSICAL IDENTIFICATION PENDING; P1/G1 OPEN. Manager handoff M107. No fundamental-discovery notification.
Preflight: AGENTS a45bff80, excerpts state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, PRIME_GEOMETRY c633efb8, live BOARD M107 tail. Exact PG97 528b4f0a1a4c7e5711825f8d203960e7be556122, PG102 4cbb769d0ff651f63c8f5bffd3007f3db82d6b18, PG106 6f4750cfa9962bbb1cb4c8a912df3cb8481d49b1. Full historical transcripts, exhaustive archive and current CI verdict not recovered. No CI claim. No prior records, gates, schedules, registry or board changed.

## Source-independent discriminator
For real frequency w, interior A=K-w²M-D_out with D_out as PG102, boundary injection C=U_open diag(sqrt(Im d_open)). Incoming amplitudes normalized to flux at the boundary have total displacement Y=A^-1(-2i C), so boundary scattering S_b=-I-2i C^T A^-1 C (C embedded at the outer three degrees of freedom). Only open channels enter C. Since A-A*= -2i CC^T, G=C^T A^-1 C obeys G-G*=2i G*G; hence S_b* S_b=I. Reciprocity gives S_b^T=S_b. The Hankel phase calibration S=P S_b P with P=diag(conj(H1_l)/abs(H1_l)) puts both incoming and outgoing in the usual Hankel convention. For exact vacuum regular at origin S=I by J=(H1+H2)/2. These identities hold at nonsingular real frequencies even if there are unstable modes elsewhere. No analytic pole or stability assertion.
Relative scattering S_rel=S_vac* S has determinant unit modulus; its unwrapped phase theta has derivative equal to trace of the relative Wigner-Smith delay, in physical time units ell/c, since trace(-i S_rel* dS_rel/dw)=dtheta/dw. This cancels shared reference propagation but cannot certify accuracy if the inner boundary is physically wrong. It is source-independent. A proposed discrete-scale hierarchy with frequency ratio q would predict reproducible peaks of w*dtheta/dw separated by log q in log w (for a log-periodic phase contribution), independent of receiver preparation and numerical radius, mesh and regular-origin treatment. A log-p hierarchy would require an additional specified physical map; no such map assumed. For ordinary finite cavity artifacts, linear-w ripples shift with radius and resolution. Compare vacuum, native, positive power-law and seeded random scalar pinning. No arithmetic amplitudes, frequencies or fit used. Peak finder below uses |dtheta/dw|, a preliminary diagnostic, not a validated log-periodicity test.

## Executed local receipt (NumPy/SciPy, single BLAS thread)
PG97 background and Hessian, N=m=3, lambda=.7; PG102 exterior Hankel at R with full coefficients inside. Physical parameters selected by investigator. Six Dirichlet-inner cases completed, 1330 frequency points, 2660 native+vacuum factorizations, 7420 open-channel RHS. All unitarity/reciprocity checks passed, maximum 1.221e-12. Separate unwrap below and above scalar gap; no claim of phase continuity across threshold. Mesh vacuum reference is same grid with exact vacuum Hessian (PG102); comparison S_vac* S.
Rows R,dx,inner,dw,pin; max norm(S_vac-I); below-gap prominent delay peaks; above-gap peak count; max absolute sampled difference of determinant relative to first row:
24,.00625,-8,.02,none; 1.77103; [.26,.46,.78]; 13; baseline.
24,.003125,-8,.01,none; .75666; [.26,.46,.77]; 6; .02450 (RMS .00835).
36,.003125,-8,.02,none; 1.57837; [.26,.46,.78]; 18; .03992 (RMS .01233).
24,.00625,-12,.02,none; 1.67818; [.26,.46,.76]; 13; .73388 (RMS .09220).
24,.00625,-8,.02,power; 1.77103; [.26,.46,.78]; 13; .05071 (RMS .03611).
24,.00625,-8,.02,random; 1.77103; [.26,.46,.78]; 13; .05077 (RMS .03534).
At coarse native relative phase at .2,.5,1.2,2,3,4: [-.451574,2.684252,.650470,.063070,2.194332,3.577234]; fine [-.451502,2.684244,.650798,.060546,2.215749,3.580382]. The roughly .13-spaced high-frequency peaks at R24 shift to roughly .08-.09 at R36 and disappear in many cases under refinement; therefore not a robust intrinsic hierarchy. Unitary scattering alone did not certify the vacuum phase: the Dirichlet hole particularly affects angular order zero, with slow logarithmic convergence. Below-gap delay maxima change substantially under frequency refinement (75.49 to 96.70) so widths not converged.
Second executed command attempted a leading Frobenius Robin regularity correction, two completed cases, 760 points / 1520 solves / 4240 RHS, before command timeout in finer cases (excluded). Keep all inner nodes, add D_inner to stiffness. Vacuum inner D=U diag(m+N,|m-N|,m) U^T+N diag(0,1,0); native near f=pi use e=exp(-2a_inner), swap first two angular orders, multiply g/j part by e and subtract eN diag(0,1,0), scalar order m unchanged. This is leading local asymptotic, not an exact regular-origin certificate, and extremely small f-pi may render polar chart evaluation ill-conditioned.
R24 dx=.003125, dw=.01, native inner -8 and -12: vacuum max discrepancy .399621 and .399621; at w=.2 vacuum errors 3.8264e-5 and 3.8258e-5, at .5 .00048449 and .00048446. Native relative phase at .2 changes .314415 to -.620628; at 4 changes 3.581034 to 3.266427. Below-gap delay peaks move [.22,.43,.75] to [.25,.45,.77]; max delay 130.60 to 100.67. Unitarity/symmetry max <8.19e-13 in completed cases. Thus vacuum low-frequency calibration improves strongly, but native inner-radius phase convergence is NOT established. Do not interpret it as a physical resonance spectrum. Possible cause polar-chart cancellation at origin, unverified. Further finer Robin cases timed out, no receipt claimed. Neither absolute vacuum nor relative phase provides continuum certification. No laboratory measurement or RH-related law established.

## Reproduction delta
Extract PG97 code through assemble, remove run/main. Change mat slice to [3:,3:] and return mat(K),mat(M). In ff, add first branch if pin=='vac': return PG102 vacuum Q and vacuum mass (see exact PG102 patch), otherwise unchanged. Add PG102 U and dtn (return ds plus H1 values for open channels). Imports scipy.sparse.csc_matrix, scipy.sparse.linalg.spsolve, scipy.signal.find_peaks. Executed core:
~~~python
def calc(K,M,w,R,N,m):
 ds,hs=dtn(w,R,N,m)
 D=U@np.diag(ds)@U.T+np.diag([0,N,0])
 ii=np.arange(K.shape[0]-3,K.shape[0])
 B=csc_matrix((D.ravel(),(np.repeat(ii,3),np.tile(ii,3))),shape=K.shape)
 q=np.sqrt(ds.imag[:len(hs)]); C=U[:,:len(q)]*q
 F=np.zeros((K.shape[0],len(q)),complex);F[-3:]=C
 Y=spsolve(K-w*w*M-B,F)
 S=-np.eye(len(q))-2j*C.T@Y[-3:]
 P=np.diag(np.conj(hs)/abs(hs));S=P@S@P
 assert np.linalg.norm(S.conj().T@S-np.eye(len(q)))<1e-7
 assert np.linalg.norm(S-S.T)<1e-7
 return S
def sweep(R,dx,inner,dw,pin):
 N=m=3;lam=.7
 sol=background(N,lam,inner,R)
 K,M=assemble(sol,N,lam,m,R,dx,inner,pin)
 K0,M0=assemble(sol,N,lam,m,R,dx,inner,'vac')
 W=np.r_[np.arange(.2,1-dw/2,dw),np.arange(1+dw,4+dw/2,dw)]
 D=[];vac=[]
 for w in W:
  S=calc(K,M,w,R,N,m);S0=calc(K0,M0,w,R,N,m)
  D.append(np.linalg.det(S0.conj().T@S))
  vac.append(np.linalg.norm(S0-np.eye(len(S0))))
 D=np.array(D)
 for idx in [np.where(W<1)[0],np.where(W>1)[0]]:
  ww=W[idx];ph=np.unwrap(np.angle(D[idx]));delay=np.gradient(ph,ww)
  peaks,_=find_peaks(abs(delay),prominence=.5)
  print(ww[peaks],ph[[0,-1]],max(abs(delay)))
 return W,D,vac
~~~
dtn hs=[hankel1(m+N,w*R),hankel1(abs(m-N),w*R)] plus hankel1(m,R*sqrt(w*w-1)) above gap. Cases as listed. Compare complex determinants at exactly matched frequencies with tolerance 1e-8, report RMS and max. For Robin variant remove all slicing from mat; add the specified D_inner via same sparse 3x3 embedding at ii=arange(3), using e from sol.sol(inner)[2]; use same outer traction. Combined replay delta not independently rerun as a package. Local scripts executed both commands, with second timing out after two complete rows. No post-hoc changes to reported failed convergence.

## RESUME HERE / manager handoff
Do not optimize source again. Before interpreting phases as logarithmic organization, reformulate origin regularity in nonsingular Cartesian tangent variables or analytically factor r^|m±N|, and certify vacuum delay convergence with a uniform radial mesh or higher-order elements. Then test the source-independent w*dtheta/dw versus log w only after converged phase derivative; require predeclared scale prediction and independent physical controls. The current material family has not produced an autonomous arithmetic spectrum. P1/G1 open; no substantive fundamental discovery notification.
