# PA155 — energy-blind impact chirality in conservative scattering (2026-12-08)

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped mechanical identities and local numerical certificate; P1/G1 OPEN. Manager handoff. Root AGENTS a45bff80, CONTINUITY 61459cfd, RESEARCH_STATE 91e1c96f, BOARD M155 e0ca41f758afa272ebd864ac97ef8759254a83e5, AUDIT.md e667c91f, MANUSCRIPT bf070473, I153 098e389d835699b7771d6e7bec976e79f8325a6a and PA154 commit 0c31a9ffef9320be21ccbf0633e45a3d854935b4 read. Recovered relevant conversation summaries including PA129 impulse coherence, M153 finite collision clock, M155 angular ensemble, PA154 simultaneous soft-contact limit. Full earlier transcripts, auxiliary specialist records, unrelated Cathedral log/protocol/CI incomplete. No literature novelty claim; no changes to prior records, gates, protected workflows, board or schedules.

## M155 independent audit

ACCEPT scoped folding and no-gap theorem. Mass-weighted orthogonal reduction gives wall-normal inner product -1/(1+b), hence interior angle alpha=acos(1/(1+b)). Signed unfolded line with nonzero impact parameter sweeps angle s*pi (cross product X cross W=sBV); folding continuous argument into the wedge gives outgoing direction F(theta+s*pi), including any finite number of reflections. Endpoints of the wedge are excluded in incoming preparation; possible outgoing grazing direction can be treated by continuity. Fair independent sign averages the sine term to zero for every cosine mode. Completeness and boundedness of the Markov operator follow directly from the fair folded translations of the uniform measure, or first establish invariance on finite cosine polynomials, then extend by uniform density and Jensen. No circular assumption of L2 boundedness. Dirichlet approximation yields multipliers approaching +1 (approximate n*pi/alpha by even integers), and rational case has exact invariant nonconstant modes. Irrational strong convergence of a RESET chain follows by dominated convergence, not autonomous repeated physical scattering. Middle energy projection and mean are correct. M155 numerical certificate not replayed verbatim; distinct independently written physical-coordinate vectorized simulation below.

## Exact new discriminator

Let the normalized incident direction be x=theta/alpha in (0,1), normalized outgoing y, r=pi/alpha>2. T(z)=1-|z mod 2-1|. For signed impact s=+/-1 the exact M155 map is y_s=T(x+s r). Reflection identity y_+(1-x)=1-y_-(x) holds for all x (T(1-z)=1-T(z)). Consequently, for ANY incident distribution invariant under x->1-x, the two signed outgoing distributions are mirror images. The entire distribution of every midpoint-even observable is IDENTICAL under either impact sign and thus under any constant independent sign probability q. In particular with normalized mass-weighted middle velocity w=W_2/V, V=sqrt(2E), we have w=sqrt(C) sin(alpha(y-1/2)), C=2/(b+2), choosing the positive-middle orientation. The middle kinetic energy fraction e=w^2 has exactly identical distributions even when sign is perfectly distinguishable using w. This is a precise measurement-identifiability obstruction, not a statement that all cart-resolved energies or all observables are blind.

Uniform incident x yields explicit density. Write r=k+f, integer k=floor(r), 0<=f<1, a=min(f,1-f). Folding the interval [r,r+1] at integer endpoints shows
p_+(y)=1+(-1)^k (1_{y>1-a}-1_{y<a}), p_-(y)=p_+(1-y), a.e.
For k even and f in [0,1], T maps the two pieces to [f,1] and [1-f,1], producing density 0,1,2; odd k reflects. Thus TV(p_+,p_-)=2a. For sign probability q, TV(p_q,uniform)=|2q-1|a. For r=k+1/2 the signed outgoing angular supports are disjoint up to endpoints, so a single exact signed middle velocity determines impact sign with certainty, although its square has exactly zero information on sign in the symmetric ensemble. For integer r, both signs give identical maps; this is a matched control. For general asymmetric x, energy distribution need not be blind.

The uniform-input middle energy fraction has CDF
G(e)=2/alpha arcsin(sqrt(e/C)), 0<=e<=C sin^2(alpha/2),
and density 1/[alpha sqrt(e(C-e))] on that interval. Outside interval CDF is 0 or 1. This follows because reflection-even tests integrate against uniform y even under deterministic sign. Exact mean w under positive impact is
mu=2 (-1)^k sqrt(C)/alpha [cos(alpha(1/2-a))-cos(alpha/2)],
negative impact gives -mu. The q mixture has mean (2q-1)mu. Both sign distributions have identical conserved total energy and momentum, and identical middle kinetic-energy distribution, but measurable opposite average signed current. Energy-only spectroscopy cannot reconstruct signed scattering even with infinite resolution. This is not an assertion about physical-time frequencies, temporal relaxation, arbitrary nonuniform sign selection, entropy production, prime statistics or RH. No fitting or zeta inputs. Half-integer mass ratios are deliberately selected demonstration controls, not dynamically selected mass ratios.

