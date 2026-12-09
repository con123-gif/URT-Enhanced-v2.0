# Entropy dynamics 20261209T014027Z — fixed-charge rotor Liouville measure and connected sector currents
Conditional constructive calculation; not promoted, not physical gate closure. No RH work.

## Provenance and task
Original repository con123-gif/URT-Enhanced-v2.0, branch newtons-cathedral. Fetched AGENTS a45bff80c17a9ffcfe344ffd61366806e726226d, Claude STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00, docs/RESEARCH_STATE 3e308e61b16e9b270f3ad036d564d14143ebaafd. Previous run inspected seven named Dec8 packages, unchanged retained copies in scratch. Prior private title search retrieved own 004121Z and 164314Z, latest verified publication commit 2279fad35aa3abb59b37b91091a98ec17ccdb29d. Manager 011350Z, control_law 012848Z and geometric_transfer 012314Z private reports read after guessed direct public manager/control report paths returned 404; coordination from manager assignment: extend neutral reciprocal kinetic model to joint rotor and collective excitations with derived phase-space measure, not edge schedule. No full historical backfill or CI replay. Native NOV7 geometry exact Git blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348, path research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py; verified SHA1 and executed source prefix excluding frozen Delta and eta. No measured or target values in construction.

## Conditional action and exact autonomous currents
Use manager's explicitly hypothetical unit canonical Lorentzian kinetic, dimensionless time, complex vertex z and history h, fixed uniform native clock phase, unit common stripped portal gains. Original NOV7 entropy term pre-inserts frozen rails, so excluded. Full 49 nonconstant vertex coordinates and eight hidden coordinates, without selecting only bright directions; global constant excluded as in manager calculation. No external bath, refresh, temperature, feedback gain, or target odds. Uniform winding m=9 (actual minimizing native charge-one clock branch), h winding 2m=18; the uniform winding subspace is invariant under complex quadratic portal, cubic and quartic terms, so its nonlinear equations close exactly within this conditional extension. z and h here are uniform amplitudes per site with Hamiltonian and charge per site; restricting original identical sites divides both action and symplectic form by N. Not a derivation of physical clock chronology, unit inertia, compact gauge dynamics, Q161 charge or full continuum field. A charged sector Q>0 is used to expose the rotor; constructing net-neutral interacting copies and local Gauss law remains a step.

Let x=(z,h), k=diag(1,2) by respective blocks, p=xdot in these assumed canonical variables, B(z)=P^T[(Xz)^2] with actual geometry X=C Plinear U and hidden basis P. Stiffness a=diag(lambda)+c1(m), b=diag(18 I4,16 I4)+c2(2m), c_q(k)=2r²(1-cos(q theta−2pi k/N)), r=pi/e. Hamiltonian H=||p||²/2+V(x), V=(z*a z+h*b h)/2+||B||²/4−Re(h*B), charge Q=Im(x* k p), inertia I=||k x||². Phase symmetry (z,h)→(e^{iϕ}z,e^{2iϕ}h) commutes with H. Hamilton's equations xdot=p, pdot=−grad_R V; complex gradient implemented from exact real inner product, finite differences checked. The full phase-space Hamiltonian, not ad hoc master equation, is autonomous and reciprocal. 

In each hidden block s, define bare energy E_s=(||p_s||²+h_s*b_s h_s)/2 and charge Q_s=2 Im(h_s*p_s). Direct differentiation gives
  J_E,s = dE_s/dt = Re(p_s* B_s),
  J_Q,s = dQ_s/dt = 2 Im(h_s* B_s).
The vertex-plus-interaction energy compensates both hidden fluxes, and vertex charge compensates both hidden charge currents. These are real nonlinear signed energy and charge transfers, not population transition probabilities. In the portal-off control B=0 both currents vanish identically. Hamiltonian flow preserves Liouville volume and H,Q. Fine-grained relative entropy of an absolutely continuous ensemble with respect to the invariant shell measure is constant; no genuine entropy production from exact closed Hamiltonian alone. Any Boltzmann/kinetic entropy production must justify a coarse-grained limit rather than invoking one.

## First constructive route: fixed-Q collective excitation ellipsoid
Manager's circular dark d from the actual dodecahedral quadrupoles, ||d||=1, Kd=2d, B(d)=0 verified. omega=sqrt(2+c1(m))=1.4151178065360075. The rotating minimum is z0=sqrt(Q/omega)d, h0=0, p0=i omega k x0, E_min=omega Q. Complete square:
  H−omega Q=||p−i omega k x||²/2+V−omega² I/2.
With a−omega² PSD and b−4omega² I>2I, completing the hidden square leaves positive quartic coefficient 1/4−1/(2(b−4omega² I)). Thus minimum exact within this sector and compact finite H sets (a,b positive; original quartic square completion controls h). No particular Q magnitude selected.

