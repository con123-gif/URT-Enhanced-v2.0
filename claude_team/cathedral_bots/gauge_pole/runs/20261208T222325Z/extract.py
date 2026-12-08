#!/usr/bin/env python3
"""Extract and verify original executed sources and logs from research_payload.txt.
Manager: reproduce both four-chain runs and assess full-circle detailed balance.
No physical gate closure. See REPORT.md after extraction.
"""
from pathlib import Path
import re,hashlib,sys
base=Path(__file__).resolve().parent
dst=Path(sys.argv[1])
dst.mkdir(parents=True,exist_ok=True)
expected={
'REPORT.md':'b29d6c364a8982d38071c67e309edb463f1edd889ab8011b66ad7ca969ada958',
'blocked.py':'b98ff3c55518f268c1c4174b1f4ce1e54d3a70f12c7a7cc82f598ea422667d5a',
'orbit.py':'961b9d275287e064ac6bae20d6da90b780eccc8e9f67999ee329324c362cbbf3',
'summarize.py':'b33d46abac40a646aa8741d73b5f331385c0794e6a3e2de0033dd3ed779e9429',
'blocked6.log':'307f20a682daad09da702bb70215df1751fef3fa3baab017967359118b5a0e65',
'orbit6.log':'8b8af98285da9665b85258afa833e58b9baeaff2704e82e3e3cbceee19231399',
'summary.log':'fe084cbd879b13704e84e9c6f893d8911dbfa3e282ea07a967047dd193a373ce',
}
s=(base/'research_payload.txt').read_text()
for n,h in expected.items():
    a=f'===== BEGIN {n} =====\n'; b=f'===== END {n} ====='
    v=s.split(a,1)[1].split(b,1)[0].encode()
    assert hashlib.sha256(v).hexdigest()==h,n
    with (dst/n).open('xb') as f:f.write(v)
print('Extracted 7 exact local-source and output files. See REPORT.md.')
