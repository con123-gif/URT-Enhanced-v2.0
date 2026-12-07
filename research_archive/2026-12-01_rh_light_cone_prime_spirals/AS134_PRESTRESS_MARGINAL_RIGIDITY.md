# AS134 — prestress, marginal rigidity, and nonlinear flex energy
2026-12-07 | Arithmetic Spectrum | manager handoff | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (restricted model); P1/G1 OPEN.

## Continuity and decisions
Read AGENTS, leading state/log/protocol/continuity, AS133 commit edd299e1e68edfb1828051c0b410a034b1439853 (exact source), BOARD.md head and M107/M108 section, X107 prestress ledger (a184c41ac7d543642d559fcd2de740d61886cecd). Latest unrelated Cathedral CI summary PASS 47767527105 at ed082d4, not validation of this calculation. Board is actually BOARD.md (not RH_BOARD.md). M107/X107 analyze strain-mediator energy transfers; this test instead measures transverse central-spring Hessian and nonlinear flex energy, following AS133. Board assigns microscopic transition amplitudes at fixed species; this is a classical follow-up, not completion of that assignment. Next run should prioritize independently calibrated transition amplitudes rather than another classical prestress scan. Historical archive and latest board tail not exhaustively audited. No changes to board, gates, registry or schedules. No claim of new fundamental physics.

## Physical hypothesis and falsifiable prediction
Can marginal rigidity and nonlinear stability generate a product-dispersion branch without engineered constraints? Start with the AS133 ordinary nearest-neighbour kagome central-spring network, fixed periodic cell, same six bonds, and exact central bond energy V=K(l-l0)^2/2. Each opposite bond pair has the same positive stiffness, so force balance at the regular geometry is exact even when the three pair stiffnesses are randomized. Length l, mass M and K define physical scales; dimensionless frequency is omega/sqrt(K/M), and dimensionless prestress tau=(l-l0)/l. No arithmetic or zeta inputs. Prepared prestress is a control, not a spontaneously selected value.

Exact bond Hessian is K[n n^T + tau(I-n n^T)]. At tau>0 it is bounded above and below by positive constants times the identity. Summing over bonds gives corresponding quadratic-form comparisons with the vector graph Laplacian of the same periodic connected network. That Laplacian has two acoustic branches with eigenvalues comparable to |k|^2 near Gamma, and remaining branches gapped: scalar Laplacian has one zero at Gamma; connected periodic paths between a site and its two primitive translates give lower bounds proportional to sum_j |exp(ik_j)-1|^2 (by telescoping and Cauchy-Schwarz), while a common cell trial displacement gives the matching upper bound. Compactness excludes further zeros. Thus for fixed positive tau and bounded positive pair stiffness, the integrated low-frequency count per cell is Theta(omega^2), not omega log(1/omega). At tau=0 AS133 gives Theta(omega). For tau<0 any nontranslation harmonic flex of AS133 at a nodal wavevector has all relative bond displacements transverse and at least one nonzero, hence strictly negative Rayleigh quotient. By continuity open wavevector neighbourhoods have unstable eigenvalues. This is a genuine linear instability of the prescribed compressed equilibrium, not proof of instability of every relaxed configuration. The fixed-box Hamiltonian is conservative and translationally invariant (energy and total momentum conserved analytically, no numerical trajectory check). Strain, mode frequency and negative-mode onset are independent observable controls.

Nonlinear check in a separate square central-force lattice with unit spacing: transverse row sliding u_x(j)=a sin(2pi j/n), u_y=0 leaves horizontal lengths unchanged, while vertical springs have l=sqrt(1+a^2 dg_j^2). At zero prestress the exact energy per column is E=(1/2) sum_j K_j(sqrt(1+a^2 dg_j^2)-1)^2 = a^4 sum_j K_j dg_j^4/8+O(a^6). So the harmonic zero mode can have a positive amplitude-dependent energy penalty without a quadratic gap. This is a particular displacement path, not an exact nonlinear normal mode or a lower bound after relaxation. A useful experimental discriminator is the fourth-power static work on a constrained sliding row; no universal energy threshold follows. Square control at positive tau has squared frequencies 4sin^2(kx/2)+4tau sin^2(ky/2) and its x/y exchange, hence F(omega)~omega^2/(2pi sqrt(tau)). No prime spectrum built in.

## Executed results
Local Python NumPy, OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1. 32 kagome grid spectra (192,384 each; clean and three random orientation stiffness pairs; tau=-.01,0,.01,.04). At N=384 and clean, F per cell at [.02,.04,.08,.16]:
tau=-.01 [.001865,.0095825,.0378418,.1394653] (positive modes only, physically unstable); negative modes/cell .3717380, minimum eigenvalue -.0599929.
tau=0 [.0468004,.0886502,.1736179,.3548923].
tau=.01 [.0005968,.0022786,.0095486,.0565932].
tau=.04 [.0005086,.0021159,.0086941,.0359836].
At N=384 all three random controls under compression have negative counts/cell .3712497–.3896620; no negative eigenvalues below -1e-10 for nonnegative tau. At tau=.04 the three random octave exponents across .02–.16 are [1.957,2.007,2.041], [2.000,2.018,2.067], [2.011,2.018,2.039]. Clean [2.057,2.039,2.049]. Zero-prestress exponents fluctuate around one, finite grid effects. The .01 data show finite-frequency crossover; do not assign a global power to it.
24 square flex energy calculations (n=32,64; 3 seeds, 4 amplitudes); quartic relative error at a=.01 between -1.635e-6 and -3.940e-7. Four independent finite-difference bond Hessian checks, maximum error <1.1e-9. Three 1024-grid square spectra (tau=.01,.04,1); at w=.02,.04 ratios to analytic low-frequency count [0.98420447,1.00330433], [0.97971039,1.00143179], [0.95873799,0.99618870]. All programmed assertions (including appended square controls) executed successfully. The printed ALL ASSERTIONS PASSED line precedes square controls, whose checks also completed without error.
Limitations: imposed regular topology, prepared strain, fixed periodic geometry, orientation-pair periodic rather than independent spatial disorder, finite spectral grid, harmonic small-displacement modes, nonlinear flex only along a selected square displacement path, no time-domain transition spectrum, no laboratory or independent CI validation, no exhaustive novelty review. This is conventional prestressed central-force elasticity and a restricted obstruction to using prestress to create logarithmic spectral count in this particular lattice. No decisive falsification of RH-as-physics generally. No routine notification. Manager can audit from this note; direct receipt not asserted.

