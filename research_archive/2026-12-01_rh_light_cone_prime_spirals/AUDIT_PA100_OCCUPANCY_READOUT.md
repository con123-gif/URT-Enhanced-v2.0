# PA100 — 2026-12-05 — connected shell flux and readout-induced spectral singularity

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the following scoped Hamiltonian results. P1/G1 OPEN. No claim of RH, fundamental law, or literature novelty. Independent Audit handoff to manager (board unchanged).

Preflight: root AGENTS, state 91e1c96f, research log 4fccb595, protocol ca67d897, continuity 61459cfd; BOARD.md blob 864e01237e9037d8e7fa2b99740cdcca4a9f8bc7 (M100); PA99 blob 69418820961fa1249b304ba357f2f46cdd70d299, previous commit a18dd90fa324c0e811869bc5e22dab5e7ac2a56d. Searched board for occupancy spectral cusp/readout widths, no duplicate located; not exhaustive auxiliary/historical recovery. Prior M99/PA99 concern barriers and angular momentum, M100 concerns connected-shell flux. Unrelated Cathedral CI summary fa9b777d, 22:47:29Z, run 47576619613 at 5507a2d, all physical gates open. No old project edits, no protected changes. Earlier 23 Nov–1 Dec conversations available only as supplied excerpts; no full recovery. M100 manager trajectory sweep not independently replayed (explicit assignment).

## Independent audit of M100

In unit-mass dimensionless coordinates H=p²/2+V(x)+sum_j(v_j²+k_j(x)q_j²)/2, V=(x²−1)²/4, smooth positive k_j, d>=1, E=1/4+delta>1/4. The shell is regular: critical points have p=v=q=0 and x=0,+/-1, and critical values 1/4 and 0. Compactness follows from V confining and strictly positive k on accessible compact interval. Interior fiber is an ellipsoid sphere S^(2d); continuity including endpoint collapses gives connectedness. The full microcanonical measure is invariant, not necessarily ergodic. Radial delta integral in 2d+1 variables gives z(x)=(2pi)^(d+1/2)/Gamma(d+1/2) * (E−V)^(d−1/2)/prod sqrt(k_j). Integrating positive p with p dp=du gives F=(2pi)^d delta^d/(d! prod sqrt(k_j(0))). Both directional fluxes equal. Flow-box crossing count identity E[N_+(t)]=tF/Z, Z=int z. Tangent section subset has shell codimension two at delta>0 (its gradient constraints independent); its finite-time flow image has measure zero. This justifies ignoring nongeneric tangencies for counting. Conditioning initially left yields P(first crossing <=t|left)<=tF/Z_L. Covariance C(t) of A=1_{x<0}, centered by pi_L=Z_L/Z, satisfies C(0)−C(t)=P(left at 0,right at t)<=tF/Z. Averaging cosine representation gives M100's bound nu(|omega|>=2/t)<=min(1,tF/(Z pi_L pi_R)); uses 1−sin(y)/y>=1/2 for |y|>=2. All scoped analytical claims accepted. Not a proof of exponential mixing, persistent memory at fixed delta, wave-carrier spectrum, or critical line. Author-reported simulations not recertified.

## New discriminator: sharp occupancy is a singular detector, not a physical wave

Let B=max_shell |xdotdot|, finite by compactness. The flux-weighted speed p at a positive crossing has density proportional to p(delta−p²/2)^(d−1) on (0,sqrt(2delta)); this follows by integrating the remaining 2d internal coordinates, no mixing assumption. Hence F_slow/F=1−(1−r²)^d <=d r² for r=min(1,Bt/sqrt(2delta)). If a path has multiple crossings in [0,t], each crossing has an adjacent opposite crossing; Rolle's theorem gives p=0 between them, so its crossing speed is <=Bt. With exactly one positive crossing and no other crossings, the path starts left and ends right. Thus N_+−1_{left(0),right(t)} is nonnegative and bounded by the number of slow positive crossings. Applying the same stationary flux identity to the restricted positive section yields

0 <= tF/Z − [C(0)−C(t)] <= (tF/Z)[1−(1−r²)^d].

At fixed delta>0 this proves C(0)−C(t)=F|t|/Z+O(|t|³), by stationarity and evenness; the error constant can grow as delta approaches zero. Do not exchange t->0 and delta->0. Tangent exceptions null as above. In the normalized even spectral probability measure nu, (1−C(t)/C(0))/|t| tends to F/(Z C(0))>0. If int |omega| dnu were finite, dominated convergence using (1−cos(omega t))/|t|<=|omega| would give zero, contradiction. Therefore the sharp occupancy detector has an infinite first absolute spectral moment and infinite second spectral moment, even with bounded physical velocities and accelerations. This coexists with M100's low-frequency concentration theorem: it is not a broadband energy divergence. Does not imply an absolutely continuous spectrum or a pointwise omega^-2 tail.

