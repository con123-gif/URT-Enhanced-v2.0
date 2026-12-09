# Entropy dynamics 20261209T033203Z — dark/bright orbit phase volumes and local neutral Gauss dynamics
Conditional mathematical-physics construction; not promoted, no physical gate closure. No RH work.

## Provenance, coordination
Read original AGENTS a45bff80c17a9ffcfe344ffd61366806e726226d, Claude STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00, leading docs/RESEARCH_STATE 3e308e61b16e9b270f3ad036d564d14143ebaafd; seven named Dec8 packages already inspected and retained unchanged by previous runs. Private checkpoint search recovered own 014027Z (commit f1f0883a12a1dafc01a6a7d8c8281daeab1917c8, public report read), 004121Z and 164314Z; no 02:40 checkpoint located. Read private manager 031600Z and 020947Z, energy_exchange 025528Z, source_interactions 032023Z, continuum_metric 023149Z and geometric_transfer 022345Z. Guessed manager public REPORT.md path returned 404, retrieved private report instead. Manager specifically requested dark/bright microcanonical phase volumes including symmetry zero modes and local Gauss coarea for neutral copies. Source exact NOV7 git blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 at research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py; hash checked. Only native geometry prefix executed, omit frozen Delta and eta. No measured or target inputs. Full historical queue and CI not reconciled here.

## 1. Fixed-charge relative equilibria and orbit volume
Retain manager's conditional unit canonical Lorentzian inertia, equal stripped common portal gains, 49 nonconstant vertex modes and 8 hidden history modes, fixed native holonomy in this first calculation. Vertex and history charges (1,2), z,h complex. Clock winding m=9, opposite charge-two 2m=18, a=vertex K eigenvalues plus c1(m), b=(18 I4,16 I4)+c2(2m). V=(z*a z+h*b h)/2+||B(z)||²/4−Re(h*B(z)), B=P^T[(Xz)^2], X is the actual C Plinear U. Fixed charge coordinate function W_Q=V+Q²/(2I), I=||k x||², fixed-charge minimum velocities p=i(Q/I) kx. Q=1 a diagnostic conserved preparation, not native density or absolute charge. Recover circular dark from dodecahedron and solve low real bright using 12 native low-eigenspace starts, BFGS then root polish. Reproduced E_dark=1.4151178065360077, E_bright=1.4151476382857344, gap g=2.9831749726705326e−5; bright B norm .007992014064034958 and hidden P5 field-norm fraction .004333182500398338. These are conditional relative equilibria, not selected populations.

For real D=114 configuration dimensions, integrate momenta at fixed charge via prior exact coarea:
rho_E,Q(x) proportional to I(x)^(-1/2) [E−W_Q(x)]_+^((D−3)/2).
In local phase-orbit chart x(ϕ,u)=exp(i k ϕ)(x0+u), u perpendicular to phase tangent v0=i kx0 of unit length e0. Coordinate Jacobian |e0·i k(x0+u)|. At u=0 this equals sqrt(I0), canceling I0^-1/2. For z0 nonzero, U(1) primitive period 2pi; no discrete symmetry orbit multiplicities assumed. On transverse Hessian H_red, local harmonic DOS density scales as (E−E0)^(D−2)/sqrt(det H_red) (momentum and configuration integration; power D−2 is density, cumulative D−1). Numerical projected analytic-gradient central-difference Hessian, independent two steps and phase-null checks; minima .02884575401736381 (dark), .03208559923998759 (bright), log determinants 111.07126401026325, 110.38971748738335. Both transverse matrices positive numerically; no interval certificate. Leading bright/dark equal-excess prefactor log ratio .34077326143994924. At common E=E_bright+f*g, ratio of representative orbit tubes:
log R=112 log(f/(1+f)) + .34077326143994924.
For f=.01,.1,1,10: -516.5527245859879,-268.2234972942511,-77.29171096127392,-10.333966876644439. Bright has slightly larger local equal-excess prefactor, but dark has lower energy and much larger local common-energy volume near these branches. This comparison counts a single representative orbit each, not global basin volume or all discrete copies. Such extreme ratios are shell phase volumes, NOT KMS P5 probabilities. Dark branch has zero B and h, cannot normalize its zero mean hidden field into the desired population.

### Nonlinear tube integration (different from harmonic formula)
Check actual anharmonic W_Q along 512 random ellipsoid directions per branch and energy, up to f=10 (nearby displacements .07 or smaller). Derive a nonlinear radial first-exit estimate directly from the coarea density. Let D'=D−1, L=H_red^(-1/2) in the transverse slice, unit direction u, w=sqrt(2ε)L u, and R solve W_Q(x0+R w)=E. Set t²~Beta(D'/2,D'/2). Divide by exact harmonic tube volume; actual correction factor is expectation over directions and t of
R^D' * [(1−(W_Q(x0+tRw)−E0)/ε)/(1−t²)]^((D−3)/2)
* |e0·i k(x0+tRw)|/sqrt(I(x0+tRw)).
This accounts for the phase Jacobian, not just a Boltzmann surrogate. Numerical root bracket [0,2], 7-point monotonicity diagnostic, 512/2048 independent samples for f=.1,1,10. Weighted-logsumexp with ESS; no certified first-root uniqueness or global disjointness, no global relative weights. Last 2048-sample log ratios -268.21222728225587, -77.28372357769038, -10.323981435253497. Largest-f ESS ~785/1048 out of 2048. The nonlinear correction is small in these local sampled charts, not an error certificate for the full exponentiated density. No fit or target insertion.

