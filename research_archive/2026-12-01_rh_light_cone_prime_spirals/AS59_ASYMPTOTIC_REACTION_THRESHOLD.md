# AS59 — asymptotic collision-to-receiver reaction threshold (2026-12-04)

Preflight: AS58 d57ab0d198178638355f9cc95d2548adf1c53907 read, root AGENTS and CONTINUITY read, BOARD M54 explicitly retains physical collision/association lane; ARITHMETIC_SPECTRUM, LOG_TIME, CRITICAL_THRESHOLD and SCATTERING inspected for overlap. AS18–19 and M5 already treated inverse-square anomaly; no duplicate. Distinct from AS53–58 vacuum quench and cutoff flux artifacts: stationary unit-flux incoming channel and exact infinite outgoing boundary. Earlier AS22–23 driven emission/parity threshold is not a two-open-channel reaction probability. Auxiliary history and literature not exhaustively recovered. Independent RH physics project, no Cathedral gates/workflows changed.

Hypothesis: a genuine, asymptotically energy-matched association reaction with reversible receiver emission may select a robust critical transmission, without prescribed arithmetic. Use minimal conservative two-channel Hamiltonian on two semi-infinite nearest-neighbor chains joined by a real conversion matrix element g. Incoming coordinate models ordered pair separation; outgoing coordinate models ordered molecule/receiver separation with one receiver quantum. Hard walls and contact conversion are effective model assumptions. At total momentum K=0, relative hopping is sum of constituent hoppings. Incoming sum 1, outgoing sum .7=.3 molecular + .4 receiver, receiver onsite energy 2, molecular binding B=2-c so outgoing channel center c. Units E0, hbar/E0, a. Common threshold c=-.6; mismatch c=-1; closed output c=.2. Relative-coordinate local potentials v_j>=0 on first six outgoing sites represent near-contact material variations, not imposed frequency spectrum. Conversion g is time-independent, reversible, total probability and energy conserved. Physical microscopic association matrix element, other emission orders and both spatial orientations are not derived. This is a two-channel effective scattering Hamiltonian, not the full microscopic Hubbard model or a real-space relativistic light cone.

For lead j with center c_j and hopping t_j, retarded self-energy at open energy E is Sigma=(E-c_j)/2-i sqrt(4t_j²-(E-c_j)²)/2. Outside band use real root decaying at infinity. Finite onsite profiles give exact recursion Sigma <- t_j²/(E-c_j-v_l-Sigma) from far to near. Endpoint inverse Green diagonals A=E-v_A-c_A-Sigma_A, B=E-v_B-c_B-Sigma_B; Gamma_A=Im A, Gamma_B=Im B. The two-by-two retarded Green has G_AA=B/(AB-g²), G_BA=g/(AB-g²). Flux-normalized stationary scattering from A has R=|1-2i Gamma_A G_AA|², T=4 Gamma_A Gamma_B |G_BA|². R+T=1 (resolvent identity). Closed output or g=0 yields zero outgoing receiver flux. No field-vacuum quench or occupation truncation. For open B the asymptotic outgoing receiver free energy per converted event is E0[2+(.4/.7)(E-c)]; multiplication by T gives receiver energy per incident event, or receiver energy current divided by incident number current. It is not total energy current; recoil and binding energy account for the remainder. The output energy is conditional on fixed incoming total energy and K, not assumed from a peak receiver population.

Exact threshold law: at common lower edge E*= -2 let eps=E-E*. For positive finite onsite barriers recursion has nonzero negative real denominators at E* (inductively tail self-energy lies in [-t,0), hence E*-c-v-Sigma<=-t). Thus A=A0+i a sqrt(eps)+O(eps), B=B0+i b sqrt(eps)+O(eps), A0=-1, B0<0, a=1, b>0 (each added recursion step multiplies the previous imaginary coefficient magnitude by t² divided by squared real denominator). If g>0 and D0=A0 B0-g² nonzero, T~4abg² eps/D0². If g²=A0 B0, then D=i(A0 b+B0 a)sqrt(eps)+O(eps) and T tends to 4abg²/(A0 b+B0 a)², which is in (0,1] by AM-GM. Clean limit with t_B=.7 gives 4 sqrt(.7)/(1+sqrt(.7))²=.992090893685708. The threshold resonance requires a separately adjusted contact coupling, not merely energy matching, and its efficiency depends on the material profile. Close to tuning, crossover scale eps_cross approximately D0²/(A0 b+B0 a)², derived by balancing the leading real and imaginary denominator; higher terms matter away from edge. When outgoing band already open at the incident threshold, its Gamma_B has nonzero limit and AB-g² cannot vanish since A0!=0 and Im B>0. Then T~const sqrt(eps) for nonzero g. These are dimensionless incident-flux probabilities, not density of states or driven spectral weight. Exact scoped discriminator, known scattering physics, no literature novelty claim.

