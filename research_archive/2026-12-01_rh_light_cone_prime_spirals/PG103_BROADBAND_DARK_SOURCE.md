# P-G103 — fixed broadband source versus frequency-local radiation null

2026-12-06. Exact discrete identities; finite numerical evidence; PHYSICAL IDENTIFICATION PENDING; P1/G1 OPEN. Manager handoff M103. No fundamental discovery notification.

Preflight: AGENTS a45bff80 read, BOARD 4aeb9bfb tail M103, state 91e1c96f, log/protocol/continuity excerpts, PRIME_GEOMETRY c633efb8, PG97 68481d2e source, PG102 exact commit 4cbb769d0ff651f63c8f5bffd3007f3db82d6b18 diff. CI summary e68e7c69 run 47588908928 predates this experiment, not certification. Earlier full discussion transcripts and exhaustive historical archive not recovered. PG102 proved rank loss below scalar gap, not autonomous dark modes. Here retain actual coupled background to R, then patch vacuum. No edits to old evidence, board, gates, registry or schedules.

## Exact discriminator

Take PG97 reciprocal three-component M,K and PG102 vacuum outgoing traction D at outer R. Solve A(w)V=F, A=K-w²M-D, with real compact source matrix F=M P, P^T M P=I. Let H(w)=diag(sqrt(Im d_i)) U^T V_boundary restricted to the two propagating channels below gap w=1. Then Q=H*H=Im_H(F^T A^{-1}F), from the imaginary part of the forced equation. Since A and its inverse are complex symmetric and F is real, Q is real symmetric (up to numerical error). Rank <=2. At any nonsingular individual frequency a real dark combination exists if dimension of source space >2. No inference to autonomous confinement follows.

For fixed real coefficients c, ||c||=1, the relative radiation diagnostic is q(w,c)=||H(w)c||²/tr Q(w), where tr Q>0. This is radiated flux relative to summed flux of all mass-normalized basis sources at that frequency, NOT a fraction of injected energy, nor an absolute power or time-domain retained energy. Physical outgoing power is w/2 times the unnormalized flux in the normalized action units. Dimensional frequency is w*c_wave/ell.

For strictly positive sample weights, the minimum average diagnostic is smallest eigenvalue of the averaged Q/tr Q, equivalently squared smallest singular value of stacked normalized H (real and imaginary rows for real c). The nullspace is intersection of the single-frequency nullspaces, since each term is nonnegative. In a continuum interval with positive weight and continuous H, vanishing integral is equivalent to H(w)c=0 everywhere on that interval. For the finite patched FE system the unweighted outgoing massless amplitude U^T V_boundary is locally holomorphic near each nonsingular positive subgap frequency (choose local analytic branches of Hankel and scalar modified Bessel DtN). If identically zero on an interval, identity theorem extends the zero to the connected analytic sheet wherever the transfer is defined. This is a necessary condition, not proof of no dark source: exact invariant closed-channel subspaces can satisfy it. A numerically positive sampled singular value is evidence only, not a certified full-rank lower bound or continuum obstruction. Source coefficients are frequency independent but optimized using the model; they are not spontaneously selected.

Falsifiable experiment: independently drive real compact profiles with the same temporal envelope and fixed relative amplitudes, measure both massless outgoing powers at each frequency, compare with frequency-local optimized drives, a basis-drive reference and withheld frequencies. A dark point need not remain dark under a frequency sweep. A rank-deficient transmission at every frequency is insufficient to infer a dark band. Distinguish broadband forcing from autonomous release and absolute power from trace-normalized power. No RH inputs.

## Executed receipt

