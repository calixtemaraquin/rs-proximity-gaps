# Exact maximal number of bad challenges B(p, n, k, w)

## RS[8, 4]

| w | C(n, w) | unique decoding | p = 17 | p = 41 | p = 73 | p = 89 | p = 97 | p = 113 | p = 137 | p = 193 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 8 | yes | 2 (exact) [1..2] | 2 (exact) [1..2] | 2 (exact) [1..2] | 2 (exact) [1..2] | 2 (exact) [1..2] | 2 (exact) [1..2] | 2 (exact) [1..2] | 2 (exact) [1..2] |
| 2 | 28 | yes | 7 (exact) [2..8] | 6 (exact) [2..8] | 6 (exact) [2..8] | 6 (exact) [2..8] | 6 (exact) [2..8] | 6 (exact) [2..8] | 6 (exact) [2..8] | 6 (exact) [2..8] |
| 3 | 56 |  | 17 (exact) [14..17] | 41 (exact) [24..41] | 54 (exact) [32..56] | 56 (exact) [35..56] | 56 (exact) [36..56] | 56 (exact) [38..56] | 56 (exact (1 program)) [40..56] | 56 (exact (1 program)) [44..56] |

Exhaustive values strictly below the proved upper bound `hi`; they rest on the exhaustive search, the other exhaustive values being fixed by the stored witness and the cited upper bound: p = 17, w = 2; p = 41, w = 2; p = 73, w = 2; p = 73, w = 3; p = 89, w = 2; p = 97, w = 2; p = 113, w = 2; p = 137, w = 2; p = 193, w = 2

Cells that are not plain `exact`:

- p = 137, w = 3: 56 (exact (1 program)) [40..56]; methods: functionals
- p = 193, w = 3: 56 (exact (1 program)) [44..56]; methods: functionals

## RS[8, 2]

| w | C(n, w) | unique decoding | p = 17 |
|---|---|---|---|
| 1 | 8 | yes | 2 (exact) [1..2] |
| 2 | 28 | yes | 3 (exact) [2..3] |
| 3 | 56 | yes | 8 (exact) [3..8] |
| 4 | 70 |  | 13 (exact) [4..17] |
| 5 | 56 |  | 17 (exact) [14..17] |

Exhaustive values strictly below the proved upper bound `hi`; they rest on the exhaustive search, the other exhaustive values being fixed by the stored witness and the cited upper bound: p = 17, w = 4

## RS[8, 1]

| w | C(n, w) | unique decoding | p = 17 |
|---|---|---|---|
| 1 | 8 | yes | 2 (exact (1 program)) [1..2] |
| 2 | 28 | yes | 3 (exact (1 program)) [2..3] |
| 3 | 56 | yes | 4 (exact (1 program)) [3..7] |
| 4 | 70 |  | not computed [4..9] |
| 5 | 56 |  | ≥ 10 [5..14] |
| 6 | 28 |  | ≥ 17 [11..17] |

Exhaustive values strictly below the proved upper bound `hi`; they rest on the exhaustive search, the other exhaustive values being fixed by the stored witness and the cited upper bound: p = 17, w = 3

Cells that are not plain `exact`:

- p = 17, w = 1: 2 (exact (1 program)) [1..2]; methods: incidence
- p = 17, w = 2: 3 (exact (1 program)) [2..3]; methods: incidence
- p = 17, w = 3: 4 (exact (1 program)) [3..7]; methods: incidence
- p = 17, w = 4: not computed [4..9]; methods: none
- p = 17, w = 5: ≥ 10 [5..14]; methods: lower
- p = 17, w = 6: ≥ 17 [11..17]; methods: lower

## RS[16, 8]

| w | C(n, w) | unique decoding | p = 17 | p = 97 |
|---|---|---|---|---|
| 1 | 16 | yes | 2 (exact (1 program)) [1..2] | 2 (exact (1 program)) [1..2] |
| 2 | 120 | yes | 3 (exact (1 program)) [2..3] | 3 (exact (1 program)) [2..3] |
| 3 | 560 | yes | 5 (exact (1 program)) [3..13] | ≥ 4 [3..13] |
| 4 | 1820 | yes | ≥ 7 [4..16] | ≥ 6 [4..16] |
| 5 | 4368 |  | ≥ 17 [5..17] | ≥ 12 [5..97] |
| 6 | 8008 |  | ≥ 17 [6..17] | ≥ 74 [6..97] |
| 7 | 11440 |  | ≥ 17 [=17] | ≥ 97 [=97] |

Exhaustive values strictly below the proved upper bound `hi`; they rest on the exhaustive search, the other exhaustive values being fixed by the stored witness and the cited upper bound: p = 17, w = 3

Cells determined by a theorem (lo = hi): p = 17, w = 7; p = 97, w = 7

Cells that are not plain `exact`:

- p = 17, w = 1: 2 (exact (1 program)) [1..2]; methods: incidence
- p = 17, w = 2: 3 (exact (1 program)) [2..3]; methods: incidence
- p = 17, w = 3: 5 (exact (1 program)) [3..13]; methods: incidence
- p = 17, w = 4: ≥ 7 [4..16]; methods: lower
- p = 17, w = 5: ≥ 17 [5..17]; methods: lower
- p = 17, w = 6: ≥ 17 [6..17]; methods: lower
- p = 17, w = 7: ≥ 17 [=17]; methods: lower
- p = 97, w = 1: 2 (exact (1 program)) [1..2]; methods: incidence
- p = 97, w = 2: 3 (exact (1 program)) [2..3]; methods: incidence
- p = 97, w = 3: ≥ 4 [3..13]; methods: lower
- p = 97, w = 4: ≥ 6 [4..16]; methods: lower
- p = 97, w = 5: ≥ 12 [5..97]; methods: lower
- p = 97, w = 6: ≥ 74 [6..97]; methods: lower
- p = 97, w = 7: ≥ 97 [=97]; methods: lower

## Totals

exact: 27; exact (1 program): 10; not computed: 1; ≥ B: 11

## Legend

- `[lo..hi]`: interval proved in the literature (`search/bounds.py`, `PRIOR_ART.md`); `[=v]` when a theorem fixes the value.
- `exact`: at least two separately written exhaustive programs agree, every witness passes the independent checker and the controls pass; `lines` and `functionals` are two programs for the same method (the same family of lines, counted differently), `incidence` is the other method.
- `exact (1 program)`: a single exhaustive program; not independently confirmed.
- `≥ B`: only non-exhaustive searches; B is a lower bound.
- `MISMATCH`: exhaustive results disagree, or a lower bound exceeds an exhaustive value.
- `BAD WITNESS`: a stored witness fails the independent check.
- `CONTROL FAILED`: an exhaustive value outside the proved interval, a lower bound above it, or a value at a smaller w above an exact value at a larger w.
- `not computed`: no result file.
- unique decoding: rows with 2w < n - k + 1.
