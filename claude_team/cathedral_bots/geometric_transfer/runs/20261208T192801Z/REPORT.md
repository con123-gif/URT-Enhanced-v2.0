# Real-neutral periodic branches, spontaneous orientation instability and outgoing radiation
Run 20261208T192801Z. Constructive conditional result for manager review, not a physical gate closure. No RH work.

## Provenance and scope
Read branch newtons-cathedral claude_team/STATE.md, leading docs/RESEARCH_STATE.md, AGENTS.md (blob a45bff80c17a9ffcfe344ffd61366806e726226d), and public geometric_transfer 182417Z, energy_exchange 185223Z, source_interactions 191659Z, research_manager 191342Z reports/certificate. All seven named Dec8 source packages materialized; principal report sections inspected, not complete archive/CI replay. Private title search for ZIP checkpoints returned no hits; metadata listing recovered latest geometric, source and energy worker packages and materialized them. Used source from original_action_selective_transfer archive, verified actual NOV7 Git blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 in every script (geometry prefix, exclude frozen rail definitions). Source path research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py. Previous real-neutral hypothesis from geometric_transfer/runs/20261208T182417Z/REPORT.md retained, not promoted as original action. Manager asked for a periodic real-neutral orbit and radiation / sideband analysis. Historical queue and full CI not rerun; no original files or RH archives modified.

## 1. Constructive periodic family
Use native all-five vertex stiffness K=(D^2+Cbridge)|vertices, R=C Plinear, F=[F3,F5] orthonormal hidden face basis, M=diag(18 I4,16 I4) from actual Hbits occupancy isometry U. Retain 24-clock c(m,q)=2r^2(1-cos(2pi m/24-q theta)). Signed exchange C2=(15I-Hbits) hadamard (U J U^T) obeys C2 U=U J/2, verified again. These are native finite operators. Hypothesis: canonical unit Lorentzian kinetic terms, unit spatial-gradient speed (only in linear perturbation/radiation tests), fixed golden holonomy, two opposite-charge vertex/hidden copies, unsuppressed cubic gains and real neutral mediator as previous run. None is derived physical time/charge normalization. For each charge-one field z_i and charge-two hidden y_i, h_i=F^T(Rz_i)^2; neutral h_R=Re(2 F^T[(Rz_+)(Rz_-)]). Potential is half quadratic stiffnesses plus ||h_i||^2/4-Re(y_i^* h_i) for each charged copy and ||h_R||^2/4-v^T h_R for real neutral v. Gauge charges are opposite signs. Select opposite clock windings +/-m, m=argmin c(m,1)=9, hidden +/-2m, neutral zero. Fixed clock holonomy; no dynamical gauge fluctuations. Equal copies z+=z-=z(t), y+=y-=y(t) in these winding frames give equal/opposite charge densities and zero total gauge charge, even for complex temporal evolution. Clock current and free holonomy stationarity are NOT proved.

Let z,y real first. Define h=F^T(Rz)^2, B=2F^T diag(Rz)R, Kc=K+c(m,1), Mc=M+c(2m,2). Exact equations on equal copies are
  z''=-Kc z-B^T(3h/2-y-v), y''=-Mc y+h, v''=-M v+2h.
Energy per site E=||z'||^2+||y'||^2+||v'||^2/2+z^T Kc z+y^T Mc y+v^T Mv/2-2y^T h-2v^T h+3||h||^2/2. Differentiate and substitute equations for exact conservation. These equations form an invariant standing-wave subspace (not an externally forced oscillation). The cyclic spatial coordinate permutation is a common C3 symmetry of the actual all-five coordinates. Its averaging projectors Av,Af commute with K/hidden projectors and R Av=Af R; verified from original geometry. In the fixed subspace retain every bright eigenvector of K, deleting only its per-eigenspace kernel of R; this is closed since the nonlinear forces are in im R^T. Retained 8 vertex and 4 hidden coordinates. All omitted dark modes satisfy free oscillator equations. The remaining C3-breaking bright subspace has 20 vertex, 4 hidden coordinates.

For each chosen lowest two bright eigenmodes fix the initial displacement component A and initial velocities zero. Solve all velocities at a variable half-period equal zero. Time reversal gives a periodic trajectory of twice that period for an exact root. Numerical roots (not interval-certified) for amplitudes .125,.25,.5 on the first branch and .125,.25,.375 on the second. Max half-period velocity residual 1.06e-11, max full-period state residual 5.27e-10, max energy range 1.63e-12. A is a prepared energy/initial condition, not a fitted law coefficient. At A=.5 first branch, period 4.4132129561 and coherent charged P5 fraction .99550937178 (time average of norms); second branch A=.25 period 4.06679220465 and P5 fraction .00055867730. No identification with quantum populations or reverse rates. The initial attempted dark pure dipole pump failed: the actual all-five portal has mixed dipole/quadrupole components, so the supposed exact zero source was false. Exploratory failed assertion recorded; replaced with actual periodic shooting. The first continuation to second-branch .5 failed; smaller step .375 succeeded. No claim of global existence/uniqueness.

## 2. Floquet computation and actual autonomous phase generation
At the real orbit, use spatial clock real Fourier bases (l=0 and 12 singly, l=1..11 paired), all 24 indices. Hessian in charged real/imag coordinates: diagonal vertex block K_l+B^T B/2 plus +/- C, C=2R^T diag(F(h/2-y))R; vertex-hidden blocks -B^T and -B. For neutral term, derivative of h_R at real background is B for the real part of each z and zero for imag. Its Hessian adds half of derivative Gram, cross-copy mixed +/- C0 where C0=2R^T diag(F(h-v))R, and coupling to v of -B^T. Clock kinetic is original covariant Laplacian with opposite winding/charge. k^2 I is the declared canonical spatial gradient. Monodromy of X''=-H(t)X is symplectic; checked on every run. Directional finite-difference Hessian check max absolute discrepancy 1.52e-8. 52 full C3-fixed-sector monodromies (two orbits, all clock pairs, k=0 and half linear frequency). No appreciable growth; largest rate ~1.9e-7 at phase/time neutral multiplier, tight rerun ~1.44e-7. This is not proof of spectral/orbital stability, since no full spatial scan or validated root/gap.

Crucially C3-breaking complementary bright modes are not stable: at l=0, real/imag and symmetric/antisymmetric copy combinations decouple. In the symmetric imaginary sector vertex Hessian is Kc+B^T B/2-C-C0 and hidden coupling -B. Sixteen complementary monodromies (two orbits, two k, four symmetry types). First branch A=.5 at k=0 has growth .00364313871175; other sampled cases no appreciable growth. Full active imaginary monodromy independently reconstructed without C3 reduction yields multiplier 1.01620789263871 and growth .00364313871176, eigen residual 5.97e-15. The fixed-sector-only analysis would miss this unstable direction. Complement at nonzero clock indices and dynamical gauge perturbations remain unchecked.

Then integrate actual full bright nonlinear equal-copy complex evolution (28 vertex, 8 charged hidden, 8 real neutral). The complex acceleration is z''=-Kc z-B^*(h/2-y+Re h-v), y''=-Mc y+h, v''=-Mv+2 Re h. Energy is the obvious real extension of prior E with contact ||h||^2/2+||Re h||^2 and neutral coupling -2v^T Re h. Start at the computed standing orbit plus signed infinitesimal imaginary perturbation .001 times normalized unstable eigenvector (both positions and velocities). Not a prepared finite phase: phase increases dynamically from the linear instability. 300 periods, both mirror signs, tight tolerance and strictly real zero-seed control. At tight tolerance early measured exponential growth .00364310491581 agrees with Floquet, final imaginary coordinate norm .07697426306, and signed hidden current j=y^*(iJ/2)y/||y||^2 reaches +2.091372912e-6 stroboscopically. Mirror gives exactly opposite sign numerically, zero-seed current exactly zero. Tight energy drift 1.59e-10; two-tolerance J discrepancy 4.46e-11. This is genuine dynamical symmetry breaking in a conditional finite Hamiltonian, not selection of a unique sign or an attractor, nor a physical reverse amplitude. P5 fraction remains .99556..99577 at sampled stroboscopic times, i.e. this unstable branch does not produce desired strongly P3-dominant state. No comparison to frozen targets used in the calculation. Canonical time and real-neutral sector are hypotheses.

