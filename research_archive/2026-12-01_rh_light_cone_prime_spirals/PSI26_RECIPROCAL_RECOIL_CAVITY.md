# PSI26 — 2026-12-03 — reciprocal moving-boundary cavity: exact recoil and discrete log-time recurrence

Preflight: root AGENTS and continuity read; BOARD latest M31 and lane handoffs read, owned SPIRAL_INTERACTIONS tail PSI21 and PSI25_LOCAL_SERIAL_SCATTERING.md (previous commit 505fcf64a1d467e6a225b88b9c67113c3facb10e) read. PSI24/25 completed the many-channel and static serial-scattering routes. PSI19_MULTICHANNEL_SCALE_SCATTERING.md mentions previous C26 causal Doppler recoil; LOG_TIME.md describes momentum-reservoir recoil constraints and accelerated proper clocks, not this exact two-free-mirror return map. Full C26 record and earlier conversation transcripts not exhaustively recovered; no priority claim or assertion that recoil physics is novel. Manager's M31 next dilation observable is distinct (no edits or reassignment). Background on prescribed mirror Doppler shift: https://doi.org/10.1088/0143-0807/26/4/009 ; on finite-mass single-mirror recoil, https://pureportal.strath.ac.uk/files-asset/6515319/recoil.pdf (search excerpt, not full paper). Here the new scoped calculation is the repeated self-consistent elastic event map and its simultaneous geometric/timing prediction. No arithmetic input.

## Autonomous causal physical model

Two freely translating massive perfectly reflecting mirrors, left mass mL and right mass mR, with one right-going localized massless pulse between them, in 1+1 Minkowski spacetime. Initial pulse at left mirror just after a reflection (or prepared outgoing there), gap d>0, photon energy E>0, vL<=0<=vR, all speeds <1. Units c=1, masses expressed as rest energies, lengths and times in consistent units. Each collision is instantaneous, elastic, exactly conserves two-body four-momentum, and preserves mirror rest mass. Between events all three objects move freely on timelike/null worldlines. No external driving or preassigned mirror trajectory. This is a geometrical-ray/point-particle recoil idealization, not a full moving-boundary field theory; no vacuum particle creation, diffraction, finite reflectivity, mechanical internal deformation or quantum entanglement is included.

At the n-th left departure define a=E_R+p_R>0, b=E_L-p_L>0, x=2E>0. Then opposite light-cone components are mR^2/a and mL^2/b. Total conserved light-cone momenta are C=a+mL^2/b+x and D=mR^2/a+b. At right hit outgoing left-moving pulse has minus component y and right mirror has plus a':
 a'=a+x, y=mR^2*x/(a*a').
At next left hit:
 b'=b+y, x'=mL^2*y/(b*b').
These follow directly from the two conservation equations at each collision and positive mass shell, so both mirrors receive positive outward momentum, the pulse loses energy for the initial receding class, and the global conservation is exact. This is reciprocal inelastic frequency conversion of the light alone, not an externally prescribed Doppler multiplier; overall scattering is elastic.

Eliminate b using D: the exact right-mirror return map at successive left departures is
 F(a)=C-mL^2*a/(D*a-mR^2).
Its fixed points A_+>A_- are roots of D A^2-(CD+mR^2-mL^2)A+C mR^2=0. The initial physical a has D*a-mR^2>0 and F(a)-a=x>0, so lies strictly between the two distinct real roots. F is strictly increasing on [a,A_+], maps that interval into itself, and iteration increases to A=A_+ (the smaller fixed point is below a). B=D-mR^2/A>0. The larger root has multiplier
 r=F'(A)=(mL*mR/(A*B))^2 in (0,1):
 F(a)-a=-D*(a-A_+)*(a-A_-)/(D*a-mR^2), hence F'(A)-1<0.
The exact Mobius cross-ratio identity is
 (A-a_n)/(a_n-A_-) = r^n (A-a_0)/(a_0-A_-).
It follows either by factoring F(a)-A_± or evaluating the constant at A. Consequently x_n=a_(n+1)-a_n ~ K r^n, K>0. For all finite n a_n is interior; x_n never zero. Mirror velocities tend to independently computable limits from the initial C,D, mL,mR, not any externally chosen scale ratio.

## Real time and an exact stroboscopic invariant

At left departure use simultaneous positions in the chosen inertial frame, gap d_n and time t_n. Velocities vR=(a^2-mR^2)/(a^2+mR^2), vL=(mL^2-b^2)/(mL^2+b^2). Right hit after dt_R=d/(1-vR), with simultaneous gap d_R=d*(1-vL)/(1-vR). Left hit after dt_L=d_R/(1+vL), with updated right speed vR' computed from a'. Thus the exact gap and time updates are
 d'/d=((1-vL)/(1+vL))*((1+vR')/(1-vR)),
 t'-t=2*d/((1-vR)*(1+vL)).
