# PSI80 — shared-output interference permits passive capture with split individual nulls
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (local conditional envelope theorem); P1/G1 OPEN. Manager handoff. Preflight root AGENTS.md, continuity 61459cfd, state/log/protocol openings 91e1c96f/4fccb595/ca67d897, BOARD.md and SPIRAL_INTERACTIONS.md 63cdcb79 read. Exact PSI79 patch at bfd2e4099adb716f26197070cc5f5c5d009527b8 independently recovered. PSI79 assumes independent distinguishable outputs, and expressly excludes common-channel interference. This extends the model, not contradicts that result. Dedicated AGENTS.md returned 404. Full historical transcripts, unrelated CI and complete board tail not recovered. No changes to previous research, gates, registry, workflows or schedules.

## Autonomous energy-passive model
Use dimensionless mechanics x'=v, v'=-eta v-k(x-xb)-a* H'(x) a and two complex amplitudes a'=-i H(x)a-C(x)^T C(x) H(x)a, with H=omega I+diag(c1,c2) arctan(x), C_j=sqrt(g_j)(x-delta d_j). All parameters real, k,eta,g_j,c_j>0, omega>pi max(c_j)/2, d1!=d2 and neither zero; delta>0. No input drive. Mechanical force is reciprocal Hamiltonian backreaction. The energy-gradient dissipator is an explicit model assumption, not the standard action-normalized Markov dissipator; it guarantees
E=v^2/2+k(x-xb)^2/2+a*H a,
E'=-eta v^2-2|C H a|^2.
A bath-energy variable Q'=-E' gives conservation of E+Q, global existence by positive compact energy sublevels. Physical units: x and time are divided by chosen length/time scales, E by a reference energy; coefficients must be calibrated to a device, not universal constants.

At x=0, both uncoupled radiative coefficients are nonzero, but H=omega I and destructive interference supports a collective dark vector d. Set b=norm(C(0)), n=C(0)^T/b, d=(-n2,n1), cbar=d^T diag(c)d, h=n^T diag(c)d, l=C'(0)^T, L=b h+omega l^T d, Gamma=omega b^2. Use xb>0, A=sqrt(k xb/cbar). The exact periodic solution is x=v=0, a=A d exp(-i omega t). Both modes carry nonzero energy. The zero of individual radiation need not be selected. The crossing of the two bare frequencies, however, was built into H, not discovered from arithmetic.

## Local one-sided capture theorem
In the rotating frame and modulo global phase write z=e^{i omega t}a=e^{i phase}[(A+u)d+B n], with u real, B complex. The smooth quotient is valid near A>0. At linear order u'=0,
phase'=-cbar x,
B'=-Gamma B-A(i h+b L)x,
v'=-eta v-kx-2A(cbar u+h Re B), x'=v.
Define ke=k-2A^2 h L/(omega b), q=2A cbar/ke. Assume the cubic (lambda+Gamma)(lambda^2+eta lambda+k)-2 A^2 h b L is Hurwitz; the remaining fast eigenvalue is -Gamma. In particular ke>0 follows. These are strict open parameter conditions, not fits. The simple center direction has x=-q u+O(u^2), v=O(u^2), B=-A(i h+b L)x/Gamma+O(u^2). A smooth local center manifold exists in the phase quotient, with stable transverse fibers. On it C H z (ignoring the common phase)=-i A h x/b+O(u^2). The real first-order term cancels exactly: omega b Re B+A L x=0. Since E along the center manifold is E0+2 omega A u+O(u^2) (mechanical and dispersive first x derivatives cancel at force balance), the exact energy law gives
u'=-D u^2+O(u^3), D=A h^2 q^2/(omega b^2)>0 if h!=0.
Thus sufficiently small positive u converges to zero and u~1/(Dt), x~-q/(Dt), P_rad=2|C H a|^2~2 omega A/(D t^2). Smooth stable foliation gives a local open set on this attracting side, not global or two-sided attraction. Carrier-subtracted phase'=cbar q u+O(u^2); integrating u=1/(Dt)+O(log(t)/t^2) yields phase=(cbar q/D) log t+O(1). For small prepared u0, the uniform bounded-rescaled-time prediction is u(t)=u0/(1+D u0 t)+O(u0^2), with phase change (cbar q/D)log(1+D u0 t)+O(u0) for t<=8/(D u0) on the center manifold or O(u0^2)-close preparations, using continuous dependence and stable decay. This is a logarithmic chirp of one collective mode, NOT an independently generated logarithmic frequency hierarchy.

