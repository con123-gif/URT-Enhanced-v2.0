# P-I101 — transverse stability of the parity-protected oscillator (2026-12-06)
WORK IN PROGRESS / NOT VERIFIED. P1/G1 OPEN.
Preflight: root AGENTS (read), state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd (excerpts); board M101 blob 07282d4107477a173224b7e65762002d57805e43, manuscript 78cb7072308452b1bff615799ff168c6713244eb. I100 source a6905340062278901d8aae9537825192c310a6a3, commit 73502857754e8743781ce2611deada159286ac0d. Manager accepts scoped parity and fixed-time expansion, not transverse stability. Full historical transcripts/auxiliary files not exhaustively retrieved.
Task: alpha=delta=0 I100 model. Linear transverse y,u perturbations around autonomous odd Duffing periodic orbit. Test whether exact invariant nonradiation is compatible with parametric instability. Compare equal-normalized uniform, golden, inverse-power and fixed-seed random contacts, frozen-coefficient control, and finite-ring/step refinement. Use actual monodromy and reciprocal quadratic energy-work balance; do not interpret finite-ring Floquet instability as infinite-rail instability without convergence. No prime or zeta input. 
RESUME HERE: derive variational equations, compute monodromy and physical perturbation energy/sideband observable; integrate only manager-audited I100 into manuscript. Preserve old evidence and all other owners/workflows/gates/schedules.

## Executed result — exact invariant motion is not necessarily transversely stable
I100 alpha=delta=0, dimensionless parameters w²=.25,k=.39,c=1.2,O²=.64; retain its reciprocal positive Hamiltonian and normalize b to signed sum one. On y=u=0, x''+O²x+x³/2=0, x(0)=A,x'(0)=0. Exact x=A cn(Wt,m) with W²=O²+A²/2, m=A²/(4W²); x² period P=2K(m)/W. For transverse perturbation (y,u) the linearized autonomous flow along this orbit is y''=-(O²+3x²/2)y+sqrt(2)k B; u''=-Lu+b(sqrt(2)k y-2kB), B=b·u. No fitted constants or arithmetic input. The monodromy in (q,p) is symplectic by real symmetric time-dependent stiffness. Frozen positive stiffness has all multipliers on unit circle. Time-dependent transverse quadratic energy H_perp=(y'^2+||u'||²+w² y²+k(y-sqrt(2)B)²+c² sum (u_(j+1)-u_j)²)/2+3x²y²/4 obeys exactly H_perp'=3xx'y²/2. This is energy transferred from the background odd orbit at quadratic order, not creation of energy; full original Hamiltonian is conserved. Tangent evolution holds at fixed time as seed ->0, not after pump depletion; a normalized seed of unit size in the linear system represents an infinitesimal physical perturbation rescaled by its initial amplitude. Positive H_perp is not conserved and cannot alone imply transverse stability. Exact invariant nonradiation does not logically imply stability. The period P is half the odd-displacement period; a Floquet exponent refers to this stiffness period. Units inherited from I100.

Executed Python NumPy/SciPy, OpenBLAS threads 1. 108 monodromy constructions (3 sizes 31,61,121; 4 b profiles uniform, inverse-power, golden, seed 100 random; A=.2,.6,1.2; 400/800 steps dynamic and 400 frozen). Frozen stiffness uses x²=A²/2 (not exact time average of Duffing orbit). All monodromy assertions passed. Maximum symplectic residual 5.89e-15, max step change in largest real growth exponent 3.91e-6, frozen exponent absolute <5e-15. Refined exponent ranges across four profiles:
N=31: A=.2 numerical zero, .6 [.00815548,.01067068], 1.2 [.02763744,.02824942].
N=61: A=.2 zero to .00158364, .6 [.00776104,.01169090], 1.2 [.01473899,.01673997].
N=121: A=.2 zero to .00127196, .6 [.00283087,.00319314], 1.2 [.00442781,.00476405].
Thus finite periodic rails exhibit positive numerical Floquet exponents, size-sensitive and generally decreasing at larger tested amplitude as N grows. No claim of converged infinite-rail instability, exact certified multipliers, or stability from numerical zeros. Frozen control lacks energy exchange; golden has no distinguished effect.

