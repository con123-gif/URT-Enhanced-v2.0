# P-G89 — Autonomous quadrature histories break the shared-history action law
2026-12-05. CLOSED INTERNALLY for the scoped balance identity and finite numerical counterexample; PHYSICAL IDENTIFICATION PENDING. Internal manager handoff, not a fundamental discovery.

Continuity: AGENTS.md a45bff80; RESEARCH_STATE 91e1c96f; log 4fccb595; protocols ca67d897/61459cfd; PRIME_GEOMETRY c633efb8; BOARD 75a45667 (M89); PG88 exact commit 76dd1c2ce4d7b17d030668503cad3567f062c004, including its PG85–87 provenance and executable code. Old CI summary 3ba2a9b7 reports PASS at 4786500, not a test of this new work. Full historical transcripts and exhaustive archive/literature review not recovered. Manager's latest suggested mixed-mode open traction is a distinct next geometry direction; first finish PG88's explicit phase discriminator. No old gates, queues, registry or peer files touched.

## Exact balance and experimentally discriminating consequence
Retain the PG88 unit-mass/unit-spring exterior and reciprocal Hamiltonian wave plus mechanical coordinate q. Write x,y for actual independent real trajectories, with their own q_x,q_y, same constant mass M and damping M Gamma. With I=y^T M x' - x^T M y', direct subtraction gives
I' = y^T [K(q_y)-K(q_x)] x - sum_j gamma_j I_j.
Only when both waves see the same stiffness history (or the bilinear difference vanishes) is the PG88 signed action identity recovered. For the two attachment springs, the new source is sum_b [k_b(q_y)-k_b(q_x)] r_xb r_yb. This is action/time, not an energy source. Wave/oscillator total energy still obeys E'=-sum gamma_j m_j x_j'^2 on each trajectory separately. A complex combination of two independent autonomous quadratures is not a single solution of a linear time-dependent wave equation. No universal positive action follows from reciprocity.

For a fixed shared history, complex companion Z=x+i z and real rotated trace Re(exp(i theta)Z) have positive-frequency action proxy R(theta)=P+N+Re(exp(2i theta) C_complex) with P,N and C as in PG88 (sign convention for complex C chosen accordingly). Thus R(0)+R(pi/2)=2(P+N), independent of any cancellation. In particular if N>0 and P-N=1 then at least one quadrature has R>=1+2N. This is exact algebra for the defined finite-record band proxy and is an outgoing physical action relation only in the appropriate traveling-wave limit. Rotation of prepared phase in an actual autonomous system changes q history; applying the same frozen-history rotation formula to that experiment is unjustified.

## Executed phase experiment
Local Python/NumPy/Numba, OPENBLAS_NUM_THREADS=1, /tmp/pg89.py and two refinement runs, all exit 0. Thirteen configurations, each with two autonomous real waves and one frozen-history diagnostic companion. x phase theta, y,z phase theta+pi/2. Both real trajectories start q=seed cos(psi), q'=-Omega seed sin(psi). Same bare carrier amplitude .5. Mechanical seed .01 or .5 independently chosen; randomized and quadratic stiffness controls, uncoupled g=0 control. No primes, zeta amplitudes or fitted constants. The actual initial total energies may differ for the two phases at nonzero q (computed separately), so they are fixed bare carrier action comparisons, not exact equal-total-energy comparisons. At baseline q seed .01 the difference is small.

Columns case | real action Rx,Ry | frozen quadrature Rz | independent signed cut flux | integrated source W/I0 | max |q_x-q_y|:
base dt=.05 | .99920355,1.00087021 | 1.04518564 | .13979226 | -.86020774 | .85876493
base dt=.025 | .99982329,1.00024383 | 1.04480637 | .16087464 | -.83912536 | .86225468
base dt=.0125 | .99994564,1.00009422 | 1.04475440 | .16694516 | -.83305485 | .85672927
carrier90 | 1.00087021,.99920355 | 1.04212788 | .13979226 | -.86020774 | .85876493
phase45 psi=pi/2 | 1.00002821,1.00003011 | 1.04266349 | .99890456 | -.00109544 | .07877594
large0 | 1.00100486,1.00519480 | 1.02860813 | .85598992 | -.14401005 | .35070674
large90 | 1.00519480,1.00100486 | 1.02293236 | .85598992 | -.14401005 | .35070674
large45 psi=pi/2 | 1.00065341,.99975694 | 1.01703553 | .99868280 | -.00131719 | .06951203
large0fine | 1.00183804,1.00456731 | 1.02771105 | .84556662 | -.15443335 | .41086464
large90fine | 1.00456731,1.00183804 | 1.02368199 | .84556662 | -.15443335 | .41086464
random | .99823491,1.00382509 | 1.04330434 | .81699993 | -.18299842 | .29483409
power | .99958625,1.00443382 | 1.02583736 | .95055722 | -.04944278 | .73704020
static | ~0,~0 | ~0 | ~0 | 0 | 0

