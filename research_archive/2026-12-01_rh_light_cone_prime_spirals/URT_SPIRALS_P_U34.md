# P-U34 — reciprocal two-envelope optical torque and phase locking (2026-12-03)

P1 OPEN. Read root AGENTS, live BOARD M37 and P-U33 (commit 54c6d0a0e4087676d568b5344d91bd923ca5f1d2). M37 retains screened optics lane; U33 suggested two counterrotating coupled envelopes. No gravity, no other lane changes, no Cathedral gates/CI modifications. Full historical archive and other Cathedral preflight files not reread; no priority claim. Related established work: Assanto, Smyth, Worthy, Phys Rev A 78 013832 (2008), DOI 10.1103/PhysRevA.78.013832, two-color nonlocal angular momentum waves; Lashkin et al DOI 10.1103/PhysRevA.80.013615, vector azimuthons. Abstract-level literature check only.

## Hypothesis and discriminator
Could autonomous relative rotation of two mutually interacting optical patterns select a common angle or conserved frequency independent of material? In normalized units from U33 (z0=a²/D, each field amplitude sqrt(P0)/a), choose equal diffraction for two distinguishable, mutually incoherent envelopes, i u_j,z=-Delta u_j/2 -(g n_j+h n_other)u_j, n_j=K*rho_j, rho_j=|u_j|². Real radial even K, screened multiplier (1+ell² k²)^-1, reciprocal cross coefficient h. The model contains no zeta or primes or golden inputs; angle is an input preparation, not a pitch. Optical propagation z not elapsed time; response is quasistatic, not causal material dynamics. H=sum_j T_j -g/2 sum_j integral rho_j n_j -h integral rho_1 n_2, T_j=integral |grad u_j|²/2. Each Q_j conserved by independent phase symmetry. Only simultaneous spatial rotation is a symmetry in general: J_j=Im integral u_j* (x d_y-y d_x)u_j, J'_j=h integral rho_j (x d_y-y d_x)n_other, J'_1+J'_2=0 by radial kernel and integration by parts. Self torque vanishes. Total angular momentum zero need not forbid exchange or counterrotation; separate J_j not conserved if h nonzero.

For identical centered quadrupole density profiles rho_j=A(r)+B(r)cos(2(theta-theta_j)), the cross energy is -h(C0+C cos(2 delta)), delta=theta_2-theta_1, C=1/2 integral Fourier-quadrupole squared times Khat with the usual Parseval measure (equivalently C=1/2 [overlap aligned - overlap perpendicular]). For nonzero B and strictly positive multiplier C>0; for screened Khat, C strictly decreases with ell>0 at fixed profile, because the integrand is nonnegative and dKhat/dell<0 away from k=0. Thus torque on first pattern J'_1=2h C sin(2 delta), other opposite. Alignment minimizes frozen cross energy if h>0; perpendicular minimizes if h<0. These are static energy statements only; cannot infer a dynamical locking attractor. Quadrupole angle is half arg integral (x+iy)² rho, not necessarily tied to angular current or rigid moment of inertia. General density evolution can contain higher harmonics; the sinusoidal initial formula then no longer exact. Hamiltonian reversibility precludes ordinary attracting fixed points in a bounded finite-dimensional volume-preserving discretization with positive-volume basin, but does not exclude radiation-mediated local relaxation in infinite domain. No new optical law asserted.

Physical test: measure each input wavefront and transverse intensity, calibrate independent cross and self response, infer initial torque from cross-overlap vs angle and monitor separate optical orbital angular momenta. Compare sign-reversed cross coupling and uncoupled beams. Monotone screening prediction uses fixed physical profiles, not refitted shapes.

## Executed experiment
18 split-step Fourier trajectories in local Python SciPy, input two normalized elliptical vortices (x'+i b y') exp(-r²/(2*1.4²)); b=+.65 and -.65 except same-chirality control. Both Q=1, |J0|=0.9138840 absent perturbations. No prescribed trajectory. Default g=40,h=12,ell=.8,delta=.6,N=160,L=40,dt=.02,z=4. Table: each row changes default listed parameter; columns initial first torque, final J1, max abs(J1-J10), final relative quadrupole angle, range of unwrapped relative angle, normalized energy drift. All values rounded, code produces full precision.

