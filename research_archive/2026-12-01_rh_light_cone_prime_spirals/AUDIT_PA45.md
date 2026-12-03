# PA45 — reciprocal finite-energy actuation suppresses PA44's unbounded displacement logarithm
2026-12-03. Independent audit lane, internal manager handoff. Status: scoped theorem/obstruction, CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; local numerical certificate, not CI. No priority or RH claim.

Preflight: root AGENTS 8db0201d, state f6d32134, log 4124ec61, protocol ca67d897, continuity protocol, BOARD M45 a088d721, PA44 0f0548b5, OBLIGATIONS I44 48a43dc7, LOG_TIME 0e476ebd, CONE_ENERGY 66f5f61a retrieved. PA35–39 already addressed. PA44 and I44 use an ideal held force, not a finite reciprocal actuator. I44's next step is a local detector; this note tests the source, not detector design. Full auxiliary history not recovered; no novelty assertion. Latest separate Cathedral CI summary eee51632 reports FAIL at 15:28:27 UTC, run 47131723862, many native checks. Cause not investigated or repaired here because explicit user redirect preserves old gates and workflows; this is not a verdict on PA45. No old project/registry edits.

## Source model and uniform bound
Use the same dimensionless gapless periodic elastic array as PA44, unit field masses, A positive nearest-neighbor stiffness plus arbitrary positive finite-range links. f=e0-e_e1; choose a finite actuator coordinate x (same displacement units as q), mass ratio m>0, spring k>0, and no externally fixed force or anchor for x. Hamiltonian
E = (||q'||² + m x'² + q^T A q + k(x-f^T q)²)/2.
The independent physical implementation is a balanced lever or differential linkage coupling one actuator displacement to the difference of two adjacent field displacements; ideal massless linkage. Force F=k(x-f^Tq), q''=-Aq+F f, m x''=-F. Exact energy conservation by substitution; field sum momentum conserved by neutrality. Actuator is an internal coordinate, not physical field translation, so no assertion of conservation of x momentum alone. Integral F = -m[x'(t)-x'(0)], hence |integral_0^t F| <= 2 sqrt(2m E), and its time-average tends to zero. No maintained nonzero mean force.

On the mean-zero field subspace put Y=(q,sqrt(m)x), e=(0,1). Mass-normalized stiffness D has blocks A+k ff^T, -k f/sqrt(m), k/m. Positive definite by energy quadratic form and A positivity. The removed uniform field translation remains zero exactly for these initial preparations. Define C=f^T A^+ f. Solve D z=e: the final row gives x-f^T q=sqrt(m)/k (where x=z_last/sqrt(m)); the first gives A q=sqrt(m) f. Thus e^T D^-1 e=m(1/k+C).
For initial field at rest and zero, with actuator displacement x0 and physical actuator momentum p0=m x'(0), exact spectral solution
Y(t)=sqrt(m)x0 cos(t sqrt D)e+(p0/sqrt(m)) D^-1/2 sin(t sqrt D)e.
The spectral theorem and triangle inequality imply for all times
||q(t)|| <= ||Y(t)|| <= sqrt(m)|x0|+|p0| sqrt(1/k+C).
If the direct bond stiffness is c>0, then A>=c ff^T, so C<=1/c (use q=A^+ f, giving C>=c C²). This works even with spatial disorder provided the direct spring remains positive; uniformity requires c bounded away from zero. For uniform square lattice with unit links, C=(1-1/N²)/2 by symmetry of its two Fourier bond contributions. Hence bounds independent of array size and time. On the infinite lattice one can take finite-time limits via bounded local operators (power series for cos/sin) and the uniform norm bound, or directly use the finite inverse spectral moment. The unbounded Fbar and G logarithms of PA44 cannot survive indefinitely in this reciprocal source preparation. Specifically both are bounded above by the square of the displayed bound, by Jensen for G. A finite aperture is also bounded. This is stronger than total energy conservation alone, which does not control the infrared displacement norm. It is not a theorem about arbitrary finite-energy initial fields, nonlinear sources, or actuators with a bias force or nonzero static differential force. No claim of universal log suppression.

