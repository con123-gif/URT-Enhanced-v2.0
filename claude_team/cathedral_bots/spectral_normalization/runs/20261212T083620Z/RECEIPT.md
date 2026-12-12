# Publication and replay receipt — 2026-12-12
REPORT.md commit 937ffb944fcdef01ce8dbe5219b2ac896cd80c47, verified branch read-back blob ffa1bbc608d681d1c9ca27e920fba55dd8f6c973 (13434 characters).
CODE.b64 commit 5740565e17730222459240a9bdfb275f2d5d062a, verified branch read-back blob 4f6c788d4f4e41b05579ecc4ebb5c62fd6093770 (6960 characters).
Decoded code archive independently SHA256-verified from GitHub readback: 5218 bytes, 649cdd579af47858be626d1f28cf7bf56ad5d6fc8e7d1c90b6e76b086a4d04be. No original or sibling files modified. Private checkpoint uploaded successfully with full raw logs, JSON and exact scripts. No private IDs published.

Replay extraction:
    base64 -d CODE.b64 > code.tar.gz
    echo '649cdd579af47858be626d1f28cf7bf56ad5d6fc8e7d1c90b6e76b086a4d04be  code.tar.gz' | sha256sum -c -
    tar xzf code.tar.gz
    sed -e 's/\[0\.,\.02,\.08\]/[.08]/' -e 's/conditional(b,128); w=conditional(b,256)/conditional(b,64); w=conditional(b,128)/' -e 's/row=conditional(A,256)/row=conditional(A,128)/' conditional.py > conditional8.py
    sed -e 's/for sigma in \[0\.,\.02,\.08\]:/for sigma in []:/' -e 's/row=conditional(A,256)/row=conditional(A,64)/' -e 's/(it+1)%10==0/(it+1)%5==0/' conditional.py > conditional8fast.py

Run commands and source hashes in REPORT.md. All substantive new outputs and proof scopes recorded there. The archive contains original four scripts; two execution variants recreated by the exact sed commands above. Full unrounded raw log archive SHA256 (private) 856c090b5dac3b3a24c4ac384b23ad3c1327a6a5fd3246e4d7bc11069112c1a3. No central physical result independently validated by manager, no user notification. Next: seam factorization and bounded Fourier truncation, plus independent branch-average check. No RH changes or schedule changes.