Independent output comparator replaces C^T C by diag(C_j^2) and P_rad by 2 sum |C_j H_j a_j|^2. Both nonzero modes cannot survive in a stationary lossless state at distinct individual nulls. Common-channel cancellation evades PSI79's independent-channel hypothesis. Conversely, with both C_j nonzero, a lossless two-population relative equilibrium requires equal diagonal frequencies: the kernel of C H must contain an eigenvector with both components nonzero. For independently detuned bare frequencies omega_j, a crossing requires arctan(x_c)=(omega2-omega1)/(c1-c2), and force balance further requires x_c<xb for positive slopes; no two-mode capture of this equilibrium type if either fails. This last test is analytic, not numerically run. Actual physical continuum may induce reactive terms not present here. Related known common-channel BIC mechanism: https://www.nature.com/articles/s41377-022-00971-w (2022 optomechanical observation) and https://doi.org/10.1002/lpor.71426 (2026 bright-dark analysis); no literature priority claim for the nonlinear normal form.

## Executed certificate
Local container Python/SciPy LSODA: 20 simulations (12 shared-output scans, four tighter tolerance repeats, four independent-output controls). All assertions passed. At finest u0=.00025, equal/golden/power/random D respectively .0006640611304/.0004532883670/.0004515702859/.0005878268016. Max finest normalized uniform action-amplitude error .0001195980237, max final relative amplitude error .000158717605, max relative phase-path error .000165563906. Error decreases monotonically under refinement. Max energy balance discrepancy 1.450467834e-10 over all runs (relative). Independent outputs retained <1e-20 of initial norm squared at t=30 in these four numerical runs (not a rigorous tiny-amplitude error bound); shared output finest terminal norm squared / A^2 between 1.00008188 and 1.00008657, consistent with predicted nonzero limit. Tighter end-error discrepancy <3.82e-7. All cubic roots had real parts <-.92 across profiles. Script uses near-center prepared states, not a basin-volume estimate. No interval integration, laboratory test or independent audit. Golden ratio is only a control; the effect appears in all tested profiles. No primes, zeta amplitudes, RH or fitted constants entered.