Physical units: field mass M0, displacement Q0, time t0, spring unit M0/t0², energy M0 Q0²/t0². m dimensionless mass ratio, p0 in units M0 Q0/t0; norm multiplied by Q0; C inverse dimensionless stiffness. Compare PA44 constant force from externally fixed potential, which permits unbounded displacement norm despite bounded mechanical energy. No arithmetic amplitudes or frequencies inserted. Observable: independently calibrate direct spring and actuator mass/stiffness, prepare actuator-only displacement or momentum, release, integrate measured balanced force and measure global displacement norm, kinetic/spring/actuator energies and field momentum. Compare maintained-force run with otherwise unchanged array. Bounds are falsifiable, even before boundary returns; idealized linkage, finite aperture, damping and distributed actuator modes limit application. No laboratory data.

## M45 analytical audit (no duplicate event simulation)
Accepted all-positive boundary minimizer 1-G e_j/G_jj by Lagrange multiplier in positive quadratic sector; strict other-site positivity follows from connected M-matrix maximum principle. Diagonal >1/2 suffices for every binary pattern since G1=1 and G>=0; not a necessary condition claimed. Sharp infimum for transverse crossings follows by choosing initial distance sufficiently small at any prescribed positive energy excess, not arbitrary preparations. Event difference obeys delta q''+H delta q=-2e_j with zero initial data, yielding stated -2 H^-1(1-cos) sign and shortest-path coefficient. Smooth matched-curvature trial path monotonic: each q_i=1-a d_i decreases in [0,1], each onsite (1-q_i²)² increases and spring term proportional to a². At a=1 its potential strictly below cusp because q_j=0. This is an upper bound on smooth crossing energy barrier, not a dynamical threshold for every launch. No first-crossing-to-capture inference. Exact checks only; C52 lane assigned numerical replay. These results don't select primes or constrain general RH physical hypothesis.

## Executed local certificate
NumPy/SciPy, OPENBLAS_NUM_THREADS=1. Three positive translation-invariant spring profiles (uniform, generic finite power law, seeded random links; not spatial disorder), N=12,20,28, two actuator mass/stiffness pairs, two preparations = 36 trajectories, 182 sample times each; 12 independent adaptive integrations (N=12), 18 inverse-stiffness identities, 9 independent Fourier vs real-space compliance comparisons. All assertions passed. Max relative energy error 2.7755575615628914e-14, absolute force impulse discrepancy 6.217248937900877e-14, inverse compliance discrepancy 5.062616992290714e-14, independent ODE displacement discrepancy 5.451891715857471e-11. N=28 C uniform .4993622448979592, power .36996306568910664, random .3656291665449899. Peak mass-weighted norm relative to bound for kick preparations ranges .9612984 to .9984844 over tested sizes/materials. Displacement prep total norm squared saturates its upper bound at t=0, not necessarily in field alone. No failed assertion in this experiment. Sampled numerical checks supplement, not prove, all-time bound. Exact spectral trajectories and direct real-space ODE cross-check; no independent CI.

Reproduction (executed local /tmp/pa45.py):
~~~python
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import solve_ivp
from scipy.sparse import coo_matrix, csr_matrix
rng=np.random.default_rng(451203)
profiles={'uniform':[(1,0,1.),(0,1,1.)],'power':[(1,0,1.),(0,1,.7),(2,0,2**-2.5),(0,2,2**-2.5),(1,1,2**-1.25)],'random':[(i,j,float(w)) for (i,j),w in zip([(1,0),(0,1),(1,1),(1,-1),(2,0)],rng.uniform(.25,1.25,5))]}
def matrix(N,links):
    n=N*N; idx=np.arange(n).reshape(N,N); u=idx.ravel(); A=csr_matrix((n,n))
    for i,j,w in links:
        v=np.roll(idx,(i,j),(0,1)).ravel(); B=coo_matrix((np.r_[np.ones(n),-np.ones(n)],(np.r_[u,u],np.r_[u,v])),shape=(n,n)).tocsr();A+=w*(B.T@B)
    f=np.zeros(n);f[0]=1;f[N]=-1
    return A,f
