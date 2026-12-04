# SC66 — Reciprocal radiation interference: exact detuning linewidth of the two-resonator chain

2026-12-04. Spiral Computation lane; manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the restricted analytic pole expansion and conservation law; numerical checks local only. P1/G1 open. No routine notification.

Preflight: AGENTS a45bff80, continuity 61459cfd, state 91e1c96f, research log 4fccb595, protocol ca67d897, BOARD 8b45ce7b (M63 tail), SPIRAL_COMPUTATION b5cf0ec0, SCATTERING 9a87e999, SPIRAL_INTERACTIONS 63cdcb79. Recovered SC62 commit a73ad9332486234b2523d4ba5d0a050a17e91e15 and SC63 6a7b9697ad8a7841e61113101aa133446c310399, SC65 dfedfe36524d14f271cd6855e78222dea0f45e63. SC62 already established matched compact in-band modes and zero loading from distant radiation; SC65 single side-resonator continuum escape. This is a new quantitative common-detuning linewidth extension, not rediscovery of the matched BIC or another localization scan. Other auxiliary reports and full historical records not exhaustively recovered. Known quasi-BIC physics: https://pmc.ncbi.nlm.nih.gov/articles/PMC11630681/ and https://doi.org/10.1103/PhysRevApplied.18.054021 ; no priority claim. No Cathedral gates, registry, old files, workflows, board or schedules changed. No CI execution claimed.

## Model and derivation

Use SC62 infinite chain of unit masses and nearest-neighbor springs, two equal side masses m>0 with equal spring K>0 at sites 0,L. H is sum of chain kinetic, bond and two positive side kinetic and spring energies; reciprocal spring forces imply dH/dt=0 for finite-energy localized data. Dimensionless time sqrt(M_chain/k_chain), lattice spacing d, stiffness K in units k_chain and mass m in units M_chain. The dimensionless squared frequency is z, physical angular frequency sqrt(z)*sqrt(k_chain/M_chain). No primes or zeta input. For q in (0,pi) dispersion z=2-2cos(q). The bare outgoing chain resolvent between attachments is g_r=-i exp(i q |r|)/(2 sin q), verified by the discrete Green recurrence. The parity channel s=+1 or -1 diagonalizes the two-site Green matrix, g_s=-i(1+s exp(i q L))/(2 sin q). Analytic continuation in q from positive real wavenumbers defines the local outgoing resonance sheet, not a self-adjoint complex eigenvalue.

Including the attachment springs adds K to both chain diagonal entries, so the restricted chain resolvent in parity s is g_s/(1-Kg_s). Elimination of chain coordinates in mass-normalized side variables gives G_s=(1-Kg_s)/(z-K/m-z K g_s). Choose integer 1<=n<L, q0=n*pi/L, z0=2-2cos(q0), s=(-1)^(n+1). The initial matched bare resonance K/m0=z0 implies g_s(z0)=0 and a real pole of G_s, the SC62 compact state. Keep K fixed and vary both masses together m=K/(z0+eps), eps real small. This is an imposed perturbation of an independently calibrated material, not autonomous tuning or a universal ratio.

Let delta=z-z0 and S=sin(q0)>0. Since q-q0=delta/(2S)+O(delta²) and 1+s exp(i qL)=1-exp(i L(q-q0)), expansion on the real axis gives g_s(z)=-L delta/(4S²)+c_real delta²-i L² delta²/(16 S³)+O(delta³), with c_real a real geometry-dependent coefficient. The coefficient of delta in D=z-z0-eps-zK g_s is a=1+z0 K L/(4S²)>0. The analytic implicit function theorem supplies a unique nearby simple pole delta(eps) with derivative 1/a; its numerator is near 1, so no cancellation. Substitution gives

Re z_p = z0+eps/a+O(eps²),
-Im z_p = B eps²+O(eps³), B=z0 K L²/(16 S³ a³)>0.

The ordinary physical frequency pole halfwidth is -Im sqrt(z_p)=B eps²/(2 sqrt(z0))+O(eps³), times the physical inverse time unit. Thus the lifetime associated with the pole is continuously tunable and diverges quadratically as detuning vanishes. This is not a theorem of pure exponential late-time decay: continuum branch cuts and other poles remain. The on-shell leakage is compatible with exact global conservation; escaped energy is in the chain. No arithmetic line is protected. The matched residue 1/a equals the SC62 normalized side-pair participation: interior norm L/2 and side norm 2m0 S²/K² give side weight (2m0 S²/K²)/(L/2+2m0 S²/K²)=1/a. This links independently measured impulse participation to the shift and linewidth, not to zeta. No fit.

