# PSI81 — exact outgoing conservative string realization of collective capture
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (conditional local theorem for a specified classical system); P1/G1 OPEN. Manager handoff. Read root AGENTS.md, state/log/protocol openings and continuity (91e1c96f/4fccb595/ca67d897/61459cfd), SPIRAL_INTERACTIONS.md 63cdcb79, board opening and latest M93 tail. Recovered exact PSI80 commit 4ee799afa56a10591dbf7c438dfb61fc34e4a7ce. Dedicated AGENTS.md returned 404; full historic transcripts, entire board and unrelated CI not recovered. No changes to prior files, gates, schedules or workflows.

## Replace postulated dissipation with an actual radiation continuum
Use normalized time, mass, length and energy. Two planar oscillators represented by complex coordinates Q_j (real and imaginary are independent real coordinates), mechanical x, elastic potential k(x-xb)^2/2, oscillator squared-frequency matrix F=omega^2 I+diag(c) tanh x, with omega^2>max |c_j|. Unit real bright vector n with both components nonzero, d=(-n2,n1), h=n^T diag(c)d, cb=d^T diag(c)d. Attach a pair of semi-infinite nondispersive strings to boundary Y=n^T Q (one string per real component), and a separate string to x. A string of tension S and density rho has c_s=sqrt(S/rho), impedance Z=S/c_s. Outgoing solution f(r,t)=y(t-r/c_s) yields exact traction S f_r(0,t)=-Z y'(t), flux Z|y'|^2. No incoming waves; choose compatible finite-energy initial outgoing histories, constant in the far past. Total energy of the oscillators, mechanics and strings is conserved by the reciprocal boundary forces; excess string energy equals integrated outgoing flux. This reduction is exact for infinite nondispersive strings, not a Markov approximation or artificially imposed energy-gradient dissipation. In dimensionless units let common and mechanical impedances be G, eta.

x''=-eta x'-k(x-xb)-Q* F'(x)Q/2,
Q''=-F(x)Q-G nn^T Q'.
E=(x'^2+k(x-xb)^2+|Q'|^2+Q*FQ)/2,
E'=-eta x'^2-G|n^T Q'|^2.
The strings have nonnegative Hamiltonian kinetic and elastic energy. Positive oscillator stiffness and k ensure bounded subsystem states. Constant n is deliberately selected, independent of x. Unlike PSI80 this does not reproduce its exact x-dependent individual couplings; the two individual strings in the comparison have no individual dark point at all. The crossing x=0 is prescribed, not generated arithmetically.

Exact circular periodic solution Q=A d exp(i omega t), x=0, A^2=2k xb/cb, with cb,xb positive. Both oscillators move but common boundary is stationary. Quotient by phase near A>0: z=exp(-i omega t)Q=exp(i theta)[(A+u)d+B n], z'=exp(i theta)(R d+W n); R,W,B complex. theta'=Im R/(A+u). Linearization in x,v,u,Br,Bi,Rr,Ri,Wr,Wi:
x'=v; v'=-eta v-k x-A(cb u+h Br); u'=Rr; Br'=Wr; Bi'=Wi;
Rr'=2 omega Ri-A cb x; Ri'=-2 omega Rr;
Wr'=2 omega Wi-A h x-G Wr+G omega Bi;
Wi'=-2 omega Wr-G Wi-G omega Br.
The zero eigenvector has x=-q u, q=A cb/k, B=i A h x/(G omega), R=i A cb x/(2 omega), W=v=0. Assume simple zero and other roots strictly left, and L=2omega^2-A cb q/2>0. These are open conditions. Equal-control exact certificate: omega=2,k=1,xb=3/10,eta=G=1,c=(1,3),n=(1,1)/sqrt(2), A^2=3/10. Scaling u,B,R,W by A gives rational matrix; characteristic polynomial is lambda times monic degree-8 polynomial with coefficients (1,3,36,83,711/2,5773/10,2854/5,296,296/5). Exact Hurwitz leading minors: 3,25,3037/5,709293/50,100638949/500,6828749803/1250,3109732474791/3125,920480812538136/15625. All positive. Computed with SymPy exact rational determinant. Thus the conditions are nonempty, not merely numerical assumptions.

