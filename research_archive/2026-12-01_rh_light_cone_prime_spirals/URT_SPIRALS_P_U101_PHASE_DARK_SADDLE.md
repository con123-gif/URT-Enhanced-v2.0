# P-U101 — phase-selective logarithmic local wave response
2026-12-06. Manager handoff and independent audit requested. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped derivation and finite numerical experiment. P1/G1 OPEN. U100 commit d3f164a8761d916139b25636d0d6b52d33ba9538 and live blob 14361d9b read. AGENTS a45bff80, continuity 61459cfd, state 91e1c96f, log 4fccb595, protocol ca67d897, board 3b48bd13, URT_SPIRALS bf50a2e6 and ARITHMETIC_SPECTRUM e3034a7c inspected. Full board search for van Hove, Bessel return, diagonal launch and two-site saddle did not identify same experiment; manager M111 band contact and AS transition spectroscopy distinguished. Historical auxiliary files/transcripts and latest CI not exhaustively inspected. Independent physics lane overrides Cathedral queue. No edits to other files, gates or schedules.

## Hypothesis and derivation
Can phase interference create or suppress a logarithmic spectral response in a local autonomous wave system with no arithmetic inputs? Test square array of reciprocal nearest-neighbour coherent oscillators with dimensionless first-order Hamiltonian H=5I-Jx(Sx+Sx†)-Jy(Sy+Sy†), Jx+Jy=2. Physical units: H is in units of hbar*Omega (or angular frequency generator in units Omega); physical t=t_dimensionless/Omega, energy hbar*Omega*H. Positive spectrum [1,9]; carrier 5 is a convenient choice, not a fit. Unit norm, energy, and reciprocal probability current conserved: J_i->j=2Jij Im(conj(u_i) u_j) for H_ij=-Jij, dot |u_i|²=-sum_j J_i->j. This is an envelope/tight-binding wave equation, not a strict relativistic cone. No prime frequency, zeta amplitude or golden pitch enters. Golden ratio used only as a candidate coupling ratio and separate initial phase control.

Detuning E(k)=-2Jx cos(kx)-2Jy cos(ky) has saddle frequencies ±2(Jx-Jy). Compare single-site launch and diagonal pair (|0,0>+exp(i theta)|1,1>)/sqrt(2). Both preparations have exactly mean carrier energy 5 because diagonal sites are not directly coupled. Spectral weight of the pair is 1+cos(kx+ky-theta) relative to single site. At either saddle it is 1-cos theta, vanishing quadratically for theta=0. The measured observable is the normalized local return spectral density, not total DOS or an arithmetic zero count. Infinite-lattice rotating-frame return amplitude is exactly
A_theta(t)=J0(2Jx t)J0(2Jy t)-cos(theta) J1(2Jx t)J1(2Jy t).
This follows by factorization of Fourier integrals; cross-site matrix element is i² J1x J1y. Here J0,J1 denote Bessel functions, not hopping strengths. Single-site A=J0x J0y. Resolvent density with Lorentzian halfwidth eta is rho_eta(e)=Re integral_0^infty exp((i e-eta)t) A(t)dt/pi. For the diagonal pair, using standard Bessel large-t asymptotics,
A_theta(t)=[(1-cos theta) cos(2(Jx-Jy)t)+(1+cos theta)sin(2(Jx+Jy)t)]/(2 pi sqrt(Jx Jy) t)+O(t^-2).
At either separated saddle e=±2(Jx-Jy), Jx!=Jy, rho_eta(e)=[(1-cos theta)/(4 pi² sqrt(Jx Jy))] log(1/eta)+O(1); at isotropic merged saddles double coefficient. Single-site replace (1-cos theta) by 1. The coefficient follows from the nonoscillatory term after demodulation; oscillatory tails bounded uniformly as eta->0 with fixed nonzero frequencies, and remainder integrable. For theta=0 the limit is finite. Limits eta->0 and Jx-Jy->0 need not commute. The log is of dimensionless eta or a calibrated bandwidth/linewidth ratio, not log of dimensionful frequency. Ordinary 2D van Hove physics, not a new universal law; background https://cpoli.github.io/tbkit/api/gallery/tight_binding/plot_square_lattice_bands.html (square-lattice logarithmic saddle DOS). Derivation here extends the measured preparation-dependent observable, no literature-novelty claim.
Falsifiable prediction: hold hopping and input mean energy fixed; sweep linewidth of phase-coherent two-site launch readout at the independently measured saddle frequency. In-phase diagonal launch cancels log enhancement, antiphase doubles it, other phases obey 1-cos theta; golden phase has no special protection. Inhomogeneity, dephasing and loss may modify result. This tests if local logarithmic response implies intrinsic spectral hierarchy: it does not. No implication for RH critical energy or its zero distribution.

