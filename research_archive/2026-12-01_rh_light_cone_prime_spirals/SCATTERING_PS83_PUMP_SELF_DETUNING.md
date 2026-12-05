# PS83 — self-detuning of reciprocal cusp wave conversion
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite-mode perturbation and executed reduced model. P1/G1 OPEN. Manager audit requested; no claim of novelty, laboratory validation or arithmetic discovery.

Preflight: root AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, board b1ff5b8f (M90/M91), SCATTERING.md 9a87e999, PS82 at f951bfde84a9246c45d800f9240c04b98a06c846 read (and prior conversation retrieval returned November/December scattering summaries, not full transcripts). M90's aligned common-pump ODE already establishes generic logarithmic seed delay; this calculation instead tests whether a native spatial wave system actually has a resonant channel before a rotating-wave approximation. M91 board suggests adiabatic torque, already a prior scattering topic; elected to finish PS82's specific spatial gain follow-up rather than duplicate the manager's prepared resonant ODE. Replaced traveling pump with exact standing eigenmode to avoid assuming a traveling solution on a nontranslation-invariant cusp. CI/other historical auxiliary files not exhaustively reviewed. No old gates, workflow, schedule or board edits.

## Model and perturbative prediction
On prescribed circular metric ell²(dr²+f² dx²), use PS82's invariant real axisymmetric scalar/azimuthal Maxwell sector and canonical fields v,b. Positive energy in normalized units:
E=1/2 integral [v_t²+b_t²+v L_v v+b L_b b+g² v² b²/f] dr,
where the operator terms are integrated quadratic forms; L_v=-d²/dr²+(log f)'²/4+(log f)''/2, L_b with opposite sign on the second derivative. Dirichlet ends. t=c t_phys/ell. No charge or radial current in invariant sector. For f=e^-r both L's equal -d²/dr²+1/4. Gauge gap equality is inherited from this geometry and boundary, not inferred from RH. With b=0 an exact pump v=A u_1(r) cos(omega_1 t) exists, u_1 lowest normalized scalar eigenfunction. It cannot generate b from exactly zero data. Linearized gauge seed obeys b_tt+(L_b+g² A² u_1²/f cos²(omega_1 t))b=0. This is an exact variational equation along an autonomous solution, not an externally maintained pump in the full reciprocal experiment.

Let tau=omega_1 t, M_ij=<w_i,u_1² w_j/f>/<w_1,u_1² w_1/f>, q=g² A² <w_1,u_1² w_1/f>/(4 omega_1²), where w_j gauge eigenfunctions. Uniform gauge mass-squared shift is an investigator-selected detuning control: choose scaled free squared frequencies D_j=1+d+(lambda_j-lambda_1)/omega_1², d=(lambda_1+shift)/omega_1²-1. Native d=lambda_1/omega_1²-1. Retain positive D_j. Galerkin linear equation y''+[diag(D)+4q cos²(tau) M] y=0. Physical observable is the growth exponent in units c omega_1/ell, not a logarithmic prime spectrum. For an isolated fundamental Floquet pair at q=d=0 in a fixed finite mode truncation (no other multipliers -1), projection onto fundamental at first order gives
y_1''+[1+d+2q+2q cos(2tau)] y_1=0.
The positive mean shift is twice the magnitude of the pair-driving Fourier coefficient. Write y_1=a exp(i tau)+conj(a) exp(-i tau); retaining terms of order q,d gives 2i a'=-(d+2q)a-q conj(a). Eigenvalues squared = [q²-(d+2q)²]/4. At fixed d/q away from tongue endpoints, the isolated pair's real exponent has leading value q/2 at d=-2q and no first-order growth at d=0 or -4q. First tongue is -3q<d<-q to leading order. Higher spatial modes can shift boundaries; no continuum or all-band stability theorem. Isolated-pair condition fails in the flat cavity (integer mode ratios); flat result is a numerical control, not an application of this isolated-pair proof. For N=16, minimum distance of higher frequency ratios to odd integers was 0.01641069 (cusp), 0.01286305 (power), 0.02402269 (random), zero (flat). For the literal single-oscillator Mathieu model the first gap upper edge a1(q) <=1+q follows from antiperiodic min-max on span sin(tau),cos(tau), and a=1+2q+d; exact d=0 misses that gap for all q>0. This does NOT extend automatically to the coupled PDE or exclude higher gaps. Literature cross-check: NIST DLMF https://dlmf.nist.gov/28.6 and https://dlmf.nist.gov/28.17 ; Mathieu theory is established, no discovery priority.

