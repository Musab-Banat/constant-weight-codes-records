#!/usr/bin/env python3
"""Independent verifier for binary constant-weight codes A(n, d, w).
Checks:
  1. Exact word count M > claimed_prev (optional)
  2. Every word is pure '0'/'1' of exact length n
  3. Every word has exact Hamming weight w
  4. All M words are distinct
  5. Every pair (i, j) with i < j has Hamming distance >= d
Also reports minimum pairwise distance and exact weight/length summary.
"""
import sys
from pathlib import Path


def verify_file(path, n, d, w, min_required=0):
    raw_lines = [ln.strip() for ln in Path(path).read_text(encoding="ascii").splitlines() if ln.strip() and not ln.strip().startswith("#")]
    words = []
    seen = set()
    for idx, ln in enumerate(raw_lines):
        tok = ln.split()[0]
        if len(tok) != n:
            return False, f"Line {idx+1}: length {len(tok)} != {n}"
        if any(c not in ("0", "1") for c in tok):
            return False, f"Line {idx+1}: non-binary char in {tok}"
        if tok.count("1") != w:
            return False, f"Line {idx+1}: weight {tok.count('1')} != {w}"
        if tok in seen:
            return False, f"Line {idx+1}: duplicate word {tok}"
        seen.add(tok)
        words.append(int(tok, 2))
    m = len(words)
    if m < min_required:
        return False, f"Word count M={m} < required {min_required}"
    min_dist = n + 1
    for i in range(m):
        ai = words[i]
        for j in range(i + 1, m):
            dist = (ai ^ words[j]).bit_count()
            if dist < min_dist:
                min_dist = dist
            if dist < d:
                return False, f"Pair ({i},{j}): Hamming distance {dist} < {d}"
    return True, f"VERIFIED OK: A({n},{d},{w}) >= {m} (checked {m*(m-1)//2} pairs, min_dist={min_dist})"


if __name__ == "__main__":
    if len(sys.argv) < 5:
        print("usage: verify_code.py <file> <n> <d> <w> [min_required]")
        sys.exit(1)
    req = int(sys.argv[5]) if len(sys.argv) >= 6 else 0
    ok, msg = verify_file(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), req)
    print(msg)
    sys.exit(0 if ok else 2)
