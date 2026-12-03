# PSI32 — 2026-12-03 — local many-mode escape/return: preparation changes the critical exponent

Preflight: root AGENTS 8db0201d, CONTINUITY_PROTOCOL 61459cfd, manager BOARD 65c0c9fb (M39 latest), SPIRAL_INTERACTIONS 63cdcb79 (through PSI21 in fetched main file), PSI31 commit e9a4438fc02f6f1bf59a3667c4aa6b010b7a7d5f and supplied PSI23–31 summaries. M39 explicitly assigns many-channel escape/return with independently calibrated rates. This is not another saddle, frozen Coulomb probe, parity threshold, or commensurate delay network. Dedicated AGENTS absent; complete historical conversations and all auxiliary peer notes not retrieved. Related monitored quantum walk and resonance-width literature: Friedman, Kessler and Barkai, Phys Rev E 95 032141 (2017), https://doi.org/10.1103/PhysRevE.95.032141 (projective protocol, different from continuous weak escape here); https://arxiv.org/abs/2609.10510 (long-range monitored walk, abstract). No literature priority claim.

## Exact joint escape/return identity

A local N-mode passive waveguide or resonator chain has Hermitian nearest-neighbor matrix H, nonzero real bonds J_j, real onsite detunings d_j. In units of a reference hopping frequency J and time 1/J, let a single end port P=|1><1| couple to an empty broadband output continuum at calibrated power decay rate gamma>0. In the Markov/rotating-wave approximation, A=-iH-gamma P/2, K(t)=exp(At). The internal norm loss d||K(t)v||²/dt=-gamma ||P K(t)v||² is exactly accounted for by the outgoing flux. This is a passive open subsystem, not frictional energy creation: a Hermitian one-excitation Hamiltonian with a continuum and reciprocal coupling produces this Markov equation in the wide-band idealization. Full finite-band memory/backreaction not modeled; norm is excitation number, proportional to energy only within a narrow carrier band. No arithmetic input, imposed log-time grid, frequency fit or drive. Use physical carrier/relative bandwidth and independent calibration of output loss if implementing.

Two experimentally distinct preparations with identical unit initial norm: a uniformly random single-site excitation (density I/N) and a coherent excitation at the coupling site P. Let B(t)=Tr(K K†)/N and R(t)=Tr(K P K†). Both are internal surviving excitation fractions, not amplitudes. Because A commutes with K, differentiation gives

d(K K†)/dt=K(A+A†)K†=-gamma K P K†.
Thus B'(t)=-gamma R(t)/N EXACTLY, irrespective of spectral spacings or nonnormality. The same derivative evaluated by the other order is -gamma Tr(P K K†)/N, the observable output of bulk preparation. This establishes a signed interference constraint without assuming random phases; it relates two physically distinct preparations.

A has all eigenvalues strictly in the left half plane: any eigenvector with zero real eigenvalue part must have first entry zero by the norm balance; tridiagonal eigenvector recurrence then forces all entries zero. Consequently K(t)->0 and integrating the matrix identity gives integral K P K† dt=I/gamma. Port-prepared mean residence integral R=N/gamma, exactly for ALL finite irreducible chains. Bulk mean is not universal. More generally rank-r identical-rate output P and initial mixture P/r gives B'=-gamma r R/N and mean N/(gamma r) when there are no dark invariant subspaces. If dark states exist, replace N by accessible dimension for that integrated relation, not the nominal count. This rank-r statement is analytic only (numerics below rank one).

## Half power generated without arithmetic, and removed by changing preparation

For fixed finite N, H is a real irreducible Jacobi matrix, simple spectrum and boundary weights a_j=|u_j(1)|²>0, sum a_j=1. At gamma->0 eigenvalue perturbation gives A eigenvalues -i E_j-gamma a_j/2+O(gamma²), eigenvectors approach those of H. For fixed scaled time q=gamma t, diagonalization therefore gives B(q/gamma)->sum exp(-q a_j)/N and R(q/gamma)->sum a_j exp(-q a_j). No averaging postulate: the eigenbasis becomes orthonormal, so cross terms in norm vanish in this limit. The mean bulk residence satisfies gamma integral B dt -> (sum 1/a_j)/N: fixed finite N all a_j>0 and the perturbed eigenbasis is uniformly conditioned, yielding an integrable bound C exp(-q min a_j/2). All limits ordered, not uniform in N, disorder or near degeneracy.

Clean uniform chain J_j=1, d_j=0: a_j=2 sin²(pi j/(N+1))/(N+1), j=1..N. Set u=2 gamma t/(N+1). In the ordered weak coupling limit followed by N->infinity at fixed u, Riemann sums give

