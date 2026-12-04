# PS71 — reciprocal orientation instability in an achiral wave receiver
2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped three-mode linear stability theorem and finite ODE certificate. No arithmetic-specific discovery; no routine notification. Manager audit requested.

Preflight: root AGENTS.md, continuity protocol (61459cfddab270c187cf628ed60b84749d290a0c), BOARD.md current tail M77 (cbb2ef05790e1935c723532f97a8b46406633b2e), SCATTERING.md opening (9a87e9996518b22effdd7c7beec0081ad5611d57), full PS70 (commit 900aa2fafc4ae22a7cb5ccca3254f88666f6812e). Nested AGENTS absent (404). Prior discussion context supplied in task and PS70 recovered summaries; full 23 Nov–1 Dec transcripts and all auxiliary reports not recovered. M77 is a passive freely radiating slider rotor; this is a different, pumped reciprocal orientation eigenbranch with outgoing angular charge. PS70 externally prescribed handedness; here geometry has no axial pitch and orientation is dynamical. No literature priority claim; this is ordinary driven wave backaction. User's independent lane supersedes old Cathedral queue. No old files, board, gates, protected workflows or schedules edited.

## Model and units
Start from PS70 scalar conformal cylinder, now with Dirichlet end mirrors at z=0,3 and weak ports modeled by equal Markov amplitude loss κ, plus a coherent radial pump F. Metric weight B(z)[1+ε f(z)cos(y−θ)], f=sin²(πz/3), orientation θ is a free mechanical coordinate. Initially untwisted, no pitch imposed. For cusp B=(1+z)^−2; controls B=(1+5z)^−1, linear weight B=1−15z/48, and one fixed smooth randomized multiplier on cusp. Positive B, same endpoint radii. Scalar closed unperturbed modes satisfy (−∂z²+m²)u=ω_m² B u; ∫ B u²=1. Retain lowest radial m=0 and degenerate m=±1. Frequency unit c/b; time τ=ct_phys/b, physical action scale A (arbitrary independently calibrated); complex amplitudes squared measured in units A; I dimensionless physical inertia I_phys(c/b)/A; Ω=dθ/dτ. No arithmetic frequencies fed in.

To first order in ε, perturbed modal mass offdiagonal dM=(ε/2)∫ B f u0 u1 times exp(∓iθ). Symmetric mass normalization gives stiffness perturbation −(ω0²+ω1²)dM/2. Number-conserving positive-frequency projection gives coupling magnitude g=dM(ω0²+ω1²)/(4√(ω0ω1)); sign absorbed in ± modes. The resulting three-mode rotating-wave model is an approximation, not the exact moving metric wave PDE: changing mass normalization adds velocity terms, neglected counterrotating and higher radial modes, ports are phenomenological. Especially late rapid rotation is outside demonstrated validity. This calculation tests an independently specified reciprocal effective model, not a native continuum derivation of all dynamical coefficients.

In the lab angular basis a_m, coupling H_{m0}=g exp(−imθ) and its Hermitian conjugate. Transform b_m=exp(imθ)a_m, a=a0, Δ=ω1−ωpump, Δ0=ω0−ωpump. Equations in pump frame:
 a_dot=F−(κ+iΔ0)a−ig(b_++b_−)
 b_±dot=−[κ+i(Δ∓Ω)]b_±−ig a
 I Ω_dot=2g Im[(b_+−b_−) a*].
The last is −∂θ H at fixed lab amplitudes, so it is reciprocal, not a prescribed torque. Free rotor has no mechanical damping or external angular torque. J_wave=|b_+|²−|b_−|² satisfies J_wave_dot=−I Ω_dot−2κ J_wave, hence
 I Ω+J_wave+∫0^τ 2κ J_wave du = constant.
Pump m=0 supplies action/energy but no angular charge. With F=κ=0 the lab-frame Hamiltonian (including IΩ²/2) is conserved; no independent open-system energy balance or real-port power measurement implemented in this run. No claim of energy creation: coherent external drive supplies energy.

## Exact scoped stability prediction
Stationary symmetric solution Ω=0, a=A0, b_+=b_−=b=−g A0/(Δ−iκ). Drive F chosen to prepare a specified A0. Reflection exchanges ± and Ω→−Ω; exact symmetric initial data remain symmetric by uniqueness. No handedness from exact zero perturbation. For antisymmetric deviation x=(δb_+−δb_−)/2=b(u+iv), the symmetric pump perturbation decouples to first order. Equations:
 u_dot=−κu+Δv, v_dot=−κv−Δu+Ω,
 Ω_dot=−C(κu+Δv)/(κ²+Δ²), C=4g²|A0|²/I.