Local Python/NumPy/SciPy, OPENBLAS_NUM_THREADS=1. N=m=3, lambda=.7, inner=-8. Full coupled Hessian from PG97, linear FE 2 point Gauss, R48/96, vacuum DtN at outer radius only. Compact p=max(0,1-z²)^4, z=(x-log3)/log3, support 1<r<9. Source columns p*z^k in each chart component, mass orthonormalized, k=0,..,profiles-1 (3,6,9 columns). 41 uniform frequencies .2 to .9, alternating 21 training and 20 withheld. Extra 8 withheld .025,.05,.1,.15,.925,.95,.975,.99. Seven initial cases (287 frequency evaluations), six expanded checks (294 evaluations), four repeated expanded SVD checks (196 evaluations), total 777 frequencies including repeated cases; 5199 source RHS (initial 5*41*3+41*6+41*9=1230; expanded 49*(3+6+9+9+9+9)=2205; SVD 4*49*9=1764). All programmed per-run assertions passed. Maximum relative forced matrix ledger error 8.567e-13; single-frequency minimum eigenvalues absolute <=2.53e-16 after normalization. SVD and Gram checks agree within 1e-14 absolute, directly evaluating squared transmitted amplitude avoids cancellation in tiny eigenvalue. No global error bound, no CI run.

Train/withheld average trace-normalized flux (unit real source):
- 3 columns native R48 dx .0125: .000500637/.000509448
- 3 columns native R48 dx .00625: .000501113/.000509344; R96 same dx .000501683/.000508627
- 3 columns power/random R48 dx .00625: .000495584/.000503614 and .000495411/.000503467
- 6 columns native R48 dx .00625: 1.665843e-8/1.575742e-8
- 9 columns native R48 dx .00625: direct SVD 1.369579e-11/1.071268e-11
- 9 columns native R96 dx .003125: 1.366892e-11/1.067865e-11
- 9 columns power/random R48 dx .00625: 1.185473e-11/9.290222e-12 and 1.190672e-11/9.329695e-12.

At midpoint .55 a local optimum radiates at roundoff but for 3 columns its fixed vector average on withheld in-band frequencies is .157454 (native R48 fine). For 9 columns the broadband SVD fixed source's maximum over all 49 samples is 1.677732e-8 (native R48) and 1.676773e-8 (R96 fine); largest at .99, outside training, about three orders larger than in-band average. Power/random maxima 1.624691e-8/1.622719e-8. In-band average agrees under combined radius/mesh refinement within 0.4%, but optimized coefficients recomputed per grid and control; no frozen-vector cross-grid test. Single-frequency nullspace dimension increases with profile count, so arbitrary midpoint eigenvector comparisons for 6/9 columns are not invariant. The 3-column dark direction is not generally constant; richer compact drives can approximate dark bands exceptionally well without any established exact null, spontaneous selection or arithmetic spectrum. This is a model-specific control result, not fundamental physical discovery or falsification of broad RH hypothesis.

Limitations: selected material law, couplings, profiles, frequency grid and diagnostic; finite outer patch and inner boundary; no true continuum certification; no autonomous broadband release, energy fraction, or laboratory measurement; no exact lower bound or bandwidth-uniform guarantee. No prime statistics emerged or were encoded. Relative flux can be small because drive couples weakly to all radiation, not because it stores energy. Next test a fixed physical initial displacement/velocity from these optimized profiles under free evolution, measure positive full energy if stable, and compare to independently normalized nonoptimized controls. Do not infer storage from forced darkness.

## Replay (delta, consolidated package not separately rerun)

Extract Python block of PG97_COMPACT_QUADRUPOLE_GROWTH.md, keep through assemble, omit def run onward. In assemble remove last-node Dirichlet exclusion: mat slice [3:-3,3:-3] -> [3:,3:], return x[1:],mat(K),mat(M). Add following imports and code. This is the final SVD script logic with initial/expanded cases represented by W and svd options. All three separate local scripts were executed; this consolidated replay has not been independently rerun.

~~~python
from scipy.special import hankel1,h1vp,kve
from scipy.sparse import csc_matrix
from scipy.sparse.linalg import spsolve
from scipy.linalg import eigh
U=np.array([[1,1,0],[1,-1,0],[0,0,np.sqrt(2)]])/np.sqrt(2)
def dtn(w,R,N,m):
 z=w*R;ls=[m+N,abs(m-N),m];ds=[z*h1vp(l,z)/hankel1(l,z) for l in ls[:2]]
 z=R*np.sqrt(1-w*w);ds.append(-z*(kve(m-1,z)+kve(m+1,z))/(2*kve(m,z)))
 return np.array(ds)
