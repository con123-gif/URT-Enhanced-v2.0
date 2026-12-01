# RUN179 — independent combined audit of C_N multiplicity and radial convergence
1 December 2026. ACCEPTED as a local human reconstruction under the retained adelic reduction, compactness and Haar inputs. No native patch, no whole-proof closure. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude.

Intake manager board 1f04329041521cf99e919039b0447bbca12e812d (07:12), mission d659bda372380d2f4ce11ced0abb469a0bff9e64, ledger e62829224ddec516fe7c27c54e5d9b878ddce422, spine f7049f7375e836fc9ba11bb0aac959174fa33338 (13559 whitespace words directly counted). Both pinned mission revisions 6369213f644dce0fd862090490e048b4723ba17e and 915f23bed902066111065dbdf0c5c3342d15fb52, five linked URT checkpoints, AGENTS/protocol/queue/expansion consulted. Audit peer specialists/on_acceleration/RUN169_CN_MULTIPLICITY_RADIAL_SUMMABILITY.md blob 6567c6d6e8f20f1cf3cccb7e0be18abfd93c2e84. Reuse RUN175 chart c2a58790e3669f603e9a3b7370d59b9b18534d7e, RUN177 counting and RUN178 Hermitian square f47a4ea5f82d787710d6d18bb81101348b327478, no repeated square-count audit. Prior floor route RUN146 preserved.

## Source-matched denominator
Direct compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src: Lib/Adelic/Reduction/Defs.lean efa24ee790c5ecc4189cecf94d8f9a165005adb5:73–131; MinkowskiSecond.lean cc0f8a639dfe23caf2ca91b348a09628e60f814e:18–20,25–51,135–149,195–213; MahlerForms.lean e9813ececc420c3d83b2dce1f134a2eb8020b124:15–20,28–61. Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Fix the CM field E, f>0, b=2^f, rank r>0, number of columns t, fixed ambient x, J, compact Omega, profile compact M and enlarged compact N=M union (M times the integral finite / closed unit archimedean matrix box with determinant module >=1). Put q=twoAtInfinity, D_z=diag(q^z_i). The source uses profileBasis y^-1 Y_A D_z^-1, y=xg, with a chosen Y in M at a witnessed z, not an arbitrary profile. All constants and compacts are fixed before g and z. The determinant module of x and g is 1. Let s=sum z_i<=c, A=sum(-z_i)^+, D=sum_ij(z_i-z_j)^+, H=sum_ij(z_i+z_j)^+.

Apply Minkowski first with multiplicity on ordered pairs and dyadic exponent w_ij=(z_i-z_j)^+. Its determinant is b^(2D), so the number of arrays u in the OPEN unit archimedean and integral finite box after entrywise q^-w_ij scaling is at least L_z=b^(2D)/(2 rootDiscr E)^(f r^2)>0. Finiteness follows from discreteness and the enclosing compact closed box. For z_i<=z_j, w_ij=0: integrality and the strict house bound force u_ij=0 (closed ball admits 1). Thus U=I+u^T is upper unitriangular in increasing profile order even with ties; det U=1. Its dyadic conjugate has off-diagonal entries q^(z_i-z_j)u_ji which equal q^-w_ji u_ji when nonzero, hence in the bounded box, diagonal 1; finite components integral and determinant module 1. Consequently Y'=YU is in the enlarged profile N. Inverse recovery u=(Y^-1 Y'-I)^T proves injection at this fixed Y. This verifies Defs:107–112,118–125 exactly. The denominator L_z lower bounds the enlarged basis count n_z(g) ONLY at a witnessed original profile; no assertion n_z>=L_z for all profiles or divide by n_z at empty labels.

The original fixed-x vector count is bounded by C1 b^(2tA) at the witnessed z (Defs:81,99–100). Since n_z(g)>=L_z there, its ratio n_z/L_z is >=1, so nonnegative summation over admissible profiles majorizes the point count. No measurable selection of Y or z is necessary. Each n_z is a countable sum of indicators of compact/closed profile preimages. Split by rational Gram labels, use the already audited exact chart unfolding to bound each by mu(K), where K is the compact inverse image of val(N N^-1) under the native closed matrix embedding. RUN178 bounds label counts by C2 b^H; the original vector box includes fixed x. The resulting integral is <= fixed finite C times sum_admissible b^(H+2tA-2D). This uses actual quotient cutoff and nonnegative Tonelli, not finite total quotient measure, and the separate additive lattice Haar normalization is not a probability on the unitary quotient.