Strong baseline cross-action loss persists under timestep refinement (source -83.3% of I0, signed net flux .167). Individual actual outgoing real action proxies remain near 1, while the frozen-history quadrature can be about 4.48% above 1. Therefore the apparent cancellation in PG88 is not a shared-history phase-invariant law, and its extension to an independent autonomous pair is decisively false in this model. Not a disproof of approximate individual real-wave action conservation; larger seed values give deviations but no continuum extrapolation sufficient to settle exact conservation. The two actual baseline energy loss fractions at finest timestep were .86886304 and .86919458, despite the severe cross-action change. This is a phase-sensitive discriminator not apparent in energy-only measurements.

All programmed assertions passed: exact discrete cross-ledger maximum relative discrepancy 2.813e-13, frozen rotation closure 4.441e-16, maximum sampled energy-ledger relative discrepancy .001663 (baseline finest .000102283). The cross identity is structural for the split integrator, not a validation of the underlying trajectory; the energy check is separate. Finite damped leads, time window, investigator-selected phase/parameters, no interval error or lab validation. The numerical cross flux remains phase dependent and is not a universal continuum coefficient. No autonomous prime/zeta spectrum.

## Replay (local executed Python; includes two additional refinements)
~~~python
import numpy as np
from numba import njit
@njit
def wave(u,s,k,L,B):
 f=-2*u.copy();f[1:]+=u[:-1];f[:-1]+=u[1:]
 r=s-np.array([u[B],u[B+L]])
 f[B]+=k[0]*r[0];f[B+L]+=k[1]*r[1]
 return f,-k*r,r
@njit
def energy(u,v,s,sv,q,qv,k,mu,Om,L,B):
 r=s-np.array([u[B],u[B+L]])
 return .5*(np.dot(v,v)+mu*np.dot(sv,sv)+np.sum(np.diff(u)**2)+u[0]**2+u[-1]**2+np.dot(k,r*r)+qv*qv+Om*Om*q*q)
@njit
def stiff(kap,g,q,kind):
 a=np.array([1.,-1.]);b=1+g*q*a
 if kind==0:
  k=kap*np.exp(g*q*a);return k,g*k*a
 return kap*b*b,2*kap*g*a*b