## Executed experiment and limitations
52 reported monodromy configurations (plus four repeated baseline calls for native detunings) at L=4.3 with 8 or 16 sine modes, 192-point Gauss quadrature, DOP853. Compare exponential, flat, power f=(1+r/2)^-2, and seeded random perturbation of log f. q=.01,.02,.04 and d/q=0,-2,-4, plus native d at q=.02. Geometry, cavity length, amplitude, artificial detuning and control profiles chosen as experimental controls, no prime/zeta inputs. Each profile calibrated by its own first-mode overlap, not fitted to gain. Maximum absolute monodromy symplectic defect 9.32662613806201e-10; maximum 8 vs 16 mode exponent discrepancy at q=.02 across 12 comparisons 2.648794308890423e-10 (also tighter integration tolerance, not separate time convergence). All first script assertions passed. At q=.02 centered growth exponents cusp .00990173864, flat .00962294846, power .00996211742, random .00989295684. All d=0 and -4q cases reported exponent <=9.2e-16. Native power d=-.1942563074 and native random d=-.01353342627 at q=.02 had no resolved exponential growth. These are finite Galerkin Floquet tests, not a proof of arbitrary spectrum stability.

Second test evolves BOTH fields with the same positive quartic energy in cusp, N=8, q=.04, three phases of equal initial incremental total seed energy (1e-6 relative to pump), d=0 or -.08, plus zero seed and extended phase test. No ongoing drive, no pump replenishment. At exact native match, max free gauge fraction 2.759208873e-6 over tau<=500; at d=-.08 phase 0 and pi/2 reached .31255834 and .31256042 at tau=371.6 and 368.4. Initial assertion requiring ALL three phases to exceed .05 by tau=500 FAILED: pi/4 reached only .02485482 by 500. Retained this failure and extended that phase run to 650 rather than erasing the datum; peak .31238276 at 591.4. Exact zero seed stays zero. Maximum relative total energy drift over final eight trajectories 1.1728917836961728e-10; all final scoped assertions passed. No convergence test of nonlinear trajectories beyond one truncation/time solver, no continuum, open scattering or laboratory claim. No claim that pi/4 is precisely the stable eigenvector; slower growth is consistent with smaller growing-mode projection. Linear Floquet gain is not late nonlinear growth. Physical discriminator: prepare fundamental scalar standing wave and independently calibrate gauge gap and positive cross-Kerr interaction in a reciprocal two-field cavity; sweep a small *negative* gauge squared-frequency mismatch and measure early seed gain and later total action/energy transfer, with phase and no-seed controls. At weak isolated resonance the largest gain is expected near shift=-2q omega_1², not at equal bare frequencies. The actual Maxwell analog must realize the stated energy and Gauss sector. Finite loss, noise, higher modes, and preparation matter.

Interpretation: matching native 1/4 spectral thresholds does not alone produce parametric transfer; mean positive frequency renormalization can prevent leading resonance even though the pump and seed share an identical free operator. Controls reproduce the effect. It is a conventional parametric detuning mechanism, not a new fundamental arithmetic law or decisive broad falsification. No user notification warranted. Manager audit requested for isolated-pair averaging, flat degeneracy limitation and energy bookkeeping. Next: avoid another prescribed common pump; return to open-channel propagation, and test spatially localized wave-induced gauge scattering with an independently calibrated contact and outgoing flux, not a cavity Floquet exponent as a zeta resonance. Preserve prior evidence.

