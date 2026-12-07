/* Table-free exhaustive line search in syndrome space F_p^r (r = n - k).
 *
 * For every w-subset T we precompute N_T, a basis of the r-w linear forms vanishing on V_T
 * (x in V_T  <=>  N_T x = 0).  For a line s0 + g d, with a = N_T s0 and b = N_T d:
 *   b = 0  -> d in V_T, T contributes nothing;
 *   b != 0 -> the only candidate is g = -a_i / b_i (b_i != 0), bad iff a_j + g b_j = 0 for ALL j.
 * The answer for a line is the number of distinct bad g.  Cost per line: O(C(n,w) r (r-w)), independent of p.
 *
 * Symmetries used to enumerate lines (each preserves the number of bad g):
 *  1. d up to a non-zero scalar: V_T is a subspace and "d in V_T" is scale-free; g is only rescaled.
 *     We take d with first non-zero coordinate (the pivot, position j) equal to 1.
 *  2. s0 modulo d: replacing s0 by s0 + l d shifts every bad g by -l.  We take s0[j] = 0.
 *  3. s0 -> c s0 (c != 0): s0 + g d in V_T  <=>  c s0 + (c g) d in V_T, so bad g are rescaled.
 *     We take s0 = 0 or s0 with first non-zero coordinate equal to 1 (this keeps s0[j] = 0).
 *  4. Rotation rho: s_j -> w^(j+1) s_j on both s0 and d.  rho maps column i of H to column i+1 (indices mod n),
 *     so V_T -> V_{T+1}, a permutation of the w-subsets; d in V_T is preserved likewise.  We only
 *     enumerate d whose normalised form is lexicographically minimal among its n rotations.
 * Together these cover every line: rotate+scale d to its canonical form, shift s0 to zero its pivot, scale s0.
 * Domain and H as in search/rs.py: x_i = w^i, w = g^((p-1)/n), g the smallest primitive root, H[j][i] = x_i^(j+1).
 */
#include <errno.h>
#include <omp.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define RMAX 16
#define NMAX 64
#define PMAX 4096 /* p^2 * r stays far below 2^63 */

typedef uint64_t u64;
typedef int64_t i64;

static i64 P;
static u64 FM; /* Lemire fastmod constant: x mod P for x < 2^32 without a division */
static inline i64 fmod32(u64 x) { return (i64)(((__uint128_t)(FM * x) * (u64)P) >> 64); }
static int N, R, W;
static i64 H[RMAX][NMAX];
static i64 ROT[NMAX][RMAX]; /* ROT[t][j] = w^(t (j+1)) : rho^t */
static size_t NT, NF;       /* number of subsets, forms per subset (r - w) */
static i64 *NN;             /* NN[(t*NF + f)*R + c] : form f of subset t */

static i64 powmod(i64 b, i64 e) {
    i64 r = 1;
    b %= P;
    while (e) { if (e & 1) r = r * b % P; b = b * b % P; e >>= 1; }
    return r;
}
static i64 inv(i64 a) { return powmod(a, P - 2); }

static int fail(const char *m) { fprintf(stderr, "functionals: %s\n", m); return 1; }

static int parse(const char *s, long *v) {
    char *e;
    errno = 0;
    *v = strtol(s, &e, 10);
    return !*s || *e || errno;
}

/* Basis of {v : A v = 0} for the w x r matrix A (destroyed); returns number of vectors written to out. */
static int nullspace(i64 *A, int w, int r, i64 *out) {
    int piv[RMAX], rank = 0, isp[RMAX] = {0};
    for (int c = 0; c < r && rank < w; c++) {
        int q = -1;
        for (int i = rank; i < w; i++) if (A[i * r + c]) { q = i; break; }
        if (q < 0) continue;
        for (int c2 = 0; c2 < r; c2++) { i64 t = A[q * r + c2]; A[q * r + c2] = A[rank * r + c2]; A[rank * r + c2] = t; }
        i64 iv = inv(A[rank * r + c]);
        for (int c2 = 0; c2 < r; c2++) A[rank * r + c2] = A[rank * r + c2] * iv % P;
        for (int i = 0; i < w; i++)
            if (i != rank && A[i * r + c]) {
                i64 f = A[i * r + c];
                for (int c2 = 0; c2 < r; c2++) A[i * r + c2] = ((A[i * r + c2] - f * A[rank * r + c2]) % P + P) % P;
            }
        piv[rank] = c; isp[c] = 1; rank++;
    }
    int cnt = 0;
    for (int f = 0; f < r; f++) {
        if (isp[f]) continue;
        i64 *v = out + (size_t)cnt++ * r;
        memset(v, 0, r * sizeof *v);
        v[f] = 1;
        for (int i = 0; i < rank; i++) v[piv[i]] = (P - A[i * r + f]) % P;
    }
    return cnt;
}

typedef struct { int best; i64 s0[RMAX], d[RMAX]; u64 lines; char pad[128]; } Res; /* padded: no false sharing */