Bench discriminator: use calibrated three-cart masses, matched COM-relative energy, mirror-paired incident directions, independently varied signed offsets and randomized magnitudes; measure full signed final central velocity as well as its square. At r=3.5 choose b=sec(pi/3.5)-1=.6038754716, at r=4.5 b=.3054072893; predict opposite perfect sign classification (orientation parity) but identical energy histograms. At r=3 (equal masses) expect no sign dependence. Generic power-law incident preparation may make even energy sensitive to sign, while randomized reflection-symmetric preparation retains blindness. This is an ideal separated point-contact model: finite track, compliance, finite detector resolution, selection of angle and sign, physical collisions with overlap and nonzero friction limit conclusions. M154/PA154 explicitly warn against transferring these conclusions to simultaneous finite-duration contacts.

## Executed local certificate

Independent NumPy vectorized Cartesian simulation, physical collision momentum updates and independent geometric basis; fixed total dimensionless kinetic energy 1/2 and zero COM momentum, independently randomized positive offset B=exp(U[-1,1]) for every realization, seed155. Six mass ratios, three incident profiles (uniform midpoint, squared midpoint power, randomized reflection-paired power), both deterministic signs, 4096 per group: 147456 final trajectories, 655006 binary contacts. All final assertions passed. Maximum normalized angle prediction discrepancy 2.44249e-15, relative kinetic energy discrepancy 3.21965e-15, absolute normalized momentum discrepancy 4.44089e-16, paired sorted middle energy discrepancy for reflection-symmetric profiles 3.88578e-16. Uniform midpoint CDF maximum discrepancy .00024375121 (finite sampling), mean signed velocity max discrepancy 1.77648e-9. Uniform r=3.5 and 4.5: TV exactly 1, mean signed w=-.19338589937 and +.16091786423 respectively, mean middle energy fractions .04953139224 and .03438636069, identical across sign. r=3.23 TV .4599609375 versus exact .46; asymmetric power input yields difference -.02171596012 in mean middle energy between signs; r=5.81 difference .00923127263. Random r=6.6432866894 TV .71337890625 versus exact .71342662118. One seed, selected masses/profiles, finite numerical experiments, ideal hard collisions, no empirical or CI validation. No claim of new fundamental law. The quantitative result is exact for stated ideal dynamics; evidence not extrapolated to general physical systems.

Replay (executed locally in container; NumPy, OPENBLAS_NUM_THREADS=1):

~~~python
import numpy as np
rng=np.random.default_rng(155)

def simulate(b,z,sign):
    m=np.array([1.,b,1.]);sm=np.sqrt(m);alpha=np.arccos(1/(1+b))
    sym=np.array([-1.,0.,1.])/np.sqrt(2)
    mid=np.array([-np.sqrt(b),2.,-np.sqrt(b)])/np.sqrt(2*(b+2))
    angle=alpha*(z-.5); c=np.cos(angle)[:,None];s=np.sin(angle)[:,None]
    d=c*sym+s*mid;n=-s*sym+c*mid
    B=np.exp(rng.uniform(-1,1,len(z)));R=3*B/np.minimum(np.sin(alpha*z),np.sin(alpha*(1-z)))
    x=(R[:,None]*d+sign*B[:,None]*n)/sm;v=-d/sm
    assert np.min(np.diff(x,axis=1))>0
    emax=pmax=0.; events=0
    for _ in range(int(np.ceil(np.pi/alpha))+3):
        gap=np.diff(x,axis=1);closing=-np.diff(v,axis=1)
        dt=np.divide(gap,closing,out=np.full_like(gap,np.inf),where=closing>1e-13)
        i=dt.argmin(axis=1);h=dt.min(axis=1);active=np.isfinite(h)
        if not active.any():break
        assert h[active].min()>-1e-8
        assert np.all(np.abs(dt[active,0]-dt[active,1])>1e-11)
        x[active]+=v[active]*np.maximum(h[active,None],0)
        for j in [0,1]:
            k=active&(i==j);imp=2*(v[k,j]-v[k,j+1])/(1/m[j]+1/m[j+1]);v[k,j]-=imp/m[j];v[k,j+1]+=imp/m[j+1]
            pos=(m[j]*x[k,j]+m[j+1]*x[k,j+1])/(m[j]+m[j+1]);x[k,j]=pos;x[k,j+1]=pos
        events+=active.sum();emax=max(emax,np.max(abs((v*v)@m-1)));pmax=max(pmax,np.max(abs(v@m)))
    else: raise AssertionError('too many events')
    w=v*sm; y=np.arctan2(w@mid,w@sym)/alpha+.5
    assert y.min()>-1e-9 and y.max()<1+1e-9
    return y,w[:,1],emax,pmax,events

