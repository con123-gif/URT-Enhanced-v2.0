"""OCT28 equilibrium obstruction to autonomous pump depletion.
2026-12-08T142704Z; scoped exact theorem and local sampling certificate.
Reproduce: OPENBLAS_NUM_THREADS=1 python -u certificate.py (Python 3, NumPy, SymPy).
Independent CI and red-team review pending.

Native action: docs/CATHEDRAL_MULTIPLATONIC_INTERACTING_FIELD_ACTION_2026-10-28.md
Git blob 05b1a061552207185794f1603b7dab247694d765, verified on recovered source.
Consider homogeneous classical Lorentzian continuation with assumed canonical
kinetics, dimensionless units, constant shell mode and unsourced flat modes removed.
Native shell x has 11 active real coordinates, history y3,y5 four each via U_h,
stiffnesses 18,16. Write h_j=P_j(Cx)^2, f3=h3, f5=g*h5 for any real gain g.
The original action inserts Delta, so exposing g is a diagnostic generalization,
not a derivation of g. No target rail, experiment, or q enters the calculation.
NOV7 has distinct portal and kinetics and is outside the theorem.

H = |p|^2/2 + V2(x) + sum_j[mu_j|y_j-f_j/mu_j|^2/2+c_j|f_j|^2]
where V2=x^T L x/2, c3=2/9,c5=7/32, mu3=18,mu5=16.
Completion of the square is exact. Set u_j=y_j-f_j/mu_j while retaining original
momenta: a unit Jacobian change of integration variables, not a claimed canonical
transformation. The Hamiltonian separates into x and 27 quadratic variables
(8 shifted history coordinates +19 momenta). L on mean-zero x and the positive
quartic coefficients ensure compact energy sublevels. Including additional
independent confined oscillators does not change the per-coordinate identities.
Unconstrained flat positions must not be included in an unnormalizable measure.

THEOREM for every E>0 or classical Gibbs temperature T>0:
Let brackets denote uniform Liouville microcanonical measure delta(E-H)
normalized by its surface density Omega(E), or Gibbs equilibrium.
Define Theta=Vol(H<=E)/Omega(E)>0 or Theta=T, respectively.
In either measure <z partial_z H>=Theta, by integration by parts in Cartesian
coordinate z: integrate partial_z(z 1_{H<=E}) or partial_z(z exp(-H/T)).
Hold u,p fixed when differentiating x. Shifted-history sign symmetry gives
<u_j dot f_j>=0. Therefore <|p_j|^2>=4 Theta for each hidden quartet and
 A3=<|y3|^2>=4 Theta/18+<|f3|^2>/18^2,
 A5=<|y5|^2>=4 Theta/16+<|f5|^2>/16^2.
The x virial is 2<V2>+4(c3<|f3|^2>+c5<|f5|^2>)=11 Theta.
Every term is nonnegative, so
 2/9 <= A3/Theta <= 25/96,
 1/4 <= A5/Theta <= 67/224,
 and 24/49 <= A5/(A3+A5) <= 603/1051.
The history kinetic ratio of mean squares is 1/2 exactly. For fixed finite g,
the harmonic low-energy or low-temperature limit of the displacement ratio
is 9/17 (f quadratic; its squared expectation is higher order in energy/T).
The bounds hold also for normalized mixtures of these equilibrium measures
with finite moments and positive averaged Theta. No pump energy or gain makes
the equilibrium ratio near zero. This is a ratio of ensemble squared-norm
means, NOT an instantaneous fraction average or a quantum occupation.
If an ergodic trajectory samples the uniform shell its infinite-time ratio
of averages obeys the bound; ergodicity itself is unproved. Prior dark periodic
and parity-invariant solutions and g=0 decoupling preclude a universal
ergodicity assumption. Volume preservation on compact energy sublevels rules
out a lower-dimensional universal attracting set with positive-volume basin,
not mixing or relaxation of reduced observables. The result does not exclude
all nonthermal measures, open reservoirs, quantum occupations or NOV7.

Numerical control: uniform 38-dimensional quadratic energy shell proposal
has x-marginal proportional to (E-V2)^(27/2-1); the rejection probability below
corrects this by the native quartic term. Conditional remaining quadratic
radius gives Rao-Blackwell moments without explicitly sampling y,p.
12 controls, 160000 independent proposals each; energy, gain, seed selected
only for testing. Exact assertions and finite-sampling diagnostics separate.
No time evolution or mixing test in this run.

Provenance: STATE.md dd68baf057d534da9f1b36a4f01bb2ca747f2c00,
leading RESEARCH_STATE.md 91e1c96fdf5cc470174397d83fde377bc05685fd,
AGENTS a45bff80c17a9ffcfe344ffd61366806e726226d,
compute protocol 4107762f38fb4e83a1fdc84644a709bf345456b4;
public manager 141634Z report blob 447eba3f4851400054eecf69b6f1405cd478c044.
Prior control-law run 132514Z commit 9eacdd9099e8e5aca4f2a23eeae8189858c271a1
established seed-dependent selective amplification, not invariant measures.
Seven named Dec 8 packages recovered and relevant reports read, including
native exchange and charge; NOV7 blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348
also checked. Read sibling energy exchange, source interactions, manager and
prior control checkpoints. Library title search missed; listing recovered;
sibling energy-exchange public REPORT.md lookup 404, private checkpoint read.
Historical retrieval not exhaustive; full archive/CI/lab not rerun.
No original source or RH modifications. No physical gate closed.
Next: derive nonthermal measure or autonomous replenishment/escape from
primitive q and moving contacts; do not fit a seed, gain, or bath temperature.
Neither reverse rate nor absolute electromagnetic coupling derived.
"""
from fractions import Fraction as F
from itertools import combinations, product
import numpy as np
import sympy as s

