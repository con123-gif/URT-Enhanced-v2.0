# P-U33 — screened nonlocal optical rotation, radius and collapse discriminator (2026-12-03)

P1 OPEN. Follow M36 BOARD allocation (read latest M35/M36 sections): reciprocal nonlocal optical rotation/radius, screened material kernel, local and repulsive controls; not manager's 3D gravity. U32 read at live branch and commit 466476dd72b02f3114d9df531b67572f9dc043e5: prescribed internal oscillator frequency was not selected. Here no external oscillator or frequency. Root AGENTS read; dedicated independent physics lane, no Cathedral gates or workflow edits. Full archive and Cathedral protocol/CI not reread this run; no comprehensive priority claim. Known rotating nonlocal solitons: Skupin, Grech, Krolikowski (2008), https://doi.org/10.1364/OE.16.009118; Lopez-Aguayo et al. (2006), https://doi.org/10.1364/OE.14.007903. Their rotation depends on kernel and nonlocality. This is a finite-time initial-value experiment and a scoped bound, not a new optical discovery.

## Physical hypothesis and exact discriminator
Can a self-generated refractive-index geometry select rotation and radius without externally imposed frequency or orbit? A paraxial optical envelope with diffraction coefficient D=1/k_opt, transverse length a, propagation coordinate z0=a²/D, and amplitude unit sqrt(P0)/a leads to dimensionless i u_z=-Delta u/2 - g n u, (1-ell² Delta)n=|u|²=rho. Here ell=physical screening length/a, g is the measured material nonlinear coefficient times z0 P0/a² in conventions where index response enters as a propagation-constant shift. Q=integral rho is power/P0. z is propagation length in units z0, not elapsed physical time. The elliptic screened response is reciprocal but quasistatic transversely, not a retarded causal 2D medium. Kernel Khat(k)=1/(1+ell² k²), K(r)=K0(r/ell)/(2pi ell²). No zeta, primes, golden ratio or pitch used in dynamics.

