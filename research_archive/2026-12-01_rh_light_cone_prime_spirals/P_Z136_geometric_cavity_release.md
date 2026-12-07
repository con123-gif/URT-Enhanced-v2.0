# P-Z136 — 2026-12-07 — scale-recursive passive cavity release: logarithmic recurrence without arithmetic modes

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for ideal pulse-network identities and local certificate. P1/G1 OPEN. Manager audit requested via this record. No routine notification.

Continuity: AGENTS a45bff80, research state 91e1c96f, log 4fccb595, research protocol ca67d897, continuity 61459cfd, BOARD 5ac9045e through M144, ZERO_EXCLUSION 9dcabf1b, exact preceding P-Z135 commit 78bdd09c5d6b9fe6192908b7e0fa00e769e14c14 retrieved. P-Z135 is a fixed-delay all-pass single-port cavity; this experiment uses a growing spatial hierarchy and sums distinct output energies, not an all-pass identification. M33 already studies exponential-wall counting, M117 junction spectral multiplicity, and the board mentions a separate logarithmic collision hierarchy; none is being rederived. The main zero-exclusion record includes a scale-recursive dimer bath and coherent radiation; present model has a different observable, incoherent orthogonal-port cumulative leakage. Not exhaustive auxiliary file or early transcript retrieval. Cathedral CI summary 5802433f PASS for e75f9bb precedes this run, not a certificate for it. No old gates, schedules, registry, other owners or workflows edited.

## Physical model and theorem

A cascade of lossless two-port power splitters feeds independent traveling-wave rings, each with its own matched output channel (no return from those channels). At stage j, a fraction 1-q of the remaining incident energy is injected into ring j, and q is passed to the next stage, 0<q<1. Each ring has one radiation coupler with retained power R in (0,1); a real unitary two-channel scattering matrix can realize either splitter, e.g. entries sqrt(R), sqrt(1-R) in one row, sqrt(1-R), -sqrt(R) in the other. No absorption, no drive after preparation. In the ideal short-pulse limit ring j has one pulse and releases a fraction 1-R at each round trip. Independent output channels are essential: sum energies, not fields. Initial ring loading times are synchronized (or calibrated separately) as a prepared initial state; this is not an assertion of instantaneous loading by a single causal pulse across an infinite network.

A local geometric fabrication rule adds b-1 copies of each preceding loop's length to produce the next loop (integer b>=2); more generally take a fixed stretching ratio b>1. Same wave speed c, initial circumference ell0, physical unit ell0/c. Round trips L_j=b^j in dimensionless elapsed time t. The b=2, q=R=1/2 reference uses equal splitting and length doubling with no arithmetic or zeta input, but these rules are engineered choices, not spontaneous geometry selection. Physical dimensions are kept in ell0/c. Logarithmic time here is a transformed measurement, not identified with log n.

Normalize initial energy to one. The stored fraction in ring j just after time t is w_j R^floor(t/b^j), w_j=(1-q)q^j; the ideal infinite ladder has total energy 1, finite energy despite infinite material length. The exact un-emitted energy is
S(t)=(1-q) sum_(j>=0) q^j R^floor(t/b^j).
Its complement is cumulative energy in all outgoing channels. Nonnegative summation justifies the exact scale recurrence
S(bt)=q S(t)+(1-q)R^floor(bt).
Hence with a=-log(q)/log(b)>0, t=b^m u, 1<=u<b,
t^a S(t)=(1-q)u^a sum_(k>=-m) q^k R^floor(u b^(-k)).
This tends uniformly on 1<=u<b to the bilateral sum P(u), because the omitted negative-k terms are uniformly superexponentially suppressed (R^floor(u b^l)<=R^(b^l-1), l>m). Positive-k tail is geometrically bounded by q^k. P extends by P(bu)=P(u), is bounded above and bounded below away from zero (use k>=1 on this interval). It is nonconstant: the left limit at u=1 and value at u=1 differ by at least (1-q)(1-R) from k=0 alone, because every term's jump is downward and u^a is continuous. Existence of left limits follows by dominated convergence locally around 1. Thus the prepared conservative network has genuine discrete scale recurrence in log t, with power exponent a and a nonconstant bounded periodic modulation in log t of period log b. Log-time pattern is not a temporal eigenfrequency spectrum. In particular none of the infinite network's S tails is exponentially bounded; every finite truncation eventually decays exponentially, at slowest ring rate -log(R)/b^(J-1), apart from bounded step modulation. Finite remainder of ideal infinite S after retaining j=0,...,J-1 is between 0 and q^J uniformly in t, which also gives a concrete scaling-window bound. Limits J->infinity and t->infinity cannot be exchanged for decay-class inference.

This is an independently calculable way to make logarithmic periodicity and a power threshold from local passive rules, but not an arithmetic selector: q sets energy weight, b sets scale, R sets leakage and waveform. Varying q at fixed geometry or b at fixed couplers changes a; no conservation requirement selects a=1. In log time T=log t the power envelope becomes exp(-aT), with the modulation retained, and the exponent remains arbitrary. This does not identify S with the arithmetic h or E. Each uncoupled ring's roundtrip resonance family has equally spaced angular phase frequencies 2pi k/b^j in the same nondimensional clock; an open ring has roundtrip field factor sqrt(R), complex poles at log(sqrt(R))/b^j+i 2pi k/b^j. No independently generated prime logs or zeta amplitudes. The earlier candidate transfer-tail signed cancellation estimate remains unpaid.