@njit
def run(L,m,B,mu,g,Om,A,seed,theta,psi,dt,T,kind):
 w=2*np.sin(np.pi*m/(2*L));kap=mu*w*w;N=2*B+L+1
 V=np.zeros(N);S=np.zeros(2)
 for j in range(1,L):V[B+j]=A*np.sin(np.pi*m*j/L)
 S[0]=-V[B+1]/kap;S[1]=-V[B+L-1]/kap
 U=np.empty((3,N));P=np.empty((3,N));C=np.empty((3,2));D=np.empty((3,2))
 for j in range(3):
  ph=theta+(np.pi/2 if j else 0.)
  U[j]=V*np.cos(ph);P[j]=-w*V*np.sin(ph);C[j]=S*np.cos(ph);D[j]=-w*S*np.sin(ph)
 q=np.full(2,seed*np.cos(psi));qv=np.full(2,-Om*seed*np.sin(psi))
 gam=np.zeros(N)
 for j in range(B//2):gam[j]=gam[N-1-j]=.7*((B//2-j)/(B//2))**3
 dec=np.exp(-gam*dt/2);I0=w*(np.dot(V,V)+mu*np.dot(S,S));il=np.zeros(2);el=np.zeros(2);work=0.;err=0.;enerr=0.;deltaq=0.
 E0=np.empty(2)
 for j in range(2):E0[j]=energy(U[j],P[j],C[j],D[j],q[j],qv[j],stiff(kap,g,q[j],kind)[0],mu,Om,L,B)
 n=int(round(T/dt));out=np.zeros((n,3,4));a=B-4;b=B+L+3
 for i in range(n):
  for j in range(3):out[i,j,0]=U[j,a];out[i,j,1]=U[j,a+1];out[i,j,2]=U[j,b];out[i,j,3]=U[j,b+1]
  for sub in range(2):
   for j in range(2):il[j]+=np.dot(U[j+1]*P[0]-U[0]*P[j+1],1-dec);el[j]+=.5*np.dot(P[j]*P[j],1-dec*dec)
   for j in range(3):P[j]*=dec
   if sub==1:break
   for kick in range(2):
    k0,dk0=stiff(kap,g,q[0],kind);k1,dk1=stiff(kap,g,q[1],kind)
    r0=C[0]-np.array([U[0,B],U[0,B+L]]);r1=C[1]-np.array([U[1,B],U[1,B+L]])
    work+=dt/2*np.dot(k1-k0,r0*r1)
    for j in range(3):
     k=k1 if j==1 else k0;f,fs,r=wave(U[j],C[j],k,L,B)
     P[j]+=dt/2*f;D[j]+=dt/(2*mu)*fs
     if j<2:
      dk=dk0 if j==0 else dk1;qv[j]+=dt/2*(-Om*Om*q[j]-.5*np.dot(dk,r*r))
    if kick==0:U+=dt*P;C+=dt*D;q+=dt*qv
  if i%100==0 or i==n-1:
   deltaq=max(deltaq,abs(q[0]-q[1]))
   for j in range(2):
    I=np.dot(U[j+1],P[0])-np.dot(U[0],P[j+1])+mu*(np.dot(C[j+1],D[0])-np.dot(C[0],D[j+1]))
    err=max(err,abs(I+il[j]-I0-(work if j==0 else 0.))/I0)
    E=energy(U[j],P[j],C[j],D[j],q[j],qv[j],stiff(kap,g,q[j],kind)[0],mu,Om,L,B)
    enerr=max(enerr,abs(E+el[j]-E0[j])/E0[j])
 return out,I0,work/I0,err,enerr,deltaq,el/E0
def analyze(out,dt,I0):
 freq=-2*np.pi*np.fft.fftfreq(len(out),dt);pos=(freq>0)&(freq<2);neg=(freq<0)&(freq>-2)
 def J(z):
  F=np.fft.fft(z,axis=0);return (np.conj(F[:,2])*F[:,3]-np.conj(F[:,0])*F[:,1]).imag*dt/len(z)/I0
 x,y,z=out.transpose(1,0,2)
 j=J(x+1j*z);p=j[pos].sum();n=-j[neg].sum();rx=4*J(x)[pos].sum();ry=4*J(y)[pos].sum();rz=4*J(z)[pos].sum();cross=rx-p-n
 return np.array([p,n,rx,ry,rz,cross,rx+rz-2*(p+n),J(x+1j*y).sum()])
if __name__=='__main__':
 w=2*np.sin(3*np.pi/10);Om=2-w+.31*(2*w-2);rng=np.random.default_rng(891205);mu,g=rng.uniform(.6,.9,2)
 cases=[('base',5,3,.7,.8,Om,.01,0.,0.,.05,0),('carrier90',5,3,.7,.8,Om,.01,np.pi/2,0.,.05,0),('phase45',5,3,.7,.8,Om,.01,np.pi/4,np.pi/2,.05,0),('large0',5,3,.7,.8,Om,.5,0.,0.,.05,0),('large90',5,3,.7,.8,Om,.5,np.pi/2,0.,.05,0),('large45',5,3,.7,.8,Om,.5,np.pi/4,np.pi/2,.05,0),('large0fine',5,3,.7,.8,Om,.5,0.,0.,.025,0),('large90fine',5,3,.7,.8,Om,.5,np.pi/2,0.,.025,0),('random',7,4,mu,g,.81,.5,.37,.83,.05,0),('power',5,3,.7,.4,Om,.5,.37,.83,.05,1),('static',5,3,.7,0.,Om,.5,.37,.83,.05,0)]
 cases += [('basefine',5,3,.7,.8,Om,.01,0.,0.,dt,0) for dt in [.025,.0125]]
 for name,L,m,mu,g,Om,seed,theta,psi,dt,kind in cases:
  out,I0,W,err,ee,dq,loss=run(L,m,100,mu,g,Om,.5,seed,theta,psi,dt,6500,kind);r=analyze(out,dt,I0)
  print(name,'P N Rx Ry Rz C closure independentFlux',r,'W err energyerr dq loss',W,err,ee,dq,loss,flush=True)
  assert err<1e-7 and abs(r[6])<1e-8 and ee<.015
~~~

Manager handoff: compare two independently prepared carrier quadratures with equal bare action and separately measured total energy. Measure both q histories and the bilinear two-cut spectral action, not just individual power. The predicted mismatch is sourced by the measured stiffness difference times displacement products; independently reproduce a shared q history to restore the PG88 identity. Do not infer RH from either. Resume manager's mixed-mode open traction/free ringdown or a genuinely distinct independently generated geometry, not further routine phase sweeps. No substantial new fundamental law or falsification of broader RH-as-physics; no user notification. Previous evidence and schedules preserved.
