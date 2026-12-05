# PA81 — exact nonlinear-in-contrast cancellation beyond the cubic mass-only scattering floor (2026-12-05)

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the explicit rational counterexample and its asymptotics. P1/G1 OPEN. Manager handoff, not a user notification. No priority claim. Preflight: AGENTS, state 91e1c96f, research log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD M81 (latest retrieved entry), I80 blob 73ce7c4975643161966762cafd14fbdbb64c63e1, PA80 b1485e0b, Cathedral CI PASS run 47472805060 on 119df0a (not this replay). Prior M81 explicitly permits compensation with nonzero second moment, but gives no constructed example in retrieved entry. PA80 concerns moving measurement aperture, not this actual reciprocal exchange. Full historical and auxiliary retrieval incomplete. Chosen task: construct and independently test the compensation loophole, not duplicate certification's moment-null experiment.

## Independent audit
AGREE M81 within fixed finite support, equal positive spring stiffness, identical leads, positive masses and exactly zero first three mass moments. In the outgoing Green function denominator 2i sin(k), multiplying by -lambda gives i tan(k/2). In the reflection Neumann series the first Born term inside r/a is 2ik M1 -2k² M2 when M0=0. The double-scattering term begins a*ik*D=-k²D/2, D=sum d_j d_l |j-l|; constant and j+l terms vanish. Triple-scattering constant M0³ vanishes. Thus r=-M1 k²+i(-M2-D/4)k³+O(k⁴). The cut identity D=-2 sum C_b² is exact at M0=0, since ordered pairs crossing each cut sum to 2C_b(M0-C_b). Nonzero profile yields strictly positive sum C_b². Fixed-support analytic expansion valid near k=0; no uniform bound across varying profiles. The packet energy formula is valid for incident energy-normalized spectral weights, not bare displacement. No universal cubic floor outside the moment-null class. M81 reported numerical solves not independently rerun.

AGREE I80 scoped positivity and closed-channel resolvent: in the even sector QHQ/J >= 2 Delta; QHP/J=b f |2><0|/sqrt(2), hence the stated norm and negative Schur correction. At left boundary ghost=exp(ik_n) psi_left,n -2i sin(k0) delta_n0, so moving the source to RHS of E-H+lead diagonal gives +2i sin(k0). Flux weighting 2sin(k_n) follows discrete continuity. Square-root threshold leakage needs 0<2Delta<4, no additional coincident threshold affecting analytic inverse, nonsingular finite matching at threshold and nonzero outgoing excited boundary coefficient. In I80 tested Delta=.55; no uniform infinite-compression threshold convergence or generic nonzero coefficient proved. Numerical I80 not independently rerun.

## New exact physical counterexample
Same Hamiltonian as M81: H=sum p_j²/[2M(1+d_j)]+K/2 sum(q_(j+1)-q_j)², all masses positive, uniform springs, dimensionless k, time unit sqrt(M/K). Energy conserved, Wronskian flux conservation. No primes or zeta input. Five-site symmetric profile d=[a,c-a,-2c,c-a,a]. M0=M1=0, M2=6a+2c; half sum of squared cumulative contrasts=a²+c². To cancel cubic exact reflection require a²+c²=6a+2c. Choose c=m a, a=(6+2m)/(1+m²), with m=-29/10, giving a=20/941,c=-58/941 and d=[20,-78,116,-78,20]/941. All physical masses positive. M2=4/941=half sum C², not zero. The selected rational is illustrative, not fitted to any arithmetic observation. A whole curve exists with positive masses in a neighborhood of m=-3. This is a constructive exception to the broader interpretation of a cubic floor, not a contradiction to M81.

Exact outgoing transfer: z=exp(ik), start v_N=z^N,v_(N-1)=z^(N-1); iterate v_(j-1)=[z+1/z-(2-z-1/z)d_j]v_j-v_(j+1). Write v_0=A+B,v_-1=A/z+Bz, r=B/A=(v_-1-v_0/z)/(z v_0-v_-1), t=1/A. Rational symbolic simplification for the profile gives
r=-2(z-1)^5(7565192205130z^4+31020443625560z^3+46210261558931z^2+31020443625560z+7565192205130) /
[(17260z^4-31400z^3-45118z²+115396z+829343)(18243820z^5-18950300z^4-76530646z³+93558982z²-806181547z-876615551)].
Denominator nonzero at z=1. Therefore r/(z-1)^5 ->139338431/833237621 and R=|r|² ~ (139338431/833237621)^2 k^10. Not Born: its M2!=0 gives cubic reflection. This exhibits nonlinear rescattering *improving* the order, as well as degrading high-order Born cancellation (M81). Neither case identifies an arithmetic law. Generic symmetric mass-balanced perturbation restores cubic reflection. Exact coefficient at perturbation d+[1,-2,2,-2,1]/10000 is 18039059/47050000000 in z-1 expansion, nonzero. Same-inventory permutations generally restore quadratic reflection.

