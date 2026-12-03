# P-U29 — reciprocal dipole memory and radiative inspiral (2026-12-03 UTC)

P1 OPEN. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped Hamiltonian, susceptibility, and finite numerical experiment. Preflight: root AGENTS, continuity, research-state and protocol excerpts; live BOARD M32 blob f300ec7bd2f1edac4f3f8126cc60f1ce9d055904, U28 source (commit b2b7086e549742eee7383534aa3dd4098d7f6693), main spiral note checked. U29 absent. Not a comprehensive audit of separate peer notes or Cathedral CI. Independent project only: no Cathedral gates or workflows changed. Manager assignment M32 requests reciprocal nonlocal rotation/radius with calibrated kernel and no imposed pitch.

## Hypothesis and model

Does the U28 planar dipole logarithmic inspiral survive the actual memory and reciprocal energy/torque exchange of a continuous wave bath? Use neutral Gaussian scalar source pair expanded to dipole order, not a full moving finite-source field. With c_wave=1, mass M=1, initial radius=1 as units, the Fourier source is approximately 2iq(k dot r) exp(-w²k²/2), up to an irrelevant sign. Angular integration of |2q k_x|² d²k/(2pi)² gives q² k³ dk/pi; two orthogonal real dipole channels are degenerate. Therefore use density c(k)²=g k³ exp(-w²k²)/pi with g=q² in these units. Finite discrete couplings c_j²=c(k_j)² dk. The exponent 3 follows from the planar measure and dipole derivative; compare exponents 2 and 4 with a fixed reference inverse length=1 to preserve dimensions. These latter baths are generic power-law controls, not planar scalar fields.

