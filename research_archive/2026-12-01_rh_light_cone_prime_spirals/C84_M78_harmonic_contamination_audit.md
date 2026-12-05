# C84 — independent M78 audit and exact harmonic-contamination crossover (2026-12-05)

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped massless ideal theorem and analytic M78 audit; numerical certificate executed locally in Python/SciPy, independent CI pending. P1/G1 OPEN. Manager handoff, no direct dispatch. Preflight AGENTS, RESEARCH_STATE 91e1c96f, RESEARCH_LOG 4fccb595, RESEARCH_PROTOCOL ca67d897, CONTINUITY 61459cfd, BOARD f34bb1bd (M77 and M78), CERTIFICATION prior tail, C83. Only relevant excerpts of large general Cathedral files and relevant board history read; auxiliary records not exhausted, no literature priority claim. No changes to Cathedral queue, protected workflows, prior notes, gates or schedules.

Hypothesis: a reciprocal rotating elastic-wave emitter might autonomously generate a persistent logarithmic phase. Distinguish exact flat-core model, generic quartic power-law, sextic, randomized material/preparation, zero spin, and small positive harmonic stiffness. No arithmetic inputs.

M78 audit: on an equivariant center manifold tangent to u=0, parity r->-r,u->-u and J->-J removes even powers of r and odd powers of J. Invariance derivative terms begin at degree five because both reduced derivatives begin at degree three. Thus cubic u=(m r J²/I²-g r³)/Z. For q=J/r the cubic log derivative is (g/Z-Z/I)r²-m J²/(Z I²); higher terms O((r²+J²)²). In the stated small positive wedge g<Z²/I, both q and r decrease, r² comparable to 1/t, q=O(t^-eta), and (r^-2)'=2g/Z+O(t^-2eta+t^-1); integration gives r²=Z/(2gt)+O(t^-1-delta) for any sufficiently small positive delta. Integrable remainder in (log J)' gives J~J_* t^-alpha with alpha=Z²/(2Ig). At alpha=1 phase differs from (J_*/I)log(t/t_ref) by a bounded term. Scope is the invariant graph, not the global basin. M77 positive harmonic-core proof is consistent: assuming J_inf=0 gives a uniformly exponentially stable asymptotic radial linear equation, hence integrable r² and J_inf nonzero, contradiction. No inference from finite-mass numerical trajectories to exact global slow-manifold membership.

New exact physical prediction in the independently solvable zero-slider-mass limit m=0, I>0, U=k r²/2+g r⁴/4, k>=0 and g>0. Write x=r², x0>0, J0 signed. Native radial balance and retarded wave torque give x'=-2x(k+gx)/Z, J'=-Z x J/I. For k>0, b=exp(-2kt/Z):
x=k x0 b/[k+g x0(1-b)],
J=J0[(k+gx)/(k+gx0)]^alpha,
J_inf=J0[k/(k+gx0)]^alpha.
For k=0, x=x0/(1+2g x0 t/Z), J=J0(x/x0)^alpha. These follow by direct separation; zero spin stays zero. With alpha=1 and k>0 set D=k+gx0, lambda=2k/Z, omega_inf=J_inf/I. Then exact phase increment is
theta(t)-theta(0)=omega_inf[t+lambda^-1 log((D-gx0 exp(-lambda t))/k)].
At k=0 it is (J0/I) Z/(2g x0) log(1+2g x0 t/Z). A transient logarithmic window requires Z/(2g x0) << t << Z/(2k), hence k << g x0. Any positive k produces eventual nonzero spin and linear phase. This is an independently calibrated crossover and a singular long-time change of clock scaling, not an arithmetic mechanism. For arbitrary alpha>0, residual spin scales as k^alpha as k approaches zero with other material parameters fixed; the coefficient is preparation-dependent. m=0 is a singular ideal limit; no assertion of uniform convergence or exact residual scaling at finite m.

Field flux check independently in Cartesian coordinates: outgoing Y(x,t)=F(t-x/c), F=r(cos theta,sin theta), for 0<x<ct, otherwise initial constant. Energy density = rho |Fdot|² and angular density = rho F cross Fdot, rho=Z/c, since S=rho c². Integrating over x exactly gives Z times respective retarded-time integrals. Energy and signed angular flux conservation valid in both ideal and finite-mass cases; no incoming wave or support torque. Independently integrate spatial densities at physical t=100 and c=1.37, using Cartesian field velocity components from the numerical trajectory, rather than merely substituting time-flux states.

