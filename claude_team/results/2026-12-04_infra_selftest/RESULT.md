# Team infrastructure self-test: the Claude team files are well formed

- Problem: infra
- Lane: infra
- Type: REGRESSION
- Status class: n/a (infrastructure)
- Review: n/a
- Executed: sandbox 2026-12-04 (setup session); team CI on every team push and hourly
- Check: `infra.team_structure`

The certificate validates `CONTROL.toml`, every lane notebook, every `check.toml`, every job file and every `RESULT.md`
review line. A malformed file therefore turns team CI red at once, instead of silently breaking a scheduled session.
It makes no research claim.
