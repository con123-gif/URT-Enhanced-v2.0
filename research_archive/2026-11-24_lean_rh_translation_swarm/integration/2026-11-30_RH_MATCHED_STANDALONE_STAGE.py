"""Integration handoff, 30 November 2026 13:00 GMT. Prepared source-only staging.
Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude.
Manager board 42380ca8f0a600ee380a038363819fefc16078f7; mission
d659bda372380d2f4ce11ced0abb469a0bff9e64; live spine
52f97ca182b9a78a03852ad63f8ab0cffe5c88fa; ledger
9d03274548a052e1fb219ffef968a0830d88dbc5. Read five URT checkpoints.
URT RUN154 source gate d20fe5c0872e536c01cd8ad51d587d07c98a3ba3;
RUN136 scope census beeac79b38adec4cb9c865ae85ddbefaece5f0a2.
RUN133 selection-only status a9b6d389526af4d8659f2767578c148bc246e948
(rc0, 7.45s) restored all seven earlier unsafe cuts: zero accepted savings.

Actual run: direct pinned Main, New/Main, Statements, lakefile, toolchain,
manifest reads. Executed exact in-memory JS source projection/deletion,
token tests, lexical counts and two negative controls (missing/duplicate
block rejected). Main 13/8/7 -> 4/3/2, New/Main 204/178/64 -> 198/173/61
(physical/nonblank/code). The terminal and RH functional-equation adapter
text unchanged. Shared scope projection removes five code lines from BOTH
trees, not a saving; candidate removes THREE further code lines. Combined
with previously authenticated 794-file census, expected matched counts
76144 -> 76141. No complete new tree was materialized locally (git DNS
failed; Lean/Lake unavailable). This Python staging recipe is prepared,
not executed in a pinned native checkout; no fresh native PASS.

Adaptive route: all 794 modules in import closure (RUN136, RUN154) so
reject whole-module subtraction; preserve New.grh and all LongForms.
Recompute on RH-only public root; select unused GRH output adapter, not
GRH half-plane input. Exact anchor and unchanged downstream proof text
checked. Three-line gain is scope cleanup, not a deep mathematical
reduction. Do not pay a cold build solely for three lines. Existing
registry inspected, no matched standalone/comparator/census job identified;
RUN132 jobs 141439225567, 141439291679, 141446926342 all completed/success.
No registry/workflow edit or fresh dispatch; prior RUN109/RUN119 preserved.

Usage in existing authenticated runner workspace:
  python3 THIS_FILE /path/to/grh-lean /new/empty/staging-dir
Creates independent comparator and candidate trees from git archive at PIN,
checks all tracked source bytes and exact counts, writes a source manifest.
Does NOT invoke Lean or register work. In each grh-compact use the pinned
toolchain and manifest, restore only hash-compatible dependency caches.
Narrow actual build target: lake build +Main:olean (explicit module, not
the Main library or default Lib/New globs; Lake reference target syntax
https://lean-lang.org/doc/reference/latest/Build-Tools-and-Distribution/Lake/).
Both sides require genuine original Main replay: fresh local Main and
candidate New.Main artifacts, no stale .olean, no alias/alternate imported
terminal. If using RUN132 cache, verify all inputs/toolchain/package/source
and transitive import hashes; invalidate Main in both, New.Main in candidate,
and any changed dependency artifacts. If cache not authenticated, clean build
when justified by a larger reviewed subtraction. Keep original full source.

After each build, separate audit file imports Main, checks exact original
riemannHypothesis : RiemannHypothesis, expected universe parameters and
#print axioms (exactly the standard three, not merely count); run existing
constructor-inclusive graph extractor on literal riemannHypothesis in both
environments. Compare type and root closures, no missing/value/structural
edges, sorryAx, unsafe/partial, alternate terminal shortcut, or new axioms.
Check actual job exits/log/guards, hashes and source manifests; do not infer
PASS from wrapper status. Existing RUN132 graph is not an original Main
replay. No rh_scan/prune execution here. Human A1-C3 OPEN, D/E conditional.

RESUME HERE: manager/kernel review exact original-root export availability
and authenticated reusable workspace. Run source-only stage in that workspace
before considering ONE matched original/candidate replay. Batch this tiny
scope cut with a genuinely reviewed larger source subtraction if cold build
would otherwise be necessary; preserve exact same comparator. No new helper
theorems and no retirement before native audit.
"""
import hashlib
import json
from pathlib import Path
import subprocess
import sys

PIN = "72fead102f663d5c7a407964a13dc0cf9d977207"
PREFIX = "grh-compact/"
ENTRY = "theorem riemannHypothesis : RiemannHypothesis := New.zeta_zeros_on_line New.grh"
MARKER = "\ntheorem riemannZeta_eq_zero_re"
BLOCK = """\/-- Assume h: no Dirichlet L-function vanishes in Re s > 1/2 (the pole at s = 1 excepted). Then GRH
holds: for χ of any modulus, every zero of L(s, χ) with 0 < Re s < 1 has Re s = 1/2. -/
lemma New.zeros_on_line (h : DirichletLNonvanishingRightOfHalf) : DirichletLZerosOnLine :=
  fun N _ ↦ by grind [h N, Complex.one_re, Complex.sub_re, → LFunction_one_sub_eq_zero,
  Complex.ext_iff, DirichletCharacter.gammaFactor, Complex.Gammaℝ_ne_zero_of_re_pos]

""".replace("\\/", "/")

