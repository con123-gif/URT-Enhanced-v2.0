# P-G88 — Signed action and conjugate interference in autonomous compact-wave ringdown
2026-12-05. CLOSED INTERNALLY for the scoped bilinear identity and finite numerical diagnostic; PHYSICAL IDENTIFICATION PENDING. Manager handoff, not a fundamental discovery or RH result. No routine notification.

Continuity: AGENTS.md, RESEARCH_STATE 91e1c96f, log 4fccb595, research/continuity protocols, PRIME_GEOMETRY c633efb8, BOARD c09c9d52 (M88 tail), exact PG85 598ed95034c9b1109de8ea50e2f957b76b803c76, PG86 90ebc3cfdda237a77072e2aac3b15c563f4ea1ee, PG87 52e43ba418e45d62d215a40ffc9c8ee9137bbb1f checked. Recovered historical conversation excerpts dated Nov 25–Dec 1: prime-power delays, unsigned cone geometry, relative spiral phases and signed-interference obstruction; no demonstrated autonomous arithmetic wave spectrum. Full transcripts, exhaustive literature/archive review and current CI verdict not recovered. Dedicated lane only; no old gate, workflow, registry, queue or peer edits.

## Result
Keep the PG85 autonomous reciprocal system unchanged. The actual real wave x and mechanical q evolve under the same equations as PG85. Along that actual q history evolve a second real solution y of the *linear wave subsystem*, using the instantaneous stiffness of x, but without allowing y to feed back on q. In particular y is a diagnostic companion, not a second independent autonomous solution or full tangent perturbation. For the wave plus attachment mass vector let Z=x+i y. Initially x=A V (compact mode), x'=y=0, y'=-w x. With M the constant mass matrix, K(q) real symmetric, and diagonal exterior damping Gamma (mass-normalized on the unit lattice masses), Z'' obeys M Z''+M Gamma Z'+K(q)Z=0. Then I=-Im(Z* M Z')=y^T M x'-x^T M y', I(0)=w A^2 V^T M V. Its derivative is -sum gamma_j I_j with I_j=-Im(conj(Z_j)m_j Z'_j). No assumption on q periodicity, amplitude, or slowness. The local bond current to the right is Im(conj(Z_j) Z_(j+1)) for a unit spring. Sum over exterior cuts to get integrated signed current = exterior stored signed action change + damping sink. Both signs are allowed. Units after restoring mass/time/length scales: I has action units; current has action/time.

This same I is exactly conserved by each common stiffness kick and common drift of split Verlet (real symmetric stiffness, constant masses), even with different q at the two kicks; each damping half-step scales the affected I_j by exp(-gamma_j dt/2). Thus the ledger below is a structural discrete identity, NOT an independent accuracy check for the underlying energy dynamics. Damping sink is signed, not necessarily monotonic. The original real wave has identically zero self-Wronskian. This auxiliary invariant does not imply a positive action conservation law for the full nonlinear mechanical system.

## New discriminator: real outgoing action contains conjugate interference
Take the unnormalized DFT of both complex displacement traces at each of two cuts. Physical frequency omega = -2 pi fftfreq (positive-frequency time dependence exp(-i omega t)). Define J(F)=Im(conj(F_Rleft) F_Rright - conj(F_Lleft) F_Lright) dt/N / I(0), where left/right refer to the two ordered adjacent lattice sites at each cut. The sum over all bins equals the sampled rectangle time integral by Parseval. Positive-frequency signed current P=sum J(F) over 0<omega<2, negative-frequency signed magnitude Nminus=-sum J(F) over -2<omega<0. These are net band currents, not assumed positive bin by bin. Finite traces, near fields and reflections can give mixed signs. In the propagating monochromatic limit physical energy flux is frequency times physical action flux.

For the real trace x=Re Z its positive-frequency transform is X(omega)=[F(omega)+conj(F(-omega))]/2. Consequently the real-wave positive-band action proxy normalized by its initial bare action I(0)/2 is R=4 sum J(X), with exact algebraic decomposition R=P+Nminus+C, where C is the cross term of F(omega) with conj(F(-omega)) on both cuts. This proxy coincides with physical strain/velocity energy flux divided by frequency for a periodic Fourier derivative, and with outgoing physical monochromatic action in the infinite-record limit; the actual finite-record velocity proxy of PG86 is not identical (sampling, endpoint and discrete integrator differences). No assertion that the auxiliary Z is a directly observed complex field. Measuring both real displacement quadratures and relative phases is essential; an intensity-only test cannot recover C.

## Executed test
Local container Python/NumPy/Numba, OPENBLAS_NUM_THREADS=1, /tmp/pg88.py, exit 0. Seven autonomous ringdowns with companion quadrature; repeated after adding real-action diagnostic (14 total integrations). Same baseline parameters as PG85 and exact stiffness derivative; no fitted drive or arithmetic amplitudes. Columns: case | total signed cut flux/I0 | P | Nminus | R | C:
base | 1.00000000 | 1.01109730 | .0110972983 | .999203547 | -.0229910467
fine dt/2 | 1.00000000 | 1.01115742 | .0111574143 | .999823293 | -.0224915384
half amplitude | 1.00000000 | 1.00783525 | .00783525008 | .999184543 | -.0164859570
half fine | 1.00000000 | 1.00792403 | .00792402688 | .999798410 | -.0160496437
static g=0 | 4.699e-29 | 7.669e-28 | 7.194e-28 | 1.454e-27 | -3.195e-29
seeded random | 1.00000000 | 1.00162176 | .00162175756 | 1.00075797 | -.00248554456
quadratic stiffness | 1.00000000 | 1.01271506 | .0127150598 | .999259661 | -.0261704597

Maximum sampled signed ledger relative error 2.254e-12. All programmed assertions (Parseval and signed ledger) passed. Final lattice+attachment signed action remaining <8e-9 I0 in coupled cases, ~I0 in static; signed cut flux outside the two bands <3e-9 I0. Fine baseline unsigned companion action P+Nminus exceeds initial signed action by 2.2315%, but negative coherent cross term almost cancels the excess in the real trace. This explains why near-conservation of the *real* action is not evidence of absence of conjugate mixing. Random and quadratic controls also have negative cross term, but different magnitudes. The observed near cancellation is not proved exact or universal; the finite-step residual shrinks under refinement for baseline/half amplitude, so do not claim a continuum violation from those residuals. Finite damping sponge, investigator-selected materials, initial prepared compact mode, no interval errors or laboratory validation. No asymptotic law in amplitude established. No zeta or prime spectrum appears or was claimed.

## Exact replay (final executed script)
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
def run(L,m,B,mu,g,Om,A,seed,dt,T,kind):
 w=2*np.sin(np.pi*m/(2*L));kap=mu*w*w;N=2*B+L+1
 u=np.zeros(N);v=np.zeros(N);s=np.zeros(2);sv=np.zeros(2)
 for j in range(1,L):u[B+j]=A*np.sin(np.pi*m*j/L)
 s[0]=-u[B+1]/kap;s[1]=-u[B+L-1]/kap
 y=np.zeros(N);yv=-w*u.copy();z=np.zeros(2);zv=-w*s.copy()
 q=seed;qv=0.;gam=np.zeros(N)
 for j in range(B//2):gam[j]=gam[N-1-j]=.7*((B//2-j)/(B//2))**3
 dec=np.exp(-gam*dt/2);I0=-np.dot(u,yv)-mu*np.dot(s,zv);loss=0.;err=0.;n=int(round(T/dt));out=np.zeros((n,8));a=B-4;b=B+L+3
 for i in range(n):
  out[i,0]=u[a];out[i,1]=y[a];out[i,2]=u[a+1];out[i,3]=y[a+1]
  out[i,4]=u[b];out[i,5]=y[b];out[i,6]=u[b+1];out[i,7]=y[b+1]
  loss+=np.dot(y*v-u*yv,1-dec);v*=dec;yv*=dec
  k=kap*np.exp(g*q*np.array([1.,-1.])) if kind==0 else kap*(1+g*q*np.array([1.,-1.]))**2
  dk=g*k*np.array([1.,-1.]) if kind==0 else 2*kap*g*np.array([1.,-1.])*(1+g*q*np.array([1.,-1.]))
  f,fs,r=wave(u,s,k,L,B);h,hs,_=wave(y,z,k,L,B);fq=-Om*Om*q-.5*np.dot(dk,r*r)
  v+=dt/2*f;sv+=dt/(2*mu)*fs;yv+=dt/2*h;zv+=dt/(2*mu)*hs;qv+=dt/2*fq
  u+=dt*v;s+=dt*sv;y+=dt*yv;z+=dt*zv;q+=dt*qv
  k=kap*np.exp(g*q*np.array([1.,-1.])) if kind==0 else kap*(1+g*q*np.array([1.,-1.]))**2
  dk=g*k*np.array([1.,-1.]) if kind==0 else 2*kap*g*np.array([1.,-1.])*(1+g*q*np.array([1.,-1.]))
  f,fs,r=wave(u,s,k,L,B);h,hs,_=wave(y,z,k,L,B);fq=-Om*Om*q-.5*np.dot(dk,r*r)
  v+=dt/2*f;sv+=dt/(2*mu)*fs;yv+=dt/2*h;zv+=dt/(2*mu)*hs;qv+=dt/2*fq
  loss+=np.dot(y*v-u*yv,1-dec);v*=dec;yv*=dec
  if i%100==0:
   I=np.dot(y,v)-np.dot(u,yv)+mu*(np.dot(z,sv)-np.dot(s,zv));err=max(err,abs(I+loss-I0)/I0)
 I=np.dot(y,v)-np.dot(u,yv)+mu*(np.dot(z,sv)-np.dot(s,zv))
 return out,I0,loss,I,err,np.max(np.abs(y)),np.max(np.abs(u))
def analyze(out,dt,I0):
 z=out[:,::2]+1j*out[:,1::2];F=np.fft.fft(z,axis=0);freq=-2*np.pi*np.fft.fftfreq(len(z),dt)
 j=(np.conj(F[:,2])*F[:,3]-np.conj(F[:,0])*F[:,1]).imag*dt/len(z)/I0
 total=np.sum(j); direct=dt*np.sum((np.conj(z[:,2])*z[:,3]-np.conj(z[:,0])*z[:,1]).imag)/I0
 assert abs(total-direct)<1e-7
 p=j[(freq>0)&(freq<2)].sum();n=-j[(freq<0)&(freq>-2)].sum()
 R=np.fft.fft(z.real,axis=0); jr=(np.conj(R[:,2])*R[:,3]-np.conj(R[:,0])*R[:,1]).imag*dt/len(z)/I0
 real=4*jr[(freq>0)&(freq<2)].sum()
 return np.array([total,p,n,total-p+n,real,real-p-n])
if __name__=='__main__':
 w=2*np.sin(3*np.pi/10);Om=2-w+.31*(2*w-2);rng=np.random.default_rng(881205);mu,g=rng.uniform(.6,.9,2)
 cases=[('base',5,3,100,.7,.8,Om,.5,.01,.05,6500,0),('fine',5,3,100,.7,.8,Om,.5,.01,.025,6500,0),('half',5,3,100,.7,.8,Om,.25,.005,.05,30000,0),('half_fine',5,3,100,.7,.8,Om,.25,.005,.025,30000,0),('static',5,3,100,.7,0.,Om,.5,.01,.05,6500,0),('random',7,4,100,mu,g,.81,.5,.01,.05,6500,0),('power',5,3,100,.7,.4,Om,.5,.01,.05,6500,1)]
 for name,*p in cases:
  out,I0,loss,I,err,y,u=run(*p);r=analyze(out,p[-3],I0);print(name,'flux total,+,-,outside,real,cross',r,'loss,remaining,error',loss/I0,I/I0,err,'max final y,u',y,u,flush=True)
  assert err<1e-6 and abs((loss+I)/I0-1)<1e-6
~~~

## Manager handoff / resume
The physical observable is the phase-resolved two-cut conjugate interference, with q generated by the autonomous ringdown rather than a prescribed Floquet drive. For a laboratory test one would record q(t), reproduce the same stiffness history with a separately calibrated replica driven by the quadrature initial velocity, and compare exterior currents. That replica is a controlled diagnostic, not an additional autonomous source. Neither the signed identity nor approximate real action gives a prime-specific selection rule. Next: test whether near cancellation persists if initial mechanical phase and carrier phase vary independently, use real energy/action balance and actual two-autonomous-trajectory phase differences rather than assuming the companion is a tangent. Seek analytic small-amplitude averaging with error bound or a robust counterexample, then return to independently generated geometry. Preserve schedules and previous evidence.
