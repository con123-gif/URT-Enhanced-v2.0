# AS61 — reciprocal collision: logarithmic turning distance is not a logarithmic physical clock (2026-12-04)

Preflight: read AGENTS, CONTINUITY, RESEARCH_PROTOCOL, BOARD through M56 latest handoff (retain native lab-fixed association/collision), ARITHMETIC_SPECTRUM excerpts and AS60 full report at 29f821ecc202a7b0a306d935afa4f5bafef98b75. Prior AS60 exact monotonicity excludes continuous threshold pinning in its fixed quantum-contact family. Earlier lane had an accelerating collision cascade and trapped inverse-square breathing; board records separatrix log periods and inverse-square instability ladders in other lanes. Here test a different observable: dynamically generated internal oscillator excitation in a single reciprocal attractive collision, outer turning distance versus laboratory return clock. No Cathedral queue or gates edited; independent RH directive supersedes Cathedral-specific assignment. Full historical archive and literature not exhaustively retrieved.

Physical hypothesis: a conservative reciprocal collision with internal vibration can dynamically generate a logarithmic scale and perhaps a logarithmic clock near the binding threshold, without prescribed zeta or prime frequencies. Hamiltonian H=p²/2-sech²(x)+(P²+w²q²)/2+g q f(x). x relative separation signed, q internal mass-normalized displacement, dimensionless energy V0, length a, time a sqrt(mu/V0), w physical angular frequency times that time. Both forces derived from H, no prescribed trajectory in nonlinear runs, no loss or drive after preparation. Center of mass separates in an effective translation-invariant two-body model. Local in relative separation, not a relativistic wavefield. Chosen smooth attractive well and vibration coupling; no fit to arithmetic. g,w are independent diagnostic parameters. Baseline f=sech²(x), controls f=sech^p(x), p=1.5,2.5,3,4, plus six positive random shifted mixtures normalized to f(0)=1 and g=0. The power controls yield power-law tails in the zero-energy laboratory-time force, not a generic survey of potentials.

Exact uncoupled orbit at zero translational energy: sinh(x)=sqrt(2)t, with center crossing at t=0. First-order oscillator obeys q''+w²q=-g f(asinh(sqrt(2)t)). Starting at rest at minus infinity, free oscillator energy after one passage in this linearized approximation is g² C(w), C=|integral f(asinh(sqrt(2)t)) exp(iwt) dt|²/2. Baseline integrand is (1+2t²)^(-1), elementary Fourier transform pi/sqrt(2) exp(-w/sqrt(2)), hence C=pi²/4 exp(-sqrt(2)w). Smooth pulse gives continuous nonarithmetic excitation profile, not a discrete log spectrum. At fixed finite sections, continuous differentiability of ODE solutions at g=0 justifies leading g² coefficient when initial translational energy is O(g²) and exit crossing is transverse. Infinite-section formula is the iterated limit (g→0 first, then section→infinity), not a proved uniform asymptotic through a moving turning point.

Leading first-pass estimate of negative outgoing translational energy: incident E<g² C, with internal excitation retained. This is temporary trapping/turn, not permanent association; subsequent passes can return energy coherently. For uncoupled outer translational motion at energy -delta, x_max=arcosh(1/sqrt(delta)) ~ log(2/sqrt(delta)); substituting u=sinh(x) gives u_dot²=2[(1-delta)-delta u²]. Thus center-to-turn time exactly pi/(2 sqrt(2 delta)), not logarithmic, in the uncoupled tail model. If delta~g² C/2, predicts x_max ~ log(1/g)+constant, t_turn ~ pi/(2g sqrt(C)). Using the full coupled Hamiltonian, test this scaling without assuming it. No proof of uniform coupled tail approximation or permanent capture.

Executed in container Python NumPy/SciPy: 31 full nonlinear ODE trajectories, 12 baseline over w=.5,1,2,3 and g=.002,.004,.008; 4 power-law, 6 random, 6 threshold, zero-coupling, 2 tolerance comparison. Finite sections X=4.5 for spectral response, X=6,6.5,7 for threshold at g=.04,.02,.01. Incoming energy chosen by diagnostic multiplier of predicted C, not a fit. Oscillator starts q=P=0 at -X. Measured bare oscillator energy (not outgoing radiation), first turn or finite section, elapsed time from x=0, total energy ledger.