# Original OCT28 shell and hidden face operators, no target coupling or rail.
phi=(1+s.sqrt(5))/2
v=[s.Matrix(p) for p in ([(0,a,b*phi) for a,b in product((-1,1),repeat=2)]+[(a,b*phi,0) for a,b in product((-1,1),repeat=2)]+[(a*phi,0,b) for a,b in product((-1,1),repeat=2)])]
E={ij for ij in combinations(range(12),2) if s.simplify((v[ij[0]]-v[ij[1]]).dot(v[ij[0]]-v[ij[1]]))==4}
f=[t for t in combinations(range(12),3) if all(e in E for e in combinations(t,2))]
assert (len(E),len(f))==(30,20)
C=s.Matrix(20,12,lambda i,j:int(j in f[i])); L=5*s.eye(12)-s.Matrix(12,12,lambda i,j:int(tuple(sorted((i,j))) in E))
Lf=s.Matrix(20,20,lambda i,j:3 if i==j else -int(len(set(f[i])&set(f[j]))==2))
Ph=s.eye(20)-C*(C.T*C).inv()*C.T
P3=Ph*(5*s.eye(20)-Lf)/2; P5=Ph*(Lf-3*s.eye(20))/2
assert L.rank()==11 and L*s.ones(12,1)==s.zeros(12,1)
for p,mu in [(P3,3),(P5,5)]:
    assert p*p==p and p.T==p and s.trace(p)==4 and Lf*p==mu*p and p*C==s.zeros(20,12)
assert P3*P5==s.zeros(20)
a,b=F(1,4)-F(1,36),F(1,4)-F(1,32)
lo3,lo5=F(4,18),F(4,16)
hi3=lo3+F(11,4*18**2)/a; hi5=lo5+F(11,4*16**2)/b
lower=lo5/(lo5+hi3); upper=hi5/(hi5+lo3)
assert (a,b,lower,upper)==(F(2,9),F(7,32),F(24,49),F(603,1051))
print('exact ranks 11,4,4; c3,c5:',a,b)
print('exact normalized squared-amplitude bound:',lower,upper)
print('exact kinetic ratio 1/2; free low-energy displacement ratio 9/17')

