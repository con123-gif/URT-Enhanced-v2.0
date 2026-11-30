# RUN145 — A1 diagonal tensor intertwiner at the original projector
30 November 2026, 05:17 GMT cycle. Source-matched human derivation, not new Lean overlay or native replay. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude.

## Exact live scope
Manager board 809edd0c1fa20f4426e7d9934766a050263e61b0 (05:12) assigns ClassMeans.lean 57–71 and ElementaryDivisors.lean 153–166, 186–208. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; source blobs ClassMeans b0cc77bf52f463d3c62d755b43030f964d32f8cf, ElementaryDivisors 1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307, TwistingData fd376cc6956e23a5cc117093e5f4083238cbc144 (53–66). Reuse RUN142 class mean scaling and RUN144 transport; the remaining distinct supplier is exists_invariant_diagonal_form and its tensorization, not the coefficient filtration or a new native class-mean search.

## 1. One combinatorial identity, all degrees
For finite variable set S, prime p nonunit in characteristic-zero valuation domain O, f natural, put C=p^(|S|f). For a multi-index alpha of degree d write M_alpha=d!/prod alpha_i!. Define q_alpha=C/M_alpha in Frac(O) if d<p^f, and 0 otherwise. These lie in O: every integer coprime to p is a unit by Bezout in the local ring; Legendre's floor formula gives v_p(M_alpha)=sum_{j>=1}(floor(d/p^j)-sum_i floor(alpha_i/p^j)). Each summand is nonnegative and <= |S|-1 for S nonempty; all j>=f vanish. In particular v_p(M_alpha)<=|S|f. Empty S has only the degree-zero monomial; f=0 admits only d=0. No division by a nonunit in O is being assumed.

Let A be any matrix over O, c_{alpha,beta}(A)=[x^alpha] prod_j(sum_i A_ij x_i)^beta_j. If degrees differ, both coefficients in the transposed identity vanish. Otherwise the multinomial expansion over nonnegative integer tables m with row sums alpha and column sums beta gives
    M_beta c_{alpha,beta}(A)
       = sum_m d!/prod_ij m_ij! prod_ij A_ij^(m_ij)
       = M_alpha c_{beta,alpha}(A^T).
The second equality is table transposition. For equal degree below the cutoff, multiply by C/(M_alpha M_beta) in Frac(O), then use injectivity O→Frac(O); above the cutoff both q's are zero. Therefore
    c_{alpha,beta}(A) q_alpha = q_beta c_{beta,alpha}(A^T).
This proves both original clauses of exists_invariant_diagonal_form (including the all-A, all-alpha,beta clause). No invertibility of A, positivity, or unit q_alpha is required. RUN142 already uses this scaling with |S|=k², retaining separate orbit span and trace premises.

## 2. Exact same b, b' and transpose at exists_projector
Keep N nonzero, 2ell=N, T, p nonunit, h:N*n*k*(ell+2)+n+k<P^ell, a+1=r, and all the original ring, weight and divisibility premises. Write f=o0*N, P=p^o0. Then n<P^ell<=P^N=p^f. For the class means the actual D=N*n*k*(ell+2)*P^ell satisfies D+k<P^(2ell)=p^f: multiply h by P^ell and use (n+k)P^ell>=k. The same residue size P^N gives both required strict mean bounds. The symmetric-power scaling uses S=Fin k, C0=p^(kf); the generic-matrix means use S=Fin k × Fin k, C1=p^(k²f). Do not interchange these.

For every letter s and every gamma in GL_k(W), L_s=letterMatrix(s,gamma). In even orientation L_s=iota_s(gamma); in odd orientation L_s=iota_s(gamma^(-T)). In BOTH cases letterMatrix(s,gamma^T)=L_s^T: the odd case is iota_s(gamma^-1). Applying the coefficient identity to each L_s and multiplying yields, for the SAME tensor indices alpha,beta and b(alpha)=prod_s q_(alpha_s),
    b(beta) rho(gamma^T)_{beta,alpha}
       = b(alpha) rho(gamma)_{alpha,beta}.