## 2. Neutral gauge-dynamical construction (new explicitly conditional extension)
Unlike fixed holonomy calculation above, allow local compact links θ_j on N=24 ring and conjugate matter copies σ=±1 with charges σk (k=1 for vertices,2 histories), unit matter kinetic and **unit electric inertia** E_j²/2 added on each edge. This is a symmetry-motivated test extension, not a derivation of native v61 magnetic/electric dynamics, physical charge or unit inertia. It contains no magnetic curvature on a one-dimensional ring. Matter potential is full onsite NOV7 equal stripped portal and actual K, Hbits on both copies, plus r²/2 sum ||x_{σ,j+1}−exp(iσk θ_j)x_{σ,j}||². No cross-copy portal other than the shared links; separately conserved global copy charges. Gauge θ→θ+Dinc χ, xσ,j→exp(iσkχ_j)xσ,j. Dinc oriented incidence edge×vertex. Temporal gauge canonical Hamiltonian H=V+||p||²/2+||E||²/2. Gauss generators G_j=q_matter,j+(Dinc^T E)_j, q_matter,j=sum σk Im(x* p). Opposite winding copies initialized at native θ with net G_j=0 and Q_plus=N; Q_minus=−N follows by summing Gauss. This is a fixed charge sector, not a particle density selected by nature.

At fixed x,θ collect M=5496 real canonical momenta (matter and electric) P, constraints A(x)P=q with 25 independent rows (24 Gauss rows and Q_plus), q=(0,...,0,N). Gram C=AA^T, Gauss block Dinc^T Dinc+diag(I_plus+I_minus), cross column I_plus, bottom sum I_plus. Independent explicit row construction. For full rank, integrate linear delta constraints and energy exactly:
P0=A^T C^-1 q, K=H−V−q^T C^-1 q/2,
rho_H,q(x,θ) proportional to det(C)^(-1/2) K_+^((M−rank−2)/2).
Conditional P=P0+sqrt(2K) v, v uniform unit sphere in ker A. This is an exact invariant phase-space measure on the stated model's constraint shell, in full coordinates (gauge orbit Haar division is a constant for invariant observables; generic free action assumed). Numerical sampling only conditional momenta at particular configurations, NOT full configuration integration and no proof ergodicity. Linear constraints are Hamiltonian conserved quantities; exact flow is volume-preserving, so fine-grained relative entropy wrt invariant shell measure constant. No irreversible entropy production without a separately justified coarse-graining.

At E=2N(omega0+omega0/4), equal dark/bright orbit copy preparations with opposite winding, rank test Gram minima .6772619330921558,.6772415439159114; available kinetic reserve 16.981413678431863,16.979981754444943; pointwise log configuration densities differing about -.23039 bright vs dark (not integrated probabilities). Test arbitrary gauge transformation, potential and Gram invariance; exact projected sphere momentum samples satisfy all local constraints and energy (<1e−9).

Portal energy current J_s=Re(p_h,s* B_s) summed over both copies/sites; call F_s its real linear row on momenta. Exact conditional mean F_s P0, covariance 2K/(M−rank) F_s (I−A^T C^-1 A) F_t^T. This is a connected covariance derived from the real charge ledger, not assumed noise amplitude. On an actual nonuniform bright configuration sample 1024 independent constrained momenta; mean and normalized covariance checks pass. Exact mean [-.012613386330328224,.006597345825397507], sample [-.01187002832015919,.0065856949254821376]. Exact off-diagonal ~−1.32e−8 is not resolved by finite samples (~1e−5); diagonals agree within sample uncertainty. For full invariant measure with dynamic angles (not fixed external holonomy), x→conj(x), θ→−θ, p→−conj(p), E→E preserves H and constrained charges, reverses matter portal currents. Stationary mean zero by symmetry. Conditional local means can be nonzero and covariance finite.

### Actual dynamics and entropy scope
Velocity Verlet in temporal gauge, no physical reset, same initial E,Q_plus on 3 starts (dark, bright, nonuniform bright), dt=.02,.01, time 10 canonical units. Numerical force directional derivative plus exact force Ward check. Kick conserves Gauss by gauge-invariant potential; drift conserves Gauss since charge bilinear Im(p* p)=0 and electric unchanged. Both Q_plus and Gauss preserved to 2.2e−14. Hidden energy including links (not bare onsite) changes with J_s plus gauge work E·∂_{θ} V_link,s. Hidden charge summed over ring changes by sum 2σ Im(h*B) (internal link charge divergences sum to zero). Integrated current ledger at two steps; all checks. At fine steps portal+link energy transfers: dark start +.03321490155998823,+.06470985193744548; bright start −.006260136297030409,+.08563829719989458; nonuniform bright +.021002254602563577,+.040278711583894455. Max energy defect ~.00369 from coarse ~.01483; integrated ledger defect <.000383 from coarse <.001533. Finite time covariances of actual portal current at lag 0 and 1 canonical unit evaluated, significant signed variation by start, not stationary Kubo coefficient. These are nonlinear transfers in a neutral model, not a physically normalized reverse rate. Exact phase-space volume invariance and conserved total energy preclude asserting fine-grained entropy production from these reversible trajectories; a coarse-grained collision limit may have positive entropy production but has not been established.