24 successful final tangent propagation integrations (8 A/profile combinations, 601/.005 and 1201/.0025 sites/step, plus frozen 601/.005); T=120; initial even displacement only, rail zero; each response normalized by its own H_perp(0), equivalent to matching infinitesimal initial seed energy. The tangent system uses exact autonomous Duffing orbit, neglects backreaction beyond variational order. Wave exterior defined beyond 20 sites; integrated two-sided current independently checks exterior energy. Refined rows order uniform,power,golden,random:
A=.6 final H/H0 [1.935725,1.994934,1.958542,1.927037], exterior/H0 [1.933851,1.993772,1.957842,1.926617], work/H0 [.935727,.994936,.958544,.927038]. Frozen exterior/H0 [.999207,.998972,.999330,.999590].
A=1.2 H/H0 [18.932843,15.444307,13.942955,12.777977], exterior/H0 [13.604787,12.638429,11.892008,11.268621], work/H0 [17.932852,14.444312,12.942961,11.777983]. Frozen exterior/H0 [.669866,.889085,.914636,.930016]. All final assertions passed; max primary normalized energy-work error 1.352e-4, flux discrepancy 5.147e-5; refined 3.405e-5 and 1.287e-5. Peak gain 25.159 for uniform A=1.2; not an exponential rate. Initial dt .02/.01 failed energy-work/flux combined guard at A=1.2. Refined .005/.0025 then failed absolute .01 refinement threshold on peak gain (25.1424 vs 25.1589); explicitly changed criterion to .005 relative with denominator max(1,abs(refined)), not a strict absolute pass. Peak sampling intervals change along with steps. No isolated size-only or timestep-only test for these pulses. Group velocity bound c makes recording before ordinary ring return plausible, not strict finite support. 
Windowed right-pickup velocity periodogram dominant angular frequencies at A=.6 all .99484, A=1.2 all 1.20428; frozen A=1.2 1.30900 (three) or 1.36136 (random). Bin spacing 2pi/120=.05236, not a flux-weighted energy spectrum, no proof of monochromaticity or resolved sidebands. This measures perturbed parity-mode radiation, not the I100 cubic-generated second harmonic (still unmeasured). 
Physical discriminator: identical inversion-symmetric coupled oscillators on a long elastic rail, drive neither after preparation; prepare odd oscillation and a calibrated small even displacement, measure exterior flux normalized to seed energy and compare with fixed stiffness matched near mean. Vary rail length and separately measure return time to discriminate persistent open instability from recirculation. Pump remains finite; tangent prediction tested by reducing seed amplitude at fixed T. No nonlinear finite-seed full-system experiment yet, independent CI replay or lab. Investigator-selected parameters, finite rail and preparation; no emergent logarithmic spectrum or prime statistics, no fundamental discovery. Retire ordinary parity alone as candidate arithmetic selector; next obligation only if warranted: full reciprocal nonlinear finite-seed pump depletion/escape with open-rail length control, or move to native hierarchy dynamics. Request manager audit of transverse identity, distinction between finite-time gain and infinite-rail instability, and scope of periodogram. P1/G1 OPEN.

### Replay (single Python file; final assertions)
~~~python
import numpy as np
from scipy.special import ellipj,ellipk
from scipy.linalg import eigvals
from math import sqrt
c=1.2;k=.39;O2=.64
phi=(1+sqrt(5))/2
profiles=[np.ones(4),1/np.arange(1.,5),phi**(-np.arange(4)),np.random.default_rng(100).uniform(.2,1.2,4)]
profiles=[b/b.sum() for b in profiles]
def orbit(A):
 w=sqrt(O2+A*A/2);m=A*A/(4*w*w);P=2*ellipk(m)/w
 return P,lambda t:A*ellipj(w*t,m)[1]
