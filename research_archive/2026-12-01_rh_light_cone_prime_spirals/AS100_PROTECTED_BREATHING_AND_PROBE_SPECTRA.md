# AS100 — protected collective frequency versus physical probe spectrum — 2026-12-05

Manager handoff / arithmetic spectrum lane. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped classical moment and linear response identities. P1/G1 open. No claim of RH proof, prime emergence or new fundamental law.

Preflight: AGENTS a45bff80; latest leading state/log, protocol, continuity, CI summary (unrelated Cathedral PASS 7486a7f), BOARD through M95 and AS99 commit b94db15b573375dc98767a78ba3b1e63784219ee. M95 specifically requests independently fixed transition amplitudes and temporal line intensities at fixed species. M60 inverse-square radial bound-state ladder differs from this many-body repulsive trapped model. Board text searched for Calogero/Hermite/oscillator strengths; not exhaustive auxiliary archive audit. AS99 imposed substitution rules and found rule-dependent ratios, so do not repeat. Independent RH lane, no Cathedral registry, queue, workflow, board or schedule edits. The following physical symmetry is established physics: Pitaevskii/Rosch, Phys Rev A 55 R853 (1997), https://doi.org/10.1103/PhysRevA.55.R853 ; scale-invariant quantum context https://pmc.ncbi.nlm.nih.gov/articles/PMC7517006/ . No novelty claim for breathing identity.

## Hypothesis and exact discriminator

Can autonomous conservative particle dynamics protect a spectral law even when microscopic geometry and receiver coupling vary? Choose N equal masses in a calibrated harmonic trap with positive reciprocal pair repulsions, no prescribed frequencies except trap calibration, no primes or zeta in equations. In units of length ell, time 1/omega0, energy m ell² omega0², H= sum v_i²/2 + I/2 + U, I=sum x_i², U=sum_{i<j} g_ij |x_i-x_j|^(-p), p>0. Each g_ij is a dimensionless independently chosen positive material parameter. Physical coefficient has units energy times length^p. Ordered particles cannot collide at finite energy. H is conserved; no damping, imposed switching or moving trap. The external trap breaks translation invariance but COM obeys X''=-X because pair forces cancel.

Euler homogeneity gives x dot grad U=-p U. Direct differentiation gives I''=2 sum v_i²-2I+2pU, therefore I''+4I=4H+2(p-2)U. For p=2 (including arbitrary positive random pair strengths) I(t)=H+(I(0)-H) cos(2t)+I'(0) sin(2t)/2, exactly, for ANY finite-energy trajectory, not just self-similar expansion. This is a protected collective readout, not a statement that every spectral line is fixed. Physical observable squared radius oscillates at 2 omega0, not logarithmic time. Generic p differs; constant U special trajectories excluded from any claim of necessary nonzero departure. No universal physical frequency without the trap clock.

Linearized about unique equilibrium x* in ordered chamber: Hessian K=Id+sum p(p+1)g_ij |x_i*-x_j*|^(-p-2) (e_i-e_j)(e_i-e_j)^T positive definite. Strict convexity and divergence at collision/infinity give unique minimizer. K 1=1. Homogeneity gives Hess U x*=(-p-1)grad U=(p+1)x*, so K x*=(p+2)x*. A normalized impulse f at equilibrium with zero initial displacement injects energy |f|²/2; orthonormal eigenmodes v_j receive fraction |f dot v_j|²/|f|² exactly, sum 1. For unit impulse, collocated velocity response f dot q'(t)=sum weights cos(sqrt(lambda_j)t). Uniform impulse only COM, infinitesimal trap-strength impulse proportional to equilibrium x* only breathing; a fixed site impulse or seeded random force pattern generally measures other lines. No fitting of weights to target spectrum. The linearized intensity is energy fraction / velocity cosine weight, not generic optical intensity nor a claim about nonlinear local readout.

## Executed test

Local Python NumPy/SciPy DOP853, 12 integrations (6 configurations x 2 tolerances), 12 particles, t=0..40 in trap units, initial scaled equilibrium 1.25 x* and identical seeded zero-COM velocity kick RMS .35. Independent fixed uniform, radius, central site and random unit probe vectors. p=1,2,3 and uniform versus one seeded randomized pair-strength matrix with mean one. Equilibrium by positive Hessian Newton/backtracking; no primes, golden ratio or zeta supplied. Coarse 2e-10 and fine 2e-12 tolerance. All programmed assertions passed.

Fine rows: p, strengths, max relative energy discrepancy, max squared-radius deviation from protected p=2 prediction normalized by mean I, max distance of any small-oscillation frequency from nearest integer, central-site fraction in first two modes, random-probe fraction in first two modes:
1 uniform 1.72e-12 .894645 .470981 .084794 .105578
1 random 3.50e-13 .894190 .417497 .084233 .102405
2 uniform 2.63e-13 3.19e-13 7.55e-15 .084830 .104374
2 random 5.50e-13 6.33e-14 .437509 .084547 .105560
3 uniform 3.36e-12 1.063606 .478946 .084874 .102918
3 random 4.75e-13 1.062091 .471946 .084690 .105451

Uniform inverse-square frequencies numerically 1,2,...,12; not a proof of full integer ladder. Random inverse-square frequencies 1,2,2.992789,4.034807,4.922628,5.917257,6.711750,7.800959,8.871765,9.996770,10.588525,11.562491. Thus the exact collective 2 omega0 readout remains even with loss of the integer ladder; local impulse transfers ~91.5% of linear energy outside the first two modes. All 6 uniform/radius readouts satisfied the exact eigenvector weight tests. Max radius coarse/fine discrepancy 4.64e-11; max fine energy discrepancy 3.37e-12. A radius-only experiment is insufficient to identify a microscopic spectrum. No prime statistics tested here; AS99 separately tested prime-generated scattering, not a target to fit here.