## Independent radial proof
For any occurring Gram label its rational matrix is nonsingular; choose a determinant term with all nonzero entries. The fixed compact entry vanishing threshold d then gives z_j+z_sigma(j)>=d for each j. The permutation can depend on the label; the following bound is independent of the permutation. The admissible profiles have at least one such permutation. This restriction may be dropped ONLY after obtaining the radial majorant.

Since (a+b)^+ <= a^+ + b^+, use a=z_i-z_sigma(j), b=z_j+z_sigma(j). Sum i,j and use the permutation to get H-D<=r sum_j(z_j+z_sigma(j))^+. The latter sum equals 2s+sum_j (-(z_j+z_sigma(j)))^+ <=2s+r d_-, d_-=max(-d,0). For k=#negative z_j, sum the inequality (z_i-z_j)^+>=z_i-z_j over just those j, giving D>=rA+ks. Do not drop ks for negative s; even z=(-1,-1) violates D>=rA. Therefore for m=r-2t>0 and ||z||_1=2A+s,
    H+2tA-2D <= (2r-k)s+r^2 d_- -m A
                  = (2r-k+m/2)s+r^2 d_- -(m/2)||z||_1
                  <= (2r+m/2)c_+ + r^2 d_- -(m/2)||z||_1.
Last inequality holds also when s or c is negative because 0<2r-k+m/2<=2r+m/2 and s<=c. This independently checks the peer's exact constants; no floors or rounding, r>2t strict. Extend to all integer z only with this majorant. Its sum is at most b^K ((1+b^(-m/2))/(1-b^(-m/2)))^r<infinity, K=(2r+m/2)c_++r^2d_-. At r=2t=2, z=(-a,a), a>0, d=c=0 is admissible and exponent is zero, so the strict gap cannot be relaxed by this proof. At r>0,t=0, Omega=the whole singleton empty-column matrix space and the point count is exactly 1; thus finite quotient volume follows independently as in Defs:129–131. Rank zero has trivial group and singleton rational matrix space; finite Haar mass of the singleton suffices, with no strict inequality.

ACCEPT RUN169 at the existing C_N receiver only. Editor/acceleration may replace the old floor exponent once (not append); retain chart and fixed-x scope, common constants, strict box, witnessed denominator, separate C_E/C_N, cutoff and compactness, determinant threshold, strict rank and zero cases. Do not present this as a new proof of underlying Mahler or a signed Siegel–Weil interchange. The chart and counting ingredients are already audited; original primitives and other open suppliers remain. No measured net manuscript reduction here: pricing is acceleration's separate assignment, and canonical spine untouched.

