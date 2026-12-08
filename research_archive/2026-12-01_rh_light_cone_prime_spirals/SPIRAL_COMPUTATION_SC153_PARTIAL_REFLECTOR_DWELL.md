# SC153 — reciprocal broadband partial reflector: finite optical dwell and log-frequency tail
2026-12-08. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped ideal model; P1/G1 OPEN. No RH proof or claim of a fundamental physical law.

Continuity: AGENTS a45bff80, state 91e1c96f, opening 70 lines of log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD M154 29a47f58, OBLIGATIONS I153 f63ce6b6, original SPIRAL_COMPUTATION b5cf0ec0, SC152 commit 40ac3e4555d8c7599fa21e7a7ae2e30b9afc57f2 read. M34 free recoil, M40 confined return and PCE10 multi-packet free-mirror work already exist; SC152 bounded tethered perfect reflection and pressure virial. M154 assigns computation broadband mixing. SC150/151 fixed-delay passive residence budget was a different unitary model. Board and obligations searched for partial reflector/pulse population/broadband pulse. Recovered 23 Nov–1 Dec conversation search confirms prior all-pass prime delays explicitly inserted, arithmetic echo and photon-sphere scaling, but no exact match for this partial-reflector dwell/escape bound; full old transcripts and auxiliary files not exhaustively retrieved. Not a literature novelty claim; no native CI claim.

## Independent physical model

Use SC152's finite-mass mirror with harmonic confinement and fixed left wall. Set M=c=L0=1; H=gamma(p)+k(x-1)^2/2+sum_i e_i+Eesc=1+B; 0<B<k/2, no drive, no incident energy from outside. A finite set of initially internal right/left-going incoherent ray packets carry positive energy e_i=N_i omega_i in units with hbar=1; N_i is continuous wave-action weight, not integer photon count. At every mirror encounter a fixed fraction 1-R of incident action is transmitted without frequency change, 0<R<1. The residual fraction R is reflected elastically with recoil. This is a stipulated ideal frequency-independent splitter, not derived electrodynamics; no optical coherence or interference. Let r=R e, u=gamma+p. Etrans=(1-R)e, e_refl=r/[u(u+2r)], p'=p+r+e_refl, N'=RN. This is the exact SC152 elastic collision with effective incident energy r; transmitted ray momentum and energy unchanged. Energy and momentum of mirror plus both outgoing packets equal the incoming values. Spring and fixed wall account for external force but do no net external power. Use a=1-sqrt(2B/k)>0, b=1+sqrt(2B/k), eta_max=acosh(1+B). All mirror flight speeds are uniformly less than c. After a reflection each packet next hits mirror in x_old+x_new in [2a,2b]; initial residual flight <=2b. This holds with intervening other packet collisions because x(t) remains continuous and uniformly subluminal. A finite number of packets and lower bound on each repeated gap exclude finite-time accumulation. No prime labels or zeta data inserted.

## Theorem: optical escape and finite residence budget, without a small-reflectivity condition

Let Q(t)=sum of internal packet energies, Eesc(t)=sum of transmitted energies by time t. At every completed ray flight, its stored energy is constant and equals the incidence energy e_j at the end. The initial legs may be short; every other completed leg has duration tau_j in [2a,2b]. The unfinished legs contribute nonnegative energy times elapsed time, each elapsed <=2b. Thus exactly, with finite sums over all events:
  integral_0^t Q(s) ds = sum_{j completed} tau_j e_j + sum_{i unfinished} age_i(t) e_i(t).
Since sum_j e_j=Eesc(t)/(1-R), and sum of first incidences <=Q(0),
  2a [Eesc(t)/(1-R)-Q(0)] <= integral_0^t Q <= 2b [Eesc(t)/(1-R)+Q(t)].
