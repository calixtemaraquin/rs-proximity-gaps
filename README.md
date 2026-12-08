# rs-proximity-gaps: exact mutual correlated agreement error of small Reed–Solomon codes

Let p be a prime, L the multiplicative subgroup of order n of F_p, and RS[n, k] the code formed by the evaluations on L of the polynomials of degree less than k; write r = n − k. Take two words u0, u1 in F_p^n and an error budget w. A challenge γ in F_p is **bad** for (u0, u1) if there is a set S ⊆ L with |S| ≥ n − w such that u0 + γ·u1 agrees on S with a codeword, while u0 and u1 do not both agree on S with codewords. B(p, n, k, w) is the maximum, over all pairs (u0, u1), of the number of bad challenges. The mutual correlated agreement (MCA) error of the code at radius w/n is B/p: this is Definition 4.3 of the survey of [Arnon, Boneh and Fenzi](https://eprint.iacr.org/2026/680), specialised to Reed–Solomon codes.

That survey reviews the open problems relevant to the Ethereum Foundation's [Proximity Prize](https://proximityprize.org/). Its "grand MCA challenge" asks, for Reed–Solomon codes of rate 1/2 to 1/16 on smooth domains and a target error such as 2^-128, for the largest radius at which the MCA error stays below the target. The benchmark hosted for the prize, as Dao, Kominers and Thaler describe it, is one instance of length 2^18 and dimension 2^17 over a field of about 2^186 elements. **At such sizes that radius is open.**

**This repository does not settle the question.** It computes B exactly for a few codes of length 8 and 16 over prime fields with at most 193 elements, and sets each value against the bounds proved in the literature. Values over fields this small say nothing about length 2^18 or about fields of cryptographic size. Exact small-case values of this quantity already exist: [przchojecki/rs-mca](https://github.com/przchojecki/rs-mca) has them for eleven toy codes with n = q − 1 and q ≤ 23. This repository reproduces those values and extends the computation to codes that are not in that table. Prior work is summarised in [PRIOR_ART.md](PRIOR_ART.md) and not repeated here.

## Status

**Nothing below is evidence for or against any conjecture at the sizes of the prize.** In every cell B is at most p ≤ 193, whereas an error of 2^-128 needs a field with at least 2^128 elements; and the asymptotic bounds of the literature say nothing at n ≤ 16 (PRIOR_ART.md, section 2).

- **Reproduced, not new.** The 21 values of the rs-mca table with 1 ≤ w ≤ n − k − 1 are recomputed here: all 21 by `functionals` and `lines`, the 16 with w ≤ 2 by `incidence` (`tests/test_literature.py`). Every value agrees.
- **Codes computed here.** RS[8,4] on the subgroup of order 8 of F_p, for the eight primes p ≡ 1 mod 8 up to 193; RS[8,2] and RS[8,1] over F_17; RS[16,8] over F_17 and F_97. That makes 49 cells (p, n, k, w). None is in the rs-mca table. Apart from the values fixed by Jo's endpoint theorem (PRIOR_ART.md, section 3), no exact maximum was found, in the sources read for PRIOR_ART.md (section 5), for a code on a proper subgroup (n < q − 1), for n = 8, or for a field with more than 23 elements, with one exception: RS[8,4] over F_17 at w = 3. The sparse-layer census of rs-mca, taken from an external repository, contains a pair of words on the order-8 subgroup of F_17, with k = 4 at radius 3, for which all 17 challenges are bad (PRIOR_ART.md, section 5). Since B ≤ p, that pair already gave B = 17, so this cell is not new. Sources that were not read may contain other values.
- **Exact, two separately written exhaustive programs agree:** 27 cells. RS[8,4] at w = 1 and 2 for all eight primes and at w = 3 for p ≤ 113; RS[8,2] over F_17 at w = 1 to 5. For 7 of them the two programs share one method (see "Certification").
- **Exact by one program only:** 10 cells. RS[8,4] at w = 3 for p = 137 and 193; RS[8,1] at w = 1, 2, 3; RS[16,8] at w = 1, 2, 3 over F_17 and at w = 1, 2 over F_97.
- **Lower bounds only:** 11 cells, from a heuristic search that is not exhaustive. RS[8,1] at w = 5, 6; RS[16,8] at w = 4 to 7 over F_17 and at w = 3 to 7 over F_97. One cell, RS[8,1] at w = 4, is not computed.
- **Deferred, to be added later.** Five planned runs need a second machine that was not available: `lines` for RS[8,4] at p = 137 (w = 1, 2, 3) and at p = 193 (w = 3), and `incidence` for RS[8,1] over F_17 at w = 4. They have not been run yet; their results will be added in a later update. Until then RS[8,4] at w = 3 stays `exact (1 program)` for p = 137 and 193, and RS[8,1] at w = 4 is `not computed`. RS[8,4] at p = 137, w = 1 and 2, is confirmed by two other programs and only misses a third.
- **One exhaustive program for RS[8,1] and RS[16,8].** Only `incidence` reaches these codes, so their cells cannot be confirmed twice in this version.
- **From a theorem, not from this repository.** RS[16,8] at w = 7 has B = p over F_17 and F_97: this follows from Theorem 4.3 of [Jo](https://eprint.iacr.org/2026/1432), his endpoint theorem (PRIOR_ART.md, section 3).
- **Theorem 4.8 of the survey, as printed, does not hold at equality** (δ = δ_min/3). This is an observation about the printed statement; details are under "Results".
- **No formal proof object exists.** "Exact" has the meaning given under "Certification", and no stronger one.

## Results

All figures come from [results/SUMMARY.md](results/SUMMARY.md), which `search.summarize` writes from the files in `results/runs/` after re-checking every stored pair of words. A cell reads `value (status) [lo..hi]`. The interval `[lo..hi]` is the one proved in the literature for that cell (`search/bounds.py`, sources in PRIOR_ART.md); `[=v]` means that a theorem fixes the value. C(n, w) is the number of sets of w positions. "Unique decoding" marks the rows with 2w ≤ r.

Totals over the 49 cells: exact: 27; exact (1 program): 10; not computed: 1; ≥ B: 11. No cell carries a flag.

<!-- tables:begin -->
### RS[8, 4]

| w | C(n, w) | unique decoding | p = 17 | p = 41 | p = 73 | p = 89 | p = 97 | p = 113 | p = 137 | p = 193 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 8 | yes | 2 (exact) [1..2] | 2 (exact) [1..2] | 2 (exact) [1..2] | 2 (exact) [1..2] | 2 (exact) [1..2] | 2 (exact) [1..2] | 2 (exact) [1..2] | 2 (exact) [1..2] |
| 2 | 28 | yes | 7 (exact) [2..8] | 6 (exact) [2..8] | 6 (exact) [2..8] | 6 (exact) [2..8] | 6 (exact) [2..8] | 6 (exact) [2..8] | 6 (exact) [2..8] | 6 (exact) [2..8] |
| 3 | 56 |  | 17 (exact) [14..17] | 41 (exact) [24..41] | 54 (exact) [32..56] | 56 (exact) [35..56] | 56 (exact) [36..56] | 56 (exact) [38..56] | 56 (exact (1 program)) [40..56] | 56 (exact (1 program)) [44..56] |

### RS[8, 2]

| w | C(n, w) | unique decoding | p = 17 |
|---|---|---|---|
| 1 | 8 | yes | 2 (exact) [1..2] |
| 2 | 28 | yes | 3 (exact) [2..3] |
| 3 | 56 | yes | 8 (exact) [3..8] |
| 4 | 70 |  | 13 (exact) [4..17] |
| 5 | 56 |  | 17 (exact) [14..17] |

### RS[8, 1]

| w | C(n, w) | unique decoding | p = 17 |
|---|---|---|---|
| 1 | 8 | yes | 2 (exact (1 program)) [1..2] |
| 2 | 28 | yes | 3 (exact (1 program)) [2..3] |
| 3 | 56 | yes | 4 (exact (1 program)) [3..7] |
| 4 | 70 |  | not computed [4..9] |
| 5 | 56 |  | ≥ 10 [5..14] |
| 6 | 28 |  | ≥ 17 [11..17] |

### RS[16, 8]

| w | C(n, w) | unique decoding | p = 17 | p = 97 |
|---|---|---|---|---|
| 1 | 16 | yes | 2 (exact (1 program)) [1..2] | 2 (exact (1 program)) [1..2] |
| 2 | 120 | yes | 3 (exact (1 program)) [2..3] | 3 (exact (1 program)) [2..3] |
| 3 | 560 | yes | 5 (exact (1 program)) [3..13] | ≥ 4 [3..13] |
| 4 | 1820 | yes | ≥ 7 [4..16] | ≥ 6 [4..16] |
| 5 | 4368 |  | ≥ 17 [5..17] | ≥ 12 [5..97] |
| 6 | 8008 |  | ≥ 17 [6..17] | ≥ 74 [6..97] |
| 7 | 11440 |  | ≥ 17 [=17] | ≥ 97 [=97] |
<!-- tables:end -->

What the tables show, and what they do not:

- **Small budgets, 3w ≤ r.** In all 16 such cells B = w + 1: the bound of Theorem 4.8, in its strict form (below), is attained.
- **RS[8,4], dependence on p.** At w = 1, B = 2 for every p. At w = 2, B = 7 at p = 17 and B = 6 at each of the seven primes from 41 to 193; the proved bound is 8. At w = 3, B = 17, 41, 54, 56, 56, 56, 56, 56 at p = 17, 41, 73, 89, 97, 113, 137, 193.
- **RS[8,4] at w = 3 = r − 1: what is proved.** Jo's Theorem 4.3 gives ⌈56p/(p + 55)⌉ ≤ B ≤ min(56, p), where 56 = C(8, 5), and it gives B = 56 only for p > C(56, 2) = 1540. All eight primes here are below that threshold, so the theorem leaves an interval in each case.
- **RS[8,4] at w = 3: what is computed.** Each value lies in Jo's interval and none is implied by it. B = p at p = 17 and 41 (at p = 17 a published pair already gave this value, see "Status"); B = 54 at p = 73, two below the ceiling 56; B = 56 at the five primes from 89 to 193, of which p = 137 and 193 rest on one program only. No prime between 193 and 1540 was computed, so this is not a statement about every p ≥ 89.
- **Unique decoding, 2w ≤ r.** The bound B ≤ n is attained by RS[8,2] over F_17 at w = 3 (B = 8). RS[8,4] stays below it at w = 2 (7, then 6, against 8). For RS[16,8] at w = 3 the interval ends at 13 and not at n = 16: this is the bound of Theorem 4.9, item 2, of the survey, which applies for (r + 1)/3 ≤ w < r/2 (PRIOR_ART.md, section 2).
- **A lower bound that meets the upper bound.** For RS[8,1] over F_17 at w = 6 the heuristic search stores a pair for which all 17 challenges are bad. Since B ≤ p, this gives B = 17. The same happens for RS[16,8] over F_17 at w = 5 and 6. These cells keep the status `≥ B`, because no exhaustive program ran on them: the value rests on the checked pair and on the bound B ≤ p.
- **RS[16,8] at w = 7 = r − 1.** B = 17 over F_17 and B = 97 over F_97 by Jo's Theorem 4.3: with M = C(16, 9) = 11440 > (p − 1)^2 his lower and upper bounds coincide at p. The heuristic search also finds pairs with p bad challenges; that checks the programs and adds nothing to the theorem.

### An observation on Theorem 4.8 of the survey

The survey prints the bound ε_mca ≤ (δn + 1)/|F| for every linear code, under the condition δ ≤ δ_min/3 (Theorem 4.8, quoted from Ames, Hazay, Ishai and Venkitasubramaniam). For an integer budget this reads B ≤ w + 1 whenever 3w ≤ r + 1. At equality, 3w = r + 1, the statement as printed does not hold:

- RS[4,2] over F_5 has δ_min = 3/4 and, at δ = 1/4, B = 4 > 2. This comes from the enumeration of all 5^8 pairs of words, straight from the definition (`verify/check.py`, `tests/test_bounds.py`).
- Three rows of the rs-mca table show the same: B = 10, 12, 16 at w = 1 for RS[10,8] over F_11, RS[12,10] over F_13 and RS[16,14] over F_17.
- In this campaign, RS[16,8] over F_17 at w = 3 has r = 8 and δ = 3/16 = δ_min/3. A stored pair of words has 5 bad challenges, 0, 1, 7, 14 and 15, above w + 1 = 4. The pair passes the independent checker (`results/runs/rs16-8_p17_w3_incidence.json`).

With the strict condition 3w ≤ r, the bound agrees with every value in the tables, and `search/bounds.py` uses it only in that form.

This is an observation about the statement as printed in the survey. The original paper was not read, so nothing is said here about its own statement.

## How the search works

**Reduction to lines.** Let H be the r × n parity-check matrix with H[j][i] = x_i^(j+1), where x_0, …, x_(n−1) are the points of L. For a set T of w positions, let V_T be the span of the columns of H indexed by T. A pair (u0, u1) has syndromes s0 = H·u0 and d = H·u1, and γ is bad for the pair exactly when some T has s0 + γ·d in V_T and d not in V_T. The number of bad challenges therefore depends only on the line γ ↦ s0 + γ·d of F_p^r, and the maximum over the p^(2n) pairs of words becomes a maximum over the lines of F_p^r. The rs-mca note uses the same reduction to syndrome classes.

Three programs compute the maximum exhaustively, by two methods. One program searches without being exhaustive.

- `search/lines.c` (method 1, with a table). It tabulates, for every point of F_p^r, the sets T whose V_T contains the point, then enumerates the lines: directions d up to a scalar and up to the cyclic rotation of the domain, base points s0 modulo d and up to a scalar. The table has p^r entries: about 11 GB for RS[8,4] at p = 193.
- `search/functionals.c` (method 1, no table). It enumerates the same lines. For each T it keeps the r − w linear forms that vanish on V_T; on a given line a set T yields at most one candidate γ, which is then tested against every form. It was written without reading `lines.c`.
- `search/incidence.c` (method 2). A line with at least two bad challenges passes through a point of V_T1 and a point of V_T2 for two different sets. The program enumerates the pairs (T1, T2), with T1 up to rotation, and the pairs of points, up to a common scalar. The maximum is at least 2, so this is exhaustive for the maximum. The cost grows like C(n, w)^2·p^(2w): it suits small w.
- `search/lower.py` (heuristic). It builds lines that pass through points of several V_T at chosen values of γ, then perturbs the best line found, within a time budget (600 s per cell in the campaign, seed 0). It yields a pair of words and the status `≥ B`, never an exact value.

`search/lines.py` is a numpy version of method 1. The tests use it as a reference, and `search/kernel.py` uses it to recount the bad challenges of the line returned by each C program.

Method 1 enumerates about p^(2r−3)/n lines. That is within reach for RS[8,4] (r = 4) up to p = 193 and for RS[8,2] (r = 6) at p = 17, and out of reach for RS[8,1] (r = 7) and RS[16,8] (r = 8), where only `incidence` and the heuristic run. Which program runs on which cell is the list `CELLS` in `search/campaign.py`.

## Certification

A cell is **`exact`** when three conditions hold.

1. At least two separately written exhaustive programs report the same maximum.
2. Every pair of words stored for the cell passes the independent checker `verify/check.py`.
3. The controls pass: the value lies in the interval proved in the literature (`search/bounds.py`), and B does not decrease when w increases.

Two programs do not always mean two methods. `lines` and `functionals` are two programs for the same method: they enumerate the same family of lines, reduced by the same symmetries (scaling, and the cyclic rotation of the domain), and differ in how they count the bad challenges of a line. `incidence` is the other method: it enumerates pairs of sets of positions. Of the 27 `exact` cells, 20 are confirmed by both methods and 7 by the two line programs only: RS[8,4] at w = 3 for p = 41, 73, 89, 97, 113, and RS[8,2] at w = 4 and 5.

What each value rests on:

- **The checker certifies a lower bound.** `verify/check.py` uses the standard library only and shares no code with `search/`. It applies the definition to the words, not to syndromes: for every S with |S| ≥ n − w it tests by interpolation whether u0, u1 and u0 + γ·u1 agree with codewords on S. It rejects a file if p is not prime, if the domain is not made of the n distinct n-th roots of unity written as integers from 0 to p − 1, or if a word is not a list of n such integers. It certifies that the stored pair has exactly the listed bad challenges, hence that B is at least the value.
- **Where the value equals the upper end `hi` of its proved interval, exhaustive search is not needed.** The checked pair gives B ≥ value and the cited theorem gives B ≤ value, provided the cited bound holds as it is used here. This is the case for 25 of the 37 cells that have an exhaustive value: 17 of the 27 `exact` cells and 8 of the 10 `exact (1 program)` cells. The bound is, by cell:
  - hi = w + 1, the 16 cells with 3w ≤ r: Theorem 4.8 of the survey in its strict form. Its original source was not read, and the survey prints it with a condition that fails at equality (see "Results"), so the strict form is taken on trust. These 16 values are also found by exhaustive search, by both methods for the 10 `exact` ones.
  - hi = p, 3 cells (RS[8,4] at w = 3 for p = 17 and 41, RS[8,2] at w = 5): trivial, a challenge is a field element.
  - hi = n, 1 cell (RS[8,2] at w = 3): Theorem 4.9, item 1, of the survey, the unique-decoding bound, which the survey takes from a paper that was not read.
  - hi = 56 = C(8, 5), 5 cells (RS[8,4] at w = 3 for p = 89 to 193): Jo's Theorems 4.2 and 4.3.
- **Where the value is strictly below `hi`, it rests on exhaustive search.** That no pair does better is not certified by the checker; it rests on the programs. There are 12 such cells:
  - RS[8,4] at w = 2 for all eight primes (7 at p = 17, then 6, against 8): both methods, with three programs for p ≤ 113 and `functionals` with `incidence` for p = 137 and 193.
  - RS[8,4] at w = 3 for p = 73 (54 against 56) and RS[8,2] at w = 4 (13 against 17): `lines` and `functionals` only, hence one method. Their agreement does not cross-check the enumeration they share.
  - RS[8,1] at w = 3 (4 against 7) and RS[16,8] over F_17 at w = 3 (5 against 13): `incidence` only, status `exact (1 program)`.
- **In short.** Of the seven cells confirmed by the two line programs only, five equal their upper bound and two rest on the shared enumeration. Of the ten cells with one program, eight equal their upper bound and two rest on that single program.
- **The shared enumeration is cross-checked elsewhere:** by `incidence`, which enumerates differently, on the cells where it runs; by the numpy reference with the rotation symmetry switched off (RS[8,4] over F_17); and by the direct enumeration on tiny codes (see "Controls").
- **There is no formal proof object.** The exhaustive programs are C code, tested against each other, against the definition on tiny codes, and against the 21 published values.

Other statuses:

- `exact (1 program)`: a single exhaustive program ran. The value is not independently confirmed.
- `≥ B`: only the heuristic ran. The number is a lower bound, witnessed by a checked pair.
- `not computed`: no result file.

Flags, any of which makes `search.summarize` exit with a non-zero code:

- `MISMATCH`: exhaustive results disagree, or a lower bound exceeds an exhaustive value.
- `BAD WITNESS`: a stored pair fails the independent check.
- `CONTROL FAILED`: an exhaustive value outside the proved interval, a lower bound above it, or a value at a smaller w above an exact value at a larger w.

A flagged cell is never shown as plain `exact`.

## Controls

- **Direct enumeration.** `verify/check.py` can enumerate all p^(2n) pairs of words of a tiny code. For RS[3,1] over F_7 at w = 1, RS[4,2] over F_5 at w = 1, and RS[4,1] over F_5 at w = 1 and 2, it finds B = 3, 4, 2, 5. `functionals`, `incidence` and the numpy reference return the same four values (`tests/`).
- **The C program `lines`** is checked against the numpy reference on RS[16,12] over F_17 at w = 1, 2, 3, and against the values 2, 7, 17 and 2, 6, 41 on RS[8,4] over F_17 and F_41.
- **Published values.** The C programs reproduce the 21 values of the rs-mca table, with the coverage stated under "Status" (`tests/test_literature.py`).
- **Symmetry.** The numpy reference gives 2, 7, 17 for RS[8,4] over F_17 with the rotation symmetry on and with it off, and in both modes it agrees with the direct enumeration on the four cases above.
- **Plateau.** For RS[4,2] over F_5 the direct enumeration gives 1, 4, 4, 4 at w = 0, 1, 2, 3: the value no longer moves from w = r − 1 on, which is why only 1 ≤ w ≤ r − 1 is tabulated.
- **Threads.** `lines` and `functionals` return the same maximum with 1 and with 4 threads (RS[8,4] over F_41 at w = 2).
- **Proved interval and monotonicity.** Every result is compared with `search/bounds.py` and with the neighbouring budgets; a failure raises `CONTROL FAILED`. No cell is flagged.
- **Results, summary and README.** `tests/test_results.py` rebuilds the summary from `results/runs/` and compares it with `results/SUMMARY.md` and with the tables of this README.

## Hardware and runs

Everything ran on one laptop: Intel Core Ultra 5 125U, 16 GB of RAM, Debian 13, gcc 14.2 with OpenMP. The campaign used 12 threads. The second machine planned for the five largest runs was not available (see "Status").

The 91 runs took about 14 hours in total (sum of the field `seconds` of the result files, 50367 s). The longest are `incidence` on RS[16,8] over F_17 at w = 3 (5382 s), then `functionals` and `lines` on RS[8,2] at w = 4 (3430 s and 3218 s). Each heuristic run has a budget of 600 s. These figures are indicative: the laptop was suspended during some runs.

The files that produce the results (`search/lines.c`, `search/functionals.c`, `search/incidence.c`, `search/kernel.py`, `search/campaign.py`, `search/lower.py`, `search/lines.py` and `search/rs.py`) have not changed since before the campaign started: in the git history their last change is earlier than the first result file.

## Result files

Each run writes one JSON file, `results/runs/rs{n}-{k}_p{p}_w{w}_{method}.json`, with these fields:

- `n`, `k`, `p`, `w`: length, dimension, field size and error budget of the cell.
- `method`: the program that ran: `lines`, `functionals`, `incidence` or `lower`.
- `kernel`: `c` for the three C programs, `numpy` for `lower`.
- `exhaustive`: `true` for the three exhaustive programs, `false` for `lower`.
- `max_bad`: the number of bad challenges of the stored pair of words. It is the maximum B if `exhaustive` is `true`, and a lower bound on B otherwise.
- `domain`: the n points of L in the order 1, ω, …, ω^(n−1), where ω = g^((p−1)/n) and g is the smallest primitive root modulo p.
- `u0`, `u1`: a pair of words with `max_bad` bad challenges, each a list of n values in the order of `domain`. Each word is rebuilt from a syndrome, so only its first n − k entries can be non-zero.
- `bad`: the bad challenges of that pair, sorted. For a C program the list is recounted in Python from the line the program returns (`search/kernel.py`), and the run fails if the count differs from the program's.
- `lines`: how much the program examined. For `lines` and `functionals` it is the number of lines enumerated. For `incidence` it is the number of configurations (T1, T2, p1, p2) examined, so a line can be counted several times. For `lower` it is the number of candidate lines tried.
- `seconds`: wall-clock time of the run. For a C program it covers the execution of the compiled program, without the compilation and the recount.

## Layout

    search/rs.py           domain, parity-check matrix, syndromes
    search/lines.py        method 1 in numpy (reference); bad challenges of one line
    search/lines.c         method 1 with a table of F_p^r
    search/functionals.c   method 1 without a table (linear forms)
    search/incidence.c     method 2 (pairs of sets of positions)
    search/kernel.py       compiles and runs the C programs, recounts their best line
    search/lower.py        heuristic lower bounds
    search/bounds.py       interval proved in the literature for one cell
    search/campaign.py     the campaign: one result file per run in results/runs/
    search/summarize.py    re-checks every stored pair, writes results/SUMMARY.md
    verify/check.py        independent checker (stdlib only); direct enumeration for tiny codes
    tests/                 pytest suite
    results/               result files and SUMMARY.md
    docs/                  design (French) and plan
    PRIOR_ART.md           literature
    REPORT.md              report in French, with the certainty of each result

## Reproduce

Linux, Python 3.13, gcc with OpenMP.

    python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
    .venv/bin/python -m pytest                            # -m "not slow" skips the numpy run at p = 41 and the check of the stored results
    .venv/bin/python -m search.campaign --host laptop     # 91 runs; --only name1,name2 for a subset
    .venv/bin/python -m search.summarize                  # re-checks every stored pair, writes results/SUMMARY.md
    .venv/bin/python -m verify.check results/runs/rs16-8_p17_w3_incidence.json

The C programs are compiled on demand by `search/kernel.py` into `build/` (`gcc -O3 -march=native -fopenmp`).

Options of `search.campaign`: `--host laptop` or `--host ryzen`, `--only`, `--out-dir` (default `results/runs`), `--threads` (default: the OpenMP default), `--lower-seconds` (default 600). `--host ryzen` selects the five deferred runs; `ryzen` is the label of the larger machine they were planned for, and `lines` at p = 193 needs about 11 GB of memory. Options of `search.summarize`: `--runs` (default `results/runs`) and `--out` (default `results/SUMMARY.md`); it exits with code 0 only if no file is rejected and no cell is flagged, and it stops with an error, writing nothing, if the `--runs` directory does not exist.

With `results/runs/` in place, `search.campaign` recomputes nothing: it skips every run whose result file exists and matches the cell. To recompute, write elsewhere:

    .venv/bin/python -m search.campaign --host laptop --out-dir /tmp/runs
    .venv/bin/python -m search.summarize --runs /tmp/runs --out /tmp/SUMMARY.md

A single run: `.venv/bin/python -m search.campaign --only rs8-4_p73_w3_functionals --out-dir /tmp/runs`.

Rough times on the laptop above: about 9 minutes for the test suite, and about 14 hours for the campaign.

Two things are not reproduced bit for bit. The heuristic runs are bounded by time, so another machine can return another pair and another lower bound. An exhaustive program may store a different pair from one run to the next, because ties between lines are broken by thread scheduling; the maximum does not change.

## Prior art

See [PRIOR_ART.md](PRIOR_ART.md).
