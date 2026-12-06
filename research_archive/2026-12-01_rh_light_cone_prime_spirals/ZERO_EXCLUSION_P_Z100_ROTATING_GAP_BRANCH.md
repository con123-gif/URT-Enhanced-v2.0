# P-Z100 — fixed-charge nonlinear rotating branch cannot lock to the continuum edge at finite charge
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic variational theorem and local numerical certificate; P1/G1 OPEN. Manager audit requested. No notification milestone.

Continuity: root AGENTS, state/log/protocol/continuity openings, ZERO_EXCLUSION Z1 opening, BOARD opening and M102 tail and P-Z99 exact source (ce93637dce0f8e10150bef597372bbd06597cbc4) read. M102 assigns distinct protected degeneracy/continuum exchange; this follows P-Z99's stated rotating-state next step, without repeating parity or mobile-link tests. Prior global energy-charge ceiling accepted only within model. Unrelated Cathedral CI summary PASS 00:06:39Z run 47583760966 with all physical gates open. Full historical transcripts and auxiliary peer notes not exhaustively recovered. No edit to earlier files, board, protected workflows, gates, registry or schedules.

## Exact physical model and variational discriminator

Specialize P-Z99 to one planar resonator q (complex notation), real two-polarization field u on the whole line, w,m,beta,g,alpha>0, normalized coordinate x=log(r/r0), physical rate unit v0. H=(|p|²+w²|q|²)/2+alpha|q|⁴/4 + integral (|v|²+|u_x|²+m²|u|²)/2 dx + beta|u(0)-gq|²/2. J=Im(conj(q)p+integral conj(u)v dx). H,J conserved by the reciprocal equations derived in P-Z99. This is one independent port, not a claim about interacting multi-resonator equilibria. J has action units; Omega physically v0 times the normalized rate.

For 0<Omega<m, let k=sqrt(m²-Omega²), d=2k, c=beta*g/(beta+d). Complete squares in H-Omega J. The kinetic terms become |p-iOmega q|²/2 and integral |v-iOmega u|²/2; the remaining field plus contact quadratic is minimized at U_q(x)=c q exp(-k|x|). Indeed it solves (-partial_x²+k²)U+beta(U(0)-gq)delta=0. Splitting u=U_q+z eliminates all cross terms by this weak equation and leaves the exact residual (integral (|z_x|²+k²|z|²)+beta|z(0)|²)/2. The minimized field/contact cost is f(k)|q|²/2 with f(k)=g*c*d. Therefore the remaining radial potential is (w²-Omega²+f)|q|²/2+alpha|q|⁴/4.

If w<m, a unique linear bound rate Omega_0 in (0,m) satisfies Omega_0²=w²+f(sqrt(m²-Omega_0²)): the difference is strictly increasing, negative at zero and positive at m. For Omega in (Omega_0,m) define A²=(Omega²-w²-f)/alpha>0. Completing the quartic gives exact nonnegative identity
 H-Omega J+alpha A⁴/4 = |p-iOmega q|²/2 + integral |v-iOmega u|²/2 + [integral (|z_x|²+k²|z|²)+beta|z(0)|²]/2 + alpha(|q|²-A²)²/4.
Equality is attained by q=A exp(i(Omega t+theta)), u=c q exp(-k|x|), p=iOmega q, v=iOmega u. This is an exact autonomous finite-energy rotating solution, not an externally forced resonance. Its charge
 J(Omega)=Omega A²(1+c²/k)
is strictly increasing from zero to infinity because Omega,A²,c,1/k increase. Hence for every finite J>0 there is a unique rate in (Omega_0,m) and a unique constrained global minimizer modulo global phase. Energy H_min=Omega J-alpha A⁴/4. Fixed-Omega residual also gives orbital Lyapunov stability in the natural H¹ x L² field norm plus oscillator norm at each fixed subgap rate: each nonnegative residual controls its norm, radial residual controls ||q|-A| near A>0, choose phase of q to compare to the minimizing orbit and recover p,v,u by triangle inequalities. This is conditional on existence of energy/charge-conserving energy-space evolution; no PDE well-posedness theorem asserted. Constants are not uniform as k tends to zero. No attraction or damping follows from stability. By the variational envelope or differentiating the exact expression using J=alpha A² (d A²/d Omega)/2, H_min'(J)=Omega. The derivative identity follows from df/dOmega=-2 Omega c²/k.

At large charge A² -> Acrit²=(m²-w²)/alpha, c->g, J k -> m g² Acrit². Consequently
 (m-Omega) J² -> m g⁴ (m²-w²)²/(2 alpha²).