All terms in energy-time units. Energy conservation implies Eesc+Q<=B. In particular the upper bound <=2b B/(1-R) at every t, also when naive Doppler amplification per round can exceed 1. Eesc increases to <=B. The sum of ALL incidence energies is finite; for each packet the next incidence energy equals its present reflected energy, so Q(t)->0 since every packet encounters the reflector indefinitely (finite number of packets). Hence infinite-time dwell obeys the same sandwich with Q(t) omitted:
  2a[Eesc(infty)/(1-R)-Q(0)] <= integral_0^infty Q <= 2b Eesc(infty)/(1-R).
The result excludes indefinitely maintained nonzero optical energy or divergent total optical residence in this model for every fixed R<1, even if the mirror can feed energy back into the field. It does not guarantee a universal exponential *energy* decay rate, and is not uniform as R->1. Stronger than a small-R product estimate and independent of golden preparation. SI restore 2a/c and 2b/c, energies in joules. Independently measure Q(t), Eesc(t), initial energy and cavity bounds; the exact ledger is testable without a frequency fit.

## Separate observable: escaped action log-frequency displacement

Rapidity eta=asinh(p), u=exp(eta), u'=u+2r. Frequency changes by exp[-(eta+eta')], hence every reflection moves log(omega) by at most L=2 eta_max. A tagged initial packet of weight N0 supplies outgoing action (1-R)N0 R^m after exactly m previous reflections, independent of mechanical motion. Thus on the normalized escaped action measure, with Z=log(omega_escape/omega_initial) tagged by origin, P(|Z|>=z)<=R^ceil(z/L) for z>0. For q>=0 with R exp(qL)<1,
  E exp(q|Z|) <= (1-R)/(1-R exp(qL)).
This is an upper bound not a sharp tail exponent. A conservative sufficient optical-energy contraction condition is R exp(L)<1; remaining e_i<=e_i(0)[R exp(L)]^m. Above that condition the dwell theorem still applies. The measured attenuation scale depends on R and B, not universally 1/2. Output action is not output energy, and absolute escape frequencies include the chosen initial spectrum. No claim of arithmetic exclusion from the mere existence of a tail bound. No prime correlation statistic in this incoherent ray test.

## Executed experiment

Local container Python NumPy/SciPy DOP853, seed 153. Eight matched-total-energy profiles, B=.18, initial optical energy .09 split equally among 8 packets; common random positions and directions. Golden k=phi and log-spaced launch frequencies, non-golden sqrt2, power-law frequencies with k=2^1.5, equal, randomized golden mechanical phase, three random stiffness/phase/spectrum profiles. These are selected controls not derived constants; spectra and stiffness co-vary, so not an isolated golden-causality test. No coherent optical phase in the model. R=.2,.8,.95, two numerical resolutions, 48 integrations, 320 mirror encounters per integration = 15360 encounters; all assertions passed. Every packet had 40 completed hits. At B=.18 L=1.182692190, sufficient R<exp(-L) about .306; two higher reflectivities lie above this sufficient bound. Maximum fine energy error 3.340711041e-11, collision discrepancy <=4e-16, dwell decomposition discrepancy 7.556455461e-15, max coarse/fine escape difference 4.407357812e-11, max coarse/fine dwell difference 1.875236855e-9. Same solver at both resolutions; not rigorous error bounds or independent replay.

