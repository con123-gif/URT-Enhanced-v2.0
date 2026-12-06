# P-G110 — Source-independent pole residues predict autonomous ringdown, with a non-pole remainder
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite-model residue identity and executed comparison only. P1/G1 OPEN. Manager handoff M110+. No fundamental-discovery notification.

Preflight: read AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, PRIME_GEOMETRY c633efb8, BOARD 165ff213 (M110 tail; separate open-traction lane), CI summary 08425e73 (run 47624769482, PASS 08:09:55 UTC, predates this experiment). Exact source commits PG97 528b4f0a1a4c7e5711825f8d203960e7be556122, PG108 717f91afb6a7d2aa891b26c5a8fc439cdf0221f6, PG109 31199426e0df82b2b632920340e027ccbca825f2. PG109 supplies two mesh/radius-stable local outgoing roots but does not measure residue or free evolution; PG104-106 rejected prepared-source storage in the earlier tested configurations. Full historic transcripts, exhaustive claim/closure ledgers not recovered this run. Dedicated RH lane only, no changes to old gates, board, files, workflows or schedules.

## Derivation and physical observable
Let A(w)=K-w²M-E_B D(w) E_B^T with PG109 outgoing traction on the below-massive-threshold sheet; A is complex symmetric, not Hermitian. At an isolated simple zero w0 of A, with nonzero right null u and boundary trace v, transpose u^T is a left null. The inverse has simple-pole residue u u^T/(u^T A'(w0)u), provided the denominator is nonzero. Proof: multiply Laurent expansion by A on both sides; its leading coefficient has columns and rows in the one-dimensional null spaces; projecting the order-zero equation onto u^T fixes the scalar. Thus for real mass-normalized compact velocity profiles P, F=M P, the 3x3 reciprocal response residue is
  C = (F^T u)(F^T u)^T / [-2 w0 u^T M u - v^T D'(w0)v].
The surface derivative is essential; using a Hermitian norm or dropping it is generally incorrect. For initial displacement zero, velocity P, the retarded transform of M u''+K u=0 with convention exp(-i w t) is A(w)^(-1)F on the upper-half-plane line. For real equations the partner pole is -conj(w0) with residue -conj(C). Closing the inversion downward gives a pair contribution 2 Re[-i C exp(-i w0 tau)], with tau=ct/ell. This is a prediction of complex amplitude, frequency and decay, with no fit to the subsequently measured time trace. It is NOT the entire signal unless other poles and the non-pole integral vanish; massive and massless branch cuts may matter. Derivation assumes simple pole and analytic local traction, not global contour closure for the native untruncated tail.

## Executed local experiment
PG97 background, PG108 regularized form and hybrid grid, PG109 traction and Schur elimination. N=m=3, lambda=.7. Compact real initial velocities and same readouts P, three independent bumps (r center,width,channel)=(1.3,1,0),(2.5,1.4,1),(3.5,1.8,2), shape max(0,1-((r-center)/width)^2)^4, each normalized in M. Chosen independently of pole vectors; no excitation optimization or ringdown fitting. Reconstructed 10 roots over five configurations; two vacuum local attempts rejected (root solver went far outside neighborhood, NOT an exclusion theorem). At each accepted root, checked residue by independent circular contour quadrature of F^T A^-1 F at radius .006, 24 and 48 points (720 contour evaluations, each three RHS in addition to Schur solves). Discrete winding estimate 1 in all 20 loops, no interval-certified count. Max relative contour-versus-derivative residue error 5.854e-11; max homogeneous residual 3.932e-12. Native R24 dx .0125 residues for readout/velocity 1:
w=.222279978278-.026849632326i: C11=-.251313028228-.030107744313i;
w=.748828851990-.012661446129i: C11=-.070322719801+.013467127459i.
Second pole is weaker in the other two profiles; all three-by-three predictions used without fit. Native R36 .0125 roots .222279847778-.026849354509i, .748828632902-.012661893432i; R24 .00625 roots .222275497074-.026850312848i, .748821161745-.012659839592i. Power and random pin controls yield respectively (.222456470599-.026912313703i,.748896146747-.012678942305i) and (.222478255334-.026919902398i,.748902986731-.012679631508i). Power and randomized perturbations are inherited pinning controls, not independent laws.

Separate conservative implicit midpoint release, Dirichlet outer endpoint, no harmonic traction or periodic forcing, sampled all nine entries F^T u(tau) at .5 intervals to tau=160. 18 trajectories in six cases (three independent velocity columns each). All assertions executed successfully. Maximum relative total quadratic energy discrepancy 5.421e-13. R120 vs R160 native time traces at dx .025, dt .1 relative L2 discrepancy 9.494e-13; native R120 dx .0125 dt .05 versus coarse trace .003233. This is empirical finite-horizon boundary control, not exact discrete finite propagation.
Relative L2 error of fixed two-pole prediction over time windows [10,30],[30,60],[60,100],[100,150], aggregating all nine readout/velocity pairs:
native R120 coarse: .117331,.088528,.111679,.232619
native R160 coarse: .117331,.088528,.111679,.232619
native R120 fine: .117413,.088466,.111341,.232476
power: .117619,.088776,.112210,.233808
random: .117663,.088805,.112272,.233940.
Vacuum rejected both local poles; zero two-pole prediction gives relative error 1 (not informative by itself). Vacuum measured RMS trace .05305,.02093,.01142,.00721 in those four windows, against native coarse .18558,.11385,.05025,.01520. Nonzero vacuum tail confirms generic propagation can produce residual signal. No assertion that entire residual is a branch-cut term. Residue formula and contour checks are quantitative independent evidence for two ordinary model resonances; the free signal is not exhausted by them. No logarithmic ladder or prime statistics observed or tested in this two-mode comparison.

Limitations: material parameters, pulse shapes, contour radius and windows investigator-selected; finite annular approximation, vacuum match at R24/36, no exact native exterior continuation, no interval-certified zeros, no nonlinear or laboratory validation. Two vacuum rejections are not proof of absence. No independent replay of consolidated delta; standalone combined source ran locally with OPENBLAS_NUM_THREADS=1, NumPy/SciPy. Do not treat preexisting Cathedral CI as certification of this computation.

## Reproduction delta (exact source anchors above)
Use PG97 background and PG108 form and assembly including hybrid grid, no outer slicing, U and origin emb; modify assemble return to return x,emb(K,D,0),M. Use PG109 below-threshold traction only. Imports numpy, scipy.special hankel1,h1vp,kv,kvp, scipy.sparse.linalg splu, scipy.optimize root. Set N=m=3;lam=.7. The following reproduces executed kernels and drivers (formatting shortened).
~~~python
def traction(w,R):
 z=w*R;ds=[z*h1vp(l,z)/hankel1(l,z) for l in [m+N,abs(m-N)]]
 z=R*np.sqrt(1-w*w);ds.append(z*kvp(m,z)/kv(m,z))
 return U@np.diag(ds)@U.T
def calc(K,M,R,w):
 A=K-w*w*M;B=A[:-3,-3:].toarray()
 Y=splu(A[:-3,:-3].tocsc()).solve(B);D=traction(w,R)
 H=A[-3:,-3:].toarray()-B.T@Y-D
 return H,Y,emb(A,-D,A.shape[0]-3)
def profiles(x,M):
 r=np.exp(x);out=[]
 for center,width,channel in [(1.3,1.,0),(2.5,1.4,1),(3.5,1.8,2)]:
  p=np.zeros((len(x),3));p[:,channel]=np.maximum(0,1-((r-center)/width)**2)**4
  out.append(p.ravel())
 P=np.column_stack(out);return P/np.sqrt(np.sum(P*(M@P),axis=0))
seeds=[.22228-.02685j,.74882-.01266j]
def poles(R,dx,pin):
 sol=background(N,lam,-12,R);x,K,M=assemble(sol,N,lam,m,R,dx,-12,pin)
 P=profiles(x,M);F=M@P;out=[]
 for seed in seeds:
  def fun(z):
   H,*_=calc(K,M,R,complex(*z));d=np.linalg.det(H);return [d.real,d.imag]
  rt=root(fun,[seed.real,seed.imag],tol=1e-10);w=complex(*rt.x)
  if not rt.success or abs(w-seed)>.012:
   print('rejected',pin,seed,w,rt.success);continue
  H,Y,A=calc(K,M,R,w);_,sv,vh=np.linalg.svd(H);v=vh[-1].conj();u=np.r_[-Y@v,v]
  eps=1e-6;Dp=(traction(w+eps,R)-traction(w-eps,R))/(2*eps)
  den=-2*w*(u.T@(M@u))-v.T@Dp@v;q=F.T@u;res=np.outer(q,q)/den
  err=np.linalg.norm(A@u)/np.linalg.norm(K@u);assert err<1e-7
  rr=.006;results=[]
  for n in [24,48]:
   cc=np.exp(2j*np.pi*np.arange(n)/n);ds=[];integ=np.zeros((3,3),complex)
   for c in cc:
    H,_,A=calc(K,M,R,w+rr*c);ds.append(np.linalg.det(H))
    X=splu(A.tocsc()).solve(F.astype(complex));integ+=F.T@X*(rr*c/n)
   ds=np.array(ds);wind=np.angle(np.roll(ds,-1)/ds).sum()/(2*np.pi)
   de=np.linalg.norm(integ-res)/np.linalg.norm(res);results.append((wind,de))
   assert abs(wind-1)<1e-6 and de<1e-4
  print('POLE',R,dx,pin,w,err,res,results);out.append((w,res))
 return out
def ring(R,dx,dt,pin,poles):
 sol=background(N,lam,-12,R);x,K,M=assemble(sol,N,lam,m,R,dx,-12,pin)
 x=x[:-1];K=K[:-3,:-3].tocsc();M=M[:-3,:-3].tocsc()
 P=profiles(x,M);F=M@P;u=np.zeros_like(P);v=P.copy()
 A=splu(M+dt*dt/4*K);B=M-dt*dt/4*K;E0=np.sum(v*(M@v),axis=0)/2
 err=0;ts=[];ys=[]
 for j in range(round(160/dt)):
  vn=A.solve(B@v-dt*(K@u));u+=dt*(v+vn)/2;v=vn
  if (j+1)%round(.5/dt)==0:
   ts.append((j+1)*dt);ys.append(F.T@u)
   E=(np.sum(v*(M@v),axis=0)+np.sum(u*(K@u),axis=0))/2
   err=max(err,np.max(abs(E/E0-1)))
 assert err<1e-7
 ts=np.array(ts);ys=np.array(ys);pred=np.zeros_like(ys)
 for w,res in poles:pred+=2*np.real(-1j*np.exp(-1j*w*ts)[:,None,None]*res[None,:,:])
 for lo,hi in [(10,30),(30,60),(60,100),(100,150)]:
  mask=(ts>=lo)&(ts<=hi);rel=np.linalg.norm((ys-pred)[mask])/np.linalg.norm(ys[mask])
  print('RING',R,dx,dt,pin,lo,hi,rel,err,np.sqrt(np.mean(ys[mask]**2)))
 return ts,ys,pred
for pin in ['none','power','random','vac']:
 ps=poles(24,.0125,pin)
 if pin=='none':
  ps2=poles(36,.0125,pin);ps3=poles(24,.00625,pin)
  a=ring(120,.025,.1,pin,ps);b=ring(160,.025,.1,pin,ps);c=ring(120,.0125,.05,pin,ps3)
  print('aperture',np.linalg.norm(a[1]-b[1])/np.linalg.norm(a[1]),'refine',np.linalg.norm(a[1]-c[1])/np.linalg.norm(c[1]))
 else:ring(120,.025,.1,pin,ps)
~~~
(Executed standalone assemble used global N,lam,m and signature assemble(sol,R,dx,inner,pin); above delta preserves PG97 original signature.)

## RESUME HERE / manager handoff
Two locally stable ordinary wave resonances now predict a substantial part of withheld free motion, no fitting. Increasing late-time relative remainder requires independent low-frequency/threshold spectral density and continuum-tail analysis before any universal exponential-decay claim. Next single step: derive the massless order-zero channel's low-frequency resolvent asymptotic and compare late-time power-law tail against vacuum and material controls; distinguish generic 2D wave tail from arithmetic critical exponent. P1/G1 open; no substantial fundamental discovery or broad decisive falsification; no user notification.