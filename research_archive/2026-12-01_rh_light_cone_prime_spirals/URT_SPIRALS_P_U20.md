# P-U20 — independent propagation loops and exact nonlinear dark channels (2026-12-02 UTC)

P1 OPEN. URT Spiral Structure lane; CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped reduced-model symmetry and executed finite tests. Independent audit requested; no notification warranted. Preflight AGENTS.md; docs/CONTINUITY_PROTOCOL.md blob 61459cfddab270c187cf628ed60b84749d290a0c; BOARD.md M22 blob 264d7018d1243817d94580dad749533fd06893cc; U19 blob 85263b3f0d50057ac45d2153df2a5032e17baab0 and U18 blob fddef9d9ac7d7870a8b01e0a4c10f8ee5a8efc7b. U20 path absent on fetch before writing. U19 established different conversion for global versus local string constitutive laws. M22 requests independently specified propagation loops and nonlinear overlap. Prior U17-U19 action/selection-rule work preserved. Unrelated Cathedral state and full historical transcripts not reread; separate RH-as-physics project. No changes to board, gates, workflows or schedules.

## Hypothesis and physical prediction

Could independent propagation delays and two nonlinear contact pathways select a geometry-independent phase law? Use two nondispersive scalar elastic rings of circumference 2*pi*R_i and identical free wave speed, with two reciprocal nonlinear links responding to difference of local averaged longitudinal strains. The radius ratio R_B/R_A is independent geometry, not a fitted target. Scale lengths by physical R_A, time by R_A/c, displacement by U, energy by pi*rho*c^2*U^2/R_A for common line density rho. Hence R_A=1, R_B=R and normalized mass-orthogonal basis cos(nx/R_i)/sqrt(R_i), sin(nx/R_i)/sqrt(R_i), n>=1, with inner product (1/pi) integral over circumference. Translation zero modes decouple from strain; set them to zero. Bare w_n=n/R_i. For each pad at angle theta let D_i(theta) be the row of modal strain coefficients (-k*sin(n theta),k*cos(n theta))*exp(-a^2*k^2/2)/sqrt(R_i), k=n/R_i. This is convolution with an independently specified even periodized Gaussian strain pad of physical width a*R_A, here a=.17; not a point coupling or exact finite-speed model within the pads. Propagation around each bare ring is the ordinary 1D wave equation with exact round-trip delay 2*pi*R_i (physical delay 2*pi*R_i^phys/c). The coupling is an effective instantaneous lumped elastic link; finite propagation inside actual links and pads is omitted.

Place the two source pads at angles -pi/3,+pi/3, receiver pads at 0,alpha. Denote strain differences z_l=D_A(theta_l)q_A-D_B(phi_l)q_B. Use H=1/2 sum(p_j^2+w_j^2 q_j^2)+(g/P)sum_l z_l^P, even P=4 or 6, g>0. This is positive conservative reciprocal dynamics (not a prescribed pump, all wave coordinates evolve). Physical link energy prefactor is the energy unit times g/P with dimensionless strain z (physical strain difference U*z/R_A). No golden or zeta input in the constitutive law. Launch only the source sine fundamental, q_A,1s=A, p=0, receiver empty.

**Exact dark-channel result.** Simultaneously reflect source angle theta->-theta and receiver angle phi->alpha-phi, and negate each displacement field. Derivatives and the even smoothing kernel then transform each strain to its partner strain without sign reversal. The two links are identical, so this transformation exchanges z_1,z_2 and leaves the Hamiltonian invariant. The initial state is fixed, and uniqueness of finite-dimensional Hamiltonian evolution implies it stays fixed. Thus z_1(t)=z_2(t) exactly. The receiver force on its nth cos/sin pair is g*z_1^(P-1) times the vector D_B(0)+D_B(alpha) restricted to that pair. Its Euclidean magnitude is 2g*|z_1|^(P-1)*k*exp(-a^2*k^2/2)*|cos(n alpha/2)|/sqrt(R). If n alpha is an odd multiple of pi, both force components vanish identically. That receiver mode remains empty at all times, for any amplitude and any positive g, in every finite mode cutoff including the mode; conditional on uniqueness of smooth continuum evolution the same symmetry argument applies there. No assertion of a continuum convergence bound. This is stronger than a first-order cancellation and independent of round-trip delay. For alpha=pi all odd receiver modes are dark; for alpha=pi/2 modes n=2 mod 4 are dark. If one changes the relative source phase, makes pad coefficients unequal or breaks combined reflection, the exact argument no longer applies.

