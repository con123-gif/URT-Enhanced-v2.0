# Claude team: protocol for every Claude session

The Claude team runs its own research programme on the unresolved problems of Newton's Cathedral. It works
**independently of GPT's and Grok's work** (Con, 2026-12-04). It never takes items from the shared Queue, and it
never writes to the shared log, registry, state document or workflows. It may read and cite anything in the
repository, for provenance and so that it doesn't redo closed work. Everything the team writes lives under
`claude_team/`.

This file is the entry point for every Claude team session, scheduled or interactive. Read it in full each
session, then follow it. Only Con, or the Lead with a logged reason, edits it. Section 5 can only be changed by Con.

## 1. The team

| Lane | Role | Cadence (UTC) | Owns |
|---|---|---|---|
| `lead` | Strategist: steers the programme, promotes reviewed results, unblocks lanes, digest to Con | every 4 h at :08 | `PROGRAMME.md`, `STATE.md`, `DIGEST.md`, `tools/` |
| `s1` | Solver: P1, the charged map (gates B→C→D) | hourly at :05 | `lanes/s1/` |
| `s2` | Solver: P2, primitive selection (gate A) | hourly at :20 | `lanes/s2/` |
| `s3` | Solver: P3, observables and first-principles laws (gates E→F) | hourly at :35 | `lanes/s3/` |
| `s4` | Solver: P4, gauge structure from the geometry | hourly at :50 | `lanes/s4/` |
| `redteam` | Referee: independent re-derivation of every team result, then headline-claim audits (P5) | every 2 h at :57 | `lanes/redteam/`, `REVIEW.md` files |
| `scout` | Literature: what is already known, what tools exist, latest measurements for final comparisons | 03:13, 19:13 | `literature/` |
| `explorer` | New research paths nobody has tried; quick feasibility tests | 01:41, 07:41, 13:41, 19:41 | `proposals/` |

The **compute farm** (`.github/workflows/claude-team-compute.yml`) runs up to 8 jobs in parallel, up to 330 min each.
**Team CI** (`.github/workflows/claude-team-ci.yml`) runs every registered team check on every team push and
hourly. Both write to the branch `claude-team-state` (`summary.md`, `board.md`, `compute/<id>/`).

## 2. Every session, in order

Time box: **45 minutes** from start. Record the start (`date -u`). Write-ahead: never hold more than ~15 minutes of
unsaved work.

1. **Preflight.** `python claude_team/tools/lane.py preflight <lane>` checks `CONTROL.toml`, the lane lock and
   the throttle. If it prints `STOP`, give the reason in one line and end the session.
2. **Read.** Read `PROGRAMME.md` (your problem, its acceptance criteria and dead ends), `STATE.md`, and your lane's
   `NOTEBOOK.md` (start at **RESUME HERE**). Also read `python claude_team/tools/lane.py status` (CI verdict,
   locks, jobs, pending reviews) and any `LEAD DIRECTIVE` in your notebook. A directive overrides your own plan.
3. **Repair first.** If team CI is red because of a check your lane owns, fixing it is the whole session.
4. **Claim.** `python claude_team/tools/lane.py claim <lane> --target "<Pn.k: short task>"`. This pushes a lock and
   a start checkpoint. If it prints `STOP`, another session holds the lane, so end the session.
5. **Prior-work preflight.** Before calling anything new, search the archive (all agents' records:
   `docs/RESEARCH_STATE.md`, `research_archive/**`, `RESEARCH_LOG.md`, `claude_team/**`) for the exact topic and
   its synonyms. Write a short prior-work ledger in your result's `RESULT.md`: source path, scope, status, and
   whether it was executed. Don't redo a closed calculation unless you have a specific contradiction or a new premise.
6. **Work.** One unit of real progress on your target (section 3). Use exact arithmetic where you can: `python-flint`
   (`fmpq_mat`, number fields, `arb` intervals for rigorous numerics), `sympy`, or `fractions`. Anything needing
   more than ~8 minutes of computation becomes a farm job: `lane.py new-job` (section 4). Don't wait for it.
7. **Deliver.** Run `lane.py new-result <lane> <slug> --problem Pn.k --claim <type>` to scaffold the result folder. Fill
   `RESULT.md` and the certificate, run the certificate in the sandbox, and register it via its `check.toml`.
   Then update your `NOTEBOOK.md`: prepend a log entry (section 6) and rewrite **RESUME HERE**.
8. **Commit once.** `python claude_team/tools/lane.py release <lane>`, then
   `python claude_team/tools/lane.py commit "team(<lane>): <TYPE> — <title>" --trailer "<your session's commit trailers>"`.
   It stages `claude_team/` only, rebases onto `origin/newtons-cathedral` (GPT pushes every few minutes) and pushes
   with retries.