Executed 54 BDF integrations, two tolerances, three independently randomized material sets and preparations, 9 controls each. This uses omega as state rather than M78's J/log J, and BDF rather than Radau; not an exact replay of M78 preparations. Quartic to t=1e6, contaminated to 1e7. Initial attempt at t=1e6 for contaminated model failed preselected late exponent <.01 because the first endpoint of the measured decade was too early for k=1e-5 (observed .099364); increased horizon to 1e7 without relaxing criterion. Final all assertions succeeded. Fine-run maximum relative total energy discrepancy 1.3462316878593702e-8; scaled angular momentum 2.669735503170976e-10; independent spatial receiver 2.7577082032687856e-9; coarse/fine final-state scaled discrepancy 3.020984781061454e-6. Twelve exact massless control points independently quadrature-integrated: maximum absolute energy/angular ledger discrepancy 1.5265566588595902e-14.

Fine-run measured late quartic exponents for alpha=.65: .651208,.652880,.656843; alpha=1: .999910,.999909,1.000042; alpha=1.4: 1.399798,1.399663,1.399582. Independent random alpha 1.097953,.679158,.849529 gave 1.097831,.681178,.850297. At alpha=1, absolute phase increments over final two decades were [1.810594,1.812042], [3.423755,3.426987], [4.013865,4.014136]; changing preparation changes the coefficient. For harmonic contamination k=1e-5, final signed spin [.00001248289065,-.00002511337336,.00004878587497], with late exponents below 5.58e-8; final two decade absolute phase increments [11.4146,112.3460], [22.9058,226.0204], [44.0163,439.0729]. Across k=1e-5,.001,.03, finite-mass residual spin magnitude / exact massless prediction ranged .850324 to 1.048536; not equality, no fitted coefficient. Sextic final phase changes below numerical resolution; omega can change sign at absolute solver noise floor (exact sign is invariant), so do not use its terminal magnitude to infer extinction or asymptotic law. Zero-spin controls remained exactly zero. The error checks are floating-point convergence, not rigorous interval integration. Model, normalized units, c, material ranges, initial velocities and tolerances investigator-selected. No lab or independent CI; no emergent prime or zeta statistics.

Reproduce: save this exact final code as c84.py; OPENBLAS_NUM_THREADS=1 python c84.py. Executed in local Python/SciPy sandbox.

~~~python
import numpy as np
from scipy.integrate import solve_ivp, quad
from math import exp, log, sqrt, sin, cos

# Normalized units. All controls specified before comparison.
def analytic(t,I,Z,k,g,x0,J0):
    a=Z*Z/(2*I*g)
    if k==0:
        x=x0/(1+2*g*x0*t/Z)
        J=J0*(x/x0)**a
    else:
        b=exp(-2*k*t/Z)
        x=k*x0*b/(k+g*x0*(1-b))
        J=J0*((k+g*x)/(k+g*x0))**a
    return x,J

def integrate(I,m,Z,k,g,p,r0,J0,tol):
    u0=(m*r0*(J0/(I+m*r0*r0))**2-k*r0-g*r0**(p-1))/Z
    # Use native angular velocity as state, not J or log J.
    w0=J0/(I+m*r0*r0)
    def rhs(t,y):
        r,u,w,theta,ef,jf=y
        A=I+m*r*r
        return [u,r*w*w-(k*r+g*r**(p-1)+Z*u)/m,-(Z*r*r+2*m*r*u)*w/A,w,Z*(u*u+(r*w)**2),Z*r*r*w]
    tmax=1e7 if k>0 else 1e6; ts=np.r_[0.,np.geomspace(.01,tmax,401)]
    y0=[r0,u0,w0,0.,0.,0.]
    s=solve_ivp(rhs,[0,ts[-1]],y0,method='BDF',rtol=tol,atol=tol*.001,t_eval=ts,dense_output=True)
    assert s.success,s.message
    r,u,w,th,ef,jf=s.y; A=I+m*r*r; J=A*w
    E=m*u*u/2+A*w*w/2+k*r*r/2+g*r**p/p
    er=max(abs(E+ef-E[0]))/E[0]; jr=max(abs(J+jf-J0))/max(abs(J0),.01)
    # Independent receiver: integrate Cartesian outgoing field densities in x;
    # c is arbitrary independent wave speed. Sample at t=100 (all arrivals).
    c=1.37; T=100.
    def dens(x,angular):
        r,u,w,th,*_=s.sol(T-x/c); ct,st=cos(th),sin(th)
        F=(r*ct,r*st); Ft=(u*ct-r*w*st,u*st+r*w*ct)
        return Z/c*(F[0]*Ft[1]-F[1]*Ft[0] if angular else Ft[0]**2+Ft[1]**2)
    # Split at retarded times to resolve early pulse and smooth late tail.
    breaks=c*(T-np.array([100,50,20,10,5,2,1,.5,.1,0]))
    field=[sum(quad(lambda x:dens(x,a),l,h,epsabs=2e-10,epsrel=2e-9)[0] for l,h in zip(breaks[:-1],breaks[1:])) for a in [False,True]]
    receiver=max(abs(np.array(field)-s.sol(T)[4:6]))/max(E[0],abs(J0),.01)
    z=s.sol(tmax*np.array([.01,.1,1.])); phase=np.diff(z[3]); exponent=-log(abs(z[2,-1]/z[2,-2]))/log(10) if abs(z[2,-1])>1e-20 and abs(z[2,-2])>1e-20 else None
    return dict(E=er,J=jr,receiver=receiver,final=s.y[:,-1],phase=phase,exponent=exponent,lateomega=z[2],rt2=r[-1]**2*ts[-1])

