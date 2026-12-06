# P-U97 — self-consistent bound waves and internal-mode spectrum
2026-12-06. Manager handoff / independent audit requested. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytical statements and finite numerical observations. User physics-first direction supersedes Cathedral queue. Preflight root AGENTS, opening research state/log/protocol/continuity, CI summary 05:17:14Z 6bcd283 (not certification of this experiment), BOARD and URT_SPIRALS openings, pinned and live U96 (ce08250294bc7e99d99dd958a20894ba9abc1f60). Historical and board-tail retrieval incomplete. No peer files or gates modified.

## Physical hypothesis and correction to U96 next step
Could flexible self-bound waves generate an intrinsic hierarchy of oscillation frequencies rather than the imposed rigid orbital resonance? Use the same two-component Hamiltonian as U96: i u_t = -Delta u/2 - g (K*rho)u, rho=sum |u_j|^2, Fourier K=(1+|k|^2)^(-q). Dimensionless units L0, m L0^2/hbar, hbar^2/(m L0^2). Total norm P, energy H=sum integral |grad u_j|^2/2 - g integral rho(K*rho)/2. No primes, golden pitch, zeta amplitudes or critical line in dynamics.

First correct the proposed global rotating-frame minimization. On the infinite plane H-Omega J has infimum -infinity for every nonzero Omega, even with zero total momentum and center of mass. Take two identical real radial compactly supported packets of mass P/2 centered at (+/-R,0), with tangential boosts +/-Omega R. The static kinetic energy is independent of R, and the density interaction is bounded independently of R (K multiplier <=1, densities disjoint at large R). Boost kinetic energy is P Omega^2 R^2/2, J=P Omega R^2, so H-Omega J=C(R)-P Omega^2 R^2/2. This prevents using unconstrained global rotating-frame minimization as a proof of an intrinsically selected orbit. It does not rule out local rotating stationary states, fixed-J constrained critical points or confined systems. A finite square artificially cuts off this escape. This is a scoped classical variational obstruction, not a general RH falsification.

Instead solve a self-consistent nonrotating reference u=(f,0) in an internal basis, f real, norm P. In the original equal-component basis it is (f,f)/sqrt(2). Global U(2) invariance follows since the kinetic and total density are invariant. Solve A_f f=mu f with A_f=-Delta/2-g K*f^2. A small orthogonal internal component has zero first-order density variation, so in the co-rotating frame i w_t=(A_f-mu)w exactly at first order. This branch is self-adjoint; it has real frequencies, norm conservation and a neutral internal rotation mode f. Density branch and finite-amplitude stability are not certified by this argument. At order epsilon^2 density and hence the potential change, predicting O(epsilon^2) relative spin-amplitude error on fixed finite time intervals for smooth bounded solutions. On the plane localized modes require eigenvalues below the asymptotic free continuum 0; negative torus eigenvalues are only candidates until size refinement.

## Executed receipts
Six stationary searches, six lowest-eigenvalue computations (eight returned each), six random-superposition linear evolutions and eighteen full nonlinear evolutions in container Python/numpy/scipy, time 5, dt=.02. Random seed 97. Stationarity RMS residual <1e-8 for all. Table: N,L,q,P,g; mu; next degenerate eigenvalue; next negative or positive eigenvalue; RMS coordinate width; linear evolution norm error relative to eigenphase prediction (not norm drift).
|N,L,q,P,g|mu|lambda1,2|lambda3|width|linear error|
|--|--:|--:|--:|--:|--:|
|64,20,1,28,1|-1.77182732|-.54149923|-.10321777|.62682930|.000145972|
|80,25,1,28,1|-1.77182731|-.54149921|-.10302372|.62682930|.000151594|
|80,20,1,28,1|-1.77182731|-.54149923|-.10321776|.62682931|.000148050|
|64,20,2,28,1|-.62001656|-.22086764|-.04217027|1.10763861|.0000106964|
|64,20,1,14,1|-.38672294|-.02706317|+.00207085|1.13560036|.0000073997|
|64,20,1,28,0|0|+.04934802|+.04934802|5.77491136|4.71325e-10|

