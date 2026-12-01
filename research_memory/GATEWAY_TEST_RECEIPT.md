Local execution on 2026-12-01, Python unittest in a temporary working directory:

```
test_conflicts (test_gateway.GatewayTest.test_conflicts) ... ok
test_inbox (test_gateway.GatewayTest.test_inbox) ... ok
test_recovery (test_gateway.GatewayTest.test_recovery) ... ok
test_release (test_gateway.GatewayTest.test_release) ... ok
test_wrong_worker (test_gateway.GatewayTest.test_wrong_worker) ... ok

----------------------------------------------------------------------
Ran 5 tests in 0.002s

OK
```

Local Git blob SHA gateway.py: 0d172ad4c16a9900fcac9646a72b8c7b67f1334c; test_gateway.py: 4efc5c3869323645bbb993dc22c9360725915749. These tests cover pure local state transitions, not network delivery, identity or concurrent remote updates.
