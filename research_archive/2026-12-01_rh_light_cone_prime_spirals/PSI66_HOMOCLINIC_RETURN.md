# PSI66 — 2026-12-04 — signed transverse return through autonomous saddle excursion

Preflight: root AGENTS read; state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, unrelated Cathedral CI summary 3bd44d27 (PASS 47432581773, not this certificate); board fda76e3c M75, escape branching and transient dwell assignment; exact PSI65 commit a2de168eb7626114950bf571f7c2ac5c6677136c and SPIRAL_INTERACTIONS tail/topic search read. Prior PSI5 separatrix clock and later transverse phase recurrence are different: here both transverse and longitudinal coordinates are unstable near origin, and signed growing-mode cancellation is measured after an autonomous turn and return. Board term search for homoclinic/Pöschl–Teller returned no matches; other auxiliary notes/full old conversations not exhaustively recovered. No literature priority claim: the linearized equation is the known Pöschl–Teller bound-state problem, e.g. https://idus.us.es/server/api/core/bitstreams/64dca3be-9b64-4677-a9e4-221a1485eb2a/content (Corollary 2.10). No old gates, queue, registry, workflows, schedules or other owners' files changed.

## Exact signed return prediction

Use the same PSI65 conservative two-coordinate quartic Hamiltonian. In dimensionless units t0=1/lambda1, displacement scale lambda1/sqrt(h) (unit masses; h>0), it is
H=(p²+q²-x²-r² y²)/2+(x⁴+y⁴)/4+g x²y²/2,
where r=lambda2/lambda1>0 and g is physical cross-quartic coefficient divided by h. All rates and couplings can be determined independently from local force measurements. Equations x''=(1-x²-g y²)x, y''=(r²-y²-g x²)y. No dissipation; H conserved. Individual coordinate energies satisfy dE_x/dt=-g x p y² and dE_y/dt=-g y q x², with interaction energy accounting for their sum. The invariant y=q=0 subspace has an exact zero-energy positive homoclinic orbit X(t)=sqrt(2) sech(t). It turns at t=0 and returns toward the same saddle as t→+infinity.

The transverse variational equation on this orbit is
Y''=[r²-2g sech²(t)]Y, with Y(t)~exp(rt) at t→-infinity. Put nu=(-1+sqrt(1+8g))/2≥0 and z=(1+tanh t)/2, then Y=exp(rt) F(z). Substitution using z'=2z(1-z) yields the Gauss equation z(1-z)F''+(1+r-2z)F'+nu(nu+1)F=0. F regular at z=0 with F(0)=1 is 2F1(-nu,nu+1;1+r;z). This preparation specifies the incoming growing tangent mode, not a thermal ensemble.

