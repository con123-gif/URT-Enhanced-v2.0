# Publication verification — 20261213T184922Z

Report commit d2c71bef16221b05ce6f08262b1e1283b0a1d9c4; exact connector readback verified. All eight base64 replay parts independently read back verbatim, total 107872 base64 characters (80904 archive bytes). Original local archive SHA256: 6f04352420e03ceec919999d7929588d37e14720ea26d853b5c6abc9714c8fc3. Reassemble with `cat replay.part*.b64 | base64 -d > replay.tar.xz`; verify hash then extract and check SHA256SUMS.

- replay.part01.b64: c12faa13666e0f26482c2de36bf8e5faaa8db7ea
- replay.part02.b64: 7f58c56078ea3e83d7ca7fdc68d319d6a5851adf
- replay.part03.b64: 1d288d05556cb672fee46fced05570f89730a41e
- replay.part04.b64: 5a72e15f91bf152f3c752cb46d4f67d11ac898b3
- replay.part05.b64: 54327181bbc7df08d3f5b77f786524158e58c1d2
- replay.part06.b64: 3d91cd6b3759755560ba74b1b151554d9db586b9
- replay.part07.b64: fee70aae0653c7137620bac3b20d17d126896f5a
- replay.part08.b64: 62f2c1ee3e3cb34bd8f855ede43a0e45851747f7

A transient Library read failure on part03 was retried successfully. No remote archive execution or independent physical validation claimed. Private complete checkpoint retained. Append-only worker paths only; no RH/archive/schedule changes. See REPORT.md for model limitations and manager review handoff.