## Executed numerical receipt
Container NumPy/SciPy, OPENBLAS_NUM_THREADS=1. Seven ratios (1, phi, sqrt2, 1.5, seeded uniform 2.1435325056,1.5594210333,1.9848054120); 14 momentum meshes (1024 and 2048 square), five linewidths [.16,.08,.04,.02,.01]; independently 14 Bessel time-integral suites dt=.04,.02 up to t=2000. Single-site and phase-weighted spectra computed without fitting; plus and minus phases evaluated linearly. Six exact finite FFT evolution trajectories (128 and 256 square, 3 phases, six snapshots each). One-dimensional arcsine power-law band-edge control, same bandwidth; random phases and coupling ratios. No disorder, nonlinear propagation or external laboratory experiment. All executed assertions passed. Measured slope = last linewidth-halving difference/log2; units inverse dimensionless frequency.
|ratio|single slope|theory|in-phase slope|rho_site(.01)|rho_plus(.01)|rho_minus(.01)|
|---|---:|---:|---:|---:|---:|---:|
|1|.05066650|.05066059|.00001188|.37376393|.10132158|.64620627|
|phi|.02608748|.02606704|.00007853|.24650720|.10421516|.38879924|
|sqrt2|.02572878|.02571156|.00005680|.25206061|.10280930|.40131191|
|1.5|.02587091|.02585263|.00006601|.24919534|.10336669|.39502400|
|random 1|.02723014|.02719338|.00013786|.24309252|.10868401|.37750103|
|random 2|.02597789|.02595795|.00007280|.24769355|.10378364|.39160347|
|random 3|.02686190|.02683288|.00011715|.24442261|.10725102|.38159421|
Maximum grid refinement discrepancy .000655914 at merged isotropic saddle; max fine momentum vs fine time integral 2.802e-6; max time quadrature refinement 1.360e-8. Golden phase slope .045265664 vs .045288065 predicted. Eight random phases max absolute slope error 7.771e-5 (relative error not meaningful near dark state). 1D chain central density .0795772229 at eta=.01, tends to 1/(4pi)=.0795774715, no log; edge singularity distinct. FFT max norm error 1.34e-15, energy error 5.33e-15, return amplitude error 6.67e-16; all mean energies 5 within roundoff. Independent time quadrature versus momentum density is cross-method verification, not independent investigator replay. Choices of coupling, geometry, initial phases, linewidths and carrier investigator-selected. Finite local bandwidth and bounded spectrum, no emergent prime hierarchy. No decisive broad falsification or discovery. No user notification.

## Executed source (Python)
~~~python
import numpy as np
from scipy.special import j0,j1
from scipy.integrate import simpson
phi=(1+np.sqrt(5))/2
etas=np.array([.16,.08,.04,.02,.01])
# Jx+Jy=2 matches half-bandwidth, positive carrier 5
# density at upper saddle e=2*(Jx-Jy); two coalesce at r=1
def calc(r,N):
 x=2*r/(1+r);y=2/(1+r);e=2*(x-y)
 k=2*np.pi*np.arange(N)/N; c=np.cos(k)
 E=-2*(x*c[:,None]+y*c[None,:]); W=c[:,None]*c[None,:] # sine-sine cancels on symmetric mesh
 d=(E-e)**2
 out=[]
 for eta in etas:
  L=(eta/np.pi)/(d+eta**2)
  out.append([L.mean(),(L*W).mean()])
 return x,y,e,np.array(out)