Fine output summary per row: R, profile, escaped energy, residual optical energy, dwell integral, energy-weighted mean absolute log frequency, SD. Frequency unit is fixed by initial base frequency 1; mean here is log(omega/1), not tagged log shift.
.2 golden .1060321508 2.0610e-29 .2028277801 .4236883658 .3608431433
.2 non-golden .1069021636 2.0043e-29 .2055319195 .3743150820 .3514007567
.2 power .1024582310 9.9614e-30 .1950216924 .8391925403 .4604775549
.2 equal .1090870410 1.3605e-29 .2141677732 .2488853562 .3545678474
.2 golden-phase .1040902001 1.9294e-29 .1898425589 .4010425880 .3477314078
.2 random-0 .1055797734 1.7306e-29 .2123062272 .8372685446 .4597110807
.2 random-1 .1071258248 1.6289e-29 .2185217522 .8714768713 .4471849047
.2 random-2 .0841610977 4.4373e-30 .1133655047 .4675775088 .2765027121
.8 golden .1247477575 1.48944e-5 1.190474101 .5883635782 .3418690132
.8 non-golden .1265813481 1.68389e-5 1.205299288 .5446216326 .3322314064
.8 power .1197353134 1.35074e-5 1.158466736 1.009858348 .4535770174
.8 equal .1318171262 2.49101e-5 1.252439053 .4380100124 .3340257798
.8 golden-phase .1188138766 1.44109e-5 1.118109389 .5464808289 .3605039146
.8 random-0 .1258617410 2.25487e-5 1.220627361 1.018864171 .4575151668
.8 random-1 .1304222123 1.78251e-5 1.257360823 1.063630772 .4211105457
.8 random-2 .0696668301 5.96263e-6 .5712523176 .3277404753 .4148679460
.95 golden .1096982562 .01963264121 4.403690752 .6643312208 .519942091
.95 non-golden .1111758654 .02065087509 4.458698131 .6275679338 .5313506797
.95 power .1060351470 .01745969961 4.294171720 1.054456092 .5341420503
.95 equal .1152887541 .01739933817 4.620228944 .5351091392 .5719825887
.95 golden-phase .1041158333 .01811285237 4.147302511 .6071615696 .5075351176
.95 random-0 .1112293831 .01388825217 4.491352272 1.149798587 .6399043058
.95 random-1 .1151123635 .01512360267 4.637251959 1.166011530 .5872009538
.95 random-2 .0584690535 .008297550751 2.113972785 .3311147463 .5138868388
Action fractions left after 40 encounters per ray: .2^40=1.099511628e-28; .8^40=.0001329227996; .95^40=.1285121566. This action result is by model construction, not an emergent observation. Escape energy can exceed initial optical energy through mirror work. No evidence of universal logarithmic frequency scale; differences in launch spectra preclude an isolated arithmetic inference.

Replay, executed source:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(153)
phi=(1+np.sqrt(5))/2
B=.18; E0=.09; n=8
profiles=[('golden',phi,0.,phi**(np.arange(n)/n)),('non-golden',np.sqrt(2),0.,np.sqrt(2)**(np.arange(n)/n)),('power',2**1.5,0.,(1+np.arange(n))**.5),('equal',1.,0.,np.ones(n)),('golden-phase',phi,2*np.pi*rng.random(),phi**(np.arange(n)/n))]
profiles += [(f'random-{i}',rng.uniform(.8,3),rng.uniform(0,2*np.pi),np.exp(rng.uniform(0,1,n))) for i in range(3)]
# same launch positions across profiles except one randomized mechanical phase; initial energy split equally
positions=rng.uniform(0,1,n); dirs=rng.choice([-1,1],n)

