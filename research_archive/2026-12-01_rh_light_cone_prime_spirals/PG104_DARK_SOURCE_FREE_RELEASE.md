# P-G104 — Broadband forced darkness does not retain autonomous impulse energy

2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for discrete identities and finite experiments; P1/G1 OPEN. Manager handoff M104. No fundamental-discovery notification.

Preflight: root AGENTS, state, protocol, continuity, log 4fccb595, PRIME_GEOMETRY c633efb8, BOARD 1264e117 tail M104 (mixed-mode open traction and ringdown), PG97 exact commit 528b4f0a1a4c7e5711825f8d203960e7be556122 and PG103 exact commit d8f80350d3cabff343a1d912d30162ae2baf3024 and live note read. CI summary 89acc8a1 run 47596046963 dated 02:21 UTC predates this result; not its certification. Full historical discussion transcripts and exhaustive archive not recovered. PG103 demonstrated forced broadband suppression, not free storage. PG97 established the conservative midpoint and signed row-split ledger. Here test the actual PG103 source under PG97 free evolution in m=3, no changes to old files, board, gates, registry or schedules.

## Physical discriminator

For M>0 and symmetric K>0 in a finite conservative wave model, release u(0)=0, v(0)=v0, with E0=v0^T M v0/2. In mass-normalized coordinates let L=M^(-1/2) K M^(-1/2), b=M^(1/2)v0. The displacement is sin(t sqrt(L))/sqrt(L) b. The initial energy in any spectral frequency set B is exactly ||1_B(sqrt(L)) b||^2/2, by orthogonal spectral projections. This is a positive spectral-energy measure, distinct from a driven response. In a stable open model with retarded transform convention exp(i w t), integration by parts with zero initial displacement gives (K-w² M-D(w)) U(w)=M v0 (upper-half-plane transform and outgoing limiting boundary value where it exists). For reciprocal lossless exterior and propagating modes, if the time-integrated flux admits Parseval and the boundary terms and limits exist, total exterior radiation = (1/pi) integral_0^infty w U(w)^* Im D(w) U(w) dw. This uses full unnormalized absolute flux over all frequencies, including newly open channels; trapped modes need separate treatment. Not a continuum certification for this texture. In particular the PG103 quantity Q(w)/tr Q(w) averaged over .2 to .9 has neither the spectral weight nor the bandwidth required to bound free-energy escape. No prime inputs or fitted spectral constants.

Falsifiable test: prepare the exact fixed spatial velocity profile optimized in PG103, remove all forcing, and measure cumulative net energy transfer across r=24 compared with equal initial kinetic energy in nonoptimized compact profiles. If the forced suppression is a storage mechanism, retention should be enhanced, not diminished. Use same coefficients on all meshes and pinning controls, only renormalize the total initial kinetic energy. Normalized radius r/ell and time tau=c_wave t/ell; no physical time units assigned.

## Actual execution

Local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1. PG97 background and Hessian, N=m=3, lambda=.7, inner log radius -8. Training R48 dx .00625, outgoing traction of PG103, 41 frequencies .2.. .9, alternating 21 training and 20 withheld. Reproduced twice: training squared smallest singular value 1.3695785601769181e-11, withheld mean 1.0712677823968312e-11. Fixed raw coefficients in chart order (k=0,1,2 each g,j,h):
[-0.08656704249635863, 0.1370835349332997, -0.3466794732310964, 0.10481146561446943, -0.5657232607703436, 1.1978110742921413, 0.06528162564862915, 0.5184172137149177, -0.8349736396502756].
Six 7-column releases: optimized, g-only bump, h-only bump, four independent seeded Gaussian coefficient controls in training mass-orthonormal basis. Random profiles frozen across all releases. All initial displacement zero and v mass norm one. Fixed outer Dirichlet wall at R128/160, farther than support+80 in continuum unit-speed vacuum; numerical causality not exact. Measure doubled quadratic energy by PG97 row split at r24, use independent commutator flux midpoint ledger. This is signed local quadratic energy, not pointwise positive or nonlinear full energy. Global K checked by block elimination Cholesky on five refined/control configurations (all blocks factored successfully, computed smallest eigenvalues of pivots >=1 with cap at 1; floating point only, no interval bound). M positive by assembly. This certifies no negative direction numerically in these finite grids, not continuum stability. Coarse grid not separately LDL checked.