## 3. Distinct constructive radiation route
The self-generated standing source h_R(t) has even temporal harmonics (checked odd Fourier norm small). Use exact outgoing Green function for a declared neutral Klein-Gordon field in 3D, (partial_t^2 - Laplacian + M)v=h_R(t) g(x). g=exp(-|x|^2/(2L^2)); spatial envelope is externally prescribed diagnostic, not a localized self-consistent source; no width selected by geometry. For harmonic coefficient h_l at positive frequency Omega=ell*2pi/T and sector mass squared mu, k=sqrt(Omega^2-mu) if open. Outgoing far field positive-frequency amplitude h_l ghat(k)e^(ikr)/(4pi r), ghat(k)=(2pi)^(3/2)L^3 exp(-k^2 L^2/2). Real field time-average flux -v_t v_r gives P=Omega k ||h_l||^2 |ghat(k)|^2/(2pi); closed channels give zero. Time reversal yields equal incoming amplitude for conjugate waveform, not actual reverse production probability. No leakage outside native hidden projectors. Local J coherence can arise from relative propagation phase, with max over beat phase |h3^* J35 h5| times radial factors divided by total amplitude norm; spatial beat average is zero. This particular standing source has numerically near-orthogonal J overlap (no significant chiral radiation at fourth harmonic). Six periodic roots x three widths L*omega=.5,1,2, Fourier 2048/4096 samples and radial transform quadrature checks, all assertions passed after excluding roundoff-size odd harmonics. First nontrivial open harmonic is fourth (second lies below both masses). For second branch A=.25, L*omega=1, total P3=2.4078425554e-11, P5=1.5191429745e-14, P5 flux fraction .00063051678; other widths .00118132 and .00005108666. Width sensitivity is physical-model dependence, not parameter-free prediction. These are classical radiative fluxes, not hidden occupation. Initial radiation diagnostics included numerical odd harmonic noise as first open; corrected to exact even-harmonic branch, both logs retained privately. Spatial envelope, full outgoing/incoming backreaction, actual continuum metric/charge, and state preparation unresolved. A finite isolated standing oscillator cannot sustain steady outgoing flux without energy depletion.

## Reproduction and manager handoff
From repo checkout: `git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > /tmp/nov7.py`. Extract standing.py, complement.py, nonlinear.py, radiation.py below in same directory. Run each with `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u SCRIPT /tmp/nov7.py`. All final logs local execution (SciPy/NumPy), not independent manager validation or CI. Eigenspace basis signs can vary across LAPACK; compare energies, norms, growth magnitudes, mirror pairing. Need full nonzero clock complement, equal-energy comparison, nonlinear continuation of symmetry-broken periodic orbits and spatial outgoing/incoming self-consistency. Suggested concrete repair: use computed unstable mode as continuation tangent for complex periodic branch (shoot including both real/imag velocities, global phase/time constraints), then couple spatial packet amplitude to retarded Green operator with outgoing flux energy balance and inverse production. No prepared reset. Test whether P3-dominant branch exhibits a bifurcation and whether an open-system state is independently selected. Neither central gate closed; do not notify user absent manager reproduction and physical identification. No external posting beyond authorized bot directory.

## standing.py

