# P-G61 — 2026-12-04 — finite-width well restores edge gain only in a resonance window

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped linearized scalar model; P1/G1 OPEN. Manager handoff. Preflight: root AGENTS.md 8db0201d, state cb6b54a1, log 8b070977, protocol ca67d897, continuity 61459cfd, PRIME_GEOMETRY c633efb8, BOARD 4aa689d6 (M61), PG60 commit 4bfd4e3785e0825defed52104755a30d6d2cd30b checked. PG60 derived delta-layer local trace suppression and a real gap shift at bare edge. This run tests finite static layer width and a different symmetry representation, as requested. Prior conversation excerpts available; full historical transcripts and auxiliary archive inventory incomplete. No old gates, workflows, peer files or schedules changed.

## Native reciprocal model with finite static width
Keep PG60 energy, mechanical zero-mean constraint, complex scalar and units (x=z_phys/R, t=ct_phys/R), replacing the static axial operator by
H_n=-d_x^2+mu^2+n^2-V 1_{|x|<a}, V>0, a>0.
The mechanical coupling remains the central thin sheet -g integral q(theta,t)|u(0,theta,t)|^2 dtheta/(2pi). This is a finite-width static guiding layer with a local central deformation, not a fully distributed moving interface. Reciprocal PDE and energy conservation follow exactly as in PG60, with dynamic derivative jump -2gq u(0); at ±a the field and derivative match. No global nonlinear stability claimed.

Let b=a sqrt(V), choose the normalized even ground state f(x)=P cos(y x/a) inside, P cos(y) exp(-kap(|x|-a)) outside, y in (0,min(b,pi/2)), y tan y=sqrt(b^2-y^2)=kap a. Then
P^(-2)=a(1+sin(2y)/(2y))+cos(y)^2/kap.
Choose mu>kap>0, m positive integer with E=m^2-kap^2 in (0,1), pump u=A f(x) exp(i m theta-i wa t), wa=sqrt(mu^2+E), G=g A. Its intensity is angularly constant, so q=0 is exact under the mean constraint. Bare mechanical frequency om=edge=wa-mu>0. The angular m perturbation has both wave sidebands n=2m,0. No pump amplitude is fitted to primes.

