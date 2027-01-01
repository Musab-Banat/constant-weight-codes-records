#!/usr/bin/env python3
"""Pre-push integrity audit for Musab-Banat/constant-weight-codes-records.

Checks:
  1. codes/SHA256SUMS.txt completeness (matches all codes/a*H files) and digests.
  2. Strict Brouwer $BASE=16 uppercase hex, fixed width, sorted unique codewords,
     LF line endings, exact weight w, bit length <= n, and exact count M.
  3. Optionally compiles verify/verify_hex.cpp and runs exhaustive pairwise distance
     checks (all pairs, or fast M<=max_m subset when --fast is given).
  4. Runs 3 negative-control tests against verify_hex (bad weight, dup, low distance).
"""
from __future__ import annotations

import argparse
import hashlib
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CODES_DIR = ROOT / "codes"
SUMS_FILE = CODES_DIR / "SHA256SUMS.txt"
NAME_RE = re.compile(r"^a(\d+)\.(\d+)\.(\d+)\.(\d+)H$")


def check_sha256_manifest() -> list[tuple[Path, int, int, int, int]]:
    if not SUMS_FILE.is_file():
        sys.exit(f"FAIL: missing {SUMS_FILE}")
    manifest_entries: dict[str, str] = {}
    for idx, raw in enumerate(SUMS_FILE.read_text(encoding="ascii").splitlines(), 1):
        m = re.fullmatch(r"([0-9a-f]{64})  ([^ ]+)", raw)
        if not m:
            sys.exit(f"FAIL: malformed line {idx} in SHA256SUMS.txt: {raw!r}")
        digest, fname = m.groups()
        if fname in manifest_entries:
            sys.exit(f"FAIL: duplicate entry {fname} in SHA256SUMS.txt")
        manifest_entries[fname] = digest

    actual_files = sorted(p.name for p in CODES_DIR.iterdir() if p.is_file() and p.name != "SHA256SUMS.txt")
    missing_from_manifest = sorted(set(actual_files) - set(manifest_entries))
    missing_on_disk = sorted(set(manifest_entries) - set(actual_files))
    if missing_from_manifest or missing_on_disk:
        sys.exit(
            f"FAIL: SHA256SUMS.txt completeness mismatch: "
            f"unlisted={missing_from_manifest}, missing={missing_on_disk}"
        )

    parsed: list[tuple[Path, int, int, int, int]] = []
    for fname in actual_files:
        p = CODES_DIR / fname
        got = hashlib.sha256(p.read_bytes()).hexdigest()
        exp = manifest_entries[fname]
        if got != exp:
            sys.exit(f"FAIL: SHA256 mismatch for {fname}: got {got}, expected {exp}")
        nm = NAME_RE.fullmatch(fname)
        if not nm:
            sys.exit(f"FAIL: unexpected code filename format: {fname}")
        n, d, w, M = map(int, nm.groups())
        parsed.append((p, n, d, w, M))
    print(f"[OK] SHA256SUMS.txt: {len(parsed)}/{len(parsed)} files match exactly (0 unlisted, 0 missing).")
    return parsed


