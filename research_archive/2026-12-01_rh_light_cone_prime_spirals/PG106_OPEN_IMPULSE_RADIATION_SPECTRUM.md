# P-G106 — absolute outgoing impulse spectrum closes the driven-darkness diagnostic

2026-12-06. Finite frequency-domain experiment, PHYSICAL IDENTIFICATION PENDING; P1/G1 OPEN. Manager handoff M106. No fundamental discovery notification.

Preflight: root AGENTS, excerpts of RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL and PRIME_GEOMETRY, live BOARD M106 tail read. Exact sources PG97 528b4f0a1a4c7e5711825f8d203960e7be556122, PG102 4cbb769d0ff651f63c8f5bffd3007f3db82d6b18, PG104 0a7b9bc6c14f205e631a57a76ac270201a2460fb, PG105 7eca7d74fe86cefe8c113d7c4e681e56de79b2c0. Full historical conversations, exhaustive archive and current CI verdict not retrieved. No claim of CI execution. No changes to prior files, board, schedules, registry or gates.

## Physical discriminator
PG105 measures finite-wall modal weights, not flux. PG104 measures signed spatial energy transfer, not frequency-resolved radiation. Here use same fixed optimized PG104 profile (no retraining), m=N=3, lambda=.7, dimensionless radius r/ell and angular frequency w=omega_phys ell/c. Keep full background inside R; vacuum Hankel exterior beyond R as PG102, with scalar evanescence below w=1. Material hypothesis is investigator-selected.

For zero initial displacement and initial velocity v, F=Mv, normalize v^T Mv=1 (initial energy 1/2). The retarded transform with exp(iwt) gives Y=(K-w²M-D(w))^-1 F, with outgoing boundary traction embedded at last node. Let a=U^T Y_last, d be diagonal vacuum traction. Real-frequency balance Im(F*Y)=sum_j Im(d_j)|a_j|². The absolute normalized radiated energy density per angular frequency is
    S_j(w)=(2w/pi) Im(d_j)|a_j|².
Derivation: real time signals have conjugate negative frequencies; the transform of velocity is -iwY (initial displacement zero), and Parseval applied to traction times velocity gives positive outgoing energy = (1/pi) integral_0^infty w sum Im(d_j)|a_j|² dw, divided by initial energy 1/2. This requires stable retarded evolution, convergence and appropriate boundary terms; any bound or dark modes must be treated separately. Real-frequency flux identity itself is exact for reciprocal discrete interior at nonsingular frequencies. If the patched open operator has a nonnegative self-adjoint realization with the compact source in its form domain, its positive spectral measure obeys mu((W,infty)) <= v^T K v/W² (unit mass norm), by the spectral theorem. This is only a conditional tail bound, about .0521 at W=10 for the optimized source, not a proof of the much smaller observed quadrature deficit. No assertion of completeness, open stability theorem or continuum limit.

Falsifiable physical prediction: prepare identical spatial velocity and equal kinetic energy, then turn off the drive. Calibrated far-field probes separating the two massless angular channels (6,0) and massive scalar channel (3) should observe approximately 79.5% of the initial quadratic energy in scalar radiation and nearly all energy above 1.5 in the selected dimensionless material model. Compare equal-energy g/h-only and random coefficient controls, positive scalar pinning and radius variation. No prime, zeta, golden frequency or fitted spectrum entered the calculation. This is a material-specific prediction, not a law of nature.

## Executed receipt
Local Python NumPy/SciPy, single BLAS thread, original PG97 BVP and FE form, direct full interior solves (no Schur elimination needed). PG105 frozen A coefficients, controls mass-orthonormalized independently per grid, same seeded Gaussian coefficients; not exactly PG104's frozen random physical profiles. Grid .001,.005,.01, uniformly .02 or .01 through 6, extra points near scalar threshold (.99,.995,.999,1,1.001,1.005,1.01), .05 steps through 10; rounded to 10 digits and deduplicated. Five completed configurations, 2242 frequency solves / 15694 source RHS. All pointwise nonnegative flux and relative source/flux balance assertions passed (maximum 1.074e-12). First command timed out while attempting a finer R48 .0015625 configuration, after two completed rows; that incomplete case excluded. A second command completed radius R36 and pinning controls. No unexecuted convergence assertion claimed.

Rows (R,dx,pin,dw; total radiated fraction through 10 for optimized; channel fractions; cumulative optimized fraction at .9,1.5,2,3,6; peak):
- 24,.00625,none,.02: .999993501673; [.07237611336,.13230613362,.79531125469]; [2.6648255e-11,.00190986694,.25675015825,.95329686171,.99946163840]; 2.10
- 24,.003125,none,.01: .999993850732; [.07238336176,.13236204237,.79524844660]; [2.7301724e-11,.00190135753,.25664859375,.95330724096,.99946236939]; 2.09
- 36,.004,none,.02: .999993768261; [.07286478419,.13337955633,.79374942774]; [2.4707759e-11,.00191017780,.25668665890,.95330907703,.99946220778]; 2.08
- 24,.00625,power,.02: .999993498278; [.07321730579,.13136822690,.79540796559]; [2.2000829e-7,.00182696272,.25138987055,.95342305778,.99945775156]; 2.10
- 24,.00625,random,.02: .999993499834; [.07319053029,.13155916788,.79524380167]; [2.3920449e-7,.00182220371,.25124307761,.95336809184,.99945813391]; 2.10