typedef struct { int *row; i64 *iv, *b; size_t *ts; u64 *stamp, id; uint32_t *co, *niv, *av; char pad[128]; } Buf; /* per thread */

/* Recompute A[v] = (row i of N_T) . s0 mod p for every valid T. */
static void load_a(Buf *B, size_t nv, const i64 *s0) {
    for (size_t v = 0; v < nv; v++) {
        uint32_t acc = 0;
        for (int c = 0; c < R; c++) acc += B->co[v * R + c] * (uint32_t)s0[c];
        B->av[v] = (uint32_t)fmod32(acc);
    }
}

/* Number of distinct bad g on the line (s0, d), given B->av for s0.  The candidate g = -a_i / b_i satisfies row i
 * by construction; with r - w > 1 the other rows are checked, so a g is counted only if ALL equations hold. */
static int count_line(Buf *B, size_t nv, const i64 *s0) {
    int cnt = 0;
    B->id++;
    for (size_t v = 0; v < nv; v++) {
        i64 g = fmod32((u64)B->av[v] * B->niv[v]);
        if (B->stamp[g] == B->id) continue;
        int ok = 1;
        for (size_t f = 0; NF > 1 && f < NF && ok; f++) {
            const i64 *Nt = NN + B->ts[v] * NF * R;
            i64 aj = 0;
            for (int c = 0; c < R; c++) aj += Nt[f * R + c] * s0[c];
            ok = fmod32((u64)(aj + g * B->b[v * NF + f])) == 0;
        }
        if (ok) { B->stamp[g] = B->id; cnt++; }
    }
    return cnt;
}

