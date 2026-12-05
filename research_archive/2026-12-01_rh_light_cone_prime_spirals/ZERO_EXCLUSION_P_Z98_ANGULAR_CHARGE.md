# P-Z98 — angular-charge floor for autonomous reciprocal continuum exchange
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for this specific Hamiltonian and finite certificate. P1/G1 OPEN. Manager audit requested. No notification milestone; conventional symmetry mechanics, no arithmetic or laboratory discovery.

Continuity: root AGENTS, BOARD beginning and latest M100 tail, openings of state/log/protocol/continuity, ZERO_EXCLUSION Z1-Z3 and preceding P-Z97 commit 71d17fc5280103dc16af540f211e2fb42bd28f98 read. M100 addresses connected-shell crossing flux, not charge-constrained oscillator radiation. P-Z97 gives autonomous contact instability from one dark oscillator; this is a distinct nonlinear many-oscillator contact with independent rotational charges and no prepared pump. It is not a derived projection of P-Z97, nor native Cathedral. Earlier P-Z95 dark linear mode is a separate rank obstruction. Latest unrelated Cathedral CI summary at inspection PASS 22:08:37Z run 47572280664, physical gates open. Full historical transcripts, auxiliary peer records, and complete continuity ledger not recovered. No modifications to old files, board, workflows, schedules, registry or gates. No claim of literature novelty.

## Exact conserved lower bound and discriminating observable
Use dimensionless logarithmic coordinate x=log(r/r0), physical time t_phys=t/v0 for a chosen independently calibrated rate v0. N planar harmonic oscillators q_j in R², unit mass in normalized units, and scalar massive line u with m>0. Independent oscillator frequencies w_j>0, arbitrary real g_j, beta>0. Let S=sum_j g_j |q_j|² and b=beta(u(0)+S). Choose positive autonomous energy
H = sum_j (|p_j|²+w_j²|q_j|²)/2 + integral (u_t²+u_x²+m²u²)/2 dx + beta (u(0)+S)²/2.
The equations are q_j''=-(w_j²+2g_j b) q_j and u_tt=u_xx-m²u-b delta(x). For finite-energy regular solutions, integration by parts or the jump condition u_x(0+)-u_x(0-)=b gives conservation of H on the entire line, and J=-u_t u_x is the outward flux density away from contact. Physical energy is one common energy unit times H; oscillator displacement, line-field amplitude, mass, spring coefficients and normalization must be calibrated in an actual device. The normalized g_j already absorbs relative coordinate units.

Every planar oscillator independently has SO(2) symmetry despite nonlinear exchange via the same line. Hence L_j=q_jx p_jy-q_jy p_jx is conserved exactly, because force is radial. Define e_j=(|p_j|²+w_j²|q_j|²)/2. Cauchy plus the arithmetic-geometric mean give
 e_j >= w_j |q_j| |p_j| >= w_j |L_j|.
The first inequality becomes equality for |p_j|=w_j |q_j|, and the second when p_j is perpendicular to q_j. Thus all times, arbitrary nonlinear interaction and all oscillator counts,
 E_wave(t)+E_contact(t) <= H - sum_j w_j |L_j(0)|.
Exterior stored wave energy is bounded by this right side as well. The statement needs no perturbation theory, Markov approximation, ergodicity or prescribed zeta frequencies. It is stronger than a linear mode-decoupling claim: charged oscillators can still interact radially and exchange energy above the floor. No general bound on irreversible net radiation at infinite time is asserted from finite-box data. For L_j !=0, reduction gives an additional centrifugal barrier L_j²/(2|q_j|²). For fixed H, r_j² lies between (H±sqrt(H²-w_j² L_j²))/w_j²; the continuously unwrapped phase has derivative L_j/r_j², so its magnitude is bounded away from zero by |L_j| w_j²/(H+sqrt(H²-w_j² L_j²)). This constrains local phase winding, not the full Fourier spectrum.

