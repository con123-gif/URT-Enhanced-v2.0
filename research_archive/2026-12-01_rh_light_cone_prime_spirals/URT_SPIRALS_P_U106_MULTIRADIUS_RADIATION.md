# P-U106 — screened orbital rotation: unequal-radius radiation obstruction
6 Dec 2026. Manager handoff; independent audit requested. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped outgoing-field result; P1/G1 OPEN. Preflight AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD f420bad6 M118 tail (screened nonlocal orbital rotation assignment), URT_SPIRALS bf50a2e6, ARITHMETIC_SPECTRUM e3034a7c, U105 889d496, U95 8e190f4, U96 ce08250, U9 c692b9e. Cathedral CI PASS b4f402f 16:15:34Z predates experiment. Historical commit search after initial calculation recovered U27 2431140979fd4d20f0e547d89e7ba1d50664da27: its common-radius radiation obstruction and multipole threshold were ALREADY established; initial calculation below is independent REVIEW/AGREE, not new. U27 specifically excludes unequal radii, which motivates the new extension below. Z99 ce93637 internal vector line charge ceiling is distinct. Incomplete full historical/auxiliary retrieval; no claim of priority. No changes to prior notes, gates, registry, workflows or schedules.

## Hypothesis and derivation
Can distinct radial orbits cancel all propagating harmonics of a finite-speed screened medium, overcoming the common-radius U27 obstruction? Real linear field u_tt-Delta u+mu²u=rho in two dimensions, length L, time L/c, gap frequency c mu/L; physical field energy/flux units fixed by kinetic normalization. Sources are signed rigid Gaussian profiles of common width s rotating at prescribed angular frequency O around origin, radii R_i, phases alpha_i, charges q_i, all center speeds O R_i<1. Point limit s=0 also works for far-field power. Merge exactly coincident centers and drop zero combined charges; static central sources do not contribute. At least one nonzero off-axis source assumed. No primes or zeta amplitudes; no autonomous circular trajectory claimed.

For m O>mu, k_m=sqrt((m O)^2-mu²), outgoing harmonic amplitude proportional to A_m=sum_i q_i exp(-i m alpha_i) J_m(k_m R_i) exp(-s² k_m²/2). U27 energy flux P_m=m O |A_m|²/2; also follows from retarded Fourier response Im[(k²+mu²-(mO+i0)²)^(-1)]=pi delta(k²+mu²-(mO)²), integrated over the radial momentum shell with measure d²k/(2pi)^2 and real field positive/negative frequency factor two. Below gap no outgoing flux; at opening m>=1 power tends to zero. Outgoing angular charge per unit time is P_m/O by helical symmetry. For an isolated reciprocal system positive flux must be supplied by energy and angular momentum from the source/near field; prescribed motion is not such an autonomous calculation.