Baseline infinite C at w=.5,1,2,3 respectively 1.21659823166,.599866498038,.145837584099,.035455557204. Finite-section C 1.21635387182,.600229381404,.146025033425,.035537134715. At g=.008 measured Q/g² 1.21799601266,.599617019008,.145962722382,.035533348491. Power controls at w=1,g=.004 measured .5645750330,.5798869558,.5356990050,.4370302795; random .9100978910,.6975289809,1.2126103756,1.0286958768,.7245127732,3.1564601044. All pass 4% tolerance vs their independently computed finite-section linear coefficient (loose declared tolerance, actual much closer). Zero coupling Q=0. Same carrier and well, differing coupling profile changes threshold scale substantially. These are controls, not a random-phase hypothesis.

Threshold tests w=1, E=.5g²C (turn) or 1.5g²C (exit), each of three g. All six classify as predicted. For turning cases x_max=4.5142773182,5.2073264411,5.9004226028 (successive increases .6930491,.6930962, compared ln2=.6931472); center-to-turn times 50.71756531,101.41478518,202.81447923; g times duration 2.0287026124,2.0282957037,2.0281447923, compared pi/(2sqrt(C))≈2.0281. Measured Q/g²=.5999302792,.5999148223,.5998891905. The laboratory clock doubles while the spatial turning distance advances by approximately ln2. All assertions executed successfully. Maximum absolute total energy drift 1.0238300199229711e-10 in V0 units; tolerance refinement absolute Q difference 2.682334741691342e-13. Refined final run completed; not independent CI.

Reproduce (save as as61.py; OPENBLAS_NUM_THREADS=1 python as61.py):
~~~python
import numpy as np
from scipy.integrate import solve_ivp, quad
from numpy.polynomial.legendre import leggauss
from math import sqrt,pi
# Dimensionless H=p²/2-sech² x+(P²+w²q²)/2+g q f(x).
# x measured in well width a, time a sqrt(mu/V0), q in same length after mass normalization.
rng=np.random.default_rng(6101)
X=4.5
# f and derivative; random smooth positive local profiles, centered with f(0)=1

def profile(p=2,shifts=(0.,),weights=(1.,)):
    d=np.array(shifts); b=np.array(weights); b=b/np.sum(b/np.cosh(d)**p)
    def fun(x):
        u=np.tanh(x-d); a=b/np.cosh(x-d)**p
        return np.sum(a),-p*np.sum(a*u)
    return fun

def model(g,w,e,f,X=X,tol=2e-10):
    v=sqrt(2*(e+1/np.cosh(X)**2)); y0=[-X,v,0.,0.]
    def rhs(t,y):
        x,p,q,P=y; a,b=f(x); V=1/np.cosh(x)**2
        return [p,-2*V*np.tanh(x)-g*q*b,P,-w*w*q-g*a]
    def finish(t,y):return y[0]-X
    finish.terminal=True; finish.direction=1
    def turn(t,y):return y[1]
    turn.terminal=True; turn.direction=-1
    def center(t,y):return y[0]
    center.direction=1
    sol=solve_ivp(rhs,(0,2000),y0,events=[finish,turn,center],rtol=tol,atol=tol*.01,max_step=.15)
    x,p,q,P=sol.y; a=np.array([f(z)[0] for z in x]); H=(p*p+P*P+w*w*q*q)/2-1/np.cosh(x)**2+g*q*a
    assert sol.success and (len(sol.t_events[0])+len(sol.t_events[1])==1)
    return (float((P[-1]**2+w*w*q[-1]**2)/2),float(max(abs(H-e))),bool(len(sol.t_events[0])),float(x[-1]),float(sol.t[-1]-sol.t_events[2][0]))
