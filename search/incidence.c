/* Method 2: incidence search for B(p, n, k, w).   Usage: incidence p n k w threads
 *
 * In syndrome space F_p^r (r = n - k) a pair of words is a line s0 + g*d.  The challenge g is bad iff some
 * w-subset T has s0 + g*d in V_T and d not in V_T, V_T = span of the columns of H indexed by T,
 * H[j][i] = x_i^(j+1), x_i = om^i, om = g0^((p-1)/n), g0 the smallest primitive root.
 *
 * Why only some lines are enumerated.  If g1 != g2 are both bad, with witnesses T1 and T2, then T1 != T2 (two
 * points of the line in V_T1 would put d in V_T1).  So the line passes through p1 in V_T1 and p2 in V_T2 with
 * T1 != T2, and d = p2 - p1 lies neither in V_T1 nor in V_T2.  Conversely, enumerating all
 * (T1, T2, p1 in V_T1, p2 in V_T2) with these conditions reaches every line with at least two bad challenges.
 * The maximum is at least 2 when w <= r - 1 (two columns of H), so this is exhaustive for the maximum.
 * Lines with d in V_T1 or V_T2 are skipped (they are not needed by the argument above).
 *
 * Reductions (nothing else is dropped):
 *  - T1 up to cyclic rotation of the positions: the diagonal map s_j -> om^(j+1) s_j is invertible, linear, sends
 *    column i of H to column i+1 (om^n = 1), hence V_T to V_{T+1} and lines to lines, preserving the bad
 *    challenges.  T2 ranges over ALL subsets other than T1.
 *  - (p1, p2) up to a common non-zero scalar c: every V_T is a subspace, and c*(p1 + g(p2-p1)) has the same
 *    membership pattern, so the bad challenges are unchanged.  p1 = 0 is kept.  Coefficient vectors (a, b) in
 *    F_p^(2w) with p1 = sum a_i col(T1_i), p2 = sum b_i col(T2_i) are normalised with first non-zero entry 1.
 *    (Any w <= r-1 columns of H are independent, so coefficients and points correspond one to one.)
 *
 * Counting: table "point of the union of the V_T -> bitset of the T containing it", filled by enumerating the
 * p^w points of every V_T.  g is bad iff set(x) & ~set(d) != 0; a point absent from the table has empty set. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>

#define MAXR 16
#define MAXW 8
#define MAXT 4096 /* C(n,w) limit: bitsets of at most 64 words */
#define MAXBYTES (1ULL << 31)

static int p, n, k, r, w, keybits;
static uint64_t nT, W; /* number of subsets, bitset words */
static uint32_t *masks; /* subset masks, index = bit number */
static int *cols; /* cols[t*w + i] = position of the i-th element of subset t */
static int Hc[32][MAXR]; /* Hc[i][j] = x_i^(j+1) mod p */
static uint64_t *keys, *bits, slotmask; /* keys store key+1; 0 = empty */
static int logslots;
static const uint64_t zeros[64];

static int fail(const char *msg) { fprintf(stderr, "incidence: %s\n", msg); return 1; }

static int parse(const char *s, uint64_t *out) {
    char *e;
    if (!*s || *s == '-') return 0;
    *out = strtoull(s, &e, 10);
    return !*e;
}

static uint64_t satmul(uint64_t a, uint64_t b) { return (a && b > UINT64_MAX / a) ? UINT64_MAX : a * b; }
static uint64_t powmod(uint64_t b, uint64_t e) { uint64_t x = 1; for (b %= p; e; e >>= 1, b = b * b % p) if (e & 1) x = x * b % p; return x; }

static inline uint64_t pack(const int *x) { uint64_t key = 0; for (int j = 0; j < r; j++) key |= (uint64_t)x[j] << (keybits * j); return key; }
static inline uint64_t slot(uint64_t key) { return (key * 0x9E3779B97F4A7C15ULL) >> (64 - logslots); }

static const uint64_t *lookup(uint64_t key) {
    uint64_t i = slot(key);
    while (keys[i]) { if (keys[i] == key + 1) return bits + i * W; i = (i + 1) & slotmask; }
    return zeros;
}

