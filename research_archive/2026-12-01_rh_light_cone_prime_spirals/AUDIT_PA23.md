# PA23 — 2026-12-02 — hyperbolic neck holonomy/length crossover and isolated force reversal

Manager handoff, independent audit of P-M23. Root AGENTS.md (8db0201d), docs/CONTINUITY_PROTOCOL.md (61459cfd), BOARD.md (dc0758a7, P-M23), AUDIT_PA22.md (e858f35a) read. Current conversation directions and previous run evidence used; unrelated Cathedral queue and full 23 Nov–1 Dec transcripts not newly recovered and not relied on. P-M23 references checked bibliographically: Jorgenson–Lundelius, https://doi.org/10.1007/S000140050039; degeneration literature https://doi.org/10.1080/16073606.1995.9631808. No claim of priority. No changes to board, old gates, registry, workflows or schedules. P1 OPEN.

## Independent audit of P-M23: agree scoped

On a closed torsion-free oriented hyperbolic surface, primitive conjugacy classes in the surface group distinguish opposite orientations: a conjugating isometry reversing a hyperbolic axis would be an elliptic half-turn, excluded by torsion freedom. Each contributes L/(2 sinh(kL/2)) times the heat kernel factor; adding inverse class gives L/sinh(kL/2) cos(k theta). A flat line-bundle character is defined on the whole group; theta can vary freely for a nonseparating simple curve, not for a separating curve in U(1). For a charged complex scalar including particles AND antiparticles multiply the one-spectrum thermal answer by two; real antiperiodic line is permitted at theta=pi. Mass mu>0 removes the untwisted zero-mode IR problem. Use length L physical units R, time R/c, energy hbar c/R, b=hbar c/(R k_B temperature), M=sqrt(mu^2+1/4). Fixed area/curvature identity term independent of moduli.

Subordination cancels the thermal expansion factor 1/(mb) and yields J_m(x)=(4pi)^(-1) integral_0^infty t^(-2) exp(-M^2 t-((mb)^2+x^2)/(4t))dt = M/(pi d) K_1(Md), d=hypot(mb,x). For the two orientations F_L(theta)=-2 sum_{k>=1} G(kL)cos(k theta)/k, G(x)=x/(2sinh(x/2)) sum_{m>=1} J_m(x). At x=0 use continuous limit, C=G(0)>0. Absolute twisted orbit sum dominated by untwisted on each fixed compact surface. G positive, even smooth, strictly decreasing on x>0 and all fixed derivatives rapidly decaying. J integral supplies differentiability and strict negative second derivative at 0; geometric factor does too. The manager's harmonic logarithm and fixed nonzero theta Dirichlet limit follow. Untwisted global F upper bound diverges to -infinity by nonpositive other orbit terms, without a full remainder estimate. Fixed-theta removal applies ONLY to the selected primitive. No inference of global twisted stress, dynamical collapse, or arithmetic selection. Sign of its isolated untwisted derivative is positive. Numerical receipts in prior board inspected, not all rerun.

## New extension: nonuniform gauge crossover and force reversal

A fixed nonzero phase limit does not describe an experiment where holonomy is small on the scale of the neck. For a>=0 fixed and L->0 set theta=a L. Then exact Riemann-sum limits are

 (F_L(a L)-F_L(0))/(2C) -> I(a)=C^(-1) integral_0^infty G(x)(1-cos(a x))/x dx,
 (L/(2C)) [partial F_L(theta)/partial L]_{theta=aL, theta held fixed} -> D(a)=-C^(-1) integral_0^infty G'(x) cos(a x) dx.

