# P-Z133 — monotone continuum horn: arbitrarily weak geometric trapping and nontrapping algebraic memory (2026-12-07)

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped ideal continuum derivations; P1/G1 OPEN. Manager audit requested. No fundamental discovery or broad decisive falsification; no notification recommended.

Continuity: root AGENTS, leading RESEARCH_STATE 91e1c96f, log 4fccb595, protocol and continuity 61459cfd checked, BOARD 4886325004fdb5a361d7d313b2dc2ad3ac8dbf60 latest M141 and targeted keyword search, ZERO_EXCLUSION 9dcabf1b Z1–Z4, exact P-Z132 review commit 730606834b18b76a40c8dfb5ce460a9fd156049e. Recovered earlier H/h, 1/4 modular threshold distinction, PCT16 variable density cutoff, PCT31 layered acoustics, PCT93 branching thresholds, cusp clock results, board horn channel-count and prior full-surface subthreshold eigenvalue result. The latter already excludes universal absence of discrete surface modes: this run specifically fixes identical asymptotic slopes and strictly monotone cross-section and proves trapping for every nonzero local decrease of logarithmic slope, with a converse for nonnegative changes. No historical novelty claim; auxiliary files and complete 23 Nov–1 Dec transcripts not exhaustively recovered. No Cathedral gates, queues, workflows, schedules or board edits.

## Independent physical model and exact prediction
Ideal scalar acoustic horn (one longitudinal mode, lossless, static area A(x)>0, constant material speed c; not full three-dimensional acoustics). Dimensionless x = physical axial coordinate / ell, t = physical elapsed time * c / ell. Set q(x)=A'(x)/(2A(x))=a(1+eps f(x)), a>0, f smooth enough C^1, compactly supported, 0<=f<=1, nonzero, eps>-1. Reconstruct A=A0 exp(2 int_0^x q(y)dy). This gives strictly increasing A, identical asymptotic logarithmic slopes 2a on both sides, but possibly different multiplicative tail prefactors. No zeta amplitudes, prime data or fitted arithmetic parameters. Physical energy is a positive dimensional scale times int A(u_t^2+u_x^2)/2 dx, outward energy flux -A u_t u_x (same scale per dimensionless time). Action gives u_tt=A^(-1)(A u_x)_x. The change v=sqrt(A)u is unitary for the weighted displacement Hilbert space and gives v_tt=-L v, L=-d^2/dx^2+q^2+q'=D*D with D=-d/dx+q. Finite-energy solutions conserve int (v_t^2+|Dv|^2)/2. For x outside the perturbation, L=-d^2/dx^2+a^2; dispersion omega_phys^2=(c/ell)^2(a^2+k^2). Essential spectrum [a^2,infinity) because the potential difference is bounded compact support (compact resolvent perturbation of constant potential). At a=.5 the threshold is 1/4 in these dimensionless squared-frequency units; a=.25 and 1 give different thresholds.

**Sharp sign contrast.** For eps>=0, real part <v,Dv>=int q|v|^2>=a||v||^2, hence ||Dv||^2>=a^2||v||^2 by Cauchy-Schwarz. No below-threshold eigenmode. At or above threshold no L2 solution exists, since on each exterior solutions are affine or oscillatory, and vanishing exterior data forces the solution to vanish everywhere. Thus there is no point spectrum. For -1<eps<0, q>=a(1+eps)>0, so L>0 by the same argument, but the compact defect has negative integral I=int (q^2+q'-a^2)=a^2 int (2eps f+eps^2 f^2)<0. Use normalized trial v_k=sqrt(k) exp(-k|x|), k>0, which belongs to the form domain. Its Rayleigh quotient is a^2+k^2+k int (q^2+q'-a^2)exp(-2k|x|)dx. Dominated convergence gives a^2+kI+o(k), strictly below a^2 for sufficiently small k. The min-max principle and essential threshold yield a genuine positive discrete eigenvalue, even for arbitrarily small negative eps. The ground eigenfunction can be chosen strictly positive (minimizing absolute value and ODE uniqueness), so any strictly positive normalized Gaussian probe has nonzero overlap with it. This is a trapped finite-energy standing wave in the ideal infinite horn. No local area minimum or reversal is necessary. The result applies to this prescribed area profile, not all higher dimensional waveguides, and does not establish self-assembly.

