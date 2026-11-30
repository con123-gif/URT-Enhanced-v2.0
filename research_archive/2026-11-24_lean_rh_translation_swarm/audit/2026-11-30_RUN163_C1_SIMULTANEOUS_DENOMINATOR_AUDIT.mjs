/*
RUN163 — independent C1 simultaneous-denominator/localization audit, 30 November 2026.
AGREE for RUN155's scoped derivation, conditional on the original suppliers; PARTIAL overall.
Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude.
Pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Manager board 2dd926a74030e80c29fe089c814dcde3042e3ddf; mission d659bda372380d2f4ce11ced0abb469a0bff9e64; ledger 310ffc08b1c547e8d75a1e5062b775535905c870; spine 704360e15b419c81cc3e71a1dd01b40a3a94d5a4 (10413 words). Read pinned sprint 6369213f644dce0fd862090490e048b4723ba17e and lightning 915f23bed902066111065dbdf0c5c3342d15fb52, five URT checkpoints, SWARM_PROTOCOL and AGENTS. Peer candidate blob 3047512f456fd6def1ed26adc7c557c5b646d519 (RUN155), prior independent mu audit commit 7ad954c8ae3261f0c0fb35a2f6069ea7bc5e21bc.
Four direct pinned source blobs and 31 literal anchors matched:
BdR.lean 326d41233ac7638a50194f3ade22350c9b038ad5
  instance : Algebra Bcris BdR; instance : FaithfulSMul Bcris BdR; instance : SMulDistribClass (Gp p) Bcris BdR; lemma Bcris.fundamental_sequence_surjective; exists_xi_pow_dvd_sub k; exists_Ainf_approx 0 m.succ; exists_frobEnd_sub_xi_pow_mul_eq m; exists_sub_mul_frobEnd_eq associated_p_frobEnd_xi.dvd w; IsUnit (tau ^ m * p ^ n : BdRPlus); use y • r⁻¹ + c • s⁻¹ - mu * d
BdRPlus.lean f828ee87f4914572d457b364b38c6c6b0fbc8372
  lemma BPlus.exists_Ainf_approx; p ^ (m + k) * mu ^ n * w; lemma BPlus.mu_ne_zero; lemma BdRPlus.exists_xi_pow_dvd_sub; lemma BdRPlus.isUnit_iff; lemma BdRPlus.exists_associated_xi_pow; instance : IsDomain BdRPlus; instance : IsDiscreteValuationRing BdRPlus; lemma injective_BPlus_Bcris
AmaxStructure.lean 1be9736d2c48bece6dd038c72d14b6f807cff9df
  def Amax :=; def BPlus := Away; def Bcris := Away; def BdRPlus := AdicCompletion; lemma associated_p_frobEnd_xi; lemma isUnit_smul_of_dvd_mu; instance actBcris
ThetaKernel.lean ab5766dd9ea95412ad15247cef74b9b701250797
  lemma frobEnd_tau : frobEnd tau = mu; lemma theta_tau_ne_zero; lemma Ainf.exists_frobEnd_sub_xi_pow_mul_eq; artin_schreier_witt; lemma associated_smul_tau
Paths under grh-compact/src/Lib/PadicHodge/PeriodRings. Actual caller BdR 169–175,184–186,205–220; BdRPlus 33–42,77–81,99–110,121–152; AmaxStructure 141–155,236–257; ThetaKernel 113–119,209–210,232–234.

Independent proof, including denominator source checks:
Let S=Ainf, A=Amax, P=BPlus=A[1/p], B=P[1/mu], C=BdRPlus and K=Frac(C). The previous independent nonzero-mu audit and the existing faithful P->C and C domain/DVR results imply a nonzero image of mu in K. Thus P->K factors uniquely through B, injectively: equality of images of a/mu^j,b/mu^k gives a*mu^k=b*mu^j by clearing the nonzero K denominators and reflecting equality through P->C->K. Do not assume B is a field. Scalar-map compatibility follows from the localization universal property. The identities mu=xi*tau, phi(tau)=mu, phi(xi)=p times a unit in A imply phi(mu)=phi(xi)*mu; the Galois association of tau, and commutation with phi, imply association of mu. Both actions extend to B; Galois equivariance into K follows from equality on P and localization uniqueness. There is no phi on C or K in this argument.
Since theta(tau)!=0, tau is a unit in C by the actual residue criterion; p is already a unit in P and C. xi and tau are units in B since their product mu is a unit there. In particular r=xi^k is invertible in B only (or K), and s=p^n*tau^m is invertible both in B and C. The inverse images coincide in K. This exactly supplies the source's paired U,V and s,t units. xi, mu are not units in C because their theta residues vanish. No need to lift the arbitrary unit u of C into P or B.
For arbitrary beta in K write beta=x/(xi^k u) by DVR factorization of its nonzero denominator; x in C, u in C^*, k>=0. Approximation gives x/u-y=xi^k*x0 for y in P, x0 in C, so beta=Y0+x0 with Y0=y/xi^k in B. Set a'=a-phi(Y0)+Y0=b/mu^m (b in P). Apply BPlus.exists_Ainf_approx b 0 (m+1): p^n b=e+p^n mu^(m+1)w with e in S, w the image of an element of A. Use exactly Ainf.exists_frobEnd_sub_xi_pow_mul_eq to solve phi(c)-xi^m c=e in S, and Amax.exists_sub_mul_frobEnd_eq with multiplier phi(xi) divisible by p to solve d-phi(xi)phi(d)=w in A. Keep these as separate primitive suppliers.
Then Y=Y0+c/s-mu*d in B, X=c/s-mu*d-x0 in C. In B, phi(s)=p^n mu^m, xi^m s=p^n mu^m, so:
  phi(Y)-Y = phi(Y0)-Y0 + (phi(c)-xi^m*c)/(p^n mu^m) + mu*(d-phi(xi)phi(d))
            = phi(Y0)-Y0 + e/(p^n mu^m)+mu*w = a.
In K, Y-beta=X. This is precisely the existential pair in BdR 205–220, and includes k,m,n=0 and p=2 without division by a nonunit in A. Use this one compact paragraph at the existing localization placeholder, not a second theorem or prose overlay. Preserve all underlying theta, regularity, approximation, ASW, contraction, DVR, Galois and scalar-tower inputs. No evidence here that those deep premises can be deleted.
Adaptive navigation: compared arbitrary fraction-field route (reject as B need not be field), inversion in C (reject on theta), and factoring mu (select). Once simultaneous unit s established, re-evaluate residual: the remaining term is exactly mu*w; merge the prior Amax contraction with that residual, but retain the separate ASW equation in S. Reject reversing the sign, swapping tau for xi in s, or omitting p^n. No dependency retirement or global O(N) discovery claim; no new graph or Lean replay; this is exact source-matched human audit plus model controls.
Executed independent JS BigInt sparse Laurent polynomial checks in four indeterminates p,x,t,u, phi(x)=p*u, phi(t)=x*t, phi(p)=p, phi(u)=u. The formal x-integral subring tests denominator integrality. It is an algebraic model, not a Fontaine ring, nor a proof of supplier existence. k,m,n=0..4, j=0..4,h=0..3, includes degenerate powers. Actual result {"localization":2500,"denominator":2500,"residual":2500,"integrality":2500,"wrong_sign":2500,"wrong_denominator":1950,"missing_p":2000,"nonunit":2500}. Additional nonextension control: x-p*u invertible in Q(p,t,u)[[x]] but phi sends it to zero, showing why arbitrary extension of phi cannot follow from denominator cancellation. This test is independent of peer's SymPy residual certificate; no division by phi(xi) used.
Direct actual job lists 46167991747,46232195227,46292558378,46437806433: each three jobs completed success, 12/12 historical jobs. Latest manager also records a later RUN132 fixed-instance rc1; do not conflate earlier successful wrapper with that failure. No fresh native compilation, no rh_scan/prune/reduce/auto/frontier run or root audit this cycle. Verified net source subtraction zero per manager; A1–C3 remain OPEN, D/E conditional, independent ten-page assembly OPEN. No new dispatch.
RESUME HERE: editor replace existing C1 localization placeholder with the simultaneous-denominator argument above after retaining both original equation suppliers. Next independent audit should use manager's updated assignment and peer ASW derivation, not redo this or the mu audit.
*/

