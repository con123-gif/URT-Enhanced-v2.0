## Gateway reliability tests — 2026-12-01

Executed Python 3.13.5 and Git 2.47.3 locally, using disposable local bare repositories. Baseline gateway.py was reproduced byte-for-byte (Git blob 0d172ad4c16a9900fcac9646a72b8c7b67f1334c). After the patch:

```
test_conflict_preserves_both (test_gateway_git.GitWritebackTest.test_conflict_preserves_both) ... ok
test_duplicate_no_second_commit (test_gateway_git.GitWritebackTest.test_duplicate_no_second_commit) ... ok
test_writeback (test_gateway_git.GitWritebackTest.test_writeback) ... ok
test_old_checkpoint (test_gateway_git.RecoveryTest.test_old_checkpoint) ... ok
test_symmetric (test_gateway_git.RecoveryTest.test_symmetric) ... ok

----------------------------------------------------------------------
Ran 5 tests in 0.656s

OK
```

Tested blob hashes: gateway.py 9fb29326c55bf4dbed23ec1a3509a9568edbed9c; gateway_git.py 923813ae3c2f19f64eed6a81729d868b06f788ad; test_gateway_git.py 90e52e367ee99452042b34e3768b6b5831b25f05. This is an actual local Git push/remote readback test, not an automated manager run or external provider test. No full production archive scan was performed.