## Exact final replay 1
Save as ps83.py; run OPENBLAS_NUM_THREADS=1 python ps83.py.
~~~python
import numpy as np
from scipy.linalg import eigh, eigvals
from scipy.integrate import solve_ivp
from numpy.polynomial.legendre import leggauss
rng=np.random.default_rng(831205)
c=rng.uniform(-.08,.08,4); L=4.3

def model(kind,N):
 x,w=leggauss(192);r=(x+1)*L/2;w=w*L/2
 j=np.arange(1,N+1);k=j*np.pi/L; B=np.sqrt(2/L)*np.sin(r[:,None]*k)
 if kind=='flat': l=lp=lpp=np.zeros_like(r)
 elif kind=='power':l=-2*np.log1p(r/2);lp=-2/(r+2);lpp=2/(r+2)**2
 else:
  l=-r;lp=-np.ones_like(r);lpp=np.zeros_like(r)
  if kind=='random':
   a=np.arange(1,5)*np.pi/L
   l+=np.sin(r[:,None]*a)@c;lp+=np.cos(r[:,None]*a)@(a*c);lpp-=np.sin(r[:,None]*a)@(a*a*c)
 def mat(v):return B.T@((w*v)[:,None]*B)
 V=np.diag(k*k)+mat(lp*lp/4+lpp/2);G=np.diag(k*k)+mat(lp*lp/4-lpp/2)
 ev,U=eigh(V);eg,W=eigh(G);omega=np.sqrt(ev[0]);u=B@U[:,0]
 M=W.T@mat(np.exp(-l)*u*u)@W;M/=M[0,0]
 return omega,eg,M

def run(kind,N,q,d,rtol=2e-10):
 om,eg,M=model(kind,N);D=(eg-eg[0])/om**2+1+d
 assert min(D)>0
 def fun(t,y):
  Y=y.reshape(2*N,2*N);return np.concatenate((Y[N:],-D[:,None]*Y[:N]-4*q*np.cos(t)**2*(M@Y[:N])),axis=0).ravel()
 Y=solve_ivp(fun,[0,np.pi],np.eye(2*N).ravel(),method='DOP853',rtol=rtol,atol=rtol*.01).y[:,-1].reshape(2*N,2*N)
 J=np.block([[np.zeros((N,N)),np.eye(N)],[-np.eye(N),np.zeros((N,N))]])
 mu=max(0,np.log(max(abs(eigvals(Y))))/np.pi); sym=np.max(abs(Y.T@J@Y-J))
 return mu,sym,(eg[0]/om**2-1)
if __name__=='__main__':
 rows=[]
 for kind in ['cusp','flat','power','random']:
  for q in [.01,.02,.04]:
   for ratio in [0,-2,-4]:
    d=ratio*q; z=run(kind,8,q,d);rows.append((kind,8,q,ratio,*z))
  for ratio in [0,-2,-4]:
   q=.02;z=run(kind,16,q,ratio*q,4e-11);rows.append((kind,16,q,ratio,*z))
  _,_,d=run(kind,8,.02,0);z=run(kind,8,.02,d);rows.append((kind,8,.02,'native',*z))
 for row in rows: print(row)
 err=max(r[5] for r in rows); ref=max(abs(next(r[4] for r in rows if r[:4]==(k,8,.02,s))-next(r[4] for r in rows if r[:4]==(k,16,.02,s))) for k in ['cusp','flat','power','random'] for s in [0,-2,-4]); print('count',len(rows),'sym',err,'ref',ref,'random',c)
 assert err<2e-7 and ref<2e-4
 for k in ['cusp','flat','power','random']:
  for q in [.01,.02,.04]:
   sub=[r for r in rows if r[:3]==(k,8,q) and isinstance(r[3],int)]
   z={r[3]:r[4] for r in sub};assert z[0]<q*.12 and z[-4]<q*.12 and abs(z[-2]/q-.5)<.08,(k,q,z)