The signed amplitude of the outgoing growing tangent mode is
A(r,nu)=lim_(t→+infinity) exp(-rt)Y(t)=Gamma(1+r)Gamma(r)/[Gamma(1+r+nu)Gamma(r-nu)].
Gauss summation applies because c-a-b=r>0, with reciprocal gamma extended by zero at nonpositive integers. The same limit is obtained by exp(-rt)(Y+Y'/r)/2: the hypergeometric derivative contribution multiplied by z(1-z) tends to zero (including the logarithmic case r=1). Therefore for any independently chosen r>0 the growing mode cancels exactly iff nu=r+n, n=0,1,2,..., i.e.
g_n=(r+n)(r+n+1)/2.
For n=0 one can verify directly that Y=(sech t/2)^r. For general n the Euler transformation yields Y=exp(rt)(1-z)^r 2F1(1+r+nu,r-nu;1+r;z); the terminating polynomial at nu=r+n makes Y decay like exp(-rt) at the right. This is a transverse return of an infinitesimal perturbation, not an outgoing wave energy or a global nonlinear homoclinic orbit. The linear signed derivative at a zero is dA/dnu=(-1)^(n+1) n! Gamma(1+r)Gamma(r)/Gamma(1+2r+n), using the simple zeros of reciprocal gamma. Thus cancellation is a sign crossing, not just a positive energy minimum. Coupling gaps g_(n+1)-g_n=r+n+1 grow linearly, not logarithmically, and move with r; the integer n is a nodal index, not a prime or prime-power mode. No golden-ratio specificity. Exact cancellation requires tuning independently calibrated couplings and preparing the particular tangent direction; no self-selection inferred.

For full nonlinear finite-window experiments initialize at -L on the unperturbed x orbit and y,q=epsilon(Y,Y') there. Smooth dependence of the ODE on initial data for fixed L, and y→-y symmetry, give x=X+O_L(epsilon²), y=epsilon Y+O_L(epsilon³); the projected outgoing growing amplitude divided by epsilon therefore differs from the tangent result by O_L(epsilon²). Constants need not be uniform as L grows. Cannot conclude actual nonlinear homoclinic return by interchanging L→infinity and epsilon→0. Near the saddle the outgoing growing mode may reassert itself; no stationary recurrence or basin probability asserted.

## Executed numerical certificate

Local Python, NumPy/SciPy DOP853. Four r choices: phi=1.618033988749895, generic power-law 2^.8=1.7411011265922482, seeded random 1.764870875810037 and 2.09302283084242. Six nu-r choices -0.15,0,0.15,1,1.15,2 at L=5,8: 48 tangent integrations, initialized by the exact incoming solution at finite -L; independently compare ODE endpoint to hypergeometric expression and infinite-time gamma coefficient. Then 36 full autonomous integrations (three epsilon and three nu-r choices per rate) at L=5, no prescribed x during evolution. Total 84. All programmed assertions passed. Maximum tangent numerical vs finite analytic projected coefficient error 1.785856358627047e-11; max finite-window analytic vs asymptotic coefficient difference 3.1704019495884528e-6 (both L; L=8 bounded by 1e-6 in tests). Maximum absolute full-Hamiltonian conservation error 1.1999460797165539e-12 (sampled 401 times per run, not an enclosure). At L=8, first crossing detuning nu-r=-.15,+.15 gave A approximately +.03118321848,-.01759761163 for phi; +.02545914410,-.01409631225 power law; +.02448878806,-.01351107780 random A; +.01444281605,-.00761717031 random B. All exact gamma zeros at n=0,1,2. For all four r, numerical tangent coefficients at L=8 at these zeros have magnitude below 6.2e-15. Example phi full at detuning +.15, epsilon=4e-5,2e-5,1e-5: projected coefficients -0.017600019561955966,-0.017600026217309103,-0.017600027881101956 versus finite-L tangent -0.017600028436074795; max longitudinal deviations 5.860631319479226e-8,1.4649657143622763e-8,3.6605103705122932e-9, consistent with quadratic reciprocal backreaction. At tuned phi n=0 full projected coefficients 2.273746273268455e-11,8.895337626729508e-12,5.434775286238684e-12 versus finite-L tangent 4.271575182835196e-12; smallest deviations may be dominated by integrator and finite-window corrections. No numerical inference about all L, no prime statistic tested, no CI/laboratory execution.

Physical test: calibrate both unstable Hessian rates and quartic coefficients, prepare a nearly axial saddle excursion with a small growing transverse displacement, and measure its signed outgoing projection after the turn. Vary g across g_n, with r varied independently; measure amplitude, phase/sign, longitudinal recoil and energy. Expected sign crossing moves continuously with curvature ratio. This gives a physically interpretable alternative to attributing any discrete signed recurrence to arithmetic. Controls are mathematical parameter variations, not independently calibrated laboratory devices. The rate choices and preparations are investigator-selected, not fitted to zeta data.

## Reproduction (executed code)
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import gamma,rgamma,hyp2f1,expit
from math import sqrt

def analytic(r,nu,t):
    z=expit(2*t); f=hyp2f1(-nu,nu+1,1+r,z)
    df=-nu*(nu+1)/(1+r)*hyp2f1(1-nu,nu+2,2+r,z)
    y=np.exp(r*t)*f
    return np.array([y,r*y+np.exp(r*t)*2*z*(1-z)*df])

def coeff(r,nu):return gamma(1+r)*gamma(r)*rgamma(1+r+nu)*rgamma(r-nu)
def proj(r,L,y):return np.exp(-r*L)*(y[0]+y[1]/r)/2

def tangent(r,nu,L):
    g=nu*(nu+1)/2
    def rhs(t,y):return [y[1],(r*r-2*g/np.cosh(t)**2)*y[0]]
    v=solve_ivp(rhs,(-L,L),analytic(r,nu,-L),rtol=2e-12,atol=1e-15,method='DOP853').y[:,-1]
    return proj(r,L,v),proj(r,L,analytic(r,nu,L)),v

def full(r,nu,L,eps,tol=1e-12):
    g=nu*(nu+1)/2
    def rhs(t,z):
        x,y,p,q=z
        return [p,q,x*(1-x*x-g*y*y),y*(r*r-y*y-g*x*x)]
    def energy(z):
        x,y,p,q=z
        return (p*p+q*q-x*x-r*r*y*y)/2+(x**4+y**4)/4+g*x*x*y*y/2
    x0=sqrt(2)/np.cosh(L);y0,q0=eps*analytic(r,nu,-L)
    init=[x0,y0,x0*np.tanh(L),q0]
    v=solve_ivp(rhs,(-L,L),init,rtol=tol,atol=tol*1e-3,method='DOP853',t_eval=np.linspace(-L,L,401)).y
    xx=sqrt(2)/np.cosh(np.linspace(-L,L,401))
    return proj(r,L,v[[1,3],-1])/eps,np.max(abs(v[0]-xx)),np.max(abs(energy(v)-energy(np.array(init)))),v[0,-1],v[1,-1]

if __name__=='__main__':
    rng=np.random.default_rng(661204)
    rates=[(1+sqrt(5))/2,2**.8,*rng.uniform(1.2,2.2,2)]
    allerr=[];tails=[];ener=[];n=0
    for r in rates:
        for shift in [-.15,0,.15,1,1.15,2]:
            nu=r+shift; A=coeff(r,nu)
            for L in [5.,8.]:
                a,b,v=tangent(r,nu,L);allerr.append(abs(a-b));tails.append(abs(b-A));n+=1
                assert abs(a-b)<1e-8
                if L==8:assert abs(b-A)<1e-6
            print('linear',r,shift,A,a,b)
        for shift in [0,.15,1]:
            nu=r+shift; L=5.;targ=tangent(r,nu,L)[0]; rows=[]
            for eps in [4e-5,2e-5,1e-5]:
                z=full(r,nu,L,eps);rows.append(z);ener.append(z[2]);n+=1
                assert abs(z[0]-targ)<.002 and z[2]<1e-9
            print('full',r,shift,targ,rows)
    print('summary',n,max(allerr),max(tails),max(ener))
~~~

Count clarification: the 84 reported cases are the 48 main tangent and 36 full integrations; 12 extra tangent reference integrations at L=5 are also executed (96 ODE solves total). No assertion about simultaneous confidence intervals or independent numerical validation.

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact linear return coefficient and fixed-window perturbation orders. P1 OPEN. No fundamental discovery notification: known solvable-potential structure gives a tunable nonarithmetic cancellation, not a newly established physical law or decisive falsification of RH as physics. Manager handoff via this file: an autonomous reciprocal return exhibits exact sign-changing cancellation at a quadratic coupling ladder for *any* unstable-rate ratio, while finite-amplitude return is not established. RESUME HERE: if board permits, investigate persistence of nonlinear homoclinic return using actual stable/unstable manifold intersections, including whether zero tangent coefficient alone suffices or requires a higher-order coupling shift; if assigned elsewhere, follow the current board. Do not equate a transient excursion with stationary recurrence.