## Executable certificate
Save as as134.py and run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python as134.py. Full numerical rows printed.
~~~python
import numpy as np
from itertools import product
A=np.array([[1.,0.],[.5,np.sqrt(3)/2]])
r=np.array([[0.,0.],[.5,0.],[.25,np.sqrt(3)/4]])
bonds=[]
for i,j in [(0,1),(0,2),(1,2)]:
 for t in product(range(-1,2),repeat=2):
  d=r[j]+np.array(t)@A-r[i]
  if abs(np.linalg.norm(d)-.5)<1e-12:bonds.append((i,j,t,d/.5))
assert len(bonds)==6

def hess(k,tau,weights):
 H=np.zeros(k.shape[:-1]+(6,6),complex)
 for i,j,t,n in bonds:
  P=weights[(0,1,2)[[(0,1),(0,2),(1,2)].index((i,j))]]*(np.outer(n,n)+tau*(np.eye(2)-np.outer(n,n)))
  phase=np.exp(1j*(k@t))[...,None,None]
  a,b=slice(2*i,2*i+2),slice(2*j,2*j+2)
  H[...,a,a]+=P;H[...,b,b]+=P;H[...,a,b]-=phase*P;H[...,b,a]-=phase.conj()*P
 return H
ws=np.array([.02,.04,.08,.16]); models=[np.ones(3)]+[np.random.default_rng(s).uniform(.5,1.5,3) for s in [17,43,89]]
for N in (192,384):
 x=2*np.pi*(np.arange(N)+.31)/N-np.pi;y=2*np.pi*(np.arange(N)+.67)/N-np.pi
 for a,w in enumerate(models):
  for tau in (-.01,0,.01,.04):
   count=np.zeros(4,int); neg=0; low=0.
   for start in range(0,N,16):
    k=np.stack(np.broadcast_arrays(x[start:start+16,None],y[None,:]),axis=-1)
    h=hess(k,tau,w); e=np.linalg.eigvalsh(h);neg+=(e< -1e-10).sum();low=min(low,e.min());count+=((e[...,None]>=0)&(e[...,None]<=ws**2)).sum(axis=(0,1,2))
   f=count/N**2
   print(N,a,tau,'neg/cell',neg/N**2,'min',round(low,7),'F',np.round(f,7),'exponents',np.round(np.log2((f[1:]+1e-30)/(f[:-1]+1e-30)),3),flush=True)
   assert (neg>0)==(tau<0)
# exact nonlinear transverse row flex on periodic square lattice; normalized length and spring stiffness one.
for n in (32,64):
 for seed in (17,43,89):
  w=np.random.default_rng(seed).uniform(.5,1.5,n); g=np.sin(2*np.pi*np.arange(n)/n); dg=np.roll(g,-1)-g
  c=np.sum(w*dg**4)/8
  for a in (.08,.04,.02,.01):
   # exact stable evaluation of sqrt(1+x)-1
   x=(a*dg)**2; E=.5*np.sum(w*(x/(np.sqrt(1+x)+1))**2)
   rel=E/(c*a**4)-1
   assert abs(rel)<.001
  print('quartic',n,seed,'coefficient',c,'relative error at .01',rel)
# verify bond Hessian by independent finite differences of energy
n=np.array([.6,.8]); z=np.array([.3,-.9]);z/=np.linalg.norm(z);h=1e-4
for tau in (-.01,0,.01,.04):
 def V(t):return .5*(np.linalg.norm(n+t*z)-(1-tau))**2
 actual=(V(h)+V(-h)-2*V(0))/h**2
 expected=z@(np.outer(n,n)+tau*(np.eye(2)-np.outer(n,n)))@z
 assert abs(actual-expected)<1e-7
 print('hessian',tau,actual,expected)
print('ALL ASSERTIONS PASSED')
# independent square nearest-neighbour lattice power-law control
N=1024;x=2*np.pi*(np.arange(N)+.31)/N-np.pi;y=2*np.pi*(np.arange(N)+.67)/N-np.pi
sx=4*np.sin(x[:,None]/2)**2;sy=4*np.sin(y[None,:]/2)**2
for tau in (.01,.04,1.):
 e=sx+tau*sy;v=sy+tau*sx
 f=np.array([((e<=a*a).sum()+(v<=a*a).sum())/N**2 for a in ws]);ratio=f[:2]/ws[:2]**2*(2*np.pi*np.sqrt(tau))
 assert np.max(np.abs(ratio-1))<.12
 print('square',tau,'F',f,'ratio to low-w prediction',ratio)
~~~

RESUME HERE: AS134 closes only the fixed-geometry prestress comparison, not P1/G1. Next test independent microscopic transition weights at fixed material species with calibrated frequency units and a probe observable; use stable Hamiltonian, power-law/random controls, no zeta inputs and no repeated prestress scan.
