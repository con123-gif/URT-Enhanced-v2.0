# PS141 — mixing creates a measurable clock difference even on equal-period closed rays
2026-12-08. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped analytic delay-network model and executed numerical certificate); P1/G1 OPEN. Manager audit requested. Not a literature novelty claim or new fundamental law.

Continuity: root AGENTS.md a45bff80; RESEARCH_STATE 91e1c96f; RESEARCH_LOG 4fccb595; RESEARCH_PROTOCOL ca67d897; CONTINUITY_PROTOCOL 61459cfd; SCATTERING.md 9a87e999; BOARD.md 2e3d347d (through M153); PS140 blob 8651a4de, commit 4346ea1e5925bda16ab801a832fd5ac6413e7233. PS140 derived exact physical/log-stretch endpoint gauge, including its complex-frequency domain obstruction. Recovered summaries of 30 Nov–1 Dec describe prescribed prime resonators, golden relative spiral phase and negative controls; no full historical transcript or raw receipts, no evidence of this exact matched-period two-channel test in retrieved records. Auxiliary archive and unrelated Cathedral CI not exhaustively searched. Respect separate RH lane, no protected file/old gate/queue edits.

## Model and prediction
Take PS140 modular section periodic ray words and their cyclic rotations, giving two channels with exactly the same total dimensionless return length L. Curvature radius Rc and speed c independently set time units Rc/c; k=omega Rc/c. Physical per-step time r=-.5 log(x y z Y), stretching R=-2 log x with F(x,y)=(z,Y). Their difference is a coboundary. Choose a junction after the first segment on each ray (length a_j); remaining segment b_j=L-a_j. These are positive lengths. Compare the two clocks at these matched section positions. Introduce two ideal reflectionless directional couplers, with real forward matrices C and C^T at the two junctions. C is an orthogonal rotation by eta; reciprocity can be implemented by transpose reverse blocks on a four-port scattering matrix. This is an independently specified passive coherent delay network, not an assertion that a modular surface actually has these couplers or that mixing amplitude follows from curvature. Equal splitting (eta=pi/4) chosen by port symmetry, not a fit. Exact time-delay waveguide idealization; finite physical coupler bandwidth and frequency-dependent phases are omitted.

Using forward delay convention exp(+ik a), the closed round-trip matrix is U=C^T diag(exp(ik b_j)) C diag(exp(ik a_j)). It is unitary at real k and det U=exp(2ikL). If d=a_1-a_2, direct multiplication gives
exp(-ikL) tr U = 2[cos(eta)^2 + sin(eta)^2 cos(k d)].
Hence round-trip eigenvalues exp(ikL +/- i theta), cos(theta)=cos(eta)^2+sin(eta)^2 cos(k d). Equal splitting gives 2 arcsin(|sin(kd/2)|/sqrt(2)) for theta in [0,pi/2]. Near zero theta=|sin(eta) k d|+O(|kd|^3). Closed eigenfrequencies satisfy kL +/- theta(k)=2pi n, not open scattering resonance poles. Since theta is Lipschitz with constant <=|d|<L, both phase branches are strictly increasing. At d=0 every closed frequency is doubly degenerate, including first positive k=2pi/L. At d!=0 crossings split except when kd is a multiple of 2pi. The nonmixed case eta=0 has no splitting. Thus equal isolated closed-ray phases do not fix even the real spectrum of the mixed conservative network.

More precisely take a=a0+delta (physical versus stretch), b=b0-delta, D=diag(exp(ik delta_j)). With C held fixed, the normalized trace changes iff the cross-delay multiset changes (for nonzero sin eta); equality at all k iff |d|=|d0| by the second derivative at zero. If C is also changed to D C D^*, at the intermediate junction, U returns exactly to U0: this is a basis-covariant change, not the same physical coupler. D C D^* can contain negative relative delays and is NOT asserted to be a realizable causal compensator. Mixing with a fixed calibrated phase reference creates new closed paths crossing between the original channels; these paths need not have vanishing endpoint corrections. There is no contradiction with PS140, whose closed paths are along F itself. Conservation alone cannot determine the mixed clock splitting.

## Exact alternating-digit discriminator
For a two-periodic positive digit word (a,b), x_a=1/(a+x_b), x_b=1/(b+x_a), so a x_a=b x_b and x_a/x_b=b/a. Stretch times differ by -2 log(b/a). Actual r is identical on the two section returns because the four factors x,y,z,Y are the same under a two-step period. Use two cyclic rotations of the eight-step word [1,9] repeated four times (nonprimitive, deliberately same isolated ray length); switch after one section segment. Stretch d0=-2 log 9; physical d=0. Therefore the physical equal-period network predicts no splitting at ANY frequency, whereas the stretch-clock model with the identical couplers generically predicts splitting. This exact example excludes replacing calibrated flight times by logarithmic stretch times in arbitrary mixed networks. It does not exclude arithmetic physics or a specially derived physical mixing law. Generic profiles give the same cross-delay mechanism, including golden-growth and power-law controls. No zeta or prime frequencies inserted.