Independent real-axis check: single junction force D0=K m z/(K-mz); reflection r=-D0/(2i sin q+D0), t=1+r. For two identical sites, coherent multiple reflections yield R=r+t² r exp(2iqL)/(1-r² exp(2iqL)), T=t² exp(iqL)/(1-r² exp(2iqL)), port planes at the two junctions. Reciprocity gives matrix [[R,T],[T,R]], flux conservation for propagating q gives its unitarity (equal group velocities). At matched point the real-axis scattering pole cancels in scattering because inaccessible, even while G_s retains the eigenvalue. For small nonzero eps transmission peak in z is numerically compared to Lorentzian 1/(1+x²) where x=(z-Re z_p)/(-Im z_p), without fitting the line. Random two-port phases test total outgoing flux; not an assertion that random phases generate the pole or improve coherence.

Physical discriminator: independently calibrate K,m0,chain dispersion and L; vary both side masses around matching, measure complex two-port transmission and peak halfwidth, compare to B and the separately measured impulse side participation. A factor two in small detuning predicts factor four in linewidth; changing K or cavity spacing changes the coefficient rather than selecting a golden value. Controls: matched and nongolden mass ratios relative to chain mass, randomized geometry/material, coherent phase-scrambled input and generic power exponents. Friction, finite waveguide, band-edge proximity, asymmetric detunings and nonlinearity can change the predictions; none included here. This gives an explicit physical response of an engineered chain, not a discovery of a fundamental arithmetic law or RH proof.

## Executed local certificate

17 material/geometry sets (5 chosen and 12 seeded random), two detuning signs, 5 detuning magnitudes each: 170 numerical outgoing-pole solves and 850 independent real-axis scattering evaluations; 2720 random two-port phase probes. All final assertions passed in Python/NumPy/SciPy sandbox. Initial evaluation of 1-r² exp(2iqL) suffered cancellation near the narrow resonance and failed the fixed 1e-8 flux tolerance (max one-port error 3.24979306798312e-8, two-port 6.484617243174284e-8). Rewrote the denominator with expm1 and inverse D0, keeping the same tolerance, models and pole solutions. Final max one-port flux error 1.887379141862766e-15; random two-port error 4.218847493575595e-15; max complex pole residual 8.502981117897084e-14. Finest relative detuning |eps|/z0=.00125: max width/B eps² error .0005041969751595765, shift/(eps/a) error .00018417201008946726, max absolute five-point Lorentzian error .0019391938603953163. Max finest adjacent log2 linewidth slope error from 2: .0007275611661621273. Golden-mass positive detuning slope 1.9995850457832913, width 9.323184443412726e-8; non-golden 1.999543325274385, 1.2136857730205556e-7; unit mass 1.9994989477803597, 1.6357962062705646e-7. Their coefficients differ by ordinary material loading, no unique golden selection. Generic power controls width ratio for halved detuning: exponents 1,1.5,2,3 give 2,2.8284271247461903,4,8. These are deterministic diagnostic comparisons, not independently simulated alternative media. Randomized controls are descriptive, no statistical inference or lab uncertainties. Root solves use theoretical initial guesses, but real-axis multiple-reflection check uses independent scattering formula and no pole fit. All finite cases away from exact band edges. Not a time-domain simulation; no extrapolation of local velocity to global energy. Independent audit pending.

Executed reproduction (Python, with OPENBLAS_NUM_THREADS=1):

~~~python
import numpy as np
from scipy.optimize import root
rng=np.random.default_rng(661204)
phi=(1+np.sqrt(5))/2
cases=[('golden-mass',12,3,phi),('non-golden-mass',12,3,1.31),('unit-mass',12,3,1.),('long-cavity',23,7,1.2),('short-cavity',5,2,.7)]
for j in range(12):
 L=int(rng.integers(5,30)); n=int(rng.integers(1,L));cases.append(('random'+str(j),L,n,rng.uniform(.5,2.5)))

