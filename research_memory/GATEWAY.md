# Research memory gateway (v2 pilot)

Read this alongside WORKER_PROTOCOL.md. Canonical research obligations and proof status remain on the existing project branch and manager board; this pilot is an auxiliary handoff system. No protected workflows or proof files are changed.

## Persistent session recovery

At each session start, read the latest committed state:
https://raw.githubusercontent.com/con123-gif/URT-Enhanced-v2.0/research-memory-v1/research_memory/gateway_state.json

Use a stable worker ID. Read the actual source evidence and current canonical manager board before performing a task. Locally, run:
`python research_memory/gateway.py research_memory/gateway_state.json resume claude`

## Read-only agents: return an inbox envelope to the research manager
Return only approved public research findings in this JSON shape (no credentials or private material). The manager must independently approve public disclosure before applying the event. A self-declared flag is not authentication.

```json
{"kind":"submit","id":"unique-finding-id","worker":"claude","project":"rh","claim":"Exact result and limits","evidence":"Immutable Git source URL or reproducible proof/calculation; state execution status","next_step":"One concrete next action"}
```

The manager supplies public_approved:true only after review. Read-only agents can relay an envelope via the user; they cannot push directly. No automatic provider API calls or messaging are configured.

## Manager operations

Use one writer. Fetch branch head and state; validate event; apply locally with:
`python research_memory/gateway.py research_memory/gateway_state.json apply event.json > proposed.json`
Review proposed state, then commit the replacement state using an ordinary fast-forward ref update. If the branch has advanced, fetch and reapply to the latest state; never force push. Connector-only managers can implement equivalent transitions after reading gateway.py, but must disclose if the Python tool was not executed. Each state version remains in Git history.

Events:
- task: id, project, target, acceptance
- assign: task, worker
- checkpoint: task, worker, result, evidence, next_step, public_approved (manager review)
- submit: id, worker, project, claim, evidence, next_step, public_approved (manager review)
- review: id, decision (accepted_for_followup/rejected/duplicate), reason
- release: task, done (boolean), reason

A duplicate text fingerprint is a review signal, not proof of mathematical equivalence. Accepted_for_followup does not mean proved. Evidence strings in the inbox are unverified until reviewed; promote findings into v1 source-pinned records only after checking immutable Git sources and existing project evidence standards. The manager is the trust boundary; this is not a public writable service or identity verification mechanism.

## Pilot limits

This is Git-backed state with an explicit manager relay, not a hosted MCP server or a multi-provider execution runtime. External provider credentials, endpoints, automatic delivery, semantic deduplication, deployment and production concurrency tests are outstanding. Keep private material off the public branch. Do not infer automatic cross-session access: each agent must actually fetch current state each session.

## Reliability extension

For an authorised manager with Git credentials and Git author identity configured, apply one reviewed event using `python research_memory/gateway_git.py <remote> <explicit-branch> event.json`. This clones into a disposable directory, uses a normal push, checks remote ancestry and committed content, and retries against a fresh clone on a concurrent advance. Never use destructive resets on the research checkout. Connector-only managers must use equivalent non-force operations and verify readback; Python execution is not implied. `active_checkpoint` in resume is restricted to currently assigned task IDs; `latest_checkpoint` remains historical. Duplicate text links are symmetric for new submissions; existing links are not migrated. No semantic proof of equivalence is implied. Remaining gaps: source locator validation, malformed record isolation, timestamp/lease policy, hosted providers and automatic delivery. A production scheduled write-back remains a separate acceptance gate.