def run(k,phase,w0,R,tol,rounds=40):
    a=1-np.sqrt(2*B/k); b=1+np.sqrt(2*B/k); eta=np.arccosh(1+B); L=2*eta
    x=1+np.sqrt(2*(B-E0)/k)*np.cos(phase); g=1+(B-E0)*np.sin(phase)**2
    p=np.sign(np.sin(phase))*np.sqrt((g-1)*(g+1)); t=0.
    # ray approaches moving mirror when t-c[i]=x(t), possibly after fixed wall bounce
    c=-dirs*positions*x; last=np.zeros(n); e=np.full(n,E0/n); w=w0.copy(); N=e/w; N0=N.copy(); counts=np.zeros(n,int)
    esc=0.; I=0.; Hmax=0.; Dmax=0.; logmax=0.; gapmax=0.; escaped_n=0.; output=[]; hist=[]
    for j in range(rounds*n):
        i=int(np.argmin(c)); total=e.sum(); tprev=t
        def rhs(s,z):
            return [z[1]/np.hypot(1,z[1]),-k*(z[0]-1)]
        def hit(s,z):return z[0]-(s-c[i])
        hit.terminal=True; hit.direction=-1
        sol=solve_ivp(rhs,(t,t+2*b+1),[x,p],events=hit,method='DOP853',rtol=tol,atol=tol*.1,max_step=.25)
        assert sol.success and len(sol.t_events[0])==1
        t=sol.t[-1]; x,p=sol.y[:,-1]; I+=(t-tprev)*total
        inc=e[i]; d=t-last[i]; assert d<=2*b+1e-8 and (counts[i]==0 or d>=2*a-1e-8)
        gapmax=max(gapmax,d); last[i]=t; c[i]=t+x
        r=R*inc; u=np.hypot(1,p)+p; er=r/(u*(u+2*r)); pp=p+r+er
        Etrans=(1-R)*inc; ntrans=(1-R)*N[i]; esc+=Etrans; escaped_n+=ntrans
        output.append((t,w[i],Etrans,ntrans,counts[i])); Dmax=max(Dmax,abs(np.hypot(1,pp)+er+Etrans-np.hypot(1,p)-inc))
        p=pp; e[i]=er; N[i]*=R; w[i]=er/N[i]; counts[i]+=1
        logmax=max(logmax,abs(np.log(w[i]/w0[i]))/counts[i]); assert logmax<=L+1e-9
        Hmax=max(Hmax,abs(np.hypot(1,p)+.5*k*(x-1)**2+e.sum()+esc-1-B))
        assert abs(N[i]-N0[i]*R**counts[i])<=1e-12
        # exact dwell accounting including unfinished legs
        # completed dwell weighted by actual incidence; compute independently from output event durations
        hist.append((inc,d))
        if R*np.exp(L)<1:
            assert np.all(e<=E0/n*(R*np.exp(L))**counts*(1+1e-9))
    unfinished=np.dot(e,t-last); completed=sum(v*d for v,d in hist)
    dwell_error=abs(I-completed-unfinished); upper=2*b*(esc/(1-R)+e.sum())
    lower=2*a*(esc/(1-R)-E0)
    assert lower-1e-8<=I<=upper+1e-8
    assert Hmax<2e-8 and Dmax<1e-12 and dwell_error<1e-10 and abs(escaped_n+N.sum()-N0.sum())<1e-12
    out=np.array(output); shift=np.log(out[:,1]); weight=out[:,2]/esc
    return dict(H=Hmax,collision=Dmax,dwell=dwell_error,t=t,esc=esc,remaining=e.sum(),I=I,lo=lower,hi=upper,logstep=logmax,L=L,depthmin=int(min(counts)),depthmax=int(max(counts)),meanlog=np.dot(weight,shift),sdlog=np.sqrt(np.dot(weight,(shift-np.dot(weight,shift))**2)),Nleft=N.sum()/N0.sum(),gapmax=gapmax)
for R in [.2,.8,.95]:
 for name,k,phase,w in profiles:
    A=run(k,phase,w,R,1e-10); C=run(k,phase,w,R,1e-12)
    assert abs(A['esc']-C['esc'])<1e-7 and abs(A['I']-C['I'])<1e-6
    print(R,name,' '.join(f'{key}={v:.10g}' for key,v in C.items()),'refine',abs(A['esc']-C['esc']),abs(A['I']-C['I']),flush=True)
~~~

Limitations: continuous ray action and ideal splitting law, selected finite initial energy, static harmonic confinement, no wave coherence/phase-scramble or frequency-dependent reflectivity, finite times/one seed, same solver, launch spectral and stiffness changes confounded, no independent CI or laboratory verification. For exactly coincident hits a deterministic packet ordering is assumed; experiment used distinct hit times, theorem valid for any consistent energy-conserving ordering. Manager handoff: audit dwell sandwich and tagged action measure separately; do not mistake action threshold for RH or universal exponential energy decay. Next distinct test: frequency-selective passive escape with independently calibrated reflectivity and a coherent wave field, compare whether phase cancellation yields any new observable beyond ordinary filter response; check SC150/151 and manager/interactions escape lane to avoid repetition. No further ideal ray sweeps warranted. No previous files, board, physical gates, workflows or schedules changed. No substantial fundamental discovery or decisive broad falsification, no user notification.
