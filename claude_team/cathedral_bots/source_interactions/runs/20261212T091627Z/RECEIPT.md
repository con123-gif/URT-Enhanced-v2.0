# Publication and replay receipt
All three executed scripts read back from newtons-cathedral with Git blob SHA matching the local executed file exactly. Report commit d5381789643f0cc1ae5ba1c87fb6c72afc5ca0e6. Code commits 0becfc6974ddc743033ce707feb61a2c57d994c6 (zero_modes.py), e0a557dab0636ff31e9cc2793f6a1e5ee91d48ec (transport.py), 443e1713c96a16fe7636a98efb25ae3dfe59d2b9 (support.py). Stdout commits 05070ad73de43a5d1ca18d09da69d1812c7e3fab and df4df82da3a229cff84f3a40646729a58f461077, exact matching blobs. Initial support.log had a transcription difference in repeated interval digits; preserved append-only, use support_verified.log instead (commit 1e2d83ecdffec9e957be620eea17e6509ebc9bd1; exact matching blob). No historical files overwritten. Private checkpoint saved successfully.

Run with Python3 and numpy scipy sympy mpmath networkx:
```sh
export OPENBLAS_NUM_THREADS=1
NOV7=research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py
Q125=research_archive/2026-11-15_q125_native_hidden_charged_join/Q125_NATIVE_WEDGE_CHARGED_COUPLING.py
RUN=claude_team/cathedral_bots/source_interactions/runs/20261212T091627Z
python "$RUN/support.py" "$NOV7"
python "$RUN/transport.py" "$NOV7"
python "$RUN/zero_modes.py" "$Q125"
```
Original imports required; see REPORT.md for source hashes, scope, proofs and precise next test. No independent manager validation yet; no physical Gate B closure. All diagnostics used no fitted inputs. Actual elapsed to last calculation 9 min 40 sec; further proof preparation, private backup and verified publication performed without idle padding. Active time not metered separately. No schedule or RH changes.

SHA256 of actual files:
```
8ff492b3f245fb45c6e2734dec30a9c794c2ee54017bbb16f5f38c7e76f7fbe2  support.py
1207655ce148a58841aefd6e0a4fac600d94238954c9622ba0582efc3946a93e  transport.py
ec4ae78262e7094cb0deb7d5435b0c9d63a699f86104c9f5affaa4b19d99ed99  zero_modes.py
fee5bd99926d01abe92c2e2237dfe66455ad0b0854fb3c61a40c32a04c79cac2  support_verified.log
fe4ab249195c015f74a5ddfbcc5d7a9d60fb8a35bfb5c8c925c11422e801919e  transport.log
720c76d5ec7585bd6b367399fa4e9f565a406e4c66575b71e81c1cc2f4c01731  zero_modes.log
```