Use manager's G(l) collective Hessian in the rotating frame (fully reconstructed). Realify each Hermitian block G. Let u=δx, v=δp−i omega k δx in rotating coordinates. Since h0=0, linear charge perturbation is δQ=(i x0)·v+2omega x0·u in real coordinates. At fixed Q eliminate v along phase direction i x0; contributes 4omega² r0 r0^T to stiffness of uniform u, r0=x0/||x0||. Remove phase coordinate parallel i x0 by quotienting global phase. All nonzero sidebands unaffected at this order. The shift from canonical momentum to v has unit Jacobian; the linear constraint and phase quotient give constant factors locally. Thus with D=114 real coordinates per site, N=24, reduced phase space dimension 2(DN−1). A uniform quadratic energy shell with excess ε has covariance of positions = [ε/(DN−1)] times inverse constrained stiffness; each complex sideband contributes twice real trace. This is microcanonical, not a prescribed Gibbs assumption. Positive uniform restricted eigenvalues and all nonzero sidebands verified numerically for Q=.1,1,10. Portal-off leaves 8 additional neutral zero directions; harmonic shell not normalizable there without conditioning or higher-order terms. 

All-sideband fixed-charge expected H5 fraction of total hidden coordinate norm: .5490984916577918, .5464410986031076, .5456751964869343 for Q=.1,1,10 respectively. These are ratios of expected field norms, not Hilbert-space occupation probabilities. For ε=omega the expected hidden squared norm in each quartet is printed. This is a different, controlled analytic route from the nonlinear uniform-winding shell below; do not compare total excitation energy conventions (full Fourier energy vs uniform per-site energy).

## Second constructive route: exact nonlinear constrained phase-space integration
Derive an exact finite-dimensional invariant preparation measure rather than imposing an entropy bath. Real dimension D=114. For fixed configuration x, let v=i k x, I=v·v. Decompose real p=(Q/I)v+u, u perpendicular v. Integrating delta(Q−v·p) contributes I^(-1/2). Remaining momentum space has D−1 real dimensions; integrate delta(E−V−Q²/(2I)−||u||²/2). Therefore
  dμ_E,Q(x) ∝ I^(-1/2) [E−V(x)−Q²/(2I)]_+^((D−3)/2) dx,
  p|x=(Q/I)v+sqrt(2K) e, K=E−V−Q²/(2I), e uniform on unit sphere in v-perpendicular.
This is the exact Liouville fixed-energy, fixed-charge shell marginal of the stated Hamiltonian, no fitted temperature. Normalizable for Q>0,E>E_min in this finite model: compact positions and positive lower bound on I from Q²<=I||p||², bounded momenta. Q is a conserved initial preparation label, not a universal scalar selected by native theory. The measure is invariant; no ergodicity or unique selection of this measure established. No claim that reduced finite MCMC equals exact physical dynamics.

The conditional rotor relation and connected current covariance follow immediately:
  E[J_E,s | x] = (Q/I) J_Q,s.
  Cov(J_E,s,J_E,t | x) = (2K/(D−1)) [delta_st ||B_s||²−J_Q,s J_Q,t/I].
Because the linear momentum constraint projects an isotropic sphere onto v-perpendicular, this predicts finite correlated fluctuations (off-diagonal sign can vary with rotor/portal configuration). This is a genuine algebraic relation for the conditional model, no chosen temperature or phenomenological flux coefficient. At fixed-Q invariant shell, internal conjugation with momentum reversal (x,p)→(conj x,−conj p) leaves H,Q invariant, reverses both hidden currents. Thus exact average stationary flux =0, despite nonlinear fluctuations and nonzero conditional means. The finite sample cross-covariance is noisy when tiny; covariance assertion uses normalized absolute error relative to geometric mean of diagonal values, not relative error to tiny off-diagonal.

### Executed calculations
Three energies E=omega Q+ε with Q=1, ε=(.25,1,4)omega. No experimental inputs; choose these dimensionless initial energies solely as trial preparations. Exact charge-constrained momenta sampled by isotropic Gaussian projection and sphere normalization. Four Metropolis starts from distinct conjugate circular orientations and radial perturbations; each 100000 iterations, 20000 adaptation warm-up, symmetric globally phase-averaged Gaussian proposals with numerical Hessian preconditioning. Adaptation freezes after warm-up, exact density acceptance, independent symmetry rotations preserve density. Proposal widths and seeds are computational choices, not physical parameters. Samples every 40 iterations, 2000 times by four starts; block-SE diagnostics not certified mixing/CI, and not proof of convergence from other components. 

Ratios of mean hidden norms P5/(P3+P5) .5443551145452931, .5416912712380774, .524840614834139. Corresponding bare hidden energy fractions .5184258123812511, .5129310042900725, .4994335329784276. Flux conditional mean and covariance independently tested from 32768 exact p|x draws at one saved configuration for each energy; numerical five-SE mean and normalized covariance checks passed, off-diagonal at first energy not accurately resolved by Monte Carlo. Ensemble mean flux estimates small relative to block diagnostics; middle-energy J_E3 is about 2.4 nominal block-SE from zero, so do not infer a physical net current from finite autocorrelated sampling. Exact symmetry gives zero stationary mean.

