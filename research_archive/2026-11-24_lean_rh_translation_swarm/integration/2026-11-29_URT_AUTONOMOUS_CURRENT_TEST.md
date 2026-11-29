# Autonomous electrical-flow experiment on the full RH circuit
29 November 2026. User requested autonomous path propagation rather than manually selecting a branch. This is a new explicit electrical analogue (Kirchhoff + Physarum conductance adaptation), NOT a claim that the original URT implementation contains this path-selection algorithm. The earlier unmodified complex URT recurrence returned no path. Credit Alpöge, Sernau and collaborators for upstream mathematics.

## Actual executed test
Input authenticated artifact 15296324961, raw SHA256 8732f6827c048272a3d2559be442d32c8f0605a6b3ed5d179d8239c6edc5acbc. 207973 union declarations, 8773210 edges, zero unresolved names. Exact root closure agrees with stored bit 64: 207906 declarations, 8758341 edges. Contract SCCs, retain every intercomponent connection in the reachable graph: 205264 components, 8328469 distinct wires, 156 grounded dependency leaves. Treat wires as undirected for electrical flow, explicitly losing logical direction (audit negative current separately). Unit current injected at RH endpoint, all initial wire conductances equal to one. Solve grounded Kirchhoff equations using diagonal-preconditioned CG (rtol 1e-9); after each solve update conductance C <- (C+abs(I))/2. No path ranking, no selected branch, no imposed deletion threshold. Five solves executed.

| Solve | CG iterations | Kirchhoff residual L2 | Effective current wire count | Float zero wires | Declarations omitted by nonzero-current node support |
|---:|---:|---:|---:|---:|---:|
|0|32|4.58e-10|65.22325|18|0|
|1|31|5.38e-10|65.20775|11|0|
|2|31|4.43e-10|65.16850|10|0|
|3|30|5.85e-10|65.06640|13|0|
|4|30|6.66e-10|64.81174|16|0|

Effective wire count = (sum abs(I))^2/sum I^2, a concentration statistic, NOT count of selected or necessary wires. Sink current final 0.9999999994752867; 4628384 final currents negative relative to directed proof edges. Actual program reported completion after about 32.44 s including parsing. The command wrapper subsequently reported timeout but the complete results JSON and DONE log were present. No claim of convergence of adaptive dynamics after five solves. Initial/final effective resistances 0.3385652379 and 0.9601765128 in model units; not mathematical proof resistance.

## Interpretation
The electrical model develops concentrated current but does not isolate a proof path or certify dispensability of any declaration. Exact floating zero currents are not exact symbolic identities. In particular, the final node support contains every original reachable declaration, and reverse current cannot be interpreted as a valid directed deduction. No Lean replay, no mathematical deletion, no evidence for a 50% compression. The baseline is unchanged. An autonomous URT proof selector would need an actual mapping between its selection dynamics and typed proof alternatives; no such original mapping has yet been identified. Preserve the distinction between physical and logical circuits. No worker schedule changes.

Reproduction: local /mnt/data/urt_current_flow.py, /mnt/data/urt_current_flow_results.json, /mnt/data/urt_current_flow.log. This commit records the experiment, not the local files.