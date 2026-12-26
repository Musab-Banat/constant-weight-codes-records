# Binary Constant-Weight Code Records — `A(n, d, w)`

**Author:** Mus'ab Banat (Jordan)  
**Date:** December 19, 2026  
**Reference Table:** [Andries Brouwer's Table of Binary Constant-Weight Codes](https://aeb.win.tue.nl/codes/Andw.html) (checked `Sat, 19 Dec 2026 14:10:04 GMT`)  
**Status:** Wave 1 listed in the table (Dec 19, 2026); Wave 2 submitted Dec 20, 2026; Combined Wave 3–18 batch (20 records, +335 codewords vs live table / +333 vs live+Wave 2) verified & held locally until Dec 25, 2026 email

> النسخة العربية المبسّطة متوفّرة في [README_AR.md](README_AR.md).

---

## Summary of 11 New Lower Bounds (+113 Codewords Total)

Each file in [`codes/`](codes/) gives an explicit binary constant-weight code of length `n`, constant Hamming weight `w`, and minimum pairwise Hamming distance at least `d`, stored in Brouwer's standard `$BASE=16` format (one hexadecimal codeword per line).

| `A(n, d, w)` | Prior Table LB | New LB | Gain | Upper Bound | Certificate | Pairs Checked |
|---|---:|---:|---:|---:|---|---:|
| `A(40, 14, 14)` | `500` | **`537`** | **`+37`** | open | [`codes/a40.14.14.537H`](codes/a40.14.14.537H) | `143,916` |
| `A(38, 14, 14)` | `403` | **`437`** | **`+34`** | open | [`codes/a38.14.14.437H`](codes/a38.14.14.437H) | `95,266` |
| `A(39, 14, 14)` | `457` | **`478`** | **`+21`** | open | [`codes/a39.14.14.478H`](codes/a39.14.14.478H) | `114,003` |
| `A(38, 8, 6)` | `318` | **`325`** | **`+7`** | `411` | [`codes/a38.8.6.325H`](codes/a38.8.6.325H) | `52,650` |
| `A(29, 8, 7)` | `368` | **`374`** | **`+6`** | `617` | [`codes/a29.8.7.374H`](codes/a29.8.7.374H) | `69,751` |
| `A(54, 10, 7)` | `505` | **`507`** | **`+2`** | `678` | [`codes/a54.10.7.507H`](codes/a54.10.7.507H) | `128,271` |
| `A(41, 8, 7)` | `1408` | **`1410`** | **`+2`** | `2729` | [`codes/a41.8.7.1410H`](codes/a41.8.7.1410H) | `993,345` |
| `A(53, 10, 7)` | `500` | **`501`** | **`+1`** | `651` | [`codes/a53.10.7.501H`](codes/a53.10.7.501H) | `125,250` |
| `A(37, 8, 7)` | `917` | **`918`** | **`+1`** | `1776` | [`codes/a37.8.7.918H`](codes/a37.8.7.918H) | `420,903` |
| `A(38, 8, 7)` | `1059` | **`1060`** | **`+1`** | `1905` | [`codes/a38.8.7.1060H`](codes/a38.8.7.1060H) | `561,270` |
| `A(33, 8, 7)` | `564` | **`565`** | **`+1`** | `1079` | [`codes/a33.8.7.565H`](codes/a33.8.7.565H) | `159,330` |

**Total pairs verified:** `2,863,955`

**Update (Dec 20, 2026):** all 11 values above are now listed in Brouwer's table with the label `Ban` (table last-modified `Sat, 19 Dec 2026 22:50:48 GMT`).

---

## Wave 2 — 4 Further Improvements (December 20, 2026)

Compared with the live table as of `Sat, 19 Dec 2026 22:50:48 GMT` (which already includes Wave 1):

| `A(n, d, w)` | Table LB | New LB | Gain | Upper Bound | Certificate | Pairs Checked |
|---|---:|---:|---:|---:|---|---:|
| `A(29, 8, 7)` | `374` Ban | **`378`** | **`+4`** | `617` | [`codes/a29.8.7.378H`](codes/a29.8.7.378H) | `71,253` |
| `A(38, 14, 14)` | `437` Ban | **`438`** | **`+1`** | open | [`codes/a38.14.14.438H`](codes/a38.14.14.438H) | `95,703` |
| `A(39, 14, 14)` | `478` Ban | **`479`** | **`+1`** | open | [`codes/a39.14.14.479H`](codes/a39.14.14.479H) | `114,481` |
| `A(29, 12, 14)` | `176` Sta | **`177`** | **`+1`** | `492` | [`codes/a29.12.14.177H`](codes/a29.12.14.177H) | `15,576` |

**Wave 2 pairs verified:** `297,013`. Same method (seeded bit-swap tabu search warm-started from the previous best codes), same two-verifier check plus negative controls.

---

## Combined Wave 3–18 — 20 Improvements (+335 Codewords vs Live Table, December 24, 2026)

Compared with the live table as of `Mon, 21 Dec 2026 20:43:07 GMT` (re-checked `Thu, 24 Dec 2026 11:12:50 GMT`; held locally until Dec 25, 2026 to space correspondence as requested by Brouwer):

| `A(n, d, w)` | Table LB | New LB | Gain | Upper Bound | Certificate | Pairs Checked |
|---|---:|---:|---:|---:|---|---:|
| `A(47, 8, 8)` | `10995` Por | **`11115`** | **`+120`** | open | [`codes/a47.8.8.11115H`](codes/a47.8.8.11115H) | `61,766,055` |
| `A(48, 8, 8)` | `13194` Por | **`13290`** | **`+96`** | open | [`codes/a48.8.8.13290H`](codes/a48.8.8.13290H) | `88,305,405` |
| `A(45, 8, 8)` | `8271` Moy | **`8318`** | **`+47`** | open | [`codes/a45.8.8.8318H`](codes/a45.8.8.8318H) | `34,590,403` |
| `A(27, 8, 12)` | `3399` Fra | **`3408`** | **`+9`** | `10460` | [`codes/a27.8.12.3408H`](codes/a27.8.12.3408H) | `5,805,528` |
| `A(51, 8, 7)` | `3819` Yu | **`3826`** | **`+7`** | `7038` | [`codes/a51.8.7.3826H`](codes/a51.8.7.3826H) | `7,317,225` |
| `A(52, 8, 7)` | `4018` Yu | **`4025`** | **`+7`** | `7577` | [`codes/a52.8.7.4025H`](codes/a52.8.7.4025H) | `8,098,300` |
| `A(45, 6, 5)` | `1289` She | **`1296`** | **`+7`** | `1386` | [`codes/a45.6.5.1296H`](codes/a45.6.5.1296H) | `839,160` |
| `A(59, 8, 7)` | `6820` Yu | **`6827`** | **`+7`** | `12870` | [`codes/a59.8.7.6827H`](codes/a59.8.7.6827H) | `23,300,551` |
| `A(43, 8, 8)` | `6447` Hu | **`6453`** | **`+6`** | open | [`codes/a43.8.8.6453H`](codes/a43.8.8.6453H) | `20,817,378` |
| `A(40, 14, 14)` | `537` Ban | **`542`** | **`+5`** | open | [`codes/a40.14.14.542H`](codes/a40.14.14.542H) | `146,611` |
| `A(57, 8, 7)` | `6235` Yu | **`6239`** | **`+4`** | `10862` | [`codes/a57.8.7.6239H`](codes/a57.8.7.6239H) | `19,459,441` |
| `A(59, 6, 5)` | `2897` Pat | **`2900`** | **`+3`** | `3233` | [`codes/a59.6.5.2900H`](codes/a59.6.5.2900H) | `4,203,550` |
| `A(26, 8, 12)` | `3108` Šim | **`3111`** | **`+3`** | `6741` | [`codes/a26.8.12.3111H`](codes/a26.8.12.3111H) | `4,837,605` |
| `A(54, 10, 7)` | `507` Ban | **`510`** | **`+3`** | `678` | [`codes/a54.10.7.510H`](codes/a54.10.7.510H) | `129,795` |
| `A(38, 14, 14)` | `437` Ban | **`440`** | **`+3`** *(+2 vs W2: `438`)* | open | [`codes/a38.14.14.440H`](codes/a38.14.14.440H) | `96,580` |
| `A(39, 14, 14)` | `478` Ban | **`481`** | **`+3`** *(+2 vs W2: `479`)* | open | [`codes/a39.14.14.481H`](codes/a39.14.14.481H) | `115,440` |
| `A(32, 10, 15)` | `2688` Por | **`2690`** | **`+2`** | `26361` | [`codes/a32.10.15.2690H`](codes/a32.10.15.2690H) | `3,616,705` |
| `A(31, 8, 8)` | `1376` Piv | **`1377`** | **`+1`** | open | [`codes/a31.8.8.1377H`](codes/a31.8.8.1377H) | `947,376` |
| `A(60, 10, 8)` | `3138` Yu | **`3139`** | **`+1`** | `6697` | [`codes/a60.10.8.3139H`](codes/a60.10.8.3139H) | `4,925,091` |
| `A(25, 6, 11)` | `8817` Smi | **`8818`** | **`+1`** | `24630` | [`codes/a25.6.11.8818H`](codes/a25.6.11.8818H) | `38,874,153` |

**Combined Wave 3–18 pairs verified:** `328,192,352`. Checked with two separate pairwise verifiers (binary Python + `$BASE=16` C++), an additional arbitrary-precision hex format/weight check, and negative-control corruption tests (duplicate line, single bit flip, and distance `< d`). Wave 18 (sparse-coordinate-biased candidate seeding on unbalanced codes) added **`+4` further codewords** by upgrading **`A(54, 10, 7)`** from `508` to **`510`** (`+3` over live `507 Ban`, UB `678`) and **`A(59, 8, 7)`** from `6825` to **`6827`** (`+7` over live `6820 Yu`, UB `12870`), pushing the combined batch to **`+335`** over the live table (`+333` net over live + Wave 2). The other two Wave 2 entries (`A(29, 8, 7) >= 378` and `A(29, 12, 14) >= 177`) remain unchanged. Cumulative gain across Waves 1+2+(3–18) over the pre-Wave-1 table is **`+453` codewords** (without double-counting). Shortening `a48.8.8.13290H` also yields a separate `A(47, 8, 8) >= 11077`, while direct search reached `11115`.

---

## Waves 19–20 Follow-Up — 4 Further Improvements (+38 Codewords Beyond Dec 25, Local Hold)

Discovered December 25–26, 2026 via breakout local search ridge-jumping (`echols_bls.cpp`, sparse-biased seeding + periodic multi-word conflict-neighborhood kicks); held locally until ~Dec 29–30, 2026 to space correspondence after the Dec 25 submission (`Mon, 21 Dec 2026` table re-checked `Sat, 26 Dec 2026 10:23:18 GMT`):

| `A(n, d, w)` | Live Table LB | Dec 25 Sent | Waves 19–20 LB | Extra Gain | Total vs Live | Certificate | Pairs Checked |
|---|---:|---:|---:|---:|---:|---|---:|
| `A(44, 8, 8)` | `7752` | — | **`7787`** | **`+35`** *(new #21)* | **`+35`** | [`codes/a44.8.8.7787H`](codes/a44.8.8.7787H) | `30,314,791` |
| `A(47, 8, 8)` | `10995` Por | `11115` | **`11116`** | **`+1`** | **`+121`** | [`codes/a47.8.8.11116H`](codes/a47.8.8.11116H) | `61,777,170` |
| `A(43, 8, 8)` | `6447` Hu | `6453` | **`6454`** | **`+1`** | **`+7`** | [`codes/a43.8.8.6454H`](codes/a43.8.8.6454H) | `20,823,831` |
| `A(52, 8, 7)` | `4018` Yu | `4025` | **`4026`** | **`+1`** | **`+8`** | [`codes/a52.8.7.4026H`](codes/a52.8.7.4026H) | `8,102,325` |

**Waves 19–20 pairs verified:** `121,018,117` (all four passed C++ `$BASE=16` pairwise verification plus 3-of-3 negative controls each, strict LF/width/sorted/unique audit, and exact binary-source matching; `a44.8.8.7787H`, `a52.8.7.4026H`, and `a43.8.8.6454H` additionally passed full binary `verify_code.py` checks). Across Waves 3–20 combined: **21 records, `+373` over live table (`+371` net vs live + Wave 2), `+491` cumulative since pre-Wave-1**.

---

## Method

All 11 constructions were discovered via seeded bit-swap tabu search (following Rosin 2026 and Echols 2026), warm-started from existing codes in Brouwer's `cwc/` repository and via sequential lengthening from neighboring improved codes:
- `A(39, 14, 14) >= 478` was seeded by lengthening our new `A(38, 14, 14) >= 437`.
- `A(40, 14, 14) >= 537` was seeded by lengthening our new `A(39, 14, 14) >= 478`.
- `A(54, 10, 7) >= 507` was seeded by lengthening `A(53, 10, 7) >= 500`.

---

## Independent Verification

Every file in `codes/` was checked independently with two separate pairwise verifiers confirming:
1. Exact codeword count `M` and uniqueness (no duplicates).
2. Exact bit length `<= n` and constant Hamming weight `= w`.
3. Minimum Hamming distance `>= d` across **all** `M(M-1)/2` distinct pairs.
4. Negative-control rejection tests (single bit flip breaking weight, duplicated codeword, and distinct codeword with distance `2 < 14`).

To reproduce the checks locally:

```bash
cd codes && sha256sum -c SHA256SUMS.txt && cd ..
g++ -O3 -std=c++20 verify/verify_hex.cpp -o verify_hex
./verify_hex codes/a40.14.14.537H 40 14 14 537
```

---

## ملخص عربي سريع

توثّق هذه الصفحة **١١ رقماً قياسياً عالمياً جديداً** (بإجمالي **+١١٣ سلسلة جديدة**) في جدول أندريس بروور العالمي للرموز الثنائية ذات الوزن الثابت `A(n, d, w)`، وتم التحقق من جميع الأزواج الـ `2,863,955` عبر أداتَي تدقيق منفصلتَين مع بصمات تحقق كاملة في `codes/SHA256SUMS.txt`. للاطّلاع على الشرح العربي الكامل المبسّط، راجع [README_AR.md](README_AR.md).

## License

MIT License — see [LICENSE](LICENSE).

---

## Authorship & AI Assistance Disclosure

- **Author:** Mus'ab Banat (Independent Researcher, ORCID: [0000-0001-9132-3849](https://orcid.org/0000-0001-9132-3849)).
- **AI Assistance Disclosure:** This repository and its accompanying documentation were developed by the sole human author with documented assistance from AI coding and mathematical-research assistants (*Google Antigravity* and *Google Gemini*) for code/script drafting, Lean 4 proof-tactic exploration, verification automation, and manuscript preparation. All mathematical claims, scope boundaries, limitations, and formal kernel audits are explicitly separated and independently reviewed.