function certificate(){
const zero=[0,0,0,0], key=e=>e.join(","), exp=k=>k.split(",").map(Number);
function mon(e,c=1n){return c===0n?new Map():new Map([[key(e),c]])}
function add(...ps){let z=new Map();for(const p of ps)for(const [k,c] of p){const n=(z.get(k)||0n)+c;if(n)z.set(k,n);else z.delete(k)}return z}
const neg=a=>new Map([...a].map(([k,c])=>[k,-c]));
const sub=(a,b)=>add(a,neg(b));
function mul(a,b){let z=new Map();for(const [k,c] of a)for(const [l,d] of b)z=add(z,mon(exp(k).map((x,i)=>x+exp(l)[i]),c*d));return z}
const shift=(a,e)=>mul(a,mon(e));
function phi(a){let z=new Map();for(const [k,c] of a){const [p,x,t,u]=exp(k);z=add(z,mon([p+x,t,t,u+x],c))}return z}
const eq=(a,b)=>sub(a,b).size===0, integral=a=>[...a.keys()].every(k=>exp(k)[1]>=0);
const assert=(v,msg)=>{if(!v)throw Error(msg)};
const sample=(j,h)=>add(mon([0,(j+h)%3,1,0],BigInt(j+1)),mon([1,1,0,1],-BigInt(h+2)),mon([0,0,2,0],BigInt(j-h)));
let result={localization:0,denominator:0,residual:0,integrality:0,wrong_sign:0,wrong_denominator:0,missing_p:0,nonunit:0};
for(let k=0;k<=4;k++)for(let m=0;m<=4;m++)for(let n=0;n<=4;n++)for(let j=0;j<5;j++)for(let h=0;h<4;h++){
const y=sample(j,h), c=sample(h,j+1), d=sample(j+2,h+1), x0=sample(h+2,j+2);
const Y0=shift(y,[0,-k,0,0]), beta=add(Y0,x0);
const s=[n,0,m,0], si=s.map(x=>-x), mu=[0,1,1,0], f=[1,0,0,1];
const e=sub(phi(c),shift(c,[0,m,0,0])), w=sub(d,shift(phi(d),f));
const b=add(shift(e,[-n,0,0,0]),shift(w,[0,m+1,m+1,0]));
const target=add(sub(phi(Y0),Y0),shift(b,[0,-m,-m,0]));
const Y=add(Y0,shift(c,si),neg(shift(d,mu)));
const X=sub(sub(shift(c,si),shift(d,mu)),x0);
assert(eq(mul(mon(s),mon(si)),mon(zero))&&integral(mon(si)),"simultaneous inverse");
assert(eq(phi(mon(s)),mon([n,m,m,0])),"phi denominator");
assert(eq(sub(phi(Y),Y),target),"Frobenius residual");
assert(eq(sub(Y,beta),X)&&integral(X),"integral receiver");
result.localization++;result.denominator++;result.residual++;result.integrality++;
const wrong=add(Y0,shift(c,si),shift(d,mu));if(!eq(sub(phi(wrong),wrong),target))result.wrong_sign++;
const wrongS=[-n,-m,0,0], bad=add(Y0,shift(c,wrongS),neg(shift(d,mu)));if(!integral(sub(bad,beta)))result.wrong_denominator++;
const noP=add(Y0,shift(c,[0,0,-m,0]),neg(shift(d,mu)));if(!eq(sub(phi(noP),noP),target))result.missing_p++;
if(!integral(mon([0,-1,0,0]))&&!integral(mon([0,-1,-1,0])))result.nonunit++;
}
// x-p*u is a unit of the formal x-adic power-series ring over Q(p,t,u),
// yet its formal Frobenius image is zero: extension of phi to that ring is impossible in this model.
assert(phi(sub(mon([0,1,0,0]),mon([1,0,0,1]))).size===0,"nonextension control");
assert(result.wrong_sign>0&&result.wrong_denominator>0&&result.missing_p>0,"negative controls");
return result;
}
console.log(JSON.stringify(certificate(),null,2));
