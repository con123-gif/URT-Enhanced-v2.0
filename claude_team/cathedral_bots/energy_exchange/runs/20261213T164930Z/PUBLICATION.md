# Publication receipt and reproduction

REPORT.md: commit 80adda089aba1d495a2f70b801e4773ec55e07c7, blob f60f5252ddb6bdc0a4faeac12610a0bcd13cc726. Exact readback verified.

The executed code and stdout (including two superseded failed exact Hopf attempts) are preserved in four append-only base64 parts. All parts read back exactly; each returned Git blob hash independently matches the corresponding locally generated chunk.

| Part | Length | Commit | Git blob |
|---|---:|---|---|
|00|6000|839f57680f58809d9790b43e970cb4a2c5147788|15bf91eae54ccd996c772667c5a45abc91f2f318|
|01|6000|6096e33b7461c66c9c4ea954581d6f2f8b634397|9a2a82b5e49afac18739159a676cea77bd946ebb|
|02|6000|80201a19e4cf5a7259d15813000a0453279e240e|708a495ed95f5d02e8ca885b757ec386401f73c1|
|03|5688|4c7622c84a3c32abd1f9153301d4788d6aa7ac08|95b72dbab735405aceba31fbf37a73fd137ba577|

From this directory:

```sh
cat replay.b64.part00 replay.b64.part01 replay.b64.part02 replay.b64.part03 | base64 -d > replay.tar.xz
echo '91d57f6a05930cbf5df3af8bae2b58638b27821fc0f9a87092a0ebad90efd927  replay.tar.xz' | sha256sum -c
mkdir replay
tar -xJf replay.tar.xz -C replay
cd replay
```

Use the pinned public NOV7 source and commands in REPORT.md. Archive size 17764 bytes. Contents: oriented.py/out, hopf.py/out, exact_hopf.py/out, exact_hopf_initial_failure.out, exact_hopf_timeout.out, kinetic_orient.py, kinetic.out, odd_uv.py/out. No original private packages or private identifiers published.

Private checkpoint upload succeeded. No changes to original sources, state ledger, schedules or RH archives. Candidate conditional mathematics and numerical results only; manager review outstanding. Substantive calculation elapsed proxy 454 seconds, below ten-minute active target; actual active time not independently metered, no padding. Proof, packaging and verified publication followed. Independent next step: native orientation degree and closed collision/stress derivation per report register. No physical gate closure.