## 3. Ground configuration with dynamical clock
Set omega_free=sqrt(2), use two dark amplitudes sqrt(Q/omega_free)d, opposite windings, uniform θ=2pi m/N, p=i omega_free k x in both copies, electric E=0. These charge-sign conventions yield opposite *physical* copy charges at the same positive internal rotation. Complete square for H−omega_free(Q_plus−Q_minus): kinetic shifts in both copies by i omega_free k x, subtract onsite omega_free² k², vertex remaining stiffness >=0 on nonconstant support, history b0−4 omega_free²>2 so hidden square plus residual quartic positive, covariant link and electric kinetic nonnegative. Equality at the stated neutral relative equilibrium (global min on constrained charges). Thus conditional existence and energy stability of the minimum set; no unique orbit, convergence, or real-vacuum quantization. At native golden prepared phase rather than zero covariant twist, link torque from opposite-sign winding/charge copies *adds* (2r²||z||² sin(θ−2pi m/N)); this matters if treating internal clock as a *dynamical* gauge angle. Native golden fixed phase is not selected by this extension; it requires independently derived curvature or other dynamics. No new phase-lock postulate. Executed ground energy 67.88225099390857, golden prepared twist energy excess .043417595927806474, initial torque per link −.08265157754856, total holonomy acceleration −1.9836378611654355; independent analytic torque and exact relative-equilibrium gradient assertions passed.

## Handoff
Manager: reproduce the local radial tube phase volume and explicit Gauss derivative checks, not conflate local norm fraction or orbit volume with hidden occupation. Next use native DEC gauge inertia/plaquette action (not adjustable electric coefficient) and local charge registry, derive positive gauge-constrained quantized spectrum and neutral physical preparation, then measure time-connected current spectral integral with full signed on-shell collisions. Collective bright canonical preparation may be metastable; its very small excess energy competes with phase volume, no universal ratio inferred. The explicit multi-constraint coarea and reversible Ward-preserving dynamics are reusable for those extensions. No physical gate closure or notification candidate. No originals, RH archives or schedules altered. All final assertions local; no independent manager validation or CI.

Replay: obtain exact NOV7 source using git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 into fresh scratch file nov7.py. Python, NumPy, SciPy. Save following code as entropy_gauss_phasevolume.py; OPENBLAS_NUM_THREADS=1 python -u entropy_gauss_phasevolume.py nov7.py. All trial energy/charge choices numerical preparations, no measured inputs. Exact final stdout attached.