static void insert(uint64_t key, uint64_t t) {
    uint64_t i = slot(key);
    while (keys[i] && keys[i] != key + 1) i = (i + 1) & slotmask;
    keys[i] = key + 1;
    bits[i * W + t / 64] |= 1ULL << (t % 64);
}

/* point = sum_i c[i] * column(pos[i]) mod p */
static void combine(const int *pos, const int *c, int *out) {
    for (int j = 0; j < r; j++) {
        uint64_t s = 0;
        for (int i = 0; i < w; i++) s += (uint64_t)c[i] * Hc[pos[i]][j];
        out[j] = s % p;
    }
}

int main(int argc, char **argv) {
    uint64_t a[5];
    if (argc != 6) return fail("usage: incidence p n k w threads");
    for (int i = 0; i < 5; i++) if (!parse(argv[i + 1], &a[i])) return fail("non-numeric argument");
    if (a[0] < 3 || a[0] > (1ULL << 30) || a[1] < 1 || a[1] > 32 || a[2] >= a[1] || a[4] > 4096) return fail("parameters out of range");
    p = (int)a[0]; n = (int)a[1]; k = (int)a[2]; w = (int)a[3]; r = n - k;
    for (int q = 2; (uint64_t)q * q <= (uint64_t)p; q++) if (p % q == 0) return fail("p is not prime");
    if ((p - 1) % n) return fail("n does not divide p - 1");
    if (a[3] < 1 || (int)a[3] > r - 1 || r > MAXR || w > MAXW) return fail("w must lie in 1..r-1 (r <= 16, w <= 8)");
    for (keybits = 1; (1ULL << keybits) < (uint64_t)p; keybits++);
    if (r * keybits > 63) return fail("r * ceil(log2 p) > 63");
    if (a[4]) omp_set_num_threads((int)a[4]);

    /* domain and H, as in search/rs.py */
    int g = 2;
    for (;; g++) {
        int ok = 1;
        for (int q = 2; q < p && ok; q++) {
            int isprime = (p - 1) % q == 0;
            for (int d = 2; d * d <= q && isprime; d++) if (q % d == 0) isprime = 0;
            if (isprime && powmod(g, (p - 1) / q) == 1) ok = 0;
        }
        if (ok) break;
    }
    uint64_t om = powmod(g, (p - 1) / n);
    for (int i = 0; i < n; i++) { uint64_t x = powmod(om, i); for (int j = 0; j < r; j++) Hc[i][j] = (int)powmod(x, j + 1); }

    /* subsets in Gosper order */
    uint64_t cnt = 1;
    for (int i = 0; i < w; i++) { cnt = cnt * (uint64_t)(n - i) / (i + 1); if (cnt > MAXT) return fail("C(n,w) too large"); }
    nT = cnt; W = (nT + 63) / 64;
    masks = malloc(nT * sizeof *masks); cols = malloc(nT * w * sizeof *cols);
    if (!masks || !cols) return fail("allocation failed");
    uint32_t m = (1u << w) - 1;
    for (uint64_t t = 0; t < nT; t++) {
        masks[t] = m;
        for (int i = 0, c = 0; i < n; i++) if (m >> i & 1) cols[t * w + c++] = i;
        uint64_t lo = m & -m, hi = m + lo;
        m = (uint32_t)((((m ^ hi) >> 2) / lo) | hi);
    }

    /* table sized from the bound min(C(n,w) p^w, p^r) on the number of distinct points */
    uint64_t pw = 1, pr = 1;
    for (int i = 0; i < w; i++) pw = satmul(pw, p);
    for (int i = 0; i < r; i++) pr = satmul(pr, p);
    uint64_t bound = satmul(nT, pw); if (pr < bound) bound = pr;
    if (bound > (1ULL << 40)) return fail("table too large");
    for (logslots = 4; (1ULL << logslots) < 2 * bound; logslots++);
    uint64_t nslots = 1ULL << logslots; slotmask = nslots - 1;
    if (nslots * (1 + W) * 8 > MAXBYTES) return fail("table too large");
    keys = calloc(nslots, 8); bits = calloc(nslots * W, 8);
    if (!keys || !bits) return fail("allocation failed");
    for (uint64_t t = 0; t < nT; t++)
        for (uint64_t idx = 0; idx < pw; idx++) {
            int c[MAXW], pt[MAXR]; uint64_t v = idx;
            for (int i = 0; i < w; i++, v /= p) c[i] = v % p;
            combine(cols + t * w, c, pt);
            insert(pack(pt), t);
        }

    /* T1 representatives: lexicographically minimal rotation of the mask */
    uint64_t *reps = malloc(nT * sizeof *reps), nreps = 0;
    if (!reps) return fail("allocation failed");
    uint32_t full = n == 32 ? 0xFFFFFFFFu : (1u << n) - 1;
    for (uint64_t t = 0; t < nT; t++) {
        uint32_t x = masks[t]; int minimal = 1;
        for (int s = 1; s < n; s++) { x = ((x << 1) | (x >> (n - 1))) & full; if (x < masks[t]) minimal = 0; }
        if (minimal) reps[nreps++] = t;
    }

    int best = -1; int bs0[MAXR] = {0}, bd[MAXR] = {0}; uint64_t total = 0;
    uint64_t npairs = nreps * nT;
    #pragma omp parallel
    {
        int lbest = -1, ls0[MAXR] = {0}, ld[MAXR] = {0}; uint64_t lines = 0;
        #pragma omp for schedule(dynamic, 1)
        for (uint64_t pr_ = 0; pr_ < npairs; pr_++) {
            uint64_t t1 = reps[pr_ / nT], t2 = pr_ % nT;
            if (t1 == t2) continue;
            for (int lead = 0; lead < 2 * w; lead++) {
                uint64_t rest = 1;
                for (int i = lead + 1; i < 2 * w; i++) rest *= p;
                for (uint64_t mm = 0; mm < rest; mm++) {
                    int c[2 * MAXW] = {0}, p1[MAXR], p2[MAXR], d[MAXR], x[MAXR];
                    c[lead] = 1;
                    uint64_t v = mm;
                    for (int i = 2 * w - 1; i > lead; i--, v /= p) c[i] = v % p;
                    combine(cols + t1 * w, c, p1);
                    combine(cols + t2 * w, c + w, p2);
                    for (int j = 0; j < r; j++) d[j] = (p2[j] - p1[j] + p) % p;
                    const uint64_t *sd = lookup(pack(d));
                    if ((sd[t1 / 64] >> (t1 % 64) & 1) || (sd[t2 / 64] >> (t2 % 64) & 1)) continue;
                    lines++;
                    int nb = 0;
                    memcpy(x, p1, sizeof x);
                    for (int gm = 0; gm < p; gm++) {
                        const uint64_t *sx = lookup(pack(x));
                        uint64_t any = 0;
                        for (uint64_t u = 0; u < W; u++) any |= sx[u] & ~sd[u];
                        nb += any != 0;
                        for (int j = 0; j < r; j++) { x[j] += d[j]; if (x[j] >= p) x[j] -= p; }
                    }
                    if (nb > lbest) { lbest = nb; memcpy(ls0, p1, sizeof ls0); memcpy(ld, d, sizeof ld); }
                }
            }
        }
        #pragma omp critical
        {
            total += lines;
            if (lbest > best) { best = lbest; memcpy(bs0, ls0, sizeof bs0); memcpy(bd, ld, sizeof bd); }
        }
    }
    if (best < 0) return fail("no line examined");
    printf("{\"max_bad\": %d, \"s0\": [", best);
    for (int j = 0; j < r; j++) printf(j ? ", %d" : "%d", bs0[j]);
    printf("], \"d\": [");
    for (int j = 0; j < r; j++) printf(j ? ", %d" : "%d", bd[j]);
    printf("], \"lines\": %llu}\n", (unsigned long long)total);
    return 0;
}
