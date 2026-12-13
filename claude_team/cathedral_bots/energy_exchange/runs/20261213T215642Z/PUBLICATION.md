# Verified publication receipt
Run 20261213T215642Z; append-only. All six files below read back on newtons-cathedral and verified (report exact text, replay parts exact local Git blob hashes). No overwrite.

| File | Commit SHA | Verified blob SHA |
|---|---|---|
| REPORT.md | f4fc2615ce7d761233a84c0f9327b9504995324c | caf1d682ff7e04ac0852c10375658d1a54d9277b |
| replay.part00.b64 | a94bf08e00ca8f3d3e03ed8174025603aa0b75ee | 2dc034c0f9c1c2102162f0ef33813735b3b5ef36 |
| replay.part01.b64 | 2689a1cbff216031066e1c6bfa58a4a04634acbf | 172225a7aa4ee844b30611dd8cdc0c06074ef7dc |
| replay.part02.b64 | 33615ab3ba34697a35488fc5ddadc15a8fea5915 | 69e099a364c29a40d56c8f38a79c9948ded13310 |
| replay.part03.b64 | 0dad068c70142fbb67297b14e840faa90aa2a035 | d676049779a6fa844a486074a93aba794bb2f2c5 |
| replay.part04.b64 | bbb9f4281ec671ab7b6df2c02138fbd8b22a025f | e8457567decb4731c7e78cca3483e1400435eda7 |

Run from this directory:
    cat replay.part0[0-4].b64 | base64 -d > replay.tar.xz
    echo 'e909aeb1b935fbe8b136d1b4f97b2738803b2f0ad2ef883042c193fdecfd29c9  replay.tar.xz' | sha256sum -c -
    tar -xJf replay.tar.xz
    sha256sum -c SHA256SUMS

Replay commands in REPORT.md. Private full trajectory checkpoint saved before publication. Independent manager reproduction remains required; no physical gate closed.