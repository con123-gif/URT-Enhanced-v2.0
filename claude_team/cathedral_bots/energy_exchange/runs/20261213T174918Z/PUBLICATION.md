# Publication and reproduction receipt

- REPORT.md commit 5afb2414dadac12ea42cb7bb5bb398e66a2b419e, Git blob eb44788be8793506d691840731033f87e04629d8, 17081 bytes. Exact readback and independent local blob match.
- replay.tar.xz.b64 commit 706c4254bdb2340c62aa7fab02fc4c57807aa5ad, Git blob 61581b1d2c2c9ea1b55cde7c652080221d6a9beb, 23384 bytes. Exact readback and independent local blob match.

From this run directory:
```sh
base64 -d replay.tar.xz.b64 > replay.tar.xz
echo '4cfb49f752676f734c3e6b7f451e96986b3b1eec68d4aa6adc1acc046b21eb72  replay.tar.xz' | sha256sum -c
mkdir replay
tar -xJf replay.tar.xz -C replay
cd replay
```
Use the public pinned NOV7 source and the commands in REPORT.md. Archive includes code, first and second incomplete integration logs, all three completed early trajectories and slow-equilibrium trajectories, mixed-charge rank and inverse-polarization output, weighted-virial stress and charged equilibrium EOS. Initial long full ODE run timed out; separate slow closure is explicitly a different limiting model. Private unique checkpoint, report and replay copy uploaded successfully; no private source material or private identifiers included in publication. Substantive elapsed wall proxy 619 seconds; active minutes and constructive fraction not independently metered. No padding. No physical gate closure or independent manager reproduction, no changes to schedules or RH archives.