Then actual phase-space trajectories with symplectic velocity Verlet, 7 starts at exactly equal E,Q: 4 shell draws, and all excess kinetic energy prepared in the vertex, P3, or P5 sectors. E,Q assertions on all starts; time interval 100 canonical units, dt=.02,.01. Charge conserved within 1.05e-14 because each phase-symmetric kick and kinetic drift preserves it exactly algebraically. Max energy defect .002545880277952328→.0006355912260467278 (factor .24965). Max integrated current-vs-sector-ledger defect .0009671616770074998→.00024515946237702035. Nontrivial exchange: initially all P3 excess kinetic energy leads integrated currents −.5358880402443827,+.22763061734269782 to P3,P5 respectively at dt=.01; initially all P5 leads +.000037753879099576116,−.11145410474722361. Initially vertex-only produces positive energy in both sectors. This shows autonomous transfer from native portal in finite model, not stationary attracting bias. Same-energy initial states give different time-average hidden norms (e.g. all-P5 start P3≈2.62e−6 and P5≈.07823, all-P3 start .06277 and .00544). No arbitrary long-time claim; insufficient mixing in this uniform restriction and no external refresh used. Finer dt differences remaining about .00341 in maximum time-mean observable. All final local assertions passed. Earlier stages of same run without connected-covariance and flux-ledger checks also executed successfully; final stdout below is the complete final run.

## Concrete next repair, manager handoff
The derived map couples rotor charge and energy currents with a covariance set by actual available kinetic energy rather than beta. To address the physical reverse-amplitude gap: (i) add true local clock momenta and opposite-charge condensate partners on the 24 sites with Gauss projection, not simply independent copies; derive new constrained measure by multi-constraint Gram determinant (coarea), e.g. delta(Ap−q) gives det(AA^T)^(-1/2) and kinetic reserve E−V−q^T(AA^T)^−1q/2. Need derive valid gauge kinetic term, avoid arbitrary inertia. (ii) combine manager/hidden/energy lanes' symplectic residues and complete collision S-matrix to evaluate *time-dependent* correlation integral of the exact sector currents in the full signed Hamiltonian (not identify equal-time covariance with Kubo coefficient). Use physical preparation/neutrality and energy ledger, compare coherent source modes vs microcanonical without fitted temperature. This provides a tested exact conditional energy and current relation and new numerical preparation mechanism; no universal physical occupation or theta-normalized electromagnetic coupling, no manager-independent reproduction, no notification candidate. Preserve all original archives and schedules.

## Reproduce
From unchanged repo checkout extract exact source blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 to a fresh scratch nov7.py (git cat-file blob). Save following code as entropy_rotor_microcanonical.py and run OPENBLAS_NUM_THREADS=1 python -u entropy_rotor_microcanonical.py nov7.py. Python NumPy SciPy. Local executed output, not CI; rounding/basis variation possible. Seed fixed for reproducibility only.