Equivalently rho(gamma)^T diag(b)=diag(b) rho(gamma^T). No inverse of diag(b) is used. The witness b'(alpha) in 161–162 can be the product of multinomials M_(alpha_s), since b(alpha)b'(alpha)=C0^N and b(alpha) is nonzero; the original chosen witness has exactly that product by cancellation in the domain.

Now the actual pairing row (b*y)^T rho(u^-1) equals (rho((u^-1)^T)y)^T diag(b). This is exactly the transported vector of 204–206, with the SAME u from the class-mean span. Coordinatewise multiplication by b preserves membership in the ideal (w^c); retain hy and its native transpose/Levi membership, coefficient divisibility, and index shift s+ell. Do not replace it by unrestricted conjugation. At the full mean Z(kappa True)=C1^N I (RUN141–142 and native 188–196), the normalized pairing is therefore
    y^T diag(b) Z(kappa True) diag(b') F
        = C1^N C0^N y^T F
        = p^((k+k²)*(o0*N)*N) y^T F.
The same two diagonal products pay the exact scaling in the original projector statement. No arbitrary division, no identification of different witness vectors, and no weakening of the original threshold is needed.

Editor intake (substitute at A1 projector seam, not another appendix): the coefficient of x^alpha in A·x^beta, multiplied by multinomial(beta), is a sum of d!-weighted contingency tables. Transposing the table gives the same expression for A^T with alpha,beta swapped. With integral q_alpha=p^(kf)/multinomial(alpha) for n<p^f, tensorize over the N letters to obtain rho(gamma)^T diag(b)=diag(b)rho(gamma^T), since the inverse-transpose letter also commutes with transposition. The complementary diagonal b' gives bb'=p^(kfN), the full mean p^(k²fN)I, hence the actual p^((k+k²)fN) normalization. Use the intertwiner to move the actual transpose-conjugated y in the ideal test; no inversion of b. Retain RUN141–144 mean, coefficient and transport premises, all HeckeSizes, degree/residue bounds and original threshold. Independent audit requested; do not label the whole A1 gap closed.

## Executed exact finite regression (JavaScript)
The coefficient checks cross-multiply over integers (not floating approximations, not assuming C is divisible by the entire multinomial in Z). The valuation checks cover integrality in the p-local ring; the tensor checks explicitly use the odd inverse transpose. Reproduce:
```js
function run(){
const fact=n=>{let f=1n;for(let i=2;i<=n;i++)f*=BigInt(i);return f};
function* words(k,d){if(k===1){yield [d];return;}for(let i=0;i<=d;i++)for(const a of words(k-1,d-i))yield [i,...a]}
const multi=a=>fact(a.reduce((s,x)=>s+x,0))/a.reduce((s,x)=>s*fact(x),1n);
const vp=(m,p)=>{let v=0;while(m%BigInt(p)===0n){m/=BigInt(p);v++;}return v};
const tr=A=>A.map((r,i)=>r.map((_,j)=>A[j][i]));
function coeff(A,a,b){let k=a.length,z=Array(k).fill(0),M=new Map([[z.join(","),1n]]);
 for(let j=0;j<k;j++)for(let t=0;t<b[j];t++){let Q=new Map();for(const [s,v] of M){const u=s.split(",").map(Number);for(let i=0;i<k;i++){let w=u.slice();w[i]++;let key=w.join(",");Q.set(key,(Q.get(key)||0n)+v*BigInt(A[i][j]));}}M=Q;}
 return M.get(a.join(","))||0n;
}
let integral=0, coefficient=0, wrongOrientation=0, unitWeight=0,tensor=0, scale=0, degreeRejected=0, parity=0;
for(const p of [2,3,5])for(let k=1;k<=4;k++)for(let f=0;f<=3;f++)for(let d=0;d<=8;d++)for(const a of words(k,d)){if(d<p**f){if(vp(multi(a),p)>k*f)throw Error("valuation");integral++;}else if(vp(multi(a),p)>k*f)degreeRejected++;}
for(const k of [2,3])for(let d=0;d<=4;d++)for(let t=0;t<12;t++){const A=Array.from({length:k},(_,i)=>Array.from({length:k},(_,j)=>t===0?0:((t+2*i+3*j+i*j*t)%7)-3));const At=tr(A),I=[...words(k,d)];for(const a of I)for(const b of I){let x=coeff(A,a,b),y=coeff(At,b,a),ma=multi(a),mb=multi(b);if(x*mb!==y*ma)throw Error("coef");coefficient++;if(x*mb!==coeff(A,b,a)*ma)wrongOrientation++;if(x!==y)unitWeight++;}}
for(let d=0;d<=5;d++)for(let t=-2;t<=2;t++)for(let u=-2;u<=2;u++){const g=[[1,t],[u,1+t*u]],inv=[[1+t*u,-t],[-u,1]],M=[g,tr(inv)],Mt=[tr(g),inv],I=[...words(2,d)],J=I.flatMap(a=>I.map(b=>[a,b])),C=2n**12n;for(const a of J){let ma=multi(a[0])*multi(a[1]);if((C*C/1n)*ma===0n)throw Error("scale");let va=vp(ma,2);if(va>24)throw Error("scale valuation");scale++;for(const b of J){let mb=multi(b[0])*multi(b[1]),x=coeff(M[0],a[0],b[0])*coeff(M[1],a[1],b[1]),y=coeff(Mt[0],b[0],a[0])*coeff(Mt[1],b[1],a[1]);if(x*mb!==y*ma)throw Error("tensor");tensor++;let z=coeff(Mt[0],b[0],a[0])*coeff(tr(g),b[1],a[1]);if(x*mb!==z*ma)parity++;}}}
return {integral,coefficient,wrongOrientation,unitWeight,tensor,scale,degreeRejected,parity};
}
console.log(run())
```
Actual output: integral=3604, coefficient=5112, tensor=56875, scale=2275 (tensor-product valuation assertions only, not a separate full projector scaling check); negative controls wrongOrientation=3710, unitWeight=2133 (unweighted coefficients), degreeRejected=1202, parity=40524 (incorrect odd transpose). These are finite model checks, not formal replay.

## Adaptive route and receipts
Read current mission d659bda372380d2f4ce11ced0abb469a0bff9e64, pinned sprint 6369213f and lightning 915f23be, board 809edd0c, spine 8650146a, ledger 057b5c3e, protocol/handoff, AGENTS, five URT checkpoints (relevant sections), RUN142 and RUN144. Route choices: direct unweighted transpose fails (negative controls); inverting diagonal rejected because b need not be a unit; reuse RUN142 multinomial scaling, transpose coefficient tables, tensorize only after checking both parity orientations, then propagate the same b and complement into actual pairing row and scalar. Remaining local intertwiner obligation now human-derived; independent audit and remaining cone/root suppliers outstanding. RUN149 audit relaxed filtration threshold is noted, original stronger threshold retained; do not repeat that audit. Fresh actual job lists RUN109 46167991747 and RUN132 46292558378 show pick/run/record completed success (6 total). No new Lean compilation or engine execution, no graph retirement, no native source reduction or general O(N) claim. No shared manuscript edits or duplicate CI.

RESUME HERE: after manager/editor review, trace the still-open cone-shift supplier T.root_lemma at the actual exists_depth_factorization caller (ElementaryDivisors.lean 119–137), retaining its exact Gauss filtration, finite minimal valuation choice and threshold; reuse existing cone estimates rather than reopen class means or projector. HANDOFF editor/manager/audit: replace the diagonal-intertwiner sentence in A1 with the table-transposition and actual pairing normalization above; independently audit orientation, degree and nonunit guards. Full human RH remains OPEN.
