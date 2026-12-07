# P-U132 — coherent pair parity and phase-sensitive localization
2026-12-07. Manager handoff, independent physics lane. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped parity prediction and finite numerical observations; P1/G1 remain open. U131 commit 5e8f1025 read (clamped-source reversal and distinguishable-component dynamics), plus AGENTS, BOARD initial sections, state/log/protocol/continuity excerpts and latest unrelated CI PASS 6166506 run 47928933505. Historical retrieval incomplete; no priority claim, no native gate edit. This advances the U131 proposed same-field experiment rather than repeating its phase-independent distinguishable-source test.

Hypothesis: coherent overlapping waves can create a separation-sensitive interference barrier absent from distinguishable species; does a golden phase provide special confinement? Model i psi_t=-Delta psi/2-u psi, u_tt=c²(Delta u-u+|psi|²), units screening length a, time ma²/hbar. Model parameters c=4, individual packet norm M=20, separation d=4 chosen for an exploratory test, not derived from nature. Prepare real near-stationary single packet by normalized imaginary-time iteration from a smooth Gaussian; solve u=(-Delta+1)^(-1)|psi|². On each grid, translate that independently generated packet to ±d/2 and form normalized coherent sum psi_theta=sqrt(2M/[2M+2S cos(theta)])(a+exp(i theta)b), S=integral a b. Initially static mediator of actual coherent density, v=0. No zeta, primes, RH or phi in equations. Golden mask only in one preparation; power-law and two random phase controls have the same added kinetic energy .1.

Exact physical prediction: for identical reflected real packets, phase pi gives reflection-odd psi across x=0, whereas phase 0 gives reflection-even psi. In either case the density and mediator are reflection-even, and reflection symmetry plus uniqueness of smooth evolution preserve parity for all times of existence. Thus the odd pair has a permanent exact dark plane psi(0,y,t)=0 independent of mediator speed, and cannot carry matter current across it (j_x=Im(conj(psi) partial_x psi)=0). Even pair also has zero current through plane by derivative symmetry, but no enforced density node. This is a coherent symmetry effect, not necessarily a repulsive force, a proof of stable separated packets, a logarithmic hierarchy or RH. At intermediate phase parity is not imposed; initial midpoint current generally nonzero. A laboratory observable is midpoint density vs relative phase for identical coherent packets, with symmetry breaking perturbations as a distinct follow-up. A static force alone cannot discriminate this effect.

Executed 3 stationary packet preparations and 17 nonlinear trajectories using Strang splitting of the kinetic and mediator free flows and exact density-constant interaction kick. Finite periodic domains. Single-packet mu=-.8943715506, rms radius=1.1568256673, residual ||H p-mu p||/sqrt(M)=.0014221392 on both first two grids; enlarged domain reproduces. Not an exact stationary packet: residual remains due to finite imaginary-time integration/step, not removed by spatial refinement. Overlap S/M=.08326919594. Measure Q=integral x² rho/M_total and sampled central slab mass fraction (|x|<.51). Q is origin-centered spread, not force or centroid-corrected variance. Final t=3 refined N144,L24,dt=.01:
phase / mask | initial Q | final Q | final central fraction | initial energy | initial Px
0/plain | 4.42857513 | 2.30251830 | .40583310 | -13.03089298 | ~0
pi/2/plain | 4.66912281 | 3.77244989 | .04973356 | -11.47492901 | 3.42385304
pi/plain | 4.95336971 | 5.37020096 | .00725236 | -9.89602404 | ~0
0/golden | 4.42857513 | 2.30684636 | .40580208 | -12.93089298 | .00533262
0/power | 4.42857513 | 2.33654535 | .40408139 | -12.93089298 | -.12168891
0/random17 | 4.42857513 | 2.33820315 | .40034161 | -12.93089298 | -.03026897
0/random18 | 4.42857513 | 2.33458303 | .40243730 | -12.93089298 | .60663949
Phase 0 Q decreases ~48.0%; phase pi Q increases ~8.4%; pi/2 intermediate but different initial total momentum so not a controlled force comparison. Central slab fraction ratio even/odd ~56, not a direct node value. Golden modulation causes Q slightly higher than plain, lower than three energy-matched masks, but central fraction within 1.4% of all masked controls; initial currents and net momenta not matched. No specific golden claim or evidence of discrete separations.
Coarse N96,L24,dt=.02 final Q respectively 2.30661935,3.77566384,5.37349316,2.31164773,2.34069107,2.34230090,2.33870590 (same ordering). Enlarged N180,L30,dt=.01 final Q for three unmasked phases 2.30251851,3.77244982,5.37020131. Same dx domain change <3.6e-7 in Q. Slab discretization changes with dx, so only same-grid ratio or same-dx domain convergence valid. Largest sampled absolute energy drift .01173082 coarse vs .00294953 fine (~4-fold reduction), largest refined absolute momentum-component drift 2.88e-6 (golden), norm drift <1e-11. Golden mask is not fully resolved to momentum conservation on coarse grid; no exact conservation claim for pseudospectral splitting. No automated guards were run; values inspected from stdout. No laboratory or independent CI validation. Different phase energies, different initial profiles after normalization, nonzero overlap, prepared near-equilibria not exact, static mediator initial condition, nonrelativistic matter, finite time, two random seeds, no direct golden tunnel or arithmetic spectrum. Q growth is not an unambiguous repulsive force. No fundamental discovery notification warranted. Next: symmetry-preserving even perturbations vs parity breaking, match energy and total momentum independently, test whether a phase barrier survives collisions rather than repeated phase scan.