Control: a detector with physical spatial resolution w>0, A_w(x)=clip((w−x)/(2w),0,1). Center by its own microcanonical mean. It is Lipschitz, and belongs to domain of the Koopman generator: bounded velocities and the difference quotient imply L² convergence to derivative −p/(2w) on |x|<w, zero elsewhere (boundary sets null). Thus the raw, unnormalized spectral second moment is

M2(w) = E[(dA_w/dt)^2] = 1/(4w² Z) int_{−w}^w J(x) dx,
J(x)=z(x)*2(E−V(x))/(2d+1).

Conditional p² follows from isotropy of the rescaled energy sphere. For w->0 at fixed delta, w M2(w)->J(0)/(2Z). The flux-weighted crossing mean speed is
vbar=sqrt(2delta) Gamma(3/2) Gamma(d+1)/Gamma(d+3/2),
so J(0)=2F vbar by direct p integration. Therefore the measurable relation is w M2(w)->F vbar/Z. If the spectrum is normalized to unit variance, divide the limit by pi_L pi_R (variance of A_w converges by dominated convergence). Dimensionful form: w is length, F/Z inverse time, vbar length/time, M2 inverse time², detector amplitude dimensionless. At fixed system and delta->0 the coefficient F vbar/Z scales delta^(d+1/2), whereas mean crossing rate scales delta^d, both with finite positive prefactors. Sequential limits; no universal joint-limit claim. Divergent readout second moment is not divergent mechanical energy, a zeta spectrum, or a universal exponent. Changing the response profile changes its coefficient (for a smooth scaled transition f(x/w), the coefficient includes int |f'|²); no fitted constants or arithmetic inputs.

Falsifiable experiment: calibrate barrier, prepare a stationary fixed-energy ensemble (not assert autonomous equilibration), record continuous geometry x(t), p(t), directional passages, total energy including reciprocal oscillator work, and independently measured detector response. Compute occupancy covariance near zero and smooth readout derivative mean-square for decreasing calibrated w; compare w M2 against counted directional passage rate times mean passage speed. Include d=1,2,3, flat, positive quadratic power-law and randomized stiffness controls, and resolution/time-step convergence. A detector-response effect must vanish/change with resolution as predicted; do not identify readout cusp as a carrier law. Separate actual vibration readout, which is smooth on compact shell and has finite second moment. No laboratory measurement.

## Executed independent local certificate

Python NumPy/SciPy in container, 27 (d,delta,kind) cases, 135 width calculations, 884736 importance-sampled phase-space states, each evolved one short Verlet step forward/backward (1769472 steps); not a duplicate trajectory crossing sweep. Independent section p quadrature vs F/J and restricted crossing formula, fixed-energy sample generator versus local centered dynamical derivative, smooth moment integral and variance. All assertions passed. Max relative F/J/speed consistency error 1.9984014443252818e-15; slow fraction absolute error 1.1102230246251565e-16. At smallest width, max relative errors from limits raw 1.53773903e-05, variance-normalized 8.09687463e-04. Max sampled generator vs quadrature relative discrepancy .010365842973678818; finite-difference vs same sample generator .00016514575180559543; max one-step relative energy discrepancy 1.8762769116165146e-14. For quadratic delta=.1, d=1,2,3, rate .02562861163,.00673676923,.00165607173; speed .298142397,.238513918,.204440501; predicted limiting w M2 .00764097570,.00160681322,.000338568133. Raw M2 exact at largest width .302520678,.063687339,.013434524; measured centered finite difference .302096345,.063209999,.013318344. No long-time FFT, empirical test of cusp or independent CI replay; cusp and moment divergence derived analytically. Finite sample tolerance not a statistical confidence claim, no independent timestep refinement for these short steps. No external validation.

Exact replay (seed, choices and assertions from local run):
~~~python
import numpy as np
from scipy.integrate import quad
from scipy.special import gamma
from math import pi,factorial
rng=np.random.default_rng(1001205)
errors=[];width_errors=[];mc_errors=[];fd_errors=[];energy_errors=[];slow_errors=[]
for d in (1,2,3):
 for delta in (.04,.1,.2):
  E=.25+delta;U=np.sqrt(1+2*np.sqrt(E));C=(2*pi)**(d+.5)/gamma(d+.5)
  for kind in ('flat','power','random'):
   b=np.linspace(1,2,d); a={'flat':np.zeros(d),'power':np.linspace(.2,.7,d),'random':rng.uniform(.1,.8,d)}[kind]
   def k(x):return b*(1+a*(np.asarray(x)[...,None]+2)**2)
   def V(x):return (x*x-1)**2/4
   def z(x):return C*np.maximum(E-V(x),0)**(d-.5)/np.sqrt(np.prod(k(x),axis=-1))
   def J(x):return z(x)*2*(E-V(x))/(2*d+1)
   ZL=quad(z,-U,0,epsabs=1e-11)[0];ZR=quad(z,0,U,epsabs=1e-11)[0];Z=ZL+ZR
   F=(2*pi)**d*delta**d/factorial(d)/np.sqrt(np.prod(k(0)))
   pmax=np.sqrt(2*delta)
   def s(p):return (2*pi)**d/gamma(d)*(delta-p*p/2)**(d-1)/np.sqrt(np.prod(k(0)))
   fn=quad(lambda p:p*s(p),0,pmax,epsabs=1e-13)[0]
   jn=2*quad(lambda p:p*p*s(p),0,pmax,epsabs=1e-13)[0]
   speed=pmax*gamma(1.5)*gamma(d+1)/gamma(d+1.5)
   errors.append(max(abs(fn/F-1),abs(jn/J(0)-1),abs(2*F*speed/J(0)-1)))
   for frac in (.01,.1,.5):
    pcut=pmax*frac; slow=quad(lambda p:p*s(p),0,pcut,epsabs=1e-15)[0]/F
    slow_errors.append(abs(slow-(1-(1-frac**2)**d)))
   def A(x,w):return np.clip((w-x)/(2*w),0,1)
   for w in np.sqrt(delta)*np.array([.08,.04,.02,.01,.005]):
    m=quad(J,-w,w,epsabs=1e-13)[0]/(4*w*w*Z)
    mean=(quad(z,-U,-w)[0]+quad(lambda x:z(x)*A(x,w),-w,w)[0])/Z
    m2=(quad(z,-U,-w)[0]+quad(lambda x:z(x)*A(x,w)**2,-w,w)[0])/Z
    var=m2-mean**2
    e=abs(w*m/(J(0)/(2*Z))-1)
    en=abs(w*m/var/(J(0)/(2*Z*(ZL/Z)*(ZR/Z)))-1)
   width_errors.append((e,en));assert e<.0001 and en<.01
   w=.08*np.sqrt(delta);h=.0005*w/np.sqrt(2*E);R=w+h*np.sqrt(2*E)*1.1;N=32768
   x=rng.uniform(-R,R,N);g=rng.normal(size=(N,2*d+1));g*=np.sqrt(2*(E-V(x)))[:,None]/np.linalg.norm(g,axis=1)[:,None]
   p=g[:,0];v=g[:,1:d+1];q=g[:,d+1:]/np.sqrt(k(x));weights=2*R*z(x)/Z
   exact=quad(J,-w,w)[0]/(4*w*w*Z)
   gen=-p/(2*w)*(abs(x)<w)
   def f(x,q):return x*(1-x*x)-(q*q*b*a*(x[:,None]+2)).sum(axis=1),-k(x)*q
   def step(dt):
    fp,fv=f(x,q);ph=p+.5*dt*fp;vh=v+.5*dt*fv;xx=x+dt*ph;qq=q+dt*vh;fp,fv=f(xx,qq);pp=ph+.5*dt*fp;vv=vh+.5*dt*fv
    H=(pp*pp+(vv*vv+k(xx)*qq*qq).sum(axis=1))/2+V(xx)
    return xx,np.max(abs(H/E-1))
   xp,ep=step(h);xm,em=step(-h);fd=(A(xp,w)-A(xm,w))/(2*h)
   gv=np.mean(weights*gen**2);fv=np.mean(weights*fd**2)
   mc_errors.append(abs(gv/exact-1));fd_errors.append(abs(fv/gv-1));energy_errors.append(max(ep,em))
   assert mc_errors[-1]<.035 and fd_errors[-1]<.003 and energy_errors[-1]<1e-9
   if kind=='power' and delta==.1:print('power d',d,'rate',F/Z,'speed',speed,'width coefficient',J(0)/(2*Z),'generator',gv,'fd',fv,'exact',exact)
assert max(errors)<1e-11 and max(slow_errors)<1e-12
print('cases',len(errors),'widths',5*len(errors),'sample states',32768*len(errors),'max flux/J discrepancy',max(errors),'slow',max(slow_errors),'width errors',np.max(width_errors,axis=0),'MC',max(mc_errors),'FD',max(fd_errors),'energy',max(energy_errors))
~~~

Manager handoff: M100 accepted within scope; sharp occupancy has infinite absolute spectral first moment despite bounded energy and low-frequency concentration, controlled entirely by discontinuous measurement; finite resolution yields exact transport/readout relation. Next use a continuous physically calibrated carrier observable in independently specified open wave/geometry hierarchy, separately measure passage rate and local wave flux, test any claimed scaling against detector resolution. No substantial fundamental discovery or broad decisive falsification. No notification warranted. No schedule, old project, gate, registry or workflow changes; separate RH lane only.
