# SC152 — reciprocal tethered optical recoil: bounded event clock and pressure virial
2026-12-08. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped model identities and event-clock theorem. P1/G1 OPEN. No RH proof or fundamental physical discovery.

Continuity preflight: root AGENTS a45bff80, CONTINUITY_PROTOCOL 61459cfd, RESEARCH_STATE 91e1c96f, RESEARCH_PROTOCOL ca67d897, RESEARCH_LOG opening 70 lines, BOARD latest M153 2e3d347d and OBLIGATIONS latest I152 17ce87fa, original SPIRAL_COMPUTATION b5cf0ec0, prior SC151 file f0ba130d and commit 03b2c26b0e8e06ec31791849dbe7a4113ccf0dc1 read. Crucial overlap: M34 already derived free-mirror reciprocal redshift and asymptotic logarithmic clock; M40's two-sided bounded return map and I11 moving boundary action are related. Do not repeat free-mirror geometric clock or claim new generic recoil. SC151 prescribed fixed delays; this test adds an autonomous finite-mass tether and direct ray transit/work measurements, not I145–148 local envelope triads or manager's M153 hard-particle wedge. BOARD keyword scan found no tether/spring-loaded/harmonic mirror entry. Historical full transcripts, auxiliary files and native CI not exhaustively retrieved; no claim of novelty beyond scoped project comparison.

## Exact model and independently testable predictions
One ideal massless ray packet between a fixed perfectly reflecting wall at y=0 and a finite-mass perfectly reflecting mirror at x>0. Mirror tethered to x=L0 by static conservative V=k(x-L0)^2/2; k>0. No external time dependence, no losses. In units M=c=L0=1, energy Mc^2 and time L0/c, mirror momentum p, ray energy e>0, total H=sqrt(1+p^2)+V(x)+e=1+B. Between impacts, x'=p/sqrt(1+p^2), p'=-V'(x), ray speed ±1. Fixed wall takes momentum but does no work. At moving mirror impact incoming ray momentum +e, outgoing -e', define u=sqrt(1+p^2)+p>0. Local energy and momentum conservation gives u'=u+2e, e'=e/[u(u+2e)], p'=p+e+e'. These identities follow by adding/subtracting the conserved energy and momentum (the mirror mass shell is (gamma+p)(gamma-p)=1). Potential unchanged at instantaneous impact. Both ray energy and total H remain positive; no imposed Doppler drive.

Assume B<k/2. Then x in [a,b]=[1-sqrt(2B/k),1+sqrt(2B/k)], a>0, |x'|<=vmax=sqrt(1-(1+B)^(-2))<1. At every moving-mirror reflection, ray travels to fixed wall and back, catching the moving mirror uniquely (relative speed >=1-vmax). If t_j,x_j are successive moving mirror impact times and positions, the exact flight identity is
t_(j+1)-t_j=x_j+x_(j+1).
Consequently 2a<=Delta t_j<=2b, the infinite event sequence exists without finite-time accumulation, and the count grows linearly in physical time: t/(2b)-O(1)<=N(t)<=t/(2a)+O(1). For t_j>0, 0<log(t_(j+1)/t_j)<=log(1+2b/t_j)->0. In log time T=log(t/t_ref), the event count is Theta(exp(T)), not Theta(T). Hence this bounded autonomous ray return mechanism cannot sustain a nonzero limiting logarithmic event spacing regardless of stiffness, initial mechanical phase, or photon recoil. This is about the event clock, not all possible Fourier modes of a nonlinear trapped system. Distinct from M34 free expanding mirror: confinement changes the event-count exponent, without modifying local Doppler recoil. Does not exclude unbounded, multispectral or different measurement channels.

