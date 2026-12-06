# PSI105 — parity-sensitive Diophantine resonance widths in a reciprocal three-port junction
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic model; local numerical experiment executed. P1/G1 OPEN. Manager handoff, no substantial fundamental discovery notification.

Preflight: root AGENTS, opening RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL; BOARD through P-M117 (logarithmic count vs conservative junction multiplicity), main SPIRAL_INTERACTIONS tail, exact PSI104 commit 0269e9dcb64143e019cce2f269ffbb369fa33c44; CI summary 1f9948cc (14:58:29Z, prior native checks only). Recovered conversation summaries include Nov30 prescribed prime resonators and Dec5 spring-chain dark states/quadratic width, plus prior fixed-delay counting obstruction. Those are not new discoveries. Distinct target here is a parity-restricted lifetime exponent, its exact independent dwell observable, and a rational/irrational gap contrast in one unchanged conservative junction. Full historical transcripts and auxiliary records not exhaustively recovered. Background topological graph resonances are known, e.g. Gnutzmann, Schanz, Smilansky, https://arxiv.org/abs/1212.4682 ; no literature novelty claim. No old project/gate/workflow/registry/schedule changes.

## Local physical model
Equal wave impedances, one semi-infinite lead and two lossless finite reflecting stubs, ideal massless Kirchhoff junction with scattering S=2 J_3/3-I_3 (J_3 all ones). This is real symmetric orthogonal, conserving power flux; terminal reflection +1 (e.g. free end for displacement waves). Independently calibrated round-trip times tau_1,tau_2>0, physical time, s inverse seconds. S_00=-1/3, c=(2/3,2/3)^T, B=[[-1,2],[2,-1]]/3. For incoming lead a, internal outgoing b, returning Zb with Z=diag(z_j), z_j=e^(-s tau_j), we have b=c a+B Z b and outgoing lead R a= -a/3+c^T Z b. No input after preparation for decay measurements. Orthogonality gives exact flux balance |a|²+||Zb||²=|Ra|²+||b||². Time-domain stored traveling-wave energy is the sum of the integrals of outgoing history power over round-trip intervals; its derivative equals input minus output lead power. Real-frequency Z unitary implies |R|=1 away from removable dark points. No primes or zeta amplitudes enter.

Direct inverse yields D=det(I-BZ)=1+(z1+z2)/3-z1 z2/3; b1/a=(2/3)(1+z2)/D, b2/a=(2/3)(1+z1)/D; R=N/D, N=(-1+z1+z2+3z1 z2)/3. Internal characteristic zeros cannot occur in Re(s)>0 by strict contraction of BZ. On imaginary axis equality of norms in b=BZb requires Zb in antisymmetric eigenspace of B (eigenvalue -1, other eigenvalue 1/3). Then b is also antisymmetric, with both components nonzero, and z1=z2=-1. Conversely these phases give a nonradiating internal mode. D=N=0 implies z1+z2=-2 and z1 z2=1, hence z1=z2=-1. All other characteristic zeros are genuine external poles. At exact dark points an internal preparation can persist but the one-port scattering pole cancels; cannot infer internal spectrum from reflection alone.

## Near-dark analytic width and independent energy observable
Write tau1=tau0, tau2=alpha tau0, measure s and frequencies in units 1/tau0, T=1+alpha. For positive odd integers q,p choose omega_c=pi(q+p)/T and delta=pi(p-alpha q)/T; then omega_c-q*pi=delta, alpha omega_c-p*pi=-delta. At s=i omega_c+x,
D=1-[exp(-x-i delta)+exp(-alpha x+i delta)+exp(-T x)]/3.
At (x,delta)=(0,0), D_x=2T/3>0, D_delta=0. Analytic implicit function gives unique nearby pole x(delta)=-delta²/(2T)+O(delta³). Conjugation x(-delta)=conj(x(delta)) implies kappa=-Re x=delta²/(2T)+O(delta⁴), positive for small nonzero delta. Imaginary shift is O(delta³). Physical amplitude width kappa/tau0; energy ringdown time tau0/(2 kappa) for this pole. No inference about uniform single-exponential response to arbitrary preparation.

At real omega_c and nonzero delta (mod 2pi), D=2(1-cos delta)/3 and R=1. Direct inverse yields |b1/a|²=|b2/a|²=csc²(delta/2). Stored energy divided by incident power, in physical seconds, is tau0 T csc²(delta/2) (sum the two round-trip propagation energies). Thus a perfectly reflecting port can hide enormous internal energy; measured amplitude width times dwell in consistent units tends to 2 as delta->0. This is not inferred from peak reflectance. At delta=0 no steady excitation of the dark mode by the lead; the large-dwell limit is nonuniform in preparation time. Passive loss, finite bandwidth and phase precision cut off the ideal divergence.