B_*(u)=(1/pi) integral_0^pi exp(-u sin² theta)dtheta = exp(-u/2) I0(u/2).
R_*(u)=(2/pi) integral_0^pi sin² theta exp(-u sin² theta)dtheta = -2 B_*'(u) = exp(-u/2)[I0(u/2)-I1(u/2)].

Then as u->infinity, B_*~1/sqrt(pi u), R_*~1/(sqrt(pi) u^(3/2)). Proof by local endpoint scaling theta=v/sqrt(u), sin theta~theta; dominate each half by Gaussian using sin theta>=2theta/pi on [0,pi/2]; for R use sin theta<=theta and the Gaussian second moment. These are power laws of surviving *energy fraction in the narrow-band convention*, not zeta amplitudes or RH. The same local dynamics produces half and three-halves depending only on preparation, with no logarithmic spectrum. At fixed N late survival is exponential, not the continuum law. In the clean case gamma times mean bulk residence tends to (N+1)(N+2)/6, using sum_(j=1)^N csc²(pi j/(N+1))=N(N+2)/3 (from logarithmic derivative of the sine multiplication formula). In contrast port mean gamma times residence=N exactly.

Rate perspective: boundary weight distribution is near zero proportional to a^(-1/2) in the rescaled clean chain, and weighting by injection through the same port multiplies by a, changing the exponent. More generally in a weak-loss limit with scaled rate distribution p(w)~c w^(b-1), b>0, ordinary Laplace endpoint scaling gives bulk tail proportional to q^-b, while size-biased port preparation gives q^(-b-1) if the first moment is finite and positive. Requires appropriate convergence of scaled weights and integrability, not a statement that disordered chains have any particular exponent. The exact B' relation is stronger than a fitted slope. Distinguishing escape and return is essential.

## Executed local certificate

Python NumPy/SciPy with OPENBLAS_NUM_THREADS=1. 26 final cases, seven time samples each: 4 clean sizes (32,64,128,256), four smooth power-law onsite controls and five seeded random bond/onsite controls at N=48, each with gamma=.02 and .002. Closed mode widths independently calibrated by Hermitian diagonalization. Full nonnormal propagator computed from its eigenbasis; Frobenius norm checked by separate Gram contraction; derivative checked by matrix multiplication; residence computed via continuous Lyapunov equation. Max errors: port mean relative 7.84457660e-8, absolute differential identity 1.04002940e-16, normalized Lyapunov residual 3.14303530e-6, max absolute bulk weak-loss prediction difference 7.08865053e-5, port difference .00285521589. These are finite calculations, not a uniform perturbation bound or a numerical verification of infinite-time limit. At clean N=256 gamma=.002, u=100,300,1000, B=.05287635,.02882186,.01400918 and R=.000568537,.000108852,.0000178541. Corresponding endpoint log-log slopes over u=100..1000 are -.576849 and -1.502997; bulk finite-size deficit at u=1000 is 21.50%, so do not report bulk slope as converged. At N=128 bulk deficit 43.0%. At N=256 gamma=.002 port continuum relative deviation at u=1000 is 2.41e-5. At clean N=256 gamma=.002 bulk mean/weak prediction=1.0000009862. Random controls at gamma=.002 give B(u=1000) .0207788 (seed case 1), .0194413 (2), .0197103 (3), .0134261 (4), while power-law cases range .0035661 to .0080989. These differ appreciably while exact integrated port law persists. No fit to zeta or golden ratio.

Initial certificate failed because the residual expression omitted +I in Lyapunov equation A†X+XA=-I. In exploratory run with original stronger onsite ramps (.1 amplitude, N=64), ill-conditioned narrow modes also exceeded port-mean error threshold (2.21844e-5 for p=1 gamma=.002). Final controlled experiment uses milder ramp .02 and N=48, explicitly not evidence for stronger localization; original numerical failures not erased or counted as passes. Final run corrected residual and retained thresholds. No lab or CI execution, no manager independent replay.

Reproduction of final run (standalone Python, all operations and assertions):