## Actual pulse energy discriminator
For a single transit from one balanced coupler to its inverse, input normalized Gaussian complex envelope f(t)=(pi w^2)^(-1/4) exp[-t^2/(2w^2)-i k0 t] in one port. Outputs are (f(t-a1)+f(t-a2))/2 and their difference divided by 2 (overall sign immaterial). Integrated port energies:
E_+/- = (1 +/- exp[-d^2/(4w^2)] cos(k0 d))/2.
Total energy exactly 1; this is a coherent energy effect, not gain or resonance decay. Physical times and w scale by Rc/c. Independently calibrate line travel times, directional coupler splitting and phase; measure both integrated output energies and ring eigenfrequency pair. For alternating example with w=.5 and k0=3, physical E+=1, stretch E+ approximately .5000000017. In a lab, finite bandwidth, junction delay/loss, backreflection, and coherent port preparation need calibration; Gaussian envelope has infinite time support, so a delayed/truncated preparation approximates it. For a real narrowband electromagnetic or acoustic wave, use analytic-signal energy convention and calibrated bandwidth. No lab result claimed.

## Executed receipt
Local container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/ps141.py. Five modular digit profiles and three generic endpoint-clock controls; seven nontrivial cyclic shifts each = 56 channel configurations. 257 k values each = 14,392 paired frequency configurations; both clock matrices and covariant correction evaluated. 504 integrated physical pulse tests (three widths, three carriers per case). All assertions passed. Max unitarity defect 8.88522e-16, normalized trace discrepancy 3.32406e-13, gauge-covariant matrix discrepancy 1.72503e-13, pulse formula discrepancy 6.66134e-16, total pulse energy discrepancy 4.44089e-16, eigenvalue discrepancy 2.25731e-13. Alternating case L=19.116211476593747, physical d=-4.4408921e-16 numerically, stretch d0=-4.394449154672438; first positive pair k=.2841069181284494,.38734058758375917 versus physical double root .32868360526733226; split .10323366945530976. Two determinant checks passed. Linear digit example w=.5 k0=3 E+ physical .9673177752733173 vs stretch .3065208570974403; generic power control .8938163188815904 vs .30334829899606097. Constant golden digit case identical; golden-growth profile at shift 1 swaps d sign and hence gives identical energies, as predicted. No failed assertions. Chosen word lengths, rotations, coupler, bandwidth, frequency grid, numerical quadrature and seed; not a parameter-free prediction of an actual material. Finite Gaussian integration and floating arithmetic only, no native CI or independent audit. Generic controls confirm non-arithmetic specificity. This is a decisive limited counterexample to arbitrary mixed-network clock substitution, not a fundamental arithmetic law or broad falsification.

Manager audit request: verify trace, pulse overlap and equal-period counterexample; distinguish closed eigenfrequencies from true scattering poles and a fixed physical coupler from a covariant phase-reference change. RESUME HERE: investigate a coupling genuinely derived from a continuous wave equation at a calibrated junction, rather than choose an abstract rotation. Test whether its phase and group delay enforce any clock covariance, compare smooth and sharp junction controls. No schedule changes, prior evidence untouched, no routine notification.

## Executed reproduction
~~~python
import numpy as np
from scipy.integrate import trapezoid
from numpy.polynomial.legendre import leggauss
rng=np.random.default_rng(141)

def clocks(A):
 A=np.array(A,dtype=float);x=np.full(len(A),.5);y=x.copy()
 for _ in range(120):
  x=1/(A+np.roll(x,-1));y=1/(np.roll(A,1)+np.roll(y,1))
 z=np.roll(x,-1);Y=np.roll(y,-1)
 assert np.max(abs(1/x-A-z))<1e-12
 assert np.max(abs(1/(A+y)-Y))<1e-12
 R=-2*np.log(x);r=-.5*(np.log(x)+np.log(y)+np.log(z)+np.log(Y));g=.5*np.log(y/x)-np.log1p(x*y)
 assert np.max(abs(r-R-(np.roll(g,-1)-g)))<1e-12
 return R,r

# paired cycles are two cyclic rotations of one word/profile; same total length by construction.
profiles={}
for name,A in [('golden_digit',[1]*8),('linear_digits',list(range(1,9))),('square_digits',[j*j for j in range(1,9)]),('random_digits',rng.integers(1,30,8)),('alternating_digits',[1,9]*4)]:
 profiles[name]=clocks(A)
# independent generic controls with the same endpoint clock structure
phi=(1+np.sqrt(5))/2
for name,l in [('power',np.log(np.arange(2,10,dtype=float))),('golden_growth',np.arange(1,9)*np.log(phi)),('random_pareto',np.log(1+rng.pareto(1,8)))]:
 profiles[name]=(2*l,l+.5*(np.roll(l,1)+np.roll(l,-1)))
