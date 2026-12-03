# P-U44 — independently calculated force and torque discriminator for optical spiral motion — 2026-12-03
Manager handoff, P1/G1 OPEN. Read root AGENTS, leading state/log/protocol/continuity, U42 (0bfe77a7a4cd3de5e956dbae672dfd2eb221bbf5), concurrent U43_RELATIVE_ORBIT and BOARD M50 tail. U43 already executed orbit/pitch experiment; this is a distinct force and torque ledger extending it, not a new claim for those trajectories. Board assignment: screened nonlocal optical relative orbital motion and independently measured force; no prescribed pitch. Separate Cathedral CI summary PASS at 4d2ebe9, run 47187836594 (not validation here). Archive search incomplete. No protected files, board, queue or schedule changed; this is the independent research lane, not native Cathedral operator work.

## Hypothesis and independently derived physical prediction
U43's central-force condition does not apply to strongly deformable beams. Could internal-to-orbital momentum exchange actually select a constant pitch even when rigid material force is not inverse-cube? Same U43 dimensionless conservative paraxial action i psi_i,z = -Delta psi_i/2 - (K*rho_i + g K*rho_j)psi_i. Equal power P=15. Exact plane relative acceleration a=(F1-F2)/P, F1=g integral rho1 grad(K*rho2), F2=-F1. For separately prepared identical radial rigid profiles rho0, C(R)=integral rho0(x) (K*rho0)(x+R) dx; a_r=2g C'(r)/P. Compute this calibration directly from the prepared isolated beam Fourier spectrum, not by fitting the orbit. Compare actual field forces, momentum finite differences and tangential torque. With constant log pitch beta=d ln r/d theta, h=r² theta', r'=beta h/r. Differentiation gives r''=beta h'/r-beta²h²/r³ and h'=r a_theta. Thus exact necessary force law for ANY constant pitch, including noncentral force:
a_r - beta a_theta = -(1+beta²) h²/r³.
Together with v_r=beta v_theta it gives an independently testable force and kinematic discriminator; neither alone suffices in a finite measurement. For rigid central force this reduces to U43. Compare golden quarter-turn pitch magnitude ln(phi)/(pi/2)=0.3063489 only after evolution, alongside zero and ±1. No arithmetic amplitudes, imposed spiral or zeta frequencies.

## Executed numerical evidence
Local container NumPy/SciPy, eight full runs in final batch, all assertions passed. Earlier batch of seven plus separate power-law run without final pitch diagnostic also completed. Two identical preparation/evolution cases refined from N96 dt.08 to N128 dt.04. Force from field densities vs centered interval momentum difference; action-reaction and conservation checked. Rigid calibration sampled at 1500 radii; only forces above 1% peak used for exponent n=-r F'/F; measure log extent of sampled set |n-3|<.1 (min-to-max, not proof of contiguous interval). Gaussian, exponential, seeded mixture and periodic minimum-image power-law K proportional to (1+r²/sigma²)^-2. No cross interaction and reversed handedness controls, plus higher initial tilt. Different kernels independently relaxed, so material and initial profile differ. Relative positions circular means on periodic torus; approximate plane kinematic diagnostics, not exact torus centroid theorem. Filter r>1, r<16, edge mass <.002. Relative angular momentum h from centroid separation cross relative momentum/P, not total field angular momentum; h drift therefore not violation of total angular momentum conservation. No angular momentum invariance claim for periodic square.