## Delay-ratio classification and arithmetic limitations
For rational alpha=p0/q0 in lowest terms: if both odd, there are exact dark modes at odd multiples of q0*pi/tau0. If either even, no exact dark mode. All phases are periodic in omega with period 2pi q0 in dimensionless units. Compactness of one period, continuity of D, and absence of imaginary-axis zeros then give a strictly positive pole-width gap for this rational opposite-parity system. This does not assert an arbitrary-state exponential energy bound without semigroup analysis. For irrational alpha, odd q=2m+1 gives dense alpha q modulo 2 (irrational rotation); there exist arbitrarily large odd q with alpha q arbitrarily close to odd p. The local pole construction therefore yields arbitrarily small widths despite zero exact dark modes. No universal nontrapping gap follows from reciprocal power conservation.

For alpha=phi, |p²-pq-q²|>=1 for integers p,q>0, and factoring gives |p-phi q| >= 1/|p+q/phi|. For near odd pairs, denominator <=sqrt(5)q+1. Hence the near-dark widths are bounded below by c/q² for sufficiently small mismatch, and along consecutive Fibonacci pairs q=F_n,p=F_(n+1) with n=1 mod 3 they attain that order because both odd and |p-phi q|=phi^(-n). Along that subsequence q² kappa -> pi²/[10(1+phi)^3] (~0.05500142). This lower bound covers all sufficiently narrow high-frequency poles: if widths approach zero, compactness of the phase torus and the norm argument force both phases close to -1, so one can choose odd p,q and reduce to the same unique local root near omega_c. Thus kappa>=c/(1+|Im s|)^2 for narrow poles in this golden system. Not a universal exponent: sqrt(2) also has odd/odd Pell pairs p²-2q²=-1 (starting 1,1, multiply p+q sqrt(2) by 3+2sqrt(2)); the norm gives matching lower bound and q² kappa -> pi²/[16(1+sqrt(2))³] (~0.0438382). A contrasting ideal Liouville ratio alpha=1+2 sum_(n>=2)3^(-n!) has odd/odd approximants at q=3^(n!), p=q+2 sum_(j=2)^n q/3^(j!), with 0<alpha-p/q=O(q^(-n-1)). It is irrational: if rational with fixed denominator b, a distinct fraction p/q differs by at least 1/(b q), contradicted for large n. Its widths have subsequences O(q^(-2n)), faster than any fixed inverse power. Ratio is deliberately specified as a mathematical control, not a material prediction or independently selected geometry. The physical wave equations generate a resonance comb with lifetime variation controlled by the measured delay ratio; these parity approximants are not prime statistics or logarithmic temporal eigenfrequency counting. No golden universality, and no RH implication.

Experiment design: two equal-impedance stubs and one lead with independently measured lengths and wave speeds; calibrate terminal reflection, phase and attenuation, excite with broadband pulses or a local source, measure internal ringdown and narrowband stored energy using calibrated probes. Compare rational odd/odd, rational opposite-parity and incommensurate ratios; then scan frequency for near-dark pairs without fitting the exponent. Predict the kappa*dwell product 2 in small mismatch regime, the rational parity gap distinction in ideal limit, and inverse-square lower envelope for badly approximable ratios such as phi and sqrt(2). A finite experiment cannot prove irrationality or asymptotic gaplessness, and Liouville precision is not realistic. Source-free decay is a distinct measurement from steady forcing used to calibrate dwell. The massless nondispersive idealization is investigator-selected and untested in the laboratory.

## Executed local certificate
Python mpmath 180 decimal digits and NumPy, seed 105. 50 complex pole roots, 3505 direct frequency/flux samples, exact rational parity and 10 Fibonacci identity checks. All programmed assertions passed. Maximum absolute sampled power balance residual 1.4210854715202004e-14. For |delta|<.001 maximum relative width vs leading term error 2.452098205128171e-8. Golden q=13,55,233,987,4181,17711 yielded q² kappa .0551283843,.0549939483,.0550018143,.0550013970,.0550014215,.0550014202. sqrt2 q=5741 gave .0438381996. Random finite-decimal control a=1.77437580024139 q=31 gave q² kappa .00708865386; a=2.0923137979331323 q=17603 gave 2.39001695; a=1.2870565099019613 q=7 gave .00178434768. Random controls are finite decimals, technically rational; no asymptotic irrationality claim. Liouville truncated evaluation n=2,3,4 gave q=9,729,282429536481, widths .000273134808606,1.19397327634e-17,4.42668756078e-92. These extremely small numbers are ideal high-precision numerical roots, not physical measurements or interval error enclosures; the convergent series was truncated at 6!, with error negligible at the chosen working precision. The complex root calculation uses the centered phase expression to avoid large absolute-frequency cancellation. No full time-domain simulation, no laboratory validation or independent audit, no CI replay.