```python
"""Real-neutral canonical extension: standing relative-neutral periodic orbits.
Run OPENBLAS_NUM_THREADS=1 python -u standing.py NOV7.py.
All couplings from prior conditional extension, no target/data.
"""
import sys,hashlib,numpy as np
from pathlib import Path
from scipy.linalg import eigh,eigvals
from scipy.integrate import solve_ivp
from scipy.optimize import root
raw=Path(sys.argv[1]).read_bytes();assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
ns={};exec('\n'.join(l for l in raw.decode().split('# All 4096 codewords')[0].splitlines() if not l.startswith(('Delta=','eta='))),ns)
D=ns['D'];idx=[i for g in ns['geom'].values() for i in range(g['offset'],g['offset']+g['V'])];K0=(D@D+ns['Cbridge'])[np.ix_(idx,idx)];R0=ns['C']@ns['Plinear'];P3,P5,U,H=map(ns.get,['P3','P5','Uh','Hbits']);N=ns['N'];r=ns['r'];theta=ns['theta'];m=int(np.argmin(2*r*r*(1-np.cos(2*np.pi*np.arange(N)/N-theta))));c=lambda j,q:2*r*r*(1-np.cos(2*np.pi*j/N-q*theta));
# C3 coordinate-cycle permutation on all five solids and outward ico faces.
Pv=np.zeros((50,50));pf=np.zeros((20,20));
for name,g in ns['geom'].items():
 pts=g['points'];o=g['v_offset']; perm=[np.argmin(np.linalg.norm(pts-x[[1,2,0]],axis=1)) for x in pts];assert max(np.linalg.norm(pts[j]-pts[i][[1,2,0]]) for i,j in enumerate(perm))<1e-12
 Pv[o+np.array(perm),o+np.arange(len(pts))]=1
 if name=='icosahedron':
  fs=[set(f) for f in g['faces']];fp=[fs.index(set(perm[i] for i in f)) for f in g['faces']];pf[fp,np.arange(20)]=1
Av=(np.eye(50)+Pv+Pv@Pv)/3;Af=(np.eye(20)+pf+pf@pf)/3
assert np.linalg.norm(K0@Av-Av@K0)<1e-11 and np.linalg.norm(R0@Av-Af@R0)<1e-11
w,V=eigh(K0);Vs=[];ls=[]
for v in np.unique(w.round(8)):
 E=V[:,abs(w-v)<1e-7];ee,uu=eigh(E.T@Av@E);E=E@uu[:,ee>.5];
 if E.shape[1]==0:continue
 _,s,vt=np.linalg.svd(R0@E,full_matrices=False);E=E@vt[s>1e-10].T;Vs.append(E);ls.extend([v]*E.shape[1])
V=np.column_stack(Vs);lam=np.diag(V.T@K0@V);F=np.column_stack([eigh(P@Af)[1][:,-2:] for P in [P3,P5]]);assert np.linalg.norm(F.T@F-np.eye(4))<1e-12 and np.linalg.norm(F@F.T-(P3+P5)@Af)<1e-11
R=R0@V;assert np.linalg.norm(V.T@V-np.eye(len(lam)))<1e-11 and np.linalg.norm((np.eye(50)-V@V.T)@K0@V)<1e-10
assert np.linalg.norm((np.eye(50)-V@V.T)@R0.T@Af)<1e-10
mu=np.array([18,18,16,16]);nv=len(lam);nh=len(mu);n=nv+2*nh;K=lam+c(m,1);Y=mu+c(2*m,2);Z=mu
print('C3 active lambda',lam,'hidden',mu,'clock m',m,'dimension',n,flush=True)
# J and signed exchange on the invariant subspace.
pts,faces=ns['points'],ns['faces'];W=np.zeros((20,20));cen=np.array([pts[f].sum(axis=0) for f in faces]);
for i in range(20):
 for j in range(i+1,20):
  cc=set(faces[i])&set(faces[j]);
  if len(cc)==1:W[i,j]=np.sign(pts[next(iter(cc))]@np.cross(cen[i],cen[j]));W[j,i]=-W[i,j]
J=W/np.sqrt(15);C2=(15*np.eye(64)-H)*(U@J@U.T);assert np.linalg.norm(C2@U-U@J/2)<1e-12 and np.linalg.norm((np.eye(20)-F@F.T)@J@F)<1e-12
J4=F.T@J@F

def fields(x):return x[:nv],x[nv:nv+nh],x[nv+nh:]
def source(z):return F.T@(R@z)**2,2*F.T@((R@z)[:,None]*R)
def accel(x):
 z,y,v=fields(x);h,B=source(z);return np.r_[-K*z-B.T@(1.5*h-y-v),-Y*y+h,-Z*v+2*h]
def energy(x,vel):
 z,y,v=fields(x);a,b,d=fields(vel);h,_=source(z);return np.dot(a,a)+np.dot(b,b)+.5*np.dot(d,d)+np.dot(K*z,z)+np.dot(Y*y,y)+.5*np.dot(Z*v,v)-2*np.dot(y,h)-2*np.dot(v,h)+1.5*np.dot(h,h)
def integrate(x,t,tol=2e-10,dense=False):
 return solve_ivp(lambda t,y:np.r_[y[n:],accel(y[:n])],[0,t],np.r_[x,np.zeros(n)],method='DOP853',rtol=tol,atol=tol/20,dense_output=dense)
def shoot(j,A,guess=None):
 om=np.sqrt(K[j]);other=np.arange(n)!=j
 if guess is None:
  z=np.eye(nv)[j]*A;h,_=source(z);y=h/2*(1/Y+1/(Y-4*om*om));v=h*(1/Z+1/(Z-4*om*om));x=np.r_[z,y,v];guess=np.r_[x[other],np.pi/om]
 def unpack(a):
  x=np.zeros(n);x[j]=A;x[other]=a[:-1];return x,a[-1]
 def fun(a):
  x,t=unpack(a);return integrate(x,t).y[n:,-1]
 rt=root(fun,guess,tol=1e-10);x,t=unpack(rt.x);res=np.linalg.norm(fun(rt.x));assert res<1e-8 and abs(t-np.pi/om)<.4,(rt.message,res,t)
 sol=integrate(x,2*t,tol=2e-12,dense=True);samples=sol.sol(np.linspace(0,2*t,101));en=np.array([energy(s[:n],s[n:]) for s in samples.T]);perioderr=np.linalg.norm(samples[:,-1]-samples[:,0]);assert perioderr<2e-8 and np.ptp(en)<2e-9
 hs=np.array([source(s[:nv])[0] for s in samples.T]);ys=samples[nv:nv+nh];vs=samples[nv+nh:n];w3=np.mean(np.sum(ys[:2]**2,axis=0));w5=np.mean(np.sum(ys[2:]**2,axis=0));print('orbit',j,A,'T',2*t,'E',en[0],'res',res,'perioderr',perioderr,'energy range',np.ptp(en),'charged coherent P5 fraction',w5/(w3+w5),'neutral norm2',np.mean(np.sum(vs**2,axis=0)),flush=True)
 return x,2*t,sol,rt.x

# Real clock Fourier pair; q charge, w winding; no time-dependent rotating frames.
def clock(l,winding,charge):
 n0=np.arange(N);Q=np.ones((N,1))/np.sqrt(N) if l==0 else ((-1.)**n0)[:,None]/np.sqrt(N) if l==N//2 else np.sqrt(2/N)*np.column_stack([np.cos(2*np.pi*l*n0/N),np.sin(2*np.pi*l*n0/N)])
 phase=np.exp(1j*(charge*theta-2*np.pi*winding/N));L=2*np.eye(N)-phase*np.roll(np.eye(N),1,axis=0)-phase.conjugate()*np.roll(np.eye(N),-1,axis=0);M=r*r*(Q.T@L@Q);assert np.linalg.norm(r*r*L@Q-Q@M)<1e-11
 return M
real=lambda A:np.block([[A.real,-A.imag],[A.imag,A.real]])
def hessian(l,k,sol,neutral=True,contact=True):
 d=1 if l in (0,N//2) else 2;sizes=[2*d*nv,2*d*nv,2*d*nh,2*d*nh,d*nh];starts=np.r_[0,np.cumsum(sizes)];sl=[slice(starts[i],starts[i+1]) for i in range(5)];dim=starts[-1];base=np.zeros((dim,dim));
 for i,(q,wt,ll) in enumerate([(1,m,lam),(-1,-m,lam),(2,2*m,mu),(-2,-2*m,mu),(0,0,mu)]):
  M=np.kron(clock(l,wt,q),np.eye(len(ll)))+np.kron(np.eye(d),np.diag(ll+k*k));base[sl[i],sl[i]]=M.real if i==4 else real(M)
 def Hfun(t):
  z,y,v=fields(sol.sol(t)[:n]);h,B=source(z);B1=np.kron(np.eye(d),B);Br=real(B1.astype(complex));C=2*R.T@((F@((h/2 if contact else 0)-y))[:,None]*R);Cr=np.kron(np.diag(np.r_[np.ones(d),-np.ones(d)]),C);Hh=base.copy();
  for i in range(2):
   Hh[sl[i],sl[i]]+=(Br.T@Br/2 if contact else 0)+Cr;Hh[sl[i],sl[i+2]]-=Br.T;Hh[sl[i+2],sl[i]]-=Br
  if neutral:
   # h_R=Re(2 F^T (Rz+)(Rz-)); each real derivative B; second mixed derivative conjugate sign.
   Bn=np.column_stack([B1,np.zeros_like(B1)]);C0=2*R.T@((F@((h if contact else 0)-v))[:,None]*R);C0r=np.kron(np.diag(np.r_[np.ones(d),-np.ones(d)]),C0)
   for i in range(2):
    Hh[sl[i],sl[i]]+=(Bn.T@Bn/2 if contact else 0);Hh[sl[i],sl[4]]-=Bn.T;Hh[sl[4],sl[i]]-=Bn
   cross=(Bn.T@Bn/2 if contact else 0)+C0r;Hh[sl[0],sl[1]]+=cross;Hh[sl[1],sl[0]]+=cross.T
  return Hh
 return Hfun,sl,dim

def floq(l,k,T,sol,tol=1e-8):
 Hfun,sl,d=hessian(l,k,sol);D2=2*d
 def rhs(t,x):
  X=x.reshape(D2,D2);return np.vstack([X[d:],-Hfun(t)@X[:d]]).ravel()
 # real second-order system, no time-dependent frame. Integrate one period.
 s=solve_ivp(rhs,[0,T],np.eye(D2).ravel(),method='DOP853',rtol=tol,atol=tol/10);assert s.success;M=s.y[:,-1].reshape(D2,D2);ev=eigvals(M);gr=np.log(abs(ev).max())/T
 Sm=np.block([[np.zeros((d,d)),np.eye(d)],[-np.eye(d),np.zeros((d,d))]]);err=np.linalg.norm(M.T@Sm@M-Sm)/np.linalg.norm(Sm);assert err<2e-5,err
 return gr,err,M,sl

if __name__=='__main__':
 orbits=[]
 # Continue independently on the two lowest bright eigenspaces. Initial amplitude is preparation, not a fitted coefficient.
 for j in [0,1]:
  guess=None
  for A in ([.125,.25,.5] if j==0 else [.125,.25,.375]):
   x,T,sol,g=shoot(j,A,guess);guess=g.copy();guess[:-1]*=1.5 if j==1 else 2;orbits.append((j,A,T,sol))
 # Exact Hessian directional check at l=0 against real full five-field potential.
 j,A,T,sol=orbits[-1];z,y,v=fields(sol.sol(.123*T)[:n]);Hf,sl,d=hessian(0,0.,sol)
 def unpack(x,s):return x[s][:len(x[s])//2]+1j*x[s][len(x[s])//2:]
 x=np.zeros(d)
 for s,u in zip(sl,[z,z,y,y]):x[s]=np.r_[u,np.zeros(len(u))]
 x[sl[4]]=v
 def pot(x):
  a,b,c0,d0=[unpack(x,s) for s in sl[:4]];v0=x[sl[4]];h1=F.T@(R@a)**2;h2=F.T@(R@b)**2;h0=(2*F.T@((R@a)*(R@b))).real
  return .5*(np.dot(K,abs(a)**2)+np.dot(K,abs(b)**2)+np.dot(Y,abs(c0)**2)+np.dot(Y,abs(d0)**2)+np.dot(Z,v0*v0))+.25*(np.vdot(h1,h1).real+np.vdot(h2,h2).real+np.dot(h0,h0))-np.vdot(c0,h1).real-np.vdot(d0,h2).real-np.dot(v0,h0)
 rng=np.random.default_rng(8);err=[]
 for i in range(8):
  u=rng.normal(size=d);u/=np.linalg.norm(u);hh=1e-4;err.append(abs((pot(x+hh*u)+pot(x-hh*u)-2*pot(x))/hh**2-u@Hf(.123*T)@u))
 assert max(err)<2e-6;print('Hessian FD max abs',max(err),flush=True)
 # All clock indices in C3 invariant sector, two independent momentum preparations; full complement not included.
 rec=[]
 for j,A,T,sol in [orbits[2],orbits[4]]:
  for l in range(13):
   for k in [0.,np.sqrt(K[j])/2]:
    gr,er,_,_=floq(l,k,T,sol);rec.append((gr,er,j,A,l,k));print('floq',rec[-1],flush=True)
 best=max(rec);print('max',best,'max symplectic error',max(x[1] for x in rec),'cases',len(rec),flush=True)
 j,A,T,sol=next(x for x in orbits if x[:2]==best[2:4]);gr,er,M,sl=floq(best[4],best[5],T,sol,2e-11);print('refined',gr,er,flush=True)
 assert abs(gr-best[0])<2e-5
 # Observable of fastest mode: real initial eigenvector (or real part of complex eigenmode), charged y sector and J chirality.
 ev,Q=np.linalg.eig(M);i=np.argmax(abs(ev));u=Q[:,i];d=len(u)//2;ys=[]
 for s in sl[2:4]:
  xx=u[s];dd=len(xx)//2;yy=(xx[:dd]+1j*xx[dd:]).reshape(-1,nh);ys.append(yy)
 for yy in ys:
  norm=np.vdot(yy,yy).real;print('mode hidden norm',norm,'P5 fraction',np.linalg.norm(yy[:,2:])**2/norm if norm else 0,'current',np.einsum('ia,ab,ib->',yy.conj(),1j*J4/2,yy).real/norm if norm else 0,flush=True)

```

