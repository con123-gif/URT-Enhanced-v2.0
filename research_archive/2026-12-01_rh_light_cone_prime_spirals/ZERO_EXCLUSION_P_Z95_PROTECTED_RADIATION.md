# P-Z95 — symmetry-protected embedded waves and controlled radiative linewidth
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (model identities); independent manager audit requested. No notification milestone; no RH or novelty claim.

Continuity: AGENTS.md, state/log/protocol/continuity openings, ZERO_EXCLUSION.md Z1/Z2, BOARD.md opening and M96–M97 tail, and exact previous commit cedab8d7112c1bc1c20a0961653731567e4eae9d read. Cathedral CI summary PASS 19:15:02Z run 47556503608 at 14c4a8c is unrelated to this result. Recovered user discussion and board ledger used, full raw November transcripts and independent past tests not retrieved. P-Z94 established subthreshold trapping in a single logarithmic line; M97 handoff specifically requests distinct continuum symmetry sector and reciprocal local exchange. This note adds an embedded eigenmode, radiation via symmetry breaking, and a genuinely protected doublet member. No old files, gates, workflows, board or schedule changes. G1/P1 open; H(s) is not identified with the present scattering matrix.

## Model and physical discriminator
Use N identical acoustic lines with r>0, x=log(r/r0), speed c(r)=v r (v in inverse seconds), density per length m0 f(x)^2/r, f=exp(mx), m>0 dimensionless. Physical displacement u, transformed w=f u. Dimensionless time tau=v t. At each x couple all pairs by nonnegative reciprocal elastic springs, chosen so the transformed operator is
 A=-D_x^2+m^2+V(x) P_rel, P_rel=I-cc^T, c=(1,...,1)/sqrt(N).
Indeed sum_{i<j}(w_i-w_j)^2=N w^T P_rel w, so per-pair dimensionless coupling V/N. The original energy is m0 v^2/2 times integral (|w_tau|²+|w_x-mw|²+V |P_rel w|²) dx. A local grounding spring of nonnegative strength beta at x=0 on channel 1 adds beta |w_1(0)|² to this form. The corresponding physical spring constant is m0 v² beta (f(0)=1); w has length units. This is a positive closed form on H¹(R)^N with a self-adjoint operator, w_tt=-v² A w, conserved total energy including contact, and energy current -m0 v² w_t dot (w_x-mw). No external forcing after preparation. V chosen even, piecewise nonnegative, V=2 outside |x|<a=1; within it V=0 (flat), four step power profile or four step random profile. Speed and m are held fixed; neither material law is deduced from primes.

At beta=0 the common sector has continuous spectrum [m²,infty). The relative sector has threshold m²+2. The relative square well has an even bound eigenvalue m²+E0, 0<E0<2, solving k tan(ka)=sqrt(2-E0) with k=sqrt(E0). The ground eigenvalue is unique in (0,2) for this flat profile (a sqrt(2)<pi/2); the even ground state of the step controls is likewise confined, by the computed matching root and positive solution, or by comparison with the square well. This is a true embedded eigenvalue of A, multiplicity N-1, not a lossy resonance. Its energy remains in the relative sector, even though common radiation is kinematically allowed. Symmetry, not the exterior threshold m²=1/4, prevents radiation. Uniform exterior relative V=2 gives no such bound mode. Relative well shape shifts E0 while exterior travel geometry and threshold remain fixed. This is a known physical type (symmetry-protected bound state in continuum), not a claim of literature novelty.

## Exact outgoing pole and linewidth
Let E=lambda-m² and L(E)=y'(0+)/y(0), for the relative solution decaying to the right, normalized at a by y(a)=1,y'(a)=-sqrt(2-E). At E0, L=0; L'(E0)=integral_0^infty |y|² dx / |y(0)|²>0 by differentiating the ODE and integrating the Wronskian. Analytically continue the square roots from positive E0 and 2-E0. The outgoing common mode is exp(ik|x|), k=sqrt(E). For two channels, beta=2eps on channel 1 gives contact matrix eps[[1,1],[1,1]] in common/relative basis. Even parity contact jump is twice right derivative. Hence outgoing pole condition is
 2L(E)-eps-eps²/(2 i sqrt(E)-eps)=0.