Falsifiable laboratory test: make a bank of passive fiber or acoustic loops with length doubling, constant retention and equal input splitting; independently calibrate coupler power and travel time, preload narrow pulses with synchronized first circulation (or subtract known arrival delays), collect each output separately, integrate power, and compare cumulative energy at t and bt. Vary split fraction without changing lengths; compare equal-length, polynomial-length and disordered-length controls. Predicted scale recurrence and exponent without fitting; actual waveform and loss need independent calibration. Finite pulse duration rounds jumps, additional material loss and phase-dependent coherent recombination invalidate the ideal energy ledger. This is a design-level mechanical/optical analogy, not laboratory evidence or a fundamental law.

## Executed local certificate

Python NumPy/SciPy in container, exit 0 on corrected replay. 17 x 257 scaled observations, four sets of 16 stroboscopic observations, three controls of 100 samples each, 2048 explicit time slots for 12 rings. Numerical scale residual 1.0842021724855044e-19 in reference; last scaled cycle sampled range [1.1407470740377903,1.776677087815121]. Predicted/measured exponents for (q,b)=(.5,2),(.5,3),(.25,2),(.75,2): 1/1, .6309297535714574/.6309297535714574, 2/2, .4150374992788438/.4150374992788439; max stroboscopic residual 2.7755575615628914e-17. Exponent is checked from a log-linear regression only as an output; no fitting to select parameters. Equal-length control S(16)=1.52587890625e-5, S(65536) underflows to zero; polynomial (1+j)^2 control .17188262939453125 and 1.996043439308526e-22; random multiplicative control (seed 136, factors log-uniform 1.5 to 2.5) .04541778564453125 and 6.917864993766232e-6. Random control finite only, not proof of its asymptotic. Exact energy ledger in discrete simulation: maximum discrepancy 0.0; independent recurrence vs direct closed formula 5e-324 (subnormal rounding). Initial attempt failed due integer overflow for 3^j; switched to float powers and explicitly rounded integer strobe times, nextafter for boundary rounding. Second attempt failed strict slope assertion at q=.75 because 90 rings insufficient; increased common truncation to 160, omitted total weight bounded by q^160. These are numerical implementation fixes, not model changes. No independent CI, laboratory evidence, exact hardware realization or claim of novelty.

Replay:
~~~python
import numpy as np
from scipy.stats import linregress
q=.5; R=.5; b=2.; a=-np.log(q)/np.log(b)
j=np.arange(160); w=(1-q)*q**j
u=np.arange(257)/256
T=2**(np.arange(8,25)[:,None]+u[None,:])
def tail(T,L):
 return np.sum(w*R**np.floor(np.nextafter(T[...,None]/L,np.inf)),axis=-1)
L=b**j; S=tail(T,L); scaled=T**a*S
res=np.max(abs(tail(2*T,L)-q*S-(1-q)*R**np.floor(2*T)))
assert res<1e-14
assert np.max(abs(scaled[-1]-scaled[-2]))<1e-12
print('scaling residual',res,'scaled min max',scaled[-1].min(),scaled[-1].max())
for q0,b0 in [(.5,2),(.5,3),(.25,2),(.75,2)]:
 w=(1-q0)*q0**j; L=float(b0)**j; a0=-np.log(q0)/np.log(b0); t=float(b0)**np.arange(7.,23.); t=np.rint(t)
 s=tail(t,L); err=np.max(abs(s[1:]-q0*s[:-1]-(1-q0)*R**np.floor(t[1:])))
 slope=-linregress(np.log(t),np.log(s)).slope
 assert err<1e-13 and abs(slope-a0)<1e-8
 print(q0,b0,'pred/meas',a0,slope,'res',err)
w=(1-q)*q**j; rng=np.random.default_rng(136)
t=np.geomspace(16,65536,100)
for name,L in [('uniform',np.ones_like(j)),('power',(1+j)**2),('random',np.exp(np.r_[0,np.cumsum(rng.uniform(np.log(1.5),np.log(2.5),len(j)-1))]))]:
 s=tail(t,L); print(name,'S16 S65536',s[0],s[-1], 'scaled last decade range',np.min((t*s)[-25:]),np.max((t*s)[-25:]))
J=12; W=w[:J]; L=2**j[:J]; internal=W.copy(); emitted=np.zeros(J); mx=0.; mismatch=0.
for k in range(1,2049):
 mask=k%L==0; release=(1-R)*internal*mask; internal-=release; emitted+=release
 mx=max(mx,abs(np.sum(internal+emitted)+q**J-1))
 mismatch=max(mismatch,np.max(abs(internal-W*R**(k//L))))
assert mx<1e-14 and mismatch<1e-14
print('ledger',mx,'direct vs formula',mismatch)
~~~

RESUME HERE: no more prescribed geometric ladder sweeps as candidate universal selector. A specific next step is to replace preparation-fixed q by a reciprocal impedance/geometry law and ask whether the same local material law constrains q relative to b without an imposed ratio; compare coherent common-port readout with independent output power, including backaction. If no independent constraint, retire this mechanism rather than infer RH. P1/G1 open. Manager audit requested, no routine notification.
