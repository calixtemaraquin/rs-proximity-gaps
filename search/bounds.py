"""Proved two-sided bounds on B(p, n, k, w); sources and context in PRIOR_ART.md, sections 2 to 4.

Notation: r = n - k, a = n - w, a' = max(a, k + 1), M = C(n, k + 1).
"""
from math import comb


def known_bounds(n, k, p, w):
    """Return (lo, hi) with lo <= B(p, n, k, w) <= hi, for 1 <= w <= r - 1."""
    r = n - k
    if not (1 <= k < n and 1 <= w <= r - 1):
        raise ValueError(f"invalid parameters n={n} k={k} w={w}")
    a = max(n - w, k + 1)
    m = comb(n, k + 1)
    hi = [p]  # a challenge is a field element
    if 3 * w <= r:
        # [ABF26, Thm 4.8], used in the strict form 3w <= r: as printed (delta <= delta_min/3) it fails
        # at 3w = r + 1, e.g. RS[4,2] over F_5 has B = 4 > 2; see PRIOR_ART.md, section 2
        hi.append(w + 1)
    if 2 * w <= r:
        hi.append(n)  # [ABF26, Thm 4.9 item 1]
    if 3 * w >= r + 1 and 2 * w < r:
        # [ABF26, Thm 4.9 item 2 and Remark 4.10]: max{n(r-w)/(w(r-2w)), w+1}, limit gamma -> 1; B is an integer
        hi.append(max(n * (r - w) // (w * (r - 2 * w)), w + 1))
    hi += [comb(n, j) // comb(a - 1, j - 1) for j in range(k + 1, a + 1)]  # [Jo, Thm 4.2]
    lo = [min(w, p)]  # [ABF26, Lemma 4.16]
    if w >= r - 1:
        lo.append(-(-m * p // (p + m - 1)))  # [Jo, Thm 4.3], ceiling of M p / (p + M - 1)
        if p > comb(m, 2):
            return m, m  # [Jo, Thm 4.3], exact value
    return max(lo), min(hi)