The edge is approached but never reached at finite charge, and the cloud extent 1/k diverges linearly with J. The frequency is neither arithmetic nor a fixed material-independent value. Also H_min-mJ -> -alpha Acrit⁴/4: the finite binding energy relative to freely carried charge remains even while the frequency approaches the edge. The exactly gap-locked ansatz with nonzero boundary amplitude would have a constant or linear spatial profile and infinite field norm; no finite-energy rotating bright state at Omega=m. This eliminates finite-charge exact gap locking for the lowest-energy rotating branch, not all possible nonlinear transient behavior or dark states in networks.

Analytic controls: alpha=0 yields a fixed linear bound rate with variable amplitude, no charge tuning. g=0 yields a bare resonator rate sqrt(w²+alpha A²), which can cross m because it is disconnected; the nonzero-g asymptotic is singular in that limit. For w>=m the unconstrained H>=m|J| follows from AM-GM and positive terms, and for nonzero J the infimum at fixed J is m|J| but not attained: q=0 and broad smooth wave profiles supported away from the port, v=i m u, with integral |u|²=|J|/m for positive J (opposite rotation for negative), make gradient cost vanish; equality would require zero gradient and nonzero L² norm, impossible, with alpha>0 also forcing q=0. No subgap nonzero minimizer in this case. Negative J follows by conjugation.

Discriminating experiment: calibrate gap m, bare w, quartic stiffness alpha, contact coupling beta,g independently, prepare near minimum-energy states at measured fixed total charge by rotating both oscillator and field (not oscillator alone), disconnect drive, measure frequency, spatial tail length, total charge and energy. Test J²(m-Omega) against coefficient above and J k against m g² Acrit² with flat, power-law and randomized bare-frequency preparations across independent devices and disconnected/harmonic controls. Large charge requires a proportionately long line; finite-size saturation can fake locking. A prediction for selected initial states, not a claim arbitrary initial states converge to these minima. No zeta amplitudes, RH or fitted coefficients enter.

## Executed local certificate
Container NumPy/SciPy. Model m=beta=1,g=.35,alpha=.3; independent single-device w values from flat, power-law and seed-100 uniform-random lists. Exclude w>=m for branch roots as per theorem. 50 continuum and 150 lattice branch evaluations (each via brentq on linear endpoint and charge equation), plus 8 continuum illustrative evaluations and 10 lattice branch evaluations used by dynamics. Exact infinite lattice decay eta=2 asinh(k dx/2)/dx; contact d=2 sinh(eta dx)/dx and squared norm dx coth(eta dx)=(1+(k dx)^2/2)/(k sqrt(1+(k dx/2)^2)). Same variational formula with lattice sums. Initial attempt used incorrect squared norm sqrt(1+(k dx/2)^2)/k; independent finite-chain charge/energy check failed at first propagation. Corrected algebra as above and reran entire script successfully without loosening assertions. Max high-charge (J=1000) relative asymptotic coefficient error .0024505751. Max continuum/lattice frequency differences at dx=.4,.2,.1 respectively .0002691233645,.0000679767742,.0000170383709 (near quadratic convergence). w=.6: at J=1,10,100,1000, Omega=.8650300923,.9995737771,.9999965163,.9999999658; k=.5017199811,.0291935649,.0026395750,.00026159194. w=.9 corresponding Omega=.9952249902,.9999685037,.9999996977,.9999999970. Distinct materials do not have identical finite-charge spectra.

Ten full finite-chain autonomous velocity-Verlet integrations at J=1, T=40 (three frequencies each unperturbed and radial velocity kick .02A, plus time-only and joint spatial/time refinements of w=.6). All final assertions passed. Maximum sampled relative energy drift 1.3368e-6 and charge drift 9.104e-15. Unperturbed maximum relative oscillator amplitude deviation 7.163e-5; perturbed maximum .010425. For w=.6 unperturbed deviation fell from 4.7383e-5 to 1.2004e-5 on halving time step at fixed dx; subsequent halving of dx gave 1.2003e-5. These measure finite-time numerical stability around prepared rotating states, not autonomous relaxation. Boundary truncation chosen by tail decay and travel time, no separate size convergence or rigorous numerical error bound. Analytic disconnected/harmonic/above-gap controls not integrated. Profiles tested across separate devices, not simultaneous interacting network. Investigator-selected Hamiltonian and parameters, no laboratory validation or claim of literature novelty.

