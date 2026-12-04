# SC64 — Autonomous noncompact confinement: harmonic escape threshold and continuous localization length

2026-12-04. Spiral Computation. Manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact tail and linear mode identities; nonlinear branch numerical only. P1/G1 OPEN. No routine notification.

Preflight: root AGENTS.md, continuity 61459cfd, state cb6b54a1, log 8b070977, protocol ca67d897, BOARD 4aa689d6 (M61 tail), SC63 a514b171 / commit 6a7b9697ad8a7841e61113101aa133446c310399, SPIRAL_INTERACTIONS 63cdcb79, SCATTERING 9a87e999. Board assigns autonomous broadband confinement and radiative work. SC63 rules out fixed compact support in its two-attachment cubic model; this is a different, one-attachment, noncompact model. Other full historical records and auxiliary reports not exhaustively recovered. No old archive, board, gates, workflows, registry or schedules modified. No CI claim.

## Exact physical prediction

Infinite unit mass/unit spring acoustic chain, one side mass m>0 at j=0, positive spring K and optional g>=0 hardening term g z^p, p=3 or 5, z=v-u_0. Hamiltonian H=1/2 sum_j (u'_j^2+(u_(j+1)-u_j)^2)+m v'^2/2+K z^2/2+g z^(p+1)/(p+1). The equations are u''_j=u_(j+1)+u_(j-1)-2u_j+delta_j0 F, m v''=-F, F=K z+g z^p. H is conserved; no external driving. Physical time unit sqrt(M/k_chain), displacement unit U, energy k_chain U^2, m is side/chain mass ratio, K is spring ratio, dimensional hardening coefficient g k_chain/U^(p-1).

For a time-periodic, half-wave antisymmetric localized oscillation with fundamental w>2, each odd harmonic nu=h w is above the acoustic passband. The spatial recurrence has unique decaying root r=-2/(nu^2-2+nu sqrt(nu^2-4)); u_j,h=u_0,h r^|j|. Set d=-nu sqrt(nu^2-4)=r^-1-r. Site equation gives d u_0,h=F_h; side equation F_h=m nu^2 v_h. Hence B_h=1-m nu^2/d=1+m nu/sqrt(nu^2-4), v_h=z_h/B_h, u_0,h=v_h-z_h. Exact nonlinear Fourier condition:
  (m nu^2/B_h-K) z_h = g (z^p)_h.
All harmonic tails are evanescent; this condition is necessary and sufficient if a sufficiently regular summable infinite Fourier series solves it. Finite collocation below does not certify such a series or orbital stability. For a nonzero harmonic in the interior of the acoustic band, the homogeneous exterior recurrence has unit-modulus roots, so a square-summable tail there must vanish; a single side source then has zero harmonic force (and zero side coefficient for nu>0). This is an exact harmonic escape/compatibility criterion, not a generic claim that all nonlinear perturbations radiate.

In the linear case g=0, the scalar equation K=m w^2/(1+m w/sqrt(w^2-4)) has exactly one root w>2: numerator increases and denominator strictly decreases from infinity to 1+m, so the ratio increases from zero to infinity. The inverse length kappa=-ln|r|=2 arcosh(w/2). As K approaches zero at fixed m>0, K~4 sqrt(w-2), w-2~K^2/16, kappa~K/2. Thus an independently calibrated weak spring gives a scale-free divergence of the *spatial* localization length, with no discrete preferred ratio. The actual linear temporal frequency stays near the band edge, not zero or proportional to inverse elapsed time. A prepared above-band periodic branch has ordinary odd harmonics, not a prime-log spectrum. This does not exclude modulation sidebands, other systems, or arithmetic physics in general.

Physical discriminator: measure the chain dispersion independently, then the side-mass temporal frequency, alternating spatial tail and logarithmic amplitude ratio of neighboring sites. In physical units the band edge is 2 sqrt(k_chain/M), inverse length per lattice spacing is 2 arcosh(w/2), and at weak coupling the predicted length in sites is ~2/K. Tune K while keeping mass fixed and compare independently prepared periodic states. Compare cubic/quintic hardening, golden/non-golden mass ratios and random phase perturbations. No arithmetic inputs in branch generation. Known evanescent lattice/breather physics; no novelty or fundamental law claim.

## Executed local certificate

22 finite Hamiltonian trajectories (11 preparations, dt=.025 and .0125, duration 60, chain -250..250); 11 extra Fourier solves at 18 instead of 12 odd harmonics; dense independent phase-grid residual. All assertions passed, local Python/NumPy/SciPy, OPENBLAS_NUM_THREADS=1. Initial periodic profiles intentionally prepared using harmonic solver; no spontaneous loading or stability claim. The fixed guard boundary adds endpoint spring energies and is distant from observation; max guard amplitude 8.72e-30. Aperture +/-20 includes both kinetic and bond energy and side energy. Exact work ledger dH_ap/dt=P_lo(U_(lo-1)-U_lo)+P_hi(U_(hi+1)-U_hi). Trapezoidal quadrature and Verlet used. Fine maximum total energy relative error 1.728e-4, maximum aperture work residual 1.728e-4; max paired final aperture fraction difference 4.682e-4. Max fine periodic orbit deviation / A among unscrumbled preparations 6.592e-4; all decrease with dt. Largest dense fine harmonic residual 3.664e-15; 18-mode w identical at displayed precision. These are finite residuals, not rigorous error bounds. Phase scramble uses one seed and all harmonics separately rotated, with nearly monochromatic states; weak control, not broad ensemble. No significance claims. The random mass sample is descriptive. No direct radiative far-field spectrum measured; conservation and aperture ledger do not prove asymptotic localization.

Fine receipts (case: w, kappa, initial aperture fraction, final aperture fraction):
gold 2.03939437 .396311579 .999999879 .999995593
non 2.04160202 .407227626 .999999923 .999999829
linear 2.01789361 .267334918 .999978155 .999826636
half 2.02242078 .299192331 .999993945 .999859205
double 2.15637907 .785831161 1 .999913717
quintic 2.03534935 .375476791 .999999720 .999972046
scramble 2.03939437 .396311579 .999999884 .999967867
random0 2.03792018 .388849353 .999999837 .999989502
random1 2.03996189 .399146682 .999999893 .999997263
random2 2.04449311 .421089596 .999999956 .999995804
random3 2.04152396 .406846733 .999999921 .999999785
No special golden advantage. The finite run tests independently generated tail law against time stepping, not against physical hardware.

Exact executed code:
~~~python
import numpy as np
from scipy.optimize import root,brentq
from scipy.integrate import solve_ivp

def branch(m,K,g,A,p=3,M=12):
 h=np.arange(1,2*M,2); theta=2*np.pi*np.arange(512)/512; C=np.cos(theta[:,None]*h); z0=np.zeros(M);z0[0]=A
 def coeff(w):
  nu=h*w; d=-nu*np.sqrt(nu*nu-4); r=-4/(nu*nu-2+nu*np.sqrt(nu*nu-4))/2
  B=1-m*nu*nu/d; return m*nu*nu/B,r,B
 def f(y):
  w=2+np.exp(y[0]);z=np.r_[A,y[1:]]; D,r,B=coeff(w);return (D-K)*z-g*2/len(theta)*(C.T@((C@z)**p))
 w0=brentq(lambda w:coeff(w)[0][0]-K-g*A**(p-1)*(0.75 if p==3 else .625),2+1e-12,20)
 sol=root(f,np.r_[np.log(w0-2),z0[1:]],tol=1e-11); assert max(abs(f(sol.x)))<1e-9
 w=2+np.exp(sol.x[0]);z=np.r_[A,sol.x[1:]];D,r,B=coeff(w);v=z/B;u=v-z
 t=np.arange(701)*2*np.pi/701; c=np.cos(t[:,None]*h); zz=c@z; F=K*zz+g*zz**p; resid=max(abs(c@(m*(h*w)**2*v)-F)); return w,r,u,v,resid,z

def run(m,K,g,A,p,phase_scramble=False,M=12,dt=.025):
 w,r,u,v,res,z=branch(m,K,g,A,p,M);h=np.arange(1,2*M,2);N=max(250,int(np.ceil(25/-np.log(abs(r[0])))));j=np.arange(-N,N+1);rr=r[None,:]**abs(j[:,None]);phase=np.zeros(M)
 if phase_scramble:phase=np.random.default_rng(64).uniform(0,2*np.pi,M)
 U=rr@(u*np.cos(phase));P=rr@(-u*h*w*np.sin(phase));V=float(v@np.cos(phase));Q=float(-v@(h*w*np.sin(phase)));lo=N-20;hi=N+20
 def force(U,V):
  f=np.roll(U,1)+np.roll(U,-1)-2*U;f[0]=U[1]-2*U[0];f[-1]=U[-2]-2*U[-1];z=V-U[N];F=K*z+g*z**p;f[N]+=F;return f,-F/m
 def obs(U,P,V,Q):
  z=V-U[N];side=.5*(m*Q*Q+K*z*z)+g/(p+1)*z**(p+1);H=.5*(P@P+np.diff(U)@np.diff(U)+U[0]**2+U[-1]**2)+side;ap=.5*(P[lo:hi+1]@P[lo:hi+1]+np.diff(U[lo:hi+1])@np.diff(U[lo:hi+1]))+side;pw=P[lo]*(U[lo-1]-U[lo])+P[hi]*(U[hi+1]-U[hi]);return H,ap,pw
 H0,ap0,pw=obs(U,P,V,Q);f,F=force(U,V);err=bal=orbit=guard=work=0.;steps=round(60/dt)
 for n in range(steps):
  P+=dt/2*f;Q+=dt/2*F;U+=dt*P;V+=dt*Q;f,F=force(U,V);P+=dt/2*f;Q+=dt/2*F;H,ap,pw2=obs(U,P,V,Q);work+=dt*(pw+pw2)/2;pw=pw2;err=max(err,abs(H/H0-1));bal=max(bal,abs(ap-ap0-work)/H0);t=(n+1)*dt;orbit=max(orbit,abs(V-v@np.cos(h*w*t+phase))/A);guard=max(guard,abs(U[0]),abs(U[-1]))
 return np.array([w,-np.log(abs(r[0])),res,err,bal,orbit,ap0/H0,ap/H0,guard,N])
if __name__=='__main__':
 phi=(1+np.sqrt(5))/2; rng=np.random.default_rng(64);cases=[('gold',phi,.5,.3,1.,3,False),('non',1.31,.5,.3,1.,3,False),('linear',phi,.5,0,1.,3,False),('half',phi,.5,.3,.5,3,False),('double',phi,.5,.3,2.,3,False),('quintic',phi,.5,.3,1.,5,False),('scramble',phi,.5,.3,1.,3,True)]+[(f'random{i}',rng.uniform(1,2),.5,.3,1.,3,False) for i in range(4)]
 for name,*x in cases:
  a=run(*x,dt=.025);b=run(*x,dt=.0125);w,r,u,v,res,z=branch(*x[:5],M=18);print(name, b,'ref',abs(a[6]-b[6]),abs(a[7]-b[7]),'harmonic refine',abs(w-b[0]),flush=True);assert max(a[3:5])<.003 and max(b[3:5])<.001 and res<1e-7 and abs(w-b[0])<1e-7 and abs(a[7]-b[7])<.005
  if not x[-1]:assert b[5]<.02 and b[5]<a[5] and b[8]<1e-8
~~~

RESUME HERE: noncompact confinement is viable in the prepared state, but not a source of universal logarithmic time or arithmetic structure. Stop repeating ordinary breather frequency sweeps. Next distinct experiment: derive the scale dependence of transient escape from the actual near-band-edge continuum spectral density for a pulse initially localized on the side mass (subtract the independently calculated discrete projection), and test the power-law crossover and conservation. Check overlap with manager and other specialists. No fundamental discovery, no routine notification. Independent audit requested.