def run(m,R,dx,pin,profiles,extra=False,svd=False):
 N=3;lam=.7;inner=-8;sol=background(N,lam,inner,R);x,K,M=assemble(sol,N,lam,m,R,dx,inner,pin)
 z=(x-np.log(3))/np.log(3);p=np.maximum(0,1-z*z)**4
 P=np.zeros((len(x)*3,3*profiles))
 for k in range(profiles):
  for j in range(3):P[j::3,3*k+j]=p*z**k
 G=P.T@(M@P);P=P@np.linalg.inv(np.linalg.cholesky(G)).T;F=M@P
 assert np.linalg.norm(P.T@(M@P)-np.eye(3*profiles))<1e-9
 ii=np.arange(K.shape[0]-3,K.shape[0]);W=np.linspace(.2,.9,41)
 if extra:W=np.r_[W,[.025,.05,.1,.15,.925,.95,.975,.99]]
 Qs=[];Hs=[];err=0;null=0
 for w in W:
  ds=dtn(w,R,N,m);D=U@np.diag(ds)@U.T+np.diag([0,N,0]);C=csc_matrix((D.ravel(),(np.repeat(ii,3),np.tile(ii,(1,3)).ravel())),shape=K.shape)
  V=spsolve(K-w*w*M-C,F);far=U.T@V[-3:,:];H=np.sqrt(ds.imag[:2])[:,None]*far[:2,:];Q=H.conj().T@H
  work=(F.T@V-(F.T@V).conj().T)/(2j);err=max(err,np.linalg.norm(Q-work)/max(1e-15,np.linalg.norm(Q)));assert err<1e-6
  Hs.append(H/np.sqrt(np.trace(Q).real));Q=Q/np.trace(Q).real;ev=np.linalg.eigvalsh(Q);null=max(null,abs(ev[0]));Qs.append(Q)
 Q=np.array(Qs);train=Q[:41:2].mean(0);test=Q[1:41:2].mean(0);er,vr=eigh(train.real);ec,vc=eigh(train);a=vr[:,0];b=vc[:,0];worst=max(np.real(np.einsum('i,wij,j->w',a,Q,a)))
 assert er[0]>-1e-10 and ec[0]>-1e-10 and null<1e-12
 if svd:
  Hs=np.array(Hs);A=Hs[:41:2].reshape(-1,3*profiles)/np.sqrt(21);_,ss,vt=np.linalg.svd(np.vstack([A.real,A.imag]),full_matrices=False);c0=vt[-1];pred=np.sum(abs(Hs@c0)**2,axis=1)
  assert abs(ss[-1]**2-er[0])<1e-14;assert abs(pred[1:41:2].mean()-a@test.real@a)<1e-14
  print('direct SVD',ss[-1]**2,pred[1:41:2].mean(),pred.max(),flush=True)
 mid=20;e,v=eigh(Q[mid].real);c=v[:,0]
 print('case',m,R,dx,pin,profiles,'minreal',er[0],'mincomplex',ec[0],'heldreal',a@test.real@a,'heldcomplex',np.real(b.conj()@test@b),'maxreal',worst,'midreal',e[0],'midheld',c@test.real@c,'outer',np.real(np.einsum('i,wij,j->w',a,Q[41:],a)).tolist(),'ledger',err,'null',null,flush=True)
if __name__=='__main__':
 initial=[(3,48,.0125,'none',1),(3,48,.00625,'none',1),(3,96,.00625,'none',1),(3,48,.00625,'power',1),(3,48,.00625,'random',1),(3,48,.00625,'none',2),(3,48,.00625,'none',3)]
 expanded=[(3,48,.00625,'none',1),(3,48,.00625,'none',2),(3,48,.00625,'none',3),(3,96,.003125,'none',3),(3,48,.00625,'power',3),(3,48,.00625,'random',3)]
 for c in initial:run(*c)
 for c in expanded:run(*c,extra=True)
 for c in expanded[2:]:run(*c,extra=True,svd=True)
~~~

## RESUME HERE / manager handoff

Rank-loss vs fixed broadband source addressed. No exact dark band established. Strong approximate suppression by expanding compact source space persists under controls; this is not an intrinsic stability diagnostic. Next free release of independently prepared fixed shapes, with positive energy ledger and outward radiation, and source cross-grid freeze. No user notification.