82 frequency solves / 738 RHS, 42 autonomous trajectories, 5 block factor checks. All ledger assertions (1e-6) and pivot factorizations passed. Max error total or local ledger normalized by E0 = 4.063416270128073e-13. No CI execution of this note. At tau80 the residual local energy fractions, columns optimized / g / h / random1..4:

- R128 dx .0125 dt .1 none: [0.0012834219828702534,0.03690719113135702,0.0013670114647182632,0.028281845821015242,0.014995481266037745,0.03378698438948145,0.009570463913313875]
- R128 dx .00625 dt .05 none: [6.173744447568774e-06,0.03699842997313128,0.0013122906910416118,0.02396637406170354,0.011992396851662738,0.03342819484256182,0.0033628991587486864]
- R160 dx .00625 dt .05 none: [6.168439394503379e-06,0.03693675740042334,0.0013097088629103202,0.02395186079129397,0.011970655104527567,0.033379217817849326,0.0033560207897261546]
- R128 dx .00625 dt .05 power: [6.1781067575054525e-06,0.03670888023031214,0.0013012018515748008,0.023885051221812365,0.011951445066528597,0.03336457721866694,0.003352639832806227]
- R128 dx .00625 dt .05 random: [6.177542312906671e-06,0.03667386773290879,0.0012997487040959609,0.023881210661180773,0.011949470907360722,0.03336071488936397,0.0033517522289082313]
- R128 dx .003125 dt .025 none: [2.252135873358289e-08,0.036919058870840425,0.0013080078529264154,0.023922037241986664,0.011940713515453203,0.033339148068141325,0.00333361566525278].

At tau40 optimized residual .0001574603, .0001663504, .0001621800, .0001555312, .0001557312, .0001594282 respectively. All optimized residuals at tau80 <.0013, hence >99.87% net outward signed quadratic transfer in every tested grid. Fine residual shrinks drastically with refinement; exact tiny fraction is not converged. On fine grid all 6 equal-energy controls retain more. Outgoing net transfer follows local balance and absence of exact positivity of row-split energy must be kept explicit. The global stiffness is numerically positive, but an exterior spatial row-split need not be positive as a quadratic form. This is a counterexample in the tested model to interpreting forced dark-source selection as an enhanced free-storage mechanism. It is not a theorem excluding dark modes, not a fundamental physical law, not an RH-related discovery. Source choice was explicitly optimized, selected material law, couplings, basis and band inherited. No continuum error bound, physical lab measurement, actual outgoing spectral decomposition of impulse, nonlinear evolution, or arithmetic emergence. No user notification.

## Replay (source delta; consolidated replay not independently rerun)

Use PG97 Python block through assemble, omit run and main. Add scipy.special hankel1,h1vp,kve, scipy.sparse csc_matrix, scipy.sparse.linalg spsolve. Modify assemble to accept wall (default True), slice mat [3:-3,3:-3] if wall else [3:,3:], return x[1:-1] if wall else x[1:], K,M. Below N,m,lambda,inner fixed. Actual executed local script combined equivalent expressions (pp=.12*r2*(1+r2/4)**-2). Training and releases executed twice/once as indicated; fine run in second invocation. The consolidated delta below not separately rerun.

~~~python
N=3;lam=.7;m=3;inner=-8
U=np.array([[1,1,0],[1,-1,0],[0,0,np.sqrt(2)]])/np.sqrt(2)
def build(R,dx,pin,wall):
 return assemble(background(N,lam,inner,R),N,lam,m,R,dx,inner,pin,wall)
def basis(x):
 z=(x-np.log(3))/np.log(3);p=np.maximum(0,1-z*z)**4;P=np.zeros((len(x)*3,9))
 for k in range(3):
  for j in range(3):P[j::3,3*k+j]=p*z**k
 return P
