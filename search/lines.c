/* Exhaustive line search (method 1): usage  lines p n k w threads  (threads 0 = OpenMP default).
   Same mathematics as search/lines.py: lines s0 + g*d of F_p^r, directions d modulo scalar and modulo the
   rotation s_j -> omega^(j+1) s_j, base points s0 modulo d and scalar. Prints one JSON line. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>

#define MAXR 16
typedef uint64_t u64;

static u64 P;
static int R;

static u64 powmod(u64 b, u64 e) {
    u64 r = 1;
    b %= P;
    for (; e; e >>= 1, b = b * b % P)
        if (e & 1) r = r * b % P;
    return r;
}

static int fail(const char *msg) {
    fprintf(stderr, "lines: %s\n", msg);
    return 1;
}

static int parse(const char *s, u64 *out) {
    char *end;
    if (!*s || *s == '-') return 0;
    *out = strtoull(s, &end, 10);
    return *end == 0;
}

/* first non-zero coordinate scaled to 1 */
static void normalise(const u64 *v, u64 *out) {
    int i = 0;
    while (i < R && !v[i]) i++;
    u64 inv = i < R ? powmod(v[i], P - 2) : 1;
    for (int j = 0; j < R; j++) out[j] = v[j] * inv % P;
}

static u64 index_of(const u64 *v) {
    u64 x = 0;
    for (int j = R - 1; j >= 0; j--) x = x * P + v[j];
    return x;
}

