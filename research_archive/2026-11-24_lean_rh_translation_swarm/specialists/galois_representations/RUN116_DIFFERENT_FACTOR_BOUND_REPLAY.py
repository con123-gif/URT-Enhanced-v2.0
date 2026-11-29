#!/usr/bin/env python3
"""RUN116 Galois: propagate accepted contraction to the two factor-count roots.

29 November 2026. Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpoge, Sernau, Anthropic collaborators and Claude.
Read mission c894234c49cf82dac100631755fe71fc01127a7b,
spine 7cf933971cff3eb7d48a6923e7741ccce16db415,
ledger ff05be6e277abc5f9b955c52e1577d8712f0a86e and all five lightning
checkpoints (99916ed1,52b7e4ba,e3ffa251,d1222a0c,da755b6c).
Actual source SelmerBasic.lean blob 5d8e27cabe1e4c5c486f7acdfc939499d0b0564e.
Baseline 46167991747 three jobs success, relative terminal 46206535867
recorded in live spine. No duplicate endpoint replay. Peer theta RUN119
2dcb28ab and integration RUN127 79c0ce46 are outside this leaf.

Actual RUN114 accepted receipt re-read in full: 46208701234 status
c3f879b88317cc0a9b0125062103a1882794c8f3 exit 0, 260.88s; compiler log
6d300013070313bf8498e45058df23e008179a54 contains exact native Selmer
statement and standard axioms for contraction; graph
f9ed23734d8dc9755b10145bf9af9a3d0109f4fc: 29696 nodes, 627395 edges,
33608 additional structural edges, no missing, sorryAx or nonstandard
axioms; all 11 guards in a7bb3af1550b0d970e863077647b1e9d1523e6af true.
RUN115 factor candidate immutable blob eceb2a3ce784dc925e52cbf3f8b644b24acf0bf3.
This driver reuses the authenticated shared environment, replays exact
accepted contraction and the two new roots, checks three root masks and
the last root's actual supplier reachability and forbidden names.
No new native result until actual receipt. No protected workflow edits.
No native rh_scan/prune/reduce/auto/frontier execution claimed this run;
the same constructor-inclusive exporter is used in the queued run.

NEW HUMAN REDUCTION (actual Selmer caller, not native verification):
After the contraction success, re-evaluate two routes. RUN111 affine
action on G needs a separate ramification-set bound for the fixed
coefficient action; RUN108-110 scalar Kummer needs unit/class data.
Instead restrict to the open normal U already supplied by
exists_openNormalSubgroup_apply_eq V.continuous in the actual proof,
and take E=Omega^U. No extra mod-3 cyclotomic intersection is needed
for this candidate. Write M=|V| >= 1. On U the restriction c|U is
a continuous homomorphism into the finite additive group V. Let
J_c=ker(c|U), open normal in U, [U:J_c]<=M. For a finite place w of E
not above S, inertia in U at any closure place above w is contained in
the corresponding inertia in G (restriction of the valuation/residue
action), hence in J_c. Thus L_c=Omega^J_c is finite Galois OVER E,
unramified off the finite set T of places above S. In fact J_c is
normal in G too: c(gug^-1)=rho(g)c(u) for u in U, by the cocycle
identity and triviality of rho(u). This stronger fact is unnecessary.

The RUN115 bound, once its uniformity premises are supplied, gives
different(L_c/E) | (n*q)O_L, n=[L_c:E]<=M, with q the product of
rational primes below T (q=1 if T empty). Consequently
absDisc(L_c) <= absDisc(E)^M * (M*q)^([E:Q]*M).
Use the exact discriminant tower identity and norm monotonicity;
no field-dependent constants are required. Hermite's theorem in the
fixed ambient Omega gives finitely many embedded L_c and hence J_c.
For each J_c, the restriction is determined by a function U/J_c -> V.
Choose one finite set R of representatives for G/U. Since
c(ru)=c(r)+rho(r)c(u), the map c -> (c|U, (c(r))_{r in R}) is injective.
Both factors range over finite sets, proving finiteness of actual
cocycles, not merely cohomology. This avoids separately establishing
ramification of rho, constructing affine permutation representations
or using auxiliary split primes. It uses the existing U, exact same V
and S, inertia tower inclusion, Galois correspondence and Hermite.
It does NOT yet prove the native inertia and fixed-field transports,
Galois count uniformity or original theorem replacement in Lean.
Alternative routes retained. The two human routes share relative
discriminant/Hermite, so audit the existing factor-count bridge first.
No synthetic tests or general O(N) proof-discovery claim.

RESUME HERE: inspect compute/rh-compact-galois-different-factor-bound-20261129/
status.json on cathedral-research-state, actual module log, three
root audits and membership guards. On acceptance connect the two
uniform-count premises using Galois ideal conjugacy, then relative
discriminant and the above U-restriction route. On failure repair the
first actual compiler diagnostic without changing premises.
HANDOFF TO integration/editor/audit: shorter conditional Selmer
presentation; no global supplier retired or human RH closure.
"""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "character_boxes"))
import RUN108_URT_NATIVE_ENDPOINT_JOIN as q

def main():
    a = "RHGaloisRun113.degree_mem_of_different_le_map"
    b = "RHGaloisRun115.exists_different_count_lt_of_degree_notMem"
    c = "RHGaloisRun115.different_count_lt_of_uniform"
    q.req(q.queue.blob(Path(q.__file__)) ==
          "5628d69064cde65ee22e5aa043714237c9fee5fc", "changed RUN108")
    q.STAGES = [
        dict(path="specialists/galois_representations/RUN114_COMPACT_DIFFERENT_CONTRACTION.lean",
             module="GaloisDifferentContraction",
             guard="RUN114_DIFFERENT_CONTRACTION_GUARDS_OK",
             sha="b0231497e28683ea345ea89ca02f9bfafd6b8c9d", probes=[a]),
        dict(path="specialists/galois_representations/RUN115_COMPACT_DIFFERENT_FACTOR_BOUND.lean",
             module="GaloisDifferentFactorBound",
             guard="RUN115_DIFFERENT_FACTOR_BOUND_GUARDS_OK",
             sha="eceb2a3ce784dc925e52cbf3f8b644b24acf0bf3", probes=[b,c])
    ]
    q.ROOTS = [a,b,c]
    q.REQUIRED = [a,b,c, "differentialIdeal_le_iff",
                  "FractionalIdeal.mem_div_iff_of_ne_zero",
                  "Algebra.trace_algebraMap"]
    q.BANNED = ["selmerZ1.finite_unramified_cocycles", "New.grh",
                "riemannHypothesis", "star_inequality"]
    q.TAIL = q.once(q.TAIL, '"EditorSquaredStarNativeEndpoint"',
                   '"GaloisDifferentFactorBound"')
    q.TAIL = q.once(q.TAIL, "native joined candidate retains original A/B suppliers",
                   "three relative different factor roots; no Selmer or RH replacement")
    q.__file__ = str(Path(__file__).resolve())
    q.main()

if __name__ == "__main__":
    main()