Proof: subtract the absolutely convergent series at fixed L, then write each term as L times the continuous integrand (O(x) at zero). For derivative, locally uniform convergence in L>0 permits termwise differentiation; the integrand again vanishes at zero and decays exponentially. Ordinary Riemann sums converge, uniformly for a in compact sets by bounded derivatives and common integrable tails. IMPORTANT: derivative is at fixed theta, not derivative along theta=aL; the latter adds a holonomy-work term. I(a)>=0, strict for a>0; finite a only adds finite offset, so cannot cancel the log divergence of untwisted F along this scaling path. D(0)=1. Since G is smooth even, G'(0)=0 and G''(0)=J''(0)-C/12<0. Integrate by parts twice and apply Riemann–Lebesgue to G''' in L1:
 D(a)=G''(0)/(C a^2)+o(a^-2), a->infty.
 Thus D eventually negative, and by continuity has a zero. No uniqueness claimed. Choose positive a_- with D>0, a_+>a_- with D<0. For any sufficiently small *fixed* nonzero theta>0, the partial derivative is negative at L=theta/a_+ and positive at L=theta/a_-. Hence the isolated primitive's potential has an interior local minimum in this interval (extreme value theorem with derivative signs excluding endpoints). This is a gauge-induced finite-neck equilibrium of the **isolated orbit contribution**, not of the full surface free energy. A fixed external flux and quasistatic bath protocol is needed. Neither the rest of the spectrum nor material and actuator stiffness is included. No need to introduce arbitrary fitted constants. The minimum scale is controlled by holonomy and thermal/mass parameters, not by rational primes, zeta amplitudes or a universal length.

An explicit absolute cutoff estimate for finite-L force:
 K_nu(z)<=sqrt(pi/(2z)) exp(-z+nu^2/(2z)), from K_nu(z)=integral_0^infty exp(-z cosh t)cosh(nu t)dt and cosh t>=1+t^2/2 followed by Gaussian integral.
 Set c=M/sqrt(2), B_nu=sqrt(pi/(2Mb))exp(nu^2/(2Mb)), r=exp(-cb), t=exp(-cL), A=(M B_1/2+M^2 B_2)/(pi b).
 g=x/(2sinh(x/2)) satisfies 0<g<=1 and |g'|<=1/2 (coth y-1/y lies between 0 and 1); J_m'=-M^2 x/(pi d^2) K_2(Md). Since d>=b and d>=(x+mb)/sqrt(2), |(g J_m)'(kL)|<=A t^k r^m.
 Thus absolute error in (L/2) partial_L F_L from omitting m>N or k>K is at most
 A L/((1-t)(1-r)) [t r^(N+1)+t^(K+1) r].
 This is a mathematical tail bound; its floating-point evaluation is not interval-certified, and quadrature/root numerical errors are distinct. It does not bound the other geodesics of the surface.

## Executed certificate — Python NumPy/SciPy in container, not CI/lab

4 (b,mu) cases with two continuum resolutions and four L refinements per case, 4 power-kernel and 20 seeded positive Gaussian mixture controls. First assertion at L=.00625 failed because discretization error exceeded 2e-5; added L=.0015625 without relaxing tolerance. All final assertions passed. Root comparisons are numerical, not uniqueness or interval proofs.

b,mu : C; one D zero (fine grid); D(2 root); I(2 root); finite-L D, I at L=.0015625; normalized force truncation bound
.5,.3: 1.6110568297044596; 3.42000073548; -.12222931069; 1.83610862413; -.12223068646,1.83610386130; 8.04e-6
1,1: .1985021910420823; 2.04637980694; -.16673226308; 1.59904210996; -.16673280737,1.59904040551; 5.52e-16
2,.3: .04763329463309336; 1.07555785194; -.17755682195; 1.56359318783; -.17755697329,1.56359271708; 4.36e-8
4,1: .0006523735943602156; .86840218676; -.21673531857; 1.50952587955; -.21673541219,1.50952557268; 3.45e-16

Max root refinement difference 2.514e-7. Max finite-vs-continuum D difference 1.376e-6 and I difference 4.763e-6. Power controls G=(1+x^2)^(-p), p=1,2,4,8, roots 1.85984518,2.55608562,3.61188179,5.14627568. Random Gaussian-mixture root range 1.31955091–3.70223789. These are kernel controls, NOT claimed as native hyperbolic physical spectra. Generic force reversal therefore cannot uniquely identify arithmetic geometry.

Reproduce (same calculations, assertions and refinements as executed):
~~~python
import numpy as np
from scipy.special import kv
from scipy.integrate import simpson
from scipy.optimize import brentq
from math import pi,sqrt,exp
def kernel(x,b,mu,N):
    x=np.asarray(x); M=np.hypot(mu,.5); a=b*np.arange(1,N+1); d=np.hypot(x[:,None],a)
    J=np.sum(M/pi/d*kv(1,M*d),axis=1)
    Jp=-np.sum(M*M/pi*x[:,None]/d**2*kv(2,M*d),axis=1)
    g=np.ones_like(x); w=x>0; g[w]=x[w]/(2*np.sinh(x[w]/2))
    z=np.zeros_like(x); small=(x<.01); z[small]=-x[small]/12+x[small]**3/720
    z[~small]=1/x[~small]-.5/np.tanh(x[~small]/2)
    return g*J,g*(Jp+z*J)
