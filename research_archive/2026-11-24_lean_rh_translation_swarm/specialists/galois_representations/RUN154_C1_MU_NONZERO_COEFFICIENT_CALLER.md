# RUN154 — C1 nonzero Fontaine scalar at the actual crystalline localization

30 November 2026, 16:15 manager assignment. Human source-matched proof of an existing supplier; independent audit pending. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Read live mission d659bda372380d2f4ce11ced0abb469a0bff9e64, exact sprint 6369213f644dce0fd862090490e048b4723ba17e and lightning 915f23bed902066111065dbdf0c5c3342d15fb52, five integration checkpoints, live spine/ledger and manager board 6fc8ae429a2ea42d67af12d4a62a9f746aa2a6c8, AGENTS and swarm handoff. Follow board's assigned nonzero-mu gap; do not re-audit RUN153 (translator's assignment). Source reads:
- Lib/PadicHodge/PeriodRings/Ainf.lean d8c081552c611132f69033129f9a37dbd167484a, 26–46, 58–96, 149–153.
- ThetaKernel.lean ab5766dd9ea95412ad15247cef74b9b701250797, 21–25, 74, 113–119, 150–164, 169–196, 229–230.
- AmaxStructure.lean 1be9736d2c48bece6dd038c72d14b6f807cff9df, 151, 186–193, 314–323.
- BdRPlus.lean f828ee87f4914572d457b364b38c6c6b0fbc8372, 19, 77–81, 129–152.
- BdR.lean 326d41233ac7638a50194f3ade22350c9b038ad5, 75–85, 169–175, 184–186, 205–220.

## Exact argument at ThetaKernel.constantCoeff_mu_ne_zero and BPlus.mu_ne_zero

Let p be the original prime (including 2), O^flat the perfect characteristic-p tilt, S=W(O^flat), e=epsRoot, epsTilt=e^p, tau=[e]-1 and mu=[e^p]-1. The untilt is a multiplicative map preserving 1 (not assumed additive). Ainf.isPrimitiveRoot_untilt_epsPow at s=1/p gives that e^sharp has exact order p in O_C, so e^sharp != 1 and hence e != 1. The zeroth Witt coefficient c0 is a ring homomorphism and sends [x] to x. Consequently
    c0(tau)=e-1 != 0,
    c0(mu)=e^p-1=(e-1)^p != 0.
The equality is the characteristic-p binomial identity; the last inequality uses only the injectivity of Frobenius in the retained perfect tilt (no domain assumption on S, Amax, BPlus or their residue quotient). Equivalently, c0(mu)=0 would give Frob(e)=Frob(1), hence e=1, contradicting its primitive untilt. This also proves tau and mu themselves nonzero by applying c0 to any putative zero. Witt.p_dvd_iff (ThetaKernel 23–24, valid for perfect characteristic-p coefficient ring) gives p not dividing either tau or mu. In particular the proof does NOT infer theta(tau) is nonzero modulo p from theta(tau) != 0; at p=2 the primitive root is -1 and theta(tau)=-2 is divisible by p in O_C. In fact theta(tau)!=0 implies tau!=0, but a separate zeroth-coefficient argument is needed for non-p-divisibility.

Let i:S->Amax and j:Amax->BPlus=Amax[1/p]. Reuse the exact integral filtration from RUN152, i^-1(p^m Amax)=(p,xi)^m, and the retained separatedness of S for (p,xi): i(x)=0 implies x lies in every such power, hence x=0. The retained p-regularity of Amax from RUN149 implies j is injective (localizing at powers of p). This is precisely the faithful scalar embedding at BdRPlus 77–79, in the same ring context. Thus j(i(mu)) != 0, as required by BdRPlus 81. No division by mu or preexisting BPlus-domain assertion is used to prove this supplier.