|case|torque0|J1 final|max exchange|delta final|range|energy drift|
|---|---:|---:|---:|---:|---:|---:|
|default|.0288822|.260618|.653266|-1.42901|2.02901|7.8e-5|
|h=0|0|.913884|0|-0.95870|1.55870|4.7e-5|
|h=-12|-.0288822|.730081|.206728|.00676|.59959|4.4e-6|
|h=24|.0577644|-.349469|1.263353|-.36279|1.90809|1.6e-4|
|delta=0|0|.250734|.663150|-1.60291|1.60291|7e-5|
|delta=pi/2|0|.576524|.337360|-1.10711|2.67791|1.3e-4|
|delta=-.6|-.0288822|.902136|.281495|-2.46111|1.86521|7.3e-5|
|same chirality|.0288822|1.250201|.409628|-.19499|.79499|1.8e-4|
|ell=.5|.0447993|1.022344|.913398|-.25308|.88446|9.9e-4|
|ell=1.2|.0171716|.798872|.115012|-.70659|1.30659|3.3e-6|
|Gaussian K|.0320625|.328750|.585134|-1.65609|2.25609|6.5e-5|
|g=-40|.0288822|.941477|.027846|1.19868|.60471|1.4e-5|
|local K,g=4|.0748426|.185643|.728241|-.55466|1.15466|3.1e-5|
|N=200,dt=.01|.0288822|.260435|.653449|-1.42878|2.02878|2e-5|
|L=50,N=200|.0288822|.260618|.653266|-1.42901|2.02901|7.8e-5|
|seed1,delta=.25,ell=.6|.0194233|.414965|.919150|.10137|.93036|4.6e-4|
|seed2,delta=.55,ell=.75|.0291538|.187940|.727218|-1.28880|1.86496|1.1e-4|
|seed3,delta=.85,ell=.9|.0224481|.537716|.389918|-1.24626|2.12625|4.1e-5|

Unperturbed initial torque formula matched all cases to 7 shown decimals, including sign and zero. Perturbed input not a pure rotated quadrupole, so comparison to ideal-profile formula is not a pass criterion. Maximum total J drift ~1.2e-5, power error ~8.7e-14, energy drift ~9.9e-4, torque sum residual ~3.6e-10, integrated torque residual ~.0034 (coarse time sampling); baseline refinement reduced integrated residual .00047 to .00012. Maximum edge population ~1.7e-5, high-k ~6.3e-6. Baseline J1 decreases by about 71.5%; h=24 reverses sign. Initial attractive torque can later reverse because relative pattern evolves. Uncoupled control has zero exchange but relative angle still evolves. Opposite-sign cross control near zero relative angle at endpoint is not evidence of permanent alignment; all trajectories finite. Material screening changes both torque and exchange, and no universal angle or independent hierarchy observed. No direct RH/golden spiral test since no independently generated spirals; no spectral or critical-line claim. Generic alternative spatial response (Gaussian and local) tested; no generic frequency power-law null because no spectrum was generated. Local control also changes g to avoid strong local focusing; not a single-factor comparison. No empirical calibration, full material retardation, long-term locking test, CI or independent replay. Numerical discretization periodic square breaks continuous rotational symmetry, hence approximate conservation only. Investigator chose input chirality, amplitudes and couplings, random seed perturbations.

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped torque identity and finite numerical checks. No significant new fundamental discovery. Manager handoff: do not repeat coupling sweeps; if optics retained, compute independently generated internal-mode spectrum of a self-consistent localized stationary wave (not frozen prescribed oscillators), compare known azimuthon literature and kernel/scale controls; distinguish linearized Hamiltonian modes from rotating intensity and arithmetic.

## Reproduction (executed Python logic)
~~~python
import numpy as np
from scipy.fft import fft2,ifft2,fftfreq
from scipy.integrate import cumulative_trapezoid
import json

