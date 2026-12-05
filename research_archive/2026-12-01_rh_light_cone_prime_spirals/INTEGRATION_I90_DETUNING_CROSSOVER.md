# P-I90 — passive crossed-link edge detuning crossover (2026-12-05)

Status: analytical candidate and executed local checks, pending independent manager audit; P1/G1 OPEN. No claim of literature novelty. Prior sources: I89 blob fca84e69129a1948a46418e56a11c06a9b59d069, commit 9072b4a4566fc352589f388f270aa18a1e05b625; BOARD M90 ba6aae03acf2f806162f9ac55a3959e87dc2b005 accepts the matched I89 result and requests detuning robustness. Manuscript e3706fc59f1373ffda7932a3a063113d50568ff3, OBLIGATIONS f1b44be5ee2c7b0fa229a4c16d5741637a84dc4b (tail reviewed). AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd inspected, state/log/protocol excerpts only. CI summary 638b0bf1, run 47519576291 at 699ac67 predates I90. Historical conversation excerpts and earlier I89 record recovered, not full historical transcript or exhaustive archive. Separate RH lane; do not modify Cathedral registry, gates or queue.

## Physical prediction

Continue I89 positive same-rail spring and crossed-rail inerter architecture, reference mass and stiffness units, E=omega^2, z=E-Delta. Contact weights a_j>0 on fixed finite support, A=sum a_j, native cutoff Delta>0, mu>0, kappa=Delta mu+b>0. The exact I89 source mass-metric spectral transform is m=(g^2 mu^2 Q+N^2/F)/q, q=1+g mu A, N=q-g mu j Q, F=z-h A-j^2 Q, h=g(b-mu z), j=g(2 Delta mu+b+mu z), Q=a^T(I-h G diag(a))^-1 G a. Free full-line lead G=c r^|i-j|, c=1/sqrt(z(z-4)) with c~1/z, r=(2-z+sqrt(z(z-4)))/2. Positive M and K guarantee unit positive initial-source energy spectral measure. No zeta, primes or logarithmic spectrum are built into these equations.

Let D=(2 Delta mu A)^2/2, C=D^(2/3). Choose finite real scaled mismatch delta via b=delta C g^(1/3)/A and z=C g^(4/3) w. This is an imposed family of detunings to measure sensitivity, not spontaneous parameter selection. On compact subsets of the upper half-plane, h=O(g^(4/3)), hG=O(g^(2/3)), Q=A^2 c+O(1) since G=c 11^T+O(1) on fixed support, and hG^2=O(1). Therefore C g^(4/3) m tends to

    M_delta(w)=1/(w-delta+1/sqrt(-w)).

The same limit holds locally off [0,infinity) and its simple real negative pole. With t=sqrt(-w)>0, t^2+delta=1/t has exactly one solution because t^2+delta-1/t is strictly increasing from -infinity to infinity. The pole is -t^2; its weight W=1/(1+1/(2t^3)). Positive-axis density is sqrt(x)/(pi[x(x-delta)^2+1]). No atom at zero because M_delta(w)=O(sqrt(-w)); the sole negative pole is simple. The limit is a Stieltjes transform of a positive probability: each rescaled finite-g transform is such, the limit retains the sign, and iY M_delta(iY)->1 as Y->infinity. Analytic inversion on the positive real axis gives the indicated continuous density, with no other singular support except the checked edge and pole. Thus continuum weight 1-W, and weak convergence follows from transform convergence plus unit mass; local analytic root and residue convergence and local positive-cut density convergence imply compact exhaustion of all remaining weights. No assumption of absence of extra finite-g poles. No general spatial flux completeness theorem.

As delta increases, t decreases and W decreases strictly; the matched split 2/3:1/3 is a single crossover point, not protected by positivity or rail symmetry. At large positive delta, t~1/delta and W~2/delta^3; at large negative delta, t~sqrt(-delta) and 1-W~1/(2(-delta)^(3/2)). These are limits of the limiting law, not interchangeable with the fixed physical mismatch g->0 limit. If b is a continuously distributed fabrication error with a density bounded by B near zero, probability of |delta|<=d is at most 2 B d C g^(1/3)/A for sufficiently small g. For a continuous density at zero the leading coefficient is 2 f(0) d C/A; this does not require assuming a Gaussian or a particular error distribution. Therefore high-precision threshold preparation becomes less probable as links weaken unless the ratio has a native locking mechanism. Physical units: all shifts in E multiplied by reference stiffness/mass; measure b via independent spring/inertance calibration. Predicted curve can be tested through source-velocity excitation and normalized energy-mode spectroscopy at several g, with intentionally signed mismatch and fixed support, not just tuning until a split is seen. Compare random, power-law, golden and uniform profiles with measured A. Finite size must exceed the bound-mode localization length, which scales as g^(-2/3) for fixed delta. This is ordinary one-dimensional band-edge physics, no arithmetic selector or RH identification.

## Executed numerical receipt