# directional ideal reciprocal junction: rotation forward, transpose in reverse.
B=np.array([[1.,-1.],[1.,1.]])/np.sqrt(2)
I=np.eye(2);freq=np.linspace(0,24,257)
# normalized real time envelope: integral |f|^2=1; carrier can be arbitrary.
max_unit=max_trace=max_gauge=max_pulse=max_conserve=max_l2=0.;cases=0;solves=0;pulses=0
for name,(R,r) in profiles.items():
 L=R.sum();assert abs(r.sum()-L)<1e-12
 for j in range(1,len(R)):
  a0=R[[0,j]];a=r[[0,j]];b0=L-a0;b=L-a
  d0=a0[0]-a0[1];d=a[0]-a[1];delta=a-a0
  for k in freq:
   A0=np.diag(np.exp(1j*k*a0)); A=np.diag(np.exp(1j*k*a)); B0=np.diag(np.exp(1j*k*b0)); Bt=np.diag(np.exp(1j*k*b)); D=np.diag(np.exp(1j*k*delta))
   U0=B.T@B0@B@A0;U=B.T@Bt@B@A
   # use physical clock but changed second-junction reference; B replaced by D B D*, B.T unchanged.
   Uc=B.T@Bt@(D@B@D.conj().T)@A
   max_unit=max(max_unit,np.max(abs(U.conj().T@U-I)),np.max(abs(U0.conj().T@U0-I)))
   max_trace=max(max_trace,abs(np.trace(U)*np.exp(-1j*k*L)-(1+np.cos(k*d))),abs(np.trace(U0)*np.exp(-1j*k*L)-(1+np.cos(k*d0))))
   max_gauge=max(max_gauge,np.max(abs(Uc-U0)))
   # exact determinant fixes global phase; eigenvalues unordered.
   e=np.linalg.eigvals(U*np.exp(-1j*k*L));theta=np.arccos(np.clip((1+np.cos(k*d))/2,-1,1));pred=np.exp(1j*np.array([theta,-theta]));max_l2=max(max_l2,min(np.max(abs(e-pred)),np.max(abs(e-pred[::-1]))))
   solves+=1
  # single transit: B.T A B e1; two delayed pulses interfere, total energy remains 1.
  for w in [.15,.5,1.5]:
   for k0 in [0.,3.,11.]:
    tt=np.linspace(min(a)-12*w,max(a)+12*w,8193)
    def wave(shift):
     t=tt-shift;return (np.pi*w*w)**(-.25)*np.exp(-t*t/(2*w*w)-1j*k0*t)
    u,v=map(wave,a);p=(u+v)/2;m=(-u+v)/2
    ep=trapezoid(abs(p)**2,tt);em=trapezoid(abs(m)**2,tt)
    expected=.5*(1+np.exp(-d*d/(4*w*w))*np.cos(k0*d))
    max_pulse=max(max_pulse,abs(ep-expected));max_conserve=max(max_conserve,abs(ep+em-1));pulses+=1
  cases+=1
  if j==1:
   k=3.;w=.5
   e0=.5*(1+np.exp(-d0*d0/(4*w*w))*np.cos(k*d0));e=.5*(1+np.exp(-d*d/(4*w*w))*np.cos(k*d));
   print(name,'L',L,'d stretch/flight',d0,d,'pulse port energies',e0,e,'trace gap k3',abs(np.cos(k*d)-np.cos(k*d0)))
assert max_unit<1e-12 and max_trace<1e-11 and max_gauge<1e-11 and max_pulse<1e-10 and max_conserve<1e-10 and max_l2<1e-7
print('cases',cases,'frequency configurations',solves,'pulse tests',pulses)
print('max unit,trace,gauge,pulse,conserve,eig',max_unit,max_trace,max_gauge,max_pulse,max_conserve,max_l2)
from scipy.optimize import brentq
R,r=profiles['alternating_digits'];L=R.sum();d=R[0]-R[1]
# theta in [0,pi/2] for balanced splitters, so each sign equation crosses within this bracket.
center=2*np.pi/L
def angle(k):return np.arccos(np.clip((1+np.cos(k*d))/2,-1,1))
roots=[brentq(lambda k:k*L+s*angle(k)-2*np.pi,(2*np.pi-np.pi/2)/L-1e-12,(2*np.pi+np.pi/2)/L+1e-12,xtol=1e-14) for s in [1,-1]]
for k in roots:
 a=R[:2];b=L-a;U=B.T@np.diag(np.exp(1j*k*b))@B@np.diag(np.exp(1j*k*a));assert abs(np.linalg.det(I-U))<1e-11
assert roots[0]<center<roots[1]
print('first positive pair (stretch), physical double root, split',roots,center,roots[1]-roots[0])
~~~