~~~python
import numpy as np
from scipy.linalg import eig,eigh_tridiagonal,solve_continuous_lyapunov
from scipy.special import i0e,i1e
def run(n,g,d,j,kind):
 H=np.diag(d)+np.diag(j,1)+np.diag(j,-1)
 E,U=eigh_tridiagonal(d,j);a=U[0]**2
 A=-1j*H.astype(complex);A[0,0]-=g/2
 z,V=eig(A);Vi=np.linalg.inv(V)
 R=V.conj().T@V;Q=Vi@Vi.conj().T;G=R*Q.T
 us=np.array([.1,1,10,30,100,300,1000.]);ts=us*(n+1)/(2*g)
 sb=[];sp=[];pred_b=[];pred_p=[]
 for t in ts:
  w=np.exp(z*t);B=(V*w)@Vi
  bb=np.linalg.norm(B,'fro')**2/n;pp=np.linalg.norm(B[:,0])**2
  gram=np.vdot(w,G@w).real/n;assert abs(gram-bb)<2e-10
  ff=g*np.linalg.norm(B[0,:])**2/n;assert abs(ff-g*pp/n)<2e-11
  sb.append(bb);sp.append(pp);b=np.exp(-g*a*t);pred_b.append(b.mean());pred_p.append(a@b)
 sb=np.array(sb);sp=np.array(sp);pb=np.array(pred_b);pp=np.array(pred_p)
 w=np.exp(z*ts[1]);B=(V*w)@Vi
 der=2*np.vdot(B,A@B).real/n
 trace_err=abs(der+g*np.linalg.norm(B[:,0])**2/n);assert trace_err<1e-10
 X=solve_continuous_lyapunov(A.conj().T,-np.eye(n))
 lyap=np.linalg.norm(A.conj().T@X+X@A+np.eye(n),'fro')/np.sqrt(n)
 porterr=abs(X[0,0].real*g/n-1);assert lyap<2e-5 and porterr<2e-5
 bulkmean=X.trace().real/n;weakmean=np.mean(1/a)/g
 widtherr=np.max(abs(np.sort(-2*z.real)-np.sort(g*a)))/g
 errb=np.max(abs(sb-pb));errp=np.max(abs(sp-pp));assert errb<.005 and errp<.005
 print(kind,n,g,'a range',a.min(),a.max(),'width err/g',widtherr,'sb',sb.tolist(),'sp',sp.tolist(),'weak errs',errb,errp,'portmean rel',porterr,'bulk/weak',bulkmean/weakmean,'lyap',lyap,'trace',trace_err)
 return us,sb,sp,porterr,trace_err,lyap,errb,errp
rng=np.random.default_rng(3212);rows=[]
for n in [32,64,128,256]:
 for g in [.02,.002]:
  r=run(n,g,np.zeros(n),np.ones(n-1),'clean');rows.append(r)
  u,b,p=r[:3];exactb=i0e(u/2);exactp=exactb-i1e(u/2)
  if n>=128:print('continuum',n,g,'relative',np.abs(b/exactb-1).tolist(),np.abs(p/exactp-1).tolist(),'slope',np.log(b[-1]/b[-3])/np.log(u[-1]/u[-3]),np.log(p[-1]/p[-3])/np.log(u[-1]/u[-3]))
n=48;x=np.linspace(0,1,n)
for p in [.5,1,2,4]:
 d=.02*x**p;j=np.ones(n-1)
 for g in [.02,.002]:rows.append(run(n,g,d,j,'power'+str(p)))
for k in range(5):
 d=rng.uniform(-.06,.06,n);j=rng.uniform(.98,1.02,n-1)
 for g in [.02,.002]:rows.append(run(n,g,d,j,'random'+str(k)))
print('max',len(rows),np.max(np.array([r[3:] for r in rows]),axis=0))
~~~

Physical discriminator: independently measure closed-network mode profiles and loss gamma using a single isolated end cavity; launch either equal-probability single-site pulses or identical pulse through localized end preparation (not simply inject a monochromatic beam through a port, which need not prepare P). Integrate output power and measure B and R with the same receiver, compare B'=-gamma R/N, and independently vary N, weak port coupling and detunings. Resolve finite-band/dispersion, internal dissipation, output recapture and preparation fidelity separately. An observed half-law without preparation control does not distinguish arithmetic from ordinary local band-edge physics. There is no prime selection here; rates depend on local geometry, and the weak-limit distribution has no zeta amplitude input. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped exact identities and ordered asymptotic; P1/G1 OPEN. No claim of novelty, broad RH falsification or experimental discovery.

Manager handoff: PSI32 derives an exact joint bulk escape/port return law and shows how a half exponent changes to three-halves under size-biased preparation in the SAME local dynamics. Generic random and power-law controls preserve the derivative/integral law but change finite escape statistics. The model requires a broadband passive port; it is not a general conservative field theorem. Retire further Markov rate sweeps unless board identifies a specific arithmetic discriminator; next consider finite-band reciprocal propagation and whether any exact relation persists in a return experiment with coherent recapture, after checking overlap with other scattering specialists. No changes to board, prior research, workflows, gates, or schedules. No routine notification warranted.