```python
"""Conditional native NOV7 fixed-charge phase volume and neutral Gauss coarea.
Run OPENBLAS_NUM_THREADS=1 python -u entropy_gauss_phasevolume.py nov7.py
No target odds, observed constants, or fitted physical coefficients.
"""
import sys,hashlib
from pathlib import Path
import numpy as np
from scipy.linalg import eigh,null_space
from scipy.optimize import minimize,root,brentq
from scipy.special import logsumexp
p=Path(sys.argv[1]); src=p.read_bytes(); assert hashlib.sha1(b'blob '+str(len(src)).encode()+b'\0'+src).hexdigest()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
s={};exec('\n'.join(l for l in src.decode().split('# For any 50-component complex vertex scalar')[0].splitlines() if not l.startswith(('Delta=','eta='))),s);assert 'Delta' not in s and 'eta' not in s
ix=[i for g in s['geom'].values() for i in range(g['offset'],g['offset']+g['V'])];K=(s['D']@s['D']+s['Cbridge'])[np.ix_(ix,ix)];w,U=eigh(K);U=U[:,w>1e-8];w=w[w>1e-8];X=s['C']@s['Plinear']@U;n=len(w);P=np.column_stack([eigh(s['P'+str(k)])[1][:,-4:] for k in (3,5)]);T=np.einsum('fa,fi,fj->aij',P,X,X);N=s['N'];r=s['r'];theta=s['theta'];clock=lambda q,k:2*r*r*(1-np.cos(q*theta-2*np.pi*k/N));m=int(np.argmin(clock(1,np.arange(N))));a=w+clock(1,m);b=np.repeat([18.,16.],4)+clock(2,2*m);k=np.r_[np.ones(n),np.full(8,2.)];diag=np.r_[a,b];d=len(k);D=2*d;low=np.flatnonzero(abs(w-2)<1e-9)
g=s['geom']['dodecahedron'];V=np.zeros((50,5));V[g['v_offset']:g['v_offset']+g['V']]=s['whiten'](s['harmonic_moments'](g['points'])[:,3:]);dark=U.T@(V[:,0]+1j*V[:,1])/np.sqrt(2);om0=np.sqrt(a.min());Q=1.
B=lambda z:np.einsum('aij,i,j->a',T,z,z)
R=lambda x:np.r_[x.real,x.imag]
C=lambda x:x[:d]+1j*x[d:]
def vg(x):
 z=x[:n];h=x[n:];f=B(z);J=2*np.einsum('aij,j->ai',T,z)
 return .5*np.sum(diag*abs(x)**2)+.25*np.vdot(f,f).real-np.vdot(h,f).real,np.r_[a*z+J.conj().T@(f/2-h),b*h-f]
def eff(x):
 I=np.sum(k*k*abs(x)**2);om=Q/I;v,gr=vg(x);return v+Q*om/2,gr-om**2*k*k*x
def effreal(x):
 e,g=eff(x);return e,g.real
xd=np.r_[np.sqrt(Q/om0)*dark,np.zeros(8)];assert np.linalg.norm(eff(xd)[1])<1e-10
rng=np.random.default_rng(1209);sols=[]
for j in range(12):
 z=np.zeros(n);z[low]=rng.normal(size=len(low))
 if j==0:z=dark.real.copy()
 if j==1:z=dark.imag.copy()
 z*=np.sqrt(Q/om0)/np.linalg.norm(z);h=B(z)/(b-4*om0**2)
 opt=minimize(effreal,np.r_[z,h],jac=True,method='BFGS',options={'gtol':2e-10,'maxiter':1500});xx=root(lambda v:effreal(v)[1],opt.x,tol=1e-11).x
 assert np.linalg.norm(eff(xx)[1])<1e-8;sols.append(xx)
xb=min(sols,key=lambda x:eff(x)[0]);assert np.linalg.norm(B(xb[:n]))>1e-5
gap=eff(xb)[0]-eff(xd)[0];assert gap>0
print('dark E, bright E, gap, bright |B| and P5 fraction',eff(xd)[0],eff(xb)[0],gap,np.linalg.norm(B(xb[:n])),np.linalg.norm(xb[n+4:])**2/np.linalg.norm(xb[n:])**2)

def local(x):
 # Exact fixed-Q second variation via real finite difference of analytic gradient;
 # independently verify the phase zero and numerical convergence.
 phase=R(1j*k*x);I=np.dot(phase,phase);phase/=np.sqrt(I);q=null_space(phase[None,:])
 def hess(e):
  return np.column_stack([(R(eff(x+e*C(q[:,j]))[1])-R(eff(x-e*C(q[:,j]))[1]))/(2*e) for j in range(q.shape[1])])
 raw=q.T@hess(1e-5);h=q.T@hess(2e-6);assert np.max(abs(raw-h))<1e-8 and np.max(abs(h-h.T))<1e-8
 h=(h+h.T)/2;v,U=eigh(h);assert v.min()>1e-9
 # Analytic phase Hessian and fixed-Q radial rank-one check (real gradient FD).
 assert np.linalg.norm((R(eff(x+1e-5*C(phase))[1])-R(eff(x-1e-5*C(phase))[1]))/2e-5)<1e-7
 print('orbit Hessian min, max, logdet, soft count',v.min(),v.max(),sum(np.log(v)),sum(v<.01))
 return q@(U/np.sqrt(v)),sum(np.log(v))
Ld,ld=local(xd);Lb,lb=local(xb)
print('harmonic orbit prefactor bright/dark log ratio',.5*(ld-lb),'dimension',D-1)
for f in (.01,.1,1.,10.):
 E=eff(xb)[0]+f*gap;ed=E-eff(xd)[0];eb=E-eff(xb)[0]
 # fixed-Q density of states ~ epsilon^(D-2) / sqrt(det stiffness);
 # quotient orbit Jacobian sqrt I cancels the coarea I^-1/2.
 logratio=(D-2)*np.log(eb/ed)+.5*(ld-lb);print('common E excess bright/gap',f,'harmonic log DOS ratio',logratio)
 for label,x,L,ex in [('dark',xd,Ld,ed),('bright',xb,Lb,eb)]:
  y=rng.normal(size=(D-1,512));y/=np.linalg.norm(y,axis=0);v=(L@y)*np.sqrt(2*ex)
  u=np.array([C(v[:,j]) for j in range(v.shape[1])]);actual=np.array([eff(x+z)[0]-eff(x)[0] for z in u]);rat=actual/ex
  print('anharmonic surface error',label,'median, 5%,95%, max abs deviation, max displacement',np.median(rat),*np.quantile(rat,[.05,.95]),np.max(abs(rat-1)),np.max(np.linalg.norm(u,axis=1)))

# Explicit first-exit radial tube integral in the U(1) local slice. This
# corrects the harmonic shell measure; does not count all global basins.
prng=np.random.default_rng(20261209)
def correction(x,L,eps,ns):
 E0=eff(x)[0];u=prng.normal(size=(D-1,ns));u/=np.linalg.norm(u,axis=0);v=(L@u)*np.sqrt(2*eps)
 phase=R(1j*k*x);phase/=np.linalg.norm(phase);I0=np.sum(k*k*abs(x)**2)
 # With t²~Beta((D-1)/2,(D-1)/2), harmonic radial weight cancels analytically.
 tt=np.sqrt(prng.beta((D-1)/2,(D-1)/2,size=ns));logs=[];radius=[]
 for j in range(ns):
  q=C(v[:,j]);r0=brentq(lambda t:eff(x+t*q)[0]-E0-eps,0,2,xtol=1e-10)
  # Numerical monotonicity only, not an interval certificate.
  assert np.all(np.diff([eff(x+t*q)[0] for t in np.linspace(0,r0,7)])>0)
  y=x+tt[j]*r0*q;available=1-(eff(y)[0]-E0)/eps;assert available>0
  jac=abs(phase@R(1j*k*y))/np.sqrt(np.sum(k*k*abs(y)**2));assert jac>0
  logs.append((D-1)*np.log(r0)+.5*(D-3)*np.log(available/(1-tt[j]**2))+np.log(jac));radius.append(r0)
 logs=np.array(logs);total=logsumexp(logs);ess=np.exp(2*total-logsumexp(2*logs));return total-np.log(ns),ess,min(radius),max(radius)
for f in (.1,1.,10.):
 E=eff(xb)[0]+f*gap;ed=E-eff(xd)[0];eb=E-eff(xb)[0];base=(D-2)*np.log(eb/ed)+.5*(ld-lb)
 for nsamp in (512,2048):
  dd=correction(xd,Ld,ed,nsamp);bb=correction(xb,Lb,eb,nsamp)
  print('nonlinear radial tube log DOS bright/dark',f,nsamp,base+bb[0]-dd[0],'dark correction/ESS/min-max radius',dd,'bright',bb)

# Second route: gauge-invariant neutral two-copy 24-ring with actual NOV7
# local potential and clock links. Conditional canonical unit electric inertia
# and unit matter inertia; no external bath, no prescribed temperature.
# Gauge transformation theta -> theta+Dinc chi; fields x_s -> exp(i sign_s k chi)x_s.
sign=np.array([1.,-1.]); charges=sign[:,None,None]*k[None,None,:];base=np.r_[w,np.repeat([18.,16.],4)]
inc=np.roll(np.eye(N),-1,axis=1)-np.eye(N)  # corrected explicitly below
inc=np.zeros((N,N));inc[np.arange(N),np.arange(N)]=-1;inc[np.arange(N),(np.arange(N)+1)%N]=1
shape=(2,N,d);nf=2*N*d;M=2*nf+N;rank=N+1
def fflat(x,el):return np.r_[x.real.ravel(),x.imag.ravel(),el]
def funflat(p): return (p[:nf]+1j*p[nf:2*nf]).reshape(shape),p[2*nf:]
def potential(x,ang,force=False):
 z=x[...,:n];h=x[...,n:];f=z@X.T;F=(f*f)@P;Uphase=np.exp(1j*charges*ang[None,:,None]);ux=Uphase*x;xn=np.roll(x,-1,axis=1);dx=xn-ux
 val=.5*np.sum(base*abs(x)**2)+.25*np.sum(abs(F)**2)-np.real(np.sum(h.conj()*F))+.5*r*r*np.sum(abs(dx)**2)
 if not force:return val
 grz=w*z+2*(f.conj()*((.5*F-h)@P.T))@X;grh=base[n:]*h-F
 gr=np.concatenate((grz,grh),axis=-1)+r*r*(np.roll(dx,1,axis=1)-Uphase.conj()*dx)
 ga=r*r*np.sum(charges*np.imag(xn.conj()*ux),axis=(0,2))
 return val,gr,ga
def constraint(x):
 # rows: local Gauss generators, last independent total + copy charge.
 v=1j*charges*x;A=np.zeros((rank,M));A[:N,2*nf:]=inc.T
 # explicit sparse coordinate placement, dense small-row Gram
 for j in range(N):
  y=np.zeros(shape,complex);y[:,j]=v[:,j];A[j,:2*nf]=fflat(y,np.empty(0))
 y=np.zeros(shape,complex);y[0]=v[0];A[-1,:2*nf]=fflat(y,np.empty(0))
 return A
def charges_local(x,p,el):
 v=np.sum(charges*np.imag(x.conj()*p),axis=2);return np.r_[v.sum(axis=0)+inc.T@el,v[0].sum()]
def currents(x,p):
 F=((x[...,:n]@X.T)**2)@P;h=x[...,n:];ph=p[...,n:];j=np.real(ph.conj()*F);jj=charges[...,n:]*np.imag(h.conj()*F)
 return np.array([j[...,:4].sum(),j[...,4:].sum(),jj[...,:4].sum(),jj[...,4:].sum()])
def hidden(x,p):
 h=x[...,n:];ph=p[...,n:];en=.5*(abs(ph)**2+base[n:]*abs(h)**2);q=charges[...,n:]*np.imag(h.conj()*ph)
 return np.array([en[...,:4].sum(),en[...,4:].sum(),q[...,:4].sum(),q[...,4:].sum()])
def hidden_with_links(x,ang,p,el):
 y=hidden(x,p);h=x[...,n:];ch=charges[...,n:];ux=np.exp(1j*ch*ang[None,:,None])*h;hn=np.roll(h,-1,axis=1);dx=hn-ux
 y[:2]+=[.5*r*r*np.sum(abs(dx[...,:4])**2),.5*r*r*np.sum(abs(dx[...,4:])**2)]
 ga=r*r*ch*np.imag(hn.conj()*ux);j=currents(x,p);j[:2]+=[el@ga[...,:4].sum(axis=(0,2)),el@ga[...,4:].sum(axis=(0,2))]
 return y,j
def current_rows(x):
 F=((x[...,:n]@X.T)**2)@P;rows=[]
 for ss in (slice(0,4),slice(4,8)):
  y=np.zeros(shape,complex);y[...,n+ss.start:n+ss.stop]=F[...,ss];rows.append(fflat(y,np.zeros(N)))
 return np.array(rows)
def sample(x,ang,E,qt,draws=1):
 A=constraint(x);G=A@A.T;assert eigh(G,eigvals_only=True).min()>1e-10;L=np.linalg.solve(G,qt);mu=A.T@L;reserve=E-potential(x,ang)-.5*np.dot(qt,L);assert reserve>0
 u=rng.normal(size=(draws,M));u-=np.linalg.solve(G,A@u.T).T@A;u*=np.sqrt(2*reserve/np.sum(u*u,axis=1))[:,None];p=u+mu
 assert np.max(abs(p@A.T-qt))<1e-9 and np.max(abs(.5*np.sum(p*p,axis=1)+potential(x,ang)-E))<1e-9
 logweight=-.5*np.linalg.slogdet(G)[1]+.5*(M-rank-2)*np.log(reserve)
 return p,mu,A,G,reserve,logweight
def prepare(x):
 # Opposite winding partners but independent dynamical fields; equal absolute
 # rotor charge is imposed as a conserved initial sector, not fitted population.
 return np.stack([np.exp(1j*sgn*2*np.pi*m*np.arange(N)[:,None]*k/N)*x[None,:] for sgn in sign])
ang=np.full(N,theta);qt=np.r_[np.zeros(N),N*Q];E=2*N*(om0+om0/4)
for label,x0 in [('dark',xd),('bright',xb)]:
 x=prepare(x0);vv,mu,A,G,reserve,logweight=sample(x,ang,E,qt,128)
 # finite local perturbation changes Gram and portal, gauge transform test
 chi=rng.uniform(-np.pi,np.pi,N);xx=x*np.exp(1j*charges*chi[None,:,None]);aa=ang+inc@chi
 assert abs(potential(xx,aa)-potential(x,ang))<1e-10
 assert np.max(abs(constraint(xx)@constraint(xx).T-G))<1e-10
 print('neutral Gauss shell',label,'real momenta',M,'constraint rank',rank,'kinetic reserve',reserve,'log config density up to common constant',logweight,'Gram min',eigh(G,eigvals_only=True).min())
 if label=='bright':
  # A fully nonuniform configuration excites actual portal powers in both
  # sectors. Compare exact constrained-sphere moments to independent draws.
  x=x+.02*(rng.normal(size=shape)+1j*rng.normal(size=shape));vv,mu,A,G,reserve,_=sample(x,ang,E,qt,1024)
  F=current_rows(x);mean=F@mu;projection=F-(F@A.T)@np.linalg.solve(G,A);cov=2*reserve/(M-rank)*(projection@projection.T)
  obs=vv@F.T;mc=np.cov(obs.T);assert np.all(abs(obs.mean(0)-mean)<5*np.sqrt(np.diag(cov)/len(obs))+1e-12)
  assert np.max(abs(mc-cov)/np.sqrt(np.outer(np.diag(cov),np.diag(cov))))<.15
  # Check portal mean/covariance against original complex current expression.
  pp,ee=funflat(vv[0]);assert np.max(abs(currents(x,pp)[:2]-obs[0]))<1e-10
  print('Gauss constrained portal current mean exact/sample',mean.tolist(),obs.mean(0).tolist(),'cov exact/sample',cov.tolist(),mc.tolist())

# Distinct nonuniform start plus all orbit copies: actual autonomous symplectic
# evolution, no reset. Finite-difference force and local Ward identity tests.
def evolve(x,ang,p,el,dt,tend):
 initial,jold=hidden_with_links(x,ang,p,el);work=np.zeros(4);maxG=maxE=0.;hist=[];flows=[];val,g,ga=potential(x,ang,True)
 for j in range(round(tend/dt)):
  p-=.5*dt*g;el-=.5*dt*ga;x+=dt*p;ang+=dt*el;val,g,ga=potential(x,ang,True);p-=.5*dt*g;el-=.5*dt*ga
  h,jnew=hidden_with_links(x,ang,p,el);work+=.5*dt*(jold+jnew);jold=jnew
  if j%10==0:
   maxG=max(maxG,np.max(abs(charges_local(x,p,el)-qt)));maxE=max(maxE,abs(val+.5*np.sum(abs(p)**2)+.5*np.dot(el,el)-E));hist.append(h);flows.append(currents(x,p)[:2])
 assert maxG<1e-8
 err=np.max(abs(h-initial-work));print('Gauss evolution dt',dt,'max Gauss/charge residual',maxG,'max energy residual',maxE,'hidden w/links initial/final',initial.tolist(),h.tolist(),'mean',np.mean(hist,axis=0).tolist())
 print('Gauss sector integrated energy/charge ledger',work.tolist(),'max discrepancy',err)
 f=np.array(flows);f-=f.mean(axis=0);lag=round(1/(10*dt));print('finite-time portal covariance zero lag',np.cov(f.T).tolist(),'unit lag',((f[:-lag].T@f[lag:])/(len(f)-lag)).tolist())
 return maxE,err
for label,x0 in [('dark',xd),('bright',xb),('nonuniform bright',xb)]:
 x=prepare(x0)
 if label.startswith('nonuniform'):x*=1+.03*rng.normal(size=(2,N,1))
 vv,mu,A,G,reserve,logweight=sample(x,ang,E,qt,1);p0,e0=funflat(vv[0]);assert np.max(abs(charges_local(x,p0,e0)-qt))<1e-9
 val,g,ga=potential(x,ang,True);dx=rng.normal(size=shape)+1j*rng.normal(size=shape);da=rng.normal(size=N);norm=np.sqrt(np.vdot(dx,dx).real+da@da);dx/=norm;da/=norm;e=1e-5
 fd=(potential(x+e*dx,ang+e*da)-potential(x-e*dx,ang-e*da))/(2*e);assert abs(fd-np.vdot(dx,g).real-da@ga)<1e-7
 assert np.max(abs(charges_local(x,-g,-ga)))<1e-10  # force Ward
 print('start',label)
 er1,j1=evolve(x.copy(),ang.copy(),p0.copy(),e0.copy(),.02,10.);er2,j2=evolve(x.copy(),ang.copy(),p0.copy(),e0.copy(),.01,10.);assert er2<.4*er1 and j2<.5*j1
# Conditional gauge-dynamical ground: zero covariant twist, both signed
# conserved copy charges fixed. The native golden phase is merely prepared,
# not frozen. Opposite charges' winding currents add, not cancel.
ofree=np.sqrt(2.);xg=prepare(np.r_[np.sqrt(Q/ofree)*dark,np.zeros(8)]);pg=1j*ofree*k*xg;eg=np.zeros(N);ag=np.full(N,2*np.pi*m/N)
assert np.max(abs(charges_local(xg,pg,eg)-qt))<1e-10
val,gg,ga=potential(xg,ag,True);assert np.max(abs(gg-ofree**2*k*k*xg))<1e-10 and np.max(abs(ga))<1e-10
Eground=val+.5*np.sum(abs(pg)**2);assert abs(Eground-2*N*Q*ofree)<1e-9
vgold,_,gagold=potential(xg,ang,True);pred=2*r*r*(Q/ofree)*np.sin(theta-2*np.pi*m/N)
assert np.max(abs(gagold-pred))<1e-10
print('neutral dynamical trivial-holonomy ground energy',Eground,'golden prepared twist excess',vgold-val,'initial torque per link',-gagold[0],'total holonomy acceleration',-gagold.sum())
print('ALL FINAL ASSERTIONS PASSED; conditional unit matter/electric inertia only, not physical selection')

```