Executed replay (output formatting abbreviated):
~~~python
import mpmath as m
import numpy as np
m.mp.dps=180
pi=m.pi
phi=(1+m.sqrt(5))/2
rt=m.sqrt(2)
li=1+2*sum(m.mpf(3)**(-m.factorial(n)) for n in range(2,7))
rng=np.random.default_rng(105)
randoms=[m.mpf(str(x)) for x in rng.uniform(1.2,2.1,3)]
def calc(a,q,p):
    T=1+a; delta=pi*(p-a*q)/T
    f=lambda x: -(m.expm1(-x-1j*delta)+m.expm1(-a*x+1j*delta)+m.expm1(-T*x))/3
    x=m.findroot(f,(-delta**2/(2*T),-delta**2/(2*T)*(1+m.mpf('.01'))),tol=m.mpf('1e-165'),verify=True)
    k=-m.re(x); pred=delta**2/(2*T)
    z1=-m.exp(-x-1j*delta); z2=-m.exp(-a*x+1j*delta)
    N=(-1+z1+z2+3*z1*z2)/3
    dwell=T/m.sin(delta/2)**2
    assert k>0 and abs(f(x))<m.mpf('1e-155') and abs(N)>0
    assert abs(k/pred-1)<5*delta**2
    assert abs(k*dwell-2)<20*delta**2
    return delta,k,k/pred,k*dwell,abs(N)
def records(a,limit=20001):
    best=m.inf; out=[]
    for q in range(1,limit,2):
        p=2*int(m.nint((a*q-1)/2))+1
        d=abs(a*q-p)
        if d<best: best=d;out.append((q,p))
    return out
maxunit=0; count=0; maxsmall=0
for name,a in [('golden',phi),('sqrt2',rt)]+[(f'random{i}',a) for i,a in enumerate(randoms)]:
    rec=records(a); print(name,'a',float(a),'record pairs',rec)
    for q,p in rec:
        d=pi*(p-a*q)/(1+a)
        if abs(d)>.15: continue
        d,k,r,prod,N=calc(a,q,p); count+=1
        if abs(d)<.001: maxsmall=max(maxsmall,float(abs(r-1)))
        print(' q,p',q,p,'delta',float(d),'k',float(k),'q2*k',float(q*q*k),'k/pred',float(r),'kdwell',float(prod))
    for w in np.linspace(.01,100,701):
        z=np.exp(-1j*w*np.array([1.,float(a)]));B=np.array([[-1,2],[2,-1]])/3;c=np.full(2,2/3)
        b=np.linalg.solve(np.eye(2)-B@np.diag(z),c)
        R=-1/3+c@(z*b)
        err=abs(1+np.vdot(z*b,z*b).real-abs(R)**2-np.vdot(b,b).real)
        maxunit=max(maxunit,err);assert abs(abs(R)-1)<1e-10
for n in [2,3,4]:
    q=3**int(m.factorial(n));p=q+2*sum(q//3**int(m.factorial(j)) for j in range(2,n+1))
    d,k,r,prod,N=calc(li,q,p);count+=1
    print('liouville prefix',n,'q',q,'p',p,'k',m.nstr(k,12),'q2*k',m.nstr(q*q*k,12),'ratio',m.nstr(r,12))
assert m.mpf(5)/3*3==5
for q in range(1,100,2):
    assert abs(m.mpf(3)/2*q-(2*int(m.nint((m.mpf(3)/2*q-1)/2))+1))==m.mpf('.5')
f=[0,1]
for i in range(2,35):f.append(f[-1]+f[-2])
for n in range(4,32,3):
    q,p=f[n],f[n+1];assert q%2==p%2==1
    assert abs(abs(p-phi*q)-phi**(-n))<m.mpf('1e-165')
print('total pole roots',count,'sweep points',5*701,'max flux residual',maxunit,'max small delta ratio error',maxsmall)
~~~

RESUME HERE: No autonomous logarithmic prime spectrum or fundamental physical law. Exact physical counterexample to inferring a uniform width gap from conservation, with rational parity and Diophantine controls, but scoped and related to known topological resonances. Next distinct experiment: analyze source-free broadband ringdown with physically smooth finite-band preparation in the same junction. Determine whether high-frequency near-dark poles actually contribute measurable long-time energy once excitation/receiver overlap and finite attenuation are included; do not infer a decay law from pole widths alone. Read latest board and relevant prior dark-state records; avoid duplicate graph counting. Manager can independently audit through this specialist note.
