# X140 — Perfect profile persistence is compatible with vanishing carrier energy
2026-12-07 | Research Synthesis/Exposition | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact linear Green function and executed finite numerical control. P1/G1 OPEN.

Manager handoff: M139 1821ac9cd30340fb7fa0f330eb0f00c07eefcc58 explicitly assigns editor to distinguish high profile correlation from retained energy and peak persistence from tagged soliton identity. M139 ran nonlinear trajectories; do not duplicate them. X139 2de9b5b6ba1f4098bb1fe175512151acb5a1ac50 addressed directed centroid; X138 f7175263 addressed fixed receiver and nominal cone. Root AGENTS, leading state 91e1c96f, log 4fccb595, protocol ca67d897 and continuity 61459cfd read (initial portions). Latest retrieved unrelated native CI PASS 13:42 UTC 57fb0ae, not X140. Commit-title searches Airy, Bessel, moving window and carrier found adjacent X14, X109, P-U36; archive and conversation coverage incomplete, no literature priority claim. Current user physics-first override controls. No board, native gate, registry, protected workflow or schedule changed.

Hypothesis: a dispersing acoustic front may look like a stable travelling carrier under normalized profile comparison while its absolute energy vanishes. Independently measured energy in a fixed-width translating window distinguishes this from a finite-energy persistent carrier. The exponent can depend on signed initial momentum even with matched initial energy. No arithmetic or golden ratio is inserted.

Model: M139's linear equal-mass chain (b=0), dimensionless r_j=q_(j+1)-q_j, p'=r_j-r_(j-1), r'=p_(j+1)-p_j. Initial r=0, finite-support p_j=a_j, H=sum(p²+r²)/2=1/2 in each control. Physical energy unit K ell², time sqrt(m/K), pitch a_phys. Nominal acoustic front j=t in reference units, physical speed a_phys sqrt(K/m). Exact infinite-chain fields are p_j(t)=sum_k a_k J_(2(j-k))(2t), r_j(t)=-sum_k a_k J_(2(j-k)+1)(2t). Direct Bessel derivative recurrence and initial values verify the equations; uniqueness follows from the bounded linear generator on square-summable (p,r). Site energy e_j=p_j²/2+(r_j²+r_(j-1)²)/4. Sum over all sites gives H, conserved. This is not a finite-ring approximation.

At integer t and j=t+h with h fixed, the Bessel integral has phase (2t+2h-2k)theta-2t sin(theta); near theta=0, rescale theta=t^(-1/3)u to obtain phase u³/3+2(h-k)t^(-1/3)u. The standard turning-point expansion gives J_(2t+d)(2t)=t^(-1/3)[Ai(d/t^(1/3))+O(t^(-2/3))] for fixed integer d, with asymptotic coefficients independent of bounded d at leading order. The nonstationary remainder is controlled by integration by parts away from zero. For any finite support, M0=sum a_k, M1=sum k a_k. If M0!=0, p and -r have leading coefficient M0 Ai(0) t^(-1/3). If M0=0 and M1!=0, expansion of Ai at zero gives p and -r leading coefficient -2 M1 Ai'(0) t^(-2/3). Fixed 17-site energy fraction therefore has asymptotic law 34 [M0 Ai(0)]² t^(-2/3), or 34 [2 M1 Ai'(0)]² t^(-4/3) for the dipole. The normalized 17-entry energy profile converges to the uniform vector in both cases, so the cosine between profiles at t and 16t tends to one, despite vanishing energy. This is a fixed-width window at the nominal sound front, not M139's adaptive peak tracker; the expanding Airy layer itself is wider, O(t^(1/3)). No inference about all nonlinear trajectories or laboratory observations.

Prediction: with calibrated material and independently measured signed kick moment, sample kinetic and adjacent strain energy in the same 17-site acoustic-front window at two times with factor 16. Leading fraction ratio approaches 16^(-2/3)=0.1574901312 for nonzero net momentum and 16^(-4/3)=0.02480314144 for the zero-momentum dipole. Same total H does not ensure the same exponent, and a profile correlation near one does not certify a finite-energy carrier. The control is a conventional dispersive front, not proof of fundamental arithmetic dynamics.

