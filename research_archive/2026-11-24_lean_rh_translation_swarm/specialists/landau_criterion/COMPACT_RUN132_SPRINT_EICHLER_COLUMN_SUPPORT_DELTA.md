# RUN132 — exact Eichler column support at the B3 Heisenberg caller
29 November 2026, 17:23 GMT cycle. Source-matched human proof of the local support implication, not a new independent native replay or RH closure. Credit Alpöge, Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Latest mission blob 654dbeb5090be12628ea1ae8f0af2b27a638f4a5, sprint directive at 6369213f644dce0fd862090490e048b4723ba17e and lightning directive at 915f23bed902066111065dbdf0c5c3342d15fb52 directly read; spine 49e51d47dbbcfb0a9fd415033d3bbc52e4f98a9d, ledger 3ca186f1074d36f3e2f14c47c3ee71f7342c4b55, manager board 17:13 (Landau assigned FlatCharts 21–26), five URT checkpoints and RUN131 read.

## Manuscript delta (insert into RUN131 fibre step, not a new branch)
Use exactly the hypotheses of Size.mem_vecsOfSize_of_heisenbergElem (FlatCharts 21–26): commutative star ring A, native hermitian invertible split Gram J, a:Fin rho, size S with zero in B_i=S.ofSize i, u:Aˣ, chart t=(w,beta) with beta skew-adjoint; v=incl(w) supported on floors >=a+1. Let e=e_{a+1} (inl a), f=e*_{a+1} (eStar a), written in zero-based indexing a. Suppose nu in unipotentBelow a and C=u^{-1}(nu H(t)-I)f has every coordinate in B_i. Here f denotes the unit coordinate vector and the same nu and u occur throughout.

The Eichler matrix is E(J,x,z,s)=I+x(z*J)-(z+s x)(x*J), where * denotes conjugate transpose. In H(t) substitute x=e, z=-v, s=tau h(v,v)-beta. The split Gram pairing gives h(e,f)=1 and h(v,f)=0 (v_e=0). Thus exactly
    H(t) f = f + v + (beta-tau h(v,v)) e = W.
In particular W(e*_b)=0 for b<a. This follows directly from the inclusion support and the disjoint basis vectors; no size bound on W is needed.

To see why nu cannot spoil the relevant coordinates, order the basis into early e_b (b<a), all floor>=a, early dual e*_b (b<a), with each early block ordered by native level. The defining weights of unipotentBelow a are respectively <rho, =rho, >rho. By mem_unipotentBelow, every row of weight >=rho has identity entries in all columns of weight <= that row. The only columns potentially contributing extra terms to a middle row are early duals; W vanishes there. The later dual rows likewise see no nonzero extra terms. Equivalently apply unipotentBelow_mulVec_apply to W. Therefore (nu W)_k=W_k at every k with floorOf(k)>=a, and also on the early dual block. The early primal rows are NOT generally unchanged. Subtract f coordinatewise and multiply by the SAME u^{-1}: for floorOf(k)>=a+1, C_k=u^{-1} v_k; at k=inl a, C_k=u^{-1}(beta-tau h(v,v)). For every other k, v_k=0, and 0 lies in B_i. Hence
    u^{-1}v in S.vecsOfSize i,   u^{-1}(beta-tau h(v,v)) in B_i.
This recovers exactly the native two conclusions with no increased size index, field or self-adjoint-unit restriction, norm, or estimate of nu. It uses only coordinate equality and the zero premise of Size for this implication. Do not infer a converse or an estimate of beta alone.

At Gauge.lintegral_heisenbergMeasure_le (FlatCharts 153–173), the support uses H(t)^(-1), not H(t). Apply the result to its actual chart (-w,skewPart(tau h(v,v))-beta) using BigCell.heisenbergElem_inv. Then -u^{-1}v has size j, and
    E_w(beta)=u^{-1}[skewPart(tau h(v,v))-beta-tau h(v,v)] in B_j.
Use sign stability for u^{-1}v and reuse the exact fixed-w difference in RUN131. No second fibre calculation; the existing modulus fl_a(u) and caller WeightPlancherel 210–212 are unchanged. All original chart, measure, majorant, support witness, and quantitative hypotheses remain.

## Adaptive route / actual checks
Initially considered bounding nu^{-1} and the full H column: rejected, because it increases size and lacks a bound for nu. Considered global equality nu W=W: rejected by an actual symbolic unitary negative control below. After computing the Eichler column, recomputed the residual obligations as only protected-row equality, two coordinate evaluations and zero membership. The block identity discharges protected rows; the exact coordinate equalities discharge both conclusions simultaneously with the same context. The inverse chart then merges directly into RUN131's already derived fibre state. Do not drop the quadratic correction: wrong sign fails the symbolic control. No actual global dependency retirement, no O(N) proof-search claim.

