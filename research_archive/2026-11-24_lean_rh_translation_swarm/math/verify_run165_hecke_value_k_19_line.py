#!/usr/bin/env python3
"""Verify the literal 20-to-19-line local K fallback for MATH RUN165.

No Lean executable, deep mathematical supplier, or RH proof is claimed.
"""

from __future__ import annotations

import hashlib
import re
import subprocess
from pathlib import Path


CAT = Path(__file__).resolve().parents[3]
SRC_ROOT = CAT.parent / "grh_compact_src"
REMOTE = "origin/newtons-cathedral"
PIN = "72fead102f663d5c7a407964a13dc0cf9d977207"
SOURCE_PATH = "grh-compact/src/New/Rows/HeckeValueHeight.lean"
SOURCE_SHA256 = "9ea7d2391dd74c93eecacbc9919eda761117504604238be09bb3f0125bc83f4b"
SOURCE_BLOB = "f61d2e3c521863d4f814e3338e37c4e2c2fd1f84"
RUN164_PATH = (
    "research_archive/2026-11-24_lean_rh_translation_swarm/math/"
    "2026-11-30_RUN164_HECKE_VALUE_K_EXACT_NORMALIZATION.md"
)
RUN164_SHA256 = "3de17bd9ed09a6d41062668d9eca1769056bcba803a1d3f1a55f0b8b6f798fd0"
RUN164_BLOB = "d33cbee9cbea51cfc501f99ecebbca9b666c2b51"
PATCH = Path(__file__).with_name("RUN165_HECKE_VALUE_K_19_LINE_FALLBACK.patch")

OLD = """    (by simp [b, AuxPair.b, ← hψ, c₁, c₃, twist_one_spec, div_div, mul_assoc])).imp fun Ξ ⟨E, T⟩ ↦
    ⟨T, ?_⟩"""
NEW = """    (by simp [b, AuxPair.b, ← hψ, c₁, c₃, twist_one_spec, div_div, mul_assoc])).imp fun Ξ ⟨E, T⟩ ↦ ⟨T, ?_⟩"""


def git(repo: Path, *args: str) -> bytes:
    return subprocess.check_output(["git", *args], cwd=repo)


def authenticate() -> tuple[str, str]:
    assert git(SRC_ROOT, "rev-parse", "HEAD").decode().strip() == PIN
    source = git(SRC_ROOT, "show", f"HEAD:{SOURCE_PATH}")
    assert hashlib.sha256(source).hexdigest() == SOURCE_SHA256
    assert git(SRC_ROOT, "rev-parse", f"HEAD:{SOURCE_PATH}").decode().strip() == SOURCE_BLOB

    run164 = git(CAT, "show", f"{REMOTE}:{RUN164_PATH}")
    assert hashlib.sha256(run164).hexdigest() == RUN164_SHA256
    assert git(CAT, "rev-parse", f"{REMOTE}:{RUN164_PATH}").decode().strip() == RUN164_BLOB
    return source.decode(), run164.decode()


def nonblank_count(text: str) -> int:
    return sum(bool(line.strip()) for line in text.splitlines())


def theorem_block(text: str) -> str:
    return "lemma heightLe_inv_ratio" + text.split("lemma heightLe_inv_ratio", 1)[1].split(
        "\n/-- For m-fold twists", 1
    )[0]


def local_k_body(text: str) -> str:
    return "  intro ϑ; let b :=" + text.split("  intro ϑ; let b :=", 1)[1].split(
        "\n\n/-- For m-fold twists", 1
    )[0]


def check_patch_applies() -> None:
    subprocess.run(
        ["git", "apply", "--check", "--cached", str(PATCH)], cwd=SRC_ROOT, check=True,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    )


def verify_candidate(source: str, run164: str) -> tuple[int, int, int, int]:
    assert source.count(OLD) == 1
    candidate = source.replace(OLD, NEW)
    assert candidate.count(NEW) == 1

    old_body, new_body = local_k_body(source), local_k_body(candidate)
    old_full, new_full = theorem_block(source), theorem_block(candidate)
    assert nonblank_count(old_body) == 20
    assert nonblank_count(new_body) == 19
    assert nonblank_count(old_full) == 63
    assert nonblank_count(new_full) == 62
    assert re.sub(r"\s+", " ", old_full).strip() == re.sub(r"\s+", " ", new_full).strip()
    assert len(NEW) == 106

    anchors = (
        "obtain ⟨ψ₃, ψ₁, hψ, h⟩ := exists_factorisation_le ιₚ e ψ",
        "exists_test_form_inner_kernelForm (H₁ ψ₁) H₂ (H₃ ψ₃)",
        "⟨T, ?_⟩",
        "grw [hd, hr, h, ratio_eq_intAlgPart_div H₂.2",
        "field_simp [t0]",
        "ring_nf; rfl",
    )
    for anchor in anchors:
        assert new_body.count(anchor) == 1, anchor
    for anchor in (
        "The three auxiliary norm inequalities",
        "N^3",
        "field_simp [t0]",
        "exists_factorisation_le",
    ):
        assert anchor in run164, anchor
    return len(anchors), nonblank_count(old_body), nonblank_count(new_body), nonblank_count(new_full)


def main() -> None:
    source, run164 = authenticate()
    check_patch_applies()
    anchors, old_body, new_body, new_full = verify_candidate(source, run164)
    print("RUN165 PASS")
    print("authenticated_files=2 patch_applies=1 token_stream_identical=1")
    print(f"required_anchors={anchors} body_lines={old_body}->{new_body} full_lines=63->{new_full}")
    print("helper_lines=0 import_changes=0 caller_changes=0 net_lines=-1")
    print("dispatch=fallback-only; no Lean build or RH proof")


if __name__ == "__main__":
    main()