Whole-plane smooth decaying solutions conserve Q, H=T+W, T=integral |grad u|²/2, W=-g/2 integral rho n, and J=Im integral u* (x d_y-y d_x)u. Let I=integral r² rho, I'=2 Im integral u* x dot grad u. Under fixed-Q dilation u_b(x)=b u(bx), W(b)=-g b²/2 integral |rhohat(k)|²/(1+ell²b²k²) d²k/(2pi)². Thus I''=4T+2 W'(1)=4T-2g A, A=integral |rhohat|²/(1+ell²k²)² d²k/(2pi)². Derive either via symmetrized force or dilation generator; no fitted coefficient. For Gaussian kernel exp(-ell² k²/2), replace A multiplier with exp(-ell² k²/2)(1-ell²k²/2). For local ell=0, I''=4H. For repulsive g<0 screened I''>=4T, so nonzero localized constant-I rotation impossible. For attractive ell>0, |rhohat|<=Q gives A<=Q²/(4pi ell²). Real Hilbert-space projection onto orthogonal x u and x_perp u gives (I'/2)²+J²<=2TI (use current vector and Cauchy-Schwarz). Consequently I''>=2 J²/I + I'^2/(2I)-g Q²/(2pi ell²). Any exact constant-I localized rotating solution obeys
 I >= 4pi ell² J²/(g Q²), or R_rms/ell >= sqrt(4pi/(g Q))*|J|/Q.
This is a necessary bound, not a selected radius, not sufficient existence or stability. No rigid rotation relation J=I*pattern_rate assumed: phase flow need not co-rotate with intensity.

At fixed ell>0 and finite Q, a simple Fourier split also shows the distinction from critical local collapse: low-k part of integral Khat |rhohat|² is <=Q² log(1+ell² K²)/(4pi ell²); high-k part <= integral rho²/(1+ell² K²). 2D Gagliardo-Nirenberg bounds integral rho²<=C Q T for some finite C. Choose finite K large enough at fixed g,Q,ell that the high-k contribution to |W| is <=T/2. Hence H>=T/2-constant; kinetic norm bounded by energy and Q on any smooth solution's lifespan. This does not prove general PDE global existence here; no claim of priority. At ell=0 matched local focusing negative energy and finite variance imply I(z)=I(0)+I'(0)z+2Hz² cannot hold smoothly past its positive zero; classical virial collapse obstruction.

## Executed numerical experiment
Split-step Fourier, self-consistent rho response at both nonlinear half steps. Seeded shape perturbations only, not random substitute matrices. Initial u proportional to (x+i b y) exp(-r²/2w²), w=1.4, b=.65, Q=1. For unperturbed input T=1/w², I=2w², I'=0, J=2b/(1+b²), and integral rho²=(3+2b²+3b^4)/(8pi w²(1+b²)²). g=40 gives local H=-.3687274763706466, analytic upper bound z=2.305553928737494 on smooth finite-variance existence. Pattern angle is half unwrapped phase of integral (x+iy)² rho, not trajectory of a particle; coherence diagnostic magnitude/I. No imposed trajectory or forcing after z=0. Numerical integration on periodic square is not rotationally symmetric exactly; continuum virial and J diagnostics unreliable when boundary population significant. Units are investigator-selected normalized material examples, not lab calibration.

34 completed runs: 20 initial cases (including 4 randomized shapes, 3 wide-box controls, one Gaussian response and one spatial/time refinement), 11 additional runs (8 wide-box focusing comparisons, two failed-quality matched local runs, one short screened control), 3 short matched local reruns. All executed in sandbox Python NumPy/SciPy. No CI or independent execution. The two 1.5-length local runs and .9 rerun failed physical accuracy (norm alone remained near 1): high-k population ~.107-.112, relative energy errors 2.04 to 5.74, large virial and J errors. Do NOT interpret post-resolution-loss rotation or radius as physics or infer an exact collapse time from them. Narrow-box long repulsive/free/local controls contaminated by boundary, superseded by wide shorter runs; narrow-box long focusing also has nonzero boundary error. These are explicit rejected-quality data, not a claim all simulations passed.

Primary wide-box results L=64,n=256,dt=.015,z=4.5. Columns g,ell,b,seed,kernel, final R, mean quadrupole angle rate, min coherence, max abs J drift, normalized virial residual:
40,.8,.65,0,screen,2.614741297,.196004796,.202988,1.2873e-11,5.196e-5
40,.5,.65,0,screen,2.852869610,.194337960,.202988,4.1421e-6,.00133730
40,1.2,.65,0,screen,3.011097981,.103893524,.202988,1.3434e-14,4.206e-5
55,.8,.65,0,screen,2.440244036,.259408610,.202988,1.7438e-8,.00079367
40,.8,-.65,0,screen,2.614741297,-.196004796,.202988,1.2872e-11,5.196e-5
40,.8,.65,1,screen,2.632883544,.198669589,.215500,1.2259e-11,4.504e-5
40,.8,.65,0,gauss,2.713131026,.207467925,.202988,1.4655e-14,.00014200
80,.8,.65,0,screen,2.108566596,.294983123,.050669,9.5646e-6,.00358668 (poor pattern coherence; not rigid rotation)
-40,.8,.65,0,screen,6.922669551,-.079793869,.110945,9.3195e-12,7.431e-6
0,.8,.65,0,screen,4.958151400,~0,.202988,1.3434e-14,1.171e-14
4,0,.65,0,local,4.585152387,.028248729,.202988,3.6660e-13,8.932e-7
Wide set max energy drift normalized by initial T+abs(W) .000436548; max absolute norm drift 2.21e-14; edge fraction <4.6e-9; high-k fraction <4.6e-6. Initial R=1.979899 except perturbed. Stationary bound for first row I>=.1679237024; observed I is far larger, so does not establish saturation. Matched short screened (L=32,n=256,dt=.005,z=1.5) R=1.998591173, rate .079061832, norm error 2.49e-14, energy error 4.78e-7, virial 3.29e-6. Matched local g=40 (n=384,L=32,dt=.0025) z=.3 R=1.963066386, energy 4.53e-7, virial 1.40e-7; z=.6 R=1.911680589, energy 1.83e-5, virial 1.73e-6. These agree with analytic virial before local numerical failure.
Initial narrow-box L=32,n=128,dt=.015,z=9 focusing baseline R=4.905451842, rate=.137049403, edge=.001527, virial=.01109; refinement n=192,dt=.0075 R=4.905433474, rate=.137050613, edge=.001615, virial=.01128: resolution agreement does NOT remove box error. Four seeded narrow-box shapes final radii 4.3989626,4.5606170,4.9298279,4.4700397; respective mean rates .09629218,.12178229,.11548625,.12817084. These preliminary trajectories not evidence of long-time rotation. Other narrow box parameters g=25,55, ell=.5,1.2, b=.35,.85, reflected b, repulsive/free/local and Gaussian controls reproduced by code.

Physical discriminator: independently measure response transfer function versus transverse wavevector, optical power, diffraction length, and wavefront phase current J; reconstruct intensity radius and quadrupole angle across propagation distances. Compare fixed input under screened vs local and sign-reversed response, vary independently measured screening length or coupling. Necessary constant-radius bound and integrated virial use no fit to output angle. Nonlocal rotation exists as transient pattern motion, but different kernels, input chirality and material parameters change rate/radius. No independent prime statistics, logarithmic spectrum, golden geometry or RH physical law measured. No direct interacting RH/golden spiral test because neither arose independently. No lab, long-time stability, spectral mode identification, causal material dynamics, or certified PDE error bound. Scoped analytic discriminator CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; numerical finite trajectories only. No substantial discovery notification. Manager handoff: retire simple screened scalar envelope as a demonstrated universal rotation selector, not all nonlocal optics; possible distinct next test is two coupled independently evolving nonlocal envelopes with counterrotating charges and measured cross-kernel, explicitly distinguish relative pattern locking from actual spectral generation; check prior overlap before proceeding.

## Reproduction (executed logic; Python NumPy/SciPy; OPENBLAS_NUM_THREADS=1)
~~~python
import numpy as np
from scipy.fft import fft2,ifft2,fftfreq
from scipy.integrate import cumulative_trapezoid
def run(g=40,ell=.8,b=.65,w=1.4,seed=0,n=128,L=32,dt=.015,tend=9,kernel='screen'):
 d=L/n;x=(np.arange(n)-n//2)*d;X,Y=np.meshgrid(x,x);r2=X*X+Y*Y;k=2*np.pi*fftfreq(n,d);KX,KY=np.meshgrid(k,k);k2=KX*KX+KY*KY
 if kernel=='screen': mult=1/(1+ell*ell*k2);vir=mult**2
 elif kernel=='gauss': mult=np.exp(-ell*ell*k2/2);vir=mult*(1-ell*ell*k2/2)
 else: raise ValueError(kernel)
 rng=np.random.default_rng(seed);a=rng.normal(0,.035,4) if seed else np.zeros(4)
 u=(X+1j*b*Y)*np.exp(-r2/(2*w*w))*(1+a[0]*np.cos(X)+a[1]*np.cos(Y)+a[2]*np.sin(X+Y)+a[3]*np.sin(X-Y));u=u/np.sqrt(d*d*np.sum(abs(u)**2));phase=np.exp(-.5j*k2*dt)
 def response(u):return ifft2(mult*fft2(abs(u)**2)).real
 def meas(u):
  rho=abs(u)**2;F=fft2(u);D=fft2(rho);T=.5*d*d/n**2*np.sum(k2*abs(F)**2);W=-.5*g*d*d/n**2*np.sum(mult*abs(D)**2);I=d*d*np.sum(r2*rho);ux=ifft2(1j*KX*F);uy=ifft2(1j*KY*F);J=d*d*np.sum(np.imag(u.conj()*(X*uy-Y*ux)));Ip=2*d*d*np.sum(np.imag(u.conj()*(X*ux+Y*uy)));A=4*T-2*g*d*d/n**2*np.sum(vir*abs(D)**2);q=d*d*np.sum(rho*(X+1j*Y)**2);Q=d*d*rho.sum();edge=d*d*rho[(abs(X)>L*.4)|(abs(Y)>L*.4)].sum();hi=d*d/n**2*np.sum(abs(F)[(abs(KX)>.7*np.pi/d)|(abs(KY)>.7*np.pi/d)]**2)
  return [Q,T,W,I,J,Ip,A,q.real,q.imag,edge,hi]
 rows=[meas(u)];steps=round(tend/dt);stride=5
 for j in range(steps):
  u*=np.exp(.5j*g*dt*response(u));u=ifft2(phase*fft2(u));u*=np.exp(.5j*g*dt*response(u))
  if (j+1)%stride==0:rows.append(meas(u))
 a=np.array(rows);t=np.arange(len(a))*dt*stride;pred=a[0,3]+a[0,5]*t+cumulative_trapezoid(cumulative_trapezoid(a[:,6],t,initial=0),t,initial=0);q=a[:,7]+1j*a[:,8];ang=np.unwrap(np.angle(q))/2;coh=abs(q)/a[:,3];q0=a[0,0];H=a[:,1]+a[:,2];bound=4*np.pi*ell**2*a[:,4]**2/(g*q0*q0) if g>0 and kernel=='screen' else np.zeros(len(a));cs=2*a[:,1]*a[:,3]-a[:,4]**2-a[:,5]**2/4
 return dict(g=g,ell=ell,b=b,w=w,seed=seed,n=n,L=L,dt=dt,t=t[-1],kernel=kernel,R0=np.sqrt(a[0,3]),Rf=np.sqrt(a[-1,3]),Rmin=np.sqrt(min(a[:,3])),Rmax=np.sqrt(max(a[:,3])),J=a[0,4],rot=(ang[-1]-ang[0])/t[-1],cohmin=min(coh),cohfinal=coh[-1],norm=max(abs(a[:,0]-q0)),energy=max(abs(H-H[0]))/(a[0,1]+abs(a[0,2])),jerr=max(abs(a[:,4]-a[0,4])),virial=max(abs(a[:,3]-pred))/max(a[:,3]),edge=max(a[:,9]),hi=max(a[:,10]),cs=min(cs),bound=bound[0],Ifinal=a[-1,3],Af=a[-1,6])
if __name__=='__main__':
 import json
 cases=[{},dict(ell=.5),dict(ell=1.2),dict(g=25),dict(g=55),dict(b=.35),dict(b=.85),dict(b=-.65),dict(g=-40),dict(g=0),dict(g=4,ell=0),dict(g=40,ell=.8,kernel='gauss'),dict(n=192,dt=.0075),dict(g=-40,L=64,n=256,tend=4.5),dict(g=0,L=64,n=256,tend=4.5),dict(g=4,ell=0,L=64,n=256,tend=4.5)]
 for i in range(4):cases.append(dict(seed=i+1,ell=.65+.12*i,b=.4+.1*i))
 cases += [dict(L=64,n=256,tend=4.5),dict(L=64,n=256,tend=4.5,ell=.5),dict(L=64,n=256,tend=4.5,ell=1.2),dict(L=64,n=256,tend=4.5,g=55),dict(L=64,n=256,tend=4.5,b=-.65),dict(L=64,n=256,tend=4.5,seed=1),dict(L=64,n=256,tend=4.5,kernel='gauss'),dict(L=64,n=256,tend=4.5,g=80),dict(L=32,n=256,tend=1.5,ell=0,dt=.005),dict(L=32,n=384,tend=1.5,ell=0,dt=.0025),dict(L=32,n=256,tend=1.5,ell=.8,dt=.005)]
 cases += [dict(ell=0,n=384,L=32,tend=t,dt=.0025) for t in [.3,.6,.9]]
 for c in cases:print(json.dumps(run(**c)),flush=True)
 b=.65;w=1.4;g=40;P=(3+2*b*b+3*b**4)/(8*np.pi*w*w*(1+b*b)**2);H=1/w**2-g*P/2;print('local H',H,'collapse upper',np.sqrt(-2*w*w/(2*H)))
~~~