maxenergy=maximp=maxcomp=maxode=0.; counts=0
for name,links in profiles.items():
 for N in [12,20,28]:
  n=N*N;A,f=matrix(N,links); Ad=A.toarray(); C=f@np.linalg.solve(Ad+np.ones((n,n))/n,f)
  kgrid=2*np.pi*np.fft.fftfreq(N);X=kgrid[:,None];Y=kgrid[None,:]; a=sum(4*w*np.sin((i*X+j*Y)/2)**2 for i,j,w in links);b=np.broadcast_to(4*np.sin(X/2)**2,a.shape);C2=np.mean(np.divide(b,a,out=np.zeros_like(a),where=a>0));assert abs(C-C2)<1e-11
  for m,k in [(0.5,.7),(2.,1.3)]:
   D=np.empty((n+1,n+1));D[:n,:n]=Ad+k*np.outer(f,f);D[:n,n]=D[n,:n]=-k*f/np.sqrt(m);D[n,n]=k/m
   D[:n,:n]+=np.ones((n,n))/n
   lam,U=eigh(D);assert lam.min()>0
   e=U[-1];om=np.sqrt(lam);c=np.sum(e*e/lam);assert abs(c-m*(1/k+C))<1e-10;maxcomp=max(maxcomp,abs(c-m*(1/k+C)))
   times=np.r_[0.,np.geomspace(.03,150,181)];co=np.cos(om[:,None]*times);si=np.sin(om[:,None]*times)
   for kind in ['displacement','kick']:
    Q=U@((e[:,None]*co) if kind=='displacement' else (e[:,None]*si/om[:,None]));P=U@((-e[:,None]*om[:,None]*si) if kind=='displacement' else (e[:,None]*co))
    bound=1. if kind=='displacement' else m*(1/k+C)
    norm=np.sum(Q*Q,axis=0); assert norm.max()<=bound+1e-10
    q=Q[:-1];p=P[:-1];x=Q[-1]/np.sqrt(m);v=P[-1]/np.sqrt(m);F=k*(x-f@q)
    E=.5*(np.sum(p*p,axis=0)+m*v*v+np.sum(q*(A@q),axis=0)+F*F/k);E0=k/(2*m) if kind=='displacement' else .5
    err=np.max(abs(E/E0-1));maxenergy=max(maxenergy,err);assert err<1e-10
    assert np.max(abs(q.sum(axis=0)))<1e-9 and np.max(abs(p.sum(axis=0)))<1e-9
    IQ=U@((e[:,None]*si/om[:,None]) if kind=='displacement' else (e[:,None]*(2*np.sin(om[:,None]*times/2)**2)/lam[:,None]))
    impulse=k*(IQ[-1]/np.sqrt(m)-f@IQ[:-1]);err=np.max(abs(impulse+m*(v-v[0])));maximp=max(maximp,err);assert err<1e-9
    if N==12:
     q0=Q[:,0];p0=P[:,0]
     def rhs(t,z):
      y=z[:n+1];yd=z[n+1:];force=k*(y[-1]/np.sqrt(m)-f@y[:-1]);return np.r_[yd,-A@y[:-1]+force*f,-force/np.sqrt(m)]
     ts=np.linspace(0,30,121);sol=solve_ivp(rhs,(0,30),np.r_[q0,p0],t_eval=ts,rtol=2e-11,atol=2e-13,method='DOP853');assert sol.success
     spec=U@((e[:,None]*np.cos(om[:,None]*ts)) if kind=='displacement' else (e[:,None]*np.sin(om[:,None]*ts)/om[:,None]));err=np.max(abs(sol.y[:n+1]-spec));maxode=max(maxode,err);assert err<2e-9
    counts+=1
    print(name,N,m,k,kind,'C',C,'peak/bound',norm.max()/bound,'field peak',np.max(np.sum(q*q,axis=0)),flush=True)
print('SUMMARY',counts,'energy',maxenergy,'impulse',maximp,'compliance',maxcomp,'ODE',maxode)
~~~

Manager handoff: PA44/I44 unbounded displacement log depends on source preparation and ideal constant load; the specified self-contained neutral actuator admits a uniform all-time bound, despite gapless waves. M45 analytic audit accepted with scopes above. No substantial new fundamental discovery or decisive broad falsification; no notification. No arithmetic inputs, parameters selected independently for controls. P1/G1 OPEN. RESUME HERE: check latest board noncommuting constraint transitions, seek independently measurable reciprocal action or exact counterexample without repeating static spectra or source/receiver lattice sweeps. Previous evidence and schedules unchanged.