# Linear-response coefficient for prescribed zero-energy conservative orbit.
# x(t)=asinh(sqrt(2)t). Finite-section preparation exact q=P=0.
def coeff(w,f,X=X):
    T=np.sinh(X)/sqrt(2)
    re=quad(lambda t:f(np.arcsinh(sqrt(2)*t))[0]*np.cos(w*t),-T,T,epsabs=1e-11,limit=300)[0]
    im=quad(lambda t:f(np.arcsinh(sqrt(2)*t))[0]*np.sin(w*t),-T,T,epsabs=1e-11,limit=300)[0]
    return (re*re+im*im)/2

def exact(w):return pi*pi/4*np.exp(-sqrt(2)*w)

def main():
    baseline=profile(); errors=[]; n=0
    for w in [.5,1.,2.,3.]:
        c=coeff(w,baseline); print('BASE',w,c,exact(w))
        for g in [.002,.004,.008]:
            e=2*g*g*c
            Q,err,passed,x,dt=model(g,w,e,baseline); n+=1;errors.append(err)
            print('PASS',w,g,Q/g**2,passed,err)
            assert passed and abs(Q/g**2/c-1)<.04
    for name,f in [('power'+str(p),profile(p)) for p in [1.5,2.5,3.,4.]]+[(f'random{i}',profile(2,rng.uniform(-1,1,3),rng.uniform(.2,1,3))) for i in range(6)]:
        c=coeff(1.,f); g=.004; Q,err,passed,x,dt=model(g,1,2*g*g*c,f);n+=1;errors.append(err)
        print('CONTROL',name,c,Q/g**2,passed,err); assert passed and abs(Q/g**2/c-1)<.04
    # Compare energy near the capture threshold, measured by first exit or turn;
    # finite section at X=6 may be reached even with negative translational energy.
    # Use large enough g to turn before X, and compare asymptotic estimate as g shrinks.
    for g,X1 in [(.04,6.),(.02,6.5),(.01,7.)]:
        for fac in [.5,1.5]:
            e=fac*g*g*exact(1.); Q,err,passed,x,dt=model(g,1.,e,baseline,X1,2e-10);n+=1;errors.append(err)
            print('THRESHOLD',g,X1,fac,Q/g**2,passed,x,err,'center-to-event',dt,'g*dt',g*dt);assert passed==(fac>1)
            if not passed:assert abs(g*dt/(pi/(2*sqrt(exact(1.))))-1)<.02
    # zero coupling and refinement
    Q,err,passed,x,dt=model(0,1.,.0001,baseline);n+=1;errors.append(err);assert Q==0 and passed
    a=model(.008,1.,2*.008**2*coeff(1.,baseline),baseline,tol=2e-10)
    b=model(.008,1.,2*.008**2*coeff(1.,baseline),baseline,tol=2e-12)
    n+=2;errors.extend([a[1],b[1]]);print('REFINE',abs(a[0]-b[0]),'N',n,'MAXERR',max(errors));assert max(errors)<1e-8 and abs(a[0]-b[0])<1e-9
if __name__=='__main__':main()
~~~

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact uncoupled clock and iterated linear response; numerical evidence only for full coupled weak-g turning scaling. A laboratory collision or mechanical analog with independently calibrated well depth/range, vibration frequency and reciprocal coupling can measure both x_max and physical center-to-turn delay as coupling is halved with incident E proportional to g². The distance should increase approximately ln2 in length-a units while the delay doubles, not increase by a fixed interval. Compare oscillator excitation with finite-section prediction; this is distinguishable from a true logarithmic laboratory clock. The oscillator is not a propagating local receiver, there is no irreversible emission, and fixed classical chosen coefficients, finite initial/exit sections, limited coupling/frequency range, lack of quantum treatment and laboratory data remain limitations. No prime or zeta spectrum is generated. Not a literature-novelty claim.

Manager handoff / RESUME HERE: exact distinction between spatial logarithmic hierarchy and algebraic collision clock, with a dynamically generated first-pass energy transfer. No substantial fundamental discovery or decisive falsification of broad RH-as-physics; no notification. Next distinct test if board permits: multiple passages with internal phase feedback and measure escape-window spacing versus independently computed outer return time, rather than prescribe a log spectrum; explicitly compare phase-reset control without interpreting it as conserved dynamics. Check spiral lane overlap before starting. Previous evidence and schedules unchanged. P1/G1 OPEN.