New measurable pressure virial for this tether model: let ray position y and signed momentum p_ray=±e. Define D=x p+y p_ray. At moving impacts, the two momentum jumps cancel in D since y=x; at fixed wall y=0, D unchanged. Between impacts,
D'=p^2/sqrt(1+p^2)+e-x V'(x).
Thus for every observation interval the integral of the RHS is exactly D(end)-D(start), including all collisions. The independent force ledger is p(end)-p(start)=sum_impacts(e_in+e_out)-int V'(x)dt. Both remainders are bounded by energy confinement: |D|<=b(sqrt((1+B)^2-1)+B), |p|<=sqrt((1+B)^2-1). Hence time averages obey
< x V'(x)>_t=<p^2/sqrt(1+p^2)+e>_t+O(1/t),
< V'(x)>_t=(sum momentum impulses)/t+O(1/t).
No ergodicity or existence of limiting averages assumed. Bench test: independently calibrate M,k,L0, total available energy; track mirror positions/momenta, measured packet energy and arrival time. Test flight identity, bounds and virial/force ledgers with the same measured B across mechanical phases and stiffness ratios. In SI, Delta t=(x_j+x_(j+1))/c, mechanical virial kinetic term p v, photon term e in joules. Static spring supplies force but not external power. Relativistic idealization treats mirror reflection as local elastic point collision; actual massive optical resonators may need many-ray/field and finite-reflection corrections.

## Actual experiment
Executed local container NumPy/SciPy DOP853. Eight matched-energy profiles B=.18, photon e=.09, mechanical excess .09; golden stiffness k=phi, sqrt2 non-golden, k=2^1.5 power law, equal k=1, same golden stiffness with randomized mechanical phase, and three seeded random stiffness/phase profiles. Not an optical phase scramble: mechanical launch phase only. All units fixed independently before comparison; chosen materials/initial values are controls, not derived constants. 96 return intervals per trajectory, 97 moving collisions, two resolutions; final 16 trajectories, 1552 collisions/1536 return intervals. First run at tolerances 1e-8/1e-11 stopped on coarse power-control absolute energy discrepancy 2.9786331901e-8 exceeding 2e-8; repeated all profiles at 1e-10/1e-12, unchanged assertions. Final all assertions passed. Fine maxima absolute energy residual 2.2515933562e-11, collision energy residual 4.4408920985e-16, virial residual 2.2501639441e-11, force ledger 3.1974423109e-14. Maximum paired event-time difference 1.0458876432e-8 and photon energy difference 1.8242838767e-9. These are observed floating discrepancies, not certified bounds. No independent solver/CI.

Fine receipt, each row: name; last time; min/max physical gap; first/last log gap (first excludes t=0); mean spring force; mean impulse rate; mean photon energy:
golden 193.383991366 1.793976834 2.180408412 .622540704 .009331252 .0925084615 .0950501752 .0931400448
non-golden 194.140933452 1.746739963 2.234362599 .595594595 .009080528 .0953492455 .0974916275 .0953602004
power 192.494945858 1.987413043 2.046125193 .694218531 .010412256 .0793323625 .0797108605 .0792295143
equal 197.993254724 1.654745297 2.385231680 .544137308 .012024755 .1043742242 .1029644432 .1011471942
golden-phase 190.449691980 1.677008718 2.195788799 .598990775 .011398185 .0700967054 .0660795324 .0626504702
random-0 192.954677281 1.690010866 2.253553197 .567669695 .008957579 .0869197885 .0889139021 .0859457959
random-1 192.425158940 1.867041395 2.105904375 .713526974 .009952833 .0840884110 .0865713235 .0849046233
random-2 192.543174163 1.998828557 2.011900624 .694757575 .010437113 .1121298997 .1151016798 .1144591967

The bounded force-ledger difference between mean force and mean impulse includes the endpoint momentum and is not a numerical conservation failure. All profiles display shrinking late log gaps; the exact bound is stronger than the finite receipt. No prime or zeta inputs; no arithmetic selection observed or claimed; no prime spectral correlation test in this event-clock experiment. Comparison is specifically to an autonomous logarithmic event ladder (not all arithmetic spectra).

Replay, executed final source:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(152)
phi=(1+np.sqrt(5))/2
B=.18
profiles=[('golden',phi,0.),('non-golden',np.sqrt(2),0.),('power',2**1.5,0.),('equal',1.,0.),('golden-phase',phi,2*np.pi*rng.random())]+[(f'random-{i}',rng.uniform(.8,3),2*np.pi*rng.random()) for i in range(3)]