```python
"""Conditional NOV7 fixed-charge phase-space measure and autonomous trajectories.
Reproduce: OPENBLAS_NUM_THREADS=1 python -u entropy_rotor_microcanonical.py nov7.py
No measured values, frozen output, target odds or adjustable physical coefficient.
"""
import sys,hashlib
from pathlib import Path
import numpy as np
from scipy.linalg import eigh,null_space

p=Path(sys.argv[1]);src=p.read_bytes();assert hashlib.sha1(b'blob '+str(len(src)).encode()+b'\0'+src).hexdigest()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
s={};exec('\n'.join(l for l in src.decode().split('# For any 50-component complex vertex scalar')[0].splitlines() if not l.startswith(('Delta=','eta='))),s)
assert 'Delta' not in s and 'eta' not in s
ix=[i for g in s['geom'].values() for i in range(g['offset'],g['offset']+g['V'])];K=(s['D']@s['D']+s['Cbridge'])[np.ix_(ix,ix)];R=s['C']@s['Plinear'];w,U=eigh(K);sel=w>1e-8;U=U[:,sel];w=w[sel];X=R@U
P=np.column_stack([eigh(s['P'+str(k)])[1][:,-4:] for k in [3,5]])
T=np.einsum('fa,fi,fj->aij',P,X,X);n=len(w);N=s['N'];r=s['r'];theta=s['theta'];clock=lambda q,k:2*r*r*(1-np.cos(q*theta-2*np.pi*k/N))
g=s['geom']['dodecahedron'];V=np.zeros((50,5));V[g['v_offset']:g['v_offset']+g['V']]=s['whiten'](s['harmonic_moments'](g['points'])[:,3:]);d=U.T@(V[:,0]+1j*V[:,1])/np.sqrt(2)
assert np.linalg.norm((w-2)*d)<1e-10 and np.linalg.norm(P.T@(X@d)**2)<1e-12
m=int(np.argmin(clock(1,np.arange(N))));omega=np.sqrt(2+clock(1,m));a0=w+clock(1,m);b0=np.repeat([18.,16.],4)+clock(2,2*m)
diag=np.r_[a0,b0];charge=np.r_[np.ones(n),np.full(8,2.)];dim=len(diag);D=2*dim
real=lambda z:np.concatenate((z.real,z.imag),axis=-1)
complexify=lambda x:x[...,:dim]+1j*x[...,dim:]
realmat=lambda a:np.block([[a.real,-a.imag],[a.imag,a.real]])
print('dimensions and minimum frequency',n,dim,D,omega,'winding',m)

def vg(x,grad=False,portal=True):
    z=x[...,:n];h=x[...,n:];f=z@X.T;B=(f*f)@P*portal
    v=.5*np.sum(diag*abs(x)**2,axis=-1)+.25*np.sum(abs(B)**2,axis=-1)-np.real(np.sum(h.conj()*B,axis=-1))
    if not grad:return v
    gz=a0*z+2*(f.conj()*((.5*B-h)@P.T))@X*portal;gh=b0*h-B
    return v,np.concatenate((gz,gh),axis=-1)
def inertia(x):return np.sum(charge**2*abs(x)**2,axis=-1)
def Qval(x,p):return np.sum(charge*np.imag(x.conj()*p),axis=-1)
def eff(x,Q,portal=True):return vg(x,portal=portal)+Q*Q/(2*inertia(x))
def logdensity(x,E,Q,portal=True):
    I=inertia(x);k=E-eff(x,Q,portal);valid=k>0
    return np.where(valid,.5*(D-3)*np.log(np.maximum(k,1e-300))-.5*np.log(I),-np.inf)
def momentum(x,E,Q,rng,portal=True):
    v=1j*charge*x;I=inertia(x);u=rng.normal(size=x.shape)+1j*rng.normal(size=x.shape)
    u-=v*(np.real(np.sum(v.conj()*u,axis=-1))/I)[...,None]
    p=v*(Q/I)[...,None]+u*np.sqrt(2*(E-eff(x,Q,portal))/np.sum(abs(u)**2,axis=-1))[...,None]
    assert np.max(abs(Qval(x,p)-Q))<1e-10
    assert np.max(abs(.5*np.sum(abs(p)**2,axis=-1)+vg(x,portal=portal)-E))<1e-10
    return p

def hessian(Q,l=0,portal=True):
    z=np.sqrt(Q/omega)*d;J=2*np.einsum('aij,j->ai',T,z)*portal
    a=w+clock(1,m+l)-omega**2;b=np.repeat([18.,16.],4)+clock(2,2*m+l)-4*omega**2
    G=np.block([[np.diag(a)+J.conj().T@J/2,-J.conj().T],[-J,np.diag(b)]])
    return G

def uniform_hessian(Q,portal=True):
    x=np.r_[np.sqrt(Q/omega)*d,np.zeros(8)];rr=real(x)/np.linalg.norm(x);phase=real(1j*x)/np.linalg.norm(x)
    A=realmat(hessian(Q,portal=portal))+4*omega**2*np.outer(rr,rr)
    return x,A,phase

# First route: exact linearized fixed-Q ellipsoid, all 24 collective sidebands.
# In real variables the phase coordinate and its conjugate conserved charge
# are removed, leaving 2*(D*N-1) energy-carrying phase-space dimensions.
hid=np.r_[np.arange(n,dim),np.arange(dim+n,D)];sector3=np.r_[np.arange(n,n+4),np.arange(dim+n,dim+n+4)]
sector5=np.r_[np.arange(n+4,dim),np.arange(dim+n+4,D)]
for Q in (.1,1.,10.):
    for portal in (True,False):
        x,A,phase=uniform_hessian(Q,portal);z=null_space(phase[None,:]);Ared=z.T@A@z;ev,uu=eigh(Ared)
        null=ev<1e-9;assert ev.min()>-1e-9
        if np.any(null):
            # Additional neutral zero modes if portal off: quadratic shell
            # cannot be normalized without conditioning their positions.
            print('linear zero mode control',Q,portal,int(null.sum()));continue
        cov=z@((uu/ev)@uu.T)@z.T
        traces=[np.trace(cov[np.ix_(ls,ls)]) for ls in (sector3,sector5)]
        uniform=traces.copy()
        for l in range(1,N):
            G=hessian(Q,l,portal);assert eigh(G,eigvals_only=True).min()>0
            inv=np.linalg.inv(G);traces[0]+=2*np.trace(inv[n:n+4,n:n+4]).real;traces[1]+=2*np.trace(inv[n+4:,n+4:]).real
        Eex=omega;fac=2*Eex/(2*(D*N-1));print('linear full fixed-charge ellipsoid',Q,portal,'uniform traces',uniform,'all traces',traces,'H5 coordinate fraction',traces[1]/sum(traces),'expected |h|² for excess omega',np.array(traces)*fac)

# Second route: nonlinear exact configuration marginal at fixed E and Q, in
# the invariant uniform-winding subspace. Numerical MCMC is NOT real dynamics.
rng=np.random.default_rng(20261209)
Q=1.;x0,A,phase=uniform_hessian(Q);assert abs(eff(x0,Q)-omega*Q)<1e-10
val,vec=eigh(A);assert val.min()>-1e-9
# Proposal preconditioner is numerical only; detailed balance independent of it.
scale=1/np.sqrt(np.maximum(val,omega**2/100));pre=(vec*scale)@vec.T
# Independent gradient and fixed-Q radial Hessian checks.
for _ in range(5):
    x=x0+.05*(rng.normal(size=dim)+1j*rng.normal(size=dim));u=rng.normal(size=dim)+1j*rng.normal(size=dim);u/=np.linalg.norm(u)
    v,gr=vg(x,True);e=1e-5;fd=(vg(x+e*u)-vg(x-e*u))/(2*e);assert abs(fd-np.vdot(u,gr).real)<1e-8
    u=(rng.normal(size=dim)+1j*rng.normal(size=dim));u/=np.linalg.norm(u);e=1e-4
    fd=(eff(x0+e*u,Q)+eff(x0-e*u,Q)-2*eff(x0,Q))/e**2
    assert abs(fd-real(u)@A@real(u))<2e-6

def measure(x,p):
    h=x[...,n:];hp=p[...,n:];hs=abs(h)**2;he=.5*(abs(hp)**2+b0*hs);hq=2*np.imag(h.conj()*hp)
    return np.stack((hs[...,:4].sum(-1),hs[...,4:].sum(-1),he[...,:4].sum(-1),he[...,4:].sum(-1),hq[...,:4].sum(-1),hq[...,4:].sum(-1),inertia(x)),axis=-1)

def flux(x,p):
    h=x[...,n:];hp=p[...,n:];B=((x[...,:n]@X.T)**2)@P
    j=np.real(hp.conj()*B);k=2*np.imag(h.conj()*B)
    return np.stack((j[...,:4].sum(-1),j[...,4:].sum(-1),k[...,:4].sum(-1),k[...,4:].sum(-1)),axis=-1)

def sample(E,steps=100000,nc=4):
    # Two distinct circular ground orientations and two radial perturbations.
    x=np.tile(x0,(nc,1));x[1]=x[1].conj();x[2]*=1.02;x[3]*=.98
    lp=logdensity(x,E,Q);assert np.all(np.isfinite(lp));accepted=np.zeros(nc);kstep=np.full(nc,1.5*np.sqrt(2*(E-omega*Q))/D)
    records=[];snap=[];window=np.zeros(nc);flows=[]
    for t in range(steps):
        # Fixed symmetric proposal in a phase-covariant local frame; to avoid
        # state-dependent proposal density, independently rotate the *proposal*
        # by a uniform global phase, yielding a symmetric mixture.
        delta=complexify(rng.normal(size=(nc,D))@pre)*np.exp(1j*rng.uniform(0,2*np.pi,(nc,1))*charge)
        trial=x+kstep[:,None]*delta;lnew=logdensity(trial,E,Q);ac=np.log(rng.random(nc))<lnew-lp
        x[ac]=trial[ac];lp[ac]=lnew[ac];window+=ac
        if t<20000 and (t+1)%1000==0:
            kstep*=np.exp(.6*(window/1000-.25));window[:]=0
        if t>=20000:accepted+=ac
        # Exact global U(1) symmetry move, preserves density, physical phase not fixed.
        if t%10==0:x*=np.exp(1j*rng.uniform(0,2*np.pi,(nc,1))*charge)
        if t>=20000 and t%40==0:
            p=momentum(x,E,Q,rng);records.append(measure(x,p));flows.append(flux(x,p))
            if t%10000==0:snap.append((x.copy(),p.copy()))
    rec=np.array(records);assert rec.shape[0]%10==0
    # Block means across time and independent starts; crude mixing diagnostics,
    # not certified confidence intervals for correlated MCMC.
    means=rec.mean(axis=0);bm=rec.reshape(10,-1,nc,rec.shape[-1]).mean(axis=1);se=bm.reshape(-1,rec.shape[-1]).std(axis=0,ddof=1)/np.sqrt(10*nc)
    print('nonlinear shell E excess',E-omega*Q,'accept',accepted/(steps-20000),'proposal',kstep)
    print('means by start [P3norm,P5norm,P3energy,P5energy,P3charge,P5charge,inertia]',means.tolist())
    avg=means.mean(axis=0);print('nonlinear shell means',avg,'block-SE diagnostic',se,'coordinate P5 fraction',avg[1]/(avg[0]+avg[1]),'energy P5 fraction',avg[3]/(avg[2]+avg[3]))
    f=np.array(flows);fm=f.reshape(10,-1,nc,4).mean(axis=1).reshape(-1,4)
    print('shell flux [energy3,energy5,charge3,charge5] means',fm.mean(0),'block-SE',fm.std(0,ddof=1)/np.sqrt(len(fm)))
    # Test the conditional momentum expectation with fixed sampled positions:
    # E[p|x]=Q i q x/I, so E[energy flux|x]=Q/I * charge flux.
    xs=np.repeat(snap[-1][0][:1],32768,axis=0);ps=momentum(xs,E,Q,rng);ff=flux(xs,ps)
    th=Q/inertia(xs[0])*ff[0,2:];se=ff[:,:2].std(0,ddof=1)/np.sqrt(len(ff))
    assert np.all(abs(ff[:,:2].mean(0)-th)<5*se+1e-12)
    print('conditional rotor flux test predicted',th,'actual',ff[:,:2].mean(0),'MC-SE',se)
    B=P.T@(X@xs[0,:n])**2;I=inertia(xs[0]);avail=E-eff(xs[0],Q)
    cc=2*avail/(D-1)*(np.diag([np.linalg.norm(B[:4])**2,np.linalg.norm(B[4:])**2])-np.outer(ff[0,2:],ff[0,2:])/I)
    mc=np.cov(ff[:,:2].T);assert np.max(abs(mc-cc)/np.sqrt(np.outer(np.diag(cc),np.diag(cc))))<.04
    print('conditional connected flux covariance exact',cc.tolist(),'sample',mc.tolist())
    return snap,avg

def evolve(x,p,E,dt,Tend):
    # Actual autonomous Hamiltonian dynamics: symplectic Verlet, exact U(1)
    # discrete momentum conservation, approximate energy with step convergence.
    initial=measure(x,p);acc=[];errE=errQ=0.;cur=flux(x,p);work=np.zeros_like(cur)
    steps=int(round(Tend/dt));_,force=vg(x,True)
    for j in range(steps):
        p-=.5*dt*force;x+=dt*p;_,force=vg(x,True);p-=.5*dt*force
        new=flux(x,p);work+=.5*dt*(cur+new);cur=new
        if (j+1)%max(1,int(round(.1/dt)))==0:
            errE=max(errE,np.max(abs(.5*np.sum(abs(p)**2,axis=-1)+vg(x)-E)));errQ=max(errQ,np.max(abs(Qval(x,p)-Q)));acc.append(measure(x,p))
    acc=np.array(acc);avg=acc.mean(axis=0);assert errQ<1e-10
    difference=measure(x,p)[:,2:6]-initial[:,2:6];workerr=np.max(abs(work-difference));
    print('autonomous Verlet dt',dt,'energy max error',errE,'charge max error',errQ,'time averaged hidden norms',avg[:,:2].tolist(),'initial/final hidden energy',initial[:,2:4].sum(-1).tolist(),acc[-1,:,2:4].sum(-1).tolist())
    print('integrated sector currents energy3/5 charge3/5',work.tolist(),'max ledger residual',workerr)
    return avg,errE,workerr

for ex in (.25*omega,omega,4*omega):
    E=Q*omega+ex;snap,est=sample(E)
    if ex==omega:
        # Four fixed-energy starts from a sampled shell, and three explicitly
        # prepared states with all excess kinetic energy in different fields.
        xx,pp=snap[-1];xn=np.tile(x0,(3,1));pn=1j*charge*xn*(Q/inertia(xn))[:,None]
        v=rng.normal(size=(3,dim))+1j*rng.normal(size=(3,dim));v[0,n:]=0;v[1,:n]=0;v[1,n+4:]=0;v[2,:n+4]=0
        v-=1j*charge*xn*(Qval(xn,v)/inertia(xn))[:,None];v*=np.sqrt(2*ex/np.sum(abs(v)**2,axis=-1))[:,None];pn+=v
        xx=np.concatenate((xx,xn));pp=np.concatenate((pp,pn));assert np.max(abs(Qval(xx,pp)-Q))<1e-10
        assert np.max(abs(.5*np.sum(abs(pp)**2,axis=-1)+vg(xx)-E))<1e-10
        m1,e1,j1=evolve(xx.copy(),pp.copy(),E,.02,100.);m2,e2,j2=evolve(xx.copy(),pp.copy(),E,.01,100.)
        assert e2<.4*e1
        assert j2<.5*j1
        print('time-mean refinement max difference',np.max(abs(m1-m2)),'not assumed ergodic')
print('ALL FINAL ASSERTIONS PASSED; conditional kinetic and fixed-charge measure, not a native bias theorem')

```