def massless_check():
    I,Z,g,x0,J0=1.1,.9,.9**2/(2*1.1),.16,-.17
    rows=[]
    for k in [0.,1e-5,1e-3,.03]:
        for T in [10.,1000.,100000.]:
            x,J=analytic(T,I,Z,k,g,x0,J0)
            # integrate exact instantaneous powers directly using log-time for range
            def flux(z,a):
                t=np.expm1(z); X,L=analytic(t,I,Z,k,g,x0,J0)
                radial=X*(k+g*X)**2/Z
                return exp(z)*(Z*X*(L/I) if a else radial+Z*X*(L/I)**2)
            ef,jf=[quad(lambda z:flux(z,a),0,np.log1p(T),epsabs=1e-12,epsrel=1e-10)[0] for a in [False,True]]
            E=lambda x,J:k*x/2+g*x*x/4+J*J/(2*I)
            rows.append(max(abs(E(x,J)+ef-E(x0,J0)),abs(J+jf-J0)))
    assert max(rows)<1e-10
    return max(rows)

def main():
    rng=np.random.default_rng(841205); rows=[]
    for j in range(3):
        I,m,Z=rng.uniform(.7,1.3,3); r0=rng.uniform(.13,.24); J0=rng.uniform(.025,.05)*(-1 if j==1 else 1)
        specs=[('quartic',0.,a,4) for a in [.65,1.,1.4,rng.uniform(.6,1.6)]]+ [('contaminated',k,1.,4) for k in [1e-5,1e-3,.03]]+[('sextic',0.,1.,6),('zero-spin',0.,1.,4)]
        for kind,k,a,p in specs:
            g=Z*Z/(2*I*a); L=0. if kind=='zero-spin' else J0
            args=(I,m,Z,k,g,p,r0,L)
            lo=integrate(*args,2e-8); hi=integrate(*args,2e-10)
            ref=max(abs(lo['final']-hi['final'])/np.maximum(1,abs(hi['final'])))
            assert hi['E']<2e-7 and hi['J']<2e-7 and hi['receiver']<2e-6 and ref<2e-5,(j,kind,k,a,hi,ref)
            if kind=='quartic': assert abs(hi['exponent']-a)<.015,(j,a,hi)
            if kind=='contaminated': assert abs(hi['final'][2])>0 and abs(hi['exponent'])<.01,(j,k,hi)
            if kind=='zero-spin': assert hi['final'][2]==0 and hi['final'][3]==0
            x0=r0*r0; pred=abs(L)*(k/(k+g*x0))**a/I if k>0 else None
            row=dict(trial=j,kind=kind,k=k,alpha=a,exponent=hi['exponent'],phase=hi['phase'].tolist(),omega=float(hi['final'][2]),massless_pred=pred,ratio=abs(hi['final'][2])/pred if pred else None,E=hi['E'],J=hi['J'],receiver=hi['receiver'],ref=ref)
            rows.append(row); print(row,flush=True)
    print('SUMMARY',len(rows)*2,{key:max(r[key] for r in rows) for key in ['E','J','receiver','ref']},'massless',massless_check(),flush=True)
if __name__=='__main__':main()
~~~

Manager handoff: M78 scoped analytic claims accepted; independent numerical controls support tunable rather than selected exponents. Physical falsifiable prediction: with calibrated I,Z,g, deliberately add small k and measure radial amplitude, unwrapped phase, and vector outgoing wave flux. In the massless ideal, phase crosses from log-like to linear at time of order Z/(2k), residual spin scales as k^alpha. Measure k independently, including unwanted stiffness of the support. Finite inertia need not obey exact massless coefficient. Finite line reflections, guide torque, nonideal material and laboratory realization remain outstanding. Retire passive rotor as evidence of universal logarithmic law; follow manager's next distinct direction of evolving reciprocal stiffness/impedance rather than more contamination sweeps. No substantial fundamental discovery or decisive broad falsification; no notification.