Therefore characteristic polynomial of the orientation-velocity branch (excluding neutral θ coordinate) is
 P(λ)=λ[(λ+κ)²+Δ²]+C Δ(λ+2κ)/(κ²+Δ²).
For κ>0, C>0, Δ<0, P(0)<0 and P(+∞)>0, guaranteeing positive real root (Descartes' rule gives exactly one positive real root; other pair has negative real part by sum/product or conjugacy). For Δ>0 all cubic coefficients positive, and Routh-Hurwitz determinant =2κ(κ²+Δ²)>0, so all roots have negative real part. At Δ=0 a neutral velocity eigenvalue and double −κ occur. Thus reversal of pump detuning changes angular stability without inserting handedness, arithmetic, or a critical-line spectral assumption. This theorem is about the antisymmetric branch, not a claim of full symmetric-sector stability in a general apparatus. For given constant Ω and pump a, steady wave torque equals −2κ g² |a|²[(κ²+(Δ−Ω)²)^−1−(κ²+(Δ+Ω)²)^−1]. At blue detuning it accelerates a same-sign seed for every nonzero Ω; do not infer a stable finite terminal rotation without additional mechanical friction. This is pump-powered symmetry-breaking instability, not spontaneous motion of an isolated equilibrium, not a spiral pitch or log-time generator.

## Executed numerical receipt
Local Python NumPy/SciPy, no CI/lab claim. N=200,400 unperturbed Dirichlet discretizations; max absolute modal-frequency/coupling difference 3.81e−5. ε=.12, κ=.08, I=.2, stationary |A0|=1; choose Δ=±κ for each background (matched detuning not common lab frequency; drives adjusted separately, no fit to data). For four geometries × two detunings × three seeds (+1e−5, −1e−5, 0) × two solver tolerances (1e−8,1e−10) =48 ODE integrations, plus four pure rotor-seed blue runs at fine tolerance. Initial blue nonzero seeds in first set use exact growing eigenvector including correlated small wave perturbation; additional four rotor-only preparations do not. Final execution repeated all 48 after adding the rotor-only controls, so 52 cases in final script. Earlier run successful, no failed assertions. Integrated τ=400. Max angular budget error in fine runs 2.13e−11; max coarse/fine final state discrepancy 4.71e−9 (absolute mixed dimensionless units). Blue eigen-seeded early fitted growth rate within 1.1e−8 of independently computed eigenvalue. Zero seeds stay exactly nonrotating. Red velocity branch decays (small sign changes from damped oscillations possible).
Geometry | ω0 | ω1 | g | blue growth λ | red max Re λ | blue final Ω positive seed
cusp | 2.32067525 | 3.10096539 | .05043124 | .5549578522 | −.00288858856 | 1.09805925
power | 2.77968172 | 3.74605588 | .06298483 | .6967613891 | −.00192094345 | 1.33623650
linear weight | 1.41396069 | 1.92983914 | .03721361 | .4048853254 | −.00491222975 | .89326586
random | 2.42349004 | 3.20808645 | .05019093 | .5522378016 | −.00291355706 | 1.09310815
Negative seeds reverse all final velocities. Rotor-only blue final Ω: 1.09751180, 1.33586094, .89251655, 1.09255552. Their early rates over τ=1.5–5 differ from eigenvalue due to transient: .51873376,.67385193,.34952618,.51570816. Late speeds exceed the separation to neighboring retained m channels in some cases; strong warning that late reduced-model trajectories cannot validate a physical rotor or the mode truncation. Even some growth rates are not small relative to mode separations. Early weak-coupling regime needs a separate controlled test. The power control has faster instability than cusp; random close to cusp. No prime or zeta frequency observed or tested by a statistically defined spectrum metric in this run. Therefore no evidence that this generic bifurcation selects arithmetic.

Physical falsifier: weakly corrugated rotationally free wave cavity with independently calibrated inertia, port linewidths, isolated modes and torque coefficient. Sweep pump through measured m=±1 resonance; prepare small signed angular impulse, measure early growth/decay and opposite outgoing angular flux using modal powers, check rotor+internal+outgoing angular budget. Compare fixed orientation, no pump, red detuning and nonhyperbolic controls. Fixed orientation and no pump physical controls proposed, not numerically executed here. Use weak drive/large inertia to keep all induced rates and Ω far below omitted mode gaps; account for bearing drag and additional ports. Equal detuning alone does not make controls identical drive power. No specific material or laboratory apparatus validated.

## Reproduction (executed)
```python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import solve_ivp
L=3.; kappa=.08; I=.2; eps=.12
def modes(kind,N):
 z=np.linspace(0,L,N+1)[1:-1]; h=L/N
 if kind=='cusp': B=(1+z)**-2
 elif kind=='power': B=(1+5*z)**-1
 elif kind=='linear': B=1-15*z/48
 else:
  rng=np.random.default_rng(7101); p=rng.uniform(0,2*np.pi,4)
  B=(1+z)**-2*np.exp(.3*np.sin(np.pi*z/L)**2*sum(np.cos(j*np.pi*z/L+a)/j for j,a in enumerate(p,1)))
 f=np.sin(np.pi*z/L)**2; om=[]; vs=[]
 for m in [0,1]:
  e,v=eigh_tridiagonal((2/h**2+m*m)/B,-1/h**2/np.sqrt(B[:-1]*B[1:]),select='i',select_range=(0,0)); om.append(np.sqrt(e[0])); vs.append(abs(v[:,0]))
 w0,w1=om; dM=eps/2*np.dot(vs[0]*f,vs[1]); g=dM*(w0*w0+w1*w1)/(4*np.sqrt(w0*w1)); return w0,w1,g
def run(kind,det,seed,rtol,eigen=True):
 w0,w1,g=modes(kind,400); D=det*kappa; D0=w0-w1+D
 b=-g/(D-1j*kappa); F=(kappa+1j*D0)+2j*g*b
 C=4*g*g/I; den=D*D+kappa*kappa
 roots=np.roots([1,2*kappa,den+C*D/den,2*kappa*C*D/den]); rate=max(roots.real)
 def rhs(t,y):
  a,p,m=y[:3]; O=y[3].real; J=(abs(p)**2-abs(m)**2); T=4*g*np.imag(((p-m)/2)*a.conjugate())
  return np.array([F-(kappa+1j*D0)*a-1j*g*(p+m),-(kappa+1j*(D-O))*p-1j*g*a,-(kappa+1j*(D+O))*m-1j*g*a,T/I,2*kappa*J],complex)
 y0=np.array([1,b,b,seed,0],complex)
 if det<0 and seed and eigen:
  z=1j*seed/(rate+kappa+1j*D); y0[1]+=b*z; y0[2]-=b*z
 t=np.linspace(0,400,4001); s=solve_ivp(rhs,(0,400),y0,t_eval=t,rtol=rtol,atol=rtol*.01,method='DOP853'); assert s.success
 a,p,m,O,Q=s.y; J=abs(p)**2-abs(m)**2; budget=I*O.real+J+Q.real; err=np.max(abs(budget-budget[0])); assert err<2e-7
 sl=slice(15,51) if not eigen else slice(0,51)
 early=np.polyfit(t[sl],np.log(abs(O.real[sl])),1)[0] if seed and det<0 else 0
 if det<0 and seed and eigen: assert abs(early-rate)<1e-5
 if seed==0: assert np.max(abs(O))<1e-12
 return rate,early,O.real[-1],err,np.max(abs(O)),s.y[:,-1]
if __name__=='__main__':
 for kind in ['cusp','power','linear','random']:
  a=np.array(modes(kind,200)); b=np.array(modes(kind,400)); print(kind,b,'mode ref',max(abs(a-b))); assert max(abs(a-b))<.001
  for d in [-1,1]:
   for seed in [1e-5,-1e-5,0]:
    x=run(kind,d,seed,1e-8); y=run(kind,d,seed,1e-10); ref=max(abs(x[-1]-y[-1])); print(d,seed,*y[:5],ref); assert ref<2e-5
 for kind in ["cusp","power","linear","random"]:
  y=run(kind,-1,1e-5,1e-10,False); print("rotor-only",kind,*y[:5]); assert y[2]>.1
```

## RESUME HERE
Manager audit: verify torque and polynomial signs, distinguish pumped orientation instability from M77 passive slider. Next single experiment: independently evolve two axially separated deformation orientations with elastic restoring torque and full outgoing wave angular charge; determine whether a relative twist is linearly unstable in the controlled weak-backaction regime, rather than merely rotating the whole untwisted geometry. Include higher modes and weak drive, no imposed pitch, no arithmetic labels. P1/G1 open. No notification warranted.
