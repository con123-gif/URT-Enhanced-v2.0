# RUN132 source line-count comparison — separate from kernel declaration counts

29 November 2026. User requests comparison with published compact 76,000 code-line edition. Credit Alpöge, Sernau, Anthropic collaborators and Claude. Upstream pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src; Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Upstream README at https://github.com/lsernau/grh-lean/blob/main/grh-compact/README.md reports approximately 76,000 code lines, 95,000 nonblank lines including comments, 113,000 physical lines, 573 Lib files and 219 New files. Published figures are rounded, not an independently recounted exact pinned tree.

Actual accepted RUN132 https://github.com/con123-gif/URT-Enhanced-v2.0/actions/runs/46292558378, artifact 15323328748, ZIP SHA256 b71a6ae7942d5ced305ce74505821122ad4a96e7b060971e611ce1bab7dc5c68. Executed Python zipfile line counts on all 42 .lean files in this artifact. Followed ordinary import lines from Run132SameQTerminal to all 42. The source audit includes auxiliary verification code and modules imported for transport or fallback; it is whole-module build-source accounting, not a minimal declaration-source extraction. Baseline original source checkout log reads HEAD at 72fead1; no standalone pruned upstream tree was produced. The compiler input_manifest identifies 13 previous compiled modules; fetched their exact source blob identifiers using GitHub and counted each with the equivalent JS line counter. All 13 fetched successfully (two corrected transcription errors). The module import chain from C2ValueFamilyTransport includes all 13.

Counting convention: split physical lines, ignore trailing terminal newline as an extra line, nonblank = any non-whitespace; code = at least one non-whitespace character outside line comments and nested block comments, preserving ordinary double-quoted strings and escapes. Lightweight lexical counting, not a complete Lean parser or proof-term length; not guaranteed identical to the authors' undocumented code-line counting implementation. Both additional batches use the same algorithm.

| Group | Modules | Physical | Nonblank | Code |
|---|---:|---:|---:|---:|
| RUN132 artifact |42|7158|6639|3920|
| Prior compiled chain |13|1516|1377|1140|
| Total additions |55|8674|8016|5060|

Prior-chain source blobs and exact counts (physical/nonblank/code):
- C2Combined aba46120ca4118decd864f817b51bcca2bc31c19 520/473/317
- C2StandardExchange 1b945d4df64ade81cb8ccf5f345a52668afc5f7a 82/74/67
- C2DeterminantLift 052a8d386b6573cac924804cbc7640a34957b045 74/65/61
- C2DeterminantExchange acefc3125d97bd02906c555c35e46722d6a31a6b 92/85/78
- C2RealMatchingStandard 45fc666e330b42e0c38605f22e190748168e3a9d 78/70/63
- C2DeterminantClassSum 67473a75e141e04e3bed87f97e57cb5979c7bce1 186/174/169
- C2DeterminantCarrierTransport 5083aea866074ba1e52b025342752df605581c78 53/49/42
- C2DeterminantFixedLine 2bc7219f8db7e72f6cff11b4ac29c2f9a84ce261 56/47/41
- C2DeterminantWeilAction 3f9228248dd81112be16a0f6e1b79170715683f0 65/56/49
- C2DeterminantContinuousLine e70b65e517b843ab4f1ce6e438879e80463db998 81/73/65
- C2DirectRealMatching aaec88856a302d40e1e501395da463f7a0f28d50 98/88/82
- C2DirectDeterminantTransport 1c1c1a5370e06e831e900cae35cdc68cb0eebd37 67/63/56
- C2ValueFamilyTransport 7e912b212aa0a365106cca2e7a0c30a17eb65ff6 64/60/50

Retaining the entire upstream compact source and adding these whole modules gives an approximate package of 81,060 code lines (+6.7% against rounded 76k), 103,016 nonblank, 121,674 physical. This is NOT an exact count of a standalone minimal proof, nor fair comparison of the RH-only endpoint to the five-theorem GRH bundle after pruning. Exact original checkout unavailable locally: git ls-remote failed DNS, archive download blocked. No source removal credited merely because a theorem is absent from terminal graph. Existing 208027 reachable declarations metric includes Mathlib and is not LOC. RUN132 +90 net declarations vs RUN119, distinct metric.

## Reproducible counter for pinned source checkout and candidate source tree
Use exactly the same counter on both source trees, exclude Mathlib, build caches, tests, scripts, and external archived variants. Include all required non-Mathlib imports and theorem transport/elaboration code. Compare equivalent theorem statements (RH-only vs RH-only, or all five vs all five) and scope. Count source with verification guards and separately disclose excluding audit-only code if a second count is desired. Never exclude generated proof construction merely because it is metaprogram code.

```python
from pathlib import Path
def count(s):
    lines=s.splitlines()
    depth=0
    string=False
    code=0
    for l in lines:
        i=0
        live=False
        while i<len(l):
            if depth:
                if l.startswith('/-',i): depth+=1; i+=2
                elif l.startswith('-/',i): depth-=1; i+=2
                else: i+=1
            elif string:
                live=True
                if l[i]=='\\': i+=2
                elif l[i]=='"': string=False; i+=1
                else: i+=1
            elif l.startswith('--',i): break
            elif l.startswith('/-',i): depth=1; i+=2
            elif l[i]=='"': live=True; string=True; i+=1
            else: live|=not l[i].isspace(); i+=1
        code+=live
    return len(lines),sum(bool(l.strip()) for l in lines),code
def tree(root):
    files=sorted(Path(root).rglob('*.lean'))
    counts=[count(f.read_text(encoding='utf-8')) for f in files]
    return len(files),tuple(map(sum,zip(*counts)))
# In authenticated source checkout: tree('grh-compact/src')
# Then tree(candidate standalone src), using exact same counter.
```

RESUME HERE for manager/integration: in next authenticated native workspace count full pinned grh-compact/src using identical counter, then construct a standalone RH-only source tree with same theorem statement as an original RH-only comparator. Remove dead proof declarations at source level only when imports, generated definitions, type/constructor edges and required instance/tactic context are preserved. Rebuild and audit standard axioms, source counts and graph before claiming net compression. Do not edit protected workflows or launch duplicate native jobs. User's main aim remains ten-page rigorous human-readable proof; do not mistake source pruning for closing its open suppliers.