int main(int argc, char **argv) {
    if (argc != 6) return fail("usage: functionals p n k w threads");
    long a[5];
    for (int i = 0; i < 5; i++) if (parse(argv[i + 1], &a[i])) return fail("non-numeric argument");
    if (a[0] < 3 || a[0] > PMAX) return fail("p out of range");
    for (long q = 2; q * q <= a[0]; q++) if (a[0] % q == 0) return fail("p is not prime");
    if (a[1] < 2 || a[1] > NMAX || (a[0] - 1) % a[1]) return fail("n must divide p - 1 and be <= 64");
    if (a[2] < 1 || a[2] >= a[1] || a[1] - a[2] > RMAX) return fail("k out of range or r > 16");
    P = a[0]; FM = UINT64_MAX / (u64)P + 1; N = (int)a[1]; R = N - (int)a[2]; W = (int)a[3];
    if (W < 1 || W > R - 1) return fail("w must satisfy 1 <= w <= r - 1");
    if (a[4] < 0 || a[4] > 4096) return fail("bad thread count");
    { u64 e = 1; for (int c = 0; c < 2 * R - 2; c++) { if (e > ((u64)1 << 62) / (u64)P) return fail("p^(2r-2) too large"); e *= P; } }
    if (a[4]) omp_set_num_threads((int)a[4]);

    /* domain and H */
    i64 g = 2;
    for (;; g++) {
        int prim = 1;
        for (i64 q = 2; q < P; q++)
            if ((P - 1) % q == 0) { int isq = 1; for (i64 d = 2; d * d <= q; d++) if (q % d == 0) isq = 0;
                                    if (isq && powmod(g, (P - 1) / q) == 1) prim = 0; }
        if (prim) break;
    }
    i64 om = powmod(g, (P - 1) / N);
    for (int i = 0; i < N; i++)
        for (int j = 0; j < R; j++) H[j][i] = powmod(powmod(om, i), j + 1);
    for (int t = 0; t < N; t++) for (int j = 0; j < R; j++) ROT[t][j] = powmod(om, (i64)t * (j + 1));

    /* subsets T and forms N_T */
    NF = R - W;
    NT = 1;
    for (int i = 0; i < W; i++) {
        NT = NT * (N - i) / (i + 1);
        if (NT > ((size_t)1 << 26)) return fail("too many subsets");
    }
    NN = malloc(NT * NF * R * sizeof *NN);
    if (!NN) return fail("allocation failed");
    int idx[NMAX];
    for (int i = 0; i < W; i++) idx[i] = i;
    for (size_t t = 0; t < NT; t++) {
        i64 A[RMAX * RMAX];
        for (int i = 0; i < W; i++) for (int c = 0; c < R; c++) A[i * R + c] = H[c][idx[i]];
        if (nullspace(A, W, R, NN + t * NF * R) != (int)NF) return fail("columns of H dependent");
        int i = W - 1; /* next combination */
        while (i >= 0 && idx[i] == N - W + i) i--;
        if (i >= 0) { idx[i]++; for (int j = i + 1; j < W; j++) idx[j] = idx[j - 1] + 1; }
    }

    int nth = omp_get_max_threads();
    Buf *bufs = calloc(nth, sizeof *bufs);
    Res *res = calloc(nth, sizeof *res);
    if (!bufs || !res) return fail("allocation failed");
    for (int th = 0; th < nth; th++) {
        Buf *B = &bufs[th];
        B->row = malloc(NT * sizeof *B->row); B->iv = malloc(NT * sizeof *B->iv);
        B->b = malloc(NT * NF * sizeof *B->b); B->ts = malloc(NT * sizeof *B->ts);
        B->stamp = calloc(P, sizeof *B->stamp);
        B->co = malloc(NT * R * sizeof *B->co); B->niv = malloc(NT * sizeof *B->niv); B->av = malloc(NT * sizeof *B->av);
        if (!B->row || !B->iv || !B->b || !B->ts || !B->stamp || !B->co || !B->niv || !B->av) return fail("allocation failed");
        res[th].best = -1;
    }

    for (int j = 0; j < R; j++) { /* pivot position of d */
        i64 total = 1;
        for (int c = j + 1; c < R; c++) total *= P;
        #pragma omp parallel for schedule(dynamic, 16)
        for (i64 m = 0; m < total; m++) {
            int th = omp_get_thread_num();
            Buf *B = &bufs[th];
            Res *rs = &res[th];
            i64 d[RMAX] = {0};
            d[j] = 1;
            i64 mm = m;
            for (int c = R - 1; c > j; c--) { d[c] = mm % P; mm /= P; }
            /* canonical under rotations: skip d unless it is lexicographically minimal */
            int canon = 1;
            for (int t = 1; t < N && canon; t++) {
                i64 e[RMAX]; int f = 0;
                while (f < R && d[f] * ROT[t][f] % P == 0) f++;
                i64 iv = inv(d[f] * ROT[t][f] % P);
                for (int c = 0; c < R; c++) e[c] = d[c] * ROT[t][c] % P * iv % P;
                for (int c = 0; c < R; c++) { if (e[c] < d[c]) { canon = 0; break; } if (e[c] > d[c]) break; }
            }
            if (!canon) continue;
            /* b_T = N_T d, candidate row and its inverse; drop T with d in V_T */
            size_t nv = 0;
            for (size_t t = 0; t < NT; t++) {
                const i64 *Nt = NN + t * NF * R;
                i64 *bb = B->b + nv * NF;
                int row = -1;
                for (size_t f = 0; f < NF; f++) {
                    i64 s = 0;
                    for (int c = 0; c < R; c++) s += Nt[f * R + c] * d[c];
                    bb[f] = s % P;
                    if (row < 0 && bb[f]) row = (int)f;
                }
                if (row < 0) continue;
                B->row[nv] = row; B->iv[nv] = inv(bb[row]); B->ts[nv] = t;
                B->niv[nv] = (uint32_t)((P - B->iv[nv]) % P); /* g = a * (-1/b_i) */
                for (int c = 0; c < R; c++) B->co[nv * R + c] = (uint32_t)Nt[(size_t)row * R + c];
                nv++;
            }
            /* s0 = 0, then s0 with first non-zero coordinate f (value 1), s0[j] = 0, others free */
            i64 s0[RMAX];
            for (int f = -1; f < R; f++) {
                if (f == j) continue;
                int fr[RMAX], nf = 0;
                memset(s0, 0, sizeof s0);
                if (f >= 0) { s0[f] = 1; for (int c = f + 1; c < R; c++) if (c != j) fr[nf++] = c; }
                load_a(B, nv, s0);
                for (;;) {
                    int cnt = count_line(B, nv, s0);
                    rs->lines++;
                    if (cnt > rs->best) { rs->best = cnt; memcpy(rs->s0, s0, sizeof s0); memcpy(rs->d, d, sizeof d); }
                    int q = nf - 1;
                    while (q >= 0 && s0[fr[q]] == P - 1) s0[fr[q--]] = 0;
                    if (q < 0) break;
                    s0[fr[q]]++;
                    if (q == nf - 1) { /* last free coordinate stepped by 1: update A incrementally */
                        int c = fr[q];
                        for (size_t v = 0; v < nv; v++) {
                            uint32_t x = B->av[v] + B->co[v * R + c];
                            B->av[v] = x >= (uint32_t)P ? x - (uint32_t)P : x;
                        }
                    } else load_a(B, nv, s0);
                }
            }
        }
    }

    Res *best = &res[0];
    u64 lines = 0;
    for (int th = 0; th < nth; th++) { lines += res[th].lines; if (res[th].best > best->best) best = &res[th]; }
    if (best->best < 0) return fail("no line enumerated");
    printf("{\"max_bad\": %d, \"s0\": [", best->best);
    for (int c = 0; c < R; c++) printf("%s%lld", c ? ", " : "", (long long)best->s0[c]);
    printf("], \"d\": [");
    for (int c = 0; c < R; c++) printf("%s%lld", c ? ", " : "", (long long)best->d[c]);
    printf("], \"lines\": %llu}\n", (unsigned long long)lines);
    return 0;
}