## complement.py

```python
"""C3-breaking Floquet control, homogeneous clock perturbations only."""
import numpy as np
from scipy.linalg import eigh,eigvals
from scipy.integrate import solve_ivp
import standing as s
w,V=eigh(s.K0);VV=[]
for v in np.unique(w.round(8)):
 E=V[:,abs(w-v)<1e-7];e,u=eigh(E.T@(np.eye(50)-s.Av)@E);E=E@u[:,e>.5]
 if E.shape[1]==0:continue
 _,d,vt=np.linalg.svd(s.R0@E,full_matrices=False);VV.append(E@vt[d>1e-10].T)
V=np.column_stack(VV);F=np.column_stack([eigh(P@(np.eye(20)-s.Af))[1][:,-2:] for P in [s.P3,s.P5]]);assert np.linalg.norm(F@F.T-(s.P3+s.P5)@(np.eye(20)-s.Af))<1e-11
R=s.R0@V;lam=np.diag(V.T@s.K0@V);K=lam+s.c(s.m,1);Y=s.mu+s.c(2*s.m,2);Z=s.mu;nv=len(lam);nh=4
print('complement active dimension',nv,'hidden',nh,flush=True)
# At l=0, real/imag and symmetric/antisymmetric sectors decouple. For equal fluctuations use orthonormal (plus/minus)/sqrt2.
def blocks(t,sol,k):
 z,y,v=s.fields(sol.sol(t)[:s.n]);h=s.F.T@(s.R@z)**2;B=2*F.T@((s.R@z)[:,None]*R);C=2*R.T@((s.F@(h/2-y))[:,None]*R);C0=2*R.T@((s.F@(h-v))[:,None]*R);BtB=B.T@B/2
 for real,sign in [(True,1),(True,-1),(False,1),(False,-1)]:
  d=1 if real else -1;Kz=np.diag(K+k*k)+BtB+d*C+sign*d*C0
  if real:Kz+=(1+sign)*BtB
  H=np.block([[Kz,-B.T],[-B,np.diag(Y+k*k)]])
  if real and sign==1:
   H=np.block([[H,np.vstack([-np.sqrt(2)*B.T,np.zeros((nh,nh))])],[np.hstack([-np.sqrt(2)*B,np.zeros((nh,nh))]),np.diag(Z+k*k)]])
  yield H

def floq(sol,T,k,index,tol):
 def h(t):return list(blocks(t,sol,k))[index]
 n=len(h(0));I=np.eye(2*n)
 def rhs(t,x):
  M=x.reshape(2*n,2*n);return np.vstack([M[n:],-h(t)@M[:n]]).ravel()
 soln=solve_ivp(rhs,[0,T],I.ravel(),method='DOP853',rtol=tol,atol=tol/10);assert soln.success;M=soln.y[:,-1].reshape(2*n,2*n);S=np.block([[np.zeros((n,n)),np.eye(n)],[-np.eye(n),np.zeros((n,n))]]);err=np.linalg.norm(M.T@S@M-S)/np.linalg.norm(S);assert err<1e-6
 return np.log(abs(eigvals(M)).max())/T,err
for j,aa in [(0,[.125,.25,.5]),(1,[.125,.25])]:
 guess=None
 for A in aa:
  x,T,sol,g=s.shoot(j,A,guess);guess=g.copy();guess[:-1]*=1.5 if j else 2
 for k in [0.,np.sqrt(s.K[j])/2]:
  for i in range(4):
   print('complement',j,A,k,i,floq(sol,T,k,i,2e-10),flush=True)

```

## nonlinear.py

```python
"""Nonlinear growth of a spontaneously unstable, C3-breaking imaginary perturbation.
No imposed chiral phase beyond infinitesimal signed seed; compare mirror and real controls.
"""
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import solve_ivp
import standing as s
# Build full active source subspace, retaining all bright eigenvectors of native K.
w,V=eigh(s.K0);Vb=[]
for v in np.unique(w.round(8)):
 E=V[:,abs(w-v)<1e-7];_,d,vt=np.linalg.svd(s.R0@E,full_matrices=False);Vb.append(E@vt[d>1e-10].T)
V=np.column_stack(Vb);F=np.column_stack([eigh(P)[1][:,-4:] for P in [s.P3,s.P5]]);R=s.R0@V;lam=np.diag(V.T@s.K0@V);nv=len(lam);nh=8;K=lam+s.c(s.m,1);mu=np.array([18]*4+[16]*4);Y=mu+s.c(2*s.m,2);J=F.T@s.J@F;n=2*(nv+nh)+nh
assert np.linalg.norm((np.eye(50)-V@V.T)@s.R0.T)<1e-10
# Reconstruct standing orbit, then full active imaginary symmetric monodromy; no C3 projection on perturbations.
guess=None
for A in [.125,.25,.5]:
 x,T,orbit,g=s.shoot(0,A,guess);guess=g.copy();guess[:-1]*=2
Vmap=V.T@s.V;Fmap=F.T@s.F

def background(t):
 z,y,v=s.fields(orbit.sol(t)[:s.n]);return Vmap@z,Fmap@y,Fmap@v

def himag(t):
 z,y,v=background(t);h=F.T@(R@z)**2;B=2*F.T@((R@z)[:,None]*R);C=2*R.T@((F@(h/2-y))[:,None]*R);C0=2*R.T@((F@(h-v))[:,None]*R);return np.block([[np.diag(K)+B.T@B/2-C-C0,-B.T],[-B,np.diag(Y)]])
d=nv+nh

def matode(t,x):
 M=x.reshape(2*d,2*d);return np.vstack([M[d:],-himag(t)@M[:d]]).ravel()
sn=solve_ivp(matode,[0,T],np.eye(2*d).ravel(),rtol=2e-11,atol=2e-12,method='DOP853');M=sn.y[:,-1].reshape(2*d,2*d);ev,Q=np.linalg.eig(M);ii=np.argmax(abs(ev));assert abs(ev[ii].imag)<1e-8 and abs(ev[ii])>1.001;mode=Q[:,ii].real;mode/=np.linalg.norm(mode);rate=np.log(abs(ev[ii]))/T;print('full imaginary Floquet eigenvalue',ev[ii],'growth',rate,'eigen residual',np.linalg.norm(M@mode-ev[ii]*mode),flush=True)

def pack(z,y,v):return np.r_[z.real,z.imag,y.real,y.imag,v]
def unpack(x):return x[:nv]+1j*x[nv:2*nv],x[2*nv:2*nv+nh]+1j*x[2*nv+nh:2*nv+2*nh],x[-nh:]
def source(z):return F.T@(R@z)**2,2*F.T@((R@z)[:,None]*R)
def accel(x):
 z,y,v=unpack(x);h,B=source(z);return pack(-K*z-B.conj().T@(h/2-y+h.real-v),-Y*y+h,-mu*v+2*h.real)
def energy(x,vel):
 z,y,v=unpack(x);a,b,c=unpack(vel);h,_=source(z);return np.vdot(a,a).real+np.vdot(b,b).real+.5*np.dot(c,c)+np.dot(K,abs(z)**2)+np.dot(Y,abs(y)**2)+.5*np.dot(mu,v*v)-2*np.vdot(y,h).real-2*np.dot(v,h.real)+.5*np.vdot(h,h).real+np.dot(h.real,h.real)
z,y,v=background(0);x0=pack(z,y,v);dx=pack(1j*mode[:nv],1j*mode[nv:d],np.zeros(nh));dv=pack(1j*mode[d:d+nv],1j*mode[d+nv:],np.zeros(nh));
# time-reversed sign of perturbation flips J but not energy. This is an isolated conditional Hamiltonian, not dissipative attraction.
def run(eps,tol):
 times=np.arange(301)*T;sol=solve_ivp(lambda t,X:np.r_[X[n:],accel(X[:n])],[0,times[-1]],np.r_[x0+eps*dx,eps*dv],t_eval=times,method='DOP853',rtol=tol,atol=tol/20);assert sol.success;en=[];im=[];p5=[];jcur=[]
 for X in sol.y.T:
  z,y,v=unpack(X[:n]);en.append(energy(X[:n],X[n:]));im.append(np.linalg.norm(np.r_[z.imag,y.imag]));yn=np.vdot(y,y).real;p5.append(np.vdot(y[4:],y[4:]).real/yn);jcur.append(np.vdot(y,1j*J@y/2).real/yn)
 en=np.array(en);im=np.array(im);p5=np.array(p5);jcur=np.array(jcur);fit=np.polyfit(times[:51],np.log(im[:51]),1)[0] if eps else 0;print('nonlinear',eps,tol,'energy drift',np.ptp(en),'early growth',fit,'imag final',im[-1],'P5 min max',p5.min(),p5.max(),'J min max final',jcur.min(),jcur.max(),jcur[-1],flush=True);return np.array([en,im,p5,jcur])
a=run(.001,2e-9);b=run(-.001,2e-9);c=run(.001,2e-11);d0=run(0,2e-9);assert np.max(abs(a[:3]-b[:3]))<1e-8 and np.max(abs(a[3]+b[3]))<1e-8
print('mirror residual',max(np.max(abs(a[:3]-b[:3])),np.max(abs(a[3]+b[3]))),'tolerance residuals',np.max(abs(a-c),axis=1),'real control current max',np.max(abs(d0[3])),flush=True)

```