## Exact local impedance and parity discriminator
For axial inverse decay length s=sqrt(mu^2+n^2-w^2), Re s>0, set Q=sqrt(V-s^2), C=cos(Qa), S=sin(Qa). The right decaying Jost solution normalized at a has f(a)=1, f'(a)=-s, hence f(0)=C+s S/Q, f'(0)=Q S-s C. Symmetrize to solve the delta forcing, using derivative jump -1. The exact local Green trace is
R(s)=(C+s S/Q)/[2(s C-Q S)].
The expression is independent of the sign of Q, with removable sin(Qa)/Q at Q=0. It includes the even bound states and continuum; odd states have zero central overlap. For positive real frequency w above the n=0 continuum edge, k=sqrt(w^2-mu^2), use s=-ik. Independently matching even cosine interior to standing waves of asymptotic amplitude 1/sqrt(pi) yields
|f_k(0)|^2=k^2/[pi(k^2 cos^2(qa)+q^2 sin^2(qa))], q=sqrt(V+k^2),
J(w)=|f_k(0)|^2/k=(2/pi) Im R(-ik).
The even normalization is delta(k-k') on the whole line for k>0. The density vanishes as k for fixed generic b with sin b nonzero. If b=j pi, j positive integer, a bounded non-L2 even zero-energy solution cos(sqrt(V)x) joins to constants outside. Then J~1/(pi k) and R(s)=1/(2s)+O(1). At b=(j+1/2)pi an odd threshold resonance exists but does not couple to the central receiver: J still vanishes as k. Thus even within one physical geometry the singularity is representation/receiver dependent, not a universal energy criticality.

## Exact linearized instability, both sidebands
For om=edge and z near edge define s=sqrt(mu^2-(wa-z)^2), z=edge+delta(s), delta=s^2/(mu+sqrt(mu^2-s^2)). Upper sideband inverse decay s_u=sqrt(mu^2+4m^2-(wa+z)^2). The exact characteristic equation is
D(z)=om^2-z^2-2G^2 P^2 [R(s_u)+R(s)]=0.
It follows by the same reciprocal linearization as PG60, with f(0)=P replacing sqrt(kap). At the edge s_u^2=4kap^2+4mu edge>kap^2, so the upper trace is analytic nearby (no bound poles). For b=j pi, multiply D by the analytic lower trace denominator; its zero at s=0 is simple. The expansion of D times s gives
s D=-edge*s^3/mu-G^2 P^2+O(s^5+G^2 s).
Define s0=(mu G^2 P^2/edge)^(1/3). In scaled variable s=s0 Y the limiting characteristic is Y^3+1=0. The three simple roots persist by the analytic implicit function theorem (or uniform convergence and Rouche). Two have Re Y>0, exp(±i pi/3); one has Re Y<0 and is nonphysical. For the upper complex root, Re s>0 and Im z>0, giving an exponentially growing mode with L2 axial profile. Its growth rate is
Im z ~ sqrt(3)/(4mu) (mu G^2 P^2/edge)^(2/3).
Physical rate is c/R times this expression. Gain scales as |G|^(4/3), not the regular |G|^2 perturbative law. The other physical root is the conjugate lower-frequency-sheet partner of the analytic determinant in s; the growing root alone suffices to establish instability. No claim of exhaustive global stability.

## Detuning crossover (independent physical prediction)
Fix kap, mu, m, vary b near j pi by changing a and V subject to ground-state calibration above. Let L=sqrt(V) tan b, and consider the controlled limit G->0 with L/s0=ell fixed. Uniformly on bounded Y, R has numerator tending to cos(b), and denominator 2 cos(b)[s-L+O(s^2)] near resonance. Multiplying the exact D by that denominator, normalizing by -2 cos(b) edge*s0^3/mu, gives
Y^3-ell Y^2+1+o(1)=0.
Here smooth geometry dependence makes P and s0 vary consistently. For ell real the discriminant is 4ell^3-27. A negative real root r always satisfies r<ell (since r^2(r-ell)=-1). If ell<ell_c=(27/4)^(1/3), the other two roots form a conjugate pair with positive real part (ell-r)/2, one producing positive growth. If ell>ell_c, two positive real simple roots persist on the physical sheet and produce gap frequencies, so no growing root emerges from this edge in this scaling limit. The negative root is nonphysical. At ell=ell_c the repeated root requires a higher-order expansion; no assertion there. No roots at the eliminated denominator for simple scaled roots because Y=ell is not a cubic root. This is a local root classification only. Fixed nonresonant b outside the scaling window is not classified by this limit; generic spectral density suppression alone does not fix the real shift.

The physical measurement is a two-parameter scan of independently calibrated static well depth/width and pump amplitude while ring frequency follows the independently measured bare continuum edge. Measure the central even and odd channel impedance before pumping; measure the growth exponent and axial sideband spatial decay after excitation. Predicted singular gain width in L is O(|G|^(2/3)), and exact even-resonance growth O(|G|^(4/3)). Odd resonance, generic and randomized well depths have regular central density. This distinguishes a tuned threshold resonance from a generic critical-energy law. The fractional exponents follow branch-point scattering and are not specific to primes or RH. Background threshold-resonance literature, not novelty proof: https://link.springer.com/article/10.1007/s00033-025-02597-5 and https://qm.qft.org/mathematical-qm/threshold-phenomena/ (general threshold concepts; the derivation above is direct one-dimensional matching). Pump, scalar constitutive model, center-sheet receiver, geometry and control values were investigator-selected. Losses, pump depletion, full-width mechanical coupling, nonlinear stability and laboratory validation remain open. No logarithmic spectrum or prime selection emerged.

## Executed certificate
Python/NumPy/SciPy in local container, OPENBLAS_NUM_THREADS=1. Six angular labels including prime/composite, randomized E and mu offset, seven scaled detunings (-2,-1,0,1,1.5,2.2,3), three refinement sizes, three roots each: 378 roots. Max absolute scaled root discrepancy .01791353744329749 (leading asymptotic), max scaled determinant residual 1.0405809291187002e-12; original unmultiplied D normalized residual asserted <1e-7. 240 independent continuum normalization/Green comparisons, including exact even resonance, odd resonance, fixed generic and randomized depths; maximum relative density discrepancy 6.661338147750939e-16, max normalization discrepancy 6.661338147750939e-16. At finest size resonant gain ratios to leading formula [1.0000000137548684,1.0000000446255155,1.0000000418116857,1.0000001297567647,1.0000005664709062,1.000000466929404]. All assertions passed. No time integration or measured conservation claim; conservation analytic. These are numerical root checks, not rigorous interval certification. No CI or independent audit claim.

Exact executed script (save as pg61.py):
~~~python
import numpy as np
from scipy.optimize import brentq,root
rng=np.random.default_rng(611204)

def well(b,kap):
    y=brentq(lambda y:y*np.tan(y)-np.sqrt(b*b-y*y),1e-12,min(b,np.pi/2)-1e-12)
    a=np.sqrt(b*b-y*y)/kap; V=(b/a)**2
    P2=1/(a*(1+np.sin(2*y)/(2*y))+np.cos(y)**2/kap)
    return a,V,P2

def trace_parts(s,a,V):
    q=np.sqrt(complex(V-s*s));c=np.cos(q*a);t=np.sin(q*a)
    return c+s*t/q, 2*(s*c-q*t)

def R(s,a,V):
    n,d=trace_parts(s,a,V);return n/d

maxerr=maxres=maxdensity=maxjump=0.;N=0; sample=[]
for m in [2,3,4,6,8,9]:
    E=rng.uniform(.25,.75);kap=np.sqrt(m*m-E);mu=kap+rng.uniform(.6,1.4);wa=np.sqrt(mu*mu+E);edge=E/(wa+mu)
    for ell in [-2.,-1.,0.,1.,1.5,2.2,3.]:
      for h in [.004,.001,.00025]:
        a0,V0,P0=well(np.pi,kap);s0=h/a0
        b=brentq(lambda b:np.sqrt(well(b,kap)[1])*np.tan(b)-ell*s0,np.pi-.1,np.pi+.1,xtol=1e-14) if ell else np.pi
        a,V,P2=well(b,kap);G=np.sqrt(s0**3*edge/(mu*P2))
        L=np.sqrt(V)*np.tan(b);assert abs(L/s0-ell)<1e-9
        def fun(y):
            s=s0*y;delta=s*s/(mu+np.sqrt(complex(mu*mu-s*s)));z=edge+delta
            su=np.sqrt(complex(mu*mu+4*m*m-(wa+z)**2));num,den=trace_parts(s,a,V)
            D0=-delta*(2*edge+delta)-2*G*G*P2*R(su,a,V)
            return (D0*den-2*G*G*P2*num)/(2*edge*s0**3/mu)
        pred=np.roots([1.,-ell,0.,1.]);got=[]
        for p in pred:
            rr=root(lambda x:[fun(complex(*x)).real,fun(complex(*x)).imag],[p.real,p.imag],tol=1e-10)
            y=complex(*rr.x);s=s0*y;delta=s*s/(mu+np.sqrt(complex(mu*mu-s*s)))
            err=abs(y-p);res=abs(fun(y));maxerr=max(maxerr,err);maxres=max(maxres,res)
            assert err<.09 and res<1e-8
            su=np.sqrt(complex(mu*mu+4*m*m-(wa+edge+delta)**2));D=-delta*(2*edge+delta)-2*G*G*P2*(R(su,a,V)+R(s,a,V))
            assert abs(D)/(edge*s0*s0/mu)<1e-7
            got.append((y,delta));N+=1
        physical=[(y,d) for y,d in got if y.real>0]
        assert len(physical)==2
        if ell< (27/4)**(1/3):assert max(d.imag for y,d in physical)>0
        else:assert max(abs(d.imag) for y,d in physical)<1e-10
        if ell==0 and h==.00025:
            gain=max(d.imag for y,d in physical); ratio=gain/(np.sqrt(3)*s0*s0/(4*mu));sample.append(ratio)
    for b in [np.pi,np.pi/2,2.4,rng.uniform(1.8,2.8),rng.uniform(3.3,3.7)]:
      a,V,P2=well(b,kap);ks=np.geomspace(1e-5/a,1e-3/a,8);dens=[]
      for k in ks:
        q=np.sqrt(V+k*k);amp2=k*k/(np.pi*(k*k*np.cos(q*a)**2+q*q*np.sin(q*a)**2))
        J=amp2/k;actual=2/np.pi*R(-1j*k,a,V).imag
        maxdensity=max(maxdensity,abs(actual/J-1));dens.append(J)
        A=np.sqrt(amp2);val=A*np.cos(q*a);der=-A*q*np.sin(q*a)
        maxjump=max(maxjump,abs(np.pi*(val*val+(der/k)**2)-1))
      slope=np.polyfit(np.log(ks),np.log(dens),1)[0]
      assert abs(slope-(-1 if b==np.pi else 1))<.001
assert maxdensity<1e-9 and maxjump<1e-10
print('roots',N,'max y error',maxerr,'max scaled determinant residual',maxres,'max density relative discrepancy',maxdensity,'max normalization residual',maxjump,'resonant gain ratios',sample)
~~~

Manager handoff: audit the half-bound parity selection and cubic discriminant, and the physical sheet assignment. PG60 suppression is conditional on no visible threshold resonance, not an intrinsic continuum law. RESUME: replace central sheet by a smooth full-width reciprocal coupling and test whether the overlap with the resonant state vanishes under an actual translation or thickness deformation; compare odd and even representations, without arbitrary receiver placement. No fundamental RH-related discovery or decisive falsification of broader hypothesis; no user notification.