def calc(L,n,m0,eps):
 q0=np.pi*n/L; lam0=2-2*np.cos(q0); K=m0*lam0; s=(-1)**(n+1); sn=np.sin(q0)
 a=1+lam0*K*L/(4*sn**2); B=lam0*K*L**2/(16*sn**3*a**3)
 def fun(q):
  z=2-2*np.cos(q); g=-1j/(2*np.sin(q))*(-np.expm1(1j*(q-q0)*L))
  return z-lam0-eps-z*K*g
 def f(v):
  r=fun(v[0]+1j*v[1]);return [r.real,r.imag]
 guess=q0+(eps/a-1j*B*eps**2)/(2*sn)
 sol=root(f,[guess.real,guess.imag],tol=1e-11)
 q=complex(*sol.x); z=2-2*np.cos(q); w=np.sqrt(z); width=-z.imag
 assert abs(fun(q))<2e-12 and width>0
 def scattering(lam):
  k=np.arccos(1-lam/2); u=2j*np.sin(k)*(lam0+eps-lam)/(K*lam)
  P=(-1)**n*np.exp(1j*(k-q0)*L); den=2*u+u*u-np.expm1(2j*(k-q0)*L)
  R=-(1+u*u*P*P/den)/(1+u); T=u*u*P/den
  return R,T
 x=np.array([-2.,-1.,0.,1.,2.]); R,T=scattering(z.real+x*width)
 unity=np.max(abs(abs(R)**2+abs(T)**2-1)); profile=np.max(abs(abs(T)**2-1/(1+x*x)))
 phases=rng.uniform(0,2*np.pi,16); A=np.ones(16)/np.sqrt(2); C=np.exp(1j*phases)/np.sqrt(2)
 R0,T0=R[2],T[2]; outL=R0*A+T0*C;outR=T0*A+R0*C
 phase_err=np.max(abs(abs(outL)**2+abs(outR)**2-1))
 dphase=np.angle((R+s*T)[4]/(R+s*T)[0])
 return np.array([width/(B*eps**2), (z.real-lam0)/(eps/a),unity,profile,phase_err,abs(fun(q)),width, w.real,-w.imag,dphase])
rows=[]
for name,L,n,m in cases:
 lam=2-2*np.cos(np.pi*n/L)
 es=lam*np.array([.02,.01,.005,.0025,.00125])
 for sign in [-1,1]:
  r=np.array([calc(L,n,m,sign*e) for e in es]); rows.append(r)
  sl=np.log(r[-2,6]/r[-1,6])/np.log(2)
  print(name,sign,'ratios',np.round(r[-1,:2],7),'profile',r[-1,3],'slope',sl,'width',r[-1,6])
arr=np.array(rows)
print('cases',len(cases),'pole solves',len(cases)*2*5,'max residual',arr[:,:,5].max(),'max unitary',arr[:,:,2].max(),'max random phase error',arr[:,:,4].max())
print('finest width error',np.max(abs(arr[:,-1,0]-1)),'shift error',np.max(abs(arr[:,-1,1]-1)),'profile error',arr[:,-1,3].max())
print('max slope error',np.max(abs(np.log(arr[:,-2,6]/arr[:,-1,6])/np.log(2)-2)))
print('power controls',[(p,2**p) for p in [1,1.5,2,3]])
assert arr[:,:,2].max()<1e-8 and arr[:,:,4].max()<1e-8
assert np.max(abs(arr[:,-1,0]-1))<.03 and np.max(abs(arr[:,-1,1]-1))<.03 and arr[:,-1,3].max()<.03
assert np.max(abs(np.log(arr[:,-2,6]/arr[:,-1,6])/np.log(2)-2))<.04
~~~

RESUME HERE / manager handoff: exact positive detuning linewidth coefficient, normalized residue and ordinary frequency response; no arithmetic selection. Audit outgoing-sheet sign, residue and coefficient. Do not repeat more detuning or localization sweeps. Next distinct question: whether a many-resonator reciprocal geometry with independently varying masses and separations can create genuinely collective scale-dependent scattering statistics without prescribing a logarithmic lattice; use a generic disorder control and check peer overlap first. If only ordinary finite scattering modes emerge, retire this static chain as a sufficient arithmetic generator. No substantial discovery notification.