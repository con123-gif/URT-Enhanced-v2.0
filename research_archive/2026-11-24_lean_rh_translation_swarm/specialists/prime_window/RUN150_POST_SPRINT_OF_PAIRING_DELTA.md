# RUN150 — integral Smith pairing at the actual Hecke caller
30 November 2026. Conditional human derivation for scoped audit and editor intake; not a new overlay. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Mission d659bda372380d2f4ce11ced0abb469a0bff9e64, sprint 6369213f, lightning 915f23be, current 10:12 manager board 05a6c60d0f7136f41efedbb9955a6bd6dd9ef697, spine ae7b99d62deb04a2a70286b4a6895082b3fac2f1, ledger f7054ddac31dbd2a37422135f112e13960862c8d. Prior RUN149 605411cc exact commit retrieved; its four-clause depth assembly stays pending independent audit. Five current URT checkpoints inspected. Separate URT/integration assignment on depth tail not duplicated.

## Exact premises and one preferred proof
Source New/TwistedHecke/ElementaryDivisors.lean blob 1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307, lines 33–69, actual caller 236–245; New/Core/ModuleIndex.lean blob 214cc116f97852925f444db42bfa36cf563af508, IndexDvd.of_det_dvd, map, trans. TwistingData.lean fd376cc6956e23a5cc117093e5f4083238cbc144, translatesIn and letterRep_map. Keep original valuation-pair Smith theorem (integral invertible matrices on both sides), commutative valuation domain O, local W, finite X and E, all original T,n,G,B. No discrete valuation, characteristic zero, nonzero a,z,w, or unit a assumed in of_pairing itself. Set J=X×(ZMod N→Monomials(Fin k,n)), L=O^J, K=O^E, d=|E|. Q,M:K→L and R,β:L→K. Write b=aw, P=QR; RQ=I, w is a nonunit, βM−aI=bW0 entrywise for some integral W0. For EVERY u,v∈K,F∈L satisfying Qu−Mv=bF, every x-slice of F belongs to translatesIn n G maximalIdeal(O) B. Let V be the actual residue translate subspace of the source. Prove some l with d+l≤dimκ(X→V) and IndexDvd(K, im(βQ)+zK,a^d z^l). All caller degree and parahoric guards remain with the two depth factors and projector; this is not a replacement for those.

1. Take D=(PM−M)R. Original valuation-pair Smith gives D=U diag(t) Gs with U,Gs invertible over O; V0=U^−1. (Gs is the Smith right factor, not the subgroup G.) Hence R D=0, DQ=PM−M. Let S={i:t_i≠0 and t_i|b}, l=|S|. For each i∈S, R U_i=0 by R D Gs^−1 e_i= t_i R U_i and domain cancellation ONLY of nonzero t_i. Put c_i=b/t_i in the sense of the integral divisibility witness, v=R Gs^−1 e_i c_i, u=RMv. Then Qu−Mv=c_i D Gs^−1 e_i=b U_i. For each j∈E instead use u=b e_j, v=0 to get bQ_j. Both families therefore obey the SAME original translate condition; no cancelling b, including b=0. The block rows [R; (V0(I−P)) restricted to S] are an integral left inverse to the block columns [Q,U_S]: RQ=I, RU_S=0, (I−P)Q=0, (I−P)U_S=U_S. Reduce this identity modulo the maximal ideal, using letterRep_map for every translate. The d+l residue columns lie in X→V and remain independent, proving the dimension bound. This is the source card_le_finrank_translatesIn at its actual caller, not a claim that arbitrary Smith columns stay independent.

2. Choose s_i=0 for i∈S or t_i=0; otherwise b|t_i by total divisibility in a valuation domain, so choose s_i with b s_i=t_i. This is a valid selection of the source's comparison witnesses, with no division by b as a field element. Define A=βU(b diag(s)−diag(t)): its columns outside S vanish. With C=A Gs Q+βP M, exact cancellation using DQ=PM−M gives

    C = βM+b βU diag(s) Gs Q
      = a [ I+w(W0+βU diag(s) Gs Q) ].

This is the only square determinant needed on K. The bracket reduces to I modulo the maximal ideal because w is a nonunit; its determinant is a unit, hence det C divides a^d, including a=0 and d=0. C has image inside H=im(A)+im(βQ). Invoke original IndexDvd.of_det_dvd: IndexDvd(K,H,a^d).

3. On L put Dz=diag(z on S, 1 elsewhere). Its determinant is z^l; A Dz=z A because all other A columns are zero. IndexDvd.of_det_dvd gives IndexDvd(L,im Dz,z^l). Map via A to IndexDvd(H,im(βQ)+zK,z^l): H lies inside A(L)+target, and A(im Dz)⊆zK. Compose with step 2 using IndexDvd.trans. The result is precisely IndexDvd(K,im(βQ)+zK,a^d z^l). No inverse of a,w,z or projector weight; no assumption that the image of A is free or split.