## Independent finite regressions (actual execution, not Lean)
All permutations up to r=4, profiles in [-2,2], c=s or s+2. Independently test the two inequalities, then the doubled radial bound for all strict t. Enumerate all open-box integer arrays for rank 3 with profiles in [-1,1], and inject by a fixed nonidentity Y; check exact inverse recovery, ordering and conjugated bounds. This is an integer model, not adelic Haar verification. Reproduce in JS:
```js
let permCases=0,strict=0,negS=0,rank0=0,boundary=0,tri=0,badTranspose=0,badClosed=0;
function perms(a){if(!a.length)return [[]];return a.flatMap((x,i)=>perms(a.filter((_,j)=>j!==i)).map(p=>[x,...p]));}
function profiles(n,range,cb,z=[]){if(z.length===n)return cb(z);for(let x of range)profiles(n,range,cb,[...z,x]);}
const pp=x=>Math.max(x,0), sum=a=>a.reduce((s,v)=>s+v,0);
for(let r=0;r<=4;r++){const ps=perms(Array.from({length:r},(_,i)=>i));profiles(r,[-2,-1,0,1,2],z=>{
 const s=sum(z),A=sum(z.map(x=>pp(-x))),k=z.filter(x=>x<0).length,L=sum(z.map(Math.abs)),H=sum(z.flatMap(x=>z.map(y=>pp(x+y)))),D=sum(z.flatMap(x=>z.map(y=>pp(x-y))));
 if(D<r*A+k*s||L!==2*A+s)throw Error("D or radial identity");if(D<r*A)negS++;
 if(!r){rank0++;return;}
 for(let p of ps){const d=Math.min(...z.map((x,i)=>x+z[p[i]]));const Q=sum(z.map((x,i)=>pp(x+z[p[i]])));if(H-D>r*Q||Q>2*s+r*pp(-d))throw Error("paired bound");permCases++;
 for(let c of [s,s+2])for(let t=0;2*t<r;t++){const m=r-2*t,K2=(4*r+m)*pp(c)+2*r*r*pp(-d);if(2*(H+2*t*A-2*D)>K2-m*L)throw Error("radial");strict++;}
 }});
}
const mul=(a,b)=>a.map(row=>b[0].map((_,j)=>sum(row.map((v,k)=>v*b[k][j]))));
profiles(3,[-1,0,1],z=>{const order=[0,1,2].sort((i,j)=>z[i]-z[j]),Y=[[1,2,0],[0,1,1],[0,0,1]],Yi=[[1,-2,2],[0,1,-1],[0,0,1]],seen=new Set();
 const pairs=z.flatMap((x,i)=>z.flatMap((y,j)=>x>y?[[i,j]]:[]));
 function go(k,u){if(k<pairs.length){const [i,j]=pairs[k];for(let a=-(2**(z[i]-z[j])-1);a<=2**(z[i]-z[j])-1;a++){u[i][j]=a;go(k+1,u);}u[i][j]=0;return;}
 const U=z.map((_,i)=>z.map((_,j)=>Number(i===j)+u[j][i]));const V=mul(Y,U),back=mul(Yi,V);const key=JSON.stringify(V);if(seen.has(key))throw Error("collision");seen.add(key);
 for(let i=0;i<3;i++)for(let j=0;j<3;j++){if(back[i][j]!==U[i][j]||(i>j&&U[order[i]][order[j]]!==0)||Math.abs(U[i][j]*2**(z[i]-z[j]))>1)throw Error("triangular");
 if(Math.abs((Number(i===j)+u[i][j])*2**(z[i]-z[j]))>1)badTranspose++;
 }tri++;
 }go(0,z.map(()=>[0,0,0]));});
for(let a=1;a<=30;a++){const z=[-a,a],H=sum(z.flatMap(x=>z.map(y=>pp(x+y)))),D=sum(z.flatMap(x=>z.map(y=>pp(x-y))));if(H+2*a-2*D!==0)throw Error("boundary");boundary++;}
for(let a=-2;a<=2;a++){if(Math.abs(1)<=1&&a-a===0)badClosed++;}
if(!negS||!badTranspose||!badClosed)throw Error("negative controls");
console.log({permCases,strict,negS,rank0,boundary,tri,badTranspose,badClosed});
```
Executed output: {"permCases":15805,"strict":63110,"negS":293,"rank0":1,"boundary":30,"tri":783,"badTranspose":1476,"badClosed":5}. Wrong transpose failures count entries, not whole arrays; closed-boundary witness repeated for five equal profiles. The 293 failures are of dropping ks, not of the valid bound.

Adaptive path: after reading the live board, reused shared square count and fixed chart; blocked direct summing without multiplicity, merged Minkowski at witnessed profile, rejected closed ball and untransposed basis. After denominator acceptance, recomputed remaining scalar gap, compared old floor route with radial route, retained the negative-s term and strict stability by counterexamples, and merged the t=0 volume receiver. No general proof-search complexity claim. Historical RUN109 jobs 141049757839, 141049807770, 141054376890 directly re-read completed success. No new native Lean, rh_scan/prune/reduce/auto/frontier, CI dispatch or dependency retirement; original baseline untouched. Verified net native reduction ZERO per board; A1–C3 OPEN, D/E conditional, ten-page proof incomplete.

RESUME HERE: acceleration/editor check the actual priced C_N in-place patch against this accepted scope and integrate only once; manager choose next unpaid positivity receiver after that. Do not reopen RUN177–179 absent a specific discrepancy. HANDOFF manager/editor/acceleration.