Executed in local Python: 36 profiles/couplings times 31 energies, 1116 stationary calculations, eps=1e-10..1e-5. For each of clean, four power profiles, six seeded random profiles compare fixed g=.5, diagnostic g=sqrt(-B0) and 1% detuning. This retuning is explicitly a diagnostic, not autonomous selection or fitted universal constant. All assertions executed. Flux identity max error 8.8818e-16. Mismatched output threshold fitted exponent .49984087. Closed and decoupled T exactly zero. Generic common threshold exponents .99999812 to 1.00000715; tuned exponents -3.24e-9 to 2.77e-6; 1% detuned exponents .995033 to .998685 (finite-window fits only). At smallest eps clean matched T=.992090893685235; power matched T=.301194787,.623383547,.945116028,.998549517; random matched T=.341407451,.521753407,.469148727,.287827991,.739398427,.387194429. Clean 1% detuned T=1.20714965e-6 at eps=1e-10 but .10761986 at eps=1e-5, so finite measurement bandwidth may mask failure of exact threshold transmission. Receiver energy per incident event at clean threshold is ~1.190509 E0 (receiver energy tends to 1.2 E0). These controls share asymptotic dispersions; material changes alter conversion. No prime or zeta input or independent arithmetic spectrum; no broad RH falsification.

Reproduce exact executed code (save as as59.py, Python with NumPy/SciPy):
~~~python
import numpy as np
from scipy.stats import linregress

def channel(E,c,t,v):
    z=complex(E-c,0.)
    if abs(z.real)<2*t: sig=z/2-1j*np.sqrt((2*t-z.real)*(2*t+z.real))/2
    elif z.real<=-2*t: sig=2*t*t/(z.real-np.sqrt(z.real*z.real-4*t*t))
    else: sig=2*t*t/(z.real+np.sqrt(z.real*z.real-4*t*t))
    for w in v[:0:-1]:sig=t*t/(E-c-w-sig)
    return E-c-v[0]-sig

def run(eps,c=-.6,g=.5,v=(0.,),t=.7):
    E=-2+eps; A=channel(E,0,1,(0.,)); B=channel(E,c,t,v)
    G=B/(A*B-g*g); X=g/(A*B-g*g)
    R=abs(1-2j*A.imag*G)**2; T=4*A.imag*B.imag*abs(X)**2
    # Outgoing physical receiver energy; fixed total momentum K=0 and outgoing t=.7=.4+.3.
    photon=2+.4/.7*(E-c) if t==.7 and B.imag>0 else 0.
    assert abs(R+T-1)<2e-10 and T>=0 and T<=1+1e-10
    return T,R,photon*T,abs(R+T-1)

def analyze(name,c,g,v):
    es=np.geomspace(1e-10,1e-5,31); rows=np.array([run(e,c,g,v) for e in es]);
    slope=linregress(np.log(es),np.log(rows[:,0])).slope if np.all(rows[:,0]>0) else None
    return name,float(g),slope,rows[0,0],rows[-1,0],rows[0,2],max(rows[:,3])

def main():
    rng=np.random.default_rng(591204)
    profiles=[('clean',(0.,))]+[(f'power{p}',tuple(.15/(1+np.arange(6))**p)) for p in [.5,1,2,4]]+[(f'random{i}',tuple(rng.uniform(0,.15,6))) for i in range(6)]
    out=[analyze('mismatch',-1,.5,(0.,)),analyze('closed',.2,.5,(0.,)),analyze('decoupled',-.6,0,(0.,))]
    for name,v in profiles:
        B=channel(-2,-.6,.7,v).real; gc=np.sqrt(-B)
        out.extend([analyze(name+' generic',-.6,.5,v),analyze(name+' matched',-.6,gc,v),analyze(name+' perturbed',-.6,gc*1.01,v)])
    for r in out:print(*r)
    assert abs(out[0][2]-.5)<.002
    assert out[1][3]==out[2][3]==0
    for i in range(3,len(out),3):
        assert abs(out[i][2]-1)<.002 and abs(out[i+1][2])<.002 and abs(out[i+2][2]-1)<.015
    exact=4*np.sqrt(.7)/(1+np.sqrt(.7))**2
    assert abs(out[4][3]-exact)<1e-5
    print('clean exact',exact,'max flux error',max(x[-1] for x in out))
if __name__=='__main__':main()
~~~

Physical prediction: calibrate two coupled waveguide channel dispersions and contact conversion independently; prepare an incident narrow-energy wavepacket well away from contact, measure asymptotic reflected and converted number flux and outgoing energy-resolved receiver excitation. With equal opening thresholds and independently measured contact off-resonance, conversion fraction decreases linearly with excess energy, vs square-root when second channel already open, vs finite plateau at tuned resonance. A 1% shift of coupling destroys the asymptotic plateau. Need packet bandwidth smaller than detuning crossover and sufficient flight time; this stationary calculation has not propagated packets or resolved finite-time transients. Effective two-channel projection, fixed total momentum, restricted ordered geometry, finite static near-contact profile, no additional reaction or radiative channels, investigator-chosen parameters, no microscopic material calibration or lab evidence; CI not independently run. No claim of novelty.

Manager handoff / RESUME HERE: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for two-channel threshold law and numerical controls. AS59 fulfills M54 collision assignment and removes AS58 initial-state mismatch for stationary incoming channel; no new fundamental discovery. Exact threshold plateau requires independent tuning and is nonuniversal. Next distinct investigation if retained: derive a mobile microscopic molecular conversion Hamiltonian with reciprocal local receiver coupling and test whether self-consistent deformation can pin the threshold resonance across incoming momenta without adjusting g, with fixed parameters and genuinely open scattering channels. Otherwise retire this minimal architecture as arithmetic selector. P1/G1 OPEN. No schedule changes or routine notification.