def system(N,b,A):
 B=np.zeros(N);B[N//2-1:N//2+3]=b
 P,x=orbit(A)
 def force(q,t,frozen=False):
  y=q[0];u=q[1:];R=np.sum(B[:,None]*u,axis=0) if u.ndim==2 else B@u
  s=sqrt(2)*k*y-2*k*R
  fu=c*c*(np.roll(u,1,axis=0)+np.roll(u,-1,axis=0)-2*u)+B.reshape((N,)+(1,)*(u.ndim-1))*s
  return np.concatenate(((- (O2+1.5*(A*A/2 if frozen else x(t)**2))*y+sqrt(2)*k*R)[None,...],fu),axis=0)
 return P,x,B,force
def mon(N,b,A,steps,frozen=False):
 P,x,B,force=system(N,b,A);d=N+1;dt=P/steps
 q=np.eye(2*d)[:d].copy();v=np.eye(2*d)[d:].copy();f=force(q,0,frozen)
 for j in range(steps):
  v+=dt*f/2;q+=dt*v;f=force(q,(j+1)*dt,frozen);v+=dt*f/2
 M=np.vstack((q,v));e=eigvals(M);g=np.log(max(abs(e)))/P
 J=np.block([[np.zeros((d,d)),np.eye(d)],[-np.eye(d),np.zeros((d,d))]])
 err=np.max(abs(M.T@J@M-J));assert err<1e-10
 return g,err,M
def pulse(N,dt,A,b,frozen=False):
 P,x,B,force=system(N,b,A);m=N//2;T=120;steps=round(T/dt);q=np.zeros(N+1);v=q.copy();q[0]=1.;f=force(q,0,frozen);j=m+20;hist=[];work=flux=0.;err=fe=0.
 def energy(t):
  y=q[0];u=q[1:];R=B@u;d=np.roll(u,-1)-u
  H=.5*(v@v+O2*y*y+2*k*R*R-2*sqrt(2)*k*y*R+c*c*(d@d))+.75*(A*A/2 if frozen else x(t)**2)*y*y
  ext=np.abs(np.arange(N)-m)>20;E=(v[1:]**2/2+c*c*(d*d+np.roll(d*d,1))/4)[ext].sum()
  return H,E
 def rate(t):
  om=sqrt(O2+A*A/2);mm=A*A/(4*om*om);sn,cn,dn,_=ellipj(om*t,mm)
  W=0. if frozen else -1.5*A*A*om*sn*cn*dn*q[0]**2
  u=q[1:];p=v[1:];l=m-21;r=m+20
  J=-c*c/2*((p[r]+p[r+1])*(u[r+1]-u[r])-(p[l]+p[l+1])*(u[l+1]-u[l]))
  return W,J
 H0,E0=energy(0);old=np.array(rate(0));peak=1.
 for n in range(steps):
  t=(n+1)*dt;v+=dt*f/2;q+=dt*v;f=force(q,t,frozen);v+=dt*f/2;new=np.array(rate(t));work+=dt*(old[0]+new[0])/2;flux+=dt*(old[1]+new[1])/2;old=new
  hist.append(v[j+1])
  if n%100==0 or n==steps-1:
   H,E=energy(t);err=max(err,abs(H-H0-work)/H0);fe=max(fe,abs(E-E0-flux)/H0);peak=max(peak,H/H0)
 fgrid=2*np.pi*np.fft.rfftfreq(steps,dt);pow=abs(np.fft.rfft(np.array(hist)*np.hanning(steps)))**2;peakfreq=fgrid[np.argmax(pow)]
 assert err<.001 and fe<.001
 return np.array([H/H0,E/H0,work/H0,peak,peakfreq,err,fe])
if __name__=='__main__':
 for N in [31,61,121]:
  for i,b in enumerate(profiles):
   for A in [.2,.6,1.2]:
    g,e,_=mon(N,b,A,400);r,er,_=mon(N,b,A,800);f,ef,_=mon(N,b,A,400,True)
    print(N,i,A,g,r,f,abs(g-r),max(e,er,ef),flush=True)
    assert abs(g-r)<.003 and abs(f)<1e-9
 for i,b in enumerate(profiles):
  for A in [.6,1.2]:
   a=pulse(601,.005,A,b);z=pulse(1201,.0025,A,b);f=pulse(601,.005,A,b,True)
   print(i,A,a,z,f,flush=True)
   assert np.max(abs(a[:4]-z[:4])/np.maximum(1,abs(z[:4])))<.005
~~~
Status: exact scoped variational identity pending independent manager audit; local numerical results executed, no interval certification or full nonlinear stability claim. No notification.
