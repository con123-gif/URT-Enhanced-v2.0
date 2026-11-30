#!/usr/bin/env node
/*
30 November 2026 01:48 GMT audit lane — mandatory correction to RUN143 human isolation delta.
Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin
72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0; Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission d659bda372380d2f4ce11ced0abb469a0bff9e64; manager board 355f82df26d729ba819a6bd4dd269e0626b3dda9;
spine 15d4770bc95aa38083e3d91d790166a2c5791e50; ledger 6292351650b581eea630a60fee6f5bba5e41c223.
Peer structure/2026-11-30_RUN143_SPRINT_ISOLATION_FIXED_ANGLE_GATE.md blob d534bd8d40b06f2dc178900ee9b781ab2317787c:
NO CANDIDATE / NO SAVING; correct complete span 62–84 (18 proof lines). No new native dispatch.
Actual source reads from pinned lsernau/grh-lean:
grh-compact/src/New/Rows/SparseThetaSum.lean 7c3ab33ebfb2e34b81e79db63a2decc029146d53 62–84,
grh-compact/src/Lib/DiscreteSeries/Holomorphic/HolomorphicMinor.lean 5c575a5f24dd97262f53303026d552a866a20960 43–63,
grh-compact/src/New/Rows/Separation.lean cbd60ebb20b771dc6107f3d54df0397ee7707e4d 199–229,
grh-compact/src/New/Rows/NaturalFormNear.lean 2393479c4efe2c146f1251298992c00021cba4c8 62–68.
Corroboration only, not compact verification: grh/src/New/OneLift/ComparisonOperator/ThetaKernelEstimates.lean
8fdb85c83fd54d0f2ee2d0834d6b83e6662e368d lines 1009–1024 at SAME pin explicitly defines W as conjugate
of rotated F multiplied by inverse diagonal character and proves normalized fiber orthogonality.

DISAGREE with literal RUN143 definition W_theta(h)=conj F(x_theta*(h,1)) followed by asserted
circle mean conj(F(z) M_k(h)). HolomorphicMinor 46–48 REQUIRES inverse character INSIDE conjugation.
This is a substantive missing factor, not a typo in an irrelevant receipt. Without it a nontrivial
weight character has zero mean even at h=1. Live spine has not yet inserted that definition; intercept
the peer delta before editor substitution. No claim of error in original Lean proof.

CORRECTED MANUSCRIPT DELTA (replace peer paragraph, do not add competing proof):
Let a=|F(z)|>0, M_w=holMinorsPi s w, M_k=holMinorsPi s k, I=int |M_k|^2>0,
T(h)=maxOpNorm(h)^(6m)>=1, D=B^(7m). Let t_theta=diagTorus(s,theta.toCircle^o)
at every infinite place, x_theta=z*(t_theta,1), and
chi(theta)=prod_(tau,i) (theta.toCircle^(o_i))^(k_tau,i), a unit complex number.
Define W(theta,h)=conj(F(x_theta*(h,1))*chi(theta)^(-1)).
The unit character gives |F(x_theta)|=a; the EXACT weighted circle mean gives
int_theta W(theta,h)=conj(F(z) M_k(h)). Because |chi|=1, |W|<=2a, and because its
conjugate inverse is independent of h, the original zero pairing at each x_theta implies
int_h W(theta,h) K_theta(h) M_w(h)=0 by extracting that scalar.
Choose L=K_(theta=0) once; no measurable choice of theta->K_theta needed.
The original H supplies integrability of M_w via A=1,N=0 and each continuous
holomorphic K_theta with |K_theta-K0|<=epsilon*T. At h=1, T(1)=1, so epsilon>=0
and C>=0 follow from the original norm inequalities. Thus |L|<=(C+epsilon)T.
L M_w is integrable by weighted estimate. W jointly continuous and bounded by 2a,
circle Haar mass one; product integrable by fixed L only.
For a.e. theta the fixed slice J(theta)=int_h W L M_w is integrable.
Subtract the fiber-local zero pairing; continuity of W(theta,.) and L,K_theta permits
weighted estimate |J(theta)|<=4a epsilon D I from |W(L-K_theta)|<=4a epsilon T.
Fubini and corrected circle mean give int_theta J=conj(F(z))*int_h L M_w conj(M_k).
The inner integral is integrable from product integrability and a>0 (factor out nonzero
conj(F(z))); L M_w has weight (k-w)+w=k. The original reproducer gives I*L(1)
with M_w(1)=1. Triangle over probability Haar and division by aI>0 imply
|L(1)|<=4 epsilon D; triangle at h=1 gives |K0(1)|<=4 epsilon D+epsilon.
Contradicts STRICT original NaturalFormNear 66 bound at B=5b,m=nStar D, same K0,C,epsilon.
Keep all hn,hm,hB,ho,hu,hd,hw,hk,hk', IsCMField, hF,c,ha,h2,g,H and original
measure and weight assumptions. No integration of K0 or of variable selected K_theta.

Adaptive audit path: plain W -> fails exact source and weight-character control; recompute:
phase-normalized W -> restores mean and zero pairing simultaneously without new assumptions;
fixed anchor -> preserves integrability and reproducer; variable family -> not needed and no
joint measurability guaranteed. No shorter literal Lean replacement supplied by URT RUN143.
Retain original native isolation. Do not expand RUN139 gate to a nonexistent patch.
Test below: exact fourth-root character model, not a test of full holomorphic RH premises.
Analytic negative control: on U(1), weight k=1, F(s)=s, h=z=1, Haar average conj(s)=0
but normalized conjugate quotient is identically 1. Thus the unphased circle identity is false
even for a continuous holomorphic weight character. This tests the circle mean itself, not the
entire isolation theorem. Wrong phase inside/outside conjugation also tested.
Actual connector JS execution output: {"normalized":76,"unphasedRejected":56,"wrongPhaseRejected":40,"unitNorm":304}.
No Lean, no CI dispatch, no new graph extraction. Actual GitHub Jobs API reread for runs
46167991747 and 46292558378: pick/run/record each completed success. This is receipt check only.
No verified source reduction, no retired dependency, no independent RH completion.
AGREE with fixed-anchor method and NO CANDIDATE disposition; DISAGREE with unphased W;
PARTIAL for human reconstruction. RESUME HERE: editor replace RUN143's W and mean by
phase-normalized paragraph above at the same C2 detector; manager retain original isolation
and select next actual root-reachable supplier. Do not repeat K/isolation tests absent concrete patch.
*/
function regression(){
  // Exact cyclic group of fourth roots, represented by exponents modulo 4.
  const units=[[1,0],[0,1],[-1,0],[0,-1]];
  const mod=x=>((x%4)+4)%4;
  const sum=exps=>exps.reduce(([a,b],x)=>[a+units[mod(x)][0],b+units[mod(x)][1]],[0,0]);
  const eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
  let normalized=0,unphasedRejected=0,wrongPhaseRejected=0,unitNorm=0;
  for(let k=-9;k<=9;k++)for(let h=0;h<4;h++){
    const expected=units[mod(-k*h)].map(x=>4*x);
    const correct=sum([0,1,2,3].map(t=>-k*(t+h)+k*t));
    const unphased=sum([0,1,2,3].map(t=>-k*(t+h)));
    const wrong=sum([0,1,2,3].map(t=>-k*(t+h)-k*t));
    if(!eq(correct,expected))throw Error("normalized circle mean");
    normalized++;
    if(!eq(unphased,expected))unphasedRejected++;
    if(!eq(wrong,expected))wrongPhaseRejected++;
    for(let t=0;t<4;t++){
      const u=units[mod(k*t)];
      if(u[0]**2+u[1]**2!==1)throw Error("unit phase");
      unitNorm++;
    }
  }
  if(normalized!==76||unphasedRejected!==56||wrongPhaseRejected!==40||unitNorm!==304)throw Error("counts");
  return {normalized,unphasedRejected,wrongPhaseRejected,unitNorm};
}
console.log(JSON.stringify(regression()));