Local OPENBLAS_NUM_THREADS=1 python /tmp/i90.py, exit 0. Eight independently selected geometries, five signed scaled detunings, three g values. 120 bound-pole solves, 120 independent derivative comparisons, 480 complex scaled-resolvent checks, 40 limiting-density quadratures. Limiting ledger max discrepancy 3.51496610e-13. At delta=-4,-1,0,1,4, bound weights .949797333,.822991177,.666666667,.388508008,.029004248 respectively; continuum complements. At g=1e-4,1e-6,1e-8, maximum relative root errors .806336434,.157083828,.0329954652; absolute weight errors .0227321640,.00437290075,.000916090364; max scaled transform errors .0773490456,.0172358013,.00373597931. Max relative derivative disagreement 6.06868844e-9. All programmed assertions passed. Large coarse-g root error explicitly retained; convergence is slow for positive delta and negative b at larger g; no uniform-in-delta theorem. Only limiting density integrated, not finite-g entire continuum. No lab, interval-certified quadrature or independent CI replay. Random profiles are controls, not native Cathedral matrices. All inputs selected for the test; no fitted constants or measured arithmetic values.

Exact replay:
~~~python
import numpy as np
from scipy.linalg import solve
from scipy.optimize import brentq
from scipy.integrate import quad
rng=np.random.default_rng(901205)
phi=(1+np.sqrt(5))/2
profiles=[np.ones(1),np.ones(4),1/np.arange(1,5),phi**-np.arange(4)]+[rng.uniform(.2,2,4) for _ in range(4)]
profiles=[a/a.sum()*A for a,A in zip(profiles,[1,.8,1.2,1,.7,.9,1.3,1.5])]
Delta=1.25;mu=1.
def calc(z,g,a,b):
    A=a.sum(); q=1+g*mu*A;k=Delta*mu+b;h=g*(b-mu*z);j=g*(k+Delta*mu+mu*z)
    z=complex(z);s=np.sqrt(z)*np.sqrt(z-4);c=1/s;r=(2-z+s)/2
    dist=abs(np.arange(len(a))[:,None]-np.arange(len(a))[None,:]); G=c*r**dist
    Q=a@solve(np.eye(len(a))-h*G*a[None,:],G@a,assume_a='gen');F=z-h*A-j*j*Q;N=q-g*mu*j*Q
    return F,N,Q,q
err=np.zeros((3,4));limerr=0.;count=0;rows=[]
for a in profiles:
 A=a.sum();D=(2*Delta*mu*A)**2/2;C=D**(2/3)
 for delta in [-4.,-1.,0.,1.,4.]:
  t=brentq(lambda t:t*t+delta-1/t,1e-5,10);W=1/(1+1/(2*t**3))
  # x=y^2 removes the threshold square root; numerical integral is independent of residue formula
  ac=quad(lambda y:2*y*y/(np.pi*((y*y-delta)**2*y*y+1)),0,np.inf,epsabs=1e-12,epsrel=1e-11)[0]
  limerr=max(limerr,abs(ac+W-1));
  if a is profiles[0]: rows.append((delta,t,W,ac))
  for i,g in enumerate([1e-4,1e-6,1e-8]):
   scale=C*g**(4/3);b=delta*C/A*g**(1/3);assert Delta*mu+b>0
   z=brentq(lambda z:calc(z,g,a,b)[0].real,-scale*max(2*t*t,10),-scale*min(.2*t*t,.01),xtol=1e-25)
   F,N,Q,q=calc(z,g,a,b);der=calc(z+1e-24j,g,a,b)[0].imag/1e-24;weight=(N*N/(q*der)).real
   step=abs(z)*1e-4;fd=(calc(z+step,g,a,b)[0]-calc(z-step,g,a,b)[0]).real/(2*step)
   err[i,:3]=np.maximum(err[i,:3],[abs(z/(-scale*t*t)-1),abs(weight-W),abs(fd/der-1)])
   for w in [-2+1j,.1+.5j,2+.2j,4+1j]:
    F,N,Q,q=calc(scale*w,g,a,b);m=scale*(g*g*mu*mu*Q+N*N/F)/q;pred=1/(w-delta+1/np.sqrt(-w));err[i,3]=max(err[i,3],abs(m-pred))
   count+=1
print('cases',count,'resolvents',4*count,'limit integrals',len(profiles)*5,'ledger',limerr)
print('detuning, normalized root sqrt, bound, continuum',rows)
print('errors per g: root rel, weight abs, derivative rel, scaled transform abs',err)
assert limerr<1e-10 and max(err[:,2])<1e-6
assert np.all(err[-1,[0,1,3]]<err[0,[0,1,3]]) and max(err[-1,[0,1,3]])<.04
~~~

RESUME HERE: manager audit compact Stieltjes convergence and detuning distribution statement. Next derive a native mechanically locked spring/inertance ratio or independently generated intersector transfer without enforced ratio. Do not repeat this sweep. No fundamental discovery or decisive falsification of broader hypothesis; no user notification. Prior research and schedules unchanged.
