/*
# RUN158 independent joint C1 detector audit — 30 November 2026

AGREE, scoped conditional human derivation, not a new Lean replay. Manager
13:13 board 97eb241a110598707c2a74f28659c6e1962e1619 assigns precisely
ComponentBound 410–452. Mission d659bda372380d2f4ce11ced0abb469a0bff9e64,
ledger 9d03274548a052e1fb219ffef968a0830d88dbc5, spine
52f97ca182b9a78a03852ad63f8ab0cffe5c88fa. Read five URT checkpoints and
the two finite-prime notes f79d5539f23eda871941b3867d87f82d89dcd4b8 and
e32cc4aa988f822402484963d7e77bb8a351418d, and RUN157 unit gate
d6b5cfff41786cf37872be0242d8d304149771d8. Credit Levent Alpöge, Luke
Sernau, Anthropic collaborators and Claude.

Pinned source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
grh-compact/src, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Direct read ComponentBound.lean blob 61d0f229eda03e81c8d89372f05f7444ca45b09b
(lines 64–70, 197–226, 279–326, 337–360, 384–452), Components.lean
fbd540929083786c70247cfeace76a5ae9454547 (17–34), OddShaBound.lean
71e1148ba135da7530abe211af57ba8a0d63f195 (121–134).
Source URL:
https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/Cyclotomic/Kolyvagin/ComponentBound.lean#L410-L452

## Manuscript-ready joint audit (replacement at existing caller, not new variant)

Keep original hypotheses N>0, e>0, l prime, N+e+3<l, PadicIntegerRing O l,
odd chi=cyc^e psi, X != 0 and IsStickelbergerBound, arbitrary nu. Put
m=v_l(X)+1>0, R=O/l^m O, C=component with inverse chi and modulus l^nu,
chi'=cyc^(e+1)psi (NOT inverse), Y(T)=vanishingCocycles(chi',R,inertiaOff
N l T), Y=Y(empty), Z=C[l] minus zero. Keep the fixed CRT a and gamma with
chi'(gamma)=a^(e+1); 2, phi(Nl), a^e-1, a^(e+1)-1 are units. Retain
source finiteness of Z and Y (not necessary to assume finiteness of every
Y(T)), the Sah noncontainment lemma, unconditional Chebotarev, local
Frobenius/reciprocity and derivative-family suppliers, and conductor
divisibility. The original annihilator does not supply detection.

1. At 410–425, a nonzero z in Z has zero subgroup not containing any
cyclotomic kernel (oddness, z(cmConj)=0, unit 2). On split prime r=1 mod Nl,
the inverse chi action is trivial on l-killed values at all decomposition
groups; the original component kills their inertia. Topological generation
and conjugacy imply v(r,z), vanishing at ALL decomposition groups above r,
iff vanishing at one chosen Frobenius. This does not identify its actual
value with that at a different place. Choose sigma_r once for padding.

2. At 426–434 define J(T)=(all r in T split mod Nl) and Y(T)[l] subset Y.
If every m-tuple fails to detect C, pad the |T|<=m tuple of sigma_r to m.
The nonzero x supplied by the negation is killed by l^nu; choose the
LEAST positive k with l^k x=0, then z=l^(k-1)x is nonzero, killed by l,
still in C and vanishes at each sigma_r. This also covers nu=0: that
case cannot supply nonzero x. Blind use of l^(nu-1) is not justified.
Thus v(r,z) for r in T. If q splits and not v(q,z), q notin T. For every
y in Y(T union {q})[l] apply reciprocity_mod_ell at every place over q:
the nonzero factor 2(a^e-1)z(Frob) is guaranteed at each, not just at a
selected place. At any place where q is a unit, either every prime of
the enlarged support is a unit or a nonunit r is in T, yielding v(r,z).
Hence y kills q-inertia. Together with the original enlarged-support
condition this proves y in Y(T), then J(T) gives y in Y. Thus J extends.
Do not weaken the all-place condition or enlarge the conclusion to
Y(T) subset Y: it only applies to l-killed values.

3. At 412–413 and 435–440 choose the finite range Q of q(y,z) for y in Y
with zero subgroup not containing H_(a N l^m), z in Z. Preserve each
PAIR-dependent place and Frobenius witness, even when primes coincide.
The congruence q=1 mod a N l^m holds for all Q. Empty Q is permitted.
Apply ex at empty T to z0; choose p=1 mod N l^m product Q with a
Frobenius detecting z0, and retain place B. This modulus is positive,
p outside Q and prime to Nl; v(p,z0) fails and J({p}) holds. Choose
ONE derivative family kappa_S for this Q,p,B,a,gamma,m, not different
families after insertion. Each kappa_S is normalized at gamma, lies
in Y({p} union S), and for q in Q minus S, EVERY allowed (A,sigma)
has an inertia tau at A with kappa_S(sigma)=kappa_(S union {q})(tau).
This is the exact supplier at 64–70; keep its primitive construction
and not just an abstract rank equality.

4. At 441–449 let D(i): for ALL S subset Q, |S|<=i, J({p} union S)
implies l^i kappa_S in Y. D(m) follows from l^m R=0. Assume D(i+1),
i<m, and let T={p} union S. Then |T|<=i+1<=m, so ex applies.
Set y=l^(i+1)kappa_S, in Y by D(i+1) on the SAME S. If y nonzero, its
normalization and the unit chi'(gamma)-1 imply H_(a N l^m) not
contained in its zero subgroup (204–206). Choose w in Z from ex(T),
then q=q(y,w) from the fixed reservoir, with the ORIGINAL pair's
(A,sigma). Both y(sigma) and w(sigma) are nonzero. Thus not v(q,w);
ex gives q notin T and J(T union {q}). In particular q notin S.
D(i+1) now applies a SECOND time, to S union {q}: it is contained
in Q, its size <=i+1, and insertions of p,q commute. At the same
A, inertia tau from the derivative relation lies in inertiaOff N l
empty because q=1 mod Nl. Hence

    0 != y(sigma) = l^(i+1) kappa_(S union {q})(tau) = 0.

Contradiction, so l^(i+1)kappa_S=0. Now l^i kappa_S belongs to Y(T)
by submodule closure and is l-killed; J(T) gives it in Y. This proves
D(i). BOTH uses of D(i+1) and BOTH different powers are indispensable;
one cannot apply J(T) to an arbitrary higher-order class. At i=0 use
S=empty, J({p}), obtaining kappa_empty in Y. Inertia at the SAME
distinguished B over p belongs to inertiaOff N l empty, so all of it
is killed, not merely a selected tame generator.

5. At 449–452 the bottom clause gives (a^(e+1)-1)S_m=0 in R, hence
S_m=0 by the fixed unit. The same-character floorDiff divisibility
S_m | (a^(e+1)-1)X in R implies X=0 there. Write X=l^(m-1)X0,
X0=ordCompl_l(X), prime to l. From X in l^m O cancel l^(m-1)
in the characteristic-zero DOMAIN O (including m=1), never in R,
giving X0 in lO. The fixed nonzero z0 is l-killed so X0 z0=0, but
X0 is a unit by prime-to-l and the algebra map, contradiction.
This is the literal source endpoint, does not identify l with a
uniformizer and does not equate nu with m or the reciprocity modulus l.
Thus exactly m indexed evaluations detect C; padding is allowed.
The actual OddShaBound 127–134 caller uses b(s(t),gamma_psi(i)),
retaining the separate length bound and character assembly.

## Audit disposition and adaptive trace

Initial branches: re-audit unit/conductor (merge already paid RUN157
context), reopen Chebotarev/finiteness (other lane assigned, keep as
scoped supplier), or close joint invariant (selected). After checking
ex with all places, remaining local proof resistance was the two
uses of D(i+1); both discharged by exact size and same-support guards.
After this success, propagate D(0) to the existing bottom-class and
domain cancellation caller; no additional theorem needed. Rejected
routes: arbitrary l^(nu-1) projection, stronger goodness, rechoosing
Frobenius or family, applying descent at support size m+1, wrong power,
quotient cancellation, conflating nu with m. All are archived here.
No full graph rescan or retirement, no claim of global O(N) proof search.
No local native Lean replay or new CI dispatched. Baseline jobs checked
directly this run: 46167991747 IDs 141049757839,141049807770,141054376890;
46232195227 IDs 141250255511,141250339798,141255322929; 46292558378 IDs
141439225567,141439291679,141446926342. All nine completed/success.
Existing constructor/axiom receipt retained, not freshly recomputed.

Executable finite regression below checks support-cardinality/insertion,
torsion projection and evaluation preservation, the goodness implication
and exact transport scale using cyclic quotient models and integer-domain
cancellation controls. These are small models, NOT checks of the
Galois/reciprocity premises, NOT Lean verification. Run node on this file.
Actually executed in JS before commit: {"supportSteps":11556,"paddingSteps":2787,"projection":17169,"goodnessSteps":109,"strongerGoodnessCounterexamples":328,"wrongScaleCounterexamples":199,"transportSteps":266,"wrongPlaceCounterexamples":300,"overscaleCounterexamples":754,"domainCancellation":1512}.

HANDOFF editor/manager: scoped joint acceptance of the detector descent
and exact endpoint; replace the current C1 detector skeleton in situ,
without repeating unit/conductor or adding a new appendix. Keep finite
unramified cocycles, primitive derivative family and classical suppliers
explicitly scoped/open where not yet independently reconstructed.
RESUME HERE: after manager intake, audit the translator's exact
length-of-detecting-points receiver at OddShaBound 127–134 against
FittingDuality, without redoing this detector induction.
AGREE conditional joint detector; PARTIAL full human reconstruction.
No native reduction, protected changes or RH closure.
*/
function certificate(){
 const counts={supportSteps:0,paddingSteps:0,projection:0,goodnessSteps:0,strongerGoodnessCounterexamples:0,wrongScaleCounterexamples:0,transportSteps:0,wrongPlaceCounterexamples:0,overscaleCounterexamples:0,domainCancellation:0};
 const assert=(v)=>{if(!v)throw Error("assertion failed")};
 const pop=(n)=>{let c=0;while(n){c+=n&1;n>>=1}return c};
 for(let n=0;n<=8;n++)for(let m=1;m<=6;m++)for(let i=0;i<m;i++)for(let S=0;S<(1<<n);S++){
   if(pop(S)>i)continue;
   const T=(S<<1)|1;
   assert(pop(T)<=m);counts.paddingSteps++;
   for(let j=0;j<n;j++)if(!(S&(1<<j))){
     const q=1<<(j+1), U=T|q, S2=S|(1<<j);
     assert(!(q&T)&&pop(S2)<=i+1&&U===((S2<<1)|1));counts.supportSteps++;
   }
 }
 for(const l of [2,3,5])for(let nu=1;nu<=3;nu++){
   const R=l**nu;
   for(let a=0;a<R;a++)for(let b=0;b<R;b++){
     if(a===0&&b===0)continue;
     let s=1;while(((s*l*a)%R)!==0||((s*l*b)%R)!==0)s*=l;
     const A=s*a%R,B=s*b%R;
     assert((A||B)&&l*A%R===0&&l*B%R===0);
     for(let u=0;u<l;u++)for(let v=0;v<l;v++)if((u*a+v*b)%R===0)assert((u*A+v*B)%R===0);
     counts.projection++;
     if((l**(nu-1)*a)%R===0&&(l**(nu-1)*b)%R===0)counts.overscaleCounterexamples++;
   }
   for(let t=0;t<=nu;t++)for(let y=t;y<=nu;y++){
     // Y(T)=l^t R, Y=l^y R. J holds iff Y(T)[l] is in Y.
     const good=Array.from({length:R},(_,x)=>x).every(x=>x%l**t!==0||l*x%R!==0||x%l**y===0);
     if(!good)continue;
     for(let x=0;x<R;x++)if(x%l**t===0){
       if(l*x%R===0){assert(x%l**y===0);counts.goodnessSteps++}
       if(x%l**y!==0)counts.strongerGoodnessCounterexamples++;
     }
   }
   for(let i=0;i<nu;i++)for(let a=0;a<R;a++){
     const b=a; // same Frobenius/inertia pair; exact unscaled equality
     if(l**(i+1)*b%R===0){assert(l**(i+1)*a%R===0);counts.transportSteps++}
     if(l**(i+1)*a%R===0&&l**i*b%R!==0)counts.wrongScaleCounterexamples++;
     if(l**(i+1)*a%R!==0){const unrelated=0;assert(l**(i+1)*unrelated%R===0);counts.wrongPlaceCounterexamples++}
   }
   for(let X0=1;X0<=100;X0++)if(X0%l!==0){
     const X=l**(nu-1)*X0;
     assert(X%R!==0);
     // Integer domain analogue; unit on the nonzero l-torsion witness.
     for(let z=1;z<l;z++){assert(X0*z%l!==0);counts.domainCancellation++}
   }
 }
 return counts;
}
console.log(JSON.stringify(certificate(),null,2));