**Weak-excitation observable.** For fixed finite observation time and cutoff, source leading amplitude A cos t and receiver initially zero. Smooth finite ODE dependence gives q/A and p/A differing from linear evolution by O(g*A^(P-2)); first receiver force is g*A^(P-1)*C^(P-1)*[D_B(0)+D_B(alpha)]*cos^(P-1)t, C=exp(-a^2/2)/2. Remainder O(g^2*A^(2P-3)) for fixed time and parameters, not uniform on nonlinear time scales. For quartic P=4, cos^3 t=(3 cos t+cos 3t)/4. Resonance requires n/R=1 or 3 and non-dark overlap. At t=2*pi*m the leading resonant signed receiver momentum is F_n*c_h*t/2, where F_n=g*A^3*C^3*[D_B(0)+D_B(alpha)]_n, c_1=3/4,c_3=1/4. Nonresonant forced modes are bounded at this perturbative order for fixed nonzero detuning; no uniform bound as detuning vanishes. For P=6 temporal harmonics 1,3,5 have coefficients 10/16,5/16,1/16 and force scales A^5. Therefore at fixed observation time, the leading normalized receiver energy scales A^(2P-4) where the leading response is nonzero. At R=1 the quartic resonances n=1,3 are dark for alpha=pi, enabled for alpha=pi/2; at R=2 the resonances n=2,6 are enabled for alpha=pi, dark for alpha=pi/2. These are distinct physical controls with identical free loop delays for each fixed R. For golden R=phi no n/R is exactly 1,3 (or 5), likewise any irrational R; many non-golden ratios also lack these low-order resonances. No assertion of absence of arbitrary nonlinear high-order resonances, frequency locking or broadband transfer. No endogenous radius evolution in this model; cannot claim dynamical selection of radii. The wave interference is real in this model, but neither URT nor the RH spirals are independently generated. Arithmetic is not encoded into the wave laws.

Physical test: independently measure bare loop round-trip times by pulse return, match free delays across a pair of trials, move receiver contact separation from half to quarter circumference while maintaining equal link constitutive law and source pad geometry. Measure signed modal velocities and total receiver energy; parity-resolved spectra discriminate this mechanism from a delay-only interpretation. Independently measure pad profile, attenuation and link energy exchange. Losses, finite link travel, cross-sectional dispersion, unequal contacts and noise can break exact symmetry. No fitted constants, no lab data or literature-priority claim.

## Executed numerical results

Python NumPy 2.3.5, SciPy 1.17.0, OPENBLAS_NUM_THREADS=1; final script exit 0. 34 coupled finite Hamiltonian integrations: 20 geometry/cutoff cases, 6 amplitude/power cases (includes one duplicate baseline), 8 seeded material/geometry random controls. 5 independent free-ring synthetic pulse-return evaluations. Free delays for R=1,2,phi,1.4,1.9: 6.2831853072,12.5663706144,10.1664073846,8.7964594301,11.9380520836; normalized return correlations 1 within rounding. The sampling grid is scaled by R and includes the predicted recurrence exactly, so this is a synthetic consistency check of the free wave response, not independent experimental discovery or precision estimation.

For N=16, A=.12, g=.4, eight source periods, peak receiver *bare* energy divided by initial total energy (alpha=pi then pi/2):
 R=1: 1.76171256e-5, 5.67608778e-4
 R=2: 5.68237841e-4, 1.42718010e-5
 R=phi: 3.32012820e-5, 6.02600001e-5
 R=1.4: 2.92546302e-5, 2.34907029e-5
 R=1.9: 2.18004944e-4, 1.23126994e-5.
Thus swapping contact separation reverses the transfer ordering for R=1 versus R=2, while bare delay is unchanged within each pair. Peak transfer is ~32.2-fold greater with the enabled contacts at R=1 and ~39.8-fold at R=2 in these finite runs. Near-resonant 1.9 also transfers substantial energy despite lacking exact resonance. Golden samples are not distinguished: 8 randomized R/alpha/g controls had peak receiver fraction between 9.38773e-6 and 1.49738e-4. No statistical inference. Dark-mode peak energy fraction max 7.95709e-34 across all dark modes of tested cases. The signed measured/predicted resonant momentum projection at the enabled baseline N=16 cases R=1,2 was .967000184,.967486895. For the R=1 enabled quartic amplitude sweep A=.06,.12,.24, ratios .994535632,.967000184,.752824322; peak receiver fractions 3.64585905e-5,5.67608778e-4,.00792385420. Sextic controls ratios .999963738,.999906692,.998394469, peak fractions 5.69546768e-11,8.11191409e-9,2.07096311e-6. The smallest sextic transfer is especially sensitive to numerical accuracy; no quantitative universal scaling fit asserted. Max energy drift 6.50649e-9 (smallest sextic amplitude, relative total energy; no certified numerical error bound). Largest absolute difference in peak receiver fraction between N=8 and 16 was 4.33753e-6; some small peaks have noticeable relative differences, especially R=2 off-resonant controls. No rigorous continuum convergence or high-frequency transfer claim. Dark symmetry is exact separately from numerical precision.

## Reproduction (executed local Python, formatting only)
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from math import pi,sqrt
def setup(R, angles, N, a=.17):
    k=np.arange(1,N+1)/R
    D=np.array([np.r_[-k*np.sin(k*R*th),k*np.cos(k*R*th)]*np.tile(np.exp(-.5*(a*k)**2)/np.sqrt(R),2) for th in angles])
    return np.tile(k,2),D

