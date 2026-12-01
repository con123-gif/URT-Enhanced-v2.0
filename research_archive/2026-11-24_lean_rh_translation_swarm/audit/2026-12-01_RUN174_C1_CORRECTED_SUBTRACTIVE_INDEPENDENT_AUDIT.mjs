/*
RUN174 — independent formal audit, 1 December 2026.
AGREE: exact RUN171 corrected human replacement, conditional on retained suppliers.
PARTIAL: independent RH reconstruction. No native change or actual canonical subtraction.

Intake mission d659bda372380d2f4ce11ced0abb469a0bff9e64; manager 7c5d92f1abb1d5f025d202ed01d8484e845db70c;
ledger 434b22303a08cc9421650619671fea274f28a9a1; canonical spine e21c3c8db51e9ef46ef717c689ca592e5404724d.
Exact candidate structure/2026-12-01_RUN171_C1_ODDSHA_CORRECTED_SUBTRACTIVE_DELTA.md
blob c7a00f302170ba85edbbdd6f049b88078de50d82, superseding a19d4cbe947a5da4a037328597b6e05e4a1231c9.
Count directly from both fetched texts: old line 53 1811 whitespace words, candidate 1718, delta -93;
full intake 13539, projected 13446 if no intervening edits. Count trims and splits on /\s+/u, including links.
This is editorial subtraction, not source reduction. Do not apply twice.

Source pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude.
Direct source reads:
New/Selmer/RibetElement.lean 188eeb68d437bfa58bcc30042d4eee66c2111e18:25–225;
Lib/Cyclotomic/OddSha/OddShaBound.lean 71e1148ba135da7530abe211af57ba8a0d63f195:19–134;
Lib/Cyclotomic/Kolyvagin/ComponentBound.lean 61d0f229eda03e81c8d89372f05f7444ca45b09b:30–100,220–241,334–452.
RUN143 kernel receipt 809c895045815505688738a3b12922a985663d66 read; no fresh graph traversal.
Both pinned directive blobs 1bcc460bf4a9049ab7897dba26b610ab463236ec and c894234c49cf82dac100631755fe71fc01127a7b,
five URT checkpoints, SWARM_PROTOCOL, root AGENTS consulted.

Combined audit, not another derivation:
1. OddShaBound:69–79 chooses X before prime, ring, root-of-unity structure, e,n. The human witness
   h_E*(product_{0<e<t}16 phi(N) X_e^2)^(y^20), y=N+t+3, meets both size and length contracts.
   Use one such choice consistently in rowBudget, ribet_columns and exists_isFitFamily; do not claim
   definitional equality to an opaque Classical.choose. X_e precedes every local choice. Empty product
   and t=0 harmless. Since phi(N)<=N<=2^N, log2 Y_e<=4+N+2y^6<=4y^6, and <=y factors give 4y^27.
2. For e=0, the corrected O-linear injection into Hom(Cl(E),O/l^n) is sound: trivial action,
   locally constant hom, all finite inertia killed by original Sha/Selmer membership, no real places.
   It is not an identification. Cyclic factors d_i have product h_E. Each coordinate kernel has
   length min(addVal_O(d_i),addVal_O(l^n)); summing gives the bound even when some factors are prime
   to l or n=0. Positive e instead uses uniform Y_e and C jointly injective evaluations, with
   length <=C min(addVal_O(Y_e),addVal_O(l^n)) <= addVal_O(X_D) by divisibility.
3. Stickelberger and parity: corrected text keeps both clauses, opposite parity in O before quotient,
   positive a, and a single w before both moduli. N=1 and l=2 are allowed in the annihilator;
   same parity trivial zero plus two diagonal deltas, opposite parity functional-equation argument.
   T_j=U_j+q T_(j-1), q=l^e psi(l), including l|N. Multiplying lower congruence by q works only
   for e>0. Negation of unit representatives gives S_j=2U_j modulo l^j; q^j=0 and geometric inverse
   give BX=w*G*S_j. j=0 is zero ring. Reuse RUN157 audited derivation, no duplicate finite floor scan.
   At nu the Artin equation S_nu(2A)z(sigma)=0, X=ABb and BX=S_nu*d give 2X^2 z(sigma)=0
   after multiplying by b*d, without any quotient cancellation. All original Jacobi, reciprocity,
   Chebotarev and component premises retained. hZ still OPEN for ALL characters/x, not merely odd ones.
   Recovery compares conjugate values; even characters cancel in difference, no division by 2 or phi(N).
4. Small-prime detector: finite index of powers forces S empty for m=0, all ideles for m=1,
   finite S for m>=2. Global class-field quotient and cyclic-order product, local residue degree AND
   ramification, class-number/discriminant inputs retained. For M=N*l^2, M>=4, d=phi(M),
   2^r<=h_K I<=(2^d M^d)^(d+1) M^(3d); log2 M<=M gives
   r+d <= d(d+1)(1+M)+3d M+d <= M^3+5M^2+2M <= M^4 <= y^20 when l<=y^2.
   Lifts from G_K and representatives of im f chosen before O,n,e; no splitting or surjectivity.
   Induction first kills l*z, then the cocycle restricts to an additive hom killed by M on G_K.
   Independent TrianglePrimes caller stays live. Reject replacing detector by annihilation.
5. Large-prime detector: l>y^2>N+e+3 ensures CRT positive a, primitive mod l, gcd(l,N)=1;
   phi(Nl)=phi(N)(l-1), so 2 phi(Nl)(a^e-1)(a^(e+1)-1) is unit. ComponentBound:220–225
   supplies fixed inertia gamma with chi'(gamma)=a^(e+1), not merely an arbitrary normalizing element.
   m=v_l(X)+1 is rational integer factorization, NOT normalized DVR addVal; all three levels
   1,nu,m stay distinct. Affine finite-image argument uses actual cocycles, not H^1, and
   finite support Nl. Keep all-place v(r,z) and J(T); when |T|<=m pad detectors, take minimal
   nonzero l-torsion multiple, reciprocity gives J(T union q). Finite reservoir before p and
   ONE derivative family. Exact source 64–69: for all S subset Q, kappa_S in Y({p} union S),
   kappa_S(gamma)=0; for q in Q minus S and every place A over q and Frobenius there,
   kappa_S(sigma) is kappa_(S union q)(tau) for some inertia tau at A.
   Bottom: if kappa_empty kills inertia at B then (chi'(gamma)-1) S_m=0.
   The existence remains OPEN; retain original congruences q=1 mod aNl^m and
   p=1 mod Nl^m product Q, place valuation <1. Descending i: base m zero;
   at i<m, T size<=i+1<=m; y=l^(i+1)kappa_S in Y; if nonzero, Sah plus fixed normalization
   selects q and same-place relation; apply i+1 to S union q to kill y(sigma), contradiction.
   Then J(T) puts l^i kappa_S in Y. At bottom use unit chi'(gamma)-1 AND B=a^(e+1)-1;
   transport whole X by ordProj*ordCompl, never one factor. X=l^(m-1)X0 in O:
   X in l^m O implies X0 in lO by domain cancellation, impossible on nonzero l-torsion.
   Full detector count phi(N)^2*m <= y^2*(y^6+1)<=y^20; even slots may be identity.
   Recover x using gcd(l^n,4phi(N))=1 by Bezout. All original hZ and derivative-family scopes remain OPEN.
6. Local rational ordRat and multiplicative valuation distinct from DVR addVal and integer v_l.
   Retain nonzero Gauss values, primitive characters, normalization ordRat(p)=1, local integral order
   and e*f degree argument, without normality. Retain actual Ribet original inputs, crystalline norm
   normalization and row Selmer cost; the short passage does not independently prove them.
   Candidate does not delete independent Gauss/Jacobi, detector, reciprocity or row-budget paths.
   No missing premise found relative to the existing conditional passage; exact candidate approved,
   not unconditional mathematical closure.

Adaptive search: reject old RUN170 equality at e=0, retain injection; check all varying orders
before merging length receiver. Reject merging small and large detectors, verify actual shared
annihilator/floor receiver and independent TrianglePrimes consumer. Reject quotient cancellation
and replacement of X by factor; use the two existing unit gates. Recompute projected cost after
all scope corrections: 1489 -> 1718, still 93 words below original; no further variant warranted.
Linear traversal evidence is not O(N) proof discovery. No rh_scan/prune/reduce/auto/frontier or
kernel replay: no local lean/lake executable; no duplicate CI. Direct baseline jobs 141049757839,
141049807770,141054376890 all completed success for run 46167991747; no claim of fresh verification.
No accepted native subtraction, original and existing receipts preserved.
Executed independent arithmetic checks below in JS code mode. These are finite formula regressions,
not tests of CFT, Stickelberger, Chebotarev, hZ, derivative existence or RH.
Results: uniformExponent 1550; smallPrimeCardinality 23217; largePrimeCardinality 1550;
CRTUnit 1204; ramifiedCoordinate 672 (closed-form arithmetic, not enumeration);
zeroTwistVariableOrder 50784; nonunitCancellationControl 20.

RESUME HERE: editor apply exact RUN171 replacement once at current ribet_columns paragraph
after checking its blob/text unchanged, and recount full canonical manuscript; maintain all OPEN
supplier labels and original evidence. Manager confirm actual editorial subtraction after readback.
No native patch; verified net native subtraction ZERO; ten-page proof outstanding.
*/
const gcd=(a,b)=>b?gcd(b,a%b):a;
const phi=n=>Array.from({length:n},(_,i)=>i).filter(i=>gcd(i,n)===1).length;
const vp=(n,p)=>{let v=0;while(n%p===0){n/=p;v++}return v};
const assert=(x,m)=>{if(!x)throw Error(m)};
let c={uniformExponent:0,smallPrimeCardinality:0,largePrimeCardinality:0,CRTUnit:0,ramifiedCoordinate:0,zeroTwistVariableOrder:0,nonunitCancellationControl:0};
for(let N=1;N<=50;N++)for(let t=0;t<=30;t++){
 let y=BigInt(N+t+3);
 assert(4n+BigInt(N)+2n*y**6n<=4n*y**6n,"Y exponent");
 assert(4n*y**6n*BigInt(Math.max(t-1,0))*y**20n<=4n*y**27n,"X exponent");c.uniformExponent++;
 for(const l of [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47])if(BigInt(l)<=y*y){
  let M=BigInt(N*l*l);assert(M>=4n&&M**3n+5n*M*M+2n*M<=M**4n&&M**4n<=y**20n,"small");c.smallPrimeCardinality++;
 }
 assert(BigInt(phi(N))**2n*(y**6n+1n)<=y**20n,"large");c.largePrimeCardinality++;
}
for(let N=1;N<=12;N++)for(let e=1;e<=8;e++)for(const l of [17,19,23,29,31,37,41,43,47,53,59,61,67])if(l>N+e+3){
 let b=1;for(;b<l;b++){let z=1,k=0;do{z=z*b%l;k++}while(z!==1);if(k===l-1)break}
 let a=1;while(a%l!==b)a+=N;
 let pow=(e)=>{let z=1;for(let i=0;i<e;i++)z=z*(a%l)%l;return z};
 assert(a>0&&(a-1)%N===0&&gcd(a,l)===1&&gcd(2*phi(N)*(l-1)*(pow(e)-1)*(pow(e+1)-1),l)===1,"CRT");c.CRTUnit++;
}
for(const l of [2,3,5])for(let ram=1;ram<=4;ram++)for(let n=0;n<=6;n++)for(let v=0;v<=7;v++){
 let b=ram*n,a=ram*v;let count=BigInt(l)**BigInt(b-Math.max(b-a,0));
 assert(count===BigInt(l)**BigInt(Math.min(a,b)),"coord");c.ramifiedCoordinate++;
}
for(const l of [2,3,5,7])for(let ram=1;ram<=4;ram++)for(let n=0;n<=5;n++)for(let d1=2;d1<=24;d1++)for(let d2=2;d2<=24;d2++){
 let v1=vp(d1,l),v2=vp(d2,l);assert(Math.min(ram*v1,ram*n)+Math.min(ram*v2,ram*n)<=ram*vp(d1*d2,l),"zero twist");c.zeroTwistVariableOrder++;
}
for(const l of [2,3,5,7])for(let m=1;m<=5;m++){
 let k=BigInt(l)**BigInt(m),x=BigInt(l)**BigInt(m-1);
 assert(BigInt(l)*x%k===0n&&x%k!==0n,"nonunit control");c.nonunitCancellationControl++;
}
console.log(JSON.stringify(c,null,2));
