"""Exhaustive search over lines s0 + g*d of syndrome space F_p^r (method 1, numpy reference)."""
import itertools
from functools import lru_cache
from math import comb

import numpy as np

from search.rs import parity_check, subgroup, word_from_syndrome


def _check_budget(n, k, w):
    if not 1 <= w <= n - k - 1:
        raise ValueError(f"budget w={w} must satisfy 1 <= w <= r-1 = {n - k - 1}")


def _left_null(p, A):
    """Rows y with y @ A = 0 mod p, for A of shape (r, w): the functionals vanishing on its columns."""
    r, w = A.shape
    M = [[int(A[i][j]) for j in range(w)] + [int(i == c) for c in range(r)] for i in range(r)]
    row = 0
    for c in range(w):  # eliminate on the A part; the identity part tracks the row combinations
        piv = next((i for i in range(row, r) if M[i][c]), None)
        if piv is None:
            continue
        M[row], M[piv] = M[piv], M[row]
        inv = pow(M[row][c], -1, p)
        M[row] = [v * inv % p for v in M[row]]
        for i in range(r):
            if i != row and M[i][c]:
                f = M[i][c]
                M[i] = [(a - f * b) % p for a, b in zip(M[i], M[row])]
        row += 1
    return np.array([m[w:] for m in M[row:]], dtype=np.int64).reshape(-1, r)


@lru_cache(maxsize=None)
def _functionals(p, n, k, w):
    """For each w-subset T: matrix N_T with x in V_T <=> N_T x = 0."""
    H = parity_check(p, n, k)
    return [_left_null(p, H[:, list(T)]) for T in itertools.combinations(range(n), w)]


def bad_on_line(p, n, k, w, s0, d):
    """Sorted bad challenges g of the line s0 + g*d: some T has s0 + g*d in V_T and d not in V_T."""
    _check_budget(n, k, w)
    s0, d = np.array(s0, dtype=np.int64), np.array(d, dtype=np.int64)
    bad = set()
    for N in _functionals(p, n, k, w):
        a, b = N @ s0 % p, N @ d % p
        i = next((i for i in range(len(b)) if b[i]), None)
        if i is None:  # d in V_T
            continue
        g = -int(a[i]) * pow(int(b[i]), -1, p) % p
        if not ((a + g * b) % p).any():
            bad.add(g)
    return sorted(bad)


def _normalise(v, p):
    """Scale so that the first non-zero coordinate is 1."""
    inv = pow(int(next(x for x in v if x)), -1, p)
    return tuple(int(x) * inv % p for x in v)


def max_bad_lines(p, n, k, w, *, symmetry=True):
    r = n - k
    _check_budget(n, k, w)
    domain = subgroup(p, n)
    H = parity_check(p, n, k)
    pw = p ** np.arange(r, dtype=np.int64)
    Ts = list(itertools.combinations(range(n), w))
    W = -(-comb(n, w) // 64)
    # table[point] = bitset of the T with point in V_T
    table = np.zeros((p ** r, W), dtype=np.uint64)
    coef = np.array(list(itertools.product(range(p), repeat=w)), dtype=np.int64)
    for t, T in enumerate(Ts):
        idx = ((coef @ H[:, list(T)].T) % p) @ pw
        table[idx, t // 64] |= np.uint64(1) << np.uint64(t % 64)
    D = np.array([pow(domain[1], j + 1, p) for j in range(r)], dtype=np.int64)  # cyclic rotation
    gam = np.arange(p, dtype=np.int64)
    bases = {}  # pivot j -> base points s0 with s0[j] = 0, up to scale
    for j in range(r):
        pts = [np.zeros(r, dtype=np.int64)]
        for v in itertools.product(range(p), repeat=r - 1):
            if next((x for x in v if x), 0) == 1:
                s = np.zeros(r, dtype=np.int64)
                s[[i for i in range(r) if i != j]] = v
                pts.append(s)
        bases[j] = np.array(pts)
    best, witness, lines = -1, None, 0
    for v in itertools.product(range(p), repeat=r):
        if next((x for x in v if x), 0) != 1:  # projective direction: first non-zero is 1
            continue
        if symmetry:  # keep one direction per orbit of s_j -> w^(j+1) s_j
            cur, keep = np.array(v, dtype=np.int64), True
            for _ in range(n - 1):
                cur = cur * D % p
                if _normalise(cur, p) < v:
                    keep = False
                    break
            if not keep:
                continue
        d = np.array(v, dtype=np.int64)
        S0 = bases[next(i for i, x in enumerate(v) if x)]
        idx = ((S0[:, None, :] + gam[None, :, None] * d) % p) @ pw
        bad = ((table[idx] & ~table[int(d @ pw)]) != 0).any(axis=2)
        cnt = bad.sum(axis=1)
        lines += len(S0)
        if int(cnt.max()) > best:
            best = int(cnt.max())
            witness = (tuple(int(x) for x in S0[int(cnt.argmax())]), v)
    s0, d = witness
    return {"n": n, "k": k, "p": p, "w": w, "method": "lines", "kernel": "numpy",
            "exhaustive": True, "max_bad": best, "domain": domain,
            "u0": [int(x) for x in word_from_syndrome(p, H, s0)],
            "u1": [int(x) for x in word_from_syndrome(p, H, d)],
            "bad": bad_on_line(p, n, k, w, s0, d), "lines": lines}
