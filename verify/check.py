"""Reference checker: applies the definition of a bad challenge directly on words.

Standard library only; deliberately independent of search/.
"""
import json
import sys
from itertools import combinations, product
from math import isqrt


def _in_code(p, xs, ys, k):
    """Do the points (xs, ys) lie on a polynomial of degree < k? Interpolate on k points, test the rest."""
    if len(xs) <= k:
        return True
    for x, y in zip(xs[k:], ys[k:]):
        v = 0
        for i in range(k):
            t = ys[i]
            for j in range(k):
                if j != i:
                    t = t * (x - xs[j]) * pow(xs[i] - xs[j], -1, p) % p
            v += t
        if v % p != y % p:
            return False
    return True


def bad_challenges(p, domain, k, w, u0, u1):
    """Sorted gamma in F_p such that, for some S with |S| >= n - w, u0 + gamma*u1 agrees with a
    codeword on S while u0 and u1 do not both agree with codewords on S."""
    n = len(domain)
    bad = set()
    for m in range(min(w, n) + 1):
        for removed in combinations(range(n), m):
            S = [i for i in range(n) if i not in removed]
            xs = [domain[i] for i in S]
            if _in_code(p, xs, [u0[i] for i in S], k) and _in_code(p, xs, [u1[i] for i in S], k):
                continue
            for g in range(p):
                if g not in bad and _in_code(p, xs, [(u0[i] + g * u1[i]) % p for i in S], k):
                    bad.add(g)
    return sorted(bad)


def _domain(p, n):
    """Subgroup of order n (any generator gives the same set, so the maximum is unaffected)."""
    g = next(g for g in range(1, p) if len({pow(g, e, p) for e in range(1, p)}) == p - 1)
    return [pow(pow(g, (p - 1) // n, p), i, p) for i in range(n)]


def max_bad_naive(p, n, k, w):
    """Max number of bad challenges over ALL p^(2n) pairs of words (u0, u1), straight from the
    definition: no coset or syndrome reduction. For speed, each word is first tested once against
    every set S with |S| >= n - w (bitmask of the S where it agrees with a codeword); a pair is then
    scored per gamma by bitmask arithmetic, which visits the same (pair, gamma, S) combinations."""
    domain = _domain(p, n)
    sets = [[i for i in range(n) if i not in rem]
            for m in range(min(w, n) + 1) for rem in combinations(range(n), m)]
    words = list(product(range(p), repeat=n))
    index = {u: j for j, u in enumerate(words)}
    mask = [sum(1 << t for t, S in enumerate(sets)
                if _in_code(p, [domain[i] for i in S], [u[i] for i in S], k)) for u in words]
    scaled = [[index[tuple(g * a % p for a in u)] for u in words] for g in range(p)]
    add = [[index[tuple((a + b) % p for a, b in zip(u, v))] for v in words] for u in words]
    best = 0
    for i0, row in enumerate(add):
        for i1 in range(len(words)):
            both = mask[i0] & mask[i1]
            cnt = sum(1 for g in range(p) if mask[row[scaled[g][i1]]] & ~both)
            best = max(best, cnt)
    return best


def _residues(xs, p):
    """Is xs a list of integers x with 0 <= x < p? (bool and float are refused)"""
    return isinstance(xs, list) and all(type(x) is int and 0 <= x < p for x in xs)


def check_file(path):
    """True iff the witness file is internally consistent with the definition: p prime, the domain the
    n distinct n-th roots of unity of F_p, words of length n over F_p, and the listed bad challenges."""
    try:
        with open(path) as f:
            d = json.load(f)
        n, k, p, w, dom = d["n"], d["k"], d["p"], d["w"], d["domain"]
        if type(p) is not int or p < 2 or any(p % q == 0 for q in range(2, isqrt(p) + 1)):
            return False
        if not _residues(dom, p) or len(dom) != n or len(set(dom)) != n or any(pow(x, n, p) != 1 for x in dom):
            return False
        if not all(_residues(d[u], p) and len(d[u]) == n for u in ("u0", "u1")):
            return False
        bad = bad_challenges(p, dom, k, w, d["u0"], d["u1"])
        return bad == d["bad"] and len(bad) == d["max_bad"]
    except (OSError, ValueError, KeyError, TypeError):
        return False


if __name__ == "__main__":
    ok = check_file(sys.argv[1])
    print("OK" if ok else "FAIL")
    sys.exit(0 if ok else 1)