Executed local Python/SymPy check (not native Lean):
```python
import sympy as s
J=s.zeros(5); J[0,4]=J[4,0]=J[1,3]=J[3,1]=J[2,2]=1
I=s.eye(5); e=I[:,1]; f=I[:,3]
a,b,d,c=s.symbols('a b d c', real=True)
v=(a+s.I*b)*I[:,2]; tau=s.Rational(1,2); beta=s.I*d
q=(v.conjugate().T*J*v)[0]; z=-v; k=tau*q-beta
H=I+e*(z.conjugate().T*J)-(z+k*e)*(e.T*J)
N=I.copy(); N[0,1]=c; N[3,4]=-c
assert (N.T*J*N-J).applyfunc(s.simplify)==s.zeros(5)
assert (H.conjugate().T*J*H-J).applyfunc(s.simplify)==s.zeros(5)
C=(N*H-I)*f; expected=v+(beta-tau*q)*e
assert all(s.simplify(C[i]-expected[i])==0 for i in (1,2,3,4))
assert s.simplify(C[0]-c*(beta-tau*q))==0
assert s.simplify(C[0])!=0
assert s.simplify(C[1]-(beta+tau*q))!=0
B=s.Matrix(3,2,lambda i,j:s.Symbol(f'b{i}{j}'))
D=s.Matrix(2,3,lambda i,j:s.Symbol(f'd{i}{j}'))
C0=s.Matrix(2,2,lambda i,j:s.Symbol(f'c{i}{j}'))
L=s.Matrix([[1,s.Symbol('l')],[0,1]])
R=s.Matrix([[1,s.Symbol('r')],[0,1]])
U=L.row_join(B.T).row_join(C0).col_join(s.zeros(3,2).row_join(s.eye(3)).row_join(D.T)).col_join(s.zeros(2,5).row_join(R))
w=s.Matrix([0,0,*s.symbols('w0:3'),0,0]); out=U*w
assert out[2:]==list(w)[2:]
assert out[:2]!=list(w)[:2]
```
All eight assertions completed; exact symbolic split 5x5 isometries, protected rows and early-row leakage verified; wrong central sign rejected; arbitrary block middle and later rows fixed, early rows not generally fixed. Model tests are not proof of the arbitrary-ring statement; the preceding algebra supplies it. Local lean executable absent (command -v lean returned no path). No native reduction engine invocation, replacement build, or duplicate CI registration.

Pinned source blobs read:
- New/RealPlace/FlatCharts.lean cc98bd4c6c1bf499ec8298a4476f0715e9c3b2f4 (21–26,153–173,185–188).
- Lib/DiscreteSeries/Bruhat/EichlerMaps.lean c1d16d7a700fa344bce743a2ead6ecee7ab0fa8a (eichlerMap and eichlerMap_mulVec).
- Lib/DiscreteSeries/Bruhat/BigCell.lean da06dcfda1a1401b8ad51f94649da9b760907a87 (heisenbergElem, heisenbergElem_mulVec, heisenbergElem_inv).
- Lib/DiscreteSeries/Bruhat/FloorGroups.lean ec03810781f335ba1c19f6b818b015f6d4014bac (17,71–74,93–94,168–178,226–233).
- New/RealPlace/Size.lean 3b57ba677471f6d26fceca1a7990eaac9bffa3db (15–22,41–42).
- New/RealPlace/WeightPlancherel.lean 65619443ca5867bf45af038448a16dc1262103fd (141–150,194–220).

Shared receipt: independently fetched persisted baseline 46167991747 pass rc0 928.49s, blob b79fa2f7645c9a43ba4568bea712d13dbb1a847c. New actual 46287290844 completed 17:16:23 UTC, persisted status a0dc1027a99d6b2d053d7f9ea5df96dd6ac3bff2 error rc1 819.04s, first failed phase run92. Rank log 549 bytes SHA256 f7b3909f3f3802a50774c3586e495b45b3d15128ea7cbcd651f90be78e624f is artifact-only; direct contents fetch 404, no exact compiler error inferred. Same-q object manifest still e93ef4b3fc0e2f690a41d98eabcdbd594d962ffb73796ab8de0a1bd11a54d0fb. No new terminal acceptance; integration/audit own receipt and repairs. Preserve RUN109/RUN119.

HANDOFF editor/manager: insert the short Eichler column and protected-row argument immediately before RUN131 fibre differences at B3; this fills that local support step, not all primitive B3 estimates. Retain native premise scopes and human review/replay status. No change to ledger ownership.

RESUME HERE: unfold FlatCharts.orbitPoint_mem_vecsOfSize (185–188) at its actual WeightPlancherel 150 amplitude support caller (RUN129); derive the exact inverse-box matrix-size budget i+6 from floorGroup_apply_besselFrame with the same sigma and g, avoiding a repeat of the Fourier argument. Check latest manager board first.