```text
dark E, bright E, gap, bright |B| and P5 fraction 1.4151178065360077 1.4151476382857344 2.9831749726705326e-05 0.007992014064034958 0.004333182500398338
orbit Hessian min, max, logdet, soft count 0.02884575401736381 10.100676564928964 111.07126401026325 0
orbit Hessian min, max, logdet, soft count 0.03208559923998759 10.145169313878975 110.38971748738335 0
harmonic orbit prefactor bright/dark log ratio 0.34077326143994924 dimension 113
common E excess bright/gap 0.01 harmonic log DOS ratio -516.5527245859879
anharmonic surface error dark median, 5%,95%, max abs deviation, max displacement 1.0006115744474302 0.9900997355411006 1.0128740008283426 0.02814677863172199 0.01965404228838184
anharmonic surface error bright median, 5%,95%, max abs deviation, max displacement 1.000007354284406 0.9989318837700475 1.001124483409064 0.0024829494743727754 0.00201524219267283
common E excess bright/gap 0.1 harmonic log DOS ratio -268.2234972942511
anharmonic surface error dark median, 5%,95%, max abs deviation, max displacement 1.0010777753281386 0.9896111930431066 1.0138434973787134 0.032859985561395355 0.021142788133558292
anharmonic surface error bright median, 5%,95%, max abs deviation, max displacement 0.9999271331501536 0.9965141817132936 1.0035575600884625 0.008555270500359091 0.006727788278713934
common E excess bright/gap 1.0 harmonic log DOS ratio -77.29171096127392
anharmonic surface error dark median, 5%,95%, max abs deviation, max displacement 1.0018413085196891 0.9871960918535736 1.0183112913376164 0.042798065109108885 0.02777581803948334
anharmonic surface error bright median, 5%,95%, max abs deviation, max displacement 1.0006033015331588 0.9905871347351244 1.0125283712266278 0.029909079440061825 0.01829150070459768
common E excess bright/gap 10.0 harmonic log DOS ratio -10.333966876644439
anharmonic surface error dark median, 5%,95%, max abs deviation, max displacement 1.0098813856020108 0.9825377780484985 1.0550876458287752 0.14843890512633773 0.07002357824515443
anharmonic surface error bright median, 5%,95%, max abs deviation, max displacement 1.0088865543031127 0.9817493565748983 1.057670767297643 0.14016148690052432 0.06022576576985612
nonlinear radial tube log DOS bright/dark 0.1 512 -268.2484163249923 dark correction/ESS/min-max radius (np.float64(0.02256348234902017), np.float64(459.9138265488897), 0.9871038229624635, 1.0161869191900905) bright (np.float64(-0.0023555483921686715), np.float64(508.36800259037295), 0.9959894596619238, 1.0035320980777072)
nonlinear radial tube log DOS bright/dark 0.1 2048 -268.21222728225587 dark correction/ESS/min-max radius (np.float64(-0.011203345228698147), np.float64(1902.3858007133692), 0.9817420937613668, 1.0128303446701699) bright (np.float64(6.66667665676357e-05), np.float64(2034.1737379201595), 0.9950385072854808, 1.0044989966658306)
nonlinear radial tube log DOS bright/dark 1.0 512 -77.27591021334698 dark correction/ESS/min-max radius (np.float64(-0.008003982708799207), np.float64(449.6301309478017), 0.9782933411826313, 1.0129453950428537) bright (np.float64(0.007796765218150092), np.float64(478.5470328599368), 0.9884288368433592, 1.0110893071959124)
nonlinear radial tube log DOS bright/dark 1.0 2048 -77.28372357769038 dark correction/ESS/min-max radius (np.float64(-0.006579267875785), np.float64(1785.1374645564604), 0.9718183387181277, 1.0187428286167055) bright (np.float64(0.001408115707761226), np.float64(1913.0045896854267), 0.9846072978751098, 1.0104028402333913)
nonlinear radial tube log DOS bright/dark 10.0 512 -10.365804213168666 dark correction/ESS/min-max radius (np.float64(0.01791072842375918), np.float64(203.11737865498245), 0.9349794639382946, 1.0236677143803148) bright (np.float64(-0.01392660810046742), np.float64(235.28955872400954), 0.9539368919604547, 1.0284872065544757)
nonlinear radial tube log DOS bright/dark 10.0 2048 -10.323981435253497 dark correction/ESS/min-max radius (np.float64(-0.010425592429389674), np.float64(785.4038378630356), 0.9353168298991276, 1.0386720723492744) bright (np.float64(-0.00044015103844596837), np.float64(1048.2417620557226), 0.9359023052890852, 1.029471702605194)
neutral Gauss shell dark real momenta 5496 constraint rank 25 kinetic reserve 16.981413678431863 log config density up to common constant 7729.825054496862 Gram min 0.6772619330921558
neutral Gauss shell bright real momenta 5496 constraint rank 25 kinetic reserve 16.979981754444943 log config density up to common constant 7729.594663138356 Gram min 0.6772415439159114
Gauss constrained portal current mean exact/sample [-0.012613386330328224, 0.006597345825397507] [-0.01187002832015919, 0.0065856949254821376] cov exact/sample [[0.00030461499857898375, -1.3194417061457822e-08], [-1.3194417061457822e-08, 0.00010698530811340799]] [[0.00031927216850574034, 1.0200453220271565e-05], [1.0200453220271565e-05, 0.00011377357189386217]]
start dark
Gauss evolution dt 0.02 max Gauss/charge residual 1.4210854715202004e-14 max energy residual 0.014108615812403968 hidden w/links initial/final [1.1844301349057185, 1.1242621261243042, 0.0, 0.0] [1.2188901794340397, 1.1902043066546169, 0.01123969523210073, 0.0030102373652533213] mean [1.2087450455860402, 1.1543995561681573, 0.0009658412011844466, 0.00025935913043835637]
Gauss sector integrated energy/charge ledger [0.03316168250623157, 0.06465559765487683, 0.011239695232100748, 0.003010237365253336] max discrepancy 0.0012983620220896191
finite-time portal covariance zero lag [[0.0004183055892405593, 1.65049970443005e-05], [1.65049970443005e-05, 0.00017908017503939506]] unit lag [[-9.557077927902595e-06, -3.433201100977221e-05], [-5.010052257949594e-05, -1.0797542144722301e-06]]
Gauss evolution dt 0.01 max Gauss/charge residual 7.105427357601002e-15 max energy residual 0.0035039180730649377 hidden w/links initial/final [1.1844301349057185, 1.1242621261243042, 0.0, 0.0] [1.21796834829409, 1.1892938801452329, 0.011213342151841353, 0.0029515003967136525] mean [1.2080384292493038, 1.153884295517514, 0.0010021712914424796, 0.00025419161245027975]
Gauss sector integrated energy/charge ledger [0.03321490155998823, 0.06470985193744548, 0.011213342151841393, 0.0029515003967136785] max discrepancy 0.00032331182838325756
finite-time portal covariance zero lag [[0.0004150796538347639, 1.618453018115429e-05], [1.618453018115429e-05, 0.00017738725784187317]] unit lag [[-1.01774416746157e-05, -3.4669102683275256e-05], [-5.143194129092392e-05, -1.2670894676672446e-06]]
start bright
Gauss evolution dt 0.02 max Gauss/charge residual 1.4210854715202004e-14 max energy residual 0.014827161715615489 hidden w/links initial/final [1.2529119416669072, 1.343161777999801, 0.0005591273830170996, 1.612904560435266e-05] [1.2481697450867268, 1.4299263799801032, -0.004754278888983813, 0.012437559636421352] mean [1.257908344370049, 1.3953082722920513, -0.005924885913044349, 0.005508945534136477]
Gauss sector integrated energy/charge ledger [-0.006274533466240411, 0.08536043362453002, -0.005313406272000899, 0.012421430590816905] max discrepancy 0.0015323368860600314
finite-time portal covariance zero lag [[0.0009665884013393644, -2.2973518373451218e-05], [-2.2973518373451218e-05, 9.561668078159917e-05]] unit lag [[-0.00019249415049281114, 1.6787274481821244e-05], [-2.5881682957180838e-05, 3.809114294042361e-05]]
Gauss evolution dt 0.01 max Gauss/charge residual 2.1316282072803006e-14 max energy residual 0.0036857568711639033 hidden w/links initial/final [1.2529119416669072, 1.343161777999801, 0.0005591273830170996, 1.612904560435266e-05] [1.24703396379456, 1.4291518854365908, -0.004742593116863279, 0.012367936225248623] mean [1.2569757793385954, 1.394794814920163, -0.005939505512145195, 0.005532596736428593]
Gauss sector integrated energy/charge ledger [-0.006260136297030409, 0.08563829719989458, -0.005301720499880499, 0.012351807179644327] max discrepancy 0.0003821584246831806
finite-time portal covariance zero lag [[0.0009579174134837922, -2.2386435499032126e-05], [-2.2386435499032126e-05, 9.46202740086352e-05]] unit lag [[-0.00019194421069549853, 1.7890933863938406e-05], [-2.5671095491132863e-05, 3.8246194262978946e-05]]
start nonuniform bright
Gauss evolution dt 0.02 max Gauss/charge residual 1.4210854715202004e-14 max energy residual 0.014420246644107237 hidden w/links initial/final [1.1869717384703637, 1.2242532342168964, 0.0014180597036572715, 9.298363168913358e-05] [1.20930436851765, 1.2654551366171536, 0.005696044049184836, 0.01142154779294769] mean [1.1950251817036777, 1.2346357444377274, -0.0007818676440223936, 0.002797983528768132]
Gauss sector integrated energy/charge ledger [0.021040218346325926, 0.039981832109973595, 0.004277984345527446, 0.011328564161258527] max discrepancy 0.0012924117009604358
finite-time portal covariance zero lag [[0.00037290263020240945, -3.7173324354589145e-05], [-3.7173324354589145e-05, 0.0002812233731844061]] unit lag [[-1.695377487079457e-05, -3.653697225628581e-05], [-3.760853238008366e-05, -7.881801321414072e-05]]
Gauss evolution dt 0.01 max Gauss/charge residual 2.1316282072803006e-14 max energy residual 0.003583406553502755 hidden w/links initial/final [1.1869717384703637, 1.2242532342168964, 0.0014180597036572715, 9.298363168913358e-05] [1.2082951530981718, 1.2648370958099797, 0.005664891060394061, 0.011368681911645726] mean [1.1941810480915507, 1.2340525713122188, -0.0007818817291129582, 0.0028343640052515577]
Gauss sector integrated energy/charge ledger [0.021002254602563577, 0.040278711583894455, 0.004246831356736817, 0.011275698279956685] max discrepancy 0.0003211600252444914
finite-time portal covariance zero lag [[0.0003702937621910771, -3.6300695189180224e-05], [-3.6300695189180224e-05, 0.0002787299644333408]] unit lag [[-1.584098970459673e-05, -3.612503440251049e-05], [-3.750392621752173e-05, -7.973293591407206e-05]]
neutral dynamical trivial-holonomy ground energy 67.88225099390857 golden prepared twist excess 0.043417595927806474 initial torque per link -0.08265157754856 total holonomy acceleration -1.9836378611654355
ALL FINAL ASSERTIONS PASSED; conditional unit matter/electric inertia only, not physical selection

```
