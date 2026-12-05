# P-G83 — Reciprocal stiffness feedback destroys or preserves a compact wave by force balance
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic statements and executed local certificate. P1/G1 OPEN. No notification warranted: no fundamental discovery or broad falsification.

Continuity: AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, summary 98cabdc1 (prior CI only), PRIME_GEOMETRY c633efb8, BOARD a53e602e tail M83 and exact PG82 commit 6f2403e6ad72a181837adcdc44857d5455d8e13f read. PG82 proved static homogeneous BIC necessity/sufficiency and detuning width, not autonomous matching. Recovered historical conversation summaries on 30 Nov–1 Dec optical resonators and geometric feedback, plus PG55 saddle and PG60 wave-elastic interface; these are not full transcripts or independent certificates. M83 matched layers concern fixed propagation, not mobile side stiffness. Peer critical-threshold contact lane is distinct from this prepared homogeneous compact-mode feedback experiment. No exhaustive auxiliary archive or literature novelty claim. No old gate, workflow or peer edit.

## Model and exact obstruction
Use PG82 unit mass and spring infinite chain, attachment sites 0,L, side masses mu_i, and an internal mechanical coordinate q with positive inertia M and elastic energy U(q). The side spring coefficient k_i(q)>0 is a smooth function of q, with equal bare side frequencies at q=0: k_i(0)=mu_i lambda, lambda=2-2 cos(m pi/L), 1<=m<L. The Hamiltonian is
H = sum_j [u_dot_j²+(u_(j+1)-u_j)²]/2 + sum_i [mu_i v_dot_i² + k_i(q)(v_i-u_i)²]/2 + M q_dot²/2 + U(q).
All units nondimensionalized by independent chain mass M0, spring K0, common displacement length and time sqrt(M0/K0); q measured in that same length unit. Translation of all u,v preserves their total momentum for localized finite data. q is an internal scalar, not a physical spacetime coordinate. Reciprocal equation M q_ddot=-U'(q)-sum_i k_i'(q)(v_i-u_i)²/2. No externally prescribed motion or arithmetic weights.

Let u_j=A sin(k j) cos(omega t) for 1<=j<L, zero elsewhere, omega=sqrt(lambda), k=m pi/L. End traction forces k_0(q)v_0=-u_1 and k_L(q)v_L=-u_(L-1). The side equation mu_i v_i''=-k_i(q)v_i then gives v_i=-u_adj/(mu_i lambda)+c_i+d_i t. For a bounded periodic compact state d_i=0; the zero crossings of u_adj force v_i=0 by strict positivity, hence c_i=0. It follows by continuity that k_i(q(t))=mu_i lambda for all times. If at least one spring law is injective this forces q constant. For q=0 with U'(0)=0, the mechanical force vanishes identically on this mode if and only if
S=sum_i k_i'(0) V_i²=0,
where V_i=-A sin(k j_adj)/k_i(0) is the side displacement amplitude. More generally for any fixed q, since cos² omega t is nonconstant, both U'(q)=0 and the analogous S=0 are required. If both stiffness slopes are strictly same-sign the condition is impossible. If opposite slopes satisfy the weighted balance it is an exact invariant finite-support motion despite mobile q. Example equal mu and k_i(q)=mu lambda exp(±g q). Opposite feedback does not select lambda; the tuned bare frequencies and compact profile are still prepared. No claim of attraction or nonlinear stability for this invariant set. This theorem covers single-frequency interior motions only, not all possible multi-frequency nonlinear compact states.