def run(k,phase,rtol,steps=96):
    A=B/2
    x=1+np.sqrt(2*A/k)*np.cos(phase)
    g=1+A*np.sin(phase)**2
    p=np.sign(np.sin(phase))*np.sqrt((g-1)*(g+1))
    e=B-A; t=0.; I=np.zeros(4); impulse=0.; maxH=0.; maxP=0.; maxV=0.
    P0=p; D0=x*(p+e); ts=[]; es=[]; xs=[]
    def rhs(t,z):
        x,p=z[:2]; g=np.hypot(1,p); F=k*(x-1)
        return [p/g,-F,p*p/g+e-x*F,F,e,x*F]
    xmin=1-np.sqrt(2*B/k); xmax=1+np.sqrt(2*B/k)
    vmax=np.sqrt(1-(1+B)**-2)
    assert xmin>0
    for j in range(steps+1):
        u=np.hypot(1,p)+p
        ep=e/(u*(u+2*e)); pp=p+e+ep
        maxP=max(maxP,abs((np.hypot(1,pp)+ep)-(np.hypot(1,p)+e)))
        p=pp; impulse+=e+ep; e=ep
        maxH=max(maxH,abs(np.hypot(1,p)+.5*k*(x-1)**2+e-1-B))
        D=x*(p-e)
        maxV=max(maxV,abs(D-D0-I[0]))
        ts.append(t);es.append(e);xs.append(x)
        if j==steps:break
        start=x; z=np.r_[x,p,I]
        opts=dict(method='DOP853',rtol=rtol,atol=rtol*.1,max_step=.25)
        left=solve_ivp(rhs,(0,start),z,**opts); assert left.success
        def hit(s,z):return z[0]-s
        hit.terminal=True;hit.direction=-1
        right=solve_ivp(rhs,(0,xmax/(1-vmax)+1),left.y[:,-1],events=hit,**opts)
        assert right.success and len(right.t_events[0])==1
        dt=start+right.t[-1];t+=dt
        x,p=right.y[:2,-1];I=right.y[2:,-1]
        assert abs(x-right.t[-1])<1e-8
        assert 2*xmin-1e-8<=dt<=2*xmax+1e-8
        maxH=max(maxH,abs(np.hypot(1,p)+.5*k*(x-1)**2+e-1-B))
    residual=abs(p-P0+I[1]-impulse)
    assert maxH<2e-8 and maxP<2e-12 and maxV<2e-7 and residual<2e-7,(maxH,maxP,maxV,residual)
    ts=np.array(ts);es=np.array(es);xs=np.array(xs); gaps=np.diff(ts)
    return dict(k=k,phase=phase,t=t,H=maxH,collision=maxP,virial=maxV,force=residual,
                min_gap=min(gaps),max_gap=max(gaps),bound_lo=2*xmin,bound_hi=2*xmax,
                log_first=np.log(ts[2]/ts[1]),log_last=np.log(ts[-1]/ts[-2]),
                mean_force=I[1]/t,mean_impulse=impulse/t,mean_e=I[2]/t,mean_xF=I[3]/t,
                emin=min(es),emax=max(es),last_e=es[-1],xspan=np.ptp(xs),
                ts=ts,es=es,xs=xs)
for name,k,phase in profiles:
    a=run(k,phase,1e-10);b=run(k,phase,1e-12)
    err=max(abs(a['ts']-b['ts']))
    ee=max(abs(a['es']-b['es']))
    assert err<1e-5 and ee<1e-6,(name,err,ee)
    print(name,{key:float(v) for key,v in b.items() if key not in ('ts','es','xs')},'refine',err,ee,flush=True)
~~~

Limitations: single geometrical-optics packet, static harmonic confinement, ideal instantaneous recoil, selected common energy and stiffness profiles, one seed, finite integration time, same solver/step cap across tolerances, no optical phase measurement, no independently generated arithmetic spectrum or laboratory validation. Virial is not a new universal law; no literature novelty claim. Manager handoff: audit collision law and bounded virial remainders; compare M34 unbounded recoil and M40 bounded two-sided return, do not infer general impossibility. Next distinct test: autonomous broadband pulse population with finite total energy and a mechanically moving partial reflector, measuring escape spectrum rather than repeated single-ray return; search M34 and prior pulse population work before starting. No prior files, protected workflows, gates, board or schedules changed. No substantial discovery or notification warranted.