New unequal-radius result: let R=max nonzero rotating radii, v=O R<1. For integer m>=1, J_m(x)>0 on 0<x<m: it starts positive/increasing and (x J_m')'=(m²/x-x)J_m>0 up to any putative first zero. Set y=x J_m'/J_m, z=sqrt(m²-x²). Then x y'=m²-x²-y². Near zero y=m-x²/[2(m+1)]+O(x^4)>z=m-x²/(2m)+O(x^4). At a first crossing y=z inside (0,m), y'=0 while z'<0, incompatible with crossing from above. Thus y>=sqrt(m²-x²). Integration over k_m r to k_m R for 0<r<R gives
J_m(k_m r)/J_m(k_m R) <= (r/R)^(m sqrt(1-v²)).
For r=0 ratio is zero. Consequently after dividing A_m by the common Gaussian factor and J_m(k_m R), inner rings contribute exponentially vanishing terms, whereas the outer ring contributes C_m=sum_(R_i=R) q_i exp(-i m alpha_i). Its Cesaro mean square tends to sum outer q_i²>0 because angles are distinct modulo 2pi; off-diagonal geometric sums divided by sample length vanish. Hence |C_m| does not tend to zero and the normalized amplitude cannot vanish on every sufficiently large m. In fact infinitely many propagating harmonics have nonzero amplitude. This extends U27 to arbitrary finite concentric radii with common form factor as specified, not to arbitrary extended material or changing profiles. No universal flux lower bound, lifetime or stability law. Exclusions: continuous uniform ring, different widths/form factors with zeros, variable angular speeds, internal dynamics, incoming radiation, other mediator equations. Strictly periodic isolated finite-energy rigid rotating sources of this kind cannot sustain outgoing flux without replenishment. This follows from ordinary scalar wave dynamics, not RH.

## Executed local certificate
Python NumPy/SciPy in container, baseline run and expanded replay. Initial review: ten equal/opposite-position positive-pair speed cases, asymmetry and algebraic form-factor controls, 30 independent discrete temporal Fourier checks against Bessel formula, harmonic cutoff 80/160 checks, five random asymmetry strengths, four quadrupole threshold points, three radius controls. All assertions passed. At O=.12,.2,.49,.5,.51,.7, equal-pair total powers 1.69388e-27,1.76155e-14,2.41906e-5,3.03414e-5,4.44798e-5,.005638724; nonzero below first quadrupole opening because higher harmonics. At O=.5+d, d=1e-3..1e-6, quadrupole P/d²=.06503348,.06482333,.06480233,.06480023; slopes 2.00140565,2.00014070,2.00001407. Five random charge imbalances gave m3 power/a²=2.71461254e-9 at O=.34. Golden radius .6 phi compared with .6 sqrt2 and .6 at O=.49 gives power .001124394,.000379540,.0000241906; no special protection; changing radius also changes speed so not a matched-velocity control. These are U27 review results; absolute Fourier agreement tolerance 2e-14 does not validate relative accuracy of very small lines. Form-factor control (1+(s k)^2/2)^(-1) is a generic positive algebraic Fourier profile, not derived microphysics.

New extension: 12 seeded arrays, outer pair opposite charges at R=.9, O=.34, five signed inner sources at random radii .2-.8 and angles. m=4..80. Largest observed Bessel ratio divided by analytic upper bound .9850291265. For m>=51 odd, minimum |normalized A_m|=1.9986244906; even m>=50 max .0024433932 (outer moment cancels there). All 12 arrays satisfied analytical ratio bound at all sampled orders and each high odd amplitude >1.98. This observable tests whether destructive interference persists across multiple radial channels. A laboratory scalar-wave analog could measure harmonic-resolved outward power after independent calibration of gap, radius and common form factor. High-order signals may be too weak to resolve; normalized amplitudes are not absolute power. No time-domain solution, reciprocal radiation reaction, rigorous numerical interval bounds, experimental data or autonomous golden/prime spectrum. Parameters and seeds investigator selected. Initial duplication discovered by historical search after execution; preserved and classified review, not counted as discovery.

Executable source (extract fence, OPENBLAS_NUM_THREADS=1 python u106.py):
~~~python
import numpy as np
from scipy.special import jv

def power(O,R=.6,s=.2,mu=1.,a=0.,M=80,kind='gauss'):
    m=np.arange(1,M+1); w=m*O; k=np.sqrt(np.maximum(w*w-mu*mu,0))
    f=(1+a+(1-a)*(-1.)**m)*jv(m,k*R)
    form=np.exp(-.5*(s*k)**2) if kind=='gauss' else (1+(s*k)**2/2)**-1
    return np.where(w>mu,w/2*(f*form)**2,0.)

def direct(O,R=.6,s=.2,mu=1.,a=0.,M=30,N=2048):
    t=np.arange(N)*2*np.pi/N; m=np.arange(1,M+1); w=m*O; k=np.sqrt(np.maximum(w*w-mu*mu,0))
    b=np.exp(-1j*k[:,None]*R*np.cos(t)); rho=(1+a)*b+(1-a)*b.conj()
    f=np.mean(rho*np.exp(1j*m[:,None]*t),axis=1)*np.exp(-.5*(s*k)**2)
    return np.where(w>mu,w/2*abs(f)**2,0.)

def main():
    for O in [.12,.2,.26,.34,.49,.5,.51,.55,.7,1.02]:
        p=power(O); q=power(O,a=.1); z=power(O,kind='power')
        print('omega',O,'equal',p.sum(),'m_peak',np.argmax(p)+1,'asym',q.sum(),'power',z.sum())
        assert p.sum()>0 and np.all(p[::2]==0)
    for R in [.4,.6,.8]:
        for O in [.26,.49,.51,.7,1.02]:
            for a in [0.,.13]:
                p=power(O,R=R,a=a,M=30);q=direct(O,R=R,a=a)
                assert np.max(abs(p-q))<2e-14
                p80=power(O,R=R,a=a,M=80);p160=power(O,R=R,a=a,M=160)
                assert abs(p80.sum()-p160.sum())<1e-12*max(p160.sum(),1e-30)
    rng=np.random.default_rng(106)
    for a in rng.uniform(-.3,.3,5):
        p=power(.34,a=a); ratio=p[2]/a**2
        print('random a',a,'m3/a²',ratio)
        assert abs(ratio-power(.34,a=.2)[2]/.04)<1e-15
    d=np.array([1e-3,1e-4,1e-5,1e-6]); v=np.array([power(.5+x)[1] for x in d]); print('quadrupole scaling',v/d**2,'slopes',np.diff(np.log(v))/np.diff(np.log(d)))
    assert np.all(abs(np.diff(np.log(v))/np.diff(np.log(d))-2)<.01)
    for R in [.6,.6*(1+np.sqrt(5))/2,.6*np.sqrt(2)]:
        print('radius',R,'power at .49',power(.49,R=R).sum())
    print('assertions passed')
if __name__=='__main__':main()

def multiring():
    rng=np.random.default_rng(1061); m=np.arange(4,81); O=.34; k=np.sqrt((m*O)**2-1); R=.9
    worst=0.; minodd=10.; maxeven=0.
    for trial in range(12):
        r=rng.uniform(.2,.8,5); ph=rng.uniform(0,2*np.pi,5); q=rng.uniform(-1,1,5)
        outer=jv(m,k*R); ratios=jv(m[:,None],k[:,None]*r)/outer[:,None]
        bound=(r/R)**(m[:,None]*np.sqrt(1-(O*R)**2))
        worst=max(worst,np.max(ratios/bound)); assert np.all(ratios<=bound*(1+1e-12))
        C=1-(-1.)**m+np.sum(q*np.exp(-1j*m[:,None]*ph)*ratios,axis=1)
        odd=(m>=51)&(m%2==1); even=(m>=50)&(m%2==0)
        minodd=min(minodd,min(abs(C[odd])));maxeven=max(maxeven,max(abs(C[even])))
        assert min(abs(C[odd]))>1.98
    print('multiring 12 controls max ratio/bound',worst,'min odd norm',minodd,'max even norm',maxeven)
if __name__=='__main__':multiring()
~~~

Manager: audit Riccati bound and outer-ring Cesaro argument; U27 common-radius result unchanged. Next avoid another rigid radiative sweep, investigate autonomous deformable packets with causal mediator and matched energy/angular momentum, but search U9–U96 and manager rotor/field notes before running; no claim that such a model has not yet been tried. No new fundamental discovery or decisive broader falsification; no notification.