## Independent early-time radiation precursor
Start from the exact static PG82 compact profile at maximum displacement, q=0, all velocities zero, U'(0)=0. Then q''(0)=-S/(2M). For either attachment site i, u_i''(0)=0 and the fourth derivative is u_i''''(0)=k_i'(0) q''(0) V_i: the fixed-stiffness terms cancel by the harmonic eigenmode equations. At the adjacent exterior chain site e=i-1 or i+1 respectively, u_e''=u_e''''=0 initially and u_e^(6)(0)=u_i''''(0). For analytic laws and time-reversal-symmetric data,
u_e(t)= -k_i'(0) V_i S t^6/(1440 M)+O(t^8).
It scales as A³ at fixed mechanics, with exterior kinetic energy leading as A^6 t^10 (for a nonzero coefficient). Exact initial force cancellation is thus not enough to protect a state from reciprocal mechanical work. This is a local lattice response, not an exponential leakage rate or long-time ringdown theorem. Leading coefficient measured independently from spring slope, mode amplitude and inertia. Finite leads have exponentially small precursors rather than an exact sharp causal cone. No primes, zeta or fitted constants enter equations. Model law exp(gq), U=K q²/2 and initial tuned state are investigator-selected, not derived universally.

## Executed numerical certificate
Local OPENBLAS_NUM_THREADS=1 python /tmp/pg83.py, exit 0 after correcting a preliminary array-size error (duplicated two side masses in mass vector; no dynamics from failed launch). 12 independent parameter cases (fixed, square-root/quadratic mass controls and seeded random), each compared same-sign feedback vs uncoupled q, four balanced opposite-slope cases, and one case repeated at two tolerances: 30 final integrations including repeated example. Free ends 40 sites each side, t in [0,28]. Maximum normalized sampled conserved-energy discrepancy 1.8057193518217218e-9. Max relative errors of predicted adjacent exterior displacement coefficient at t=.08,.12,.18 respectively .00925557,.01162966,.02544829 (includes finite-time corrections and small early-displacement solver error). Same-sign maximum sampled exterior energy / initial energy across cases 7.986298015354347e-7 to .07749814299318838; frozen max 9.092724999820944e-30. Four opposite-slope controls max exterior 2.8090959576734964e-30 and max |q| 1.3488261218784314e-15. Example same-sign maximum .02678022299565754, tightened-tolerance .026780222995300886, difference 3.5665220776692763e-13. All programmed final assertions passed. Exterior energy excludes attachment-to-exterior boundary springs, so it is not total escaped energy to infinity. No rigorous truncation or error enclosure, no independent audit or laboratory test. No physical prime spectrum. Exact replay:

~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(831205)

def run(L,m,mu,A,g,M,K,kind,T=28,tols=1e-10):
 B=40; N=L+1+2*B; i=np.array([B,B+L]); k=np.pi*m/L; lam=2-2*np.cos(k); kap=mu*lam; gs=np.array([g,g if kind=='same' else -g if kind=='opposite' else 0.]) if kind!='frozen' else np.zeros(2)
 mass=np.r_[np.ones(N),mu,M]; y=np.zeros(N+3); y[B+1:B+L]=A*np.sin(k*np.arange(1,L)); y[N]=-y[B+1]/kap[0]; y[N+1]=-y[B+L-1]/kap[1]; v0=y[N:N+2].copy(); qdd=-np.dot(gs*kap,v0*v0)/(2*M); coeff=gs[0]*kap[0]*qdd*v0[0]/720
 def vals(z):
  u=z[:N];v=z[N:N+2];q=z[-1];r=v-u[i];s=kap*np.exp(gs*q);return u,r,s,q
 def rhs(t,Y):
  z,p=Y.reshape(2,-1);u,r,s,q=vals(z);f=np.zeros_like(z);d=np.diff(u);f[:N-1]+=d;f[1:N]-=d;f[i]+=s*r;f[N:N+2]=-s*r;f[-1]=-K*q-.5*np.dot(gs*s,r*r);return np.r_[p,f/mass]
 def energy(Y):
  z,p=Y.reshape(2,-1);u,r,s,q=vals(z);return .5*(np.dot(mass,p*p)+np.dot(np.diff(u),np.diff(u))+np.dot(s,r*r)+K*q*q)
 ts=np.unique(np.r_[0,.08,.12,.18,np.linspace(.25,T,220)]);sol=solve_ivp(rhs,[0,T],np.r_[y,np.zeros_like(y)],method='DOP853',rtol=tols,atol=tols*.001,t_eval=ts);assert sol.success
 e0=energy(sol.y[:,0]);err=max(abs(energy(x)/e0-1) for x in sol.y.T);u=sol.y[:N];p=sol.y[N+3:N+3+N];ext=np.r_[0:B,B+L+1:N];eb=.5*np.sum(p[ext]**2,axis=0)+.5*np.sum(np.diff(u[:B],axis=0)**2,axis=0)+.5*np.sum(np.diff(u[B+L+1:],axis=0)**2,axis=0);out=eb/e0
 rat=np.array([u[B-1,j]/(coeff*ts[j]**6) for j in [1,2,3]]) if abs(coeff)>0 else np.zeros(3)
 return err,max(out),max(abs(sol.y[N+2])),rat,out[-1],coeff

cases=[(L,m,np.array(mu),A,g,M,K) for L,m,mu,A,g,M,K in [(5,2,[.7,.7],.5,.8,1.2,1.),(6,2,[.5,.9],.6,.7,1.,.8),(8,3,[.8,1.3],.5,.6,.9,1.3)]]
for p in [.5,2]:
 for L in [5,9]:cases.append((L,L//2,np.array([.6,.8])*(L/7)**p,.5,.7,1.,1.))
for _ in range(5):
 L=int(rng.integers(4,11));cases.append((L,int(rng.integers(1,L)),rng.uniform(.5,1.4,2),rng.uniform(.3,.65),rng.uniform(.5,.9),rng.uniform(.8,1.4),rng.uniform(.7,1.4)))
err=0;rat=[];leaks=[];control=[]
for c in cases:
 a=run(*c,'same');b=run(*c,'frozen');err=max(err,a[0],b[0]);rat.append(a[3]);leaks.append(a[1]);control.append(b[1]);assert a[1]>1e-10 and b[1]<1e-18
 assert abs(a[3][0]-1)<.06,(c,a)
for L in [5,6,8,11]:
 c=(L,L//2,np.array([.7,.7]),.5,.8,1.2,1.)
 a=run(*c,'opposite');err=max(err,a[0]);assert a[1]<1e-18 and a[2]<1e-9,(c,a)
 print('opposite',L,a[:3])
c=cases[0];a=run(*c,'same');b=run(*c,'same',tols=1e-12);assert abs(a[1]-b[1])<1e-7
print('cases',len(cases),'max energy error',err,'early ratio max errors',np.max(abs(np.array(rat)-1),axis=0),'same peak exterior range',min(leaks),max(leaks),'max frozen exterior',max(control),'refinement',abs(a[1]-b[1]));print('example',a,b)
assert err<1e-7
~~~

## Physical discriminator and manager handoff
Calibrate both spring-force derivatives by changing static internal coordinate, calibrate inertia and free resonator frequencies independently. Prepare compact PG82 mode, release q at its unloaded minimum with no drive, measure q acceleration, endpoint and adjacent lead displacement, compare equal-sign slopes, weighted opposite signs and frozen q. Reverse common slope signs to reverse mechanical acceleration but not the product of slope and acceleration when both slopes reverse; vary A to test cubic precursor. Physical friction, extra modes and finite actuator response can invalidate model assumptions. No measurements yet. Audit compact single-frequency necessity, force-balance condition, precursor coefficient and conservation. Next: determine transverse stability of the balanced invariant motion using reciprocal variational equations (Floquet calculation with finite leads and outgoing boundary controls), not another static tuning or same-sign feedback scan. No universal logarithmic spectrum or RH law established, no notification. Previous research and schedules unchanged.