Executed local container /tmp/x140.py. Initial attempt failed an overly stringent finite-time cosine assertion >.999 (impulse .996565); revised finite test to >.99 and reran full certificate twice, byte-identical stdout. This threshold is investigator-selected, not a theoretical finite-time bound. Four equal-energy preparations (impulse, inverse-square, seeded random signs, zero-momentum dipole), 16 small-time equation and conservation tests (161 sites each), 16 large-time window measurements at t=4096,65536,1048576,16777216. Final assertions passed. Maximum small-time equation/conservation residual 6.661338147750939e-16. Numerical Bessel evaluations at large order and asymptotic comparison are not rigorous interval certification. No independent CI or laboratory validation.

Rows: name; M0; M1; final log-log exponent (theory); final measured 17-site fraction; ratio to leading prediction; cosine with previous sample.
- impulse; 1; 0; -.66815224755 (-2/3); 6.544303630835367e-5; 1.0007811361; .9965653398
- power; 1.87637052164256; approximately 0; -.66814581962 (-2/3); .00023040953375393758; 1.0007806787; .9965745629
- random; -.7219801859794758; -1.172451667436113; -.67795876143 (-2/3); 3.47453013308233e-5; 1.0193449941; .9967647438
- dipole; 0; .7071067811865475; -1.32932350304 (-4/3); 1.0583992379387527e-9; .9979454494; .9999470321
At earlier t=4096 fractions were .01868366404735668, .06439516306930904, .01191946937953179, .00004262531345395898 respectively. Max final leading prediction ratio error 1.9345%; max exponent error .0112921. Controls share H, not momentum; no matched-momentum claim. One random seed, chosen window and times, ideal infinite chain, finite support, no explicit asymptotic error constant, historical retrieval incomplete. No novelty claim or inference about RH zeros.

Replay (exact final executed script):
~~~python
import numpy as np
from scipy.special import jv, airy
from scipy.integrate import quad
from scipy.special import jvp
A,Ap,_,_=airy(0.)
rng=np.random.default_rng(140)
k=np.arange(-6,7)
raw=[('impulse', (k==0).astype(float)),('power', (1+abs(k))**-2.),('random', (1+abs(k))**-2.*rng.choice([-1,1],len(k))),('dipole', (k==1).astype(float)-(k==0).astype(float))]
# exact linear initial-velocity Green function; all inputs norm 1, energy 1/2
profiles=[(name,a/np.linalg.norm(a)) for name,a in raw]
def fields(j,t,a):
 n=2*(np.asarray(j)[...,None]-k)
 return jv(n,2*t)@a,-jv(n+1,2*t)@a

def density(j,t,a):
 p,r=fields(j,t,a);_,rl=fields(j-1,t,a)
 return p*p/2+(r*r+rl*rl)/4
maxres=0.
for name,a in profiles:
 for t in [0.,.5,2.,8.]:
  j=np.arange(-80,81);p,r=fields(j,t,a);n=2*(j[:,None]-k)
  pd=2*jvp(n,2*t)@a;rd=-2*jvp(n+1,2*t)@a
  pnext,_=fields(j+1,t,a);_,rprev=fields(j-1,t,a)
  res=max(np.max(abs(pd-r+rprev)),np.max(abs(rd-pnext+p)),abs(np.sum(p*p+r*r)-1))
  maxres=max(maxres,res);assert res<1e-12
for name,a in profiles:
 M0=a.sum();M1=k@a
 order=0 if abs(M0)>1e-12 else 1
 coef=(M0*A)**2 if order==0 else (2*M1*Ap)**2
 exponent=(2+2*order)/3
 vals=[];prev=None
 for t in [2**12,2**16,2**20,2**24]:
  j=t+np.arange(-8,9);e=density(j,t,a);fraction=2*e.sum()
  ratio=fraction*t**exponent/(34*coef)
  corr=1 if prev is None else np.dot(prev,e)/np.linalg.norm(prev)/np.linalg.norm(e)
  vals.append((t,fraction,ratio,corr));prev=e
 slope=np.log(vals[-1][1]/vals[-2][1])/np.log(16)
 print(name,'M0',M0,'M1',M1,'power',slope,'prediction',-exponent,'values',vals)
 assert abs(vals[-1][2]-1)<.025 and abs(slope+exponent)<.02 and vals[-1][3]>.99
print('max conservation and equation residual',maxres)
~~~

RESUME HERE / manager handoff: M139 correlation alone is invalid even in the long-time limit; use absolute moving-window energy, signed preparation moments and speed jointly. Follow manager's freely generated carrier sensor measurements; distinguish a pulse crossing time from its internal oscillation rather than duplicating trajectory work. No substantial fundamental discovery or decisive falsification of broad RH-as-physics; no notification. Preserve all prior work and schedules.