## Executed independent experiment
Python/SymPy rational transfer and mpmath 65-digit recurrence, 15 profiles, five k values .01/2^i (i=0..4), 75 stationary scattering evaluations. Exact symbolic order assertions and numerical slope, asymptotic coefficient, flux assertions all passed locally. Compensated energy slope 9.999998038789244; four-moment-null control slope 6.000132258373436; perturbed profile slope 5.998516853607426; unbalanced slope 1.9999852982915012; symmetric mean-balanced powers 1,2,3 slopes 5.999995557846445,5.999995318583672,5.9999952528623695. Four seeded mean-balanced random and four shuffled same-inventory controls slopes within 9e-6 of 4. Maximum flux discrepancy 2.1365027427959547e-65, max relative final-k energy discrepancy versus exact asymptotic .0003425038267876662. Compensated R at k=.000625 is 2.5433379286182794e-34; far below plausible ordinary lab background. No time-domain integration or experimental observation claimed. Exact rational identity is symbolic, numerical check is not interval-certified.

Exact executed replay:
~~~python
import sympy as s
import mpmath as mp
import random
z=s.Symbol('z'); Q=s.Rational
def exact(d):
 N=len(d); v=z**(N-1); vn=z**N
 for j in range(N-1,-1,-1):
  v,vn=s.expand((z+1/z-(2-z-1/z)*d[j])*v-vn),v
 return s.factor((v-vn/z)/(z*vn-v))
def moments(d):
 M=[sum(j**q*v for j,v in enumerate(d)) for q in range(3)]
 C=sum(sum(d[:j+1])**2 for j in range(len(d)-1))/2
 return M,C
a=Q(20,941); c=Q(-58,941); d=[a,c-a,-2*c,c-a,a]
print('d',d,'M,C',moments(d)); r=exact(d);print('r',r); print('leading',s.limit(r/(z-1)**5,z,1)); assert s.limit(r/(z-1)**5,z,1)!=0 and s.limit(r/(z-1)**4,z,1)==0
mp.mp.dps=65
def scatter(d,k):
 z=mp.exp(1j*k); N=len(d); v=z**(N-1);vn=z**N
 for j in range(N-1,-1,-1):
  w=mp.mpf(str(d[j])); v,vn=(2*mp.cos(k)-(2-2*mp.cos(k))*w)*v-vn,v
 A=(z*vn-v)/(z-1/z); B=(v-vn/z)/(z-1/z); return B/A,1/A
rng=random.Random(811205)
profiles={'compensated':(d,5),'null4':([Q(x,50) for x in [1,-4,6,-4,1]],3),'perturb':([d[i]+Q(x,10000) for i,x in enumerate([1,-2,2,-2,1])],3),'unbalanced':([Q(1,10)]*5,1)}
for p in [1,2,3]:
 h=[Q(abs(i-2)**p,100) for i in range(5)]; h=[v-sum(h)/5 for v in h]; profiles['power'+str(p)]=(h,3)
for i in range(4):
 h=[Q(rng.randint(-10,10),100) for j in range(4)];h.append(-sum(h));profiles['random'+str(i)]=(h,2)
for i in range(4):
 h=d.copy();rng.shuffle(h); M,C=moments(h);profiles['shuffle'+str(i)]=(h,2 if M[1] else (3 if M[2]!=C else 5))
maxflux=mp.mpf(0); maxerr=mp.mpf(0); runs=0
for name,(h,n) in profiles.items():
 assert min(h)>-1
 R=exact(h); coeff=s.limit(R/(z-1)**n,z,1); assert coeff not in [0,s.oo,-s.oo,s.zoo],(name,coeff); assert s.limit(R/(z-1)**(n-1),z,1)==0
 ks=[mp.mpf('0.01')/2**i for i in range(5)]; rr=[]
 for k in ks:
  r,t=scatter(h,k); rr.append(abs(r)**2); maxflux=max(maxflux,abs(abs(r)**2+abs(t)**2-1)); runs+=1
 pred=abs(mp.mpf(str(coeff)))**2*ks[-1]**(2*n); err=abs(rr[-1]/pred-1); maxerr=max(err,maxerr)
 slope=mp.log(rr[-2]/rr[-1],2); print(name,'order',n,'coeff',coeff,'slope',float(slope),'R',float(rr[-1]),'relerr',float(err)); assert abs(slope-2*n)<.02 and err<.01
assert maxflux<mp.mpf('1e-55'); print('runs',runs,'maxflux',float(maxflux),'maxerr',float(maxerr))
~~~

## Discriminator and next step
Measure calibrated complex reflected amplitude rather than intensity alone. Compare exact compensated array, identical inventory shuffled, symmetric mean-balanced perturbation, uniform springs independently measured. At fixed nonzero profile and k->0, energy slopes 10,4,6 respectively; finite bandwidth packet asymptotics follow M81 with s=5 for compensation. Perturbation residual dominates eventually, with crossover roughly k² ~ |c3/c5| if higher-order terms small; no numerical crossover bound established. Material precision, damping, background echoes and dynamic range must be bounded independently. This is deliberately prepared, fine-tuned, static but reciprocally coupled matter; does not demonstrate autonomous selection or a universal half exponent. Manager: distinguish linear moment cancellation from cancellation of the *full* physical scattering amplitude; search for a conservation law or evolving geometry selecting the exact nonlinear condition rather than imposing it. No fundamental RH discovery or broad falsification; no user notification. No protected file, board ownership, prior project, gate or schedule changed. Independent CI and lab validation pending.