At BdRPlus 148 and 151–152, combine this nonzero element with the separately established BPlus domain from 142 to obtain a domain Bcris=BPlus[1/mu] and an injective BPlus->Bcris. Domain remains an input to this *subsequent* localization assertion, not a premise of mu!=0. BdR 169–175 then extends the injection through the actual BdRPlus/BdR inclusions; retain those injectivity/field assumptions, not a substitute assertion of a field before its construction. BdR 75–77 also uses this same c0(mu) != 0 to show p does not divide mu^2 for the cyclotomic congruence; injectivity of Frobenius implies reducedness, so c0(mu)^2 != 0 (a nilpotent element is killed by a sufficiently large p-power). The already existing ThetaKernel 164 non-p-divisibility of xi follows in the same context from xi*tau=mu and p not dividing mu; no second root construction. These are shared consequences, not additional independent proofs of the remaining C1 primitives.

## Manuscript-ready replacement (one paragraph, not new framework)

For the nonzero scalar in crystalline localization write e=epsilon^(1/p) in the perfect characteristic-p tilt. Its primitive order-p untilt is not 1, hence e!=1. The zeroth Witt coordinate of mu=[e^p]-1 is (e-1)^p!=0 by injective Frobenius. Thus mu is nonzero and not divisible by p in A_inf, including at p=2. The previously established filtration/separation makes A_inf->Amax faithful, and p-regularity makes Amax->B^+ faithful, so mu remains nonzero in B^+. The already independently required domain property then licenses localization at mu. This is the original BdRPlus 81/148–152 receiver and the shared ThetaKernel coefficient premise, with no circular domain assumption or extra arithmetic scaling.

## Adaptive path and verification boundary

Initially consider (a) theta(mu) != 0, (b) infer nonzero by a constructed fraction field/domain, (c) zeroth coefficient and perfect Frobenius. Reject (a) because theta(mu)=0 (ThetaKernel 118–119 at j=0). Reject (b) as circular/unnecessary at BdRPlus 81, which precedes the domain at 142. Select (c). Once c0(mu)!=0 is proved, recompute remaining obligation: only scalar faithfulness, not a domain or new period. Merge with RUN152's exact filtration and RUN149's p-regularity; propagate to BPlus 81, and keep the original domain at the actual later localization caller. Reject a characteristic-p-only argument: in F_p[T]/(T^2), e=1+T != 1 but e^p=1. Executed finite negative control in JavaScript for p=2,3,5,7,11, all five cases returned e^p=[1,0] in the basis (1,T). Reproduce with:
```js
for (const p of [2,3,5,7,11]) {
  const mul=([a,b],[c,d])=>[(a*c)%p,(a*d+b*c)%p];
  let v=[1,0]; for(let i=0;i<p;i++) v=mul(v,[1,1]);
  if(v[0]!==1 || v[1]!==0) throw Error("control failed");
}
```
This is a negative control on a weakened premise, not a period-ring computation or RH test. The pinned native source already proves exactly the required statements: ThetaKernel 154–155 uses frobEnd_tau and not_p_dvd_tau; BdRPlus 81 uses mod_cast ne_zero_of_map constantCoeff_mu_ne_zero. No new competing Lean declaration or overlay is warranted; the existing source is already two lines plus one line, and the human proof pays the missing explanation, not a source reduction. For future native replay use original statements and bodies unchanged; check #print axioms constantCoeff_mu_ne_zero and #print axioms BPlus.mu_ne_zero under the pinned imports, plus root constructor-inclusive closure before retiring any edge. Local lean/lake absent; no rh_scan/rh_prune/rh_auto native execution, no new Lean certificate compilation or fresh terminal graph audit, no deletion or positive net native savings. Existing source matched, not independently audited here.

Direct GitHub Actions job-list reads this run: 46167991747, 46232195227, 46292558378, 46437806433 each pick/run/record completed/success (12/12). Manager board reports original comparator cached-entry rc0, not clean full rebuild. No duplicate build or new registry entry. A1–C3 and independent RH assembly remain open, ten-page target unmet. No general O(N) proof discovery claim.

RESUME HERE: subject to the next manager assignment, trace the actual Bcris.fundamental_sequence_surjective caller in BdR.lean 209–220 and identify the first unpaid premise after the existing period, approximation and localization derivations (in particular the simultaneous scalar denominator choices U,V and their exact identities); do not duplicate RUN144–154 or the translator's RUN153 audit.
HANDOFF TO: manager, editor and independent mathematical audit; integrate the short paragraph once at the existing C1 period receiver after scoped audit, preserving original native source.
