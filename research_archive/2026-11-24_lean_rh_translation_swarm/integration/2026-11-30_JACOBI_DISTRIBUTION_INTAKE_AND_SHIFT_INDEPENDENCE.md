# Jacobi distribution integration gate and independent shift obstruction — 30 November 2026

**NO CANDIDATE for native subtraction.** A new exact interface counterexample rules out deriving the principal-unit shift from the other five exported clauses alone, even with all original uniform congruence and coprimality guards. This is not a counterexample to the original Gauss-sum theorem or its canonical construction. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude.

## Current assignment and evidence

Manager 06:12 board e54dd29347470d784801c5351a6b9587203826bf assigns integration original-statement and net-line gate on GaussSums 96–138. Mission d659bda372380d2f4ce11ced0abb469a0bff9e64, spine d4f50b658ece981798dafcab6991909968f59f9b (7347 whitespace-delimited words at direct read; 7297 was editor intake before manager metadata), ledger 401c90e4052efb09b3c387290c0e2e06bbdb0e85. Five mandatory URT checkpoints read. Reuse prior odd-Sha integration note 39dd3aac82f48cea073f7ba591a229ca1b4bfb36 and peer RUN148 9317848520b0473ad8a0fe2b19ed658a46971663, RUN120 629e288766c9a91e32d216103c2bed176649bd4e and RUN150 06de113a06c9fb7171bcb2defc434087d7b298ca. No isolated competing variant.

Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src; Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Direct reads:
- Lib/Cyclotomic/Stickelberger/GaussSums.lean b242e0965fdabcf6a8dcc3da33511507bf8bd4bf: 96–101 uniform six-clause theorem, 127–132 shift proof, 133–138 distribution.
- Lib/Cyclotomic/Kolyvagin/ComponentBound.lean 61d0f229eda03e81c8d89372f05f7444ca45b09b: 64–71 derivative theorem and family selection, 89 destructures D T V Q _ W, 114–120 consumes D, 163–171 consumes W at enlarged torsion level, 372–378 annihilator consumes local equivariance/unit/order.
- Lib/ClassField/Places/LocalBasics.lean e84c602a3a319450901d7d889b00089477f85579: 16–19 principal units mean residue one.

Actual job lists read anew: RUN109 46167991747 (141049757839,141049807770,141054376890), RUN119 46232195227 (141250255511,141250339798,141255322929), RUN132 46292558378 (141439225567,141439291679,141446926342) all nine completed/success. No native invocation or new compute registration. Accepted baselines untouched.

## Exact mathematical obstruction at the shared interface

Use multiplicative notation for the native additive group of nonzero algebraic numbers. Let J be any full family furnished by exists_jacobi_family, for fixed p,c,B. In Q/Z write ord(x) for its finite additive order (ord(0)=1). Fix an odd prime q dividing p-1 and define the rational torsion factor

    eta(x) = -1 if q divides ord(x), +1 otherwise;
    J'(x) = eta(x) J(x).

This is ONE globally defined function, not a different family for each M. For EVERY M>0 dividing p-1, Mx=0 and a representing a cyclotomic unit modulo M, multiplication by a preserves ord(x) (because ord(x)|M and gcd(a,M)=1). Since eta is rational, Galois fixes it. Thus J' has exactly the required equivariance.

At every finite place eta has valuation one (eta^2=1); its additive order valuation is zero. Hence both off-p unit and exact floorDiff order clauses are unchanged. For every complex embedding its absolute value is one, so the all-embedding norm clause is unchanged. For every r|M with gcd(c,r)=1, the distribution quotient for J' differs from the original quotient by

    (product_(b mod r) eta(x+b/r)) / eta(rx) in {+1,-1}.

This is torsion. Multiplying a torsion element by this factor gives torsion. Thus the entire FIRST FIVE clauses of the uniform native theorem hold for J', with no change in p,c,B or quantifier order.

Now choose a native-admissible numerical context: p=43, q=7, c=2, base level N*l^n=3 (N=1,l=3,n=1), P={7}, M=21. Here 7=1 mod 6 and 43=1 mod 21, exactly the congruences in ComponentBound 64–65, and gcd(2,7)=1. Let x=1/3 and b=1/7 in Q/Z, choose A above 7. Then Mx=0, M(x+b)=0, qb=0, and q|p-1. We have ord(x)=3, ord(x+b)=21. The full J gives J(x+b)/J(x) congruent to 1 at A. In contrast,

    J'(x+b)/J'(x) = -J(x+b)/J(x) = -1 mod A != 1