int main(int argc, char **argv) {
    u64 n, k, w, threads;
    if (argc != 6 || !parse(argv[1], &P) || !parse(argv[2], &n) || !parse(argv[3], &k) ||
        !parse(argv[4], &w) || !parse(argv[5], &threads))
        return fail("usage: lines p n k w threads (non-negative integers)");
    if (P < 3 || P > 100000 || n < 2 || n > 64 || k >= n || (P - 1) % n) return fail("need 2 <= n <= 64, k < n, n | p - 1");
    R = (int)(n - k);
    if (R > MAXR || w < 1 || w > (u64)R - 1) return fail("budget w must satisfy 1 <= w <= r - 1 (r <= 16)");
    if (w > 8) return fail("w > 8 not supported");
    if (threads) omp_set_num_threads((int)threads);

    /* domain and parity-check matrix, as search/rs.py */
    u64 g = 2, pr[32], np = 0, m = P - 1;
    for (u64 q = 2; q * q <= m; q++)
        if (m % q == 0) {
            pr[np++] = q;
            while (m % q == 0) m /= q;
        }
    if (m > 1) pr[np++] = m;
    for (;; g++) {
        int ok = 1;
        for (u64 i = 0; i < np; i++) ok &= powmod(g, (P - 1) / pr[i]) != 1;
        if (ok) break;
    }
    u64 om = powmod(g, (P - 1) / n), x[64], H[MAXR][64], D[MAXR];
    for (u64 i = 0; i < n; i++) {
        x[i] = powmod(om, i);
        for (int j = 0; j < R; j++) H[j][i] = powmod(x[i], j + 1);
    }
    for (int j = 0; j < R; j++) D[j] = powmod(om, j + 1);

    u64 pr_pow = 1;  /* p^r, checked against overflow */
    for (int j = 0; j < R; j++) {
        if (pr_pow > UINT64_MAX / P) return fail("p^r overflows");
        pr_pow *= P;
    }
    u64 nT = 1;
    for (u64 i = 0; i < w; i++) nT = nT * (n - i) / (i + 1);
    u64 W = (nT + 63) / 64;
    if (pr_pow > SIZE_MAX / 8 / W) return fail("table too large");
    u64 *table = calloc(pr_pow * W, 8);
    if (!table) return fail("cannot allocate the table");

    /* subsets T in lexicographic order */
    unsigned char (*Ts)[8] = malloc(nT * sizeof *Ts);
    if (!Ts) return fail("out of memory");
    {
        int c[8];
        for (u64 i = 0; i < w; i++) c[i] = (int)i;
        for (u64 t = 0; t < nT; t++) {
            for (u64 i = 0; i < w; i++) Ts[t][i] = (unsigned char)c[i];
            int i = (int)w - 1;
            while (i >= 0 && (u64)c[i] == n - w + i) i--;
            if (i >= 0) {
                c[i]++;
                for (u64 j = i + 1; j < w; j++) c[j] = c[j - 1] + 1;
            }
        }
    }

    /* table[point] bit t <=> point in V_T; parallel over words, so each word has one writer */
#pragma omp parallel for schedule(dynamic)
    for (u64 wi = 0; wi < W; wi++)
        for (u64 t = wi * 64; t < nT && t < wi * 64 + 64; t++) {
            u64 total = 1, co[8];
            for (u64 i = 0; i < w; i++) total *= P;
            for (u64 c = 0; c < total; c++) {
                u64 rest = c, v[MAXR] = {0};
                for (u64 i = 0; i < w; i++, rest /= P) co[i] = rest % P;
                for (int j = 0; j < R; j++) {
                    for (u64 i = 0; i < w; i++) v[j] += co[i] * H[j][Ts[t][i]];
                    v[j] %= P;
                }
                table[index_of(v) * W + wi] |= (u64)1 << (t % 64);
            }
        }
    free(Ts);

    u64 best_all = 0, lines = 0, s0_all[MAXR] = {0}, d_all[MAXR] = {0};
    int have = 0;
    u64 nbase = pr_pow / P;
#pragma omp parallel
    {
        u64 best = 0, s0w[MAXR] = {0}, dw[MAXR] = {0}, mylines = 0;
        int mine = 0;
#pragma omp for schedule(dynamic, 16)
        for (u64 mi = 0; mi < pr_pow; mi++) {
            u64 d[MAXR], rest = mi;
            int piv = -1;
            for (int j = 0; j < R; j++, rest /= P) {
                d[j] = rest % P;
                if (piv < 0 && d[j]) piv = j;
            }
            if (piv < 0 || d[piv] != 1) continue;   /* projective direction */
            u64 cur[MAXR], nv[MAXR];
            memcpy(cur, d, sizeof d);
            int keep = 1;
            for (u64 s = 1; s < n && keep; s++) {   /* one direction per rotation orbit */
                for (int j = 0; j < R; j++) cur[j] = cur[j] * D[j] % P;
                normalise(cur, nv);
                for (int j = 0; j < R; j++) {
                    if (nv[j] != d[j]) {
                        if (nv[j] < d[j]) keep = 0;
                        break;
                    }
                }
            }
            if (!keep) continue;
            const u64 *td = table + index_of(d) * W;
            for (u64 bi = 0; bi < nbase; bi++) {    /* s0 with s0[piv] = 0, first non-zero 1 or all zero */
                u64 s0[MAXR], rb = bi;
                int first = -1, ok = 1;
                for (int j = 0; j < R; j++) {
                    if (j == piv) { s0[j] = 0; continue; }
                    s0[j] = rb % P;
                    rb /= P;
                    if (s0[j] && first < 0) { first = j; ok = s0[j] == 1; }
                }
                if (!ok) continue;
                mylines++;
                u64 cntbad = 0;
                for (u64 gam = 0; gam < P; gam++) {
                    u64 pt[MAXR];
                    for (int j = 0; j < R; j++) pt[j] = (s0[j] + gam * d[j]) % P;
                    const u64 *tp = table + index_of(pt) * W;
                    u64 any = 0;
                    for (u64 i = 0; i < W; i++) any |= tp[i] & ~td[i];
                    cntbad += any != 0;
                }
                if (!mine || cntbad > best) {
                    mine = 1;
                    best = cntbad;
                    memcpy(s0w, s0, sizeof s0);
                    memcpy(dw, d, sizeof d);
                }
            }
        }
#pragma omp critical
        {
            lines += mylines;
            if (mine && (!have || best > best_all)) {
                have = 1;
                best_all = best;
                memcpy(s0_all, s0w, sizeof s0w);
                memcpy(d_all, dw, sizeof dw);
            }
        }
    }
    free(table);
    if (!have) return fail("no line enumerated");
    printf("{\"max_bad\": %llu, \"s0\": [", (unsigned long long)best_all);
    for (int j = 0; j < R; j++) printf(j ? ", %llu" : "%llu", (unsigned long long)s0_all[j]);
    printf("], \"d\": [");
    for (int j = 0; j < R; j++) printf(j ? ", %llu" : "%llu", (unsigned long long)d_all[j]);
    printf("], \"lines\": %llu}\n", (unsigned long long)lines);
    return 0;
}
