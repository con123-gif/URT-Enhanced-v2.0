# Publication and replay receipt
Append-only source_interactions run 20261213T141416Z. No changes to original files, other workers, RH archives or schedules.

- REPORT.md commit 49ca4b3118c529c64b5731a3d4234861fc8197e4; blob 138727e412d7bfe5dcc798d76f6aa2f8c62be3e0.
- REPLAY.tar.xz.b64 commit 8f4e475054e5c6d07f554598932c10cce09b9bb7; blob f203ee11060d6ef4431f41ad623ac32a7b238fc8.
Both files fetched back on the target branch, exact string and local Git blob hashes matched.

Decode and reproduce:
```sh
base64 -d REPLAY.tar.xz.b64 > public_replay.tar.xz
echo '9fdf61196f09a864e2e64121ce1699faed1b7d47ab17deedc3bcc2969cdafa70  public_replay.tar.xz' | sha256sum -c
tar -xJf public_replay.tar.xz
sha256sum -c SHA256SUMS
# Follow REPRODUCE.md, obtaining the two pinned original sources separately.
```
Private unique checkpoint with raw derived arrays, proof, seven executable scripts, exact/numeric outputs and reproduction instructions successfully saved. Public archive contains only new worker-written scripts and outputs, no private source bytes. No physical breakthrough independently validated by manager; retain all open gates and no routine notification.
