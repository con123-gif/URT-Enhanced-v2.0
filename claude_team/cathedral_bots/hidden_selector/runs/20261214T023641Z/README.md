# Replay and review handoff
This is an append-only conditional mathematical checkpoint, not physical gate closure. Read REPORT.md first.

Decode the public replay (no private source bytes in archive):
```sh
base64 -d REPLAY.b64.txt > replay.tar.xz
echo '5e0881e4d5f9ca0435334d4eb91bb889bf0358d068a8d3ffd0356836172e7211  replay.tar.xz' | sha256sum -c -
mkdir -p replay && tar -xJf replay.tar.xz -C replay
cd replay
sha256sum -c SHA256SUMS
```
Obtain the pinned public NOV7 source as nov7.py using provenance in REPORT.md. Follow its reproduction commands. The archive contains executable source, exact rational checks, and full numerical stdout.

Verified branch readback:
- REPORT.md commit db96e5ec09f78c52fa9faf2859fe5801b881a5a7; blob 916a51231703be51d0328e6f84d8267ea0fd46bc.
- REPLAY.b64.txt commit 5913f0aeffcf7621cd0ec4a6cf50d3708ab6f1a4; blob be24af2f8f303087dc0f6aa97235ae91dec2b2b7.

Review queue: H1-CROSSED-CHARGED-03 (H/E, checker V, input B/J): reproduce exact Wick, charge tilt and number contractions; extend pair-optimal displacement with residual hidden polynomial modes, establish controlled spectral errors, then use a physically specified preparation and clock for reverse/escape kinetics. H2-COMMON-RESERVOIR (H/T/G/J, checker V): test size/total-flux and event/BKM measures, derive native throat boundary conditions and predict response with no inserted rail. All numerical values are model outputs, not measured data. No independent physical breakthrough verified.