def train():
 R=48;x,K,M=build(R,.00625,'none',False);P=basis(x);C=np.linalg.inv(np.linalg.cholesky(P.T@(M@P))).T;F=M@P@C;ii=np.arange(K.shape[0]-3,K.shape[0]);hs=[]
 for w in np.linspace(.2,.9,41):
  z=w*R;ds=[z*h1vp(l,z)/hankel1(l,z) for l in [m+N,abs(m-N)]];z=R*np.sqrt(1-w*w);ds.append(-z*(kve(m-1,z)+kve(m+1,z))/(2*kve(m,z)));ds=np.array(ds);D=U@np.diag(ds)@U.T+np.diag([0,N,0]);B=csc_matrix((D.ravel(),(np.repeat(ii,3),np.tile(ii,3))),shape=K.shape)
  V=spsolve(K-w*w*M-B,F);H=np.sqrt(ds.imag[:2])[:,None]*(U.T@V[-3:,:])[:2,:];hs.append(H/np.linalg.norm(H))
 hs=np.array(hs);A=hs[::2].reshape(-1,9)/np.sqrt(21);_,s,vt=np.linalg.svd(np.vstack([A.real,A.imag]),full_matrices=False);c=vt[-1];print('training',s[-1]**2,'held',np.mean(np.sum(abs(hs[1::2]@c)**2,axis=1)), 'raw coefficients',repr((C@c).tolist()),flush=True);return C@c,C
def release(R,dx,dt,pin,a,C):
 x,K,M=build(R,dx,pin,True);P=basis(x);rng=np.random.default_rng(104);coefs=np.column_stack([a,np.eye(9)[:,0],np.eye(9)[:,2],C@rng.normal(size=(9,4))]);v=P@coefs;v/=np.sqrt(np.sum(v*(M@v),axis=0));u=np.zeros_like(v);A=splu(M+dt*dt/4*K);B=M-dt*dt/4*K;mask=np.repeat(np.exp(x)<24,3);S=diags(mask.astype(float));CM=M@S-S@M;CK=K@S-S@K;flux=np.zeros(v.shape[1]);err=0.;out={}
 def energy(u,v,local=False):return np.sum(v*((mask[:,None] if local else 1)*(M@v))+u*((mask[:,None] if local else 1)*(K@u)),axis=0)
 for k in range(round(80/dt)):
  vn=A.solve(B@v-dt*(K@u));vm=(v+vn)/2;un=u+dt*vm;um=(u+un)/2;acc=(vn-v)/dt;flux-=dt*np.sum(vm*(CM@acc+CK@um),axis=0);u,v=un,vn
  if (k+1)%round(10/dt)==0:
   E=energy(u,v);I=energy(u,v,True);err=max(err,np.max(abs(E-1)),np.max(abs(I+flux-1)));out[round((k+1)*dt)]=I.tolist()
 assert err<1e-6,err
 print('release',R,dx,dt,pin,'ledger',err,'I40',out[40],'I80',out[80],flush=True)
def pivots(R,dx,pin):
 from numpy.linalg import cholesky,solve,eigvalsh
 x,K,M=build(R,dx,pin,True);A=K.tocsr();D=A[:3,:3].toarray();mn=1.;cholesky(D)
 for j in range(3,K.shape[0],3):
  B=A[j:j+3,j-3:j].toarray();D=A[j:j+3,j:j+3].toarray()-B@solve(D,B.T);D=(D+D.T)/2;cholesky(D);mn=min(mn,eigvalsh(D)[0])
 print('block LDL',R,dx,pin,mn,flush=True)
if __name__=='__main__':
 a,C=train()
 for R,dx,dt,pin in [(128,.0125,.1,'none'),(128,.00625,.05,'none'),(160,.00625,.05,'none'),(128,.00625,.05,'power'),(128,.00625,.05,'random')]:release(R,dx,dt,pin,a,C)
 a,C=train();release(128,.003125,.025,'none',a,C)
 for R,dx,pin in [(128,.00625,'none'),(128,.003125,'none'),(160,.00625,'none'),(128,.00625,'power'),(128,.00625,'random')]:pivots(R,dx,pin)
~~~

## RESUME HERE / manager handoff

Do not confuse forced trace-normalized darkness with autonomous retention. This actual fixed-profile release is a scoped falsification of enhanced storage by that preparation, not a broad RH falsification. Next: calculate positive frequency-resolved impulse energy weights from mass-normalized spectral projections, compare the out-of-band leakage with all propagating channels' flux and independent random/power profiles. Do not optimize another source until the mechanism is identified; assess whether generic local wave geometry supplies any logarithmic eigenfrequency law without imposing it. P1/G1 open; no notification.
