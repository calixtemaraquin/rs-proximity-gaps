"""Reference checker: applies the definition of a bad challenge directly on words.

Standard library only; deliberately independent of search/.
"""
import json
import sys
from itertools import combinations, product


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
    """Max number of bad challenges over all pairs of words. Adding a codeword to u0 or u1 changes
    no agreement set, so it suffices to run over words supported on the first r = n - k positions
    (a complete set of coset representatives: no nonzero codeword has k zeros)."""
    domain = _domain(p, n)
    pad = [0] * k
    words = [list(t) + pad for t in product(range(p), repeat=n - k)]
    return max(len(bad_challenges(p, domain, k, w, u0, u1)) for u0 in words for u1 in words)


def check_file(path):
    """True iff the witness file is internally consistent with the definition."""
    try:
        with open(path) as f:
            d = json.load(f)
        n, k, p, w, dom = d["n"], d["k"], d["p"], d["w"], d["domain"]
        if len(dom) != n or len(set(dom)) != n or any(pow(x, n, p) != 1 for x in dom):
            return False
        if len(d["u0"]) != n or len(d["u1"]) != n:
            return False
        bad = bad_challenges(p, dom, k, w, d["u0"], d["u1"])
        return bad == d["bad"] and len(bad) == d["max_bad"]
    except (OSError, ValueError, KeyError, TypeError):
        return False


if __name__ == "__main__":
    ok = check_file(sys.argv[1])
    print("OK" if ok else "FAIL")
    sys.exit(0 if ok else 1)
