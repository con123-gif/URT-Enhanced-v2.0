/*
RUN159 independent formal audit — 30 November 2026, 14:48 GMT cycle.
AGREE with RUN158 scoped detector-to-length receiver, with the precision
below; PARTIAL for RH reconstruction. Not new Lean proof or source removal.
Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude.
Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
grh-compact/src; Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Manager board blob 817689d830e10917e9995944b3430552f0201f8f.
RUN158 math note d7a7b53ecb51869fff2b5320e3edf748cbb6e789.
Direct pinned source reads and 27 exact anchor assertions across 3 blobs:
Lib/Cyclotomic/OddSha/OddShaBound.lean 71e1148ba135da7530abe211af57ba8a0d63f195 (63–134);
Lib/General/Algebra/FittingDuality.lean 50c522f409cc0214163df1d26b77aede4aa8100a (19–35,133–155);
Lib/Cyclotomic/Kolyvagin/ComponentBound.lean 61d0f229eda03e81c8d89372f05f7444ca45b09b (362–388).
Prior RUN150 odd-character guard and RUN158 detector induction retained.

MANUSCRIPT DELTA — replace receiver explanation at actual C1 caller, not a variant.
Fix e>0, e<t, N>0 and the original E,O,l,n, character-root and Stickelberger
hypotheses. Write Z=shaOdd(l,E,O,e,n), A=4 X_e^2, Y=4 phi(N) A, R=O/(l^n).
For x in Z, hZ supplies component z_psi for EVERY psi in the same twist.
For odd psi (parity in characteristic-zero O, not the quotient), component
annihilation gives A z_psi=0. Apply hPhi to A x (membership by scalar
closure, component formation linear); this gives GLOBAL Y x=0, not just
pointwise annihilation at selected places. Retain all six Jacobi outputs,
original hZ/local conditions, and the arithmetic component supplier.
For the large-prime branch, l>y^2, y=N+t+3. Use the full finite index
I=U x Psi x Fin(v_l(X_e)+1), U=(Z/N)^units, cardinal phi(N)^2 times
(v_l(X_e)+1), as in source 127–134. For each odd psi choose gamma_psi
from the original detector; for even psi fill with arbitrary Galois
elements (identity suffices, no even-component theorem). Set
q(t,psi,i)=b(s(t),gamma_psi(i)) using the ORIGINAL s,b, same x and twist.
If all x(q(t,psi,i))=0, the defining weighted sum for each odd component
z_psi(gamma_psi(i)) vanishes. Detector gives z_psi=0 for odd psi; hPhi
gives 4 phi(N) x=0. Also l^n x=0 by R. Since l>y^2>4N>=4 phi(N), coprimality
and Bezout give x=0. No division by 2 or arbitrary nonunit. The full
character cardinal follows source sum_characters_eq at 1 (char zero);
retain the prior exact bound #I<=y^20, not an extra estimate. n=0 is
the zero quotient, no exception; e=0 and small-prime remain separate.

SHORT RECEIVER, in place of reproducing the general Smith normal form:
Evaluation ev:Z -> R^I, x -> (x(q_i))_i is O-linear (the native coefficient
equivalence from .funUnique is understood) and injective by the above.
Its image lies in the diagonal kernel of Y on R^I. For a DVR uniformizer
pi, put b=addVal_O(l^n), a=addVal_O(Y); both finite by nonzero l,Y and
char zero. The one-coordinate kernel is all R if a>=b, and otherwise
pi^(b-a)O/pi^b O, isomorphic to O/pi^a O by multiplication and domain
cancellation. Thus length of the kernel is exactly min(a,b).
Finite direct sums add lengths, yielding the sharper receiver
   length_O Z <= #I min(addVal_O(Y),addVal_O(l^n))
               <= addVal_O(Y^#I) <= addVal_O(W).
Here W=(prod_{0<j<t} Y_j)^(y^20)*classNumber E is the original uniform
witness; Y^#I divides W, so last inequality is valuation monotonicity.
This proof specializes the existing diagonal caller; it is not an
independent proof of the general matrix determinant lemma or a native
replacement. Generic receiver can use the original determinant inequality
including zero scalar/modulus (extended length/valuation). Finite INDEX
suffices for generic lemma; finite underlying sets are not required
there. At actual C1 caller finite quotients follow PadicIntegerRing and
nonzero l^n; both n=0 and empty-index cases harmless. Normalized DVR
addVal_O is NOT generally rational-prime v_l: addVal_O(l)=ramification
index. Only detector count uses v_l(X_e).

Adaptive route: initial candidate annihilator-only bound rejected by
(O/l)^d; next use arbitrary detector family rejected unless finite
and jointly injective. Odd-component evaluation gives zero on full
families, then hPhi reduces common kernel to coprime scalar torsion.
After this success, recompute at receiver: generic Smith route valid
but unnecessary to explain this diagonal specialization; exact coordinate
kernel shares same input and gives stronger bound without new premise.
Merge both prime-regime interfaces only at common K with same W, not
detector constructions. Keep all old source/graph/axioms and no cut.
Reject dividing by 2, dropping odd guard, replacing normalized addVal
with v_l, or erasing finite arithmetic reservoirs. Finite model tests
below are independent synthetic algebra regressions, not proofs of
hZ/hPhi, Chebotarev, Jacobi, arithmetic detection or kernel replay.
Missing-point controls omit ALL evaluations at a required physical
point, not necessarily one index (duplicates/fillers can recover it).

Actual native job lists queried afresh: RUN109 46167991747,
RUN119 46232195227, RUN132 46292558378, 9/9 completed/success.
No local lean/lake binary; no new CI dispatched, no new native axiom
replay, no verified dependency/source subtraction. Literal Main export
remains manager/integration work; do not duplicate. No general O(N)
proof-discovery claim.

RESUME HERE: editor integrate the diagonal receiver at OddShaBound 121–134
once, retaining original finite reservoir, hZ transport, local arithmetic,
odd-only detectors and small-prime/zero-twist suppliers; audit lane next
take the manager's exact unpaid common-K or small-prime derivation after
translator handoff. HANDOFF: editor, manager, translator.
*/