def timecalc(x,y,e,dt):
 t=np.arange(0,20/etas.min()+dt/2,dt); a=j0(2*x*t)*j0(2*y*t);b=-j1(2*x*t)*j1(2*y*t);c=np.cos(e*t)/np.pi
 return np.array([[simpson(c*np.exp(-eta*t)*z,x=t) for z in (a,b)] for eta in etas])

def run():
 rng=np.random.default_rng(101); ratios=[1,phi,np.sqrt(2),1.5,*rng.uniform(1.2,2.2,3)]
 for r in ratios:
  x,y,e,d=calc(r,2048);_,_,_,coarse=calc(r,1024)
  td=timecalc(x,y,e,.04);tf=timecalc(x,y,e,.02)
  sl=(d[-1]-d[-2])/np.log(2); theory=(2 if r==1 else 1)/(4*np.pi**2*np.sqrt(x*y));
  print('ratio',r,'saddle',e,'rho_site',d[:,0].round(8),'rho_plus',d.sum(1).round(8),'rho_minus',(d[:,0]-d[:,1]).round(8),'slope',sl,'theory',theory,'griderr',np.max(abs(d-coarse)),'timeerr',np.max(abs(tf-d)),'dt_err',np.max(abs(tf-td)))
  assert np.max(abs(tf-d))<1e-4 and np.max(abs(tf-td))<1e-6
  assert abs(sl[0]/theory-1)<.12 and abs((sl[0]+sl[1])/theory)<.12
  if r==phi:
   for theta in [2*np.pi/phi**2,*rng.uniform(0,2*np.pi,8)]:
    measured=sl[0]+np.cos(theta)*sl[1]; pred=theory*(1-np.cos(theta));print('phase',theta,measured,pred, 'error',measured-pred)
 # dimension/power-law control: 1D homogeneous chain, same band edges +/-4; local arcsine density at E=0
 k=2*np.pi*np.arange(2**18)/2**18; E=-4*np.cos(k)
 print('chain',[np.mean((eta/np.pi)/(E**2+eta**2)) for eta in etas], 'limit',1/(4*np.pi))
 # real-space finite exact unitary evolution, independent of time integration of Bessels
 for N in [128,256]:
  x,y=2*phi/(1+phi),2/(1+phi);k=2*np.pi*np.arange(N)/N;E=-2*(x*np.cos(k[:,None])+y*np.cos(k[None,:]));
  for theta in [0,np.pi,2*np.pi/phi**2]:
   u=np.zeros((N,N),complex);u[0,0]=1/np.sqrt(2);u[1,1]=np.exp(1j*theta)/np.sqrt(2); U=np.fft.fft2(u,norm='ortho');en=np.sum((5+E)*abs(U)**2);err=0;ee=0;ae=0
   for t in [0,1,2,5,10,15]:
    v=np.fft.ifft2(U*np.exp(-1j*E*t),norm='ortho');V=np.fft.fft2(v,norm='ortho');err=max(err,abs(np.vdot(v,v)-1));ee=max(ee,abs(np.sum((5+E)*abs(V)**2)-en));ae=max(ae,abs(np.vdot(u,v)-(j0(2*x*t)*j0(2*y*t)-np.cos(theta)*j1(2*x*t)*j1(2*y*t))))
   print('dynamics',N,theta,en,err,ee,ae);assert max(err,ee,ae)<1e-10
 print('assertions passed')
if __name__=='__main__':run()
~~~

## Resume here / manager
Audit sign and coefficient of return amplitude, finite linewidth distinction from an intrinsic energy spectrum, conservation and limit order. No further generic saddle-DOS or phase sweep needed. Next test whether an independently evolving local phase can maintain a dark response under weak disorder or nonlinear reciprocal coupling (not externally set theta or static band-contact feedback), with matched energy, separate phase readout and random controls. If overlapping other lanes, redirect to a distinct dynamical test. Golden tunnel not modeled in this cycle. No prior evidence changed.