```text
dimensions and minimum frequency 49 57 114 1.4151178065360075 winding 9
linear full fixed-charge ellipsoid 0.1 True uniform traces [np.float64(0.8139141973733028), np.float64(1.3315930112027106)] all traces [np.float64(15.58569816047319), np.float64(18.97993950566774)] H5 coordinate fraction 0.5490984916577918 expected |h|² for excess omega [0.0080642  0.00982042]
linear zero mode control 0.1 False 8
linear full fixed-charge ellipsoid 1.0 True uniform traces [np.float64(0.8732083095038946), np.float64(1.3323517604633959)] all traces [np.float64(16.011341515288535), np.float64(19.290228944415908)] H5 coordinate fraction 0.5464410986031076 expected |h|² for excess omega [0.00828444 0.00998097]
linear zero mode control 1.0 False 8
linear full fixed-charge ellipsoid 10.0 True uniform traces [np.float64(0.9356658748904836), np.float64(1.333150990435434)] all traces [np.float64(17.041537877675943), np.float64(20.468053819502554)] H5 coordinate fraction 0.5456751964869343 expected |h|² for excess omega [0.00881747 0.01059039]
linear zero mode control 10.0 False 8
nonlinear shell E excess 0.3537794516340018 accept [0.2526375 0.2524625 0.236975  0.2496375] proposal [0.00861285 0.00865948 0.00899307 0.00870115]
means by start [P3norm,P5norm,P3energy,P5energy,P3charge,P5charge,inertia] [[0.0028501056948938776, 0.003335609937966421, 0.0494523656574062, 0.052784150851325026, 0.01587195548174137, 0.018817283016719505, 0.7125729376578108], [0.0026979688820815534, 0.003293899362343949, 0.04786337953083014, 0.052170988906671927, 0.015233548140078372, 0.0184438324736538, 0.7116816320197751], [0.0029472510606139563, 0.003356543964134672, 0.05152694050225925, 0.05264731766182918, 0.01684043820021185, 0.018662050645645488, 0.7111045166455909], [0.002637491174214055, 0.0033142293992203184, 0.04674274125854329, 0.05294980319315883, 0.014638774456022602, 0.018880396146228336, 0.7102733440800484]]
nonlinear shell means [0.0027832  0.00332507 0.04889636 0.05263807 0.01564618 0.01870089
 0.71140811] block-SE diagnostic [4.80923429e-05 5.00240894e-05 6.46920432e-04 6.25213232e-04
 2.91566877e-04 2.96459743e-04 4.33756337e-04] coordinate P5 fraction 0.5443551145452931 energy P5 fraction 0.5184258123812511
shell flux [energy3,energy5,charge3,charge5] means [-1.24250544e-04  4.93050544e-05 -2.19850056e-05  2.63748281e-05] block-SE [1.75840908e-04 1.60869573e-04 1.17518153e-04 9.05959581e-05]
conditional rotor flux test predicted [ 0.00284389 -0.01084728] actual [ 0.00281525 -0.01090108] MC-SE [3.55635299e-05 3.73105056e-05]
conditional connected flux covariance exact [[4.158169617978253e-05, 6.558467261183803e-08], [6.558467261183803e-08, 4.53191626929867e-05]] sample [[4.144380837153357e-05, -7.914099594982678e-08], [-7.914099594982678e-08, 4.5615475218533574e-05]]
nonlinear shell E excess 1.4151178065360075 accept [0.24505   0.24775   0.24415   0.2595125] proposal [0.01651719 0.01650729 0.01656682 0.01601942]
means by start [P3norm,P5norm,P3energy,P5energy,P3charge,P5charge,inertia] [[0.009533379003490421, 0.011231116115277266, 0.17308385137306712, 0.1803003892521175, 0.04926109763944931, 0.056775542559384315, 0.7850433721181693], [0.009845138466051024, 0.011696582337950085, 0.17492264196629542, 0.18680353026776275, 0.04988121750050274, 0.06006417173135393, 0.7891739035637293], [0.009834611566077981, 0.011278042000698468, 0.176225308814097, 0.18394795472117154, 0.05063662221263754, 0.05820604666742027, 0.7872165502550736], [0.009592028860754746, 0.011659446029137458, 0.17515395753146865, 0.18546932349704054, 0.05005098651257587, 0.05934042913953271, 0.7867643807350425]]
nonlinear shell means [0.00970129 0.0114663  0.17484644 0.1841303  0.04995748 0.05859655
 0.78704955] block-SE diagnostic [0.0001348  0.00015563 0.00162191 0.001657   0.0007391  0.00082583
 0.00093046] coordinate P5 fraction 0.5416912712380774 energy P5 fraction 0.5129310042900725
shell flux [energy3,energy5,charge3,charge5] means [-6.21806710e-04 -1.01872583e-04 -2.58990404e-04 -7.26780354e-05] block-SE [2.63451554e-04 1.47872932e-04 1.54506503e-04 7.88900864e-05]
conditional rotor flux test predicted [-0.00948247  0.00491498] actual [-0.0095928  0.0049095] MC-SE [8.67639099e-05 3.15967952e-05]
conditional connected flux covariance exact [[0.00025145263777463973, 5.073900531707773e-07], [5.073900531707773e-07, 3.249894949850041e-05]] sample [[0.0002466767197906983, 3.751725233442641e-07], [3.751725233442641e-07, 3.271417757230769e-05]]
autonomous Verlet dt 0.02 energy max error 0.002545880277952328 charge max error 5.995204332975845e-15 time averaged hidden norms [[0.009246619214851494, 0.009880527167265115], [0.010681466899981909, 0.013609829574673925], [0.00377104584268591, 0.015185986236229838], [0.008855309603654632, 0.0128727323454978], [0.0008087947390237952, 0.0006975528037237607], [0.06299826477242428, 0.005396213006114644], [2.656569460700868e-06, 0.07836564213729785]] initial/final hidden energy [0.3240427341193265, 0.4207833671989787, 0.2752777508616526, 0.28245257333605756, 0.0, 1.4151178065360073, 1.4151178065360077] [0.372865426849314, 0.44534526129559077, 0.3081614734343482, 0.4247585673909546, 0.01890523995379607, 1.11206529969664, 1.304658506171648]
integrated sector currents energy3/5 charge3/5 [[-0.018768112232955925, 0.06755350817470882, -0.007446485048052977, 0.032420136982781046], [-0.001457208121455049, 0.025888887966281325, -0.0009249259323620011, 0.006945515814643984], [0.008548899193284868, 0.024220893230184268, 0.0018022334662186005, 0.01130338982211416], [0.10356556053995002, 0.03862195231710762, 0.04252470485684432, 0.008119436170556077], [0.008206560366438919, 0.0106815263056623, -0.001306093697726883, 0.004960089095240767], [-0.5304718141718161, 0.22630116988965937, -0.11588291464232062, 0.11309690421381978], [3.754027068074203e-05, -0.11146403423510387, 1.7609796593351334e-05, -0.05411284820853242]] max ledger residual 0.0009671616770074998
autonomous Verlet dt 0.01 energy max error 0.0006355912260467278 charge max error 1.0436096431476471e-14 time averaged hidden norms [[0.009231921065363465, 0.009878275618276757], [0.0106618933815041, 0.013649001455786073], [0.003774428912619001, 0.015142838602391859], [0.008861498130459847, 0.012831135518655466], [0.0008066675768543415, 0.0006976063495048001], [0.06276518845785384, 0.005442479909533294], [2.621725218146631e-06, 0.07822803712232937]] initial/final hidden energy [0.3240427341193265, 0.4207833671989787, 0.2752777508616526, 0.28245257333605756, 0.0, 1.4151178065360073, 1.4151178065360077] [0.37122503952111174, 0.44816377211176195, 0.3079744637441974, 0.42446858875141114, 0.01867213937111127, 1.107145818328218, 1.3039466231150874]
integrated sector currents energy3/5 charge3/5 [[-0.021352084224500963, 0.068520868937742, -0.008359633718681878, 0.03291198191029876], [0.00010217733013349246, 0.027247980111146777, -0.00028494079854036655, 0.007795506961586927], [0.00869655680727608, 0.023971982736373246, 0.0016751800231592365, 0.010878625785815327], [0.10452912378987862, 0.037454365363554176, 0.04324710006235382, 0.007538797818064845], [0.00801071335417877, 0.010657348805019135, -0.0014331511823515025, 0.004929033089358104], [-0.5358880402443827, 0.22763061734269782, -0.11560235859793032, 0.11369320105845512], [3.7753879099576116e-05, -0.11145410474722361, 1.7695469296265405e-05, -0.05367074459331039]] max ledger residual 0.00024515946237702035
time-mean refinement max difference 0.003412310212408176 not assumed ergodic
nonlinear shell E excess 5.66047122614403 accept [0.247325  0.2484375 0.2513125 0.2407875] proposal [0.02178342 0.02171817 0.02161417 0.02199355]
means by start [P3norm,P5norm,P3energy,P5energy,P3charge,P5charge,inertia] [[0.027052963422709447, 0.03089541068426078, 0.48665489262014217, 0.49660234521848795, 0.061311132895906985, 0.07799903491438556, 1.644770471027915], [0.02843126160921823, 0.029241459742042068, 0.5057099034336077, 0.4894623463361636, 0.06832107704364386, 0.07201956683564134, 1.6298729358486823], [0.028102196782260145, 0.031021138908324742, 0.5028203596404549, 0.5002492489613374, 0.07014774630481554, 0.07337225612369766, 1.6439398451117229], [0.02744814711825587, 0.03148599864599031, 0.4989240909646156, 0.5032820308834395, 0.06796213958747498, 0.07724349155791245, 1.642390108780055]]
nonlinear shell means [0.02775864 0.030661   0.49852731 0.49739899 0.06693552 0.07515859
 1.64024334] block-SE diagnostic [0.00049012 0.00050592 0.00500617 0.00446015 0.00139227 0.00155597
 0.00441876] coordinate P5 fraction 0.524840614834139 energy P5 fraction 0.4994335329784276
shell flux [energy3,energy5,charge3,charge5] means [-9.77522450e-04 -5.09471350e-05 -2.99131000e-04  2.14805375e-05] block-SE [0.00076487 0.00026299 0.00061761 0.00016912]
conditional rotor flux test predicted [0.01130583 0.00631025] actual [0.01069722 0.00636792] MC-SE [3.74305974e-04 7.24627547e-05]
conditional connected flux covariance exact [[0.0045885512428322315, -6.6211048114510135e-06], [-6.6211048114510135e-06, 0.0001718116467518864]] sample [[0.0045909594031964835, -6.912466034213878e-06], [-6.912466034213878e-06, 0.0001720598797255894]]
ALL FINAL ASSERTIONS PASSED; conditional kinetic and fixed-charge measure, not a native bias theorem

```
