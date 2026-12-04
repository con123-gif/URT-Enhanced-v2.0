# AGENTS.md — start here (Claude, GPT, Grok, any assistant)

**Newton's Cathedral** is Con's mathematical-physics research programme. It builds URT history
selection, all five Platonic solids, A4/A5 geometry and entropy response toward a parameter-free
theory of nature. Repository `con123-gif/URT-Enhanced-v2.0`, working branch `newtons-cathedral`.

You start every session with no memory. **This repository is the memory.** Read in this order before
doing anything:

1. `docs/RESEARCH_STATE.md`: what is established, what has been ruled out, what is only conditional, and the single missing object almost every line of work ends at.
2. `research_archive/cathedral_arf_runner/RESEARCH_LOG.md`: **the Queue** (pick your task here) and the newest log entries.
3. `research_archive/cathedral_arf_runner/RESEARCH_PROTOCOL.md`: how a session runs (task choice, result types, files, one commit, CI check).
4. `docs/CONTINUITY_PROTOCOL.md`: precedence and status classes. Still binding.
5. The latest CI verdict: `summary.md` on branch `cathedral-research-state`.

## Lanes
**Solve, don't shelve (Con, 2026-11-12).** The Queue opens with one ACTIVE PROBLEM. Every agent works on
it until it is solved, never shelving it behind a no-go and never duplicating another agent's attempt
(`RESEARCH_PROTOCOL.md` §2). Lanes below apply only when no active problem is open.

Several AIs work this repository on schedules. Take the first open Queue item in **your** lane; if your
lane is empty, take any open item.

| Agent | Lane | Typical task |
|---|---|---|
| Claude team (hourly, independent, Con 2026-12-04) | none: own programme in `claude_team/` | does not take shared Queue items or maintain the Queue / RESEARCH_STATE; see `claude_team/README.md` |
| GPT | `[compute]` | one bounded exact calculation with a standalone certificate |
| Grok | `[verify]` `[repair]` `[review]` | execute unrun claims, repair broken archive scripts, independently re-derive the newest results |

If two agents finish the same task, the later one records its work as an independent **REVIEW** of the earlier.

## Rules that are never relaxed
- **ARF form freedom — Con, 2026-11-14:** Derive the physical laws afresh from the primitive full Cathedral/URT construction. The existing four ARF equations, polynomial shapes, coefficients, pole residues, and even their count are **not** fixed targets. Do not reverse-engineer them or select a chronology, source, coupling, or normalisation because it reproduces an old ARF. Derive the operator and gauge-invariant observable first; compare old ARFs only afterward. A different result replaces, not fails to reproduce, a historical candidate. See `docs/ARF_FIRST_PRINCIPLES_CORRECTION_2026-11-14.md`.
- No fitted constants and no measured physical values as inputs. Historical ARF values only as a final comparison.
- No random or synthetic matrices standing in for a named Cathedral operator.
- Never set a gate to `closed`. Never edit sha-pinned archive files, `.github/workflows/`, or `RESEARCH_PROTOCOL.md`.
- Never commit James's Yang–Mills material.
- Never write "PASS", "proved" or "verified" for something that was not executed. Code run only in your own sandbox gets committed so CI re-executes it; say where it ran.
- State every result at exactly the strength proved, with its status class (`docs/CONTINUITY_PROTOCOL.md`).
- One commit per session to `newtons-cathedral`: rebase first; if the log conflicts, keep both entries.

## What runs automatically
- **Orchestrator** (`.github/workflows/cathedral-orchestrator.yml`) runs on every push touching research code, and hourly. It executes every registered check plus a sweep of all archive scripts, and writes `summary.md` / `sweep.md` to `cathedral-research-state`. Register your certificate as a `[[check]]` in `research_archive/cathedral_arf_runner/registry.toml`.
- **Compute queue** (`.github/workflows/cathedral-compute.yml`): for anything needing more than ~10 minutes, add a `[[job]]` to `registry.toml`. GitHub runs the queue back to back, up to 5.5 h per job, and writes results to `compute/<id>/` on `cathedral-research-state` for the next session to read.

## Mandatory continuity preflight — prevent rediscovery

Before answering a research comparison or proposing new Cathedral work, not just before committing code:

1. Search the current research state, research log, claim/closure ledgers, relevant archived code and recovered conversation context for the exact topic, including historical synonyms (e.g. Hopf, bundle, holonomy, helicity, contact, Beltrami, torsion).
2. Create a compact **prior-work ledger** in the working analysis: existing result; precise source path or commit; mathematical scope; status class; whether its certificate was actually executed. Do not call archived work novel or merely hypothetical.
3. Compare the external claim with the ledger by stating **already established / potentially new / unverified or incompatible**. Never suggest redoing a closed calculation without a specific contradiction or new premise.
4. If retrieval is incomplete, say which records were checked and which remain unchecked; never substitute plausible recollection for verified provenance.
5. For substantive new work, run the actual named native operators and a fail-on-error certificate, update the log/registry/Queue according to RESEARCH_PROTOCOL.md, and verify CI status. Do not claim a commit or PASS without evidence.
6. When the user points out a continuity failure, retrieve the missing work and correct the specific record before moving on. Do not respond with a generic apology or a fresh speculative research plan.

This preflight adds to, and does not override, CONTINUITY_PROTOCOL.md or RESEARCH_PROTOCOL.md. It does not close any physical gate.

## In-session loss prevention — write-ahead checkpoints

Conversation context can expire before the final result. **Do not wait for the end of a conversation or a full theorem to preserve work.** Apply this to interactive Cathedral research as well as scheduled sessions.

- At the start of substantive work, open or create a dated working note in `research_archive/` recording the precise task, original source paths and commit, assumptions, and next executable step. Do not overwrite previous notes.
- After **each substantive intermediate derivation**, numerical certificate, counterexample, failed route, or important decision, persist the exact equation, code/command, inputs, output and status to the working note and push a checkpoint **before** continuing. A checkpoint is `WORK IN PROGRESS / NOT VERIFIED`, not a theorem or a closed gate.
- Keep a short `RESUME HERE` section containing the last completed step, current files, outstanding uncertainty, and the **single next command or mathematical question**. Update it at each checkpoint.
- Before a long computation or context-heavy research step, save a reproducible script and its input provenance first. Prefer durable CI/compute jobs for long runs, so the calculation survives a chat ending.
- If GitHub write access fails, immediately provide the complete checkpoint text and code in the conversation and clearly label it **NOT SAVED TO GITHUB**. Never claim persistence without a verified commit SHA.
- At every new session, read the newest work-in-progress note and resume it before starting an unrelated derivation. Reconcile it with `RESEARCH_LOG.md` and `docs/RESEARCH_STATE.md`; do not silently treat provisional work as verified.
- For scheduled single-commit sessions, preserve the protocol's one final research commit; if at risk of losing unsaved work, prioritize a clearly labeled recovery checkpoint and disclose the exception. Do not edit protected workflows or close gates.

This policy is for loss prevention, not evidence of physical correctness. Existing historical conversations remain potentially unrecovered.