Center manifold in quotient has above tangent, with stable transverse fibers. On it E=E0+A L u+O(u^2). IMPORTANT: kinetic contribution from Ri must be included; the potential's linear x term cancels mechanical force, but the kinetic term changes by omega A Ri. Common string power G|n^T Q'|^2=A^2 h^2 x^2/G+O(u^3), mechanical loss O(u^4). Hence u'=-D u^2+O(u^3), D=A h^2 q^2/(G L)>0 for h nonzero. On the positive side u~1/(Dt), x~-q/(Dt), radiation power ~A L/(D t^2), and theta=-(cb q/(2 omega D)) log t+O(1). This is a local open attracting-side result for the subsystem with outgoing boundary conditions; the full Hamiltonian field is not an attractor in its conserved-energy norm. Energy escapes spatially to infinity. No time reversal violation: reversed trajectories require incoming waves. Prediction on bounded rescaled times u0 t: u=u0/(1+D u0 t)+O(u0^2), theta=-cb q/(2 omega D) log(1+D u0 t)+O(u0) for near-center preparations. The finite-window result follows by stable foliation and smooth ODE dependence. An independent-output control replaces nn^T by I; then no circular two-population dark orbit is possible, since vanishing outgoing flux requires Q'=0.

## Executed certificate
Local container SciPy LSODA + Numba, 20 completed final runs (12 shared, four tighter tolerance, four independent), equal, golden, generic power and seeded random weights. All energy and numerical stability assertions in script passed; other comparisons are reported measurements, not asserted tests. Max relative energy accounting discrepancy 7.419e-10. Finest u=.02 normalized max amplitude path discrepancy .016241, phase discrepancy .003982, endpoint ratio error .028526; discrepancies decreased with preparation refinement. Max endpoint ratio change under 10x tighter tolerance <1.64e-6. Independent output remaining squared displacement ratios .007926--.007935 at t=5 (not asymptotic action estimates). Four D values .08881987419,.07801831615,.07789703249,.09020304417. Largest nonzero quotient eigenvalue real parts between -.002733 and -.002206 (finite difference, not interval proof except rational equal case). Initial derivation omitted the kinetic energy derivative and gave a persistent coefficient discrepancy; corrected analytically as above. Initial LSODA and BDF extended scans timed out; a Numba attempt failed on array abs, then fixed. Final scan used shorter horizon 1/(D u), 1001 samples and less extreme preparation. No prior acceptance threshold relaxed: exploratory comparisons reported as such. No CI, laboratory test or independent audit. No direct simulation of string spatial field: exact outgoing solution supplies its flux and permits reconstruction; finite/incoming/dispersive strings not covered.

Executed replay: OPENBLAS_NUM_THREADS=1 python psi81.py
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from numba import njit
rng=np.random.default_rng(811205); phi=(1+np.sqrt(5))/2
omega=2.; k=1.; xb=.3; eta=1.; G=1.; c=np.array([1.,3.]); profiles=[('equal',np.ones(2)),('golden',phi**np.arange(2)),('power',np.arange(1.,3.)**.7),('random',rng.uniform(.65,1.5,2))]
def setup(g,ind=False):
 n=np.sqrt(g)/np.sqrt(sum(g)); d=np.array([-n[1],n[0]]); cb=np.dot(c,d*d); h=np.dot(n,c*d); A=np.sqrt(2*k*xb/cb); q=A*cb/k; D=A*h*h*q*q/(G*(2*omega**2-A*cb*q/2))
 P=np.eye(2) if ind else np.outer(n,n)
 @njit
 def rhs(t,y):
  x,v,a,br,bi,rr,ri,wr,wi,Q,phase=y; B=br+1j*bi; R=rr+1j*ri; W=wr+1j*wi; z=a*d+B*n; zd=R*d+W*n; ph=R.imag/a if abs(a)>1e-12 else 0.; physical=zd+1j*omega*z; acc=-2j*omega*zd-c*np.tanh(x)*z-G*P.astype(np.complex128)@physical; ar=d.astype(np.complex128)@acc-1j*ph*R; aw=n.astype(np.complex128)@acc-1j*ph*W; bp=W-1j*ph*B
  return np.array([v,-eta*v-k*(x-xb)-.5*np.dot(c,np.abs(z)**2)/np.cosh(x)**2,R.real,bp.real,bp.imag,ar.real,ar.imag,aw.real,aw.imag,eta*v*v+G*np.vdot(physical,P.astype(np.complex128)@physical).real,ph])
 ystar=np.array([0.,0,A,0,0,0,0,0,0,0,0]); jac=np.column_stack([(rhs(0,ystar+np.eye(11)[j]*1e-6)-rhs(0,ystar-np.eye(11)[j]*1e-6))[:9]/2e-6 for j in range(9)]); eig=np.linalg.eigvals(jac)
 return n,d,cb,h,A,q,D,rhs,eig