# Importance-rejection sampler of actual fixed-energy surface, not a trajectory.
# Shift y by source/mu. Remaining quadratic variables: 8 shifts + 19 momenta.
# Project a uniform 38-dimensional quadratic shell onto 11 x coordinates.
# Rejection corrects its residual-energy power for native quartic source.
cf,lf,p3,p5=[np.array(z,dtype=float) for z in (C,L,P3,P5)]
w,U=np.linalg.eigh(lf); assert w[0]<1e-12 and w[1]>0
B=U[:,1:]/np.sqrt(w[1:]); rng=np.random.default_rng(20261208)
N=160000
for energy in [0.1,3.,30.]:
    for g in [0.,0.5,1.,2.]:
        Z=rng.normal(size=(N,38)); Z*=np.sqrt(2*energy)/np.linalg.norm(Z,axis=1)[:,None]
        x=Z[:,:11]@B.T; v2=np.sum(Z[:,:11]**2,axis=1)/2
        z=(x@cf.T)**2; h3=z@p3; h5=z@p5
        s3=np.sum(h3*h3,axis=1); s5=g*g*np.sum(h5*h5,axis=1)
        v4=float(a)*s3+float(b)*s5
        remain=energy-v2-v4
        prob=np.maximum(0,remain/(energy-v2))**12.5
        keep=rng.random(N)<prob; assert keep.sum()>1000
        th=2*remain[keep]/27
        d3=4*th/18+s3[keep]/18**2; d5=4*th/16+s5[keep]/16**2
        ratio=d5.mean()/(d3.mean()+d5.mean())
        vir=(2*v2[keep]+4*v4[keep])/(11*th.mean())
        err=abs(vir.mean()-1)
        # This is a finite-sample diagnostic, not the exact bound's proof.
        assert float(lower)<ratio<float(upper) and err<0.035
        print(f'E={energy:4g} g={g:3g} accepted={keep.sum():6d}/{N} ratio={ratio:.9f} virial_relerr={err:.6g}')
print('All exact and sampling assertions passed.')

# Actual local stdout (original code body, before adding proof and stdout):
# exact ranks 11,4,4; c3,c5: 2/9 7/32
# exact normalized squared-amplitude bound: 24/49 603/1051
# exact kinetic ratio 1/2; free low-energy displacement ratio 9/17
# E= 0.1 g=  0 accepted=159451/160000 ratio=0.529363430 virial_relerr=0.000367111
# E= 0.1 g=0.5 accepted=159453/160000 ratio=0.529366485 virial_relerr=0.00072109
# E= 0.1 g=  1 accepted=159391/160000 ratio=0.529375465 virial_relerr=0.000736285
# E= 0.1 g=  2 accepted=159070/160000 ratio=0.529411772 virial_relerr=0.000546487
# E=   3 g=  0 accepted=146104/160000 ratio=0.528145745 virial_relerr=8.04918e-06
# E=   3 g=0.5 accepted=145310/160000 ratio=0.528230173 virial_relerr=0.000190885
# E=   3 g=  1 accepted=143269/160000 ratio=0.528498906 virial_relerr=0.000169301
# E=   3 g=  2 accepted=135189/160000 ratio=0.529456095 virial_relerr=0.000666272
# E=  30 g=  0 accepted= 85710/160000 ratio=0.522890087 virial_relerr=0.00233684
# E=  30 g=0.5 accepted= 82937/160000 ratio=0.523662695 virial_relerr=0.000852506
# E=  30 g=  1 accepted= 74957/160000 ratio=0.525448990 virial_relerr=0.00342303
# E=  30 g=  2 accepted= 54348/160000 ratio=0.530323431 virial_relerr=0.00266192
# All exact and sampling assertions passed.