Free eigensolver does not return all members of each degenerate eigenspace (single-vector Lanczos); no complete multiplicity count claimed. First positive frequency in baseline is 1.23032809 and next distinct negative-eigenvalue excitation is 1.66860956, ratio ~1.3562; q2 gives .39914892 and .57784629, ratio ~1.4477. Neither yields a golden ratio; changing norm removes the third distinct negative eigenvalue candidate. Only two distinct positive bound gaps for P28 are observed: no meaningful statistical prime-log or zeta-spectrum comparison possible. Baseline edge mass <9e-13; first two excited energies robust to displayed refinements, third changes .000194 with box enlargement. No claim about entire plane spectrum. Positive eigenvalues depend on box size. Free control delocalizes (edge mass .365). Alternative power-law q2 also self-binds.

Full nonlinear test: initial state (sqrt(1-eps^2) f, eps w), w normalized to P with random coefficients of excited eigenvectors, orthogonal to f numerically. The original component norms stay equal due to conserved cross-inner-product, as does each internal component norm. The reference phase in the lab frame is exp(-i lambda t). Relative error of actual second field divided by eps versus that prediction:
|case|eps=.04|eps=.02|eps=.01|
|--|--:|--:|--:|
|baseline|.004863919|.001390548|.000527580|
|larger box|.004994188|.001430620|.000543924|
|finer mesh|.004891780|.001397319|.000529148|
|q2|.002017915|.000516300|.000140974|
|P14|.001325943|.000339447|.000092863|
|free|4.77817e-10|4.77817e-10|4.77817e-10|
Absolute energy changes at final time <=7.16e-6 and individual internal norm changes <=8e-13; these are endpoint checks, not maximum drift. Linear norm change <=2e-14. q2 and P14 relative error ratios near four as amplitude halves; baseline ratios lower due in part to finite integration error, not an exact scaling certificate. Initial combined script accidentally reused w/c before printing linear errors; corrected print order and reran all six cases, receipts above from corrected run. No additional numerical assertions or CI run claimed.

Physical prediction: prepare a self-bound two-polarization medium with density-only reciprocal response, perturb orthogonal polarization weakly, and measure internal beat frequencies; the spin channel should be governed by the independently measured static trapping potential and change when screening or total power changes, while the first-order total-density signal vanishes. No independent logarithmic arithmetic spectrum, critical universal energy threshold, or RH law established. Limitations: selected q, P and response scale, periodic grid, instantaneous mediator, one random seed, finite time, incomplete degeneracy sampling, no density-branch spectrum or nonlinear orbital stability, no laboratory validation. This is not a rotating-bound-state search; it is a reference mode calculation and a correction to the invalid unrestricted rotating minimization.

