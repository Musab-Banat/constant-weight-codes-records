# Binary Constant-Weight Code Records — `A(n, d, w)`

**Author:** Mus'ab Banat (Jordan)  
**Date:** December 19, 2026  
**Reference Table:** [Andries Brouwer's Table of Binary Constant-Weight Codes](https://aeb.win.tue.nl/codes/Andw.html) (checked `Sat, 19 Dec 2026 14:10:04 GMT`)  
**Status:** Wave 1 (11) & Dec 25 batch (20) **officially listed** in Brouwer's table (`Ban: Mus'ab Banat, emails 2026-12-19,25 with 11+20 codes.`, 27 cells live at Dec 26 `11:51:43 GMT`, **9 surviving** as of `Mon, 28 Dec 2026 08:17:40 GMT` after `Joy`, `Por`, `Mea`, `McC`, `Ata`, & `Kr` updates); **Wave 33 consolidated follow-up** (26 files strictly beating live, **`+2,220` codewords vs live**, `302,801,620` pairs, projecting **33 unique `Ban` cells**) verified & held locally until Dec 29–30, 2026 email (not pushed or sent yet)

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

## Dec 26–28 Table Updates + Wave 33 Consolidated Follow-Up (26 Files, +2,220 vs Live `Dec 28 08:17 GMT`, Local Hold)

- **Published officially (`Sat, 26 Dec 2026 11:51:43 GMT`):** all 20 records from the Dec 25 email went live on Brouwer's table (`Ban: Mus'ab Banat, emails 2026-12-19,25 with 11+20 codes.`), reaching **27 unique cells live under `Ban`**.
- **Later Dec 26–28 table updates (`Mon, 28 Dec 2026 08:17:40 GMT`):** Brouwer published `Kr`'s (`Eli Krenzke`, email `2026-12-24`, 164 new codes) batch across `d=4,6,8,10,12,14`, leaving **9 surviving live `Ban` cells**. We cleanly **dropped** 5 overtaken/tied Wave 28 targets (`A(41,8,8)`, `A(40,8,8)`, `A(39,8,8)`, `A(52,8,7)`, and tied `A(29,8,7)` at `378 Kr`).
- **Wave 33 consolidated follow-up (held locally until ~Dec 29–30, 2026 — NOT emailed or pushed yet):** introduced `echols_abls_v3.cpp` featuring **penalty-dominant PAWS dislocation-wave dynamic conflict weighting** (`sc = pen2 * 256 + (lt_w[q] - lwp)` so real penalty descent strictly dominates while stubborn conflict weights break plateau ties) plus **proportional dense-bit crystal melting**, combined with fresh `n+1 -> n` shortening basins and `n-1 -> n` bolting. Wave 33 delivered **`+29` brand-new verified codewords across 9 cells** (including **1 brand-new cell** beating `Kr`):
  - `A(46,8,8)`: `10226 -> 10239` (**`+13` vs W32**, **`+237` vs live `10002 Hu`**; `52,413,441` pairs).
  - `A(45,8,8)`: `9655 -> 9659` (**`+4` vs W32**, **`+560` vs live `9099 Por`**; `46,643,311` pairs).
  - `A(59,8,7)`: `6863 -> 6866` (**`+3` vs W32**, **`+15` vs live `6851 Kr`**; `23,567,545` pairs).
  - `A(55,10,7)`: **NEW cell!** `522 -> 524` (**`+2` vs live `522 Kr`**; `137,026` pairs).
  - `A(38,8,7)`: `1100 -> 1102` (**`+2` vs W32**, **`+22` vs live `1080 Ata`**; `606,651` pairs).
  - `A(41,14,14)`: `677 -> 679` (**`+2` vs W32**, **`+20` vs live `659 Kr`**; `230,181` pairs).
  - `A(46,8,7)`: `2707 -> 2708` (**`+1` vs W32**, **`+131` vs live `2577 Por`**; `3,665,278` pairs).
  - `A(43,8,7)`: `2297 -> 2298` (**`+1` vs W32**, **`+48` vs live `2250 Por`**; `2,639,253` pairs).
  - `A(53,8,7)`: `4334 -> 4335` (**`+1` vs W32**, **`+16` vs live `4319 Ata`**; `9,393,945` pairs).
  Fresh shortened/bolted near-misses left for future waves: `A(51,10,7)=431` (fresh basin tied `Por`), `A(47,8,6)=636` (`-1` vs `637 Ha`), `A(61,10,7)=680` (`-2` vs `682 Kr`), `A(48,8,7)=3048` (`-4` vs HTTP-403 `3052 Pr`), `A(62,10,7)=756` (`-4` vs `760 Kr`), `A(54,8,6)=1000` (`-4` vs `1004 Kr`), and `A(34,6,5)=524` (`-4` vs `528 Can`). Combined total: **26 files, `+2,220` codewords vs. live `Andw.html` (`Mon, 28 Dec 2026 08:17:40 GMT`)**, projecting **33 unique `Ban` cells**:

| `A(n, d, w)` | Live LB (`08:17 GMT`) | New LB | Gain vs Live | Note | Certificate | Pairs Checked |
|---|---:|---:|---:|---|---|---:|
| `A(44, 8, 8)` | `8175` Por | **`8911`** | **`+736`** | new cell | [`codes/a44.8.8.8911H`](codes/a44.8.8.8911H) | `39,698,505` |
| `A(45, 8, 8)` | `9099` Por | **`9659`** | **`+560`** | reclaim (W33 `+4`) | [`codes/a45.8.8.9659H`](codes/a45.8.8.9659H) | `46,643,311` |
| `A(46, 8, 8)` | `10002` Hu | **`10239`** | **`+237`** | new cell (W33 `+13`) | [`codes/a46.8.8.10239H`](codes/a46.8.8.10239H) | `52,413,441` |
| `A(47, 8, 7)` | `2644` Pr | **`2808`** | **`+164`** | new cell (W32 `+11`) | [`codes/a47.8.7.2808H`](codes/a47.8.7.2808H) | `3,941,028` |
| `A(46, 8, 7)` | `2577` Por | **`2708`** | **`+131`** | new cell (W33 `+1`) | [`codes/a46.8.7.2708H`](codes/a46.8.7.2708H) | `3,665,278` |
| `A(42, 8, 7)` | `2109` Ata | **`2177`** | **`+68`** | new cell (W31) | [`codes/a42.8.7.2177H`](codes/a42.8.7.2177H) | `2,368,576` |
| `A(40, 8, 7)` | `1512` Por | **`1561`** | **`+49`** | new cell | [`codes/a40.8.7.1561H`](codes/a40.8.7.1561H) | `1,217,580` |
| `A(43, 8, 7)` | `2250` Por | **`2298`** | **`+48`** | new cell (W33 `+1`) | [`codes/a43.8.7.2298H`](codes/a43.8.7.2298H) | `2,639,253` |
| `A(39, 8, 7)` | `1266` Ata | **`1310`** | **`+44`** | new cell | [`codes/a39.8.7.1310H`](codes/a39.8.7.1310H) | `857,395` |
| `A(45, 8, 7)` | `2577` Por | **`2607`** | **`+30`** | new cell | [`codes/a45.8.7.2607H`](codes/a45.8.7.2607H) | `3,396,921` |
| `A(51, 8, 7)` | `3829` Kr | **`3858`** | **`+29`** | reclaim | [`codes/a51.8.7.3858H`](codes/a51.8.7.3858H) | `7,440,153` |
| `A(44, 8, 7)` | `2497` Por | **`2520`** | **`+23`** | new cell | [`codes/a44.8.7.2520H`](codes/a44.8.7.2520H) | `3,173,940` |
| `A(38, 8, 7)` | `1080` Ata | **`1102`** | **`+22`** | reclaim (W33 `+2`) | [`codes/a38.8.7.1102H`](codes/a38.8.7.1102H) | `606,651` |
| `A(41, 14, 14)` | `659` Kr | **`679`** | **`+20`** | new cell (W33 `+2`) | [`codes/a41.14.14.679H`](codes/a41.14.14.679H) | `230,181` |
| `A(53, 8, 7)` | `4319` Ata | **`4335`** | **`+16`** | new cell (W33 `+1`) | [`codes/a53.8.7.4335H`](codes/a53.8.7.4335H) | `9,393,945` |
| `A(59, 8, 7)` | `6851` Kr | **`6866`** | **`+15`** | reclaim (W33 `+3`) | [`codes/a59.8.7.6866H`](codes/a59.8.7.6866H) | `23,567,545` |
| `A(40, 14, 14)` | `581` Kr | **`593`** | **`+12`** | reclaim | [`codes/a40.14.14.593H`](codes/a40.14.14.593H) | `175,528` |
| `A(41, 8, 7)` | `1851` Ata | **`1855`** | **`+4`** | reclaim | [`codes/a41.8.7.1855H`](codes/a41.8.7.1855H) | `1,719,585` |
| `A(27, 8, 12)` | `3519` Ata | **`3522`** | **`+3`** | reclaim | [`codes/a27.8.12.3522H`](codes/a27.8.12.3522H) | `6,200,481` |
| `A(55, 10, 7)` | `522` Kr | **`524`** | **`+2`** | new cell (W33!) | [`codes/a55.10.7.524H`](codes/a55.10.7.524H) | `137,026` |
| `A(39, 14, 14)` | `511` Kr | **`513`** | **`+2`** | reclaim | [`codes/a39.14.14.513H`](codes/a39.14.14.513H) | `131,328` |
| `A(47, 8, 8)` | `11115` Ban | **`11116`** | **`+1`** | upgrade | [`codes/a47.8.8.11116H`](codes/a47.8.8.11116H) | `61,777,170` |
| `A(43, 8, 8)` | `7451` Por | **`7452`** | **`+1`** | reclaim | [`codes/a43.8.8.7452H`](codes/a43.8.8.7452H) | `27,762,426` |
| `A(32, 10, 14)` | `2361` Kr | **`2362`** | **`+1`** | new cell | [`codes/a32.10.14.2362H`](codes/a32.10.14.2362H) | `2,788,341` |
| `A(45, 6, 5)` | `1296` Ban | **`1297`** | **`+1`** | upgrade | [`codes/a45.6.5.1297H`](codes/a45.6.5.1297H) | `840,456` |
| `A(29, 12, 14)` | `176` Sta | **`177`** | **`+1`** | new cell (Dec 20) | [`codes/a29.12.14.177H`](codes/a29.12.14.177H) | `15,576` |

**Wave 33 pairs verified:** `302,801,620` across all 26 files (`verify_hex` exhaustive pairwise check on 26/26, 3/3 negative controls rejected with rc=8,6,9, strict `$BASE=16` uppercase fixed-width/sorted/unique/LF audit on 26/26, and independent Python exhaustive pairwise check on all 18 files with `M <= 3600` covering `34,105,124` pairs). Prior Waves 19–32 intermediate hold bounds are **superseded** by Wave 33 above. All 26 files in `codes/` match the submission archive byte-for-byte (`codes/SHA256SUMS.txt`, 123 entries verified).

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