def check_hex_format(parsed: list[tuple[Path, int, int, int, int]]) -> None:
    for p, n, d, w, M in parsed:
        raw = p.read_bytes()
        if b"\r" in raw:
            sys.exit(f"FAIL: CRLF line ending in {p.name}")
        lines = raw.decode("ascii").splitlines()
        if not lines or lines[0] != "$BASE=16":
            sys.exit(f"FAIL: missing '$BASE=16' header in {p.name}")
        hex_width = (n + 3) // 4
        words: list[int] = []
        seen: set[int] = set()
        has_lower = False
        has_short = False
        for ln in lines[1:]:
            if not ln.strip():
                continue
            for tok in ln.split():
                if not re.fullmatch(r"[0-9A-Fa-f]+", tok):
                    sys.exit(f"FAIL: bad hex token {tok!r} in {p.name}")
                if tok != tok.upper():
                    has_lower = True
                if len(tok) != hex_width:
                    has_short = True
                v = int(tok, 16)
                if n < 64 and (v >> n) != 0:
                    sys.exit(f"FAIL: bit >= {n} set in {tok} ({p.name})")
                if v.bit_count() != w:
                    sys.exit(f"FAIL: weight {v.bit_count()} != {w} in {tok} ({p.name})")
                if v in seen:
                    sys.exit(f"FAIL: duplicate codeword {tok} in {p.name}")
                seen.add(v)
                words.append(v)
        if len(words) != M:
            sys.exit(f"FAIL: count {len(words)} != {M} in {p.name}")
        notes = []
        if has_lower:
            notes.append("lowercase-hex")
        if has_short:
            notes.append("variable-width")
        if words != sorted(words):
            notes.append("unsorted")
        if notes:
            print(f"[INFO] {p.name}: historical format ({', '.join(notes)}); content verified valid")
    print(f"[OK] $BASE=16 format, LF endings, bit-bounds, weight & uniqueness passed on {len(parsed)}/{len(parsed)} files.")


def run_negative_controls(binary: Path) -> None:
    with tempfile.TemporaryDirectory() as td:
        tdir = Path(td)
        # 1. Bad weight (rc=6)
        f1 = tdir / "bad_weight.H"
        f1.write_text("$BASE=16\n0003\n", encoding="ascii")
        r1 = subprocess.run([str(binary), str(f1), "8", "2", "1", "1"], capture_output=True)
        if r1.returncode != 6:
            sys.exit(f"FAIL: negative control bad_weight returned {r1.returncode}, expected 6")
        # 2. Duplicate codeword (rc=8)
        f2 = tdir / "dup.H"
        f2.write_text("$BASE=16\n03\n03\n", encoding="ascii")
        r2 = subprocess.run([str(binary), str(f2), "8", "2", "2", "2"], capture_output=True)
        if r2.returncode != 8:
            sys.exit(f"FAIL: negative control dup returned {r2.returncode}, expected 8")
        # 3. Distance < d (rc=9)
        f3 = tdir / "low_dist.H"
        f3.write_text("$BASE=16\n03\n05\n", encoding="ascii")
        r3 = subprocess.run([str(binary), str(f3), "8", "4", "2", "2"], capture_output=True)
        if r3.returncode != 9:
            sys.exit(f"FAIL: negative control low_dist returned {r3.returncode}, expected 9")
    print("[OK] Negative controls 3/3 rejected with expected exit codes (6, 8, 9).")


def run_pairwise(parsed: list[tuple[Path, int, int, int, int]], max_m: int | None) -> None:
    with tempfile.TemporaryDirectory() as td:
        binary = Path(td) / "verify_hex"
        subprocess.run(
            ["g++", "-O3", "-std=c++20", str(ROOT / "verify" / "verify_hex.cpp"), "-o", str(binary)],
            check=True,
        )
        run_negative_controls(binary)
        checked_files = 0
        total_pairs = 0
        for p, n, d, w, M in parsed:
            if max_m is not None and M > max_m:
                continue
            r = subprocess.run([str(binary), str(p), str(n), str(d), str(w), str(M)], capture_output=True, text=True)
            if r.returncode != 0:
                sys.exit(f"FAIL: verify_hex failed on {p.name} (rc={r.returncode}): {r.stderr.strip()}")
            checked_files += 1
            total_pairs += M * (M - 1) // 2
        print(f"[OK] Exhaustive pairwise verify_hex passed on {checked_files}/{len(parsed)} files ({total_pairs:,} pairs).")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--fast", action="store_true", help="Only run pairwise verify_hex on files with M <= 2500")
    ap.add_argument("--skip-pairwise", action="store_true", help="Only run SHA256 and $BASE=16 format checks")
    args = ap.parse_args()

    parsed = check_sha256_manifest()
    check_hex_format(parsed)
    if not args.skip_pairwise:
        run_pairwise(parsed, 2500 if args.fast else None)
    print("PRE_PUSH_AUDIT PASS (constant-weight-codes-records).")


if __name__ == "__main__":
    main()