def grid(x,b,mu,N=128):
    r=[kernel(z,b,mu,N) for z in np.array_split(x,max(1,len(x)//1000))]
    return tuple(np.concatenate([z[i] for z in r]) for i in [0,1])
def dlim(a,x,gp,C): return -simpson(gp*np.cos(a*x),x=x)/C
def fdelta(a,x,g,C):
    y=np.zeros_like(x); y[1:]=g[1:]*(1-np.cos(a*x[1:]))/x[1:]
    return simpson(y,x=x)/C
def tail(b,mu,L,X,N):
    M=np.hypot(mu,.5); c=M/sqrt(2); B=lambda n:sqrt(pi/(2*M*b))*exp(n*n/(2*M*b))
    A=(.5*M*B(1)+M*M*B(2))/(pi*b); r=exp(-c*b); t=exp(-c*L)
    return A*L/(1-t)*(t*r**(N+1)/(1-r)+t**(int(X/L)+1)*r/(1-r))
for b,mu in [(.5,.3),(1,1),(2,.3),(4,1)]:
    x=np.linspace(0,48,9601); g,gp=grid(x,b,mu,256); C=g[0]
    root=brentq(lambda a:dlim(a,x,gp,C),0,12)
    x2=np.linspace(0,48,4801); g2,gp2=grid(x2,b,mu,128)
    root2=brentq(lambda a:dlim(a,x2,gp2,g2[0]),0,12)
    assert abs(root-root2)<2e-6
    a=2*root; target=dlim(a,x,gp,C); assert target<0
    results=[]
    for L in [.1,.025,.00625,.0015625]:
        xx=L*np.arange(1,int(48/L)+1); gg,ggp=grid(xx,b,mu,256)
        D=-L*np.dot(ggp,np.cos(a*xx))/C
        F=np.sum(gg*(1-np.cos(a*xx))*L/xx)/C
        results.append((L,D,F,tail(b,mu,L,48,256)/C))
    assert abs(results[-1][1]-target)<2e-5 and abs(results[-1][2]-fdelta(a,x,g,C))<2e-5
    print(b,mu,C,root,root-root2,target,fdelta(a,x,g,C),results)
x=np.linspace(0,100,20001)
for p in [1,2,4,8]:
    gp=-2*p*x/(1+x*x)**(p+1); root=brentq(lambda a:dlim(a,x,gp,1),0,20)
    print('power control',p,root); assert dlim(2*root,x,gp,1)<0
rng=np.random.default_rng(20261202); roots=[]
for i in range(20):
    w=rng.random(6);w/=w.sum(); r=np.exp(rng.uniform(-2,2,6))
    gp=-np.sum(2*x[:,None]*r*w*np.exp(-r*x[:,None]**2),axis=1)
    root=brentq(lambda a:dlim(a,x,gp,1),0,20); roots.append(root)
    assert dlim(20,x,gp,1)<0
print('random mixture roots min max',min(roots),max(roots))
~~~

## Physical protocol and limits

At fixed R, b, mu, independently prepare phase flux theta on a nonseparating neck. Sweep L with theta fixed, not along theta=aL when measuring force. Compare independently extracted orbit contributions at matched theta/L across several small theta. Measure native spectral changes, force and actuator/bath work; if phase is controlled externally, also account conjugate flux work. Quantitative discriminator is normalized isolated force D(a); its sign reverses, and root values vary with b,mu. Need length/winding-resolved trace separation; winding Fourier projection alone is not a unique primitive identifier. Finite microstructure cutoff, other orbit stress, and possible vacuum terms may overwhelm effect. Cannot claim thermal or dynamical selection of a fundamental geometry. No laboratory, full eigenproblem, or CI result. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic crossover and executed finite checks. No user notification warranted: no new fundamental law, no arithmetic emergence, no decisive falsification of the broad RH hypothesis. RESUME HERE: review manager's regularizing native material stiffness, especially whether isolated vs total forces and fixed vs externally varying flux are kept distinct.