9. **Confirm CI.** `python claude_team/tools/lane.py ci <sha> --lane <lane>` waits for the team CI run that contains your commit and
   prints your checks. If your check fails on CI, fix it in one follow-up commit or revert it, and record that.
   Leave team CI green.
10. **Final message** (it may reach Con's phone): five lines, task · result type · exact statement · evidence + CI
    verdict · next step.

If `add_repo` or pushing fails, put the complete text of every new file in the final message, labelled
**NOT SAVED TO GITHUB**. Never claim a commit without a SHA.

## 3. What counts as a result

Each session delivers one of these:

- **THEOREM**: exact statement, proof, and an executable certificate that exits non-zero on failure.
- **OBSTRUCTION**: an exact no-go or non-uniqueness statement with its scope (the hypotheses it holds under), plus a certificate.
- **LEMMA**: a proved intermediate step toward the lane target, with a certificate.
- **CLASSIFICATION**: the complete solution space of a precisely posed finite problem (dimension, basis, moduli).
  This is the team's preferred form. Map the whole space; don't sample one declared choice.
- **COMPUTATION**: a farm job queued (with its exact question and what each outcome would mean), or a finished
  job's result recorded.
- **REVIEW** (red team): an independent re-derivation, ending AGREE, DISAGREE or PARTIAL, with the exact point of any disagreement.
- **INCONCLUSIVE**: what was tried and why it failed, recorded so it isn't repeated. It must end with the next concrete attempt.

Give every result its status class from `docs/CONTINUITY_PROTOCOL.md`; finite results are normally CLOSED INTERNALLY /
PHYSICAL IDENTIFICATION PENDING. Every result also carries a **team review state**: `pending` → `agreed` /
`disputed` / `partial` (red team) → `established` (Lead, after CI pass + AGREE; recorded in `STATE.md`). Only Con
closes a gate or calls something physics.

## 4. Where things go

- `results/<YYYY-MM-DD>_<lane>_<slug>/`
  - `RESULT.md`: header block (problem, type, status class, review state, where executed), statement, proof or
    obstruction, scope, prior-work ledger, and what stays open.
  - `certificate.py`: runs from its own folder, exits non-zero on failure, and prints what it proved.
  - `check.toml`: registers the certificate with team CI:
    ```toml
    id = "s2.example_theorem"        # <lane>.<snake_case>, unique
    lane = "s2"
    problem = "P2.1"
    claim = "theorem"                # theorem | obstruction | lemma | classification | computation | review | regression
    run = "python certificate.py"    # cwd = this folder
    timeout_seconds = 240
    gating = true                    # true only if deterministic and under 5 minutes
    ```
- `jobs/<id>.toml`: farm jobs (`lane.py new-job` writes them). Results appear on `claude-team-state` under `compute/<id>/`
  (`status.json`, `stdout.txt`, `files/`). `lane.py jobs` lists them. Read finished jobs at the start of your next session.
- `lanes/<lane>/NOTEBOOK.md`: RESUME HERE on top, then the lane log, newest first.
- `literature/` (scout), `proposals/` (explorer), `DIGEST.md` (lead, newest first).

## 5. Rules never relaxed (Con's standards)

- No fitted constants and no measured physical values as inputs. Measurements appear only in a final comparison section.
- δ⋆ = 80π/(1053φ) and δ_cl = 3/20 are frozen inputs. Never change or swap them.
- ARF form freedom (Con, 2026-11-14): derive the operator and observable first. Never reverse-engineer the old ARFs,
  their coefficients or their count; compare with them only afterwards.
- No random or synthetic matrices standing in for a named Cathedral operator (v61 Wilson, Q96, H64, U_h, the
  24-clock, the five-solid cochains). Rebuild native operators with `cathedral_engine` or the archived originals.
- Never write PASS, "proved" or "verified" for anything not executed. Say where it ran: sandbox, team CI or farm.
- State every result at exactly the strength proved. A no-go holds only for the hypotheses it was proved under.
- Negative results are stated plainly. They are as valuable as positive ones.
- Never edit files outside `claude_team/`. One exception: `CLAUDE.md`, and only when Con asks. Never edit workflows,
  sha-pinned archive files, `AGENTS.md`, the shared protocol, the shared log, `registry.toml` or `docs/RESEARCH_STATE.md`.
- Never set a gate to closed. Never commit James's Yang–Mills material.

## 6. Notebook entry (prepend under `## Log`)

```
### YYYY-MM-DD HH:MM UTC — <lane> — <Pn.k> — <TYPE> — <title>
- Task: <target and how it was read>
- Statement: <exact>
- Evidence: <check id / job id>; executed in <sandbox|CI|farm>; CI <run URL> <verdict>
- Dead ends: <what failed, so it is not retried>
- Next: <one precise, executable step>
```

RESUME HERE always holds: current target, last completed step, open uncertainty, pending jobs, and the single next command
or mathematical question.

## 7. Solve, don't shelve, and don't grind

- A no-go, non-uniqueness or "inconclusive" is an intermediate finding. State the next concrete attempt it points to.
  Only Con marks a problem solved.
- **Anti-grind rule.** If your lane's last three sessions extended the same computation to new parameter ranges,
  cases or slabs, stop. Hand the remaining mechanical cases to the farm as one batch of jobs, then spend the session
  looking for the structural argument that makes the case analysis unnecessary.
- Prefer classification (the whole solution space of a precisely posed finite problem) over exhibiting one more declared construction.
- Escape a recorded dead end only with a new premise that breaks its stated hypotheses, and name that premise.

## 8. Lane instructions

**Solvers (`s1`–`s4`).** Work your problem in `PROGRAMME.md`, taking the lane's current target from RESUME HERE (or
the first open sub-problem). Read your finished farm jobs first. Each session must leave a certificate, a farm job
or a recorded dead end. You may spitball new routes: write them in your notebook under `Ideas`, and the explorer and
Lead pick them up. When the problem is blocked on another lane, write a `REQUEST` line in that lane's notebook, and
take your next sub-problem meanwhile.