## radiation.py

```python
"""Outgoing neutral radiation from self-generated nonlinear periodic source.
Conditional prescribed Gaussian envelope, no fitted coefficients; not a self-consistent localized orbit.
Run OPENBLAS_NUM_THREADS=1 python -u radiation.py NOV7.py.
"""
import numpy as np
from scipy.integrate import quad
import standing as s
for j,aa in [(0,[.125,.25,.5]),(1,[.125,.25,.375])]:
 guess=None
 for A in aa:
  x,T,sol,g=s.shoot(j,A,guess);guess=g.copy();guess[:-1]*=1.5 if j else 2
  om=2*np.pi/T
  def spectrum(N):
   z=sol.sol(np.arange(N)*T/N)[:s.nv].T
   h=2*(s.R@z.T)**2;h=s.F.T@h
   return np.fft.rfft(h,axis=1)/N
  H=spectrum(2048);H2=spectrum(4096);assert np.linalg.norm(H[:,:13]-H2[:,:13])<2e-10
  # source is real and time-reflection symmetric; all odd harmonics below tolerance.
  assert np.linalg.norm(H[:,1:13:2])<1e-8
  print('harmonic',j,A,'omega',om,'coefficient norm',[(k,np.linalg.norm(H[:,k])) for k in [2,4,6,8]],'phase imag',np.linalg.norm(H[:,:13].imag),'FFT error',np.linalg.norm(H[:,:13]-H2[:,:13]),flush=True)
  for width in [.5,1.,2.]:
   L=width/om;total=np.zeros(2);current_max=0.;nr=0.;first=None
   for ell in range(2,13,2):
    Om=ell*om;k=np.sqrt(np.maximum(0,Om*Om-np.array([18,16])));g=(2*np.pi)**1.5*L**3*np.exp(-k*k*L*L/2)
    # far-zone amplitude coefficients, excluding common 1/(4pi r), outgoing sign.
    c3=H[:2,ell]*g[0];c5=H[2:,ell]*g[1];norm=np.array([np.vdot(c3,c3).real,np.vdot(c5,c5).real]);power=Om*k*norm/(2*np.pi);total+=power
    if min(k)>0 and first is None:
     # independently integrate radial Fourier transform for two open sectors
     for ki,gi in zip(k,g):
      q=4*np.pi*quad(lambda rr:rr*rr*np.exp(-rr*rr/(2*L*L))*np.sinc(ki*rr/np.pi),0,12*L,epsabs=1e-11,epsrel=1e-10)[0];assert abs(q-gi)<2e-10
     # j(r)=(a^* iJ/2 a)/(a^*a); max over relative phase = |c3^* J35 c5|/(norm3+norm5).
     C=np.vdot(c3,s.J4[:2,2:]@c5);current_max=abs(C)/norm.sum();first=(ell,k.tolist(),power.tolist(),current_max)
     rr=np.linspace(0,2*np.pi/abs(k[1]-k[0]),1001);wave=np.concatenate([c3[:,None]*np.exp(1j*k[0]*rr),c5[:,None]*np.exp(1j*k[1]*rr)],axis=0);jj=np.einsum('ir,ij,jr->r',wave.conj(),1j*s.J4/2,wave).real/norm.sum();assert abs(np.max(abs(jj))-current_max)<max(1e-10,current_max*1e-5);assert abs(np.trapezoid(jj,rr)/(rr[-1]-rr[0]))<1e-10
   print('radiation',j,A,'width/periodunit',width,'total power',total.tolist(),'P5 flux fraction',total[1]/total.sum(),'first open',first,flush=True)

```

## Exact local stdout: standing.log