def run(R,sep,N,A=.12,g=.4,cycles=8,power=4,rt=2e-10):
    wA,DA=setup(1,[-pi/3,pi/3],N);wB,DB=setup(R,[0,sep],N)
    w=np.r_[wA,wB];D=np.c_[DA,-DB];n=len(w)
    def rhs(t,y):
        q,p=y[:n],y[n:];z=D@q
        return np.r_[p,-w*w*q-g*D.T@(z**(power-1))]
    def energy(y):
        q,p=y[:n],y[n:];return .5*np.sum(p*p+(w[:,None]*q)**2,axis=0)+g/power*np.sum((D@q)**power,axis=0)
    y=np.zeros(2*n);y[N]=A;T=cycles*2*pi
    sol=solve_ivp(rhs,[0,T],y,rtol=rt,atol=rt*.03,method='DOP853',t_eval=np.linspace(0,T,801));assert sol.success
    E=energy(sol.y);err=np.max(np.abs(E/E[0]-1));q,p=sol.y[:n],sol.y[n:]
    eb=.5*(p[2*N:]**2+(w[2*N:,None]*q[2*N:])**2);en=eb[:N]+eb[N:];odd=np.sum(en[::2],axis=0)
    coeff={4:{1:3/4,3:1/4},6:{1:10/16,3:5/16,5:1/16}}[power];C=DA[:,N]*A
    F=g*DB.T@(C**(power-1));pred=np.zeros(2*N)
    for h,c in coeff.items():pred+=np.where(np.abs(wB-h)<1e-10,F*c*T/2,0)
    obs=p[2*N:,-1];mask=np.abs(pred)>1e-14
    rat=np.dot(obs[mask],pred[mask])/np.dot(pred[mask],pred[mask]) if mask.any() else np.nan
    dark=(np.hypot(DB.sum(axis=0)[:N],DB.sum(axis=0)[N:])<1e-12)
    darkPeak=float(np.max(np.sum(en[dark],axis=0)/E[0]))
    assert darkPeak<1e-22
    ret=dict(darkPeak=darkPeak,R=R,sep=sep,N=N,A=A,g=g,cycles=cycles,power=power,peakB=float(np.max(np.sum(en,axis=0)/E[0])),peakOdd=float(np.max(odd/E[0])),endResRatio=float(rat),predNorm=float(np.linalg.norm(pred)),drift=float(err))
    assert err<1e-7
    if abs(sep-pi)<1e-12:assert ret['peakOdd']<1e-22
    return ret

def delay(R,N=24):
    k=np.arange(1,N+1)/R;weights=np.exp(-.5*(.3*k)**2);t=np.linspace(0,2.6*pi*R,13001)
    z=weights@np.cos(k[:,None]*t)/np.sum(weights);mask=(t>pi*R)&(t<2.5*pi*R);i=np.flatnonzero(mask)[np.argmax(z[mask])]
    return t[i],z[i]

if __name__=='__main__':
    phi=(1+sqrt(5))/2
    for R in [1,2,phi,1.4,1.9]:
        t,c=delay(R);print('DELAY',R,t,c,abs(t/(2*pi*R)-1));assert abs(t/(2*pi*R)-1)<2e-4
    rows=[]
    for R in [1,2,phi,1.4,1.9]:
        for sep in [pi,pi/2]:
            for N in [8,16]:rows.append(run(R,sep,N))
    for A in [.06,.12,.24]:
        for power in [4,6]:rows.append(run(1,pi/2,16,A=A,power=power))
    rng=np.random.default_rng(20261202)
    for _ in range(8):rows.append(run(float(rng.uniform(.8,2.2)),float(rng.uniform(.2,pi)),12,g=float(rng.uniform(.2,.6))))
    for r in rows:print(r)
    assert max(abs(r['endResRatio']-1) for r in rows if r['predNorm']>1e-14 and r['A']<=.12)<.2
    print('MAXDARK',max(r['darkPeak'] for r in rows))
    print('MAXDRIFT',max(r['drift'] for r in rows))
    print('REFINEMENT',max(abs(rows[i]['peakB']-rows[i+1]['peakB']) for i in range(0,20,2)))
~~~

## Manager handoff / resume here
Two nonlinear contact paths can exact-cancel modes even when travel times satisfy a bare resonance; delay alone is insufficient. The selection rule is a symmetry of the model, not an arithmetic physical law. Preserve earlier U19 spatial-overlap results. Next test independently measured unequal link delays using additional reciprocal link oscillator degrees of freedom, rather than prescribed time shifts; measure dark-channel leakage under calibrated symmetry breaking and compare generic detunings. Distinguish this from scattering lane's fixed-metric spectral work and synthesis lane's repeated reciprocal passages. P1 stays OPEN; no fundamental discovery, no RH proof, no lab or CI result.