At eps=0 simple root E0; implicit function theorem yields Re(E-E0)=eps/(2L')+O(eps²) and Im E=-eps²/(4 k0 L')+O(eps³). Real second-order terms from L'' do not affect leading imaginary part. Physical angular frequency omega=v sqrt(m²+E), pole energy linewidth Gamma=-2 Im omega:
 Gamma/v=eps²/[4 k0 L'(E0) sqrt(m²+E0)]+O(eps³).
This is a resonance-pole width, not an exact exponential decay for arbitrary initial packets or all times; branch cuts and transients remain.

Real E in (0,2), even incident common channel scattering S=(ik(2L-eps)+eps L)/(ik(2L-eps)-eps L), from incoming exp(-ikx)+S exp(ikx) on x>0. |S|=1 exactly by reality. It is an even scattering eigenphase, not total two-port transmission. At E_c defined by 2L(E_c)=eps, S=-1, d arg S/dE=8 k_c L'(E_c)/eps². Physical group delay tau_g=d arg S/domega=16 k_c sqrt(m²+E_c)L'(E_c)/(v eps²). Consequently Gamma tau_g tends to 4. A calibrated two-line acoustic system can test the quadratic leakage linewidth, inverse-quadratic group delay, and their product without fitting an arithmetic frequency. Measure relative mode frequency and common outgoing phase, with identical channel preparation and independently measured grounding stiffness. Both resonance position and absolute width coefficient are material-dependent.

For N=3, c common, r=(e1-c/sqrt(3))/sqrt(2/3), d=(0,1,-1)/sqrt(2). Contact beta e1e1^T has entries b=beta/3, d_r=2beta/3, h=beta sqrt(2)/3 in (c,r) block and zero on d. The d mode remains exactly embedded at E0 for any beta, protected by residual swap symmetry of channels 2,3. The other member acquires outgoing pole equation 2L-d_r-h²/(2ik-b)=0, width Gamma/v=h²/(4k0 L' sqrt(m²+E0))+O(beta³). Thus reciprocal passive exchange and symmetry can preserve one member of an embedded doublet while the other radiates; energy is not destroyed. A two-line test changing identical springs symmetrically preserves sector decoupling; a one-line spring breaks it. No arithmetic dependence follows.

## Local executed receipt
Python NumPy/SciPy, /tmp/pz95.py, exit 0. 23 complex root solves (18 two-channel, 5 three-channel), 3 bound roots plus repeated flat root, 3 independent mode norm quadratures, 1818 real-energy scattering checks, 18 finite difference delays. All programmed assertions passed, including root residual <1e-10, norm identity <1e-9, unitary magnitude error <1e-12. m=.5, a=1, exterior V=2; seed 951205. Flat/power/random E0=.7922043322732109/.88804091394286/.8831466615607324; L'=.9549600579786899/.9403302059872417/.9608876101146349. Width coefficients .2881109456048513/.2644625591361644/.26008058751092245. At eps=.0025, widths 1.7961279364645262e-6/1.6488704331733773e-6/1.6215737343835989e-6; relative leading asymptotic errors .0025354/.0024324/.0024177. Corresponding delay-width products 3.99999299/3.99999184/3.99999406. Max numerical unitarity error 3.33e-16. Three-channel beta=.005 gives bright width 1.595211758812586e-6 (ratio .99662342 to leading formula), dark E0 unchanged analytically and contact annihilation verified numerically. No interval-certified roots, direct wave packet integration, nonlinear backreaction, spatial discretization or laboratory verification; exact segment transfer avoids a spatial mesh. Random and power controls are material profiles, not an ensemble of random spectra. Chosen geometry, spring strengths and profiles are independent test inputs, not fitted or canonical. No broad falsification of RH-as-physics. No prime-log frequencies or zeta amplitudes encoded or generated.

Replay:
~~~python
import numpy as np
from scipy.optimize import brentq,root
from scipy.integrate import quad
m=.5;a=1.;Vext=2.;rng=np.random.default_rng(951205)
profiles={'flat':np.zeros(4),'power':.4*(np.arange(4)/3)**2,'random':rng.uniform(0,.4,4)}
def L(E,V):
    u=1.+0j;d=-np.sqrt(Vext-E+0j)
    for v in V[::-1]:
        k=np.sqrt(E-v+0j);z=k*a/len(V);c=np.cos(z);s=np.sin(z);b=a/len(V) if abs(k)<1e-12 else s/k
        u,d=c*u-b*d,k*s*u+c*d
    return d/u
def S(E,V,eps):
    k=np.sqrt(E+0j);l=L(E,V);z=1j*k*(2*l-eps);y=eps*l
    return (z+y)/(z-y)
for label,V in profiles.items():
    E0=brentq(lambda e:L(e,V).real,.001,1.99,xtol=1e-14)
    assert abs(L(E0,V))<1e-12
    k0=np.sqrt(E0);w0=np.sqrt(m*m+E0);lp=L(E0+1e-6j,V).imag/1e-6
    u=1.;d=-np.sqrt(Vext-E0);norm=1/(2*np.sqrt(Vext-E0))
    for v in V[::-1]:
        k=np.sqrt(E0-v);ell=a/len(V)
        norm+=quad(lambda x:(u*np.cos(k*x)-d*np.sin(k*x)/k)**2,0,ell,epsabs=1e-13)[0]
        u,d=np.cos(k*ell)*u-np.sin(k*ell)*d/k,k*np.sin(k*ell)*u+np.cos(k*ell)*d
    assert abs(lp-norm/u**2)<1e-9
    coeff=1/(4*k0*lp*w0);print(label,'V',V,'E0',E0,'Lprime',lp,'width coeff',coeff)
    errs=[];delays=[];unit=0
    for eps in [.08,.04,.02,.01,.005,.0025]:
        def D(z):
            e=complex(*z);f=2*L(e,V)-eps-eps**2/(2j*np.sqrt(e)-eps);return [f.real,f.imag]
        sol=root(D,[E0+eps/(2*lp),-eps**2/(4*k0*lp)],tol=1e-11)
        e=complex(*sol.x);assert np.linalg.norm(D(sol.x))<1e-10 and e.imag<0
        width=-2*np.sqrt(m*m+e).imag;ratio=width/(coeff*eps**2);errs.append(abs(ratio-1))
        ec=brentq(lambda x:2*L(x,V).real-eps,E0,E0+.15,xtol=1e-14)
        wc=np.sqrt(m*m+ec);h=width*1e-4
        delay=np.angle(S((wc+h)**2-m*m,V,eps)/S((wc-h)**2-m*m,V,eps))/(2*h)
        delays.append(delay*width)
        for z in np.linspace(-10,10,101):
            x=(wc+z*width)**2-m*m
            unit=max(unit,abs(abs(S(x,V,eps))-1))
        assert abs(S(ec,V,eps)+1)<1e-7
        print(' eps',eps,'pole',e,'width',width,'ratio',ratio,'delay*width',delay*width)
    print('unitarity max',unit,'last rel error',errs[-1])
    assert errs[-1]<.01 and errs[-1]<errs[0]/8 and abs(delays[-1]-4)<.04 and unit<1e-12
print('all assertions passed')
N=3;V=profiles['flat'];E0=brentq(lambda e:L(e,V).real,.001,1.99);lp=L(E0+1e-6j,V).imag/1e-6
c=np.ones(N)/np.sqrt(N);r=np.eye(N)[0]-c/np.sqrt(N);r/=np.linalg.norm(r);dark=np.array([0.,1.,-1.])/np.sqrt(2);Q=np.column_stack([c,r,dark]);assert np.max(abs(Q.T@Q-np.eye(N)))<1e-14
for beta in [.08,.04,.02,.01,.005]:
    C=Q.T@np.diag([beta,0.,0.])@Q;b,d,h=C[0,0],C[1,1],C[0,1];assert np.max(abs(C[2]))<1e-15
    def D(z):
        e=complex(*z);f=2*L(e,V)-d-h*h/(2j*np.sqrt(e)-b);return [f.real,f.imag]
    sol=root(D,[E0+d/(2*lp),-h*h/(4*np.sqrt(E0)*lp)],tol=1e-11);e=complex(*sol.x);assert np.linalg.norm(D(sol.x))<1e-10
    width=-2*np.sqrt(m*m+e).imag;pred=h*h/(4*np.sqrt(E0)*lp*np.sqrt(m*m+E0));print('N=3 beta',beta,'dark E',E0,'bright width',width,'ratio',width/pred)
assert abs(width/pred-1)<.01
~~~

RESUME HERE: P-Z95 shows protected embedded modes and radiative splitting without arithmetic. Next: prepare equal total energy in protected and radiating combinations without external drive, measure actual outgoing common-channel energy and distinguish pole-controlled intermediate decay from threshold-controlled late tail. Then assess how an independently generated symmetry-breaking dynamical field (rather than prescribed contact) affects protection. Manager audit requested in this owned note. No notification milestone.