## Compact manuscript intake (after scoped audit)
Set D=(QRM−M)R=U diag(t) Gs, S={i:0≠t_i|aw}, l=|S|. The columns Q and U_S have integral left inverse (R; U^−1(I−QR)|_S), and aw times each is a difference Qu−Mv by Smith transport (for Q use v=0; for U_i use v=R Gs^−1 e_i times the divisibility witness aw/t_i and u=RMv). Thus their residue classes lie in the actual common translate space and d+l≤dim. Choose aw s_i=t_i off S and s_i=0 on S, A=βU diag(aw s−t). Then C=A Gs Q+βQRM=a(I+wK0) with integral K0, so det C|a^d. Since A vanishes off S, multiplying its S input columns by z costs determinant z^l and sends its image into zK. Apply the original determinant, map and trans IndexDvd lemmas to obtain the required index a^d z^l. Preserve the valuation-pair and all translate/caller hypotheses.

## Adaptive route and guards
Rejected field inverse of a and cancellation of b: both are illegal at this generic interface. Rejected taking all Smith columns in the translate subspace: only S has the needed divisible lift, and zero t cannot be cancelled. After DQ and RD identities, merged residue independence and correction support into the SAME S, removing the need for a second Smith decomposition or discrete valuation. After obtaining A's supported columns, switched from determinant expansion of a rank update to existing IndexDvd.map/trans; no new helper or additional premise. Keep alternative direct rank-update route unselected. Nonunit w essential for residue identity. The adaptive search here is manual algebraic navigation within the board's live source seam, not a measured URT advantage or general O(N) discovery theorem. No graph deletion, no new Lean overlay, no native compilation or scanner/pruner invocation. Source theorem and original standard determinant/valuation-pair suppliers retained. No duplicate dispatch. Direct actual job-list receipts RUN109 46167991747, RUN119 46232195227, RUN132 46292558378 all nine completed success (old native endpoint only).

## Reproducible local exact regression
Executed Python 3 with SymPy 1.14.0 (local container; no Lean installed), output {'smith': 900, 'independence': 900, 'threshold': 900, 'congruence': 900, 'determinant': 900, 'correction': 3600}. Includes a=0,w=0,z=0 and zero/nonzero Smith slots; integral matrices viewed in Z_(p). Tests are checks of identities in a finite model, not proofs of valuation-pair Smith, IndexDvd, or the original translate hypotheses. Reproduce:

```python
from itertools import product
from sympy import Matrix, eye, zeros, diag

def divides(x,y): return y == 0 if x == 0 else y % x == 0
I=eye(2); O=zeros(2); E=I.col_join(O); F=I.row_join(O)
S=Matrix([[1,0,2,0],[0,1,0,1],[0,0,1,0],[1,0,2,1]])
assert abs(S.det())==1
L=Matrix([[1,2],[1,3]]); H=Matrix([[2,1],[1,1]])
J=Matrix([[2,-1],[1,0]]); W=Matrix([[1,2],[-1,3]])
U=S*(O.row_join(I)).col_join((-L).row_join(O)); V=U.inv(); G=diag(H,I)*S.inv()
Q=S*E; R=F*S.inv(); P=Q*R
counts=dict(smith=0,independence=0,threshold=0,congruence=0,determinant=0,correction=0)
for p in [2,3,5]:
 for a,w,t1,t2 in product([0,1,p,p*p],[0,p,p*p],[0,1,p,p*p,p**3],[0,1,p,p*p,p**3]):
  b=a*w; t=[t1,t2,0,0]; T=diag(*t)
  M=S*I.col_join(L*diag(t1,t2)*H)
  beta=(a*I+b*W-J*L*diag(t1,t2)*H).row_join(J)*S.inv()
  D=(P*M-M)*R
  assert D==U*T*G and R*Q==I; counts['smith']+=1
  bad=[i for i,ti in enumerate(t) if ti!=0 and divides(ti,b)]
  s=[0 if i in bad or ti==0 else ti//b for i,ti in enumerate(t)]
  assert all(b*s[i]==t[i] for i in range(4) if i not in bad)
  A=beta*U*(b*diag(*s)-T)
  assert all(A[:,i]==zeros(2,1) for i in range(4) if i not in bad); counts['threshold']+=1
  Y=Q.row_join(U[:,bad]); Z=R.col_join((V*(eye(4)-P))[bad,:])
  assert Z*Y==eye(2+len(bad)); counts['independence']+=1
  for i in bad:
   v=R*G.inv()[:,i]*(b//t[i]); u=R*M*v
   assert Q*u-M*v==b*U[:,i]
  for j in range(2): assert Q*(b*I[:,j])==b*Q[:,j]
  C=A*G*Q+beta*P*M; K=W+beta*U*diag(*s)*G*Q
  assert beta*M==a*I+b*W and C==a*(I+w*K); counts['congruence']+=1
  assert C.det()==a*a*(I+w*K).det() and (I+w*K).det()%p==1; counts['determinant']+=1
  for z in [0,1,p,p*p]:
   D0=diag(*[z if i in bad else 1 for i in range(4)])
   assert D0.det()==z**len(bad) and A*D0==z*A; counts['correction']+=1
print(counts)
```

Status: local source-matched human proof of of_pairing under retained original mathematical suppliers; independent scoped audit pending. A1 and complete independent RH OPEN. No verified net Lean subtraction. Do not overwrite canonical spine or live ledger; editor owns intake. 

RESUME HERE: source-match the two hypotheses h and hn of of_pairing at ElementaryDivisors 236–245, in particular the same projector Z, transpose of R'Q'=1, and exact vec/Kronecker orientation; reuse RUN125 exponent budget instead of recomputing it. HANDOFF TO manager/editor/formal audit; integration/URT keep their separate depth-tail assignment.
