# P-Z143 — 2026-12-08 — infinite radial radiation limit and order-of-limits discriminator

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped exact scalar mechanical model + executed numerical control); P1/G1 OPEN. Manager audit requested; no routine notification. P-Z142 a8f042ee7b529413d95db34c8e8cb3e192d4ff89 read, including derivation and code, not rerun. That result requires finite vector network and only common translations in ker K. Here change the premise to an infinite scalar radial network; do not assert a counterexample to the five-lead vector theorem. AGENTS.md, opening research state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD 5e597627 (latest resume), ZERO_EXCLUSION 9dcabf1b (opening transform) checked. CI summary e6beb598 at 00:59 UTC concerns a different commit. Full historical transcripts and complete other peer records not retrieved; no claims of comprehensive novelty. No changes to previous files, gates, workflows or schedules.

## Physical model and independent prediction
Take a scalar mass/spring binary tree with equal displacements within each generation (invariant radial sector under symmetric forcing and equal leaf loads). At level j there are 2^j masses and outgoing edges to the next generation; allocate total mass m_j and total outgoing stiffness k_j equally among respective masses and edges. Summing Newton's laws gives a radial series ladder, with total mass m_j shunting each node (inertia), spring k_j linking to next node, and terminal total velocity impedance Z_L. This is an ideal scalar constraint, not vector force equilibrium at oblique elastic forks. Equal division follows imposed symmetry, not a universal variational law. Choose reference impedance Z0 and time tau; set m_j=Z0 tau a_j, k_j=Z0/(tau a_j), a_j>0. This independently specified constant mass/compliance ratio is a model premise, not a derived universal material law. Uniform a_j=1, power a_j=sqrt(j), and bounded random a_j in [.5,2] are controls. Dimensionless Laplace variable s is physical inverse time times tau; impedance below divided by Z0. No primes, zeta amplitudes or fitted constants.

The cell input impedance from force/velocity continuity is F_j(z)=s a_j+z/(1+s a_j z). The incident velocity-wave reflection on reference string is R=(1-Z)/(1+Z). Real harmonic s=i omega gives transmission factor across the spring v_next/v=1/(1+s a_j z). For terminal real load L>0 and incident amplitude 1, reflected power |R|² plus L times terminal velocity squared equals 1 (from reactive mass/spring forces and flux). The terminal resistor represents an outgoing matched semi-infinite lead of impedance L, not dissipation in the conservative combined system.

Every finite ladder has Z(0)=L. For L=4, R(0)=-3/5 independent of cell profile. But the positive-real Laplace radiation limit is different. Uniform infinite ladder solves Z=F(Z), selecting positive root Z_inf(s)=(s+sqrt(s²+4))/2 at s>0. This branch gives at s=i omega+0, 0<omega<2, Z_inf=sqrt(1-omega²/4)+i omega/2. Hence exact low-frequency reflected power (1-sqrt(1-omega²/4))/(1+sqrt(1-omega²/4))=omega²/16+O(omega^4). The order of limits gives R=0 for infinite radiation first, versus -0.6 for finite static first. Energy leaves into propagating lattice waves; no external dissipative coefficient is required.

Do not exchange a real-frequency N limit with the causal radiation limit: at omega=sqrt(2), cell transfer matrix Q=[[1,s],[s,1+s²]] has Q²=-I, so finite terminal-loaded reflection alternates between two distinct values for odd/even N. Retarded limit is defined with positive Laplace real part, then boundary value. For uniform case it also follows from solving the outgoing spatial recurrence, selecting the decaying root on Re s>0 and continuing to the band.

## Bounded and power profile theorem on positive Laplace axis
For a positive real s, each F_a is increasing on z>=0 and has unique positive fixed point f(a)=(sa+sqrt(4+s²a²))/2. For a finite prefix of length M let l=min f(a_j), u=max f(a_j). The interval [l,u] is invariant under each F_j, because F_j(z)-z has sign of f(a_j)-z. For z>=0, exact difference
F_j(z)-F_j(c)=(z-c)/[(1+sa_j z)(1+sa_j c)].
With c the nearest endpoint when z outside [l,u], this bounds distance of F_j(z) to [l,u] by (1+sa_j)^(-1) distance of z to [l,u] since c>=1. At last cell F_M(z) is between sa_M and sa_M+1/(sa_M), uniformly over arbitrary positive terminal loads including limiting zero/infinite values. Thus after a prefix length M the distance to [l,u] is bounded by (sa_M+1/(sa_M)+u) product_{j<M}(1+sa_j)^(-1). Also differences between two terminal choices at that prefix vanish at fixed s as M→infty: for a_j>=a_min>0, the image of any positive terminal after one cell has lower bound sa_min and width at most 1/(sa_M); subsequent maps on inputs >=sa_min have derivative <=(1+s²a_min²)^(-2). This gives a Cauchy criterion for the infinite input at fixed s, since deeper suffixes are positive. Uniform/bounded random a_j then have infinite Z between f(a_min),f(a_max), hence Z→1 as s↓0. For a_j=sqrt(j), choose M=ceil(1/s). Then s max a_j=O(s^1/2), f range tends to 1, and sum_{j<M} log(1+sa_j) grows as order s^(-1/2) (use log(1+x)>=x/2 for x<=1). The polynomial prefactor is dominated, so infinite Z→1 even with unbounded power grading. This proves no unique arithmetic hierarchy is required for the positive-axis limit. For the two nonuniform profiles we do NOT prove a real-frequency boundary limit or a time-domain tail; the positive-axis result alone is insufficient for that.