## Exact replay (final successful local run)
~~~python
import numpy as np
from scipy.optimize import brentq
m=1.; beta=1.; g=.35; alpha=.3
rng=np.random.default_rng(100)
profiles={'flat':np.full(4,.6),'power':.6*np.sqrt(np.arange(1,5)), 'random':rng.uniform(.45,.95,4)}
def branch(w,L,dx=0.):
 def vals(k):
  O=np.sqrt(m*m-k*k); d=k*2 if dx==0 else 2*k*np.sqrt(1+(k*dx/2)**2)
  c=beta*g/(beta+d); A2=(O*O-w*w-g*c*d)/alpha
  norm=1/k if dx==0 else (1+(k*dx)**2/2)/(k*np.sqrt(1+(k*dx/2)**2))
  return O,A2,c,O*A2*(1+c*c*norm)
 k0=brentq(lambda k:vals(k)[1],0.00000000001,m,xtol=1e-15)
 k=brentq(lambda k:vals(k)[3]-L,1e-13,k0,xtol=1e-15)
 O,A2,c,L2=vals(k);assert abs(L2/L-1)<1e-7
 E=O*L-alpha*A2*A2/4
 return k,O,A2,c,E
rows=[]
for name,ws in profiles.items():
 for w in ws:
  if w>=m:continue
  for L in [.1,1,10,100,1000]:
   k,O,A2,c,E=branch(w,L); pred=m*(m*m-w*w)**2*g**4/(2*alpha**2)
   ratio=k*k/(m+O)*L*L/pred
   if L==1000:assert abs(ratio-1)<.035,(w,ratio)
   for dx in [.4,.2,.1]:
    kd,Od,Ad,cd,Ed=branch(w,L,dx);rows.append((name,w,L,dx,abs(Od-O),ratio))
print('roots',len(rows),'max high L ratio error',max(abs(r[-1]-1) for r in rows if r[2]==1000))
print('max frequency differences',[(d,max(r[4] for r in rows if r[3]==d)) for d in [.4,.2,.1]])
for w in [.6,.9]:
 for L in [1.,10.,100.,1000.]:
  k,O,A2,c,E=branch(w,L);print('branch',w,L,k,O,E/L)
def run(w,L,dx,dt,eps,T=40.):
 k,O,A2,c,E=branch(w,L,dx); A=np.sqrt(A2); eta=2*np.arcsinh(k*dx/2)/dx
 n=int(np.ceil(max(T+10,25/eta)/dx)); x=np.arange(-n,n+1)*dx
 u=c*A*np.exp(-eta*abs(x)).astype(complex);v=1j*O*u;q=complex(A);p=1j*O*q+eps*A
 u[[0,-1]]=0;v[[0,-1]]=0
 def force():
  b=beta*(u[n]-g*q); f=-m*m*u;f[1:-1]+=(u[2:]-2*u[1:-1]+u[:-2])/dx**2;f[n]-=b/dx;f[[0,-1]]=0
  return f,-(w*w+alpha*abs(q)**2)*q+g*b
 def obs():
  H=.5*(abs(p)**2+w*w*abs(q)**2)+alpha*abs(q)**4/4+.5*dx*np.sum(abs(v)**2+m*m*abs(u)**2)+.5/dx*np.sum(abs(np.diff(u))**2)+beta*abs(u[n]-g*q)**2/2
  J=(q.conjugate()*p).imag+dx*np.sum((u.conjugate()*v).imag)
  return H,J
 H0,J0=obs();assert abs(J0-L)<1e-7 and abs(H0-(E+.5*(eps*A)**2))<1e-7
 f,h=force();eh=ej=amp=omega=0.
 for i in range(round(T/dt)):
  v+=dt*f/2;p+=dt*h/2;u+=dt*v;q+=dt*p;f,h=force();v+=dt*f/2;p+=dt*h/2
  if i%10==0:
   H,J=obs();eh=max(eh,abs(H/H0-1));ej=max(ej,abs(J/J0-1));amp=max(amp,abs(abs(q)/A-1));omega=max(omega,abs((q.conjugate()*p).imag/abs(q)**2-O))
 assert eh<2e-4 and ej<1e-10 and amp<.1
 if eps==0:assert amp<.001 and omega<.001
 print('dyn',w,L,dx,dt,eps,eh,ej,amp,omega)
 return eh,ej,amp,omega
for w in [.6,.9,float(profiles['random'][0])]:
 for e in [0.,.02]:run(w,1.,.2,.025,e)
for dx,dt in [(.2,.0125),(.1,.0125)]:run(.6,1.,dx,dt,0.);run(.6,1.,dx,dt,.02)
~~~

RESUME: P1/G1 open. Next step: use same fixed-charge variational elimination for two resonators sharing a port. Determine whether phase cancellation permits compact dark rotating branches that cross the gap at finite charge and whether fixed-charge global minima prefer bright or dark states without imposed symmetry. Compare identical, detuned, random controls. Do not re-run single-device sweeps. No fundamental RH-related law or independent arithmetic frequency hierarchy established; no user notification. Manager audit requested.