**Physical receiver:** set v(0)=g, v_t(0)=0, with g=pi^(-1/4)exp(-x^2/2) normalized in ordinary dx. Read the distributed correlation R(t)=<g,cos(t sqrt(L))g>; a matched preparation/probe physically requires u and receiver weights transformed by sqrt(A). If a discrete mode has probe weight w=|<g,phi>|^2>0, spectral representation and the bounded Cesaro average of cos(t omega)cos(t omega') imply lim_{S->infinity} S^-1 int_0^S |R|^2 >= w^2/2. In fact it is half the sum of squared atom weights for positive frequencies: product-measure dominated convergence, diagonal mass equals sum of squares, all off-diagonal averages vanish. Positive bumps have zero long-time average in the infinite model, not necessarily an exponential rate. Finite boxes always have discrete spectrum, so do not infer this continuum limit by infinite-time finite-box averaging.

**Nontrapping control itself has slow memory.** For eps=0, unitary Fourier transform gives R(t)=int_R pi^(-1/2) exp(-k^2) cos(t sqrt(a^2+k^2)) dk. Use y=sign(k)sqrt(2a(sqrt(a^2+k^2)-a)), k=y sqrt(1+y^2/(4a^2)); phase is exactly a+y^2/(2a). The transformed amplitude is smooth rapidly decreasing and has value pi^(-1/2) at y=0. Ordinary one-dimensional stationary phase gives R(t)=sqrt(2a/t)cos(at+pi/4)+O_a(t^(-3/2)), t->infinity. Consequently int_1^S |R|^2 dt=a log S+O_a(1), using bounded integral of cos(2at+pi/2)/t and integrable error. Thus even the exactly nontrapping uniform-slope system with a=1/2 does not supply an L2 receiver or exponential time tail. This is a direct contrast to the actual arithmetic h, which Z2 proved has total squared norm 1/2. This receiver is not the arithmetic H(s), no equality of observables assumed. Neither the absence nor presence of subthreshold horn modes pays the unsigned or signed arithmetic tail estimate. Critical line and energy threshold remain distinct.

**Falsifiable protocol:** calibrate local d(log A_phys)/dx_phys and wave speed independently, use a sufficiently narrow quasi-1D horn or analog scalar simulator with controllable positive weighting A; compare constant slope, positive bump, and negative dip with equal asymptotic slope and independently characterized boundaries, excite and detect matched distributed probe. For any negative slope defect predicted subthreshold line persists as end walls recede; in constant control continuum local correlation envelope is t^-1/2 (sample at stationary-phase maxima). At a=.5, single cubic dip eps=-.1 numerical squared frequency .243503686816 vs cutoff .25. Physical frequency is c sqrt(lambda)/(2pi ell) Hz. Measure linewidth, localization length ell/sqrt(a^2-lambda), wall convergence, damping, finite bandwidth, transverse leakage. As defect shrinks, gap vanishes and required aperture grows; experimental resolution cannot establish the all-eps theorem. Unbounded exponential cross-section is an ideal model; narrow physical horns over unlimited length are not feasible. No lab data.

## Executed certificate
Executed local container Python NumPy/SciPy, seed 133; 90 tridiagonal eigensystems for 45 cases on boxes [-160,160], [-320,320] with dx .05,.025, 27 negative-dip Rayleigh upper bound quadratures (and integrals I), 18 constant/positive controls, 9 independent open-continuum oscillatory quadratures. All programmed assertions passed. All 27 refined dip estimates below threshold and positive; all 18 refined controls above threshold within .0001. Max eigen residual 7.494605630542495e-12; largest absolute grid/box change .0002921424172377396 (controls included; not a certified continuum error). Smallest observed dip gap .000163763894 (a=.25 random eps=-.1); smallest squared probe weight .044601530433315946, illustrative minimum w^2/2 .0009946482584970043, not a certified lower bound for continuum numerical weights. At a=.5, eps=-.1 single/power/random lambda .243503686816/.241737831980/.247627855392; weights .23224511/.25096256/.15596218. Positive bump refined eigenvalues .250094887111/.250095274917/.250093401158. For open control the nine direct quadratures at selected phase maxima had max relative discrepancy .00012787136814385036 with leading asymptotic; at a=.5 and t=2009.0485019706728 the measured .022310278983575745 vs .022310268103191044. Numerical quadratures not interval-certified; no trajectory evolution or independent CI claimed. Static profiles, exponents and probe chosen for discrimination, not fitted, random control is a single seeded shape. No fundamental discovery, no prime-log arithmetic spectrum generated.

Replay (local script, all code below executed; only this note committed under separate lane):
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import quad
rng=np.random.default_rng(133)
profiles={'single':[(1.,0.,4.,3)],'power':[(1.,0.,4.,2)],'random':[(float(w),float(c),float(l),3) for w,c,l in zip(rng.uniform(.2,1,4),rng.uniform(-2,2,4),rng.uniform(1,3,4))]}
profiles['random']=[(w/sum(q[0] for q in profiles['random']),c,l,m) for w,c,l,m in profiles['random']]
def shape(x,parts):
    x=np.asarray(x);f=np.zeros_like(x,dtype=float);df=f.copy()
    for w,c,l,m in parts:
        y=(x-c)/l; z=np.maximum(1-y*y,0.)
        f+=w*z**m;df+=w*(-2*m*y/l)*z**(m-1)
    return f,df

def potential(x,a,eps,parts):
    f,df=shape(x,parts);return (a*(1+eps*f))**2+a*eps*df

def lowest(a,eps,parts,L,dx):
    x=np.arange(-L+dx,L,dx); V=potential(x,a,eps,parts); off=np.full(len(x)-1,-1/dx**2)
    lam,U=eigh_tridiagonal(2/dx**2+V,off,select='i',select_range=(0,0));u=U[:,0]
    probe=np.exp(-x*x/2);probe/=np.linalg.norm(probe)
    w=float(np.dot(u,probe)**2)
    residual=np.max(np.abs((2/dx**2+V)*u+np.r_[0.,off*u[:-1]]+np.r_[off*u[1:],0.]-lam[0]*u))
    return float(lam[0]),w,float(residual)

maxdiff=0;maxres=0;maxbound=0;minw=1.; minfloor=1.; tests=0
for name,parts in profiles.items():
    print('profile',name,parts)
    for a in [.25,.5,1.]:
        for eps in [-.1,-.3,-.6,0.,.3]:
            l1,w1,r1=lowest(a,eps,parts,160.,.05)
            l2,w2,r2=lowest(a,eps,parts,320.,.025)
            maxdiff=max(maxdiff,abs(l2-l1));maxres=max(maxres,r1,r2);tests+=2
            if eps<0:
                delta=lambda x:float(potential(x,a,eps,parts)-a*a)
                I=quad(delta,-6,6,epsabs=1e-11,points=[v for _,c,l,_ in parts for v in [c-l,c+l]])[0]
                assert I<0
                k=-I/4
                while True:
                    integ=quad(lambda x: delta(x)*np.exp(-2*k*abs(x)),-6,6,epsabs=1e-10,points=[0]+[v for _,c,l,_ in parts for v in [c-l,c+l]])[0]
                    bound=a*a+k*k+k*integ
                    if bound<a*a:break
                    k/=2
                assert l2>0 and l2<a*a and l2<=bound+1e-5
                maxbound=max(maxbound,l2-bound);minw=min(minw,w2)
                minfloor=min(minfloor,w2*w2/2)
                assert abs(l1-l2)<max(2e-5,.005*(a*a-l2))
                print(name,a,eps,l2,a*a-l2,bound,w2,w2*w2/2,abs(l2-l1))
            else:
                assert l2>=a*a-1e-8 and l2-a*a<.0001
                print(name,a,eps,l2,a*a-l2,w2)
print(tests,maxdiff,maxres,maxbound,minw,minfloor)
assert maxres<1e-8
from math import pi,sqrt
maxasym=0.
for a in [.25,.5,1.]:
    for n in [10,40,160]:
        t=(2*pi*n-pi/4)/a
        f=lambda k: 2/sqrt(pi)*np.exp(-k*k)*np.cos(t*np.hypot(a,k))
        val,err=quad(f,0,8,epsabs=2e-10,limit=8000)
        pred=sqrt(2*a/t)
        rel=abs(val/pred-1)
        maxasym=max(maxasym,rel)
        assert rel<.003 and err<1e-8
        print('open',a,n,t,val,pred,rel,err)
print('max open receiver stationary phase relative discrepancy',maxasym)
~~~

RESUME HERE: stop treating passive exponential area expansion, monotonicity, or a continuum spectral threshold as sufficient for arithmetic echo decay. Next investigate whether a *locally generated conservation-law receiver* with independently calibrated derivative/flux readout removes the threshold singularity robustly under compact slope disorder and what residual tail remains. Do not select a filter merely because it reproduces the arithmetic H. Distinguish ordinary threshold suppression, trapped-state overlap and actual signed prime forcing. No previous physical gates or schedules altered. Manager can independently audit sign contrast and stationary phase, and compare against existing full-surface subthreshold result.