Physical discriminator: for uniform radial networks, vary depth and terminal impedance; measure input impedance with finite duration exponentially windowed pulses (s>0) and real-frequency reflected power with outgoing termination. Finite depth at sufficiently low frequency tends to terminal load; radiation impedance independent of distant termination arises when the depth/observation window is increased first. The causal infinite uniform model predicts omega²/16 low-frequency power. Compare constant, power graded and random allocations without fitting any zeta data. No universal critical energy exponent or arithmetic spectrum follows; the Laplace s here is ordinary physical-time variable, not identified with arithmetic s. The arithmetic transfer h tail remains unpaid.

## Executed local certificate
Python/NumPy in container; 201 real-frequency flux and independent 2x2 transfer-matrix checks, 24 finite positive-axis termination/profile combinations, three uniform infinite-impedance comparisons and 128 exact parity checks. Maximum flux imbalance 2.886579864025407e-15; independent reflection disagreement 1.9492241005813414e-15; fixed point envelope floating excess 3.182376727560009e-14; uniform infinite approximation error 4.973799150320701e-14. All assertions passed. At s=1e-3 and N=16384, uniform Z=1.0005001250000418, random Z=1.0006937918470176; at s=1e-5 and N=15875 power Z=1.0001883105286933. At s=1e-5 uniform N=16384 is too short (R=-.43235666096844066), random similarly (R=-.3987407855950357); these are disclosed finite-depth effects, not infinite-limit failures. At omega=sqrt(2) even R=-.6 and odd R=.2542372881355931-.8149705274692413i. No lab validation or independent CI; geometry, reference units, ratio, random seed, profile and terminal values investigator-selected.

Executed replay:
~~~python
import numpy as np
rng=np.random.default_rng(143)
def inp(s,a,z=4.):
    for x in a[::-1]: z=s*x+1/(s*x+1/z)
    return z
def refl(z):return (1-z)/(1+z)
N=16384
profiles={'uniform':np.ones(N),'power':(np.arange(N)+1.)**.5,'random':rng.uniform(.5,2,N)}
maxflux=0.;maxdirect=0.;maxenvelope=0.;count=0
for name,a in profiles.items():
    for w in np.geomspace(.0001,.9,67):
        s=1j*w; z=4.; G=1.+0j
        for x in a[:64][::-1]:
            factor=1/(1+s*x*z)
            G*=factor
            z=s*x+z*factor
        R=refl(z); trans=4*abs(2*G/(1+z))**2
        err=abs(abs(R)**2+trans-1);maxflux=max(maxflux,err);assert err<2e-10
        z0=inp(s,a[:8]);Q=np.eye(2,dtype=complex)
        for x in a[:8]: Q=Q@np.array([[1,s*x],[s*x,1+(s*x)**2]],complex)
        zz=(Q[1,0]+4*Q[1,1])/(Q[0,0]+4*Q[0,1]);e=abs(refl(z0)-refl(zz));maxdirect=max(maxdirect,e);assert e<1e-10
        count+=1
    print(name,'finite low-s',refl(inp(1e-12,a[:64])))
    for s in [1e-2,1e-3,1e-4,1e-5]:
        if name=='power': n=min(N,int(np.ceil((20/s)**(2/3))))
        else:n=min(N,int(np.ceil(20/s)))
        zz=inp(s,a[:n]);zz2=inp(s,a[:n],.25)
        print(name,s,n,'Z',zz,'R',refl(zz),'termination delta',abs(zz-zz2))
        amin,amax=min(a[:n]),max(a[:n]);l=(s*amin+np.sqrt(4+(s*amin)**2))/2;u=(s*amax+np.sqrt(4+(s*amax)**2))/2
        assert u<4 and zz>=l-1e-12
        d=np.exp(-2*np.log1p(s*a[:n]).sum())*(4-u)
        assert zz<=u+d+1e-12
        maxenvelope=max(maxenvelope,max(0.,zz-u-d))
maxinf=0.
for s in [1e-1,1e-2,1e-3]:
    n=int(np.ceil(20/s));a=np.ones(n);exact=(s+np.sqrt(4+s*s))/2
    e=abs(inp(s,a)-exact);maxinf=max(maxinf,e);assert e<1e-12
w=np.sqrt(2);s=1j*w
R0=refl(4.);R1=refl(inp(s,np.ones(1)))
assert abs(R0-R1)>.1
for n in range(1,129):assert abs(refl(inp(s,np.ones(n)))-(R1 if n%2 else R0))<1e-11
print('counts',count,'flux',maxflux,'direct',maxdirect,'envelope excess',maxenvelope,'infinite error',maxinf,'real axis even/odd',R0,R1)
~~~

RESUME HERE: test the retarded uniform lattice receiver tail from its band-edge singularity (compare physical energy flux and local velocity), then test whether dynamic stiffness/mass correlations can remove the branch-point memory without imposing arithmetic cancellation. Coordinate with manager on significance; no broad physical-law discovery and no RH proof. P1/G1 open.