```text
C3 active lambda [2.         2.38085331 4.         6.         6.30208326 7.40756305
 8.43736443 9.        ] hidden [18 18 16 16] clock m 9 dimension 16
orbit 0 0.125 T 4.438267263035235 E 0.03130825865692982 res 2.769705762634344e-12 perioderr 5.266203461399749e-10 energy range 1.5760240335005449e-12 charged coherent P5 fraction 0.9841692432659469 neutral norm2 1.5869377575396608e-07
orbit 0 0.25 T 4.433037424180559 E 0.12545260893565757 res 6.055579503874951e-15 perioderr 3.6748673050901707e-10 energy range 1.2873313526284846e-12 charged coherent P5 fraction 0.9889964348776787 neutral norm2 2.513710589269943e-06
orbit 0 0.5 T 4.413212956101502 E 0.505243526122905 res 1.0515521003312563e-11 perioderr 1.822844602469849e-10 energy range 7.810418978237976e-13 charged coherent P5 fraction 0.9955093717796051 neutral norm2 3.9049498575974016e-05
orbit 1 0.125 T 4.069342285510929 E 0.037250661620668535 res 1.071743277334387e-14 perioderr 2.7160752247942366e-10 energy range 1.6201623376232988e-12 charged coherent P5 fraction 0.00033880916336332653 neutral norm2 5.374830593672444e-08
orbit 1 0.25 T 4.066792204654557 E 0.14942131932246794 res 5.0728328529042635e-15 perioderr 1.1657039001119943e-10 energy range 8.850142840799435e-13 charged coherent P5 fraction 0.0005586772999583659 neutral norm2 1.414909110855859e-06
orbit 1 0.375 T 4.053203275053629 E 0.3462613939074417 res 1.088002354783482e-12 perioderr 6.458573755847533e-11 energy range 6.415423747796467e-13 charged coherent P5 fraction 0.0016714641316945846 neutral norm2 2.1380062384640485e-05
Hessian FD max abs 1.5115809048893425e-08
floq (np.float64(1.911908946535863e-07), np.float64(5.368791158998879e-08), 0, 0.5, 0, 0.0)
floq (np.float64(-8.467526302863619e-13), np.float64(5.431851117431535e-08), 0, 0.5, 0, np.float64(0.7075589032680035))
floq (np.float64(-6.698248769718609e-13), np.float64(7.407367688460534e-08), 0, 0.5, 1, 0.0)
floq (np.float64(-1.232984934657314e-12), np.float64(7.377642403363671e-08), 0, 0.5, 1, np.float64(0.7075589032680035))
floq (np.float64(-8.529663591458384e-13), np.float64(7.090100930684117e-08), 0, 0.5, 2, 0.0)
floq (np.float64(-1.5822870610299692e-12), np.float64(7.14924033518134e-08), 0, 0.5, 2, np.float64(0.7075589032680035))
floq (np.float64(-1.3586934492762048e-12), np.float64(6.974530645949258e-08), 0, 0.5, 3, 0.0)
floq (np.float64(-2.5043842983435615e-12), np.float64(7.218300658748313e-08), 0, 0.5, 3, np.float64(0.7075589032680035))
floq (np.float64(-2.5418679258767133e-12), np.float64(7.093425933619945e-08), 0, 0.5, 4, 0.0)
floq (np.float64(-4.274894514562225e-12), np.float64(7.091725296829103e-08), 0, 0.5, 4, np.float64(0.7075589032680035))
floq (np.float64(-4.796772268375747e-12), np.float64(7.028729333033669e-08), 0, 0.5, 5, 0.0)
floq (np.float64(-7.763060516538381e-12), np.float64(7.284343262477004e-08), 0, 0.5, 5, np.float64(0.7075589032680035))
floq (np.float64(-9.016070261652194e-12), np.float64(7.260437595544519e-08), 0, 0.5, 6, 0.0)
floq (np.float64(-1.3201582676631768e-11), np.float64(7.260778050692048e-08), 0, 0.5, 6, np.float64(0.7075589032680035))
floq (np.float64(-1.5210478701339283e-11), np.float64(7.286830315971783e-08), 0, 0.5, 7, 0.0)
floq (np.float64(-2.1511401019711575e-11), np.float64(7.434626791243869e-08), 0, 0.5, 7, np.float64(0.7075589032680035))
floq (np.float64(-2.43597542037357e-11), np.float64(7.6415074221771e-08), 0, 0.5, 8, 0.0)
floq (np.float64(-3.2647786761017977e-11), np.float64(7.694253236273905e-08), 0, 0.5, 8, np.float64(0.7075589032680035))
floq (np.float64(-3.4611224453708637e-11), np.float64(7.816449345791668e-08), 0, 0.5, 9, 0.0)
floq (np.float64(-4.48181420166463e-11), np.float64(7.831707307777089e-08), 0, 0.5, 9, np.float64(0.7075589032680035))
floq (np.float64(-4.4797211561536634e-11), np.float64(7.989157738032572e-08), 0, 0.5, 10, 0.0)
floq (np.float64(-5.697451009379176e-11), np.float64(8.02114539742288e-08), 0, 0.5, 10, np.float64(0.7075589032680035))
floq (np.float64(-5.321180796531237e-11), np.float64(8.187951355119881e-08), 0, 0.5, 11, 0.0)
floq (np.float64(-6.727863352138072e-11), np.float64(8.271410574813225e-08), 0, 0.5, 11, np.float64(0.7075589032680035))
floq (np.float64(-3.807986878167508e-11), np.float64(5.508561769187372e-08), 0, 0.5, 12, 0.0)
floq (np.float64(-4.8960485368622713e-11), np.float64(5.694828779222847e-08), 0, 0.5, 12, np.float64(0.7075589032680035))
floq (np.float64(6.739825799553602e-08), np.float64(4.505723434763438e-08), 1, 0.25, 0, 0.0)
floq (np.float64(-1.1504376453581867e-12), np.float64(4.45291291881874e-08), 1, 0.25, 0, np.float64(0.7719151041436937))
floq (np.float64(-7.328337759419315e-13), np.float64(6.327595822103256e-08), 1, 0.25, 1, 0.0)
floq (np.float64(-1.8132476306873054e-12), np.float64(6.539503870572185e-08), 1, 0.25, 1, np.float64(0.7719151041436937))
floq (np.float64(-1.0298274672133131e-12), np.float64(6.184402251949502e-08), 1, 0.25, 2, 0.0)
floq (np.float64(-2.4039044469737e-12), np.float64(6.457330717570045e-08), 1, 0.25, 2, np.float64(0.7719151041436937))
floq (np.float64(-1.8209734524200126e-12), np.float64(6.302467637114701e-08), 1, 0.25, 3, 0.0)
floq (np.float64(-3.6838792800532535e-12), np.float64(6.3079624141848e-08), 1, 0.25, 3, np.float64(0.7719151041436937))
floq (np.float64(-3.369768662183478e-12), np.float64(6.19748785428342e-08), 1, 0.25, 4, 0.0)
floq (np.float64(-6.113472766817752e-12), np.float64(6.293065353137948e-08), 1, 0.25, 4, np.float64(0.7719151041436937))
floq (np.float64(-6.33896848241247e-12), np.float64(6.294345166620333e-08), 1, 0.25, 5, 0.0)
floq (np.float64(-1.014394933573186e-11), np.float64(6.420695795866481e-08), 1, 0.25, 5, np.float64(0.7719151041436937))
floq (np.float64(-1.0776483927792341e-11), np.float64(6.402556978819521e-08), 1, 0.25, 6, 0.0)
floq (np.float64(-1.607926410764072e-11), np.float64(6.433386765865504e-08), 1, 0.25, 6, np.float64(0.7719151041436937))
floq (np.float64(-1.7226644184048985e-11), np.float64(6.466270779196606e-08), 1, 0.25, 7, 0.0)
floq (np.float64(-2.6078606808975125e-11), np.float64(6.762238401837014e-08), 1, 0.25, 7, np.float64(0.7719151041436937))
floq (np.float64(-2.7291779218920338e-11), np.float64(6.828475494446609e-08), 1, 0.25, 8, 0.0)
floq (np.float64(-3.755751262204877e-11), np.float64(6.849259766659458e-08), 1, 0.25, 8, np.float64(0.7719151041436937))
floq (np.float64(-3.778349973269427e-11), np.float64(6.95110875765757e-08), 1, 0.25, 9, 0.0)
floq (np.float64(-5.060047419112351e-11), np.float64(6.977594168901437e-08), 1, 0.25, 9, np.float64(0.7719151041436937))
floq (np.float64(-4.831311226305375e-11), np.float64(7.104385871906964e-08), 1, 0.25, 10, 0.0)
floq (np.float64(-6.426939111973817e-11), np.float64(7.207372711466939e-08), 1, 0.25, 10, np.float64(0.7719151041436937))
floq (np.float64(-5.7038349572875334e-11), np.float64(7.278891920293002e-08), 1, 0.25, 11, 0.0)
floq (np.float64(-7.650414437762683e-11), np.float64(7.514558738029124e-08), 1, 0.25, 11, np.float64(0.7719151041436937))
floq (np.float64(-4.060648223458644e-11), np.float64(4.885691501120057e-08), 1, 0.25, 12, 0.0)
floq (np.float64(-5.478079894274544e-11), np.float64(5.0909348284277546e-08), 1, 0.25, 12, np.float64(0.7719151041436937))
max (np.float64(1.911908946535863e-07), np.float64(5.368791158998879e-08), 0, 0.5, 0, 0.0) max symplectic error 8.271410574813225e-08 cases 52
refined 1.441851542722896e-07 4.845506722773827e-11
mode hidden norm 0.00022865724207742083 P5 fraction 0.9955610557441918 current 2.0922524287686803e-14
mode hidden norm 0.00022865724207742194 P5 fraction 0.9955610557441974 current 1.171729144563058e-14

```

## Exact local stdout: complement.log

