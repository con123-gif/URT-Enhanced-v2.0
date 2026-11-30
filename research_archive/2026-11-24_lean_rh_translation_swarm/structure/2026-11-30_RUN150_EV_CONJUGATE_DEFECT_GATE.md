# RUN150 — ev conjugate-defect merge: NO CANDIDATE for net subtraction
30 November 2026, manager 08:13 cycle. SOURCE-MATCHED mathematical identity and executed exact symbolic check; not a native replay. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Intake: current mission d659bda372380d2f4ce11ced0abb469a0bff9e64, board aa3980d6f0a8918fe4d39b0c7a9d4083d63579af, ledger 9f29b598133c1956099b0faead5f725a5fa77962; live spine, detailed manuscript, protocol, AGENTS, handoff, three pinned directives and five lightning checkpoints read. No hE rerun. Assigned local ev at [ComponentBound 121–130](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/Cyclotomic/Kolyvagin/ComponentBound.lean#L121-L130), blob 61d0f229eda03e81c8d89372f05f7444ca45b09b; caller lines 131–154. Peer finite-prime bottom/ramification delta blob 1543e09fbaf7f732bf4d7e2de28468dc0fe0278f is the starting point, not a new derivation here.

## Exact shorter algebra at the original caller

Use additive notation in the nonzero algebraic numbers. Set k=l^n, G=g, H=gamma, C=G H G^-1, y=y(x), z=y(a x), f=floorDiff(c,x), f'=floorDiff(c,a x), t=(G-1)y, u=H y-z, beta=(G-1)r=mu b. The original T at M x=0, g fixing mu_M and H having cyclotomic action a gives k t=k u=0. Retain k|M, same h, hg, f (character equality in source), hi, hk, hb, E, S, eμ, x and hx; notation f above is the integer floorDiff, not the Lean binder f. Let D=H y-C y=mu(F_g(x)) from S. Define
    Q=(a f-f') beta-D,
    P=(G-1)(z-f' r)-a(G-1)(y-f r).
Then in the actual group representation, without assuming G,H commute,
    Q-P=(G-1)u-(C t-a t).
Indeed C t=G H y-C y. The original three-term certificate is exactly
    (G-1)u-(H t-a t)-(C t-H t).
The two last residuals merge at identical context (same t, k and a), because the mod-k cyclotomic character factors through an abelian group: cyc_k(C)=cyc_k(H)=a. Thus the existing cycCharMod_eq_iff_unitsRep applied directly to C yields C t=a t, replacing the two certificates by one. hi.cycCharMod_eq hk gives G u=u. E at x and ax and hi.sub_nsmul_mem_principalUnits give P in principalUnits A. Consequently Q lies there too, and eq_of_mem_principalUnits hk gives the original ev equality. No extra local field theorem, no independent choice of mu, no change to bottom or off-support callers.

Actual character source [CyclotomicCharacter 60–82](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/ClassField/Places/CyclotomicCharacter.lean#L60-L82), blob 646e8d1d9697198253eed8ada1073e7996d5c939: cycCharMod_eq_of_dvd transports equality along k|M; cycCharMod_eq_iff_unitsRep acts on k-torsion; IsFrob.cycCharMod_eq supplies inertia action. [GaussSums 90–101](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/Cyclotomic/Stickelberger/GaussSums.lean#L90-L101), blob b242e0965fdabcf6a8dcc3da33511507bf8bd4bf, supplies T and E's callers. No claim this is a new arithmetic theorem.

## Adaptive branch decision and literal scope measurement

Initial route: finite-prime separate t_x and t_ax residue-unit equalities, then transport H. This would require constructing two torsion preimages and separate root-rigidity invocations; the existing native proof already obtains the final equality with one root-rigidity invocation. Backtrack to the existing combined principal-unit expression P. After algebraic expansion, merge the two t-residuals above, recompute local source cost and keep the unchanged u guard. Candidate (diagnostic only; NOT a Lean patch for integration):
```diff
-      cycCharMod_eq_iff_unitsRep.1
-      (cycCharMod_eq_of_dvd d f) t - X t g)
+      cycCharMod_eq_iff_unitsRep.1 (cycCharMod_eq_of_dvd (g := g * γ * g⁻¹) d
+        (by simpa [mul_comm] using f)) t)
```
Same source 121–130: original 10 nonblank lines including statement / 733 Unicode code points, diagnostic 10 / 774. Whole file nonblank physical lines including comments: 421 both (unchanged 2 imports); no other source changed. Since the only proposed change is the displayed local substitution, exact net code-line difference is 0 including imports. Removing the explicit character transport or conjugate action would leave the equality supplier unpaid; packing text onto one long line is not mathematical compression. X has other native uses (e.g. 147–150), so no deletion credit even if this edge were removed. Do not submit this nonnegative candidate for native replay; the simp elaboration has not been checked. Original ev remains preferred. This is a measured gate rejection, not a proof of minimality. First obstruction: the same-context conjugated character equality must be supplied explicitly; it consumes the saved certificate expression. The residue-unit route cannot eliminate the original hk requirement: over Q_2 the distinct 2-roots 1 and -1 agree in residue, so the prime-to-residue guard is indispensable to this rigidity step. No claim that every conceivable replacement must use identical proof terms.

## Executed symbolic check, reproducible JavaScript

The free module on group words applied to y,z,r is a formal identity certificate, not a model of all number-field assumptions. The three individual residuals are nonzero before imposing the appropriate character relations; negative controls check their omission is not a free algebra cancellation. Tested 588 parameter triples (including negative floorDiff and a=0), each checking the merged, original and splitting identities; 1764 nonzero residual checks. Executed during this run. No Lean/lake executable found locally.
```js
let counts=0, controls=0;
const basis=s=>new Map([[s,1]]);
const add=(...xs)=>{const out=new Map();for(const x of xs)for(const [k,v] of x)out.set(k,(out.get(k)||0)+v);return new Map([...out].filter(([k,v])=>v!==0))};
const mul=(a,x)=>new Map([...x].map(([k,v])=>[k,a*v]).filter(([k,v])=>v!==0));
const sub=(x,y)=>add(x,mul(-1,y));
const act=(g,x)=>{let o=new Map();for(const [k,v] of x){let w=g+k.slice(0,-1),z=k.slice(-1);while(/gG|Gg|hH|Hh/.test(w))w=w.replace(/gG|Gg|hH|Hh/g,"");o=add(o,new Map([[w+z,v]]));}return o};
const y=basis("y"),z=basis("z"),r=basis("r");
const t=sub(act("g",y),y),u=sub(act("h",y),z),b=sub(act("g",r),r),F=sub(act("h",y),act("ghG",y)),D1=sub(act("g",u),u);
for(let a=0;a<12;a++)for(let f=-3;f<=3;f++)for(let fa=-3;fa<=3;fa++){
 const E=sub(mul(a*f-fa,b),F),P=sub(sub(act("g",sub(z,mul(fa,r))),sub(z,mul(fa,r))),mul(a,sub(act("g",sub(y,mul(f,r))),sub(y,mul(f,r)))));
 const D2=sub(act("h",t),mul(a,t)),D3=sub(act("ghG",t),act("h",t)),D=sub(act("ghG",t),mul(a,t));
 if(sub(sub(E,P),sub(D1,D)).size||sub(D,add(D2,D3)).size||sub(sub(E,P),sub(sub(D1,D2),D3)).size)throw Error("identity failed");
 counts++;for(const x of [D1,D2,D3]){if(!x.size)throw Error("negative control failed");controls++}
}
console.log({counts,controls}); // 588, 1764
```

Actual RUN109 46167991747 job-list receipt checked here: pick 141049757839, run 141049807770, record 141054376890, all completed/success. No new build, scanner or pruner, no source subtraction, no change to frozen endpoints or canonical spine. Current manager status 76149 vs 81138 inherited, independent human proof OPEN; no O(N) general discovery claim. HANDOFF manager/integration/editor: ev conditional human proof can use the single combined principal-unit expression and direct character action above; independent audit still applies to the original finite-prime delta. Keep T/X, hk, E and callers. RESUME HERE: obtain next manager-designated root-reachable supplier; do not repeat hE or ev absent a concrete new shorter route. No duplicate native dispatch.