Finest completed R24 total for seven columns [optimized,g,h,random1..4]: [.999993850732,.999970536064,1.000000036966,.999968823659,.999976330646,.999989783153,.999952043646]. At coarse R24 total controls ranged .99841745..1.00034331. Slight overshoot is numerical quadrature/approximation error, not energy creation. R24 fine optimized cumulative at .2,1,4: [2.2381466e-13,1.49670734e-9,.99378760399]. RMS² optimized 5.20976008619. Across five completed configurations, optimized fraction radiated above 1.5 through 10 >.99808 by subtraction; scalar channel .79375.. .79541. This is consistent with PG105 finite-wall modal tail >.9975, and PG104 time-domain signed flux. Not an independent time-domain measurement of spectrum. No actual frequencies above 10 integrated; quadrature below .001 omitted. No certification of missed narrow peaks, exact total radiation, trapped fraction, tail cutoff, or continuum convergence. The radius comparison changes dx as well. The .9 leakage is sensitive to pinning and mesh; no exact zero. Actual finite-band radiation distribution is broad with a peak near 2.1, not evidence of logarithmic arithmetic frequencies. No fundamental RH-related physical law; no novel literature-priority claim.

## Replay delta
Extract PG97 Python through assemble, omit run/main; replace matrix slice [3:-3,3:-3] by [3:,3:] and return x[1:],mat(K),mat(M). Add PG102 dtn and U verbatim, with signature dtn(w,R,N,m); import cumulative_trapezoid, csc_matrix and spsolve. Use PG105 A and basis as given. The local run used algebraically identical inlined form and pp=.12*r2*(1+r2/4)**-2. Combined replay below not separately rerun. Five cases listed, excludes timed-out one.

~~~python
from scipy.integrate import cumulative_trapezoid
def spectrum(R,dx,pin,dw):
 N=m=3;lam=.7;inner=-8
 x,K,M=assemble(background(N,lam,inner,R),N,lam,m,R,dx,inner,pin)
 P=basis(x)
 C=np.linalg.inv(np.linalg.cholesky(P.T@(M@P))).T
 rng=np.random.default_rng(104)
 V=P@np.column_stack([A,np.eye(9)[:,0],np.eye(9)[:,2],C@rng.normal(size=(9,4))])
 V/=np.sqrt(np.sum(V*(M@V),axis=0));F=M@V
 ii=np.arange(K.shape[0]-3,K.shape[0]);err=0.;out=[]
 W=np.unique(np.round(np.r_[.001,.005,.01,np.arange(dw,6+dw/2,dw),.99,.995,.999,1,1.001,1.005,1.01,np.arange(6.05,10.001,.05)],10))
 for w in W:
  ds=dtn(w,R,N,m);D=U@np.diag(ds)@U.T+np.diag([0,3,0])
  B=csc_matrix((D.ravel(),(np.repeat(ii,3),np.tile(ii,3))),shape=K.shape)
  Y=spsolve(K-w*w*M-B,F);far=U.T@Y[-3:]
  flux=ds.imag[:,None]*abs(far)**2;src=np.imag(np.sum(F*Y,axis=0))
  err=max(err,np.max(abs(src-flux.sum(0)))/max(1e-20,np.max(abs(src))))
  assert np.min(flux)>-1e-12
  out.append(2*w/np.pi*flux)
 out=np.array(out);I=cumulative_trapezoid(out,W,axis=0,initial=0);J=I.sum(1)
 assert err<1e-6
 print('CASE',R,dx,pin,dw,'freqs',len(W),'ledger',err,'total',J[-1].tolist(),'opt channels',I[-1,:,0].tolist(),'opt cumulative',[(a,float(J[np.argmin(abs(W-a)),0])) for a in [.2,.9,1,1.5,2,3,4,6,10]],'opt peak',W[np.argmax(out[:,:,0].sum(1))],'RMS2',np.sum(V*(K@V),axis=0).tolist(),flush=True)
 return W,out,I
if __name__=='__main__':
 for c in [(24,.00625,'none',.02),(24,.003125,'none',.01),(36,.004,'none',.02),(24,.00625,'power',.02),(24,.00625,'random',.02)]:spectrum(*c)
~~~

## RESUME HERE / manager handoff
Accept frequency-resolved outgoing response and approximate absolute energy closure, not exact radiation completeness. No further dark-profile optimization; the original apparent storage mechanism is already explained. Next discriminate true arithmetic organization from ordinary cavity/continuum density: use source-independent scattering eigenphase or spectral shift relative to the vacuum, calibrated on uniform/power/random control backgrounds, vary outer radius and physical frequency resolution. Derive what a log-frequency or prime hierarchy would predict in that observable before inspecting output; no zeta spectrum inputs. P1/G1 open. No substantial fundamental discovery or decisive broad falsification; no notification.