def run(g,u,tol=2e-9,ind=False):
 n,d,cb,h,A,q,D,rhs,eig=setup(g,ind)
 if not ind:
  assert min(abs(eig))<1e-8 and max(eig[abs(eig)>1e-8].real)<-1e-4
 x=-q*u; B=1j*A*h*x/(G*omega); R=1j*A*cb*x/(2*omega); W=0j
 y0=[x,0,A+u,B.real,B.imag,R.real,R.imag,W.real,W.imag,0,0]
 tmax=1/(D*u) if not ind else 5.
 ts=np.linspace(0,tmax,1001); sol=solve_ivp(rhs,[0,tmax],y0,t_eval=ts,method='LSODA',rtol=tol,atol=tol*.01); assert sol.success
 x,v,a,br,bi,rr,ri,wr,wi,Q,phase=sol.y; z=d[:,None]*a+n[:,None]*(br+1j*bi); zd=d[:,None]*(rr+1j*ri)+n[:,None]*(wr+1j*wi); physical=zd+1j*omega*z
 E=.5*v*v+.5*k*(x-xb)**2+.5*np.sum(abs(physical)**2+(omega**2+c[:,None]*np.tanh(x))*np.abs(z)**2,axis=0); bal=max(abs(E+Q-E[0]))/E[0]; assert bal<1e-6
 if ind:return dict(balance=bal,remaining=np.sum(abs(z[:,-1])**2)/np.sum(abs(z[:,0])**2))
 U=a-A; exact=u/(1+D*u*ts); pp=-cb*q/(2*omega*D)*np.log(1+D*u*ts); err=max(abs(U-exact))/u; pherr=max(abs(phase-pp))/max(abs(pp)); print('maxeig',max(eig[abs(eig)>1e-8].real),flush=True)
 return dict(D=D,err=err,pherr=pherr,bal=bal,remaining=np.sum(abs(z[:,-1])**2)/A**2,end=U[-1]/exact[-1])
if __name__=='__main__':
 for name,g in profiles:
  for u in [.08,.04,.02]:
   z=run(g,u); print(name,u,z,flush=True)
  print('ref',name,run(g,.02,2e-10),flush=True)
  print('ind',name,run(g,.02,ind=True),flush=True)
~~~
Rational Hurwitz replay (also executed):
~~~python
import sympy as s
M=s.zeros(9)
M[0,1]=1;M[1,0]=-1;M[1,1]=-1;M[1,2]=-s.Rational(3,5);M[1,3]=-s.Rational(3,10);M[2,5]=1;M[3,7]=1;M[4,8]=1;M[5,0]=-2;M[5,6]=4;M[6,5]=-4;M[7,0]=-1;M[7,7]=-1;M[7,8]=4;M[7,4]=2;M[8,7]=-4;M[8,8]=-1;M[8,3]=-2
x=s.Symbol('x');p=M.charpoly(x).as_expr();print(s.factor(p));co=s.Poly(s.cancel(p/x),x).all_coeffs();n=len(co)-1;H=s.Matrix(n,n,lambda i,j:co[2*j-i+1] if 0<=2*j-i+1<=n else 0);print(co);print([H[:i,:i].det() for i in range(1,n+1)])
~~~

Physical discriminator: use independent calibrated impedances, oscillator squared-frequency slopes, spring and optical/mechanical amplitudes. Measure outgoing string displacement velocity, geometry and carrier-subtracted phase. The coefficient D changes if mechanical stiffness, bright impedance or population changes, and the phase coefficient is not universal. Equal/golden/power/random controls exhibit same scaling. This shows logarithmic chirp can arise from ordinary energy transport to infinity without a prescribed logarithmic clock, but does not generate a hierarchy of log frequencies, prime labels, zeta statistics or a critical arithmetic energy exponent. Not a notification-level new fundamental discovery. 

RESUME HERE: audit exact outgoing reduction, kinetic slope and Hurwitz certificate. Next concrete test: dispersion or multiple independent outgoing channels with frequency-dependent radiation vectors; require a genuine common null over the instantaneous spectrum, rather than prescribing crossing/constant n. Distinguish finite-band transient leakage from truly protected eigenstates. Then redirect toward independent multiscale branching if no arithmetic discriminator emerges.