def run(h=12,g=40,ell=.8,b=.65,angle=.6,seed=0,n=160,L=40,dt=.02,end=4,kernel='screen',same=False):
 d=L/n;x=(np.arange(n)-n//2)*d;X,Y=np.meshgrid(x,x);r2=X*X+Y*Y;k=2*np.pi*fftfreq(n,d);KX,KY=np.meshgrid(k,k);k2=KX*KX+KY*KY;fac=d*d/n**2
 mult=1/(1+ell**2*k2) if kernel=='screen' else np.exp(-ell**2*k2/2) if kernel=='gauss' else np.ones_like(k2)
 phase=np.exp(-.5j*k2*dt);rng=np.random.default_rng(seed)
 def init(a,c,pert=True):
  xx=np.cos(a)*X+np.sin(a)*Y;yy=-np.sin(a)*X+np.cos(a)*Y
  u=(xx+1j*c*yy)*np.exp(-r2/(2*1.4**2))
  if seed and pert:u*=1+.03*rng.normal()*np.cos(X)+.03*rng.normal()*np.sin(Y)
  return u/np.sqrt(d*d*np.sum(abs(u)**2))
 u=np.stack([init(0,b),init(angle,b if same else -b)])
 def kick(u):
  v=ifft2(mult*fft2(abs(u)**2)).real;return u*np.exp(.5j*dt*(g*v+h*v[::-1]))
 def meas(u):
  F=fft2(u);rho=abs(u)**2;D=fft2(rho);N=mult*D;ux=ifft2(1j*KX*F);uy=ifft2(1j*KY*F)
  J=d*d*np.sum(np.imag(u.conj()*(X*uy-Y*ux)),axis=(1,2));q=d*d*np.sum(rho*(X+1j*Y)**2,axis=(1,2));I=d*d*np.sum(rho*r2,axis=(1,2))
  T=.5*fac*np.sum(k2*abs(F)**2);W=-.5*g*fac*np.sum(mult*abs(D)**2)-h*fac*np.sum(mult*np.real(D[0].conj()*D[1]));tor=h*d*d*np.sum(rho*(X*ifft2(1j*KY*N[::-1]).real-Y*ifft2(1j*KX*N[::-1]).real),axis=(1,2));Q=d*d*np.sum(rho,axis=(1,2));edge=d*d*np.sum(rho[:,(abs(X)>.4*L)|(abs(Y)>.4*L)]);hi=fac*np.sum(abs(F[:,(abs(KX)>.7*np.pi/d)|(abs(KY)>.7*np.pi/d)])**2)
  return np.r_[Q,J,q.real,q.imag,I,T,W,tor,edge,hi]
 D0=fft2(abs(init(0,b,False))**2);D90=fft2(abs(init(np.pi/2,-b,False))**2);C=fac*np.sum(mult*(abs(D0)**2-np.real(D0.conj()*D90)))/2
 rows=[meas(u)];stride=5
 for j in range(round(end/dt)):
  u=kick(u);u=ifft2(phase*fft2(u));u=kick(u)
  if (j+1)%stride==0:rows.append(meas(u))
 a=np.array(rows);t=np.arange(len(a))*stride*dt;J=a[:,2:4];q=a[:,4:6]+1j*a[:,6:8];theta=np.unwrap(np.angle(q),axis=0)/2;rel=theta[:,1]-theta[:,0];coh=abs(q)/a[:,8:10];H=a[:,10]+a[:,11];tor=a[:,12:14];pred=J[0]+cumulative_trapezoid(tor,t,axis=0,initial=0)
 return dict(h=h,g=g,ell=ell,b=b,angle=angle,seed=seed,n=n,L=L,dt=dt,end=t[-1],kernel=kernel,same=same,C=float(C),tor0=tor[0].tolist(),torpred=float(2*h*C*np.sin(2*angle)),J0=J[0].tolist(),Jf=J[-1].tolist(),Jchange=float(max(abs(J[:,0]-J[0,0]))),Jtotal=float(max(abs(J.sum(1)-J[0].sum()))),torres=float(max(abs(tor.sum(1)))),intres=float(np.max(abs(J-pred))),rel0=float(rel[0]),relf=float(rel[-1]),relrange=float(np.ptp(rel)),cohmin=float(coh.min()),energy=float(max(abs(H-H[0]))/(a[0,10]+abs(a[0,11]))),norm=float(np.max(abs(a[:,:2]-a[0,:2]))),edge=float(max(a[:,14])),hi=float(max(a[:,15])))
if __name__=='__main__':
 cases=[{},dict(h=0),dict(h=-12),dict(h=24),dict(angle=0),dict(angle=np.pi/2),dict(angle=-.6),dict(same=True),dict(ell=.5),dict(ell=1.2),dict(kernel='gauss'),dict(g=-40),dict(g=4,kernel='local'),dict(n=200,dt=.01),dict(L=50,n=200)]
 for i in range(3):cases.append(dict(seed=i+1,angle=.25+.3*i,ell=.6+.15*i))
 for c in cases:print(json.dumps(run(**c)),flush=True)
~~~