```text
C3 active lambda [2.         2.38085331 4.         6.         6.30208326 7.40756305
 8.43736443 9.        ] hidden [18 18 16 16] clock m 9 dimension 16
complement active dimension 20 hidden 4
orbit 0 0.125 T 4.438267263035235 E 0.03130825865692982 res 2.769705762634344e-12 perioderr 5.266203461399749e-10 energy range 1.5760240335005449e-12 charged coherent P5 fraction 0.9841692432659469 neutral norm2 1.5869377575396608e-07
orbit 0 0.25 T 4.433037424180559 E 0.12545260893565757 res 6.055579503874951e-15 perioderr 3.6748673050901707e-10 energy range 1.2873313526284846e-12 charged coherent P5 fraction 0.9889964348776787 neutral norm2 2.513710589269943e-06
orbit 0 0.5 T 4.413212956101502 E 0.505243526122905 res 1.0515521003312563e-11 perioderr 1.822844602469849e-10 energy range 7.810418978237976e-13 charged coherent P5 fraction 0.9955093717796051 neutral norm2 3.9049498575974016e-05
complement 0 0.5 0.0 0 (np.float64(-2.591150091189067e-15), np.float64(4.650568781001662e-10))
complement 0 0.5 0.0 1 (np.float64(-2.33958212117071e-15), np.float64(4.711862250858453e-10))
complement 0 0.5 0.0 2 (np.float64(0.0036431387117468834), np.float64(4.70830400314953e-10))
complement 0 0.5 0.0 3 (np.float64(-2.8427180612074247e-15), np.float64(4.715370955032081e-10))
complement 0 0.5 0.7075589032680035 0 (np.float64(-5.5848089344075405e-15), np.float64(4.660162703555638e-10))
complement 0 0.5 0.7075589032680035 1 (np.float64(-7.09421675451771e-15), np.float64(4.702131964010384e-10))
complement 0 0.5 0.7075589032680035 2 (np.float64(-7.396098318539745e-15), np.float64(4.698912400719694e-10))
complement 0 0.5 0.7075589032680035 3 (np.float64(-6.867805581501184e-15), np.float64(4.705239815182057e-10))
orbit 1 0.125 T 4.069342285510929 E 0.037250661620668535 res 1.071743277334387e-14 perioderr 2.7160752247942366e-10 energy range 1.6201623376232988e-12 charged coherent P5 fraction 0.00033880916336332653 neutral norm2 5.374830593672444e-08
orbit 1 0.25 T 4.066792204654557 E 0.14942131932246794 res 5.0728328529042635e-15 perioderr 1.1657039001119943e-10 energy range 8.850142840799435e-13 charged coherent P5 fraction 0.0005586772999583659 neutral norm2 1.414909110855859e-06
complement 1 0.25 0.0 0 (np.float64(-1.4468853421570782e-15), np.float64(3.422074702127251e-10))
complement 1 0.25 0.0 1 (np.float64(-2.0201795343325264e-15), np.float64(3.5505901554418084e-10))
complement 1 0.25 0.0 2 (np.float64(-1.6106836827786348e-15), np.float64(3.550572625398762e-10))
complement 1 0.25 0.0 3 (np.float64(-1.883680917147896e-15), np.float64(3.5506256276665584e-10))
complement 1 0.25 0.7719151041436937 0 (np.float64(-4.422555196782039e-15), np.float64(3.4398149765775905e-10))
complement 1 0.25 0.7719151041436937 1 (np.float64(-6.961429476416209e-15), np.float64(3.6162016785515233e-10))
complement 1 0.25 0.7719151041436937 2 (np.float64(-7.0979280936008425e-15), np.float64(3.61616356931946e-10))
complement 1 0.25 0.7719151041436937 3 (np.float64(-6.142437773308409e-15), np.float64(3.616255094201468e-10))

```

## Exact local stdout: nonlinear.log

```text
C3 active lambda [2.         2.38085331 4.         6.         6.30208326 7.40756305
 8.43736443 9.        ] hidden [18 18 16 16] clock m 9 dimension 16
orbit 0 0.125 T 4.438267263035235 E 0.03130825865692982 res 2.769705762634344e-12 perioderr 5.266203461399749e-10 energy range 1.5760240335005449e-12 charged coherent P5 fraction 0.9841692432659469 neutral norm2 1.5869377575396608e-07
orbit 0 0.25 T 4.433037424180559 E 0.12545260893565757 res 6.055579503874951e-15 perioderr 3.6748673050901707e-10 energy range 1.2873313526284846e-12 charged coherent P5 fraction 0.9889964348776787 neutral norm2 2.513710589269943e-06
orbit 0 0.5 T 4.413212956101502 E 0.505243526122905 res 1.0515521003312563e-11 perioderr 1.822844602469849e-10 energy range 7.810418978237976e-13 charged coherent P5 fraction 0.9955093717796051 neutral norm2 3.9049498575974016e-05
full imaginary Floquet eigenvalue (1.0162078926387148+0j) growth 0.0036431387117621824 eigen residual 5.967156891296568e-15
nonlinear 0.001 2e-09 energy drift 2.677391996996903e-08 early growth 0.003643104935380967 imag final 0.07697427411414495 P5 min max 0.9955610565926103 0.9957671645104275 J min max final -4.916106532393831e-08 2.0913763459555163e-06 2.0913763459555163e-06
nonlinear -0.001 2e-09 energy drift 2.677391996996903e-08 early growth 0.003643104935380967 imag final 0.07697427411414495 P5 min max 0.9955610565926103 0.9957671645104275 J min max final -2.0913763459555163e-06 4.916106532393831e-08 -2.0913763459555163e-06
nonlinear 0.001 2e-11 energy drift 1.5894052740605957e-10 early growth 0.0036431049158100765 imag final 0.07697426306396651 P5 min max 0.9955610566601744 0.9957671685530523 J min max final -4.9157441619084436e-08 2.0913729121685977e-06 2.0913729121685977e-06
nonlinear 0 2e-09 energy drift 2.627247619457762e-08 early growth 0 imag final 0.0 P5 min max 0.9955610448159162 0.9955610664570302 J min max final 0.0 0.0 0.0
mirror residual 0.0 tolerance residuals [2.64821987e-08 1.10501784e-08 8.72326944e-09 4.45747400e-11] real control current max 0.0

```

## Exact local stdout: radiation.log

