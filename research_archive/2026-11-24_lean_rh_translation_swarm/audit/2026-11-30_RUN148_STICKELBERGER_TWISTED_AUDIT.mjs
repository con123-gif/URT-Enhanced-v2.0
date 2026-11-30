/*
# RUN148 independent audit: bounded Stickelberger supplier (C1)

30 November 2026. Manager 03:12 assignment. Scoped human audit AGREE; no native replacement or dependency retirement. Original compact pin 72fead102f663d5c7a407964a13dc0cf9d977207; Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpöge, Sernau, Anthropic collaborators and Claude. Candidate math/2026-11-30_RUN147_C1_BOUNDED_STICKELBERGER_DETERMINANT.md blob 234c1cbf267d6b315d560d1a2d3a64dfb8b3c087; original Lib/Cyclotomic/Voronoi/StickelbergerInteger.lean blob 8745d5ed91856758a39027c95fbc0b97087005be; actual caller OddShaBound.lean 63–79 blob 71e1148ba135da7530abe211af57ba8a0d63f195.

## Manuscript-ready audit delta
AGREE with (10), (14), (17), (18), and size, with the following explicit scope. At e>=1, Mathlib DirichletContinuation.lean line 60 (blob 0d4d390c33b8c9fe14f4b832459bde9a77f5e87e) delegates to ZMod.LFunction; ZMod.lean 85–86 (blob 8eeb86f4cfdfe6393de2622628bbdffc41318d73) gives N^(-s) times the Hurwitz sum. HurwitzZetaValues.lean 189–191 (blob 2a5b0dc97fc2f8be498adb1358e424e0cfc58b6e) gives -B_(e+1)(x)/(e+1) for x in [0,1]. Thus L(chi,-e)= -N^e/(e+1) sum chi(a) B_(e+1)(a/N); b=D*N^e B_(e+1); eigenvalue lambda=-2D(e+1)L+(-1)^e+chi(-1), no inverse character because T_(s,t)=g(t/s). The opposite orientation would replace chi by chi^-1. Trivial-zero equivalence source 38–49 uses ZeroSymmetry.lean (blob d4e2973ef7840d3bad35c09f1f97bc9b01e9653a): reduce to primitive conductor, Euler factors at Re(s) !=0 are nonzero by unit modulus, and the gamma-factor zero convention exactly matches parity. At s=-e the reflected point 1+e>1, so no RH input. Even-parity correction is 2(-1)^e; opposite parity is the only branch used for the congruence. Fourier inversion over complex characters separates vectors: sum_chi chi(t a^-1)=|G| delta_(t,a); division by |G| only over C, never over arbitrary O.

Bernoulli integrality can be paid independently: B_0=1 and (n+1) B_n=-sum_(k<n) binom(n+1,k) B_k. Inductively (k+1)! B_k integral; multiplying recurrence by n! proves (n+1)! B_n integral. Every coefficient of (n+1)! N^n B_n(T/N) is then integer since (k+1)! divides (n+1)! and substitution leaves nonnegative N powers. Source 19–25 proves the same lift. Retain N>=1, e>=1.

For f=Nm, the residue permutation a->ca-q_a f preserves chi because c=1 mod N and gcd(c,f)=1. Expanding the remainder gives P=c^(e+1)P-(e+1)c^e f V modulo f², hence the minus sign in (14). Taylor plus finite differences yields fS=D P modulo f². Combining gives f² divides f[(c^(e+1)-1)S-D(e+1)c^e V]; cancellation uses only f nonzero in a char-zero domain, not invertibility. Obtain w=uD(e+1)c^e using X=2uS from adjugate and chi(1)=1. The integer X is chosen before all primes, coefficient domains, characters, c and m; u and w are independent of m. No extension of the complex Fourier inversion to O is required. At N=1 both delta corrections can occur at the same residue; count both; c=0 is permitted only with m=1 (coprimality), so no exception. The separate e=0 branch of OddShaBound remains untouched.

Size: |g|<34M+2<=64M; M>=1. q=N+e+3>=5 gives M<=q^(3e+6), both c choices <=q², det bound phi(N)!(64M)^phi(N). Hence X<=q^((3e+10)q+8e+4)<=q^(q^4)<=2^(q^5)<=2^(q^6), using e<=q-4. Preserve cited Bernoulli Fourier-series bound source 103–108; this audit does not independently rederive that analytic theorem.

Adaptive local branch record: check normalization first (passed, so no correction); propagate to parity and adjugate (complex-only Fourier and arbitrary-O adjugate separate); test twisted rather than repeat principal tests; backtrack from wrong sign and absent correction (counterexamples below). Merge the same f, chi and c contexts in Taylor/Voronoi cancellation; do not merge coefficient rings or m-specific witnesses. No new variant or source subtraction.

Actual verification: exact BigInt rational and Gaussian-integer assertions below, executed in JavaScript tool runtime. All tested characters (including nonreal order four and imprimitive) on N=1,3,4,5,8,10,12, e=1..5. This is a finite regression, not proof of general analytic facts or Lean replay. Actual job receipts for 46167991747 and 46292558378 each three completed success jobs (fetched this run); no new job. No benchmark for general URT proof discovery.
Observed counts: {"matrix":35,"characterEigen":105,"parity":105,"adjugateDivisibility":53,"twistedVoronoi":1618,"taylor":1618,"fullClause":1618,"nonrealFullClause":232,"modOneCZero":3,"wrongSignRejected":667,"missingParityCorrectionRejected":52,"wrongNormalizationRejected":53}.

RESUME HERE: editor may intake RUN147 at C1/OddShaBound with the explicit normalization, integrality, complex-only Fourier inversion and f cancellation above. Keep original native proof and open broader odd-Sha supplier; no dispatch absent positive-net manager-approved patch.
Verdict: AGREE scoped human derivation; PARTIAL full independent RH reconstruction.

*/
function verify(){
  const gcd=(a,b)=>b===0n?(a<0n?-a:a):gcd(b,a%b);
  const F=(n,d=1n)=>{if(d<0n){n=-n;d=-d}const g=gcd(n,d);return [n/g,d/g]};
  const fa=(x,y)=>F(x[0]*y[1]+y[0]*x[1],x[1]*y[1]);
  const fm=(x,y)=>F(x[0]*y[0],x[1]*y[1]);
  const fact=n=>{let z=1n;for(let k=2;k<=n;k++)z*=BigInt(k);return z};
  const bin=(n,k)=>fact(n)/(fact(k)*fact(n-k));
  const B=[[1n,1n]];
  for(let n=1;n<=8;n++){let s=F(0n);for(let k=0;k<n;k++)s=fa(s,fm(F(bin(n+1,k)),B[k]));B.push(F(-s[0],s[1]*BigInt(n+1)))}
  const gp=(a=0n,b=0n)=>[a,b],add=(x,y)=>gp(x[0]+y[0],x[1]+y[1]),mul=(x,y)=>gp(x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]),sc=(x,n)=>gp(x[0]*n,x[1]*n),eq=(x,y)=>x[0]===y[0]&&x[1]===y[1],divs=(x,n)=>x[0]%n===0n&&x[1]%n===0n;
  const roots=[gp(1n),gp(0n,1n),gp(-1n),gp(0n,-1n)];
  const det=A=>A.length===0?1n:A[0].reduce((v,a,i)=>v+BigInt(i%2?-1:1)*a*det(A.slice(1).map(row=>row.filter((_,j)=>j!==i))),0n);
  const out={matrix:0,characterEigen:0,parity:0,adjugateDivisibility:0,twistedVoronoi:0,taylor:0,fullClause:0,nonrealFullClause:0,modOneCZero:0,wrongSignRejected:0,missingParityCorrectionRejected:0,wrongNormalizationRejected:0};
  const ck=(b,label)=>{if(!b)throw Error(label);out[label]++};
  for(const N of [1,3,4,5,8,10,12]) {
    const NN=BigInt(N),units=Array.from({length:N},(_,i)=>i).filter(i=>gcd(BigInt(i),NN)===1n),one=1%N,minus=(N-1)%N;
    const chars=[];function enumerate(v){if(v.length===units.length){let map=new Map(units.map((u,i)=>[u,v[i]]));if(map.get(one)===0&&units.every(a=>units.every(b=>(map.get(a)+map.get(b))%4===map.get(a*b%N))))chars.push(a=>roots[map.get((a%N+N)%N)]??gp());return}for(let i=0;i<4;i++)enumerate([...v,i])}enumerate([]);
    if(chars.length!==units.length)throw Error("Fourier coverage");
    for(let e=1;e<=5;e++){
      const E=BigInt(e),n=e+2,D=fact(e+3)*BigInt(e+2)*NN,A=fact(n+1)*NN**BigInt(n),M=D*NN**E*fact(e+1);
      const coeff=Array.from({length:n+1},(_,j)=>{const r=fm(F(A*bin(n,j),NN**BigInt(j)),B[n-j]);if(r[1]!==1n)throw Error("integrality");return r[0]});
      const evalp=t=>coeff.reduce((s,a,j)=>s+a*t**BigInt(j),0n),b=t=>coeff.slice(1).reduce((s,a,j)=>s+BigInt(j+1)*a*t**BigInt(j),0n);
      const parity=e%2?-1n:1n;
      const g=t=>2n*b(BigInt(t))+(t===one?parity:0n)+(t===minus?1n:0n);
      const T=units.map(s=>units.map(t=>g(t*units.find(u=>u*s%N===one)%N)));
      const determinant=det(T),abs=determinant<0n?-determinant:determinant,Q=c=>(c**E-1n)*(c**(E+1n)-1n),X=Q(NN+1n)*Q(2n*NN+1n)*abs;
      ck(determinant!==0n&&X>0n&&T.flat().every(t=>t<=64n*M&&t>=-64n*M),"matrix");
      for(const chi of chars){
        const sum=(len,fn)=>Array.from({length:len},(_,i)=>fn(i)).reduce(add,gp());
        const lam=sum(N,t=>sc(chi(t),g(t))),S=sum(N,t=>sc(chi(t),b(BigInt(t))));
        ck(units.every((s,i)=>eq(T[i].reduce((z,v,j)=>add(z,sc(chi(units[j]),v)),gp()),mul(lam,chi(s)))),"characterEigen");
        // Independently evaluate B_{e+1}(t/N) from Bernoulli numbers, with common scale D*N^e.
        const scaled=t=>{let z=F(0n);for(let j=0;j<=e+1;j++)z=fa(z,fm(B[e+1-j],F(bin(e+1,j)*BigInt(t)**BigInt(j),NN**BigInt(j))));return fm(z,F(D*NN**E))};
        let U=gp();for(let t=0;t<N;t++){const z=scaled(t);if(z[1]!==1n)throw Error("B denominator");U=add(U,sc(chi(t),z[0]))}
        const correction=add(gp(parity),chi(minus));
        ck(eq(lam,add(sc(U,2n),correction))&&!eq(lam,gp()),"parity");
        const good=eq(chi(minus),gp(-parity));
        if(!good){if(eq(sc(U,2n),gp()))out.missingParityCorrectionRejected++;else throw Error("trivial zero model");continue}
        if(!eq(add(sc(U,2n*BigInt(e+1)),correction),lam))out.wrongNormalizationRejected++;
        const norm=lam[0]**2n+lam[1]**2n,quot=gp(X*lam[0],-X*lam[1]);
        ck(divs(quot,norm),"adjugateDivisibility");const u=gp(quot[0]/norm,quot[1]/norm);
        const cs=[1,1+N,1+2*N,1+3*N];if(N===1)cs.push(0);
        for(const c of cs)for(let m=1;m<=9;m++){
          if(gcd(BigInt(c),BigInt(m))!==1n)continue;
          const C=BigInt(c),f=NN*BigInt(m),q=C**(E+1n)-1n;
          const P=sum(Number(f),t=>sc(chi(t),BigInt(t)**(E+1n))),V=sum(Number(f),t=>sc(chi(t),(C*BigInt(t)/f)*BigInt(t)**E));
          const term=sc(V,(E+1n)*C**E*f),left=sc(P,q);
          ck(divs(add(left,sc(term,-1n)),f*f),"twistedVoronoi");
          if(!divs(add(left,term),f*f))out.wrongSignRejected++;
          const shift=sum(N,t=>sc(chi(t),evalp(BigInt(t)+f)-evalp(BigInt(t))));
          ck(eq(shift,sc(P,D))&&divs(add(sc(S,f),sc(P,-D)),f*f),"taylor");
          const w=sc(u,D*C**E*(E+1n));
          ck(divs(add(gp(q*X),sc(mul(w,V),-2n)),BigInt(m)),"fullClause");
          if(units.some(t=>chi(t)[1]!==0n))out.nonrealFullClause++;
          if(N===1&&c===0)out.modOneCZero++;
        }
      }
    }
  }
  if(out.wrongSignRejected===0||out.wrongNormalizationRejected===0||out.nonrealFullClause===0||out.modOneCZero===0)throw Error("negative control coverage");
  return out;
}
console.log(JSON.stringify(verify()));