Receipt columns: N dt g kind v seed; radius closest n=3, log extent, normalized radial deviation RMS, tangential RMS, relative h drift, peak relative force, relative momentum ledger error, relative H error, edge mass, samples used. Force RMS normalized by max measured |a| over run.
~~~
96 .08 .7 0 .2 0; 5.053502 .025189 .139479 .257298 .735563 .121359905 .000218841 .000164314 .000851715 201/201
128 .04 .7 0 .2 0; 5.053502 .025189 .139380 .257262 .735515 .121380864 .000273595 .0000411083 .000792312 201/201
96 .08 0 0 .2 0; 0 0 0 0 0 0 1.57e-12 .00000465842 .00000283235 201/201
96 .08 .7 1 .2 0; 7.344630 .030352 .170431 .198299 .375785 .028162290 .0000150598 .00000880271 .001136265 201/201
96 .08 .7 2 .2 43; 4.173115 .027926 .103691 .037995 .044011 .020446762 .0000483587 .0000284918 .000163238 201/201
96 .08 .7 0 -.2 0; 5.053502 .025189 .139479 .257298 .735563 .121359905 .000218841 .000164314 .000851715 201/201
96 .08 .7 0 .32 0; 5.053502 .025189 .089569 .045392 .065283 .028702985 .0000593428 .0000581719 .001401117 182/201
96 .08 .7 3 .2 0; 4.406471 .031258 .107523 .046763 .067257 .022436403 .0000367776 .0000436562 .000232344 201/201
~~~
Max action-reaction absolute residual 3.33e-16, max relative power error 2.18e-13, initial rigid-force error rounded to zero at 8 digits in all cases. No extended inverse-cube interval in significant sampled rigid forces: sampled radial factor at most exp(.031258)=1.03175. Strong deformation produces noncentral force: refined Gaussian h changes 73.55%, tangential RMS .257262 of peak force, rigid radial discrepancy .139380. These are not finite-difference artifacts at tested resolution. Physical inference limited to model and finite window. Golden comparison after evolution, candidate order [0,-gold,+gold,-1,+1], normalized kinematic RMS and force-law RMS:
~~~
Gaussian refined [ .265028,.129856,.476549,.527658,.982184 ] [ .129979,.105368,.216500,.336286,.831388 ]
exponential [ .107254,.217252,.365543,.843342,.996661 ] [ .112154,.111720,.046401,.604962,.908768 ]
random mixture [ .301106,.528061,.194699,1.097916,.647246 ] [ .332751,.403480,.415638,1.178568,1.229096 ]
power law [ .174717,.422431,.165015,1.023645,.744470 ] [ .192604,.258246,.276955,1.011964,1.086005 ]
higher tilt [ .562546,.736590,.423643,1.176388,.445719 ] [ .701929,.800498,.822216,1.837722,1.906548 ]
uncoupled [ .684737,.874187,.522706,1.342141,.445711 ] force scale zero (not applicable)
Gaussian reverse [ .265053,.476585,.129871,.982248,.527684 ] [ .129968,.216479,.105357,.831367,.336193 ]
~~~
Gaussian coarse negative golden residuals .129871,.105357 agree with refinement. Exponential force residual smallest for positive golden while kinematics strongly favors zero, demonstrating why force-only resemblance is insufficient. None exhibits both exact necessary constant-pitch conditions. No universal pitch or arithmetic spectrum. Related optical orbits already known (see U43). This is model discrimination, not general falsification or new fundamental law. A calibrated experiment would prepare isolated beams, measure their cross-force as a function of separation, then independently measure relative velocities and radial/tangential momentum change during free interaction. Do not infer material force from a fitted trajectory. Investigator-selected action, materials, response width, powers, initial positions/tilts, windows, box and resolution; no independently calibrated laboratory apparatus, fully retarded material response, direct RH/golden spiral interaction, or prime spectrum. Random mixture is one seed, not statistical ensemble; power-law kernel periodic minimum-image truncation. Finite preparation not exactly stationary. No physical gate closure or independent CI audit.

## Reproduction
Save code as u44.py; OPENBLAS_NUM_THREADS=1 python u44.py. Executed final code:
~~~python
import numpy as np
from scipy.fft import fft2,ifft2,fftfreq
from scipy.interpolate import CubicSpline