```text
C3 active lambda [2.         2.38085331 4.         6.         6.30208326 7.40756305
 8.43736443 9.        ] hidden [18 18 16 16] clock m 9 dimension 16
orbit 0 0.125 T 4.438267263035235 E 0.03130825865692982 res 2.769705762634344e-12 perioderr 5.266203461399749e-10 energy range 1.5760240335005449e-12 charged coherent P5 fraction 0.9841692432659469 neutral norm2 1.5869377575396608e-07
harmonic 0 0.125 omega 1.4156843053391632 coefficient norm [(2, np.float64(0.0018260798897711662)), (4, np.float64(4.055522824065737e-07)), (6, np.float64(1.1739395485703642e-10)), (8, np.float64(2.674264129289319e-14))] phase imag 5.356299489281395e-13 FFT error 5.2395879976532775e-17
radiation 0 0.125 width/periodunit 0.5 total power [1.5164478841770797e-14, 2.592573846624649e-14] P5 flux fraction 0.6309467353726554 first open (4, [3.750545672050677, 4.008315461404961], [1.516447878050984e-14, 2.5925738453817006e-14], np.float64(4.912760393497634e-15))
radiation 0 0.125 width/periodunit 1.0 total power [5.021964031553264e-15, 4.061933509891222e-15] P5 flux fraction 0.44715756550082236 first open (4, [3.750545672050677, 4.008315461404961], [5.021964031553258e-15, 4.061933509891221e-15], np.float64(5.022281386387197e-15))
radiation 0 0.125 width/periodunit 2.0 total power [2.304189092671969e-22, 9.336832912612822e-24] P5 flux fraction 0.03894310446008202 first open (4, [3.750545672050677, 4.008315461404961], [2.304189092671969e-22, 9.336832912612822e-24], np.float64(1.902677011725918e-15))
orbit 0 0.25 T 4.433037424180559 E 0.12545260893565757 res 6.055579503874951e-15 perioderr 3.6748673050901707e-10 energy range 1.2873313526284846e-12 charged coherent P5 fraction 0.9889964348776787 neutral norm2 2.513710589269943e-06
harmonic 0 0.25 omega 1.417354447067639 coefficient norm [(2, np.float64(0.007249829291606237)), (4, np.float64(6.085954230161164e-06)), (6, np.float64(6.436660604957119e-09)), (8, np.float64(6.4786031187213975e-12))] phase imag 4.536878357123572e-13 FFT error 1.0682377717991233e-16
radiation 0 0.25 width/periodunit 0.5 total power [2.67511207514249e-12, 6.382700994069107e-12] P5 flux fraction 0.7046624770569111 first open (4, [3.76062468985654, 4.017747883822303], [2.6751119051600506e-12, 6.382700947177682e-12], np.float64(3.4399648454947447e-15))
radiation 0 0.25 width/periodunit 1.0 total power [8.719625393879674e-13, 9.860104470057886e-13] P5 flux fraction 0.5306914870272639 first open (4, [3.76062468985654, 4.017747883822303], [8.719625393879504e-13, 9.860104470057863e-13], np.float64(3.702886034637777e-15))
radiation 0 0.25 width/periodunit 2.0 total power [3.754753225301713e-20, 2.1421489908597135e-21] P5 flux fraction 0.05397244129266458 first open (4, [3.76062468985654, 4.017747883822303], [3.754753225301713e-20, 2.1421489908597135e-21], np.float64(1.6322787004580478e-15))
orbit 0 0.5 T 4.413212956101502 E 0.505243526122905 res 1.0515521003312563e-11 perioderr 1.822844602469849e-10 energy range 7.810418978237976e-13 charged coherent P5 fraction 0.9955093717796051 neutral norm2 3.9049498575974016e-05
harmonic 0 0.5 omega 1.423721304564002 coefficient norm [(2, np.float64(0.028378921317120578)), (4, np.float64(8.568975573937639e-05)), (6, np.float64(2.903290772596549e-07)), (8, np.float64(1.036689162039149e-09))] phase imag 5.25878178225938e-13 FFT error 4.2833604249537846e-16
radiation 0 0.5 width/periodunit 0.5 total power [2.7004268766184234e-10, 1.4293279100573617e-09] P5 flux fraction 0.8410925268306526 first open (4, [3.798910060676717, 4.053605512270623], [2.700424293187682e-10, 1.4293277581346047e-09], np.float64(4.740396584194978e-16))
radiation 0 0.5 width/periodunit 1.0 total power [8.289783612984506e-11, 2.093427941020127e-10] P5 flux fraction 0.7163370607842051 first open (4, [3.798910060676717, 4.053605512270623], [8.28978361298208e-11, 2.093427941020059e-10], np.float64(5.667173738175813e-16))
radiation 0 0.5 width/periodunit 2.0 total power [2.8083292594026576e-18, 3.6747081130243545e-19] P5 flux fraction 0.11570968043364561 first open (4, [3.798910060676717, 4.053605512270623], [2.8083292594026576e-18, 3.6747081130243545e-19], np.float64(3.905320220243887e-16))
orbit 1 0.125 T 4.069342285510929 E 0.037250661620668535 res 1.071743277334387e-14 perioderr 2.7160752247942366e-10 energy range 1.6201623376232988e-12 charged coherent P5 fraction 0.00033880916336332653 neutral norm2 5.374830593672444e-08
harmonic 1 0.125 omega 1.5440296898963604 coefficient norm [(2, np.float64(0.0011446188787599917)), (4, np.float64(1.8154098372753338e-06)), (6, np.float64(1.2805110550543966e-09)), (8, np.float64(4.1245753530973826e-13))] phase imag 8.136471673439814e-13 FFT error 4.465710092209822e-16
radiation 1 0.125 width/periodunit 0.5 total power [5.025712404222361e-13, 3.648430450209508e-16] P5 flux fraction 0.000725426265909798 first open (4, [4.488256112623612, 4.705788237107914], [5.025712357987729e-13, 3.6484303050451045e-16], np.float64(1.5409159870177048e-15))
radiation 1 0.125 width/periodunit 1.0 total power [5.690062914625198e-14, 2.2017748727591593e-17] P5 flux fraction 0.0003868012105658688 first open (4, [4.488256112623612, 4.705788237107914], [5.690062914625182e-14, 2.2017748727591324e-17], np.float64(1.1254779703111089e-15))
radiation 1 0.125 width/periodunit 2.0 total power [3.566604111487485e-23, 1.1140390540882642e-27] P5 flux fraction 3.123431205209386e-05 first open (4, [4.488256112623612, 4.705788237107914], [3.566604111487485e-23, 1.1140390540882642e-27], np.float64(3.1983777472517397e-16))
orbit 1 0.25 T 4.066792204654557 E 0.14942131932246794 res 5.0728328529042635e-15 perioderr 1.1657039001119943e-10 energy range 8.850142840799435e-13 charged coherent P5 fraction 0.0005586772999583659 neutral norm2 1.414909110855859e-06
harmonic 1 0.25 omega 1.5449978732594958 coefficient norm [(2, np.float64(0.005875592470547144)), (4, np.float64(3.756850090284042e-05)), (6, np.float64(1.0717647075645562e-07)), (8, np.float64(1.5519040040874945e-10))] phase imag 1.2344903536104272e-12 FFT error 5.828551524262075e-16
radiation 1 0.25 width/periodunit 0.5 total power [2.1418546020026516e-10, 2.5332087703615115e-13] P5 flux fraction 0.0011813202619578103 first open (4, [4.493583742851783, 4.710869861715757], [2.141854280381306e-10, 2.533207141196433e-13], np.float64(4.591575555770246e-16))
radiation 1 0.25 width/periodunit 1.0 total power [2.4078425554267037e-11, 1.5191429744725603e-14] P5 flux fraction 0.0006305167777343872 first open (4, [4.493583742851783, 4.710869861715757], [2.4078425554265932e-11, 1.5191429744722614e-14], np.float64(3.349031727310519e-16))
radiation 1 0.25 width/periodunit 2.0 total power [1.4670361802405334e-20, 7.494980564269949e-25] P5 flux fraction 5.108665874570832e-05 first open (4, [4.493583742851783, 4.710869861715757], [1.4670361802405334e-20, 7.494980564269949e-25], np.float64(9.540222533343994e-17))
orbit 1 0.375 T 4.053203275053629 E 0.3462613939074417 res 1.088002354783482e-12 perioderr 6.458573755847533e-11 energy range 6.415423747796467e-13 charged coherent P5 fraction 0.0016714641316945846 neutral norm2 2.1380062384640485e-05
harmonic 1 0.375 omega 1.5501776942328294 coefficient norm [(2, np.float64(0.02277073117777423)), (4, np.float64(0.000331426350798613)), (6, np.float64(2.2282518674966738e-06)), (8, np.float64(8.78736405276101e-09))] phase imag 1.357986016232894e-12 FFT error 3.6320711655447385e-16
radiation 1 0.375 width/periodunit 0.5 total power [1.624770086147519e-08, 5.5482468298457856e-11] P5 flux fraction 0.003403167784854209 first open (4, [4.5220365035183185, 4.738017954709774], [1.6247687442384778e-08, 5.548228545237938e-11], np.float64(2.6254751692830387e-16))
radiation 1 0.375 width/periodunit 1.0 total power [1.7589063789209841e-09, 3.217481574859812e-12] P5 flux fraction 0.0018259111331450023 first open (4, [4.5220365035183185, 4.738017954709774], [1.7589063789205397e-09, 3.2174815748565684e-12], np.float64(1.9219115668755172e-16))
radiation 1 0.375 width/periodunit 2.0 total power [9.21525747633105e-19, 1.388107341485213e-22] P5 flux fraction 0.0001506087359965617 first open (4, [4.5220365035183185, 4.738017954709774], [9.21525747633105e-19, 1.388107341485213e-22], np.float64(5.520747907187297e-17))

```

## Exact local stdout: standing_attempt1.log

```text
C3 active lambda [2.         2.38085331 4.         6.         6.30208326 7.40756305
 8.43736443 9.        ] hidden [18 18 16 16] clock m 9 dimension 16
orbit 0 0.125 T 4.438267263035235 E 0.03130825865692982 res 2.769705762634344e-12 perioderr 5.266203461399749e-10 energy range 1.5760240335005449e-12 charged coherent P5 fraction 0.9841692432659469 neutral norm2 1.5869377575396608e-07
orbit 0 0.25 T 4.433037424180559 E 0.12545260893565757 res 6.055579503874951e-15 perioderr 3.6748673050901707e-10 energy range 1.2873313526284846e-12 charged coherent P5 fraction 0.9889964348776787 neutral norm2 2.513710589269943e-06
orbit 0 0.5 T 4.413212956101502 E 0.505243526122905 res 1.0515521003312563e-11 perioderr 1.822844602469849e-10 energy range 7.810418978237976e-13 charged coherent P5 fraction 0.9955093717796051 neutral norm2 3.9049498575974016e-05
orbit 1 0.125 T 4.069342285510929 E 0.037250661620668535 res 1.071743277334387e-14 perioderr 2.7160752247942366e-10 energy range 1.6201623376232988e-12 charged coherent P5 fraction 0.00033880916336332653 neutral norm2 5.374830593672444e-08
orbit 1 0.25 T 4.066792204654555 E 0.14942131932246824 res 3.806641459806956e-15 perioderr 1.1657140856757688e-10 energy range 8.851530619580217e-13 charged coherent P5 fraction 0.0005586772999583288 neutral norm2 1.4149091108561146e-06
Traceback (most recent call last):
  File "/tmp/cat19/standing.py", line 100, in <module>
    x,T,sol,g=shoot(j,A,guess);guess=g.copy();guess[:-1]*=2;orbits.append((j,A,T,sol))
              ~~~~~^^^^^^^^^^^
  File "/tmp/cat19/standing.py", line 57, in shoot
    rt=root(fun,guess,tol=1e-10);x,t=unpack(rt.x);res=np.linalg.norm(fun(rt.x));assert res<1e-8 and abs(t-np.pi/om)<.4,(rt.message,res,t)
                                                                                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: ('The iteration is not making good progress, as measured by the \n improvement from the last ten iterations.', np.float64(0.013245384149075333), np.float64(2.034219582165239))

```
