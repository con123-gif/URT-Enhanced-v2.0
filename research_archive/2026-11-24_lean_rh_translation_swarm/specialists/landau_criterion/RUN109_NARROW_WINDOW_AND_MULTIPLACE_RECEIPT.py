#!/usr/bin/env python3
"""
RUN109 Landau lane — narrow cofinal windows; accepted restricted B3 junction.
28 November 2026. Human conditional derivation and exact rational regression;
no new local Lean execution. Credit Alpöge, Sernau, Claude and collaborators.
Compact lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Current mission/spine/ledger blobs c894234c49cf82dac100631755fe71fc01127a7b,
506b7eff35b209c869626443c054e635c799a3d9,e517e448ae42f472c3aded1033299db1d18fba82.
Read all five mandatory lightning checkpoints, AGENTS, SWARM, HANDOFF,
EXPANSION. Peer commits bf5a242a (partial marks), 896dd5bc (relative height),
c96f2d18/2cd2c0a2 (Selmer), b4ff7264 (kernel inference) are distinct.

1. Actual accepted evidence, not inferred from workflow labels

Native endpoint RUN109 (integration numbering) run 46167991747 retained:
immutable state 8cf590a71ded71a5ebd00fbdea29d6fa45c39427,
compute/rh-compact-urt-native-endpoint-join-20261128/outputs/run92/
run92_squared_star_results.json blob a8b088f03046dd180861e4427697af3b38b1697a.
Actual terminal urt_native_zeta_line compiler exit 0; graph exit 0;
standard axioms only. Live spine records 207825 terminal declarations,
8747620 edges, zero missing. Human assembly and original full replay
flags false. No claim of independent RH solution or removal of A/B/C.

NEW: repaired RUN107 multi-place run 46170603848 actual status
compute/rh-compact-b3-multiplace-import-closure-20261128/status.json
(state branch blob 519fe87c2336508380d1e4ffd56729c2b669a855)
reports exit 0, 3165.11 seconds. Its generic B2 tail still says
caller_replacements_checked=false, but the later specific multi-place
receipt outputs/multiplace/run103_multiplace_receipt.json (blob
c26b8aac953aa2cfbf74f7e19b9d936f41ee8db9, SHA256
cead2481d25120fefeaaaa66345dff84a7f253c40a4206544f711e32be618726)
explicitly records the actual THREE replacement roots:
Filling.IsFillingLevel.exists_intermediateGroup_lines_restricted_depth,
Filling.IsFillingLevel.exists_finite_sieveSystem_restricted_depth,
Filling.energy_fixingSet_le_restricted_depth.
Original and replacement types guarded, 3 markers, compile exit 0 in
14.65 s, all six standard axiom reports; graph exit 0 in 76.08 s;
120317 union declarations, 3994306 edges, zero missing, 16 reachability
guards true (count keys in reachability_guards). All old masks 0 on
replacement-side paths as specified, generic floor supplier retained.
Artifact-only compiled RHRun102System.olean SHA256
5c606796e067c8484c2bc7fa138cf790146108ba0376d6018c60eddd457dcdb6.
Original/reduced six-root graph SHA256
f3ba6859d5f2d1a4baeb31e250f799fc3ff9f3af7708fa81d92f7a27f835a909.
This is local acceptance, not terminal integration. Do not repeat build.

2. Dynamic branch decisions and changed live contexts

Initial candidates: B3 import obstruction, RUN108 analytic proof audit,
untwisted mean. Receipt resolves import obstruction AND all three local
callers, so update their shared dependencies once, not rescan:
RUN105 direct six-caller B2/B3 join now has its missing supplier
RHRun102System. RUN106 real Bessel and same-data row positivity still
require independent real/Bessel and theta objects; do not merge those
contexts. The two routes to the same finite sieve context are now merged
at the accepted restricted-depth theorem; no terminal edges retired.
Registry blob 134b47438b10e23a6e0c2391cdf73548b2d874a3 inspected for
RUN105/106 and restricted join; no matching Landau join registration
in returned matching entries. Local lean/lake unavailable. Native
replay remains dependent on shared authenticated workspace.
While the compile route is unavailable locally, examine analytic branch.
Untwisted mean (dependency 33c37917) lacks a native arithmetic producer
and has different modulus/character context; backtrack, do not merge.
RUN108 positive mass (same fixed twisted d) survives audit below. The
fixed 3/2 endpoint was only a gamma-tail choice, not a structural premise.
Explore shorter fixed windows by re-centering and retuning moments.
A single fixed log-window length in absolute units would require sigma
varying with U; the fixed-center Cauchy estimate gives no uniform
control for that move. Backtrack to any fixed relative width delta>0.

3. Source-matched theorem and proof

Source blobs unchanged:
Lib/Analytic/Landau/PolarLandau.lean 6b80c9062a74ecadcd9c51f9459cb3c71ac2ded9
(IsPolar, laplace_pow);
New/Endgame/OneSidedCriterion.lean 93f9a2f5e8cde2438a3cbf030ba823c9613d0ba3
(entireL_ne_zero_of_primeError_le and derivative argument in eventually_moment_le);
New/Endgame/PrimeError.lean 63eb3d79d95ad815878e623b96f237240058c8e2
(isPolar_primeError); Lib/Analytic/QuadraticTwist/ZeroFreeTwist.lean
1d873bd3fef2c4ba301ce38e0469cc1817e6aa11 (exists_entireL_quadTwist_ne_zero).
RUN108 c1e92626321229441ffdb15b42b6b03df276dddd.
No Main/RH import or shortcut.

Let IsPolar E r, 0<beta<1, Re r(a)>=0 for real a>beta. Fix ANY
0<delta<=1, before all U and eta. Put g(v)=exp(v) E(v). Assume for
every eta>0 and U0 there exists U>=max(1,U0) with
 integral_[U,(1+delta)U] g_+(v) exp(-beta v) dv <= exp(eta U).   (W_delta)
Then r(rho)=0 whenever Re rho>beta.
For E(v)=primeError(d,M,exp v), (W_delta) is exactly
 integral_[Y,Y^(1+delta)] max(primeError(d,M,x),0) x^(-beta) dx <= Y^eta.
The old W is delta=1/2; choosing 0<delta<1/2 weakens its producer
by restriction of a nonnegative integral. No strict converse asserted
for the actual arithmetic functions. Even one fixed width e.g. .01
suffices. Delta may depend on fixed d and beta, but not on U/eta in
this lemma. All admissible d still required for the native twist choice.

Proof: IsPolar gives |g(v)|<=C exp(2v) on v>=0 and the meromorphic
Laplace transform Phi. Let
 A=128/delta^2, sigma=A+2, q=delta/8, h=Aq, m=1+delta/2,
 k=ceil(Am U), D0=sigma-beta.
For Re z=sigma let A_k(z)=(-1)^k Phi^(k)(z)/k!.
Differentiation is justified by native integrability and local
exponential domination, as in eventually_moment_le. Exact signed
cancellation before norms gives
 |A_k(sigma+it)|+Re A_k(sigma)
 <=2 integral_0^infinity g_+(v) v^k exp(-sigma v)/k!.
On the selected window this is at most 2 exp(eta U) D0^(-k)
using exp(-w)w^k/k!<=1. On either tail use |g|<=C exp(2v) and tilt
by +/-h, then laplace_pow; the tail integral divided by C is at most
 T=exp(-h(1+delta)U)/(A-h)^(k+1)+exp(h U)/(A+h)^(k+1).
This is valid since A>h>0. Define
 Lp=2/A+q+q^2, Lm=2/A-q+q^2.
Elementary log inequalities log(1+x)<=x, -log(1-q)<=q+q^2
for 0<=q<=1/2, and log(1+q)>=q-q^2 give
 log(sigma/(A-h))<=Lp, log(sigma/(A+h))<=Lm.
For the given constants Lp<=5/32, Lm<0 and BOTH
 -h(1+delta)+Am Lp <= -2,
  h+Am Lm <= -2.
Indeed both left sides equal 2m-Aq delta/2+Am q^2
=2m-8+2m=4m-8<=-2. For Lm<0 use
2/A=q^2 and 2q^2<q. Ceiling k in [AmU,AmU+1] therefore gives
 sigma^k T <= exp(-2U) [exp(5/32)/(A-h)+1/(A+h)].
Since D0<sigma, the RUN108 bound follows with fixed constants:
 |A_k(sigma+it)|+Re A_k(sigma)
 <=2[exp(eta U)+C C_delta exp(-2U)] D0^(-k), uniformly in real t.

Audit of the remaining RUN108 argument with exact IsPolar source:
punctured limits force poles simple at Re>0 and zero-residue germs
removable. Use meromorphic germs rather than arbitrarily assigned
values at a singular point. All nonremovable poles lie at Re<=2 by
Laplace identity; meromorphicity on C makes the relevant compact
enlarged disks contain finitely many poles. At the real center sigma,
take D<=D0 the smallest distance to a pole in the open D0-disk, or
D0 if none. If the unique nearest pole is real and D<D0, its residue
is real by conjugation of the Laplace identity and continuation,
strictly positive by the signed premise. Subtract its simple principal
part. Cauchy on a larger radius e>D (no other poles) gives
 Re A_k(sigma)>=(c/D)D^(-k)-O(e^(-k)).
Otherwise choose a nonreal nearest pole at distance D (or any assumed
pole with Re>beta when D=D0); move sigma vertically to its imaginary
part so distance is strictly below D. Slight vertical perturbation
avoids the finitely many tie heights; equal imaginary part cannot
give a tie since all poles lie strictly left of sigma. The new center
z=sigma+it has a unique nearest pole at d<D. Choose d<e<D avoiding
other poles at z. Subtract principal part at z and use Cauchy at sigma
where the germ is analytic on the open D-disk. Obtain
 |A_k(z)|+Re A_k(sigma)>=(|c|/d)d^(-k)-O(e^(-k)).
In both cases choose eta<Am log(D0/d) (d=D in real case), AFTER
fixing centers, BEFORE selecting cofinal windows. Multiply by d^k
and use k>=AmU. Upper bound tends to 0 and lower to |c|/d>0.
This proves the human conditional lemma; no new analytically
substantive premise except W_delta. Negative real pole sign cannot
be dropped (E(v)=-exp((a-1)v), beta<a<1, zero positive mass but
residue -1). No uniform d cutoff is used.

Further quantifier simplification: for a fixed eta0>=0, if the RHS
of W_delta is Y^eta0 on arbitrarily distant windows at beta, then at
beta'=beta+eta0<1 the integral is <=1, since x>=Y. Thus every
eta'>0 follows at beta'. The residue sign premise restricts to the
smaller half-plane. In the RH application it suffices to prove a
single slack eta0 at each beta approaching 1/2 with beta+eta0->1/2.
This may simplify the arithmetic target; it is not an unconditional
prime estimate. The actual native twist lemma allows arbitrary fixed
imaginary height and rules out the twisted real zeros in the
necessary interval; at rho the numerator in isPolar_primeError has
a nonzero base order and no twisted orders. Native change-level and
reflection remain unchanged. This audit is a source-matched check
by the same lane, not independent reviewer signoff.

4. Actual regression and verification status

Executed exact Fraction test below in local sandbox: 8200 parameter/
window cases, 3 damaged choices rejected. The general proof above,
not finite tests, justifies all real delta. No native rh_scan/prune/
reduce/auto/frontier execution, Lean compilation, new terminal graph
or arithmetic bound this turn. No O(N) general proof-search claim.
The accepted RUN107 graph is actual CI evidence, separate from this
human Landau candidate. No protected edits or schedule changes.

RESUME HERE: integration/kernel/theta, obtain the accepted RHRun102System
artifact with the SHA above and accepted active_b2_fused object in ONE
authenticated compact workspace, compile COMPACT_RUN105_DIRECT_RESTRICTED_B2_B3_JOIN.lean
as RHRun105RestrictedJoin; require six markers, twelve standard axiom
reports, twelve original/new root audits with all supplier masks.
Do not cold-build or reopen the now accepted six-root stage. Keep
RUN106 real Bessel and the narrower analytic producer separate and
open until their own verification. Retain original terminal baseline.
HANDOFF integration / kernel / prime / audit. Human reconstruction OPEN.
"""
from fractions import Fraction as F

def main():
    n=0
    for d in range(1,41):
        for j in range(1,d+1):
            delta=F(j,d); A=128/delta**2; r=delta/8; m=1+delta/2; h=A*r
            lp=2/A+r+r*r; lm=2/A-r+r*r
            assert lp<=F(5,32) and lm<0
            assert -h*(1+delta)+A*m*lp<=-2
            assert h+A*m*lm<=-2
            for v in [F(1),F(11,10),F(4,3),F(5),F(10),F(1234,17),F(10000),F(31,7),F(98,29),F(15,13)]:
                z=A*m*v;k=-(-z.numerator//z.denominator)
                assert -h*(1+delta)*v+k*lp<=-2*v+F(5,32)
                assert h*v+k*lm<=-2*v
                n+=1
    D=F(1); A=128/D**2; r=D/8; h=A*r; p=2/A+r+r*r; m=2/A-r+r*r
    assert A*(2/A)>-2
    assert h+A*m>-2
    assert -h*(1+D)+A*(1+D)*p>-2
    print(f'exact parameter/window cases: {n}; 3 negative controls rejected')

if __name__=='__main__':
    main()