def run(N=96,dt=.08,g=.7,kind=0,v=.2,seed=0,T=32,L=40):
 dx=L/N; x=(np.arange(N)-N//2)*dx; X,Y=np.meshgrid(x,x,indexing='ij'); k=2*np.pi*fftfreq(N,dx); KX,KY=np.meshgrid(k,k,indexing='ij'); K2=KX*KX+KY*KY; P=15.; sig=1.5
 rng=np.random.default_rng(seed)
 if kind==0: K=np.exp(-sig**2*K2/2)
 elif kind==1: K=(1+sig**2*K2)**(-1.5)
 elif kind==3:
  W=(1+(X*X+Y*Y)/sig**2)**(-2);K=fft2(np.fft.ifftshift(W/W.sum())).real
 else:
  a=rng.uniform(.2,.8); s=rng.uniform(.7,1.3,2)*sig; K=a*np.exp(-s[0]**2*K2/2)+(1-a)*(1+s[1]**2*K2)**(-1.5)
 conv=lambda rho:ifft2(K*fft2(rho)).real
 norm=lambda p:dx**2*np.sum(abs(p)**2)
 p=np.exp(-(X*X+Y*Y)/3);p*=np.sqrt(P/norm(p));it=.04;damp=np.exp(-it*K2/4)
 for _ in range(800):
  p=ifft2(damp*fft2(p));p*=np.exp(it*conv(abs(p)**2));p=ifft2(damp*fft2(p));p*=np.sqrt(P/norm(p))
 rho=abs(p)**2; S=np.sum(K*abs(fft2(rho))**2,axis=1)*dx**2/N**2
 rr=np.linspace(.1,L/2-4,1500); ex=np.exp(1j*rr[:,None]*k);force=(2*g/P*np.real(ex@(1j*k*S)));deriv=2*g/P*np.real(ex@(-k*k*S));rigid=CubicSpline(rr,force)
 keep=abs(force)>.01*max(abs(force)) if g else np.zeros_like(force,dtype=bool); slope=np.full_like(force,np.nan);slope[keep]=-rr[keep]*deriv[keep]/force[keep];good=keep&(abs(slope-3)<.1)
 cross=rr[np.argmin(np.where(keep,abs(slope-3),np.inf))] if g else 0
 span=np.log(rr[good].max()/rr[good].min()) if good.any() else 0.
 A=np.stack([ifft2(fft2(p)*np.exp(-3j*KX))*np.exp(1j*v*Y),ifft2(fft2(p)*np.exp(3j*KX))*np.exp(-1j*v*Y)]);kin=np.exp(-.5j*dt*K2)
 def fields():
  rho=abs(A)**2; CF=K*fft2(rho);C=ifft2(CF).real;return rho,CF,C,C+g*C[::-1]
 def measure(t):
  rho,CF,C,V=fields();F=fft2(A);ux=ifft2(1j*KX*F);uy=ifft2(1j*KY*F);jx=np.imag(A.conj()*ux);jy=np.imag(A.conj()*uy);area=dx**2
  energy=area*(.5*np.sum(abs(ux)**2+abs(uy)**2)-.5*np.sum(rho*C)-g*np.sum(rho[0]*C[1]));mom=area*np.stack([jx.sum(axis=(1,2)),jy.sum(axis=(1,2))],axis=1)
  gx=ifft2(1j*KX*CF).real;gy=ifft2(1j*KY*CF).real;f=g*area*np.array([[np.sum(rho[0]*gx[1]),np.sum(rho[0]*gy[1])],[np.sum(rho[1]*gx[0]),np.sum(rho[1]*gy[0])]])
  c=np.array([[np.angle(np.sum(r*np.exp(2j*np.pi*Z/L)))*L/(2*np.pi) for Z in [X,Y]] for r in rho]);delta=(c[0]-c[1]+L/2)%L-L/2
  edge=area*np.sum(rho[:,(abs(X)>L/2-3)|(abs(Y)>L/2-3)])/(2*P)
  return np.r_[t,delta,energy,mom.ravel(),f.ravel(),edge,area*np.sum(rho,axis=(1,2))]
 rec=[measure(0)];_,_,_,V=fields()
 for i in range(1,round(T/dt)+1):
  A*=np.exp(.5j*dt*V);A=ifft2(kin*fft2(A));_,_,_,V=fields();A*=np.exp(.5j*dt*V)
  if i%round(.16/dt)==0:rec.append(measure(i*dt))
 a=np.array(rec);r=np.linalg.norm(a[:,1:3],axis=1);u=a[:,1:3]/r[:,None];mom=a[:,4:8].reshape(-1,2,2);f=a[:,8:12].reshape(-1,2,2);rel=(f[:,0]-f[:,1])/P; radial=np.sum(rel*u,axis=1);tan=u[:,0]*rel[:,1]-u[:,1]*rel[:,0];ref=rigid(r); h=(a[:,1]*(mom[:,0,1]-mom[:,1,1])-a[:,2]*(mom[:,0,0]-mom[:,1,0]))/P
 use=(r>1)&(r<rr[-1])&(a[:,12]<.002); m=np.max(np.linalg.norm(rel,axis=1)); fm=np.max(abs(f)); ledger=np.max(abs(np.diff(mom,axis=0)/(a[1:,0]-a[:-1,0])[:,None,None]-(f[1:]+f[:-1])/2))/(fm+1e-12) if g else np.max(abs(mom-mom[0])); scale=max(m,1e-12)
 out=dict(N=N,dt=dt,g=g,kind=kind,v=v,seed=seed,cross=round(cross,6),logspan=round(span,6),initial_rigid_err=round(abs(radial[0]-ref[0])/scale,8),radial_rms=round(np.sqrt(np.mean((radial[use]-ref[use])**2))/scale,6),tan_rms=round(np.sqrt(np.mean(tan[use]**2))/scale,6),h_drift=round(np.max(abs(h[use]-h[0]))/max(abs(h[0]),1e-12),6),force_peak=m,ledger=ledger,actionreaction=np.max(abs(f.sum(axis=1))),energyerr=np.max(abs(a[:,3]/a[0,3]-1)),powerr=np.max(abs(a[:,13:15]/P-1)),edge=a[:,12].max(),nuse=int(use.sum()),total=len(a))
 beta=np.log((1+np.sqrt(5))/2)/(np.pi/2);velrel=(mom[:,0]-mom[:,1])/P;vr=np.sum(velrel*u,axis=1);vt=u[:,0]*velrel[:,1]-u[:,1]*velrel[:,0];
 candidates=[0.,-beta,beta,-1.,1.];vs=max(np.max(np.linalg.norm(velrel,axis=1)),1e-12);out['pitch_kin_rms']=[round(np.sqrt(np.mean((vr[use]-b*vt[use])**2))/vs,6) for b in candidates];out['pitch_force_rms']=[round(np.sqrt(np.mean((radial[use]-b*tan[use]+(1+b*b)*h[use]**2/r[use]**3)**2))/scale,6) for b in candidates] if g else []
 print(out,flush=True)
 assert out['energyerr']<.002 and out['powerr']<1e-8 and out['actionreaction']<1e-8 and ledger<.035
 if g: assert out['initial_rigid_err']<.005
 return out
if __name__=='__main__':
 for N,dt,g,kind,v,seed in [(96,.08,.7,0,.2,0),(128,.04,.7,0,.2,0),(96,.08,0,0,.2,0),(96,.08,.7,1,.2,0),(96,.08,.7,2,.2,43),(96,.08,.7,0,-.2,0),(96,.08,.7,0,.32,0),(96,.08,.7,3,.2,0)]:run(N,dt,g,kind,v,seed)
~~~

RESUME HERE: manager audit the generalized constant-pitch torque identity, calibration sign and distinction between orbital and total angular momentum; compare U43. Next distinct experiment: independently determine force response to a small quadrupole deformation of a prepared beam (including its relative orientation) and predict leading noncentral torque, then compare with freely evolving weak-deformation pairs; no further fit of orbit or arbitrary pitch sweeps. No user-facing discovery notification; prior evidence preserved.