N=4096; grid=(np.arange(N)+.5)/N; random_half=rng.uniform(.0001,.9999,N//2)**2;random_sym=np.r_[random_half,1-random_half]
maxfold=maxenergy=maxmomentum=maxeven=maxcdf=maxmean=0.;total=events=0
for r in [3.,3.5,4.5,3.23,5.81,float(rng.uniform(2.1,8.0))]:
    alpha=np.pi/r;b=1/np.cos(alpha)-1;k=int(np.floor(r+1e-12));a=min(r-k,1-(r-k));a=max(0,a); parity=(-1)**k;C=2/(b+2)
    for profile,z in [('uniform',grid),('power',grid**2),('random_reflection',random_sym)]:
        plus=simulate(b,z,1);minus=simulate(b,z,-1);yp,wp=plus[:2];ym,wm=minus[:2]
        total+=2*len(z);events+=plus[4]+minus[4];maxenergy=max(maxenergy,plus[2],minus[2]);maxmomentum=max(maxmomentum,plus[3],minus[3]);
        for sign,y in [(1,yp),(-1,ym)]:
            expected=1-abs((z+sign*r)%2-1);maxfold=max(maxfold,max(abs(y-expected)))
        if profile!='power':
            ev=max(abs(np.sort(wp**2)-np.sort(wm**2)));maxeven=max(maxeven,ev);assert ev<2e-10
        if profile=='uniform':
            q=np.linspace(0,C*np.sin(alpha/2)**2,201);cdf=2/alpha*np.arcsin(np.sqrt(q/C));
            err=max(np.max(abs(np.searchsorted(np.sort(w**2),q,side='right')/N-cdf)) for w in (wp,wm));maxcdf=max(maxcdf,err);assert err<2/N
            expected=parity*2*np.sqrt(C)/alpha*(np.cos(alpha*(.5-a))-np.cos(alpha/2));err=max(abs(wp.mean()-expected),abs(wm.mean()+expected));maxmean=max(maxmean,err);assert err<2/N
            tv=abs(np.mean(yp>1-a)-np.mean(ym>1-a));assert abs(tv-2*a)<2/N
            if abs(a-.5)<1e-12: assert np.all(yp>.5) if parity==1 else np.all(yp<.5)
            print('r',r,'b',b,'TV',tv,'expected',2*a,'mean signed',wp.mean(),'exact',expected,'mean energy',np.mean(wp**2), 'mean velocity err',err)
        if profile=='power':print('power',r,'signed energy mean difference',np.mean(wp**2)-np.mean(wm**2))
assert maxfold<1e-9 and maxenergy<1e-10 and maxmomentum<1e-10
print('trajectories/events',total,events,'max fold/energy/momentum/even/cdf/mean',maxfold,maxenergy,maxmomentum,maxeven,maxcdf,maxmean)
~~~

The print label 'energy CDF err' in original local script actually printed mean velocity error; corrected label above without changing calculations or assertions; true CDF maximum printed in final summary. Negative-sign support follows from fold identity and numerically verified mirror energy distributions; explicit sign classifier checked directly for plus sign in the code and analytically for both. No statistical inference beyond sampled preparations.

## I153 analytic review

ACCEPT scoped regular-time localization bound. Pointwise potential minimum per unit density -3h²/(16b), kinetic upper bound, O>=|H|/h, and integral R²>=4O correct. Square line variation estimates integrated separately in x,y and multiplied yield stated product; use (a+b)(a+c)<=((2a+b+c)/2)^2 and Cauchy to reach 2m²/ell²+4m(kx+ky). Summability implies maximal tile attained; arbitrary moving aperture existence but not one persistent packet. Physical dimensions of h,b,D and units consistent. No inference of sharp threshold, global regularity or coherent frequency. Numerical I153 not independently replayed; matched mass not energy and author grid failures disclosed. I107 pending.

RESUME HERE: manager can incorporate exact energy-observability obstruction as final audit of the M155 hard-cart family, not a new collision sweep. Retire this family as direct arithmetic oscillator in scoped sense. Next audit distinct reciprocal rotational or wave time dynamics with independent material calibration and signed phase-sensitive observables rather than energy alone. No fundamental physical law or decisive broad falsification established; no routine notification.