~~~
Final aggregate output: count 52 sym 9.32662613806201e-10 ref 2.648794308890423e-10 random [-0.03860305 -0.00372547 -0.00783615 0.05064644]. Note: earlier prose bound 9.2e-16 covers the matched d=0,-4q cases up to rounding; no rigorous interval stability assertion.

## Exact final replay 2
Save as ps83fullfinal.py; run OPENBLAS_NUM_THREADS=1 python ps83fullfinal.py.
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from numpy.polynomial.legendre import leggauss
L=4.3;N=8;q=.04
x,w=leggauss(128);r=(x+1)*L/2;w*=L/2;k=np.arange(1,N+1)*np.pi/L;B=np.sqrt(2/L)*np.sin(r[:,None]*k);lam=k*k+.25;D=lam/lam[0];C=w*np.exp(r);C*=4*q/(C@B[:,0]**4)

def sim(d,phase,seed,T=500):
 G=D+d
 def rhs(t,y):
  v,b,p,z=y.reshape(4,N);V=B@v;W=B@b
  return np.r_[p,z,-D*v-B.T@(C*V*W**2),-G*b-B.T@(C*W*V**2)]
 v,b,p,z=np.zeros((4,N));v[0]=1;b[0]=seed*np.cos(phase);z[0]=seed*np.sin(phase)
 norm=np.sqrt((G[0]+4*q)*b[0]**2+z[0]**2)
 if seed:b*=seed/norm;z*=seed/norm
 y0=np.r_[v,b,p,z];t=np.linspace(0,T,round(5*T)+1)
 sol=solve_ivp(rhs,[0,T],y0,t_eval=t,method='DOP853',rtol=2e-10,atol=2e-12,max_step=.25);assert sol.success
 v,b,p,z=sol.y.reshape(4,N,-1);ev=.5*np.sum(D[:,None]*v*v+p*p,axis=0);eb=.5*np.sum(G[:,None]*b*b+z*z,axis=0);ei=.5*(C@((B@v)**2*(B@b)**2));E=ev+eb+ei
 err=np.max(abs(E/E[0]-1));gain=np.max(eb/E[0]);print(d,phase,seed,'err',err,'max gauge',gain,'at',t[np.argmax(eb)],'last',eb[-1]/E[0],flush=True);assert err<1e-7
 return gain
z=[sim(d,phase,.001) for d in [0,-.08] for phase in [0,np.pi/4,np.pi/2]];z.append(sim(-.08,0,0));z.append(sim(-.08,np.pi/4,.001,650));assert max(z[:3])<.001 and min(z[3],z[5],z[7])>.05 and z[4]<z[7] and z[6]==0
~~~
Output:
~~~
0 0 0.001 err 1.1696432711261195e-10 max gauge 2.7592088731046506e-06 at 232.4 last 2.472126083974642e-06
0 0.7853981633974483 0.001 err 1.1693324086792245e-10 max gauge 1.945440513893458e-06 at 248.20000000000002 last 1.167228078600455e-06
0 1.5707963267948966 0.001 err 1.16899045998764e-10 max gauge 9.99999000001e-07 at 0.0 last 3.983509910674023e-07
-0.08 0 0.001 err 6.494305093696084e-11 max gauge 0.31255833560849033 at 371.6 last 0.006029610825914393
-0.08 0.7853981633974483 0.001 err 1.0459577648447294e-10 max gauge 0.02485482312649035 at 500.0 last 0.02485482312649035
-0.08 1.5707963267948966 0.001 err 6.769818039487063e-11 max gauge 0.31256041903601967 at 368.40000000000003 last 0.005388662742927184
-0.08 0 0 err 1.1728917836961728e-10 max gauge 0.0 at 0.0 last 0.0
-0.08 0.7853981633974483 0.001 err 1.0459577648447294e-10 max gauge 0.31238276205533894 at 591.4 last 0.08528000439160066
~~~
RESUME HERE: P1/G1 OPEN. No arithmetic-specific spectral generator from this model; next run use localized open-wave measurement and compare native versus independently calibrated generic geometry, not another aligned pump experiment.
