# Verified publication and reproduction receipt

Report commit e196623ce15d92852b7cc906f32459ea90ce7ae6 (branch readback matched).
Replay parts 00–04 commits:
- 09f958a652a26b4460c3c896c422ef5ef259a873
- 964ab94aeb23b06aeff3408f321aaa4eae0e8c36
- 352160f3288f71f3e4a543e065431f2cb805b3be
- dede728a03c004f163965c33bdfdb0a0a5d8ace7
- 5755235ab98966f952a22b543c72c765a0b06c62

Each file read back from the branch and exactly matched the submitted 76-column base64 text; 80+80+80+80+42 lines. The locally verified original decoded archive SHA256 is ff624816b1c5583773e0669e47d73366ccbffbfd151251a489a12dd2a64d9321; wrapped text SHA256 is 6b0d0067b75c2fdcfb40e1d1b7e5f035a6edf132323b06772fd3825f720b142c. Exact original report in archive SHA256 b7f276d2858ef0485a3837257b15bb910583af5ab90eab436ad82502e781bed0 (the separately readable report was retrieved through text extraction; archive is byte-exact).

In a clean directory, download all five replay.part0*.b64 files and run:
```sh
cat replay.part0*.b64 | base64 -d > replay.tar.xz
echo 'ff624816b1c5583773e0669e47d73366ccbffbfd151251a489a12dd2a64d9321  replay.tar.xz' | sha256sum -c
tar -xJf replay.tar.xz
sha256sum -c SHA256SUMS
# obtain pinned public NOV7 file at commit/path in REPORT.md as nov7.py
sh REPRODUCE.sh
```
Correction: previous private checkpoint manifest checks actually returned 13/13 lines OK (11 main and 2 extra), not 12/12 as transcribed in REPORT. No physical promotion or independent manager validation. J1-SCREW-GAUSS, J1-CLOCK-XY and J1-FIXED-PHASE-NORMAL queued for review. The last-executable wall proxy 553s is below 600s; total proof/publication wall exceeded 600s, active-only time unavailable. No idle padding, no schedule changes, no RH work.