## Reproduction
Extract fenced code into u132.py; executed in container Python with NumPy/SciPy. The code prints the complete sampled traces and conservation errors. Run OPENBLAS_NUM_THREADS=1 python u132.py. No CI claim.
~~~python
import numpy as np
from scipy.fft import fft2,ifft2,fftfreq
from scipy.optimize import brentq

def run(N,L,dt,full=True):
 dx=L/N;x=(np.arange(N)-N//2)*dx;X,Y=np.meshgrid(x,x,indexing='ij');k=2*np.pi*fftfreq(N,dx);kx=k[:,None];ky=k[None,:];K=kx*kx+ky*ky
 I=lambda a:np.sum(a)*dx**2
 def static(r):return ifft2(fft2(r)/(1+K)).real
 def grad(p):f=fft2(p);return ifft2(1j*kx*f),ifft2(1j*ky*f)
 def ke(p):a,b=grad(p);return I(abs(a)**2+abs(b)**2)/2
 M=20.;c=4.;p=np.exp(-(X*X+Y*Y)/4);p*=np.sqrt(M/I(p*p))
 for h in [.04,.01,.0025]:
  ph=np.exp(-h*K/4)
  for j in range(1000):
   q=ifft2(fft2(p)*ph);q*=np.exp(h*static(abs(q)**2));q=ifft2(fft2(q)*ph);q*=np.sqrt(M/I(abs(q)**2));err=np.sqrt(I(abs(q-p)**2)/M);p=q
   if err<1e-10:break
 p=p.real;Hp=ifft2(K*fft2(p)/2).real-static(p*p)*p;mu=I(p*Hp)/M;res=np.sqrt(I((Hp-mu*p)**2)/M);print('stationary',N,L,mu,res,'rms',np.sqrt(I((X*X+Y*Y)*p*p)/M),flush=True)
 def shift(s):return ifft2(fft2(p)*np.exp(-1j*kx*s)).real
 om=c*np.sqrt(1+K);co=np.cos(om*dt/2);si=np.sin(om*dt/2);ph=np.exp(-1j*dt*K/4)
 def evolve(z):
  u=static(abs(z)**2);v=np.zeros_like(u)
  def obs():
   r=abs(z)**2;ux,uy=grad(u);E=ke(z)+I((abs(ux)**2+abs(uy)**2+u*u+v*v/c**2)/2-u*r);P=grad(z);Ptot=[I((z.conj()*a).imag)-I(v*b.real)/c**2 for a,b in zip(P,(ux,uy))];return np.array([I(r),E,*Ptot,I(X*X*r)/I(r),I(r*(abs(X)<.51))/I(r)])
  o=obs();err=np.zeros(4);out=[]
  def free(z,u,v):
   U=fft2(u);V=fft2(v);return ifft2(fft2(z)*ph),ifft2(co*U+si/om*V).real,ifft2(co*V-om*si*U).real
  for j in range(round(3/dt)):
   z,u,v=free(z,u,v);r=abs(z)**2;z*=np.exp(1j*dt*u);v+=dt*c*c*r;z,u,v=free(z,u,v)
   if (j+1)%round(.5/dt)==0:
    a=obs();err=np.maximum(err,abs(a[:4]-o[:4]));out.append(a[4:].tolist())
  return o.tolist(),out,err.tolist()
 d=4.;a,b=shift(-d/2),shift(d/2);print('overlap',d,I(a*b)/M,flush=True)
 for phase in [0,np.pi/2,np.pi]:
  z=a+np.exp(1j*phase)*b;z*=np.sqrt(2*M/I(abs(z)**2));base=ke(z)
  for kind in (['plain','golden','power','random17','random18'] if full and phase==0 else ['plain']):
   q=z.copy()
   if kind!='plain':
    r=np.sqrt(X*X+Y*Y+.2**2);theta=np.arctan2(Y,X);env=np.hypot(X,Y)/r*np.exp(-r*r/50)
    if kind=='golden':f=env*np.cos(theta-2*np.pi/np.log((1+np.sqrt(5))/2)*np.log(r))
    elif kind=='power':f=env*np.cos(theta-r**1.4)
    else:
     rng=np.random.default_rng(int(kind[6:]));f=env*sum(np.cos(theta-j*r+rng.uniform(0,2*np.pi))/j for j in range(1,6))
    A=brentq(lambda A:ke(z*np.exp(1j*A*f))-base-.1,0,10);q*=np.exp(1j*A*f)
   o,out,e=evolve(q);print('pair',N,L,dt,phase,kind,'initial',o,'final',out[-1],'trace',out,'errors',e,flush=True)
if __name__=='__main__':
 run(96,24,.02);run(144,24,.01);run(180,30,.01,False)
~~~