All times are positive and subluminal mirror motion ensures each hit occurs; no imposed timing. Combining with the two recoil formulas yields the exact invariant
 I=x*d*b*(a^2+mR^2)/a.
Indeed x'd'/(xd)=(a'/a)*(b/b')*(a^2+mR^2)/(a'^2+mR^2). I is a stroboscopic constant within the chosen inertial frame, not asserted to be a Lorentz scalar. This supplies an independent measurable relation between the pulse energy, cavity gap and both mirror momenta. Its dimensions in c=1 units are energy cubed times length, not dimensionless.

The asymptotic gap ratio is 1/r by substituting limiting velocities (Doppler factors). From the cross-ratio and invariant, d_n ~ J r^(-n) with J>0. Let H=2/((1-vR_inf)*(1+vL_inf)). Summing the time increments or using geometric domination gives t_n/d_n -> H*r/(1-r), hence
 lim E_n*t_n=I*A*H*r/[2*B*(A^2+mR^2)*(1-r)].
Therefore successive reflections have constant asymptotic spacing log(1/r) in log(t/t_ref), and sampled photon frequency E_n/hbar decays as t_n^-1, with coefficient fixed independently by initial momenta and gap. At fixed detector positions pulse arrival and detectability are a different observable; actual sampled events are at moving mirrors. The result is an asymptotic log-time event train, not a stationary physical-frequency Fourier spectrum. Its ideal limiting comb has just one generator 2pi/log(1/r), and cannot contain both log 2 and log 3 up to common nonzero calibration (their ratio is irrational by unique factorization). No prime-labelled branches, zeta amplitudes, phi, half-energy criterion or claimed RH inference. Ordinary prescribed receding mirrors also give constant gap-energy product and geometric recurrence; the finite-mass prediction here is the recoil correction and independently determined asymptotic multiplier. Static prescribed mirrors are the no-redshift control.

## Executed certificate

Local Python mpmath, 150 decimal-digit working precision, exact event stepping of the idealized mechanical model, no CI/laboratory test. 32 autonomous parameter sets: 4 fixed, 4 power-law mass ratio controls 2^p with p=.5,1,2,3, 24 seeded independent random masses/speeds/initial energies/gaps. 1969 round trips (3938 collision updates). 3 prescribed-speed control sequences of 100 rounds. Final run exit 0. Maximum relative residuals (independent position gap formula, both total light-cone momenta, corrected invariant, closed cross-ratio): 3.0241878e-151, 6.1098727e-151, 9.1648091e-150, 2.2024192e-103. Max final relative discrepancies (energy ratio, gap ratio, asymptotic E*t, local power exponent 1): 3.8377266e-39, 4.6976885e-39, 2.749681e-37, 4.3515509e-37. These tiny arithmetic residuals reflect chosen high precision and very late idealized events, NOT experimental precision or rigorous interval arithmetic. r ranged .05756776765 to .41248074365. For equal masses initially at rest E0=.05,d0=1, r=.4118333471097152, E*t limit=.0913148883646409. For mass ratio 2, rest E0=.2,d0=1, r=.22027779564130054, E*t=.17065980980891274. Four power-law controls yielded r=.27567897455,.29866929665,.33186637000,.35137032207. Prescribed speeds (0,0),(-.1,.2),(-.25,.1) yield r=1,.54545454545,.49090909091 and unchanged E*d=.1 by construction (external mechanical work not modeled).

Two failed intermediate assertions retained explicitly: initial candidate invariant x*d*b/a was WRONG (equal-mass rest case relative error .24132372); independent ballistic positions exposed omission of the pre-collision right velocity denominator. Corrected analytically as above; not a relaxed assertion. Second run with 100-digit precision lost cross-ratio relative accuracy at extremely small A-a (one case error 3.0102399e-53 versus 1e-55 tolerance). Increased to 150 digits without changing thresholds, succeeded. Not a guarantee of more digits than shown.

Reproduction (executed code; output formatting shortened):
~~~python
import mpmath as mp
import random
mp.mp.dps=150
M=mp.mpf
rng=random.Random(20261203)
def test(mL,mR,vL,vR,E0,d0):
    mL,mR,vL,vR,E0,d0=map(lambda x:M(str(x)),(mL,mR,vL,vR,E0,d0))
    a=mR*mp.sqrt((1+vR)/(1-vR)); b=mL*mp.sqrt((1-vL)/(1+vL)); x=2*E0
    C=a+mL*mL/b+x; D=mR*mR/a+b
    Q=C*D+mR*mR-mL*mL
    A=(Q+mp.sqrt(Q*Q-4*D*C*mR*mR))/(2*D)
    Am=C*mR*mR/(D*A); B=D-mR*mR/A
    r=(mL*mR/(A*B))**2
    assert 0<r<1 and Am<a<A
    q0=(A-a)/(a-Am); I=x*d0*b*(a*a+mR*mR)/a
    H=2/((1-(A*A-mR*mR)/(A*A+mR*mR))*(1-(B*B-mL*mL)/(B*B+mL*mL)))
    et_lim=I*A/(2*B*(A*A+mR*mR))*H*r/(1-r)
    N=int(mp.ceil(mp.log(M('1e-35'))/mp.log(r)))+10
    L=M(0); R=d0; t=M(0); d=d0; err=[M(0)]*4
    old=None
    for n in range(N):
        a0,b0,x0,dold,told=a,b,x,d,t
        vR=(a*a-mR*mR)/(a*a+mR*mR); vL=(mL*mL-b*b)/(mL*mL+b*b)
        dt=d/(1-vR); L+=vL*dt;R+=vR*dt;t+=dt; dr=R-L
        err[0]=max(err[0],abs(dr-d*(1-vL)/(1-vR))/dr)
        a+=x; y=mR*mR*x/(a0*a)
        vRp=(a*a-mR*mR)/(a*a+mR*mR)
        dt=dr/(1+vL);R+=vRp*dt;L+=vL*dt;t+=dt;d=R-L
        b+=y; x=mL*mL*y/(b0*b)
        for j,xx in enumerate([a+mL*mL/b+x,mR*mR/a+b]):
            err[1]=max(err[1],abs(xx/[C,D][j]-1))
        err[2]=max(err[2],abs(x*d*b*(a*a+mR*mR)/a/I-1))
        q=(A-a)/(a-Am)
        err[3]=max(err[3],abs(q/(q0*r**(n+1))-1))
        old=(x0,dold,told)
    x0,dold,told=old
    slope=-mp.log(x/x0)/mp.log(t/told)
    asym=[abs(x/x0/r-1),abs(d/dold*r-1),abs(x*t/(2*et_lim)-1),abs(slope-1)]
    assert max(err)<M('1e-55') and max(asym)<M('1e-30')
    return r,N,err,asym,slope,et_lim
cases=[(1,1,0,0,.05,1),(1,2,0,0,.2,1),(1,1,-.1,.2,.15,1),(2,.7,-.2,.05,.1,2)]
for p in [.5,1,2,3]:
    cases.append((1,2**p,-.07,.11,.12,1.5))
for i in range(24):
    cases.append((rng.uniform(.5,3),rng.uniform(.5,3),-rng.uniform(0,.35),rng.uniform(0,.35),rng.uniform(.03,.6),rng.uniform(.5,2)))
rows=[test(*p) for p in cases]
for i,row in enumerate(rows):
    print(i,'r',float(row[0]),'N',row[1],'Et',float(row[5]))
print('total cycles',sum(r[1] for r in rows),'r range',float(min(r[0] for r in rows)),float(max(r[0] for r in rows)))
print('max residuals',[mp.nstr(max(r[2][i] for r in rows),8) for i in range(4)])
print('max asymptotic residuals',[mp.nstr(max(r[3][i] for r in rows),8) for i in range(4)])
for vl,vr in [(0.,0.),(-.1,.2),(-.25,.1)]:
    vr,vl=M(str(vr)),M(str(vl));rho=(1-vr)*(1+vl)/((1+vr)*(1-vl))
    e,d=M('0.1'),M(1)
    for _ in range(100):
        e*=rho;d/=rho
    assert abs(e*d/M('.1')-1)<M('1e-95')
    print('prescribed control',float(vl),float(vr),float(rho),'Etimesgap',float(e*d))
~~~

## Physical discrimination / manager handoff

Use independently calibrated mirror masses, initial momenta, gap and pulse energy. In a recoil-sensitive finite ideal cavity measure successive reflected pulse frequencies, flight times and mirror momenta, compare the invariant and cross-ratio without fitting r; compare external fixed-speed and static controls. A classical wave packet would require an independently checked coherent radiation-pressure impulse and narrow-band geometric-optics validity. Wavelength and pulse duration grow with redshift; ideal localization, reflection losses, relativistic mirror recoil, readout backreaction, environmental noise and full moving-boundary QFT would need separate validation. The ideal model does not include overlapping pulses or interference, so it does not settle prime spiral signed cancellation. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped map, invariant, asymptotic and numerical checks; P1 OPEN. Generic continuous initial data determine the single scale ratio, not universal arithmetic selection. This is a negative control and no fundamental physical discovery notification is justified. No old records, gates, workflows, manager board or schedule edits. Next, subject to manager, investigate more than one counterpropagating pulse with shared recoil and noncommuting return maps, only if a distinct signed mixing observable survives the conservation constraints; avoid repetition of single-ladder or passive geometry studies. Independent audit requested. RESUME HERE: read latest BOARD and this note; do not promote the single-ladder result to a physical law or use it as RH proof.
