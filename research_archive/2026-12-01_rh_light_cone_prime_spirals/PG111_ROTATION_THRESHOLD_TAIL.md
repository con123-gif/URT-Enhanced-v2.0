# P-G111 — Exact rotational zero-energy solution and massless continuum tail
2026-12-06. Exact continuum bulk identity; finite numerical evidence; PHYSICAL IDENTIFICATION PENDING. P1/G1 OPEN. Manager handoff M111+. No fundamental-discovery notification.

Preflight: read root AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, PRIME_GEOMETRY c633efb8 and BOARD c1f23b84 (M111 tail, retain open traction). CI summary 6d6767a9 (run 47629742142, 09:08:08 UTC, predates this work). Exact source commits PG97 528b4f0a1a4c7e5711825f8d203960e7be556122, PG108 717f91afb6a7d2aa891b26c5a8fc439cdf0221f6, PG110 db394a012a315f6b92192c6769a3bf28bad542db. PG110 established two local poles and a growing relative late residual; this run investigates the continuum, not another fit. Full historic transcripts, exhaustive archive/closure ledgers not recovered. No old gates, workflows, board or schedule edits.

## Exact bulk threshold mechanism
Use PG108 regularized form with N=m=3, x=log(r/ell), s=sin f, c=cos f, v=f', b=a', e=exp(-2a), k=lambda N² exp(-2x). The background satisfies (e+k s²)v'=e N² s c+2ebv+2k s²v-k s c v². Let r0=(g,j,h)=(1,-c,0), with derivatives (0,sv,0). This is an infinitesimal target rotation, not a localized finite-norm normal mode. Directly polarize the PG108 stiffness form with r0. All g, g' and h coefficients cancel (use cos(2f)=2c²-1 and s²+c²=1). The only coefficients are j' : (e+k)sv and j : e c(N²-Vj), where Vj=(v'-2bv)c/s-v² (use the nonsingular version at endpoints). Their Euler equation follows exactly:
s*[e c(N²-Vj)-((e+k)sv)'] =
e N² sc-(e+k s²)v'+2ebv-k sc v²+2k s²v = 0.
Thus r0 solves the homogeneous static bulk system for arbitrary background satisfying that ODE, with no use of RH or fitted spectrum. Scalar-only power/random pins preserve it because h=0. As r approaches 0, g=j=1; as r approaches infinity, g=-j=1, i.e. the order-zero massless channel. It is regular at origin and bounded at infinity, not square integrable (M norm grows with area). The exact infinite-plane statement assumes a regular decaying background with those asymptotic limits, not just the finite BVP. This does NOT prove absence of additional threshold modes or stability.

## Low-frequency response
Set A(w)=K-w²M-E D(w) E^T, retarded exp(-i w tau). For real 0<w<1, Im G=F^T A^(-1)* E Im(D) E^T A^(-1)F for real F, G=F^T A^-1 F; the star here means conjugate transpose of the inverse. Eliminating all unknowns other than the normalized order-zero boundary trace at w=0 with its traction set to zero gives real scalar q, static lift u with unit trace, and a=F^T u. Assumes eliminated block invertible. Exact Schur reduction at fixed finite R, freezing remaining traction and interior at zero frequency, gives imaginary response a a^T Im d0/|q-d0|². Here d0=z H0'(z)/H0(z), z=wR. From J0 and Y0 series, d0~1/(L-i pi/2), L=log(z/2)+EulerGamma; the leading density is (pi/2) a a^T / [(1-q L)²+(pi q/2)²]. Order-six radiation is higher order and massive channel closed. The frozen formula is not exact at nonzero w; errors are measured below. In particular the exact zero-resonance q=0 case yields finite threshold Im G=pi a a^T/2. A nonzero positive q suppresses it logarithmically as w->0, with extremely nonuniform crossover in q. Finite-R vacuum matching and FE error give spurious small nonzero q; never infer asymptotic law by taking w->0 before the continuum and exterior limits.

The positive-spectrum sine response to initial velocity is (2/pi) integral sin(w tau) Im G(w) dw, subject to the usual retarded spectral representation and any bound-state terms. For a smooth compact low-frequency cutoff, threshold constant gives a a^T/tau by integration by parts if remaining derivative integrable (Riemann-Lebesgue); this is a conditional prediction of the low-frequency contribution only, not global pole/tail completeness. Vacuum already has an order-zero constant and same inverse-time power. For the native candidate the amplitude is set by projection onto r0 normalized by sqrt(2), not by fitting ringdown. Symmetry-breaking positive pin on g²+j² is a discriminating control. No zeta data enters.

## Executed local receipts
NumPy/SciPy, OPENBLAS_NUM_THREADS=1. Native N=m=3, lambda=.7; same compact three PG110 velocity/readout profiles, same PG108 hybrid assembly, same scalar pins. 7 frequency configurations x 8 frequencies (1e-2,1e-3,1e-4,1e-5,1e-6,1e-8,1e-10,1e-12) = 56 complex-frequency-real-axis solves, 168 RHS, plus 7 static reductions. Max radiation optical identity relative discrepancy 7.30e-13. At w<=1e-4 all frozen-response relative discrepancies <=7.96e-5; at w=1e-2 they are 0.105–0.183, so not a broadband approximation. Native R24 dx .0125 G11 imaginary at 1e-4,1e-8,1e-12: .7729607008,.7714758314,.7699942236; R36 dx .0125: .7736464668,.7732071451,.7727671764. Vacuum R24 .0125: 1.126024682,1.126024693,1.126024693. Power/random native almost identical. No extrapolated certified limit.

Static reductions in additional script (10 completed). q, lift relative error vs analytic r0 on .25<=r<=5.5, and source projections a:
R24 dx .025 native q=.0001761803490, a=(.702140073,.894610460,-.000035319634) (first script);
R24 dx .0125 native q=.0001045751089, err=6.6023e-5, a=(.701937106,.894665291,-8.8314e-6);
R24 dx .00625 native q=.0000866685516 (first script);
R36 dx .0125 native q=.0000309176455 (first script);
R48 dx .00625 native q=.0000072202441, err=2.0609e-5, a=(.701874185,.894663532,-2.2080e-6).
R24/R48 vacuum q=-1.31e-11/-7.49e-11 (roundoff), err 3.83e-11/3.22e-10.
R24/R48 scalar power and random pins preserve q and rotation error to displayed precision.
R24/R48 symmetry-breaking pin (add existing pp*(g²+j²), pp=.12*r²/(1+(r/2)²)²) q=.116110732/.108512657, err=.489389/.525778; a=(.33450434,.43970553,-.06430181)/(.30941663,.40677318,-.05948115). q depends on exterior radius even for pin, so do not treat it as a radius-independent parameter. Analytic zero-mode overlap for native R48: (.701889543,.894679594,0).

Independent conservative midpoint release, native R360 and R400, dx .025 dt .2, three velocities each, to tau=320. All energy assertions passed, max relative error 1.72e-13. For window [lo,hi] use normalized sin²(pi*(tau-lo)/(hi-lo)) weights and measure average tau*F^T u(tau). R360 diagonal 11/22/33 and offdiagonal 12:
80–120: .62571747,.99717396,-.01640485,.78818135
160–220: .51068277,.83308967,.00095451,.65270834
240–320: .494906478,.802967737,.000106872,.630193129
R400 last window .494906478,.802967737,.000106872,.630193128; agreement at reported digits. Predicted continuum threshold coefficients from R48 analytic rotation: .4926489,.8004516,0,.627966 (products, approximate); late average close to prediction, not a fitted slope. Scalar offdiagonals also small in last window (~.00024,.00038). One fine time-domain run exceeded the execution limit, and remaining vacuum, power/random and breaking-pin time controls did not execute in this batch. Do not report them as measured. Static controls and earlier frequency controls did complete. No independent time refinement in this cycle; PG110 time-refinement was only to 160. This is evidence for ordinary symmetry-enabled continuum tail, not full branch-cut reconstruction nor new fundamental law.

## Reproduction delta
Extract PG97 background and PG108 hybrid grid/form/assembly, return x,emb(K,D,0),M without endpoint slicing. Use PG110 profiles and traction, for massive use stable kve ratio. All static and frequency evaluations use inner=-12. Add to PG108 form after scalar pin: if pin=='break': Q+=pp*(g*g+j*j). Vacuum returns before pins. The following reproduces the executed operations; consolidated delta not independently replayed.

~~~python
# imports numpy as np, scipy.sparse.linalg.splu, scipy.special hankel1,h1vp,kve
# N=m=3; lam=.7; use PG108 U and emb; background signature (N,lam,inner,R).
def tr(w,R):
 z=w*R;ds=[z*h1vp(l,z)/hankel1(l,z) for l in [6,0]]
 z=R*np.sqrt(1-w*w);ds.append(-z*(kve(2,z)+kve(4,z))/(2*kve(3,z)))
 return np.array(ds)
def static(R,dx,pin):
 sol=background(N,lam,-12,R);x,K,M=assemble(sol,N,lam,m,R,dx,-12,pin)
 F=M@profiles(x,M);D=U@np.diag([-6,0,tr(1e-10,R)[2].real])@U.T
 A=emb(K,-D,K.shape[0]-3);C=A[:-3,-3:].toarray();Y=splu(A[:-3,:-3].tocsc()).solve(C)
 S=U.T@(A[-3:,-3:].toarray()-C.T@Y)@U;ind=[0,2]
 q=S[1,1]-S[1,ind]@np.linalg.solve(S[np.ix_(ind,ind)],S[ind,1])
 v=np.zeros(3);v[1]=1;v[ind]=-np.linalg.solve(S[np.ix_(ind,ind)],S[ind,1]);v=U@v
 u=np.r_[-Y@v,v];a=F.T@u
 rot=np.column_stack([np.ones(len(x)),-np.cos(sol.sol(x)[0]),np.zeros(len(x))]).ravel() if pin!='vac' else np.tile(U[:,1],len(x))
 rot/=U[:,1]@rot[-3:];mask=np.repeat((np.exp(x)>=.25)&(np.exp(x)<=5.5),3)
 print('ROT',R,dx,pin,q,a,F.T@rot,np.linalg.norm((u-rot)[mask])/np.linalg.norm(rot[mask]))
 return x,K,M,F,q,a
for R,dx,pin in [(24,.025,'none'),(24,.0125,'none'),(24,.00625,'none'),(36,.0125,'none'),(24,.0125,'power'),(24,.0125,'random'),(24,.0125,'vac')]:
 x,K,M,F,q,a=static(R,dx,pin)
 for w in [1e-2,1e-3,1e-4,1e-5,1e-6,1e-8,1e-10,1e-12]:
  ds=tr(w,R);A=emb(K-w*w*M,-U@np.diag(ds)@U.T,K.shape[0]-3)
  X=splu(A.astype(complex).tocsc()).solve(F.astype(complex));G=F.T@X;Bnd=U.T@X[-3:]
  rad=Bnd.conj().T@np.diag(ds.imag)@Bnd
  err=np.linalg.norm(G.imag-rad.real)/max(np.linalg.norm(rad),1e-30);assert err<1e-6
  d=ds[1];pred=np.outer(a,a)*d.imag/abs(q-d)**2
  print('LOW',w,G.imag[0,0],pred[0,0],np.linalg.norm(G.imag-pred)/np.linalg.norm(G.imag),err)
for pin in ['none','vac','break','power','random']:
 for R,dx in [(24,.0125),(48,.00625)]:static(R,dx,pin)
def ring(R,dx,dt,pin):
 sol=background(N,lam,-12,R);x,K,M=assemble(sol,N,lam,m,R,dx,-12,pin)
 x=x[:-1];K=K[:-3,:-3];M=M[:-3,:-3]
 P=profiles(x,M);F=M@P;u=np.zeros_like(P);v=P.copy()
 A=splu((M+dt*dt/4*K).tocsc());B=M-dt*dt/4*K;E0=np.sum(v*(M@v),axis=0)/2;ts=[];ys=[];err=0
 for j in range(round(320/dt)):
  vn=A.solve(B@v-dt*(K@u));u+=dt*(v+vn)/2;v=vn
  if (j+1)%round(1/dt)==0:
   ts.append((j+1)*dt);ys.append(F.T@u)
   E=(np.sum(v*(M@v),axis=0)+np.sum(u*(K@u),axis=0))/2;err=max(err,np.max(abs(E/E0-1)))
 assert err<1e-7
 ts=np.array(ts);ys=np.array(ys);print('RING',R,dx,dt,pin,err)
 for lo,hi in [(80,120),(160,220),(240,320)]:
  mask=(ts>=lo)&(ts<=hi);t=ts[mask];w=np.sin(np.pi*(t-lo)/(hi-lo))**2
  print('AVERAGE',lo,hi,(np.sum((t*w)[:,None,None]*ys[mask],axis=0)/sum(w)).ravel())
for c in [(360,.025,.2,'none'),(400,.025,.2,'none')]:ring(*c)
# original subsequent fine case (360,.0125,.1,'none') timed out; later cases unexecuted.
~~~

Limitations: approximate exterior match and origin, finite R, investigator-selected lambda, pin strength, profiles and windows, finite floating point, no proof of global spectral representation for native exact exterior, no continuum certification or independent replay, no lab validation. Exact rotation bulk identity is distinct from a finite-matrix null claim. No arithmetic emergence. Next: run separately budgeted native and symmetry-breaking time controls with comparable radius and mesh, calculate low-frequency continuum contribution without extending pole fit, isolate massive threshold. Manager should audit identity and limiting assumptions. Previous research/schedules unchanged. No user notification.