Executed command: OPENBLAS_NUM_THREADS=1 python /tmp/psi80.py
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(801205)
phi=(1+np.sqrt(5))/2
k=3.; xb=.08; eta=2.; omega=3.; c=np.array([.35,.8]); delta=.65
profiles=[('equal',np.ones(2),np.array([-1.,1.])),('golden',phi**np.arange(2),np.array([-1.,1.])),('power',np.arange(1.,3.)**.7,np.array([-1.,1.])),('random',rng.uniform(.8,1.5,2),np.array([-rng.uniform(.8,1.2),rng.uniform(.8,1.2)]))]
def run(g,d,u0,tol=2e-10,ind=False):
 l=np.sqrt(g); b0=-delta*l*d; b=np.linalg.norm(b0); n=b0/b; dark=np.array([-n[1],n[0]]); cb=np.dot(c,dark**2); h=np.dot(n,c*dark); A=np.sqrt(k*xb/cb); L=b*h+omega*l@dark; Gamma=omega*b*b; ke=k-2*A*A*h*L/(omega*b); q=2*A*cb/ke; D=A*h*h*q*q/(omega*b*b)
 eig=np.roots([1,eta+Gamma,k+eta*Gamma,Gamma*ke]);assert max(eig.real)<0 and D>0
 def f(t,y):
  x,v,a,R,J,Q,phase=y; B=R+1j*J; z=a*dark+B*n; H=omega+c*np.arctan(x); C=l*(x-delta*d); F=-1j*(H-omega)*z
  if ind:
   F-=C*C*H*z; P=2*np.sum(abs(C*H*z)**2)
  else:
   out=C@(H*z); F-=C*out; P=2*abs(out)**2
  Fa=dark@F; FB=n@F; ph=Fa.imag/a
  BB=FB-1j*ph*B
  return [v,-eta*v-k*(x-xb)-np.sum(c*abs(z)**2)/(1+x*x),Fa.real,BB.real,BB.imag,eta*v*v+P,ph]
 x=-q*u0; B=-A*(1j*h+b*L)/Gamma*x
 tmax=8/(D*abs(u0)); y0=[x,0,A+u0,B.real,B.imag,0,0]
 if ind:tmax=30
 sol=solve_ivp(f,[0,tmax],y0,rtol=tol,atol=tol*.01,method='LSODA',dense_output=True)
 assert sol.success
 ts=np.linspace(0,tmax,1001);x,v,a,R,J,Q,phase=sol.sol(ts);z=dark[:,None]*a+n[:,None]*(R+1j*J); H=omega+c[:,None]*np.arctan(x);E=v*v/2+k*(x-xb)**2/2+np.sum(H*abs(z)**2,axis=0);bal=max(abs(E+Q-E[0]))/E[0];assert bal<2e-7
 if ind:return dict(balance=bal,remaining=float(np.sum(abs(z[:,-1])**2)/np.sum(abs(z[:,0])**2)))
 u=a-A; exact=u0/(1+D*u0*ts); err=max(abs(u-exact))/u0; enderr=abs(u[-1]/exact[-1]-1); phase_pred=cb*q/D*np.log(1+D*u0*ts); pherr=max(abs(phase-phase_pred))/max(abs(phase_pred))
 assert min(u)>0
 return dict(D=D,ke=ke,eig=max(eig.real),balance=bal,err=err,enderr=enderr,phaseerr=pherr,retained=float(np.sum(abs(z[:,-1])**2)/A**2),xend=x[-1],P_end=2*abs((l*(x[-1]-delta*d))@(H[:,-1]*z[:,-1]))**2)
rows=[]
for name,g,d in profiles:
 prev=None
 for u0 in [.004,.001,.00025]:
  z=run(g,d,u0);print(name,u0,z,flush=True);rows.append(z)
  if prev is not None: assert z['err']<prev
  prev=z['err']
 assert z['err']<.015 and z['enderr']<.02 and z['phaseerr']<.02
 ref=run(g,d,.00025,2e-12);print('ref',name,ref,flush=True);assert abs(ref['enderr']-z['enderr'])<.001
 ctrl=run(g,d,.004,ind=True);print('ind',name,ctrl,flush=True);assert ctrl['remaining']<.2
print('max balance main',max(z['balance'] for z in rows),'max finest',max(z['err'] for z in rows[2::3]))
~~~

Physical discriminator: start with two individually radiating modes at a tunable frequency crossing and a movable reciprocal elastic coordinate. Compare common coherent output to distinguishable output ports at identical initial actions. Independently measure slopes, stiffness, bath coupling and phase; predict D, inverse-time approach, inverse-square radiated power and coefficient of log phase, without fitting the exponent. Test whether the same behavior survives a microscopic conservative radiation bath rather than chosen energy-gradient Markov damping. A parameter-free arithmetic spectrum is still absent; this is a scoped mechanism, not a notification-level fundamental discovery or decisive broad RH falsification.

RESUME HERE: audit the quotient linearization and stable foliation. Next: replace the phenomenological energy-gradient dissipation with a reciprocal oscillator continuum or passive transmission line, include reactive dispersion required by causality, and check whether the one-sided capture and logarithmic chirp survive. Do not keep refining prescribed crossings as an arithmetic discovery.