Independent symmetry-breaking control: replace w_j² |q_j|² by w_j²[(1+a)q_jx²+(1-a)q_jy²], 0<a<1. Positive H persists but L_j'=2a w_j² q_jx q_jy; the charge floor is no longer conserved. Exact instantaneous bound e_j,anis >= w_j sqrt(1-a)|L_j| and |L_j'| <= 2a e_j,anis/(1-a) imply
 sum_j w_j sqrt(1-a)|L_j(t)| >= sum_j w_j sqrt(1-a)|L_j(0)| - 2a w_max H t/sqrt(1-a).
A finite-time protected floor remains for small anisotropy until the bound becomes trivial. No assumption about ultimate decay or rate saturation.

Physical protocol: prepare an autonomous two-polarization resonator network coupled through one scalar reciprocal quadratic spring extension to a calibrated logarithmic-speed acoustic line. Start with equal bare energy per resonator, fix total energy including the contact square, vary initial polarization angle between displacement and velocity from linear to circular. Measure each L_j from both quadratures, full energy balance, stored exterior energy and independent anisotropy via normal-mode splitting. Test arbitrary frequency families (flat, power-law, random). If the apparatus preserves independent rotations, no energy above the predicted ceiling can appear in the line regardless of radial nonlinear interactions. Add calibrated ellipticity to test the removal of the ceiling. This does not predict a universal frequency spectrum: w_j are assigned independently of arithmetic, and the exact energy ceiling changes continuously with initial charges even at fixed H and identical Hamiltonian. It falsifies any claim that this mechanism forces complete universal energy release from every preparation. It does not falsify RH or imply generic systems possess these charges. Repeated transfers through the common line are allowed but not directly resolved; no claim of a measured cascade exponent.

## Local executed certificate
Python NumPy, twenty full finite-line integrations (12 main, 4 separate time/spatial refinements, 2 disconnected, 2 anisotropy controls). N=6, H=1, m=.5, beta=1, g_j=.45; T=100, dx=.25, dt=.05; domain extends beyond T by 15 in normalized wave-speed units. Main initialization rotates p_j relative to q_j by theta=0,pi/6,pi/3,pi/2; common scaling solves H=1 including spring energy, u=v=0. Equal oscillator bare energies within each profile. w_j flat 1.2; power .7 sqrt(j); seeded uniform random [0.7,1.7] sorted: [0.81140411,1.03314859,1.21806835,1.35535260,1.67964675,1.68137552]. All programmed assertions passed. Maximum sampled relative H error .0004970434231, max isotropic |L_j-L_j(0)| 1.4711e-15, all sampled oscillator floors respected within tolerance. Exact discrete charge preservation also follows algebraically from each velocity kick being radial and each drift parallel to p. Numerical energy conservation is approximate, not an interval-certified error bound.

Main results (theta increasing, exterior stored fractions at t=100):
flat .66795963/.46317947/.15036788/.02262490; floors 0/.47771382/.82742461/.95542764.
power .29186487/.21974566/.09137878/.03070268; floors 0/.46906006/.81243586/.93812012.
random .28037526/.21316595/.08645265/.02362333; floors 0/.47556836/.82370856/.95113672.
Power radial time-only refinement exterior .29180425; joint spatial/time refinement .28701048, circular .03075292 and .03109427 respectively. Max refined relative H error .000125233. g=0 controls give exactly zero exterior energy. a=.15 power circular gives exterior .19257444 vs .03070268 isotropic (initial L not held exactly fixed under anisotropy, since q scaling normalizes total energy and altered spring potential); exceeds even the old isotropic ceiling .06187988, while angular momentum changes by .39406698 maximum absolute component. Anisotropy is an investigator-selected control, not calibrated physical data. The exterior measurement excludes |x|<=10 and is stored energy, not an integrated outgoing flux. No independent spatial refinement for other profiles, full spectral measurements or laboratory validation. Profiles and coupling selected as discriminators, no fitted zeta constants, no independent CI verification.