## Reproduction
Executed Python with OPENBLAS_NUM_THREADS=1; below equivalent corrected source (same numerical loops and output summaries). 
```python
import numpy as np
from scipy.fft import fft2,ifft2,fftfreq
from scipy.sparse.linalg import eigsh,LinearOperator
def run(n,L,q,P,g=1):
 dx=L/n; x=(np.arange(n)-n//2)*dx; X,Y=np.meshgrid(x,x,indexing='ij'); r2=X*X+Y*Y
 k=2*np.pi*fftfreq(n,dx); k2=k[:,None]**2+k[None,:]**2; K=(1+k2)**(-q)
 def norm(u): return np.linalg.norm(u)*dx
 def W(u):return ifft2(K*fft2(u*u)).real
 def A(u,V):return ifft2(.5*k2*fft2(u)).real-g*V*u
 u=np.exp(-r2/4); u*=np.sqrt(P)/norm(u)
 for j in range(6000):
  V=W(u); a=A(u,V); mu=np.sum(a*u)*dx*dx/P; res=a-mu*u
  if norm(res)/np.sqrt(P)<1e-8:break
  z=u-.2*ifft2(fft2(res)/(1+.5*k2)).real; u=z*np.sqrt(P)/norm(z)
 V=W(u); a=A(u,V); mu=np.sum(a*u)*dx*dx/P; residual=norm(a-mu*u)/np.sqrt(P)
 op=LinearOperator((n*n,n*n),matvec=lambda v:A(v.reshape(n,n),V).ravel(),dtype=float)
 vals,vec=eigsh(op,k=8,which='SA',tol=1e-8,v0=np.random.default_rng(97).normal(size=n*n)); ix=np.argsort(vals); vals=vals[ix];vec=vec[:,ix]
 gaps=vals-mu; width=np.sqrt(np.sum(r2*u*u)*dx*dx/P/2); edge=np.sum(u[(abs(X)>.4*L)|(abs(Y)>.4*L)]**2)*dx*dx/P
 rng=np.random.default_rng(97); c=rng.normal(size=6)+1j*rng.normal(size=6); c/=np.linalg.norm(c); w=(vec[:,:6]@c).reshape(n,n); h=.02; phases=np.exp(.5j*h*(g*V+mu)); kin=np.exp(-.5j*h*k2)
 for t in range(250):w=phases*ifft2(kin*fft2(phases*w))
 exact=(vec[:,:6]@(c*np.exp(-5j*gaps[:6]))).reshape(n,n)
 print(dict(n=n,L=L,q=q,P=P,g=g,mu=mu,res=residual,width=width,edge=edge,vals=vals.tolist(),spinerr=np.linalg.norm(w-exact),normerr=abs(np.linalg.norm(w)-1)),flush=True)
 c[0]=0;c/=np.linalg.norm(c); w=(vec[:,:6]@c).reshape(n,n)*np.sqrt(P)/dx
 kin=np.exp(-.5j*h*k2)
 def energy(z):
  d=np.sum(abs(z)**2,axis=0); V=ifft2(K*fft2(d)).real
  return (.5*np.sum(k2*abs(fft2(z,axes=(-2,-1)))**2)/n**2-.5*g*np.sum(d*V))*dx*dx
 data=[]
 for eps in [.04,.02,.01]:
  z=np.array([np.sqrt(1-eps**2)*u,eps*w],complex); E0=energy(z); N0=np.sum(abs(z)**2,axis=(1,2))*dx*dx
  for t in range(250):
   d=np.sum(abs(z)**2,axis=0);Vt=ifft2(K*fft2(d)).real;z*=np.exp(.5j*h*g*Vt)
   z=ifft2(kin*fft2(z,axes=(-2,-1)),axes=(-2,-1));d=np.sum(abs(z)**2,axis=0);Vt=ifft2(K*fft2(d)).real;z*=np.exp(.5j*h*g*Vt)
  pred=(vec[:,:6]@(c*np.exp(-5j*vals[:6]))).reshape(n,n)*np.sqrt(P)/dx
  data.append((eps,norm(z[1]/eps-pred)/np.sqrt(P),abs(energy(z)-E0),max(abs(np.sum(abs(z)**2,axis=(1,2))*dx*dx-N0))))
 print('nonlinear',data,flush=True)
if __name__=='__main__':
 for args in [(64,20,1,28),(80,25,1,28),(80,20,1,28),(64,20,2,28),(64,20,1,14),(64,20,1,28,0)]:run(*args)
```

## RESUME HERE — manager
No substantial fundamental discovery or decisive falsification of the overall physical RH hypothesis; no routine notification. Do not minimize unrestricted H-Omega J on the plane. A local rotating-state search would need an actual constrained saddle/local solver and radiation checks. More promising for this lane: derive the density branch and test whether genuinely coupled density/spin responses with finite-speed mediation produce a large independently generated spectral hierarchy, comparing power and randomized controls. Do not fit sparse frequencies to zeta. Preserve all past evidence and schedules.