Lab discriminator: independently calibrate trap omega0 and pair force exponent; track all positions, squared radius, and local impulse response, then change pair strengths at fixed trap/exponent/species. Compare radius spectrum with local velocity spectrum and p=1/3 controls; verify reciprocal forces and energy ledger. If all other lines remain integer despite generic unequal couplings, this effective model is contradicted. This is a proposed classical analog experiment, not a laboratory result.

Limits: investigator-chosen pair potentials, trap, seed and preparations; only one random matrix and one size; unequal total energies across controls, identical velocity RMS but not equal relative excitation energy; finite time; linear oscillator weights not nonlinear trajectory Fourier weights; no independent CI/lab validation. No evidence for universal arithmetic or RH-critical spectrum. Next: investigate a separately calibrated microscopic scale-free interaction with an independent clock that does not impose a harmonic spectral reference, and actual receiver transfer weights. Do not conflate radius moment closure with full spectrum. Manager should audit scope and decide whether further model family work is warranted.

## Executable replay

Python 3 + NumPy/SciPy. Save fenced code to as100.py and run OPENBLAS_NUM_THREADS=1 python as100.py. Same as locally executed except removal of unused scipy.optimize import.

~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import roots_hermite
from scipy.linalg import eigh
rng=np.random.default_rng(1001205)
N=12
i,j=np.triu_indices(N,1)
rnd=np.exp(rng.uniform(-.8,.8,len(i))); rnd/=rnd.mean()
kick=rng.normal(size=N);kick-=kick.mean();kick*=.35/np.sqrt(np.mean(kick*kick))
local=np.eye(N)[N//2]
randprobe=rng.normal(size=N);randprobe/=np.linalg.norm(randprobe)

def calc(x,p,g,hess=False):
 d=x[j]-x[i]; assert min(d)>0
 u=g*d**(-p); f=p*u/d
 grad=x+np.bincount(i,f,minlength=N)-np.bincount(j,f,minlength=N)
 E=.5*x@x+u.sum()
 if not hess:return E,grad,u.sum()
 h=np.eye(N);w=(p+1)*f/d
 np.add.at(h,(i,i),w);np.add.at(h,(j,j),w);h[i,j]-=w;h[j,i]-=w
 return E,grad,u.sum(),h

def eq(p,g):
 x=roots_hermite(N)[0]
 for _ in range(100):
  E,a,U,H=calc(x,p,g,True)
  if np.max(abs(a))<2e-11:break
  step=np.linalg.solve(H,a); s=1.
  while True:
   y=x-s*step
   if min(np.diff(y))>0 and (calc(y,p,g)[0]<=E-1e-4*s*(a@step)+1e-13):break
   s*=.5;assert s>1e-12
  x=y
 assert max(abs(calc(x,p,g)[1]))<2e-10
 return x

def run(p,g,rtol):
 x=eq(p,g); E,a,U,H=calc(x,p,g,True);lam,V=eigh(H);f=np.sqrt(lam)
 probes=np.stack([np.ones(N)/np.sqrt(N),x/np.linalg.norm(x),local,randprobe]); weights=(probes@V)**2
 assert max(abs(weights.sum(1)-1))<1e-12
 assert np.linalg.norm(H@x-(p+2)*x)/np.linalg.norm(x)<1e-9
 assert np.linalg.norm(H@np.ones(N)-np.ones(N))<1e-10
 def rhs(t,z):
  X,v=z.reshape(2,N);return np.r_[v,-calc(X,p,g)[1]]
 z0=np.r_[1.25*x,kick];t=np.linspace(0,40,4001)
 s=solve_ivp(rhs,(0,t[-1]),z0,t_eval=t,method='DOP853',rtol=rtol,atol=rtol*.01,max_step=.08);assert s.success
 X,v=s.y.reshape(2,N,-1);I=(X*X).sum(0);dI=2*(X*v).sum(0);U=(g[:,None]*(X[j]-X[i])**(-p)).sum(0);En=.5*(v*v).sum(0)+.5*I+U
 pred=En[0]+(I[0]-En[0])*np.cos(2*t)+dI[0]/2*np.sin(2*t)
 err=max(abs(En/En[0]-1));rerr=max(abs(I-pred))/np.mean(I)
 assert err<2e-8
 if p==2: assert rerr<2e-8
 integererr=max(abs(f-np.round(f)))
 assert weights[0,np.argmin(abs(f-1))]>1-1e-10
 assert weights[1,np.argmin(abs(f-np.sqrt(p+2)))]>1-1e-10
 return np.r_[err,rerr,integererr,weights[2,0:2].sum(),weights[3,0:2].sum(),f],I

if __name__=='__main__':
 for p in (1.,2.,3.):
  for name,g in [('uniform',np.ones(len(i))),('random',rnd)]:
   a,I=run(p,g,2e-10);b,J=run(p,g,2e-12)
   diff=max(abs(I-J))/np.mean(J);assert diff<2e-8
   if p==2 and name=='uniform':assert b[2]<1e-9
   print(p,name,'metrics',np.array2string(b[:5],precision=10),'ref',diff,'freqs',np.round(b[5:],6))
~~~