because the residue characteristic is 7. Therefore the principal-unit shift W cannot be deduced just from the other five outputs, even in the enlarged torsion context relevant to the detector. In particular a shortcut that silently infers W from torsion distribution and equivariance is invalid. This does not prove that every possible derivative-cocycle construction needs W or that a canonical normalization cannot recover it; a proof using further properties of the actual J or cancellation of torsion in the caller may still exist. The counterexample is to the weakened interface implication, not to RH or the theorem.

## Adaptive integration decision

1. Intake RUN148's distribution proof: at B, floor identity pays zero order; equivariance and permutation pay all other p-places; off-p units pay remaining places; all complex embeddings and Kronecker pay torsion. Peer provides no literal positive-net replacement. Existing core is five nonblank lines 134–138, six with intro. Accept no new native candidate.
2. Recompute shared obligation frontier: local three-clause annihilator is distinct from detector. Distribution and W remain in detector; norm is discarded as exported field but retained internally by Kronecker. Test possible W inference after merging shared five-clause state; exact sign-twist counterexample above rejects it. Retain original six-clause interface and original construction. No reason to reopen the already rejected peer routes.
3. Source census independently executed: 43 nonblank code lines 96–138, six in shift 127–132, six in distribution 133–138 (five core). No replacement text exists to measure, so NO CANDIDATE, not a zero-length replacement or global minimality claim. No new graph scan/prune executed and no dependency retired; native original/alternate 76149/81138 inherited counts. No general O(N) proof-discovery assertion.

## Actual checks

Executed exact JavaScript on directly fetched compact sources. 30 assertions passed: three exact blob checks, 18 one-based anchors (GaussSums 96,97,98,99,100,101,127,132,134,137; ComponentBound 64,71,89,114,170,372,375; LocalBasics 18), four line counts, five numeric guard/order/residue checks. Additionally 903 equivariance sign checks and 315 torsion-sign distribution checks, across all M|42, residues j mod M, units u mod M and r|M coprime to 2. These checks corroborate the sign factor and source interface, not a native proof or the universal theorem by testing.

Reproduce finite part (plain JS):
```js
function gcd(a,b){return b?gcd(b,a%b):a}
const ord=(j,m)=>m/gcd((j%m+m)%m,m);
const sign=(j,m)=>ord(j,m)%7===0?-1:1;
let unitCases=0,distCases=0;
for(let m=1;m<=42;m++)if(42%m===0){
  for(let j=0;j<m;j++){
    for(let u=0;u<m;u++)if(gcd(u,m)===1){
      if(sign(j,m)!==sign(u*j,m))throw Error("equivariance");
      unitCases++;
    }
    for(let r=1;r<=m;r++)if(m%r===0&&gcd(2,r)===1){
      let z=sign(r*j,m);
      for(let b=0;b<r;b++)z*=sign(j+b*m/r,m);
      if(z*z!==1)throw Error("torsion");
      distCases++;
    }
  }
}
if(!(43%21===1&&7%6===1&&42%7===0&&gcd(2,7)===1))throw Error("guards");
if(![2,3,5].every(q=>43%q!==0))throw Error("p prime");
if(!(ord(7,21)===3&&ord(10,21)===21&&ord(3,21)===7))throw Error("orders");
if(sign(10,21)*sign(7,21)!==-1)throw Error("shift");
if(((-1%7)+7)%7!==6)throw Error("residue");
console.log({unitCases,distCases});
```

Post-deadline status: conditional canonical draft exists, A1–C3 OPEN, D/E conditional, original Main replay and independent human assembly OPEN. No verified net source reduction, no ten-page independent proof. Preserve prior evidence and current editor/manager assignment.

**RESUME HERE:** manager/integration close the proposed Jacobi interface subtraction search (NO CANDIDATE); next cycle take the next distinct board-assigned root-reachable supplier. Do not launch a build for RUN148 or delete W; only reconsider on an actual positive-net original-statement patch with a valid local normalization or caller-level proof of the required congruence.