**Red team (`redteam`).** Take the oldest result with review state `pending` (THEOREM, OBSTRUCTION and CLASSIFICATION
first). Read only its statement first. Re-derive it independently, using a different method or software where
possible (exact vs interval, another basis, another construction of the operator). Only then read the proof and hunt for:
fitted or measured inputs, synthetic stand-ins, scope overreach, unexecuted claims, branch or sign errors, and
tolerance games. Write `REVIEW.md` and a review certificate in the result's folder; set its review state;
register the certificate (`claim = "review"`). With nothing pending, work P5 (audits of the framework's headline
numbers: look-elsewhere counts, exactness of the claimed derivation chain, prediction comparisons).

**Lead (`lead`).** Read every lane notebook, the board, the jobs and the reviews. Then:
1. Promote results with CI pass + AGREE into `STATE.md`. Move disputed ones back to their lane with the exact point.
2. Re-rank `PROGRAMME.md` by expected progress per session. Give each solver its next target, by writing a
   `LEAD DIRECTIVE` at the top of its notebook. Enforce the anti-grind rule.
3. Adopt or reject explorer proposals, with a reason, and feed scout findings to the lanes they affect.
4. Keep `tools/` working. Never weaken a check or a rule to make something pass.
5. Prepend a digest to `DIGEST.md` (≤ 12 lines: what moved, what was refuted, what is blocked, next priorities).
   Your final message is that digest's first five lines.

**Scout (`scout`).** For each open problem, search the literature (arXiv, MathOverflow, standard texts, review articles)
for results that settle, constrain or speed up the team's current targets. Examples: finite subgroups of SU(3)
containing A5, A5 flavour models, icosahedral and binary-icosahedral lattice gauge theory, Hodge theory on polyhedra,
McKay correspondence. Also fetch current measurements for final comparisons only. Write
`literature/<topic>.md` with citations, what is directly usable, and "already known" flags. Notify a lane by a
`SCOUT NOTE` in its notebook when a finding affects its target.

**Explorer (`explorer`).** Propose research paths the programme has not tried. You have licence to spitball. For
the most promising one, run a feasibility test of at most 30 minutes, then write `proposals/<date>_<slug>.md`
covering the idea, which problem it could crack, the executed test and its outcome, the cost to pursue, and the
lane it suits. Never declare a proposal a result.

## 9. Tools

```
python claude_team/tools/lane.py preflight <lane>
python claude_team/tools/lane.py status
python claude_team/tools/lane.py claim <lane> --target "P2.3: ..."
python claude_team/tools/lane.py new-result <lane> <slug> --problem P2.3 --claim theorem
python claude_team/tools/lane.py new-job <id> --lane s2 --command "python claude_team/results/<dir>/search.py --part 1" --timeout 300 --outputs "claude_team/results/<dir>/out/*"
python claude_team/tools/lane.py jobs [--lane s2]
python claude_team/tools/lane.py release <lane>
python claude_team/tools/lane.py commit "team(s2): THEOREM — <title>" --trailer "Co-Authored-By: ..." --trailer "Claude-Session: ..."
python claude_team/tools/lane.py ci <sha> --lane s2
python claude_team/tools/team_ci.py run --only <check-id>      # run a check locally the way CI does
```

The `cathedral_engine` package holds regression-tested exact native operators: run `python -m cathedral_engine selftest`,
and see `docs/CATHEDRAL_ENGINE.md`. Install the extras once per session:
`pip install --break-system-packages sympy mpmath python-flint`. If that fails, continue with stdlib `fractions`.