## Exact reproduction (executed in local Python)
~~~python
import numpy as np
N=6;m=.5;beta=1.
rng=np.random.default_rng(981205)
random=np.sort(rng.uniform(.7,1.7,N))
profiles={'flat':np.ones(N)*1.2,'power':.7*(np.arange(1,N+1)**.5),'random':random}
def run(kind,theta,dx=.25,dt=.05,T=100,g=.45,anis=0):
 w=profiles[kind];w2=w[:,None]**2*np.array([1+anis,1-anis]);n=round((T+15)/dx);x=np.arange(-n,n+1)*dx
 u=np.zeros(len(x));v=np.zeros_like(u);q=np.zeros((N,2));q[:,0]=1/(np.sqrt(N)*w*np.sqrt(1+anis));p=np.zeros_like(q);p[:,0]=np.cos(theta)/np.sqrt(N);p[:,1]=np.sin(theta)/np.sqrt(N)
 S=g*np.sum(q*q);scale2=2/(1+np.sqrt(1+2*beta*S*S));q*=np.sqrt(scale2);p*=np.sqrt(scale2)
 def energy():
  field=.5*dx*(v*v+m*m*u*u);b=np.diff(u)**2/(2*dx);field[:-1]+=b/2;field[1:]+=b/2
  osc=.5*np.sum(p*p+w2*q*q,axis=1);contact=.5*beta*(u[n]+g*np.sum(q*q))**2
  return osc,field,contact
 def forces():
  b=beta*(u[n]+g*np.sum(q*q));f=-m*m*u;f[1:-1]+=(u[2:]-2*u[1:-1]+u[:-2])/dx**2;f[n]-=b/dx;f[[0,-1]]=0
  return f,-(w2+2*g*b)*q
 def L():return q[:,0]*p[:,1]-q[:,1]*p[:,0]
 l0=L();floor=np.dot(w,abs(l0));e,field,c=energy();H=e.sum()+field.sum()+c;assert abs(H-1)<1e-14
 err=0.;lerr=0.;maxout=0.;maxfloor=0.;fu,fq=forces();trace=[]
 for i in range(round(T/dt)):
  v+=dt*fu/2;p+=dt*fq/2;u+=dt*v;q+=dt*p;fu,fq=forces();v+=dt*fu/2;p+=dt*fq/2
  if (i+1)%round(1/dt)==0:
   e,field,c=energy();total=e.sum()+field.sum()+c;err=max(err,abs(total-H));lerr=max(lerr,np.max(abs(L()-l0)));out=field[abs(x)>10].sum();maxout=max(maxout,out);maxfloor=max(maxfloor,np.max(w*abs(l0)-e));trace.append([i*dt,out,e.sum(),field.sum(),c])
 assert err<.003
 if anis==0:assert lerr<1e-11 and maxfloor<1e-11 and maxout<=1-floor+err+1e-12
 print(kind,round(theta,4),dx,dt,g,anis,'floor',floor,'exterior',out,'maxout',maxout,'osc',e.sum(),'Herror',err,'Lerr',lerr,'maxfloor',maxfloor,flush=True)
 return np.array([floor,out,maxout,e.sum(),err,lerr,maxfloor])
if __name__=='__main__':
 results={}
 for kind in profiles:
  for theta in [0,np.pi/6,np.pi/3,np.pi/2]:results[kind,theta]=run(kind,theta)
  assert results[kind,0][1]>results[kind,np.pi/2][1]
 for theta in [0,np.pi/2]:
  run('power',theta,dt=.025);run('power',theta,dx=.125,dt=.025);run('power',theta,g=0);run('power',theta,anis=.15)
 print('frequencies',profiles)
~~~

RESUME: P1/G1 still open. Next attempt: use rotationally invariant inter-resonator coupling q_i dot q_j or an independently specified propagating two-polarization line, so only the global charge survives. Derive when charge itself can radiate, identify the independently measurable energy/charge flux, and compare different transport preparations at equal H and global L. Do not repeat independent-charge floors as a universal spectrum claim. Manager audit requested through this owned file; no routine notification.