def need(ok, message):
    if not ok:
        raise ValueError(message)

def git_blob(raw):
    return hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()

def count(s):
    lines = s.splitlines()
    depth, string, code = 0, False, 0
    for line in lines:
        i, live = 0, False
        while i < len(line):
            if depth:
                if line.startswith("/-", i): depth += 1; i += 2
                elif line.startswith("-/", i): depth -= 1; i += 2
                else: i += 1
            elif string:
                live = True
                if line[i] == "\\": i += 2
                else:
                    if line[i] == '"': string = False
                    i += 1
            elif line.startswith("--", i): break
            elif line.startswith("/-", i): depth = 1; i += 2
            elif line[i] == '"': live = True; string = True; i += 1
            else: live |= not line[i].isspace(); i += 1
        code += live
    need(not depth and not string, "unclosed lexical state")
    return [len(lines), sum(bool(l.strip()) for l in lines), code]

def snapshot(root):
    data = {}
    for f in sorted((root / PREFIX / "src").rglob("*.lean")):
        raw = f.read_bytes()
        data[f.relative_to(root).as_posix()] = {
            "blob": git_blob(raw), "sha256": hashlib.sha256(raw).hexdigest(),
            "counts": count(raw.decode("utf-8"))}
    return data

def totals(m):
    return [len(m)] + [sum(v["counts"][i] for v in m.values()) for i in range(3)]

def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args])

def archive(repo, dest):
    dest.mkdir()
    with subprocess.Popen(["git", "-C", str(repo), "archive", PIN, "grh-compact"],
                          stdout=subprocess.PIPE) as proc:
        subprocess.run(["tar", "-xf", "-", "-C", str(dest)], stdin=proc.stdout, check=True)
        proc.stdout.close()
        need(proc.wait() == 0, "git archive failed")

def project(root):
    f = root / PREFIX / "src/Main.lean"
    s = f.read_bytes().decode()
    need(git_blob(s.encode()) == "a5d8389131c985a0b54ce5b0e778ee5c8126a997", "Main blob")
    need(s.count(MARKER) == 1 and ENTRY + "\n" in s, "scope anchor")
    out = s[:s.index(MARKER)]
    need(out == "import New.Main\n-- The proof is Levent Alpöge's, with Claude.\n\n" + ENTRY + "\n",
         "literal original root")
    f.write_bytes(out.encode())

def subtract(root):
    f = root / PREFIX / "src/New/Main.lean"
    s = f.read_bytes().decode()
    need(git_blob(s.encode()) == "198ed5bf26aa294898931e0649bc2b88f1389f65", "New/Main blob")
    need(s.count(BLOCK) == 1, "exact deletion anchor")
    out = s.replace(BLOCK, "", 1)
    needle = "lemma New.zeta_zeros_on_line"
    need(s[s.index(needle):] == out[out.index(needle):], "RH adapter changed")
    need("lemma New.grh" in out and "lemma New.zeros_on_line" not in out, "wrong declaration")
    f.write_bytes(out.encode())

def main():
    repo, out = map(lambda x: Path(x).resolve(), sys.argv[1:])
    need(not out.exists(), "choose a new staging directory")
    need(git(repo, "rev-parse", PIN).decode().strip() == PIN, "pin mismatch")
    tree = {}
    for row in git(repo, "ls-tree", "-r", "-z", PIN, PREFIX+"src").split(b"\0"):
        if not row: continue
        meta, name = row.split(b"\t", 1)
        if name.endswith(b".lean"):
            tree[name.decode()] = meta.split()[2].decode()
    need(len(tree) == 794, "wrong source file count")
    out.mkdir(parents=True)
    a, b = out/"comparator", out/"candidate"
    archive(repo, a); archive(repo, b)
    originals = [snapshot(a), snapshot(b)]
    for orig in originals:
        need({k:v["blob"] for k,v in orig.items()} == tree, "source identity mismatch")
        need(totals(orig) == [794,112827,95030,76149], "original census mismatch")
    project(a); project(b); subtract(b)
    am, bm = snapshot(a), snapshot(b)
    need(totals(am) == [794,112818,95025,76144], "comparator census mismatch")
    need(totals(bm) == [794,112812,95020,76141], "candidate census mismatch")
    need(set(am) == set(bm), "module set changed")
    need([k for k in am if am[k] != bm[k]] == [PREFIX+"src/New/Main.lean"],
         "unexpected matched-scope diff")
    record = {"pin":PIN, "scope":"literal original RH-only root, not GRH bundle",
              "comparator":totals(am), "candidate":totals(bm),
              "source_only":True, "native_replayed":False,
              "verified_net_reduction":False, "expected_code_delta":3,
              "comparator_manifest":am, "candidate_manifest":bm}
    (out/"source_stage.json").write_text(json.dumps(record,indent=2)+"\n")
    print("SOURCE_STAGE_ONLY", totals(am), totals(bm))

if __name__ == "__main__":
    main()