H=|p|²/2-K/r^s + sum_j [|P_j|² + k_j² |Q_j-c_j r/k_j²|²]/2, 0<s<2. Each bath Q_j is a two-component oscillator. Chosen central potential and static quadratic counterterm keep the specified central binding unchanged by the static dipole field. Without this counterterm the equilibrium field contributes -r² sum(c_j²/k_j²)/2; not physically interchangeable. All parameters are investigator-selected, not fitted to arithmetic. Gaussian core and dipole approximation are separate simplifications: at radiating low frequencies k*r <<1 is appropriate, at high k it need not hold, so UV dispersive response is not that of an exact finite separated pair. The Hamiltonian has the conventional classical oscillator-bath form (background: https://qm.qft.org/measurement-open-systems/caldeira-leggett-model/ ; rotational oscillator baths also https://arxiv.org/abs/1808.10218). No novelty claim for this form.

Hamilton equations:
rddot=-sK r/r^(s+2)+sum c_j(Q_j-c_j r/k_j²);
Q_jddot=-k_j² Q_j+c_j r.
Time invariance conserves H; simultaneous rotation conserves J=r cross p + sum Q_j cross P_j. Differentiating gives cancelling pairwise torques. For static field preparation Q_j(0)=c_j r(0)/k_j², P_j(0)=0, exact elimination yields
F_bath(t)=-integral_0^t Gamma(t-u) rdot(u) du,
Gamma(t)=sum c_j²/k_j² cos(k_j t).
Alternate P_j(0) adds homogeneous sine term. In the continuum physical exponent 3 gives Gamma(t)=(g/pi) integral_0^infty k exp(-w² k²)cos(kt) dk, with large t tail -g/(pi t²) by integration by parts twice (the integrand vanishes at 0 and its first derivative there is 1). Thus memory is explicitly retained rather than imposed instantaneous drag. This bath is a dipole-sector reduction, not a proof of a strict spatial light cone for the finite truncation.

Harmonic susceptibility with exp(-i omega t) convention is chi(omega)=integral c(k)²[(k²-(omega+i0)²)^(-1)-k^(-2)] dk. Its imaginary part at omega>0 is g omega² exp(-w² omega²)/2 for exponent 3, by the delta function at k=omega. On a prescribed circular motion with radius a the absorbed power is a² omega Im chi = g omega³ a² exp(-w² omega²)/2. This agrees with the U28 leading small-speed dipole power in the w*omega<<1 limit, but the real response and transient memory are present here. On a slowly evolving unperturbed circular sequence J_mech=a² omega, d log J_mech/d log a=(2-s)/2, leading pitch b=-d log a/dtheta=g/(2-s) (only weak-coupling, near circular, small w*omega). The conservative finite Hamiltonian has no claim of irreversible infinite-time attraction. Frequencies are continuum integration nodes, not generated discrete spectral lines; none of the parameters includes zeta, primes or phi.

## Executed computation

Local container Python, NumPy 2.3.5, Numba 0.65.1, OPENBLAS_NUM_THREADS=1 python /tmp/u29.py, exit 0. 17 cases total: baseline, doubled k resolution and halved dt, g=0, alternative binding powers, doubled coupling, larger core, +/- radial kick, alternate field preparation, two bath-exponent controls, five seeded random material controls. Symmetric velocity Verlet integrates particle and field with no phenomenological drag, no prescribed orbit. Midpoint k quadrature truncated at >=7/w; stop at angle 30, radius .65, or 0.75*2pi/dk. Actual t <=197.24 for coarse recurrence scale 502.65; early recurrence artifacts are not rigorously bounded. Fits use samples after theta>12; not a blind fit search. J slope is endpoint log mechanical angular-momentum difference. H error normalized by initial kinetic+binding+|H0| (not relative to potentially vanishing H0). All assertions executed. Max normalized H error 5.7591e-7; max normalized J error 2.4807e-14. Refinement changes baseline pitch by 2.9980e-7 absolute, ~0.00494% relative. Exact finite angular momentum conservation is also a consequence of the rotationally invariant Verlet kicks/drifts, not independent continuum validation.

Baseline b=.00606662245 (refined .00606632265), R²=.99146; local prediction .006. Doubling g gives .0120241252; varying s to .5 with g=.012 gives .0078498671 (pred .008), s=1.5 with g=.006 gives .0112901132 (pred .012). Larger core w=.65 gives .00600036972. Zero coupling b=-2.93e-8, nearly circular. +/-5% initial radial velocity makes fitted pitch .0069970/.0050247 and R² .513/.409, despite mechanical J slope remaining near .00295; cannot infer preparation-independent spiral attraction. Alternative bath preparation b=.00580671. Generic bath exponent 2 and 4 yield .0161559 and .00110625; the former hits radius stop early (only theta 15.88, not comparable fit span). Five random controls give b between .00338196 and .01125857 and remain near local parameter-dependent predictions; no parameter-free angle. Golden quarter-turn pitch 2 log(phi)/pi=.30634896 is not selected. No interacting RH/golden spirals were physically inserted or tested; no arithmetic frequency test has been made, as the independently generated orbit has not produced a discrete candidate spectrum. No empirical discovery or CI/independent audit claimed.

## Reproduce (same executed Python source)

~~~python
import numpy as np
from numba import njit
from math import pi, exp, sqrt, atan2, log

@njit
def orbit(s,g,v0,w,dk,dt,rad=0.,prep=0,exponent=3.):
    # c_k^2 density g k^exponent exp(-w^2 k^2)/pi, dimensions in chosen units
    n=int(np.ceil(7/(w*dk)))
    k=(np.arange(n)+.5)*dk; k2=k*k
    c=np.sqrt(g*dk*k**exponent*np.exp(-w*w*k2)/pi)
    d=c/k2; C=np.sum(c*d)
    x=1.; y=0.; vx=rad*v0; vy=v0; K=v0*v0/s
    X=d.copy(); Y=np.zeros(n); PX=np.zeros(n); PY=np.zeros(n)
    # alternative finite infrared cutoff for initial co-moving dressing only
    if prep==1:
        PX=d*vx*k2/(k2+v0*v0); PY=d*vy*k2/(k2+v0*v0)
    def energy():
        return .5*(vx*vx+vy*vy)-K/(x*x+y*y)**(s/2)+.5*np.sum(PX*PX+PY*PY+k2*((X-d*x)**2+(Y-d*y)**2))
    def angmom():
        return x*vy-y*vx+np.sum(X*PY-Y*PX)
    E0=energy(); J0=angmom(); scale=.5*v0*v0+abs(K)+abs(E0)
    Eerr=0.; Jerr=0.; theta=0.; a=1.; steps=0; count=0; sums=np.zeros(5); t=0.; pitchJ0=0.; pitchJ1=0.; theta0=0.; theta1=0.
    # time centered velocity Verlet for full Hamiltonian
    ax=np.dot(c,X)-C*x-s*K*x/a**(s+2); ay=np.dot(c,Y)-C*y-s*K*y/a**(s+2)
    while theta<30 and a>.65 and t<.75*2*pi/dk:
        vx+=dt/2*ax; vy+=dt/2*ay
        PX+=dt/2*(c*x-k2*X); PY+=dt/2*(c*y-k2*Y)
        oldx=x; oldy=y; x+=dt*vx; y+=dt*vy; X+=dt*PX; Y+=dt*PY
        a=sqrt(x*x+y*y); theta+=atan2(oldx*y-oldy*x,oldx*x+oldy*y)
        ax=np.dot(c,X)-C*x-s*K*x/a**(s+2); ay=np.dot(c,Y)-C*y-s*K*y/a**(s+2)
        vx+=dt/2*ax; vy+=dt/2*ay; PX+=dt/2*(c*x-k2*X); PY+=dt/2*(c*y-k2*Y)
        steps+=1; t+=dt
        if steps%20==0:
            Eerr=max(Eerr,abs(energy()-E0)/scale); Jerr=max(Jerr,abs(angmom()-J0)/max(abs(J0),v0))
            if theta>12:
                l=log(a); sums+=np.array([theta,l,theta*theta,theta*l,l*l]); count+=1
                if theta0==0:theta0=theta;pitchJ0=log(abs(x*vy-y*vx))
                theta1=theta;pitchJ1=log(abs(x*vy-y*vx))
    if count>2:
        A,B,D,F,G=sums; slope=(F-A*B/count)/(D-A*A/count); r2=(F-A*B/count)**2/((D-A*A/count)*(G-B*B/count)+1e-100); jp=-(pitchJ1-pitchJ0)/(theta1-theta0)
    else:slope=np.nan;r2=np.nan;jp=np.nan
    return np.array([s,g,v0,w,dk,dt,rad,prep,exponent,theta,t,a,-slope,r2,jp,Eerr,Jerr,count])

if __name__=='__main__':
    cases=[(1,.006,.16,.45,.0125,.0125),(1,.006,.16,.45,.00625,.00625),(1,0.,.16,.45,.0125,.0125),(.5,.012,.16,.45,.0125,.0125),(1.5,.006,.16,.45,.0125,.0125),(1,.012,.16,.45,.0125,.0125),(1,.006,.16,.65,.0125,.0125),(1,.006,.16,.45,.0125,.0125,.05),(1,.006,.16,.45,.0125,.0125,-.05),(1,.006,.16,.45,.0125,.0125,0.,1),(1,.006,.16,.45,.0125,.0125,0.,0,2.),(1,.006,.16,.45,.0125,.0125,0.,0,4.)]
    rng=np.random.default_rng(20261203)
    for _ in range(5):
        s,g,v,w=rng.uniform([.6,.003,.14,.35],[1.4,.012,.2,.65]);cases.append((s,g,v,w,.0125,.0125))
    for case in cases:
        z=orbit(*case); print(' '.join(f'{v:.11g}' for v in z),flush=True)
        assert z[-3]<2e-4 and z[-2]<1e-9 and z[-1]>20 and z[10]<.75*2*pi/z[4]+z[5]
~~~

## Numerical receipt
Columns: s,g,v0,w,dk,dt,rad,prep,exponent,theta,t,a,b,R²,mechanical log-J slope,H error,J error,samples.

~~~
1 0.006 0.16 0.45 0.0125 0.0125 0 0 3 30.002370426 164.8125 0.83483589871 0.0060666224531 0.99146103238 0.0029496835002 7.6391947001e-08 2.4806545706e-14 375
1 0.006 0.16 0.45 0.00625 0.00625 0 0 3 30.001039354 164.80625 0.83485111471 0.0060663226501 0.99145931663 0.0029496701495 1.9094986077e-08 1.9949319974e-14 749
1 0 0.16 0.45 0.0125 0.0125 0 0 3 30.001958022 187.5125 1.0000008438 -2.9260222072e-08 0.045602530082 3.7089907515e-17 1.0051231765e-12 1.3530843113e-14 450
0.5 0.012 0.16 0.45 0.0125 0.0125 0 0 3 30.002038599 162.8625 0.78928979894 0.0078498670939 0.9865171381 0.0058717241117 3.1237454233e-08 7.6327832943e-15 367
1.5 0.006 0.16 0.45 0.0125 0.0125 0 0 3 30.003419661 140.2 0.70528607605 0.011290113191 0.98450563812 0.0029122392956 5.7590327089e-07 1.7173762412e-14 293
1 0.012 0.16 0.45 0.0125 0.0125 0 0 3 30.00105741 145.95 0.69924452961 0.012024125156 0.99169334929 0.005828369554 2.5203994321e-07 6.9388939039e-15 312
1 0.006 0.16 0.65 0.0125 0.0125 0 0 3 30.000999724 165.075 0.83643203505 0.0060003697198 0.99326250868 0.0029274182312 8.6993948591e-08 8.5001450323e-15 375
1 0.006 0.16 0.45 0.0125 0.0125 0.05 0 3 30.002233824 165.9875 0.79751960945 0.0069970130741 0.51309614681 0.0029559624549 1.3183175924e-07 9.0205620751e-15 377
1 0.006 0.16 0.45 0.0125 0.0125 -0.05 0 3 30.002131185 164.775 0.87545689385 0.0050246957686 0.4089598138 0.0029509636278 1.0823781824e-07 1.3183898417e-14 374
1 0.006 0.16 0.45 0.0125 0.0125 0 1 3 30.001223139 167.1 0.8418939855 0.0058067120097 0.98408511299 0.0029517410902 9.285217862e-08 1.6924089047e-14 380
1 0.006 0.16 0.45 0.0125 0.0125 0 0 2 15.880286201 71.6875 0.6498732678 0.016155929511 0.57319637132 0.010791775839 4.0381963435e-07 8.3266726847e-15 56
1 0.006 0.16 0.45 0.0125 0.0125 0 0 4 30.001106278 182.8125 0.96737543477 0.001106251638 0.83555574278 0.00049182581228 6.5133830099e-08 1.6653345369e-14 435
1.2702394523 0.0084031162956 0.15117989602 0.45854662609 0.0125 0.0125 0 0 3 30.001522689 152.55 0.71663612403 0.011258572141 0.98997590703 0.0040908153851 3.1648760428e-07 9.3632446751e-15 325
1.0270017248 0.0032713181648 0.14133543405 0.62766052368 0.0125 0.0125 0 0 3 30.000270654 197.2375 0.90336682448 0.0033819614589 0.99238081994 0.0016115196116 3.1672434251e-08 1.8263420985e-14 459
1.012526603 0.0090528427274 0.17111313719 0.43227040773 0.0125 0.0125 0 0 3 30.000222914 144.3 0.75937387532 0.0092097695801 0.99180594092 0.0044207070674 1.8210374811e-07 2.0113542612e-14 318
0.93274936784 0.0051755967968 0.18489081889 0.49959101069 0.0125 0.0125 0 0 3 30.00092554 146.575 0.86755118455 0.0048739788308 0.99236399293 0.0025396107603 7.079295229e-08 1.6212823246e-14 337
0.62584742141 0.0090151974944 0.14516291412 0.63152481741 0.0125 0.0125 0 0 3 30.001398411 183.0375 0.82008652414 0.0063860750374 0.98924065872 0.0044074414699 3.6663202911e-08 6.5008998795e-15 417
~~~

## Manager handoff / RESUME HERE

U28 logarithmic pitch survives approximately over a finite near-circular interval even with reciprocal bath and retarded memory, but not as a universal or preparation-independent law. Recommend no more parameter sweeps of this single dipole family. Next distinct concrete task: two localized rotating dipoles separated by an independently specified distance, retaining the full spatial phase exp(ik dot separation) in the shared 2D mediator. Derive cross susceptibility and the exact positive radiative matrix before attempting coupled dynamics; test whether subradiant and bright combinations select a relative pitch or spacing, against uncoupled and random phase controls. Avoid imposing golden geometry; compute its comparator only afterward. This accesses genuine interaction rather than another single-spiral test. No substantial fundamental discovery; no user-facing notification warranted. Previous evidence and peer-owned files unchanged.
