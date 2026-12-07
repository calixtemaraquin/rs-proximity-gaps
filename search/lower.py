"""Heuristic lower bounds: lines with many bad challenges, found by random construction and local search."""
import random
import time

import numpy as np

from search.lines import _check_budget, bad_on_line
from search.rs import parity_check, subgroup, word_from_syndrome


def _random_null_vector(M, p, rng):
    """Random solution x of M x = 0 mod p (M a list of rows), or None when only x = 0 exists."""
    ncols, rows, piv = len(M[0]), [list(r) for r in M], []
    for c in range(ncols):
        i = next((i for i in range(len(piv), len(rows)) if rows[i][c]), None)
        if i is None:
            continue
        j = len(piv)
        rows[j], rows[i] = rows[i], rows[j]
        inv = pow(rows[j][c], -1, p)
        rows[j] = [v * inv % p for v in rows[j]]
        for t in range(len(rows)):
            if t != j and rows[t][c]:
                f = rows[t][c]
                rows[t] = [(a - f * b) % p for a, b in zip(rows[t], rows[j])]
        piv.append(c)
    free = [c for c in range(ncols) if c not in piv]
    if not free:
        return None
    x = [0] * ncols
    for c in free:
        x[c] = rng.randrange(p)
    for j, c in enumerate(piv):
        x[c] = -sum(rows[j][f] * x[f] for f in free) % p
    return x


def _construct(p, H, w, m, rng):
    """Line through points P_i in V_Ti (distinct random T_i) at parameters gamma_i, i < m, gamma_0 = 0, gamma_1 = 1."""
    r, n = H.shape
    Hs = [H[:, sorted(rng.sample(range(n), w))] for _ in range(m)]
    gam = [0, 1] + rng.sample(range(2, p), m - 2)
    # P_i = (1 - g_i) P_0 + g_i P_1 for i >= 2, unknowns a_0..a_{m-1} with P_i = Hs[i] a_i
    M = []
    for i in range(2, m):
        for row in range(r):
            line = [0] * (m * w)
            for t, c in ((0, 1 - gam[i]), (1, gam[i]), (i, -1)):
                for j in range(w):
                    line[t * w + j] = c * int(Hs[t][row][j]) % p
            M.append(line)
    a = _random_null_vector(M or [[0] * (m * w)], p, rng)
    if a is None:
        return None
    P0, P1 = (np.array(Hs[t]) @ np.array(a[t * w:(t + 1) * w]) % p for t in (0, 1))
    return P0, (P1 - P0) % p


def best_line(p, n, k, w, seconds, seed):
    """Best line found within the time budget (always at least 2 bad challenges); never exact."""
    _check_budget(n, k, w)
    t0 = time.time()
    rng = random.Random(seed)
    r, H = n - k, parity_check(p, n, k)
    mmax = 2
    while (mmax + 1) * w > (mmax - 1) * r and mmax + 1 <= p:
        mmax += 1
    best, best_bad, lines = None, [], 0
    while len(best_bad) < 2 or time.time() - t0 < seconds:
        if best is not None and rng.random() < 0.5:  # local move: re-draw one coordinate of s0 or d
            cand = [best[0].copy(), best[1].copy()]
            cand[rng.randrange(2)][rng.randrange(r)] = rng.randrange(p)
        else:
            cand = _construct(p, H, w, rng.randint(2, mmax), rng)
            if cand is None:
                continue
        lines += 1
        bad = bad_on_line(p, n, k, w, cand[0], cand[1]) if cand[1].any() else []
        if len(bad) >= len(best_bad):
            best, best_bad = cand, bad
    s0, d = (tuple(int(x) for x in v) for v in best)
    return {"n": n, "k": k, "p": p, "w": w, "method": "lower", "kernel": "numpy", "exhaustive": False,
            "max_bad": len(best_bad), "domain": subgroup(p, n),
            "u0": [int(x) for x in word_from_syndrome(p, H, s0)],
            "u1": [int(x) for x in word_from_syndrome(p, H, d)],
            "bad": best_bad, "lines": lines, "seconds": time.time() - t0}
