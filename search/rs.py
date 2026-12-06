"""Reed-Solomon helpers over prime fields: domain, parity-check matrix, syndromes."""
import numpy as np


def subgroup(p, n):
    """[w^0, ..., w^(n-1)] with w = g^((p-1)/n), g the smallest primitive root mod p."""
    if (p - 1) % n:
        raise ValueError("n must divide p - 1")
    primes = [q for q in range(2, p) if (p - 1) % q == 0 and all(q % d for d in range(2, q))]
    g = next(g for g in range(2, p) if all(pow(g, (p - 1) // q, p) != 1 for q in primes))
    w = pow(g, (p - 1) // n, p)
    return [pow(w, i, p) for i in range(n)]


def parity_check(p, n, k):
    """H[j][i] = x_i^(j+1) mod p, j = 0..n-k-1, shape (r, n), dtype int64."""
    xs = subgroup(p, n)
    return np.array([[pow(x, j + 1, p) for x in xs] for j in range(n - k)], dtype=np.int64)


def syndrome(p, H, u):
    return tuple(int(v) % p for v in (H @ np.array(u, dtype=np.int64)) % p)


def word_from_syndrome(p, H, s):
    """Word of length n, zero after the first r positions, with syndrome s."""
    r, n = H.shape
    M = [[int(H[j][i]) for i in range(r)] + [s[j] % p] for j in range(r)]
    for c in range(r):  # Gauss-Jordan mod p; the r x r block is Vandermonde, hence invertible
        piv = next(i for i in range(c, r) if M[i][c])
        M[c], M[piv] = M[piv], M[c]
        inv = pow(M[c][c], -1, p)
        M[c] = [v * inv % p for v in M[c]]
        for i in range(r):
            if i != c and M[i][c]:
                f = M[i][c]
                M[i] = [(a - f * b) % p for a, b in zip(M[i], M[c])]
    return [M[i][r] for i in range(r)] + [0] * (n - r)
