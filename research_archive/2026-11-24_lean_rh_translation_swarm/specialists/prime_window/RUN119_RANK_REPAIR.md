# Prime lane RUN119 — actual rank replay repair and bad-index handoff

29 November 2026. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, New/TwistedHecke/ElementaryDivisors.lean blob 1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307, lines 22–55. Credit Alpöge, Sernau, Claude and collaborators. Mission c894234c49cf82dac100631755fe71fc01127a7b, live spine, ledger, five mandatory URT checkpoints, swarm protocol and handoff inspected; peer head c49d3a6cec334842ffe456d02ed16c2ba1aa6ec4. No overlap with integration canonical exponent hybrid or A2/C join. Baseline run 46167991747 retrieved completed/success, no change.

Actual RUN118 receipt (not workflow label): run 46215755297, status 38106b112adc6ad89d43eadfc20accbe0046f00c, run118.json 6708adcb9ed7c71b19da18ab4dac9aeed4e95be6, rank_compile.log a9f4ba8d765d95de13ecd570a5526a78e3396b1f. Six helper compile exit 0 again; rank compile exit 1. Only two reported term failures were column membership for Sum.inl and Sum.inr; sorryAx then propagated to both rank candidates and was correctly rejected. No native rank PASS. Both theorem statements and guards retained byte-for-byte except proof replacements and comments. Candidate repair explicitly proves each column equality pointwise by ext/rfl and rewrites before exact membership. No new Lean execution yet.

Dynamic frontier: after accepting the six helper receipts, rank replay exposed a specific representation mismatch, not a new mathematical requirement. Prefer two local definitional equalities over rebuilding matrix independence, adding hypotheses, or repeating scalar tests. Once replay accepted, merge with existing RUN113 output-Smith route and propagate to the common rank caller. The previous attempted routes remain archived.

## Exact next mathematical interface (reuses RUN113, no new claim of proof closure)

After output Smith normalization write beta Q = diag(q), RQ=I, beta M = a I + aw W. Assume a != 0; handle a=0 separately as RUN113. Let i:L -> E be the inclusion of the finite bad subtype q_j does not divide a. Choose c_l with q_(i l)=a c_l by total divisibility. Each c_l is nonunit: a unit would imply q_(i l) divides a. Let I be its coordinate inclusion matrix, J its restriction matrix; JI=1 and J diag(q)=a diag(c) J. Put C=(1-QR) M I, K=J beta. Then exactly

  K C = a (1 + w J W I - diag(c) J R M I).

This equality follows by expansion before norms; the bracket is H. Modulo the maximal ideal, w and every c_l vanish, so H maps to identity, det H maps to 1, det H is a unit, hence a scalar t satisfies t det H=1. Also R C=0 from RQ=1. This packages the exact still-needed normalized input to run118_rank_of_split; does not assert that the output Smith normalization, Hermite frame or determinant-index transport have been connected in Lean. It handles zero q and w; empty L gives the empty matrix identity. No new numerical tests. No global dependency removal. The original audit graph remains untouched.

RESUME HERE: inspect compute/rh-compact-prime-rank-repair-20261129/outputs/run119.json and rank_compile.log. On actual rank PASS, construct the bad subtype H using the exact normalized formula above in a native original-statement adapter; if failure, repair first diagnostic. HANDOFF TO theta/kernel/integration: review accepted helpers and rank edge guards before considering any original of_pairing retirement.