// Executed results: {"diagonalKernel":2816,"ramifiedKernel":2624,"finiteInjection":15930,"pointwiseAnnihilation":46080,"fourierRecovery":23040,"oddDetector":576,"missingPoint":504,"annihilatorOnly":28,"noncoprime":6,"valuationNormalization":345}
function certificate(){
  const C={diagonalKernel:0,ramifiedKernel:0,finiteInjection:0,pointwiseAnnihilation:0,fourierRecovery:0,oddDetector:0,missingPoint:0,annihilatorOnly:0,noncoprime:0,valuationNormalization:0};
  const ok=(b,k)=>{if(!b)throw Error(k);C[k]++};
  const gcd=(a,b)=>b?gcd(b,a%b):a;
  const v=(a,l)=>{if(a===0)return Infinity;let k=0;while(a%l===0){k++;a/=l}return k};
  const mod=(a,m)=>(a%m+m)%m;
  for(const l of [2,3,5,7])for(let r=1;r<=4;r++)for(let n=0;n<=3;n++)for(let a=0;a<=40;a++){
    const M=l**n;let k=0;for(let x=0;x<M;x++)if((a*x)%M===0)k++;
    ok(k===l**Math.min(n,v(a,l)),"diagonalKernel");
    // Additive basis of Z_l[pi]/(pi^r-l,pi^(rn)), r cyclic factors.
    // Length over the DVR is log_l cardinality since residue field F_l.
    ok(k**r===l**Math.min(r*n,r*v(a,l)) || (a===0&&k**r===l**(r*n)),"ramifiedKernel");
    if(r>1&&n>0&&a>0&&v(a,l)>0&&v(a,l)<=n)ok(r*Math.min(n,v(a,l))>v(a,l),"valuationNormalization");
  }
  // Exact arbitrary diagonal receiver over finite unramified quotient,
  // using an invertible shear to create a non-coordinate detection map.
  for(const l of [2,3,5,7])for(let n=0;n<=2;n++)for(let a=0;a<=3;a++)for(let b=0;b<=3;b++){
    const M=l**n,A=l**a,B=l**b, seen=new Set();
    for(let x=0;x<M;x++)for(let y=0;y<M;y++){
      const u=mod(x+y,M),w=y;
      if((A*u)%M||(B*w)%M)continue;
      const key=u*M+w;if(seen.has(key))throw Error("injectivity");seen.add(key);
      ok(mod(u-w,M)===x,"finiteInjection");
    }
    ok(seen.size===l**(Math.min(n,a)+Math.min(n,b)),"diagonalKernel");
  }
  const sign=(a,b)=>{let x=a&b,k=0;while(x){k^=x&1;x>>=1}return k?-1:1};
  for(const l of [3,5,7,11])for(const h of [2,4,8])for(let n=1;n<=3;n++){
    const M=l**n,A=4*l*l,Y=4*h*A,odd=Array.from({length:h},(_,i)=>i).filter(i=>sign(i,1)===-1);
    const D=2, slots=odd.length*D, step=l**Math.max(0,n-2);
    const inv=Array.from({length:M},(_,i)=>i).find(i=>mod(h*i,M)===1);
    if(inv===undefined)throw Error("inverse");
    // Odd component coefficient indexed by its own detecting point. Even
    // component 0 is a dependent linear combination, not assumed zero.
    const test=(coeff)=>{
      const z=Array.from({length:h},()=>Array(slots).fill(0));
      odd.forEach((p,j)=>{for(let d=0;d<D;d++){const k=j*D+d;z[p][k]=coeff[k];z[0][k]=mod(2*coeff[k],M)}});
      const x=Array.from({length:h},(_,t)=>Array.from({length:slots},(_,k)=>mod(inv*z.reduce((s,row,p)=>s+sign(t,p)*row[k],0),M)));
      for(let p=0;p<h;p++)for(let k=0;k<slots;k++)ok(mod(x.reduce((s,row,t)=>s+sign(t,p)*row[k],0),M)===z[p][k],"fourierRecovery");
      let zero=true;
      for(let p=0;p<h;p++)for(let d=0;d<D;d++){
        // Full index; even fillers may be any Galois points in the actual proof.
        const k=odd.includes(p)?odd.indexOf(p)*D+d:(p+d)%slots;
        for(let t=0;t<h;t++){ok(mod(Y*x[t][k],M)===0,"pointwiseAnnihilation");if(x[t][k])zero=false}
      }
      ok(zero===coeff.every(x=>x===0),"oddDetector");
      return x;
    };
    test(Array(slots).fill(0));
    for(let k=0;k<slots;k++)for(const q of [1,2,l-1]){
      const coeff=Array(slots).fill(0);coeff[k]=mod(q*step,M);const x=test(coeff);
      if(coeff[k])ok(x.every(row=>row.every((v,j)=>j===k||v===0))&&x.some(row=>row[k]!==0),"missingPoint");
    }
    test(Array.from({length:slots},(_,k)=>mod((k+1)*step,M)));
  }
  for(const l of [2,3,5,7])for(let d=2;d<=8;d++)ok(d>v(l,l),"annihilatorOnly");
  for(let n=1;n<=6;n++){const M=2**n,x=M/2;ok(x!==0&&mod(M*x,M)===0&&mod(4*x,M)===0,"noncoprime")}
  return C;
}
console.log(JSON.stringify(certificate(),null,2));
